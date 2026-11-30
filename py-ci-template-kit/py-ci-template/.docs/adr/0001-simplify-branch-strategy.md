# 0001. ブランチ戦略を GitHub Flow と squash merge に簡素化する

- Status: Accepted
- Date: 2026-11-30

## Context

前身の py-ci-tpl では、`feature/<tool>` と `dev/<tool>/<topic>` の2階層に `docs/`・`fix/` を加えた5種類のブランチを使い、
分岐を履歴に残すために merge commit を採用していた。ルールと GitHub 設定の説明が増え、
文書の整合を保つための lint ルールまで必要になった。個人開発で、同時に進む作業はほぼ1つである。

## Decision

`main` と短命の `<type>/<topic>` ブランチだけの GitHub Flow にし、マージは squash merge に統一する。

## Consequences

- 守るルールが「`main` に直接入れない」「PR タイトルを Conventional Commits にする」の2つになる。
- `main` の履歴が「1 PR = 1 コミット」の直線になり、読みやすくなる。
- ツール導入をまとめる親ブランチが無くなるため、大きな導入は spec のタスクで分け、PR を小さく保つ。
- ブランチ内の細かいコミットは squash で消える（PR のページには残る）。
