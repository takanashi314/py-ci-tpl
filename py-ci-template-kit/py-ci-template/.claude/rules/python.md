---
paths:
  - "src/**/*.py"
  - "tests/**/*.py"
---

# Python のルール

- 対応バージョンは `pyproject.toml` の `requires-python` に従う。新しい構文はその範囲で使ってよい。
- 関数・メソッドの引数と戻り値には型ヒントを付ける。
- 整形と import の並べ替えは ruff に任せる。`.py` を編集すると hook が自動で `ruff format` を実行する。
- テストは pytest で、`tests/test_<module>.py` に置く。1つのテストでは1つの振る舞いだけを確かめる。
- 例外を握りつぶさない（`except Exception: pass` は書かない）。
- デバッグ用の `print` を残さない。
