from bs4 import BeautifulSoup
import requests

# URL指定
url = "https://yahoo.co.jp/"

# Responseオブジェクト生成
response = requests.get(url)

# 文字化け防止
response.encoding = response.apparent_encoding

# BeautifulSoupオブジェクト生成
soup = BeautifulSoup(response.text, "html.parser")


# li要素を全取得し、textでレスポンスの内容を抽出
result = soup.find_all("article")
text = [x.text for x in result]
print(text)