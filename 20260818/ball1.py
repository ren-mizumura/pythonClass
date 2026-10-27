import pgzrun

WIDTH = 400
HEIGHT = 400

# ボールの変数
ball_x = 0
ball_y = 100
ball_r = 25
ball_speedx = 2
ball_speedy = 2

# バー（プレイヤー）の変数
bar_x = 160
bar_y = 300
bar_w = 80
bar_h = 30

def draw():
    screen.fill((0, 0, 0))
    screen.draw.filled_circle((ball_x, ball_y), ball_r, (255, 0, 0))
    screen.draw.filled_rect(Rect((bar_x, bar_y), (bar_w, bar_h)), (0, 255, 0))

def update():
    global ball_x, ball_y, ball_speedx, ball_speedy

    # ボールの移動
    ball_x += ball_speedx
    ball_y += ball_speedy

    # ボールとバーの衝突判定
    if ball_y + ball_r > bar_y:
        if bar_x <= ball_x <= bar_x + bar_w:
            ball_speedy *= -1

pgzrun.go()