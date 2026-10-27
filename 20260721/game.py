import pgzrun

WIDTH = 500
HEIGHT = 500

alien = Actor('alien')   # Actorクラスを使って画像を表示
alien.pos = 100, 100


def draw():
    screen.clear()
    # screen.blit('alien', (10, 10))   # blit()の画像の表示
    for y in range(10):
        for x in range(10):
            screen.blit('ground', (64 * x, 64 * y))
    alien.draw()
    
def update():
    # alien.left += 10   # 毎フレーム右へ2ピクセル移動

    if keyboard[keys.D] == True:
        alien.left += 5
    if keyboard[keys.A] == True:
        alien.left -= 5
    if keyboard[keys.W] == True:
        alien.top -= 5
    if keyboard[keys.S] == True:
        alien.top += 5


    if alien.left > WIDTH:   # 右端を超えたら左端に戻す
        alien.right = 0
    if alien.right < 0:      # 左端を超えたら右端に戻す
        alien.left = WIDTH


pgzrun.go()