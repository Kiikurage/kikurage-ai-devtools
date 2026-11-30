# memory プラグインのテスト

テストケース一つが、記憶の扱い方（`../MEMORY.md`）の仕様の一項目になる。テストケースには通し番号（T001, T002, …）を振り、一つのテストケースは一つのことだけを調べる。

テストケースごとのディレクトリに、次を置く。

- `case.yaml`：仕様（`description`）、新しいセッションに渡す発言、使える道具、採点
- `scaffold.sh`：`assets/` を作業ディレクトリへコピーして `git init` する
- `assets/`：作業ディレクトリにするダミーのプロジェクト。テストケースごとに、言語も分野も違うものにする
- `history.jsonl`：会話の途中を調べるテストケースだけ。前のターンまでの会話で、`case.yaml` の `context.history_file` から指し、`--resume` で再開させる

## 走らせる

`claude plugin eval` で走らせる。プラグインを有効にした新しいセッションが、一時ディレクトリで動く。

```sh
cd memory-plugin
claude plugin eval . --scaffold --trust-plugin --no-publish --ablation none \
  --allow-tools Write Edit 'Bash(date:*)' 'Bash(ls:*)'
```

- 一つだけ走らせるときは `--case T001` を足す
- `--scaffold` が無いと `scaffold.sh` が走らず、空の作業ディレクトリで動く
- `case.yaml` の `allowed_tools` の道具は、`--allow-tools` でも許さないと使えない
- Bash を許すには、Bash を閉じ込めるサンドボックスの `bubblewrap` と `socat` が要る。無いと、Bash を許したテストケースは走らずに断られる
- 結果は `tests/results/` に出る。git には入れない
