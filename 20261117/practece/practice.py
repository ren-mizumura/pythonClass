from PIL import Image, ImageDraw

image = Image.open("img/mh4g.jpg")
width = image.size[0]
height = image.size[1]

image.resize((800, 800)).save("img/expand.jpg")
image.resize((300, 300)).save("img/reduction.jpg")
image.transpose(Image.Transpose.FLIP_LEFT_RIGHT).save("img/mirror.jpg")

draw = ImageDraw.Draw(image)

draw.ellipse((100, 100, 200, 200), fill=(255, 0, 0), outline=(0, 0, 0))

image.save("img/drawn-image.jpg")
