from PIL import Image, ImageDraw

# 画像生成
im = Image.new('RGB', (500, 300), (128, 128, 128))
draw = ImageDraw.Draw(im)

# 画像の中に新たに描画
draw.rectangle((100, 100, 200, 200), fill=(0, 192, 192), outline=(255, 255, 255))
draw.ellipse((100, 100, 200, 200), fill=(255, 0, 0), outline=(0, 0, 0))
draw.line((350, 200, 450, 100), fill=(255, 255, 0), width=10)

im.save("img/draw.png")
