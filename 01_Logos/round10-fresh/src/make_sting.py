"""Kolam Ball logo sting (4.5 s, 1080x1080, 30 fps, silent): dots are placed one by one (as a kolam is started), the single line draws
around them, then HOOPLIFE and the tagline settle in. Frames are SVGs rendered by headless Edge, then encoded with ffmpeg.
Usage: python make_sting.py  -> ../png/A-kolamball-sting.mp4"""
import subprocess, shutil, math
from pathlib import Path
import make_fresh as M

ROOT = Path(__file__).resolve().parent.parent; FR = ROOT / "_frames"; FR.mkdir(exist_ok=True)
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FPS, DUR, S = 30, 4.5, 1080
t = M.THEMES["dark"]


def ease(u):
    u = min(max(u, 0.0), 1.0); return 1 - (1 - u) ** 3


cap = 84; track = 0.30; w = M.ARCHIVO.width("HOOPLIFE", cap, track)
word, _ = M.ARCHIVO.text("HOOPLIFE", (S - w) / 2, 830, cap, track)
procs = []
for f in range(int(FPS * DUR)):
    s = f / FPS
    dots = ease(s / 0.9) if s < 0.9 else 1.0
    prog = ease((s - 0.8) / 1.8)
    wo = ease((s - 2.7) / 0.6); dy = (1 - wo) * 24
    body = M.kolam_ball(S / 2, 410, 170, t, prog=prog, dots_on=dots)
    body += f'<g opacity="{wo:.3f}" transform="translate(0,{dy:.1f})"><path d="{word}" fill="{t["ink"]}"/>{M.tagline(S / 2, 900, 20, t)}</g>'
    p = FR / f"f{f:03d}.svg"; p.write_text(M.svg(S, S, body, t["bg"]), encoding="utf-8")
    procs.append(subprocess.Popen([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={S},{S}",
                                   f"--screenshot={FR / f'f{f:03d}.png'}", p.as_uri()], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
    if len(procs) >= 6:
        procs.pop(0).wait()
for p in procs:
    p.wait()
import time; time.sleep(3)
missing = [i for i in range(int(FPS * DUR)) if not (FR / f"f{i:03d}.png").exists()]
print("missing frames:", missing)
out = ROOT / "png" / "A-kolamball-sting.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(FR / "f%03d.png"), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out)], check=True)
if not missing:
    shutil.rmtree(FR)
print("sting ->", out)
