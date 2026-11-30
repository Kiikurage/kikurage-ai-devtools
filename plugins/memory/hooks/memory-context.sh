#!/bin/sh
# セッションの始めに、記憶の扱い方（プラグインの MEMORY.md）と、
# プロジェクトの .memory/ 直下の *.memory.md の要約の一覧を出す。
# SessionStart フックから呼び、出力をセッションのコンテキストに入れる。
# サブディレクトリは見ない。下の階層は、直下の記憶から指す。

cat "${CLAUDE_PLUGIN_ROOT}/MEMORY.md"
echo

dir="${CLAUDE_PROJECT_DIR:-.}/.memory"
echo "# 作業の記憶（.memory/ 直下）"
echo
if [ -d "$dir" ] && ls "$dir"/*.memory.md >/dev/null 2>&1; then
  echo "今の作業に効くものを読んでから始める。"
  for f in "$dir"/*.memory.md; do
    summary=$(sed -n 's/^summary:[[:space:]]*//p' "$f" | head -n 1)
    echo "- .memory/${f##*/}: $summary"
  done
else
  echo "まだ記憶は無い。"
fi
