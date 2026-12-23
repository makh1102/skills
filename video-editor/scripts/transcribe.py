import sys
from faster_whisper import WhisperModel
from common import pcm
# audio is passed as an array, which avoids PyAV version breakage
segs, _ = WhisperModel("small", compute_type="int8").transcribe(
    pcm(sys.argv[1]), word_timestamps=True, initial_prompt="Um, uh, so, you know, yeah, I, I mean,")
for s in segs:
    print(f"[{s.start:.2f}-{s.end:.2f}] " + " ".join(f"{w.word.strip()}<{w.start:.2f},{w.end:.2f}>" for w in s.words))
