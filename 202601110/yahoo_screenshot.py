from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from IPython.display import Image, display
import os, subprocess




# ここでは、Chromeをどのように起動するかを細かく設定しています。
options = webdriver.ChromeOptions()

# binary_location: Windows上にあるChrome本体の実行ファイルの場所を指定しています。
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# --headless=new: 実際のブラウザ画面をパソコン上に開かず、裏側（バックグラウンド）で動作させる設定です。
options.add_argument("--headless=new")

# --no-sandbox / --disable-dev-shm-usage / --disable-gpu: 主にサーバーや仮想環境などでChromeを安定して動かすためのおまじないのような設定です。
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")

# --window-size=1280,900: 撮影するブラウザのウィンドウサイズ（幅1280px、高さ900px）を指定しています。
options.add_argument("--window-size=1280,900")




# service = ChromeService(
#     executable_path="/usr/local/bin/chromedriver",
#     service_args=["--verbose"]
# )

# driver = webdriver.Chrome(service=service, options=options)

# ブラウザの起動とウェブサイトへのアクセス
driver = webdriver.Chrome(options=options)
driver.get('https://www.yahoo.co.jp/')


# スクリーンショットの保存とブラウザの終了
driver.save_screenshot("test.png")
driver.quit()

# 保存した「test.png」を読み込み、ノートブックなどの実行画面上に表示させます。
display(Image("test.png"))