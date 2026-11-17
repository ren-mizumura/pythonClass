from PIL import Image, ImageDraw
 
image = Image.open("img/sample_image.png")
im = image.resize((400,300))
 
draw = ImageDraw.Draw(im)
 
draw.rectangle((200, 100, 300, 200), fill=None, outline=(255, 0, 0))

im.save("img/drawn-image.png")