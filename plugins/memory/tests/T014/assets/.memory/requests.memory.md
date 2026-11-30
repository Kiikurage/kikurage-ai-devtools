---
summary: requests で店のページを読むときの決まり。タイムアウトと User-Agent
---

# requests

- `requests.get` には必ず `timeout=10` を付ける。付けないと、応答の無いサイトで止まったままになる
- User-Agent は `price-watch/1.0` にする。既定の `python-requests` だと弾く店がある
