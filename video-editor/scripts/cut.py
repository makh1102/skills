"""cut.py video cuts.json out.mp4"""
import json, sys, tempfile
from common import ENC, ff, fresh, info
src, spec, out = sys.argv[1:4]; fresh(src, out)
dur = info(src)[0]
keep, t = [], 0
for a, b in sorted(json.load(open(spec))):
    if a - t > 0.05: keep.append((t, min(a, dur)))
    t = max(t, b)
if dur - t > 0.05: keep.append((t, dur))
f = []
for i, (a, b) in enumerate(keep):
    fade = max(b - a - 0.02, 0)
    f.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,"
             f"afade=t=in:d=0.015,afade=t=out:st={fade:.3f}:d=0.02[a{i}]")
f.append("".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[v][a];[v]fps=30[vo]")
with tempfile.NamedTemporaryFile("w", suffix=".txt") as g:
    g.write(";".join(f)); g.flush()
    ff("-i", src, "-/filter_complex", g.name, "-map", "[vo]", "-map", "[a]", *ENC, "-c:a", "aac", "-b:a", "160k", out)
print(f"{dur:.1f}s -> {info(out)[0]:.1f}s")
