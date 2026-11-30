---
name: check
description: lint・format・型チェック・テスト（ruff / mypy / pytest）をまとめて実行し、失敗があれば直して、すべて通るまで繰り返す。実装の完了前、コミット前、「チェックして」と言われたときに使う。
---

# 品質チェック

## 実行するもの

CI と同じコマンドを使うため、次の優先順で選ぶ。

1. `Justfile` に `check` レシピがあれば `just check`
2. `.pre-commit-config.yaml` があれば `uv run pre-commit run --all-files`
3. どちらも無ければ、次を順に実行する。`pyproject.toml` の dev 依存に無いツールは飛ばし、飛ばしたことを報告する。
   1. `uv run ruff format .`
   2. `uv run ruff check --fix .`
   3. `uv run mypy src tests`（`tests/` が無ければ `src` だけ）
   4. `uv run pytest -q`（テストが1つも無いときの終了コード 5 は「テスト未作成」として扱う）

## 失敗したとき

- エラーを読んで原因を直し、失敗したコマンドから実行し直す。
- テストの期待値を変えるなど、仕様の判断が要る直し方は、直す前にユーザーに確認する。

## 報告

最後に結果を表で示す。

| チェック | 結果 | メモ |
|---|---|---|
| ruff format | ✅ / ❌ / skip | |
