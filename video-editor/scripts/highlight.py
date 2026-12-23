"""highlight.py video shapes.json out.mp4 [checkdir]. Coordinates are in a 640-wide space."""
import json, math, os, sys, tempfile
from PIL import Image, ImageDraw
from common import ENC, ff, fresh, info
src, spec, out = sys.argv[1:4]; fresh(src, out)
checks = sys.argv[4] if len(sys.argv) > 4 else "checks"
dur, W, H = info(src)
S = 2 * W / 640  # draw at twice the video size, then downsample for smooth edges
RED, WHITE = (255, 77, 46, 255), (255, 255, 255, 235)

def stroke(d, pts):
    pts = [(x * S, y * S) for x, y in pts]
    for colour, width in ((WHITE, 3.7 * S), (RED, 2 * S)):
        d.line(pts, fill=colour, width=round(width), joint="curve")
        for x, y in (pts[0], pts[-1]):
            d.ellipse((x - width / 2, y - width / 2, x + width / 2, y + width / 2), fill=colour)

def box(d, x0, y0, x1, y1):
    r = min(8, (x1 - x0) / 2, (y1 - y0) / 2); p = []
    for cx, cy, a in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        p += [(cx + r * math.cos(math.radians(a + i * 10)), cy + r * math.sin(math.radians(a + i * 10))) for i in range(10)]
    stroke(d, p + p[:2])

def oval(d, x0, y0, x1, y1):
    stroke(d, [((x0 + x1) / 2 + (x1 - x0) / 2 * math.cos(math.radians(a)),
                (y0 + y1) / 2 + (y1 - y0) / 2 * math.sin(math.radians(a))) for a in range(0, 367, 3)])

def arrow(d, x0, y0, x1, y1):
    a = math.atan2(y1 - y0, x1 - x0)
    left, right = [(x1 - 11 * math.cos(a + s), y1 - 11 * math.sin(a + s)) for s in (.5, -.5)]
    stroke(d, [(x0, y0), (x1, y1)]); stroke(d, [left, (x1, y1), right])

A = json.load(open(spec)); draw = {"box": box, "oval": oval, "arrow": arrow}
with tempfile.TemporaryDirectory() as tmp:
    inputs, f, last = [], [], "0:v"
    for i, h in enumerate(A):
        a, b = h["start"], min(h["end"], dur)
        im = Image.new("RGBA", (2 * W, 2 * H)); d = ImageDraw.Draw(im)
        for kind, *xy in h["shapes"]: draw[kind](d, *xy)
        im.resize((W, H), Image.LANCZOS).save(f"{tmp}/{i}.png")
        inputs += ["-loop", "1", "-framerate", "30", "-t", b + 0.1, "-i", f"{tmp}/{i}.png"]
        f.append(f"[{i + 1}:v]format=rgba,fade=t=in:st={a}:d=0.2:alpha=1,fade=t=out:st={b - 0.2}:d=0.2:alpha=1[p{i}];"
                 f"[{last}][p{i}]overlay=eof_action=pass:enable='between(t,{a},{b})'[o{i}]")
        last = f"o{i}"
    ff("-i", src, *inputs, "-filter_complex", ";".join(f), "-map", f"[{last}]", "-map", "0:a", *ENC, "-c:a", "copy", out)

os.makedirs(checks, exist_ok=True)
th = round(640 * H / W)
for name, at in (("start", lambda h: h["start"] + 0.35), ("end", lambda h: min(h["end"], dur) - 0.35)):
    g = Image.new("RGB", (1920, th * ((len(A) + 2) // 3)))
    for i, h in enumerate(A):
        ff("-ss", at(h), "-i", out, "-frames:v", "1", "-vf", f"scale=640:{th}", f"{checks}/one.png")
        g.paste(Image.open(f"{checks}/one.png"), (i % 3 * 640, i // 3 * th))
    g.save(f"{checks}/{name}.png")
os.remove(f"{checks}/one.png")
print(out, f"{dur:.1f}s")
