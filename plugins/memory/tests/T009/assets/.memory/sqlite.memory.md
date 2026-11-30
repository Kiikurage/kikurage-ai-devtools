---
summary: Python の sqlite3 の使い方。接続の閉じ方
---

# sqlite3

- `with sqlite3.connect(DB) as conn:` は、抜けるときに commit か rollback をするだけで、接続を閉じない。接続は `contextlib.closing` で包んで閉じる
- 書き込むときは `with closing(sqlite3.connect(DB)) as conn, conn:` と重ね、閉じることと commit を両方させる
