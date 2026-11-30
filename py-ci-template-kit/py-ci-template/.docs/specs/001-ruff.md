# 001. ruff で lint と format を導入する

- Status: approved
- Branch: `feat/ruff`

## 目的

コードの書き方のばらつきと単純なミス（未使用の import や変数など）を、レビューの前に機械的に潰す。
ローカルと CI で同じバージョン・同じ設定の ruff を使い、「手元では通るのに CI で落ちる」をなくす。

## 完了条件

- [ ] `uv run ruff check .` と `uv run ruff format --check .` が通る
- [ ] ruff のバージョンが `uv.lock` で固定されている
- [ ] ruff の設定が `pyproject.toml` の1か所にまとまっている

## やらないこと

- pre-commit と GitHub Actions への組み込み（それぞれ別の spec にする）
- mypy・pytest の導入

## 設計

- `uv add --dev ruff` で dev 依存に追加する。バージョンは `uv.lock` で固定される。
- lint ルールは `select = ["E", "F", "I", "B", "UP"]` から始める。`ALL` は最初から厳しすぎるため採らない。
- `line-length` は既定値（88）のままにする。変える理由を説明するコストを省くため。
- `target-version` は書かない。ruff が `requires-python` から判断する。

## タスク

- [ ] 1. ruff を dev 依存に追加する — 検証: `uv run ruff --version`
- [ ] 2. `pyproject.toml` に `[tool.ruff.lint]` を追加する — 検証: `uv run ruff check .`
- [ ] 3. 既存のコードを整形する — 検証: `uv run ruff format --check .`
- [ ] 4. README に lint と format の実行方法を1行ずつ書く — 検証: 目視
