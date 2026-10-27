import pgzrun

WIDTH = 800
HEIGHT = 400

def draw():

    screen.fill((255, 255, 255))  # Red, Green, Blue
    screen.draw.line((50, 50), (100, 100), (0, 0, 0))
    screen.draw.circle((100,100), 50, (0, 255, 0))   # ((中心x, 中心y), 半径, (r, g, b)

    screen.draw.filled_circle((150, 100), 30, (0, 0, 255))
    screen.draw.rect(Rect((200, 200), (300, 150)), (255, 255, 0))
    screen.draw.filled_rect(Rect((400, 50), (200, 300)), (255, 0, 255))

pgzrun.go()