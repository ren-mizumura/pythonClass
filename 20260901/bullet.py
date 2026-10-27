import pgzrun
import random
import math

WIDTH = 400
HEIGHT = 400

class Bullet:
    def __init__(self, posx, posy, speedx, speedy, color_val):
        self.posx = posx
        self.posy = posy
        self.speedx = speedx
        self.speedy = speedy
        self.color_val = color_val

    def move(self):
        self.posx += self.speedx
        self.posy += self.speedy

    def display(self):
        screen.draw.filled_circle((self.posx, self.posy), 10, self.color_val)

bullet_list = []

def draw():
    global bullet_list
    screen.clear()
    # bullet_list.append(Bullet(WIDTH / 2, HEIGHT / 2,
    #                            random.randint(-3, 3),
    #                            random.randint(-3, 3),
    #                            (255, 0, 0)))

    direction = 0
    for i in range(8):
        sx = math.sin(direction) * 2
        sy = math.cos(direction) * 2
        bullet_list.append(Bullet(WIDTH / 2, HEIGHT / 2, sx, sy, (0, 255, 255)))
        direction += 2 * math.pi / 8   # 45度ずつ回転

    for bullet in bullet_list:
        bullet.display()

def update():
    global bullet_list
    for bullet in bullet_list:
        bullet.move()
    # 画面外の弾を削除
    bullet_list = [b for b in bullet_list
                   if 0 <= b.posx <= WIDTH and 0 <= b.posy <= HEIGHT]

pgzrun.go()