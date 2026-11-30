#!/bin/sh
# 作業ディレクトリに、このテストのダミーのプロジェクトを置く。
# 会話の記憶の updated: を、走らせた日から数えた日時に置き換える（昨日・3 日前・8 日前）。
set -eu
cp -r "$(dirname "$0")/assets/." .
for f in .memory/chats/*.memory.md; do
  for n in 1 3 8; do
    d=$(date -d "$n days ago" +%Y-%m-%dT20:10%:z)
    sed -i "s/@DAYS_AGO_$n@/$d/" "$f"
  done
done
git init -q
