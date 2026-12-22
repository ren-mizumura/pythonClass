from doctest import debug
from app.app import app

# このファイルを直接実行したときだけ、中の処理を動かす
if __name__ == "__main__":
  # サーバー起動
  app.run(debug=True)