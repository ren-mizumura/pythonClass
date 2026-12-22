from flask import Flask, render_template, request

app = Flask(__name__)

# 活動内容のリスト
activities = ["ゲーム制作", "Webアプリ制作", "プログラミングコンテスト", "基本情報技術者資格　取得", "就活中"]

# 「/」にアクセスが来たら、文字を返す
@app.route("/")
def hello():
  return "Hello World!"

# ページを見るとき（GET）
@app.route("/index")
def index():
  name =  request.args.get("name")
  return render_template("index.html", name=name)

# 追加：フォームが送信されたとき（POST）
@app.route("/index", methods=["POST"])
def post():
    name = request.form["name"]
    # return "こんにちは" + name のように直接返さず、テンプレートの {{ }} を通して表示しましょう。
    return render_template("index.html", name=name, activities=activities)