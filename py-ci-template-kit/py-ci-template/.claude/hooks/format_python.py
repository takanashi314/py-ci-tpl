"""PostToolUse フック: Claude が編集した .py ファイルを ruff で整形する。

- 行うのは `ruff format` と import の並べ替え（`ruff check --select I --fix`）だけ。
  未使用 import の削除などの lint 修正は /check に任せる。
  編集の途中で「まだ使っていない import」を消すと、次の編集と食い違うため。
- 構文エラーで整形できないときは、終了コード 2 で Claude にすぐ知らせる。
- ruff はプロジェクトの .venv から探す。まだ入っていなければ何もしない。
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8"))
    file_path = str((payload.get("tool_input") or {}).get("file_path", ""))
    if not file_path.endswith((".py", ".pyi")) or not Path(file_path).is_file():
        return 0

    project_dir = Path(os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd", "."))
    ruff = project_dir / ".venv" / "bin" / "ruff"
    if not ruff.is_file():
        return 0  # ruff の導入前（uv add --dev ruff の前）は何もしない

    fmt = subprocess.run(
        [ruff, "format", file_path],
        cwd=project_dir,
        capture_output=True,
        text=True,
        timeout=50,
        check=False,
    )
    if fmt.returncode != 0:
        print(f"ruff format に失敗（構文エラーの可能性）: {file_path}", file=sys.stderr)
        print(fmt.stderr.strip(), file=sys.stderr)
        return 2
    subprocess.run(
        [ruff, "check", "--select", "I", "--fix", "--quiet", file_path],
        cwd=project_dir,
        capture_output=True,
        text=True,
        timeout=50,
        check=False,
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception:
        sys.exit(0)  # フック自体の不具合では作業を止めない
