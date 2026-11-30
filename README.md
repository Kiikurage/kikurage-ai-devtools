# kikurage-ai-devtools

kikurage の Claude Code 用プラグインを並べたマーケットプレイス。

## プラグイン

| 名前 | 場所 | 内容 |
|---|---|---|
| `kikurage-ai-devtools` | [`plugins/kikurage-ai-devtools`](plugins/kikurage-ai-devtools/README.md) | 画像の拡大・比較、JS/TS の決まりのスキル、作業方針の注入 |
| `japanese-reply` | [`plugins/japanese-reply`](plugins/japanese-reply/README.md) | Claude の返答が英語だったら、日本語で書き直させる |
| `memory` | [`plugins/memory`](plugins/memory/README.md) | プロジェクトの `.memory/` に作業の記憶を書き、セッションをまたいで使う |

## インストール

```
/plugin marketplace add Kiikurage/kikurage-ai-devtools
/plugin install <プラグイン名>@kikurage-ai-devtools
```

## 構成

- `.claude-plugin/marketplace.json`：マーケットプレイスの定義。並べるプラグインと、その置き場を書く
- `plugins/<プラグイン名>/`：プラグイン一つ分。中に `.claude-plugin/plugin.json` を持つ
- `scripts/`：開発用のスクリプト。プラグインには含めない

プラグインを足すときは、`plugins/` にディレクトリを作り、`marketplace.json` の `plugins` に `"source": "./plugins/<プラグイン名>"` で並べる。

## 開発の作法

このマシンには、ローカルのリポジトリをマーケットプレイスとして登録して入れてある。

```sh
claude plugin marketplace add /Users/kikurage/workspace/kikurage-ai-devtools
claude plugin install <プラグイン名>@kikurage-ai-devtools --scope user
```

ローカルのパスで登録したマーケットプレイスのプラグインは、キャッシュにコピーされず、このリポジトリから直接読み込まれる。
リポジトリを編集したら、Claude Code を起動し直すか、起動中のセッションで `/reload-plugins` を実行すれば反映される。`version` を上げる必要はない。
`marketplace.json` でプラグインの置き場を変えたときは、`claude plugin marketplace update kikurage-ai-devtools` で登録を読み直す。

インストールせずに一度だけ試すなら、`claude --plugin-dir /Users/kikurage/workspace/kikurage-ai-devtools/plugins/<プラグイン名>` でも読み込める。

### バージョンの付け方

版は、プラグインごとに `plugins/<プラグイン名>/.claude-plugin/plugin.json` の `version` に書く。
形式は `x.y.z` だが、semver の意味づけには従わない。

- `main` にマージする版は常に `x.0.0`。マージするたびにメジャーを上げて `(x+1).0.0` にする
- フィーチャーブランチで GitHub 経由のインストールを試すときは、マイナーを上げる（`x.1.0`、`x.2.0`、…）。GitHub から入れたプラグインは `version` ごとにキャッシュされるので、上げないと更新されない
- ローカルで試すだけなら上げなくてよい
- パッチ（`z`）は使わない
