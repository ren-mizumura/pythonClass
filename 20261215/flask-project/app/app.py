from flask import Flask, render_template, request

app = Flask(__name__)

# 活動内容のリスト
activities = ["ゲーム制作", "Webアプリ制作", "プログラミングコンテスト"]

# 「/」にアクセスが来たら、文字を返す
@app.route("/")
def hello():
  return "Hello World!"

# ページを見るとき（GET）
@app.route("/index")
def index():
  return render_template("index.html")