import pgzrun

WIDTH = 400
HEIGHT = 400

def draw():
    screen.fill((0, 0, 0))
    screen.draw.text("Hello, Pygame Zero!", (50, 30), color="orange")
    screen.draw.text("SCORE: 0", (50, 80), color=(255, 255, 0), fontsize=28)

    score = 100
    name = "Player"
    screen.draw.text(f"名前: {name}, スコア: {score}", (50, 130), color=(255, 255, 255), fontsize=28)  # 出力: 名前: Player, スコア: 100


pgzrun.go()