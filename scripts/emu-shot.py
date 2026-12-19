#!/usr/bin/env python3
"""Screenshots of a test emulator, side by side in one PNG.

Usage: scripts/emu-shot.py OUT.png STEP...
Each STEP is a shell command run before its screenshot ("" = none).
Serial from $EMU (default emulator-5554).
"""
import io, os, subprocess, sys, time
from PIL import Image

ADB = [os.path.expanduser(os.environ.get("ADB", "~/Android/Sdk/platform-tools/adb")), "-s", os.environ.get("EMU", "emulator-5554")]

out, imgs = sys.argv[1], []
for step in sys.argv[2:]:
    if step:
        subprocess.run(step, shell=True)
    time.sleep(1.5)
    png = subprocess.run(ADB + ["exec-out", "screencap", "-p"], capture_output=True).stdout
    imgs.append(Image.open(io.BytesIO(png)))
w, h = imgs[0].size
sheet = Image.new("RGB", (w * len(imgs), h), "white")
for i, im in enumerate(imgs):
    sheet.paste(im, (i * w, 0))
scale = min(1.0, 2000 / sheet.size[0])
sheet.resize((int(sheet.size[0] * scale), int(h * scale))).save(out)
