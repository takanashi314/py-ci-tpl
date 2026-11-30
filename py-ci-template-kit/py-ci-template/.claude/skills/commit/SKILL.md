---
name: commit
description: 変更内容を確認し、Conventional Commits 形式の英語メッセージでコミットする。
argument-hint: "[メッセージの補足]"
disable-model-invocation: true
allowed-tools: Bash(git status *), Bash(git diff *), Bash(git log *), Bash(git branch *), Bash(git add *), Bash(git commit *)
---

# コミット

## 現在の状態

- ブランチ: !`git branch --show-current`
- 変更: !`git status --short`
- 直近のコミット: !`git log --oneline -5`

## 手順

1. ブランチが `main` なら中止し、`git switch -c <type>/<topic>` を提案する。
2. `git diff` と `git diff --staged` で差分を読む。無関係な変更が混ざっていたら、分けるかどうか確認する。
3. メッセージを作る: `<type>(<scope>): <summary>`（英語、命令形、72文字以内、末尾のピリオドなし）。必要なら空行の後に本文で「なぜ」を書く。補足: $ARGUMENTS
4. ファイルを指定して `git add <files>` し、`git commit` する（`git add -A` や `git add .` は使わない）。
5. pre-commit などのフックで失敗したら、原因を直してからもう一度コミットする（`--no-verify` と `--amend` は使わない）。
