from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from IPython.display import Image, display
import os, subprocess
from bs4 import BeautifulSoup
import requests

options = webdriver.ChromeOptions()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1280,900")

# service = ChromeService(
#     executable_path="/usr/local/bin/chromedriver",
#     service_args=["--verbose"]
# )

# driver = webdriver.Chrome(service=service, options=options)
driver = webdriver.Chrome(options=options)

url = 'https://www.yahoo.co.jp/'
driver.get(url)




# 以下のコードは、開いたウェブページ（Yahoo! JAPAN）のHTMLを読み取り、そこに含まれる画像を最大10枚抽出してパソコンに保存する処理を行っています。

# Seleniumが現在開いているページのHTMLデータをまるごと取得し、文字化けを防ぐために「UTF-8」という文字コードに変換しています。
data = driver.page_source.encode('utf-8')

# 取得したHTMLデータを、Pythonで構造を解析・検索しやすくするために「BeautifulSoup」というツールに読み込ませています。
soup = BeautifulSoup(data,'html.parser')

# 解析したHTMLの中から、画像を表示するための <img> タグを探し出します。
# limit=10 を指定しているため、上から順に最初に見つかった10件だけを取得して images というリストに格納します。
images = soup.find_all("img", limit=10)

# 画像のダウンロードと保存（繰り返し処理）
# 取得した10件の画像データに対して、1件ずつ順番に処理を行います。
# start=1 を指定しているため、変数 i には 1, 2, 3... と連番が割り当てられます。
for i,img in enumerate(images, start=1):
  
  # それぞれの画像タグの中から、実際の画像ファイルの場所を示すURL（src 属性）を取り出します。
  src  = img.get("src")

  # requests という別の通信用ツールを使い、取り出した画像URLにアクセスしてデータを実際にダウンロードします。
  responce = requests.get(src)

  # ウンロードした画像を保存するための空ファイルを作成して開きます。
  # ファイル名は 1.jpg, 2.jpg のようにループの連番になり、"wb"（画像などを扱うためのバイナリ書き込みモード）で開きます。
  # with open("{}.jpg".format(i), "wb") as f:
  # 今の書き方
  with open(f"{i}.jpg", "wb") as f:

    # 作成したファイルに、ダウンロードした画像の中身（content）を書き込んで保存します。
    f.write(responce.content)