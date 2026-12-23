#!/bin/bash
set -e
C=~/.cache/polish-screen-recording; mkdir -p "$C"; cd "$C"
# uv supplies Python 3.12: the speech libraries do not build on very new Pythons
command -v uv >/dev/null && UV=uv || { [ -x boot/bin/uv ] || { python3 -m venv boot; boot/bin/pip -q install uv; }; UV="$C/boot/bin/uv"; }
[ -x venv/bin/python ] || "$UV" venv -q -p 3.12 venv
"$UV" pip install -q -p venv/bin/python faster-whisper kokoro-onnx soundfile pillow imageio-ffmpeg numpy
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kokoro.onnx ] || { curl -sfL -o k.part $B/kokoro-v1.0.onnx && mv k.part kokoro.onnx; }
[ -f voices.bin ] || { curl -sfL -o v.part $B/voices-v1.0.bin && mv v.part voices.bin; }
echo ready
