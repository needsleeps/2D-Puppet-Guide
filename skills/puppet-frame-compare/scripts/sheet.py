"""Contact sheet: python sheet.py OUT.jpg COLS SIZE image1 image2 ...   (needs Pillow)"""
import sys
from PIL import Image, ImageDraw
out, cols, size, files = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
if not files:
    sys.exit("no images given")
sheet = Image.new("RGB", (cols * size, -(-len(files) // cols) * size), "#2A2D34")
for k, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.thumbnail((size, size), Image.LANCZOS)
    x, y = k % cols * size, k // cols * size
    sheet.paste(im, (x + (size - im.width) // 2, y + (size - im.height) // 2))
    ImageDraw.Draw(sheet).text((x + 4, y + 4), f.replace("\\", "/").split("/")[-1], fill="#FF0055")
sheet.save(out, quality=92)
