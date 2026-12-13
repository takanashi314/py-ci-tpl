## Overview

- 💼 unsorted-imports (I001)
- 🗑️ tab-indentation (W191)
- 🗑️ bad-quotes-inline-string (Q000)
- 🗑️ bad-quotes-multiline-string (Q001)
- 🗑️ avoidable-escaped-quote (Q003)
- 🗑️ unnecessary-escaped-quote (Q004)

## 💼 unsorted-imports (I001)

### 要点

- `uv run ruff format`: インポートを設定通りに整理します。
- `uv run ruff format --check`: 設定通りに整理されていないインポートを検出します。

### Before Lint

次の並びは、既定の順序どおりではなく、区切る空行もありません。

`pytest`は外部パッケージ、`json`は標準ライブラリです。

```python
import pytest
import json


def test_bad_json():
    with pytest.raises(json.JSONDecodeError):
        json.loads("{")
```

### After Lint

Ruffのフォーマッタは、`json`を先に置き、空行を挟んで`pytest`を置くよう、整形します。

```python
import json

import pytest


def test_bad_json():
    with pytest.raises(json.JSONDecodeError):
        json.loads("{")
```

> ** TIPS **
>
> 初期化順序に依存するモジュールがある場合は、整形後も必要な順序が成立するか確認されます。
>
> 整形後にコードが動かなくなることがないように設計されています。

### 参照

- I001(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/unsorted-imports/

## 🗑️ tab-indentation (W191)

### 要点

- `uv run ruff check`: インデントにタブを使っている行を検出します。
- `uv run ruff format --fix`: 修正は行われません。
- このルールの採用は非推奨です。
  - `ruff format`もインデントをそろえるため、衝突しかねません。
  - `indent-style = "tab"`と衝突します。

### Before Lint

非推奨なので省略。

### After Lint

非推奨なので省略。

### 参照

- W191(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/tab-indentation/
- PEP8のタブとスペース
  - https://peps.python.org/pep-0008/#tabs-or-spaces

## 🗑️ bad-quotes-inline-string (Q000)

### 要点

- Q000で指定した`"double"`や`"single"`などの引用符と異なる引用符をエラーとして検出する。
  - (トリプルクォート、`"I'm from Japan."`などは異なる引用符でも検出されない）
- このルールは使うべきでない。`[toll.ruff.format]`の`quote-style`と衝突する可能性があるため。

### Before Lint

同じファイルの中で一重引用符と二重引用符が混ざっています。値は同じでも、読む人は使い分けに意味があるのかと迷います。

```python
name = 'bar'
title = "baz"
```

### After Lint

`inline-quotes`の指定に合わせて、二重引用符にそろえます。Ruffの自動修正で置き換えられる場合もあります。

```python
name = "bar"
title = "baz"
```

### 参照

- Q000(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/bad-quotes-inline-string/
- `lint.flake8-quotes.inline-quotes`(Ruff Official Docs)
  - https://docs.astral.sh/ruff/settings/#lint_flake8-quotes_inline-quotes

## 🗑️ bad-quotes-multiline-string (Q001)

### 要点

- docstringではない三重引用符の文字列で、`lint.flake8-quotes.multiline-quotes`の指定と異なる引用符を使っている箇所を検出します。既定値は`"double"`です。
- 自動修正で常に置き換えられます。
- `ruff format`は三重引用符を二重引用符にそろえるため、Ruffはフォーマッタと併用しないよう勧めています。

### Before Lint

複数行の文字列を`'''`で囲んでいます。`"""`を使う箇所と混ざると、表記がそろいません。

```python
message = '''
first line
second line
'''
```

### After Lint

`multiline-quotes`の指定に合わせて、`"""`で囲みます。

```python
message = """
first line
second line
"""
```

### 参照

- Q001(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/bad-quotes-multiline-string/
- `lint.flake8-quotes.multiline-quotes`(Ruff Official Docs)
  - https://docs.astral.sh/ruff/settings/#lint_flake8-quotes_multiline-quotes

## 🗑️ bad-quotes-docstring (Q002)

### 要点

- docstringで、`lint.flake8-quotes.docstring-quotes`の指定と異なる引用符を使っている箇所を検出します。既定値は`"double"`です。
- Ruffの自動修正で置き換えられる場合があります。
- `ruff format`はdocstringを二重引用符にそろえるため、Ruffはフォーマッタと併用しないよう勧めています。

### Before Lint

関数のdocstringを`'''`で囲んでいます。PEP 257はdocstringに`"""`を使うよう勧めています。

```python
def area(width: float, height: float) -> float:
    '''長方形の面積を返す。'''
    return width * height
```

### After Lint

`docstring-quotes`の指定に合わせて、`"""`で囲みます。

```python
def area(width: float, height: float) -> float:
    """長方形の面積を返す。"""
    return width * height
```

### 参照

- Q002(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/bad-quotes-docstring/
- `lint.flake8-quotes.docstring-quotes`(Ruff Official Docs)
  - https://docs.astral.sh/ruff/settings/#lint_flake8-quotes_docstring-quotes

## 🗑️ avoidable-escaped-quote (Q003)

### 要点

- 外側の引用符を変えればエスケープが不要になる文字列を検出します。
- 一重引用符と二重引用符の両方を中身に含み、外側を変えてもエスケープが残る文字列は対象外です。
- 自動修正で常に書き換えられます。
- `ruff format`は不要なエスケープを取り除くため、Ruffはフォーマッタと併用しないよう勧めています。

### Before Lint

二重引用符で囲んだ文字列の中で、二重引用符を`\"`とエスケープしています。外側を一重引用符にすれば、バックスラッシュは要りません。

```python
label = "bar\"s"
```

### After Lint

外側の引用符を一重引用符に変え、エスケープを取り除きます。

```python
label = 'bar"s'
```

### 参照

- Q003(Ruff Official Docs)
  - https://docs.astral.sh/ruff/rules/avoidable-escaped-quote/

## ⚪ unnecessary-escaped-quote (Q004)

### 要点

- 文字列の中で、エスケープする必要のない引用符をエスケープしている箇所を検出します。
- 自動修正で常にエスケープを取り除けます。
- フォーマッタも不要なエスケープを取り除くため、Ruffはフォーマッタと併用しないよう勧めています。

### Before Lint

二重引用符で囲んだ文字列の中で、一重引用符を`\'`とエスケープしています。囲む引用符と異なる引用符は、エスケープしなくても書けます。

```python
message = "it\'s"
```

### After Lint

不要なバックスラッシュを取り除きます。

```python
message = "it's"
```

### 参照

- Ruff公式ドキュメントのQ004
  - https://docs.astral.sh/ruff/rules/unnecessary-escaped-quote/
