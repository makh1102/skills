"""narrate.py video script.json out.mp4 [voice]   |   narrate.py --sample voice "text" out.wav"""
import json, sys, tempfile
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
from common import CACHE, ENC, ff, fresh, info
tts = Kokoro(f"{CACHE}/kokoro.onnx", f"{CACHE}/voices.bin")
say = lambda text, voice: tts.create(text, voice=voice, lang="en-gb" if voice[0] == "b" else "en-us")
if sys.argv[1] == "--sample":
    x, sr = say(sys.argv[3], sys.argv[2]); sf.write(sys.argv[4], x, sr); sys.exit()
src, spec, out = sys.argv[1:4]; fresh(src, out)
voice = sys.argv[4] if len(sys.argv) > 4 else "af_heart"
S = json.load(open(spec)); end = info(src)[0]
f, audio, start = [], [], 0
for i, s in enumerate(S):
    a = s["at"]; b = S[i + 1]["at"] if i + 1 < len(S) else end
    assert b > a, f"entry {i}: 'at' values must increase and stay inside the video"
    x, sr = say(s["text"], voice)
    target = round(max(len(x) / sr + 0.35, (b - a) * 0.85) * 30) / 30
    y = np.zeros(round(target * sr), np.float32); y[:len(x)] = x[:len(y)]; audio.append(y)
    ratio = target / (b - a)
    print(f"{i}: at {start:.2f}s in output, video speed x{1 / ratio:.2f}" + ("  <- check, large change" if not 0.7 < ratio < 1.5 else ""))
    start += target
    f.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)*{ratio:.5f},fps=30,tpad=stop_mode=clone:stop_duration=1,"
             f"trim=duration={target:.5f},setpts=PTS-STARTPTS[v{i}]")
f.append("".join(f"[v{i}]" for i in range(len(S))) + f"concat=n={len(S)}:v=1:a=0[v]")
with tempfile.TemporaryDirectory() as d:
    sf.write(f"{d}/vo.wav", np.concatenate(audio), sr)
    open(f"{d}/f.txt", "w").write(";".join(f))
    ff("-i", src, "-i", f"{d}/vo.wav", "-/filter_complex", f"{d}/f.txt", "-map", "[v]", "-map", "1:a",
       "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", *ENC, "-c:a", "aac", "-b:a", "160k", out)
print(f"{end:.1f}s -> {info(out)[0]:.1f}s")
