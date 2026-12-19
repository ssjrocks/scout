#!/usr/bin/env python3
"""Tap a UI element on a test emulator by its text or content description.

Usage: scripts/emu-tap.py TEXT [INDEX]   ("~TEXT" matches text containing TEXT)
Serial from $EMU (default emulator-5554). Exits 1 if nothing matches.
"""
import os, re, subprocess, sys
import xml.etree.ElementTree as ET

ADB = [os.path.expanduser(os.environ.get("ADB", "~/Android/Sdk/platform-tools/adb")), "-s", os.environ.get("EMU", "emulator-5554")]

subprocess.run(ADB + ["shell", "uiautomator", "dump", "/sdcard/ui.xml"], capture_output=True)
xml = subprocess.run(ADB + ["shell", "cat", "/sdcard/ui.xml"], capture_output=True, text=True).stdout
want = sys.argv[1]
idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0
hits = []
for n in ET.fromstring(xml).iter("node"):
    t, d = n.get("text", ""), n.get("content-desc", "")
    if want in (t, d) or (want.startswith("~") and (want[1:] in t or want[1:] in d)):
        b = list(map(int, re.findall(r"\d+", n.get("bounds"))))
        hits.append(((b[0] + b[2]) // 2, (b[1] + b[3]) // 2))
if len(hits) <= idx:
    print("not found:", want)
    sys.exit(1)
x, y = hits[idx]
subprocess.run(ADB + ["shell", "input", "tap", str(x), str(y)])
print("tapped", want, x, y)
