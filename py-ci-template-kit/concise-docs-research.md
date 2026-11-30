# 文書を簡潔にする5つの方向性（他リポジトリの調査から）

py-ci-template のドキュメントを減らすために、よく読まれている Python 系リポジトリと ADR の定番テンプレートを読み、共通するやり方を5つにまとめた。
行数などの数字は 2026-11-30 時点の各リポジトリの既定ブランチで数えたもの。

## 調べたリポジトリ

| リポジトリ | 見た理由 | コミット |
|---|---|---|
| [pallets/flask](https://github.com/pallets/flask) | README が短い代表例 | `49943b5` |
| [psf/requests](https://github.com/psf/requests) | ルート直下が整理されている | `3c7baaa` |
| [astral-sh/uv](https://github.com/astral-sh/uv) | 生成ドキュメントと AI 向け指示書 | `2bb590d` |
| [astral-sh/ruff](https://github.com/astral-sh/ruff) | コードからドキュメントを生成している | `0cbde9e` |
| [adr/madr](https://github.com/adr/madr) | ADR テンプレートの定番 | `ba75bb1` |

## 1. README とルート直下は「入口」だけにする

**見たもの**

- flask の README は 53 行で、説明2段落・最小のコード例1つ・寄付・Contributing（外部リンク1つ）しかない。
- requests の README（76 行）は、1文の紹介のすぐ後にコード例が来る。
- requests のルート直下にある文書は README・HISTORY・AUTHORS・LICENSE だけ。CONTRIBUTING・SECURITY・CODE_OF_CONDUCT・AI_POLICY は `.github/` に置いてある（CONTRIBUTING などは `.github/` に置いても GitHub が認識する）。

**py-ci-template では**

- README は「1文の説明 + 動かし方のコマンド3行 + リンク」にする。py-ci-tpl の README にあるツールバージョン表は削る（`pyproject.toml` に書いてある）。
- 「Coming Soon」の節は書かない。できてから1行足す。
- PR テンプレートなどのメタ文書を足すときは `.github/` に置き、ルートを汚さない。

## 2. 書かずにリンクする・借りる

**見たもの**

- flask の `docs/contributing.rst` は、組織（Pallets）共通のコントリビュートガイドへのリンクだけ。
- requests の CODE_OF_CONDUCT.md は6行で、本文は Python コミュニティの行動規範へのリンク。
- requests の AI_POLICY.md は自作ではなく、pyca/service-identity のものを許可を得て流用し、出典を書いている。

**py-ci-template では**

- GitHub Flow と Conventional Commits の説明は公式ページへのリンクにし、自分で書くのは「自分のリポジトリで決めた差分」（ブランチ名の type、squash merge）だけにする。
- ADR のテンプレートは自作せず MADR のものを使う（次の 4. を参照）。

## 3. 生成できるものは手で書かない

**見たもの**

- uv は CLI・環境変数・設定のリファレンス（`docs/reference/cli.md` など）を `cargo dev generate-all` で生成する。CLI などの生成物は `.gitignore` に入れてコミットせず、CI の「check generated files」ジョブで生成物が古くなっていないかを確かめている。
- ruff は各ルールの説明をソースコードのコメント（`## What it does` / `## Why is this bad?` / `## Example`）に書き、`generate_docs.rs` と `generate_mkdocs.py` でドキュメントのページにしている。説明とコードが同じファイルにあるので、ずれない。
- uv の CHANGELOG.md には現在のバージョン系列（0.13.x）だけを置き、古い系列は `changelogs/0.12.x.md` などに分けて退避している。

**py-ci-template では**

- コマンドの一覧は README に書かず、`just --list` で見せる（Justfile のレシピの上に書いたコメントが説明として表示される）。
- CHANGELOG を作るなら、PR タイトル（squash merge で Conventional Commits 形式になる）から自動生成する（release-please など）。手で書く文書が1つ減る。
- 設定の理由は別の文書に書かず、`pyproject.toml` の該当行のすぐ上に1行のコメントで書く。

## 4. 決定は短い「型」に流し込む

**見たもの**

- MADR は同じ ADR テンプレートを重さ別に4種類用意している: フル版 73 行、minimal 23 行、bare 44 行、bare-minimal 16 行。
- bare-minimal は見出しだけの 16 行: `Context and Problem Statement` / `Considered Options` / `Decision Outcome` / `Consequences`。
- uv の PR テンプレートは `Summary` と `Test Plan` の2見出しだけ。

**py-ci-template では**

- ADR は MADR の bare-minimal 相当にする。今のキットのテンプレートに無い **Considered Options（検討した選択肢）** を足す。他の案と比べて決めたことが伝わり、ポートフォリオとして読まれたときに判断の過程が分かる。
- PR 本文も2見出し（何を／確認したこと）に絞る。`/pr` のテンプレートを3見出しから減らす。

## 5. AI 向けの指示は1か所にまとめ、命令形の1行ルールにする

**見たもの**

- uv の AGENTS.md（49 行）は、ほぼ全行が `ALWAYS` / `NEVER` / `PREFER` / `AVOID` で始まる1行ルール。ツールの実行方法は書かず、1行目で「CONTRIBUTING.md を読め」と委ねている。
- ruff の CLAUDE.md は `@AGENTS.md` の1行だけ。Claude Code 用と他のエージェント用の指示を AGENTS.md の1ファイルにまとめている。
- uv の AGENTS.md には「会話の経緯をコードコメントや PR 本文に書かない。会話を見ていない読者に向けて書く」というルールがある。AI に書かせた文書が冗長になるのを防いでいる。
- uv は編集後の整形 hook（`agents/hooks/post-edit-format.py`）や定型の依頼文（`agents/prompts/*.md`）を、人間向けの文書とは別の `agents/` に分けている。

**py-ci-template では**

- `.claude/CLAUDE.md` を `ALWAYS` / `NEVER` / `PREFER` 形式の箇条書きに書き直し、さらに短くする。
- Claude 以外の AI ツールも使うなら、AGENTS.md を正にして CLAUDE.md は `@AGENTS.md` だけにする。
- 「会話の経緯を書かない。会話を見ていない人に向けて書く」を1行足す。AI に書かせた PR 本文や spec が短くなる。

## まとめ

| # | 方向性 | 参考にしたリポジトリ | 減るもの |
|---|---|---|---|
| 1 | README とルートは入口だけ | flask, requests | README の節、ルート直下のファイル |
| 2 | 書かずにリンクする・借りる | flask, requests | 一般論の説明 |
| 3 | 生成できるものは手で書かない | uv, ruff | コマンド一覧、CHANGELOG、設定の説明 |
| 4 | 決定は短い型に流し込む | madr, uv | ADR と PR 本文の自由記述 |
| 5 | AI 向けは1か所・命令形 | uv, ruff | CLAUDE.md の文章量、AI が書く文書の冗長さ |

注意: ruff の CONTRIBUTING.md は 1185 行、README は 454 行ある。貢献者の多い大規模 OSS は文書も大きくなる。個人のポートフォリオでは、flask・requests のような小さい形が合う。

## キットへの反映案（未反映）

1. `.docs/adr/_template.md` に `Considered Options` を足し、MADR bare-minimal の4見出しにそろえる。
2. `.claude/CLAUDE.md` を `ALWAYS` / `NEVER` / `PREFER` 形式に書き直し、「会話の経緯を書かない」を足す。
3. `/pr` の本文テンプレートを2見出しにする。
4. `.docs/branch-strategy.md` の一般論の部分を公式ページへのリンクに置き換える。
5. Justfile と CHANGELOG の自動生成は、それぞれ spec（002 以降）として後で入れる。
