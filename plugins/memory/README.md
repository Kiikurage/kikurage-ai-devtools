# memory

プロジェクトの `.memory/` に作業の記憶を書き、セッションをまたいで使うプラグイン。
ネイティブでサポートされているmemoryが信用ならなかったので作った。

現状は効率を考慮していないため以下のような問題点があり得る

- 返答が遅くなる
- トークン消費が激しくなる

compaction limitを意図的に小さく設定したり、各ターンcompactionを行うような運用を想定している

```
/plugin install memory@kikurage-ai-devtools
```

## 中身

場所は、このディレクトリ（プラグインのルート）からのパス。

| 種類 | 場所 | 内容 |
|---|---|---|
| 記憶の扱い方 | `MEMORY.md` | 何を書くか、置き場、いつ書くか、いつ読むか、書き方と報告 |
| フック（SessionStart） | `hooks/memory-context.sh` | `MEMORY.md` と、プロジェクトの `.memory/` 直下の `*.memory.md` の `summary:` の一覧をコンテキストに入れる |
| フック（UserPromptSubmit） | `hooks/turn-start.sh` | ターンの始めに、会話の記憶を今の発言に合わせるよう促す |
| フック（Stop） | `hooks/turn-end.sh` | ターンの終わりに一度だけ止め、会話の記憶にこのターンの結果が反映されているかを確かめさせる |
| テスト | `tests/` | `MEMORY.md` の仕様を一項目ずつ調べるテストケース（`claude plugin eval` で走らせる）。書き方と走らせ方は `tests/README.md` |

## 制限

- フックは `sh` で動く。`jq` は要らない
