---
name: implement
description: 承認済みの spec（.docs/specs/NNN-*.md）のタスクを上から順に実装し、タスクごとに検証してチェックを付ける。
argument-hint: "<spec の番号（例: 001）>"
disable-model-invocation: true
---

# spec を実装する（実行 → 検証）

対象: `.docs/specs/$ARGUMENTS-*.md`（番号が無ければ、未完了のタスクが残っている最新の spec）

## 手順

1. spec を読む。Status が `approved` でなければ、進めてよいかユーザーに確認する。
   今が `main` なら、spec の Branch 欄のブランチを作って切り替える。
2. 未完了（`- [ ]`）のタスクを1つずつ:
   1. 実装する。spec の範囲外の変更が必要になったら、手を止めて spec の修正を提案する。
   2. タスクに書かれた検証を実行する。
   3. 通ったら spec のチェックを `- [x]` にする。
3. 全タスクが終わったら `/check` を実行し、すべて通るまで直す。
4. 完了条件のチェックを付け、Status を `done` にする。変更の要約（3行以内）と次の操作（`/commit` → `/pr`）を示す。

## 止まるとき

- 同じ検証が3回直しても通らないときは、無理に進めず、状況と選択肢を報告して相談する。
- テストの削除・skip、`# type: ignore` で検証を通さない。
