#!/bin/sh
# ターンの終わりに、会話の記憶をこのターンの結果に合わせるよう促す。
# Stop フックから呼ぶ。止まろうとしたところを一度だけ止め、記憶を確かめさせる。
# 止められたあとの Stop では stop_hook_active が true になるので、そのときは通す。
# jq が無い環境でも動くよう、入力の JSON は grep で見る。

if grep -q '"stop_hook_active"[[:space:]]*:[[:space:]]*true'; then
  exit 0
fi

cat <<'EOF'
{"decision": "block", "reason": "ターンの終わり：このターンでしたこと（進んだ所、決まったこと、残った問題、次にすること）が、この会話の記憶（.memory/chats/ のこの会話のファイル）に反映されているかを確かめる。まだなら書き換え、updated: を date -Iminutes の値に直す。反映済みなら何もしない。どちらの場合も、ユーザーへの返事は書き足さずに終える。"}
EOF
