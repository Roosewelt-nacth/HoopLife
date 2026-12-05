"""Grainy-glow identity posters for the round 11 marks (the presentation language of the user's references, in HoopLife's
black / red / ash). Backgrounds are generated (blurred light shapes + film grain), never photos. Output: ../posters/*.png"""
from pathlib import Path
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent; PNG = ROOT / "png"; OUT = ROOT / "posters"; OUT.mkdir(exist_ok=True)
FONT = Path(__file__).resolve().parents[4] / "video-studio" / "02_templates" / "fonts" / "_static" / "JetBrainsMono-Medium.ttf"
rng = np.random.default_rng(7)


def blob(img, cx, cy, rx, ry, col, a=1.0):
    m = np.zeros(img.shape[:2], np.float32); cv2.ellipse(m, (int(cx), int(cy)), (int(rx), int(ry)), 0, 0, 360, 1.0, -1)
    img[:] = img * (1 - m[..., None] * a) + np.array(col, np.float32) * m[..., None] * a


def finish(img, blur, grain=16, vig=0.55):
    img = cv2.GaussianBlur(img, (0, 0), blur)
    h, w = img.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2); img *= (1 - vig * np.clip(d - 0.35, 0, 1)[..., None])
    img += rng.normal(0, grain, (h, w, 1)).astype(np.float32)          # monochrome film grain
    return np.clip(img, 0, 255).astype(np.uint8)


def bg_door(w, h):            # dark room, ember floor glow, pale court-light shaft
    img = np.full((h, w, 3), (12, 11, 12), np.float32)
    blob(img, w * 0.5, h * 1.05, w * 0.75, h * 0.32, (120, 22, 24))
    blob(img, w * 0.5, h * 0.50, w * 0.13, h * 0.33, (150, 148, 142), 0.75)
    blob(img, w * 0.42, h * 0.50, w * 0.05, h * 0.30, (70, 68, 66), 0.6)
    return finish(img, 60)


def bg_bands(w, h):           # horizontal light smears: red / black / ash / charcoal
    img = np.zeros((h, w, 3), np.float32)
    bands = [(0.00, (40, 14, 14)), (0.18, (200, 38, 36)), (0.34, (110, 24, 22)), (0.48, (14, 12, 12)), (0.62, (18, 16, 16)),
             (0.76, (138, 134, 126)), (0.88, (70, 66, 62)), (1.00, (24, 22, 22))]
    ys = np.linspace(0, 1, h)
    for c in range(3):
        img[..., c] = np.interp(ys, [b[0] for b in bands], [b[1][c] for b in bands])[:, None]
    wav = (np.sin(np.linspace(0, 3 * np.pi, w)) * h * 0.03).astype(np.float32)          # gentle wobble like a long exposure
    mapx, mapy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); mapy = mapy + wav[None, :]
    img = cv2.remap(img, mapx, np.clip(mapy, 0, h - 1), cv2.INTER_LINEAR)
    img = cv2.GaussianBlur(img, (0, 0), sigmaX=120, sigmaY=18)
    return finish(img, 4, grain=14, vig=0.35)


def bg_spot(w, h):            # black with an off-centre red heat spot and an ash halo
    img = np.full((h, w, 3), (10, 10, 12), np.float32)
    blob(img, w * 0.30, h * 0.30, w * 0.42, h * 0.30, (92, 88, 84), 0.7)
    blob(img, w * 0.72, h * 0.70, w * 0.45, h * 0.35, (170, 30, 30), 0.9)
    blob(img, w * 0.60, h * 0.52, w * 0.20, h * 0.14, (40, 10, 12), 0.8)
    return finish(img, 90, grain=18)


def poster(name, bg_fn, mark, w, h, scale, meta, tag):
    bg = Image.fromarray(bg_fn(w, h)).convert("RGBA")
    m = Image.open(PNG / f"{mark}-white.png").convert("RGBA"); bb = m.getbbox(); m = m.crop(bb)
    tw = int(w * scale); m = m.resize((tw, int(m.height * tw / m.width)), Image.LANCZOS)
    x, y = (w - m.width) // 2, (h - m.height) // 2 - int(h * 0.02); bg.alpha_composite(m, (x, y))
    d = ImageDraw.Draw(bg); f = ImageFont.truetype(str(FONT), max(14, w // 60)); ink = (237, 235, 231, 230); pad = w // 40
    d.multiline_text((pad, h - pad), "HOOPLIFE\n/ IDENTITY", font=f, fill=ink, anchor="ld", spacing=4)
    d.multiline_text((w // 2, h - pad), "ONE COURT. ONE FAMILY.\nCHENNAI, EST. 2026", font=f, fill=ink, anchor="md", align="center", spacing=4)
    d.multiline_text((w - pad, h - pad), tag, font=f, fill=ink, anchor="rd", align="right", spacing=4)
    d.multiline_text((x, y + m.height + pad), meta, font=f, fill=ink, spacing=4)
    bg.convert("RGB").save(OUT / f"{name}.png"); print(name)


if __name__ == "__main__":
    poster("X1-five-poster", bg_door, "X1-five", 1080, 1350, 0.22, "LOGOMARK\nV0.1  FIVE", "FIVE PLAYERS\nONE BALL")
    poster("X2-shoth-poster", bg_bands, "X2-shoth", 1080, 1350, 0.20, "LOGOMARK\nV0.1  SHOT H", "THE ARC\nIS THE BAR")
    poster("X3-hlstep-poster", bg_spot, "X3-hlstep", 1080, 1350, 0.20, "LOGOMARK\nV0.1  HL STEP", "H + L\nONE STEM")
    poster("X2-shoth-wide", bg_spot, "X2-shoth", 1600, 1000, 0.14, "LOGOMARK V0.1", "HOOPLIFE.COMMUNITY")
