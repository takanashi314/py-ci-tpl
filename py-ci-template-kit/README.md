# py-ci-template スターターキット

py-ci-template（py-ci-tpl の後継）にコピーして使う `.claude/` と `.docs/` の一式。
WSL2（Ubuntu）+ VS Code + Claude Code（CLI）を前提にしている。

> この README はキットの説明書。新しいリポジトリにはコピーしない。

## 中身

```text
py-ci-template/                 ← この中の .claude と .docs を新リポジトリの直下にコピーする
├── .claude/
│   ├── CLAUDE.md               # プロジェクトの指示書（毎回読み込まれる）
│   ├── settings.json           # 権限（allow / ask / deny）と hooks の登録
│   ├── rules/
│   │   ├── python.md           # src/・tests/ の .py を触るときだけ読み込まれる
│   │   └── docs.md             # .docs/・README を触るときだけ読み込まれる
│   ├── skills/                 # /spec /implement /check /commit /pr
│   ├── agents/
│   │   └── code-reviewer.md    # 読み取り専用のレビュー用サブエージェント
│   └── hooks/
│       ├── guard.py            # 実行前: main への commit・push、force push、.env・uv.lock の編集を止める
│       └── format_python.py    # 編集後: .py を ruff で整形する
└── .docs/
    ├── README.md               # ドキュメント方針（README・ADR・spec の3種類だけ）
    ├── branch-strategy.md      # GitHub Flow + squash merge と、GitHub の設定
    ├── adr/                    # 決定の記録（テンプレートと 0001）
    └── specs/                  # 作業計画（テンプレートと 001-ruff）
```

## 今夜の手順

### 1. 準備（WSL のターミナルで）

```bash
claude update            # Claude Code を最新にする
uv self update           # uv を最新にする
python3 --version        # hooks の実行に使う（Ubuntu には最初から入っている）
gh auth status           # /pr で使う GitHub CLI（無くても push までは動く）
```

### 2. リポジトリを作る

GitHub で空の `py-ci-template` を作り、WSL 側のホーム配下に clone する（`/mnt/c/...` 配下はファイル操作が遅いので避ける）。

```bash
git clone https://github.com/<owner>/py-ci-template.git ~/py-ci-template
cd ~/py-ci-template
uv init --lib --python 3.15
```

### 3. キットをコピーする

ZIP を Windows の「ダウンロード」に保存した場合:

```bash
unzip /mnt/c/Users/<Windowsのユーザー名>/Downloads/py-ci-template-kit.zip -d /tmp   # unzip が無ければ sudo apt install unzip
cp -r /tmp/py-ci-template-kit/py-ci-template/.claude /tmp/py-ci-template-kit/py-ci-template/.docs .
```

ZIP が見つからない場合は、py-ci-tpl のブランチから取る:

```bash
git clone --depth 1 -b claude/awesome-mccarthy-iy6y4p https://github.com/takanashi314/py-ci-tpl.git /tmp/kit
cp -r /tmp/kit/py-ci-template-kit/py-ci-template/.claude /tmp/kit/py-ci-template-kit/py-ci-template/.docs .
```

`.gitignore` に次を追記する（個人用の設定は共有しない）。
py-ci-tpl の `.gitignore` を流用する場合は、`/.docs/` の行を消す（今回は `.docs/` を公開する）。

```gitignore
# Claude Code
.claude/settings.local.json
CLAUDE.local.md
```

### 4. VS Code で開いて Claude Code を起動する

```bash
code .    # VS Code が WSL 接続で開く
```

VS Code の統合ターミナルで `claude` を起動する。初回はフォルダを信頼するかの確認が出るので、承認する
（承認しないと `settings.json` の `allow` ルールが無視され、毎回確認が出る）。
読み込まれたかは次のコマンドで確かめる。

| コマンド | 確かめること |
|---|---|
| `/memory` | `.claude/CLAUDE.md` が読み込まれている |
| `/hooks` | PreToolUse と PostToolUse に hook が登録されている |
| `/permissions` | allow / ask / deny のルール |
| `/skills` | spec・implement・check・commit・pr がある |
| `/agents` | code-reviewer がある |
| `/context` | コンテキストの使用量（CLAUDE.md が短いほど余裕が残る） |

`/init` は実行しない（CLAUDE.md は用意済み。実行するとルートに別の CLAUDE.md が作られる）。

### 5. GitHub を設定する

`.docs/branch-strategy.md` の「GitHub の設定」の表のとおりに設定する（squash merge のみ、ブランチの自動削除、main の ruleset）。

### 6. 最初の1サイクルを回す

`.docs/specs/001-ruff.md` は承認済みの状態で入れてあるので、実装から始められる。

```text
/implement 001    # feat/ruff ブランチを作り、タスクを順に実装・検証する
/check            # ruff / mypy / pytest をまとめて通す（未導入のツールは飛ばす）
/commit           # Conventional Commits でコミット
/pr               # レビュー → push → PR 作成。マージは GitHub 上で自分が行う
```

2つ目からは `/spec mypy を導入したい` のように、spec づくりから始める。

## 確認なしで進めたいとき

- `settings.json` の `allow` にあるコマンド（`uv run`、`git status`、`git commit` など）は最初から確認なしで動く。
- `git push` と `gh pr create` は `ask`（毎回確認）にしてある。不要なら `allow` に移す。
- **Shift+Tab** で権限モードを切り替えられる。`accept edits` ならファイル編集を確認なしで行う。
- 毎回 `accept edits` で始めたいなら、`.claude/settings.local.json`（個人用・コミットしない）に書く:

  ```json
  { "permissions": { "defaultMode": "acceptEdits" } }
  ```

- `--dangerously-skip-permissions`（確認をすべて飛ばす）は、隔離された環境以外では使わない。

## 設計の考え方

- 進め方は「要求 → 計画 → 実行 → 検証」。計画を spec に書いてから実装する（書籍『実践Claude Code入門』のスペック駆動開発を参考にした）。
- CLAUDE.md は短く保つ。毎回読み込まれてコンテキストを使うため。言語やドキュメントのルールは `.claude/rules/` に分け、該当ファイルを触るときだけ読み込まれるようにした。
- 必ず守らせたいことは、指示文ではなく仕組みで強制する（権限ルールと hooks）。
- レビューはサブエージェントに任せ、メインの会話のコンテキストを圧迫しない。

## py-ci-tpl からの変更点

| | py-ci-tpl | py-ci-template |
|---|---|---|
| ブランチ | main・feature・dev・docs・fix の5種類、2階層 | main と `<type>/<topic>` だけ |
| マージ | merge commit | squash merge |
| Issue | ほぼ必須（参照のルールあり） | 任意 |
| ドキュメント | 網羅的 + 文書用の lint ルール | README・ADR・spec の3種類、lint なし |

## 慣れてきたら

- `/sandbox`: Bash の実行をファイル・ネットワークの面で隔離する（WSL2 で使える）。
- `/install-github-app`: PR 上で `@claude` にレビューを頼めるようにする（Claude Code Action）。
- `claude -p "/check"`: 対話なしで実行する（ヘッドレスモード）。
- `claude mcp add --scope project ...`: MCP サーバーの設定を `.mcp.json` でチームと共有する。
