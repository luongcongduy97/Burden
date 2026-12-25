# One contact sheet out of the preview frames: a row per shot, two shots side by side.
import sys
from PIL import Image, ImageDraw, ImageFont
src, dst, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
tw, th = 330, 186
rows = (len(ids) + 1) // 2
img = Image.new('RGB', (2 * 4 * tw + 20, rows * th), (30, 30, 34)); d = ImageDraw.Draw(img)
for i, s in enumerate(ids):
    x0, y0 = (i % 2) * (4 * tw + 20), (i // 2) * th
    for k in range(4):
        try: im = Image.open(f'{src}/{s}_{k}.jpg').convert('RGB').resize((tw - 2, th - 2), Image.LANCZOS)
        except OSError: continue
        img.paste(im, (x0 + k * tw, y0))
    d.rectangle((x0, y0, x0 + 36, y0 + 14), fill=(0, 0, 0)); d.text((x0 + 4, y0 + 1), s, fill=(255, 220, 120))
img.save(dst, quality=88); print(dst, img.size)
