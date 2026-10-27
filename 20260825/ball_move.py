import pgzrun
import random

WIDTH = 400
HEIGHT = 400

class Ball:
    def __init__(self, x, y, speedx, speedy, color):
        self.x = x
        self.y = y
        self.speedx = speedx
        self.speedy = speedy
        self.color = color
        self.radius = 20

    def move(self):
        self.x += self.speedx
        self.y += self.speedy
        # 壁で跳ね返る
        if self.x < 20 or self.x > WIDTH - 20:
            self.speedx *= -1
        if self.y < 20 or self.y > HEIGHT -20:
            self.speedy *= -1

    def display(self):
        screen.draw.filled_circle((self.x, self.y), self.radius, self.color)

# ball1 = Ball(200, 200, 3, 2, (255, 100, 0))
# ball2 = Ball(100, 200, -4, 3, (100, 0, 255))
# ball3 = Ball(200, 100, 1, 3, (0, 255, 100))

balls = [Ball(random.randint(100,300),
              random.randint(100,300),
              random.randint(-5,5),
              random.randint(-5,5),
              (random.randint(0,255), random.randint(0,255), random.randint(0,255))
              )
            for x in range(20)]

def draw():
    screen.fill((0, 0, 0))
    # ball1.display()
    # ball2.display()
    # ball3.display()
    for b in balls:
        b.display()

def update():
    # ball1.move()
    # ball2.move()
    # ball3.move()
    for b in balls:
        b.move()

pgzrun.go()