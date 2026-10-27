import pgzrun

WIDTH = 400
HEIGHT = 400

class Ball:
    def __init__(self, x, y, color, radius):
        self.x = x
        self.y = y
        self.color = color
        self.radius = radius

    def display(self):
        screen.draw.filled_circle((self.x, self.y), self.radius, self.color)

# インスタンスを作成
ball1 = Ball(100, 100, (255, 0, 0), 20)     # 赤いボール
ball2 = Ball(250, 200, (0, 0, 255), 50)     # 青いボール

def draw():
    screen.fill((0, 0, 0))
    ball1.display()
    ball2.display()

pgzrun.go()