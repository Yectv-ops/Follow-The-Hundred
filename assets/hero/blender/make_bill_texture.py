"""Draws a stylised (not real-currency) $100 bill texture used by the Blender hero renders."""
import sys
from PIL import Image, ImageDraw, ImageFont

GREEN = (14, 92, 58)
PAPER = (207, 224, 207)
SLICE3 = (191, 217, 198)


def draw(out: str, font_path: str) -> None:
    W, H = 2048, 872
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W - 40, H - 40], outline=GREEN, width=28)
    d.rectangle([90, 90, W - 90, H - 90], outline=GREEN, width=6)
    for i in range(0, W, 36):  # fine guilloche-like lines
        d.line([(i, 90), (i + 200, H - 90)], fill=(190, 210, 192), width=2)
    d.ellipse([W / 2 - 250, H / 2 - 250, W / 2 + 250, H / 2 + 250], fill=SLICE3, outline=GREEN, width=8)
    big = ImageFont.truetype(font_path, 240)
    huge = ImageFont.truetype(font_path, 320)
    d.text((140, 110), "100", font=big, fill=GREEN)
    d.text((W - 640, H - 380), "100", font=big, fill=GREEN)
    d.text((W / 2, H / 2), "$", font=huge, fill=GREEN, anchor="mm")
    im.save(out)


if __name__ == "__main__":
    draw(sys.argv[1], sys.argv[2])
