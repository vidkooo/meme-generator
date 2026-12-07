from PIL import Image, ImageDraw, ImageFont, ImageOps
import os

def generate_meme(filepath, zgoraj, spodaj, output):
    image = Image.open(filepath)
    image = ImageOps.exif_transpose(image).convert("RGB")
    draw = ImageDraw.Draw(image)
    font_size = image.width // 15
    font = ImageFont.truetype("fonts/impact.ttf", size=font_size)
    zgoraj_width = draw.textlength(zgoraj, font=font)
    spodaj_width = draw.textlength(spodaj, font=font)
    image_width = image.width
    image_height = image.height
    x_zgoraj = (image_width-zgoraj_width) // 2
    y_zgoraj = 10
    x_spodaj = (image_width-spodaj_width) // 2
    y_spodaj = (image_height-font_size-10)
    draw.text((x_zgoraj, y_zgoraj), zgoraj, font=font, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0,0,0))
    draw.text((x_spodaj, y_spodaj), spodaj, font=font, fill=(255, 255, 255), stroke_width=4, stroke_fill=(0,0,0))

    image.save(output)