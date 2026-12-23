"""frames.py video outdir [step=2] [from=0] [to=end]"""
import io, os, subprocess, sys
from PIL import Image, ImageDraw
from common import FF, info
src, out = sys.argv[1:3]
dur, w, h = info(src)
step = float(sys.argv[3]) if len(sys.argv) > 3 else 2
t = float(sys.argv[4]) if len(sys.argv) > 4 else 0
to = float(sys.argv[5]) if len(sys.argv) > 5 else dur
os.makedirs(out, exist_ok=True)
th = round(640 * h / w); tiles = []
while t < min(to, dur - 0.05):
    png = subprocess.run([FF, "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale=640:{th}",
                          "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGB"); d = ImageDraw.Draw(im)
    d.rectangle((0, th - 18, 62, th), fill="black"); d.text((5, th - 15), f"{t:.1f}s", fill="yellow")
    tiles.append(im); t += step
for n in range(0, len(tiles), 8):
    g = Image.new("RGB", (1280, 4 * th))
    for i, im in enumerate(tiles[n:n + 8]):
        g.paste(im, (i % 2 * 640, i // 2 * th))
    g.save(f"{out}/sheet{n // 8 + 1:02}.png"); print(f"{out}/sheet{n // 8 + 1:02}.png")
