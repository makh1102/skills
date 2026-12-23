import os, re, subprocess
import numpy as np, imageio_ffmpeg
CACHE = os.path.expanduser("~/.cache/polish-screen-recording")
FF = imageio_ffmpeg.get_ffmpeg_exe()

def ff(*args):
    subprocess.run([FF, "-v", "error", "-y", *map(str, args)], check=True)

def info(path):
    """(duration seconds, width, height)"""
    t = subprocess.run([FF, "-hide_banner", "-i", path], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", t).groups()
    w, ht = re.search(r"Video:.*?, (\d{2,5})x(\d{2,5})", t).groups()
    return int(h) * 3600 + int(m) * 60 + float(s), int(w), int(ht)

def pcm(path, rate=16000):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def fresh(src, out):
    assert os.path.abspath(src) != os.path.abspath(out), "output would overwrite the input"

ENC = ["-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
