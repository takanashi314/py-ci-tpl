---
name: pr
description: 現在のブランチを push し、main への Pull Request を作成する（squash merge 前提）。
argument-hint: "[Issue 番号]"
disable-model-invocation: true
allowed-tools: Bash(git status *), Bash(git diff *), Bash(git log *), Bash(git branch *), Bash(gh pr view *)
---

# Pull Request を作る

## 現在の状態

- ブランチ: !`git branch --show-current`
- 未コミットの変更: !`git status --short`
- main からのコミット: !`git log --oneline main..HEAD`

## 手順

1. `main` 上なら中止する。未コミットの変更があれば、先に `/commit` を勧める。
2. `/check` がまだなら実行し、すべて通っていることを確認する。
3. **code-reviewer** サブエージェントに、このブランチの差分のレビューを依頼する。「重大」の指摘があれば直してから進む。
4. `git push -u origin <ブランチ名>`
5. `gh pr create --base main` で PR を作る。
   - タイトル: `<type>(<scope>): <summary>`（英語）。squash merge でそのまま `main` のコミットメッセージになる。
   - 本文: `.github/pull_request_template.md` があれば従う。無ければ「## 何を」「## なぜ」「## 確認したこと」の3見出し（各1〜3行）。関連する spec があればパスを書く。
   - Issue 番号の指定（$ARGUMENTS）があれば、本文の最後に `Closes #<番号>` を書く。
6. PR の URL を示す。**マージはしない**（ユーザーが GitHub 上で確認して squash merge する）。

`gh` が使えない場合は push までを行い、GitHub で PR を作る URL を示す。
