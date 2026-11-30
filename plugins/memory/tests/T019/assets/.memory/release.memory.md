---
summary: リリースの手順。バージョンの上げ方、CHANGELOG、タグ
---

# リリース

1. `VERSION` と `main.go` の `version` を、同じ値に上げる
2. `CHANGELOG.md` の「未リリース」を、新しいバージョンの節に書き直す。書き方は [changelog-style.memory.md](docs/changelog-style.memory.md)
3. タグ `v<バージョン>` は、ユーザーが確かめてから打つ。エージェントは打たない
