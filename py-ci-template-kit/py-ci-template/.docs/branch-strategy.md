# ブランチ戦略（GitHub Flow）

## ルール

1. `main` は常に CI が通る状態に保つ。`main` に直接コミット・push しない。
2. 作業は `main` から切った短命のブランチで行う。名前は `<type>/<topic>`。
3. `main` への反映は Pull Request の **squash merge** だけ。マージしたブランチは自動で削除される。

```text
main ──●───────────●───────────●──▶
        \         ↗ \         ↗
         feat/ruff    fix/ci-cache
```

決定の理由は [ADR 0001](adr/0001-simplify-branch-strategy.md) を参照。

## ブランチ名

`<type>` は Conventional Commits の type と同じ。`<topic>` は英語のケバブケースで2〜3語。

| type | 用途 | 例 |
|---|---|---|
| `feat` | 機能・ツールの追加 | `feat/ruff` |
| `fix` | 誤りの修正 | `fix/mypy-config` |
| `docs` | ドキュメントだけの変更 | `docs/readme-usage` |
| `ci` | GitHub Actions の変更 | `ci/cache-uv` |
| `chore` | 上記以外（依存の更新など） | `chore/bump-ruff` |

`build` / `refactor` / `test` も Conventional Commits と同じ意味で使ってよい。

## コミットと Pull Request

- **PR タイトル**: `<type>(<scope>): <summary>`（英語）。squash merge でそのまま `main` のコミットメッセージになるため、ここだけは形式を守る。
- **ブランチ内のコミット**: 形式は自由（squash で1つにまとまる）。`/commit` を使えば Conventional Commits になる。
- **Issue**: 任意。あれば PR 本文に `Closes #<番号>` と書く。

## GitHub の設定

テンプレートからは引き継がれないため、リポジトリを作ったら1回だけ設定する。

**Settings → General → Pull Requests**

| 設定 | 値 |
|---|---|
| Allow merge commits | 無効 |
| Allow squash merging | 有効（Default commit message: Pull request title） |
| Allow rebase merging | 無効 |
| Automatically delete head branches | 有効 |

**Settings → Rules → Rulesets → New branch ruleset**（Target: Default branch、Enforcement status: Active、Bypass list: なし）

| ルール | 値 |
|---|---|
| Restrict deletions | 有効 |
| Block force pushes | 有効 |
| Require a pull request before merging | 有効（Required approvals: 0、Allowed merge methods: Squash） |
| Require status checks to pass | CI を入れたら有効にし、CI のジョブを指定する |
