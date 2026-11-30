"""PreToolUse フック: 危ない操作を実行前に止める。

止めるもの:
- main / master ブランチでの git commit と git push（作業ブランチを切ってから）
- force push と --no-verify（ブランチ保護や pre-commit の回避）
- .env（秘密情報）・uv.lock（uv で更新する）・.git/ の直接編集

しくみ:
- Claude Code が、これから使うツールの名前と引数を JSON で標準入力に渡す。
- 止めるときは理由を stderr に書いて終了コード 2 で終わる。理由は Claude に伝わる。
- このスクリプトの不具合で作業が止まらないよう、想定外のエラーは「通す」に倒す。
"""

from __future__ import annotations

import json
import re
import shlex
import subprocess
import sys
from pathlib import PurePath

PROTECTED_BRANCHES = {"main", "master"}
ENV_TEMPLATES = {".env.example", ".env.sample", ".env.template"}
EDIT_TOOLS = {"Edit", "MultiEdit", "Write", "NotebookEdit"}
SEPARATORS = re.compile(r"&&|\|\||[;|\n]")  # 1行に並んだ複数のコマンドの区切り
FORCE_SHORT = re.compile(r"-[a-zA-Z]*f[a-zA-Z]*")  # -f, -uf など


def block(reason: str) -> None:
    print(f"[guard] {reason}", file=sys.stderr)
    sys.exit(2)


def current_branch(cwd: str | None) -> str | None:
    try:
        result = subprocess.run(
            ["git", "branch", "--show-current"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return result.stdout.strip() or None


def git_args(segment: str) -> list[str]:
    """`git <サブコマンド> ...` なら [サブコマンド, 引数...]、それ以外は [] を返す。"""
    try:
        tokens = shlex.split(segment)
    except ValueError:  # 閉じていない引用符（heredoc の途中など）
        tokens = segment.split()
    if not tokens or tokens[0] != "git":
        return []
    rest = tokens[1:]
    while rest and rest[0].startswith("-"):  # `git -C <dir>` などを読み飛ばす
        rest = rest[2:] if rest[0] in ("-C", "-c") else rest[1:]
    return rest


def check_shell(command: str, cwd: str | None) -> None:
    if "git" not in command:
        return
    branch = current_branch(cwd)
    switched = False  # 同じコマンドの中で、先にブランチを切り替えているか
    for segment in SEPARATORS.split(command):
        args = git_args(segment)
        if not args:
            continue
        sub, opts = args[0], args[1:]
        if sub in ("switch", "checkout"):
            switched = True
        elif sub == "commit":
            check_commit(opts, branch, switched)
        elif sub == "push":
            check_push(opts, branch, switched)


def check_commit(opts: list[str], branch: str | None, switched: bool) -> None:
    if "--no-verify" in opts or "-n" in opts:
        block("--no-verify でチェックを飛ばさない。原因を直してからコミットする。")
    if branch in PROTECTED_BRANCHES and not switched:
        block(
            f"{branch} に直接コミットしない。"
            "先に `git switch -c <type>/<topic>` で作業ブランチを作る。"
        )


def check_push(opts: list[str], branch: str | None, switched: bool) -> None:
    flags = [o for o in opts if o.startswith("-")]
    if "--no-verify" in flags:
        block("--no-verify でチェックを飛ばさない。")
    if "--force" in flags or any(FORCE_SHORT.fullmatch(f) for f in flags):
        block("force push はしない（main は GitHub の ruleset でも保護している）。")
    refspecs = [o for o in opts if not o.startswith("-")][1:]  # 先頭はリモート名
    if any(r.startswith("+") for r in refspecs):
        block("`+<ref>` による force push はしない。")
    targets: set[str | None] = set()
    for refspec in refspecs:
        dst = refspec.split(":")[-1].removeprefix("refs/heads/")
        targets.add(branch if dst == "HEAD" else dst)
    if not refspecs and not switched:
        targets.add(branch)  # `git push` だけなら今のブランチが対象
    hit = targets & PROTECTED_BRANCHES
    if hit:
        block(f"{hit.pop()} へ直接 push しない。作業ブランチを push して PR を作る。")


def check_edit(tool_input: dict[str, object]) -> None:
    raw = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    path = PurePath(str(raw))
    name = path.name
    if name == ".env" or (name.startswith(".env.") and name not in ENV_TEMPLATES):
        block(f"{name} は秘密情報なので編集しない。値はユーザーに設定してもらう。")
    if name == "uv.lock":
        block("uv.lock は手で編集しない。uv add / uv remove / uv lock で更新する。")
    if ".git" in path.parts:
        block(".git/ の中は直接編集しない。git コマンドを使う。")


def main() -> None:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    tool = payload.get("tool_name", "")
    tool_input = payload.get("tool_input") or {}
    if tool == "Bash":
        check_shell(str(tool_input.get("command", "")), payload.get("cwd"))
    elif tool in EDIT_TOOLS:
        check_edit(tool_input)


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception:
        pass  # ガード自体の不具合では作業を止めない（通す側に倒す）
    sys.exit(0)
