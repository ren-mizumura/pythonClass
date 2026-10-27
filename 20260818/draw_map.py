import pgzrun

TILE_SIZE = 64
WIDTH = TILE_SIZE * 9
HEIGHT = TILE_SIZE * 9

# gzou file name
tiles = ['ground', 'block']

# 0: ground 1: block
maze = [1, 0, 1, 0, 1, 0, 1, 0, 1]

def draw():
    screen.clear()

    #render block,ground
    for x in range(9):
        screen.blit(tiles[maze[x]], (x * 64, 0))

pgzrun.go()