"""Render SVG/HTML files to PNG with headless Edge (no extra installs). Usage: python render.py file1.svg [file2 ...]  -> ../png/<name>.png"""
import sys, re, subprocess
from pathlib import Path

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = Path(__file__).resolve().parent.parent / "png"; OUT.mkdir(exist_ok=True)

for f in sys.argv[1:]:
    p = Path(f).resolve(); txt = p.read_text(encoding="utf-8")
    m = re.search(r'width="(\d+)" height="(\d+)"', txt) if p.suffix == ".svg" else None
    w, h = (int(m.group(1)), int(m.group(2))) if m else (1600, 1000)
    if p.suffix == ".html":
        mm = re.search(r"<!--size (\d+)x(\d+)-->", txt); w, h = (int(mm.group(1)), int(mm.group(2))) if mm else (w, h)
    out = OUT / (p.stem + ".png")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                    f"--window-size={w},{h}", f"--screenshot={out}", p.as_uri()], capture_output=True, timeout=60)
    print(out.name, "ok" if out.exists() else "FAILED")
