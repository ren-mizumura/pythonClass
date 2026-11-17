from PIL import Image

image = Image.open("img/sample_image.png")

# 1ビット白黒
# image.convert("1").save("img/1_1-bit-pixels.png")
# 8ビット/256階調グレースケール
# image.convert("L").save("img/L_8-bit-grayscale.png")
# 8ビット/256階調カラー
# image.convert("P").save("img/P_8-bit-colors.png")

# (376,232)から(2376,1832)で切り抜き
# image.crop((376, 232, 2376, 1832)).save("img/crop.png")

# 30度回転
# image.rotate(30, expand=True).save("img/rotate.png")

# リサイズ
# image.resize((2000, 1500)).save("img/resize.png")

# リサイズ、切り取り、ペースト
im = image.resize((2000, 1500))
cropim = im.crop((500, 350, 1500, 1150))
im.paste(cropim, (0, 0))
im.save("img/crop-paste.png")

# 画像の横幅、高さの取得
width = image.size[0]
height = image.size[1]
# print(f"width: {width}, height: {height}")