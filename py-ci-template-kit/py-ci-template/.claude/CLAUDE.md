# py-ci-template

uv で管理する Python プロジェクト向けの、ローカル品質チェックと GitHub Actions CI のテンプレート。
ポートフォリオとして公開するため、変更は小さく、説明は短く保つ。

## 進め方: 要求 → 計画 → 実行 → 検証

1. **要求**: 目的や完了条件が曖昧なときは、推測で実装せず先に質問する。
2. **計画**: 複数ファイルにまたがる変更は、`/spec` で `.docs/specs/` に spec を作り、ユーザーの承認を得てから実装する。1ファイルで済む小さな修正は spec 不要。
3. **実行**: spec のタスクを上から1つずつ進め、終わったらチェックを付ける。spec にない変更はしない。
4. **検証**: 「完了」と言う前に `/check` を通す。失敗を残したまま完了と報告しない。

## uv

- コマンドは `uv run <cmd>` で実行する（例: `uv run pytest`）。
- 依存の追加・削除は `uv add` / `uv add --dev` / `uv remove`。`uv.lock` は手で編集しない。

## Git（GitHub Flow）

- `main` に直接コミット・push しない。`main` から `<type>/<topic>` のブランチを切る（例: `feat/ruff`）。
- `<type>` は Conventional Commits と同じ（feat / fix / docs / ci / build / refactor / test / chore）。
- PR は squash merge。PR タイトルがそのまま `main` のコミットメッセージになるため、`<type>(<scope>): <summary>` の英語で書く。
- マージはユーザーが GitHub 上で行う。詳細は `.docs/branch-strategy.md`。

## ドキュメント

- 書くのは README・ADR・spec の3種類だけ（方針は `.docs/README.md`）。
- コードや設定ファイルを読めば分かることは書かない。

## しないこと

- `.env` などの秘密情報を読む・コミットする。
- `--no-verify` などでチェックを回避する。テストの削除や skip、`# type: ignore` で検証を通す。
- 頼まれていないリファクタリングや依存の追加。
