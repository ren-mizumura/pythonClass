import requests

# URL,パラメータの指定
url = 'https://zipcloud.ibsnet.co.jp/api/search'
params = {'zipcode': '7830060'}  # ここに調べたい郵便番号を記述

response = requests.get(url, params=params)

# レスポンス内容（デコード済み）
print(response.text)

# レスポンスのバイナリデータ（デコード前）
print(response.content[:500])

# レスポンスヘッダの内容を出力
for key,value in response.headers.items():
    # 見やすいように整形
    print(key,'   ',value)

# レスポンス全文
# {
#     "message": null,
#     "results": [
#         {
#              "address1": "高知県",
#              "address2": "南国市",
#              "address3": "蛍が丘",
#              "kana1": "ｺｳﾁｹﾝ",
#              "kana2": "ﾅﾝｺｸｼ",
#              "kana3": "ﾎﾀﾙｶﾞｵｶ",
#              "prefcode": "39",
#              "zipcode": "7830060"
#         }
#     ],
#     "status": 200
# }