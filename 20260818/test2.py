import pgzrun


WIDTH = 400
HEIGHT = 400

score = 0

def draw():
    screen.fill((0, 0, 0))
    screen.draw.text(f"スコア: {score}", (10, 10), color="white", fontsize=28)

def update():
    # global 宣言：update() の中で関数の外にある変数を書き換えるには global 変数名 が必要です。
    global score
    score += 1   # 毎フレームスコアが増える

pgzrun.go()