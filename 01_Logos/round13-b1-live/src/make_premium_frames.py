"""Presentation of B1 PREMIUM: lockup sheet (P1/P2/P3 + wordmark on black and paper, with the original B1 for comparison)
and a premium poster in the references' language. Output ../frames/6_*.png, 7_*.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent; PNG = ROOT / "png"; OUT = ROOT / "frames"
sys.path.insert(0, str(ROOT.parent / "round11-experimental" / "src"))
import make_posters as MP
F = lambda s: ImageFont.truetype(str(MP.FONT), s)
BLACK, PAPER, INK, ASH = (11, 11, 12), (237, 235, 231), (237, 235, 231, 235), (142, 140, 136, 255)


def mk(name, w):
    m = Image.open(PNG / f"{name}.png").convert("RGBA"); m = m.crop(m.getbbox())
    return m.resize((w, int(m.height * w / m.width)), Image.LANCZOS)


def sheet():
    W, H = 2000, 1500; im = Image.new("RGBA", (W, H), BLACK); d = ImageDraw.Draw(im)
    d.rectangle((0, H // 2, W, H), fill=PAPER)
    cols = [("b1-original-white", None, "B1  ORIGINAL"), ("prem-P1-white", "prem-P1-black", "P1  REFINED"),
            ("prem-P2-white", "prem-P2-black", "P2  CONTRAST"), ("prem-P3-white", "prem-P3-black", "P3  SOLID")]
    for i, (wn, bn, lab) in enumerate(cols):
        x = 120 + i * 470; m = mk(wn, 280); im.alpha_composite(m, (x, 150)); d.text((x, 470), lab, font=F(26), fill=INK)
        if bn: m = mk(bn, 280); im.alpha_composite(m, (x, H // 2 + 60)); d.text((x, H // 2 + 375), lab, font=F(26), fill=(60, 60, 60, 255))
    w = mk("prem-word-white", 900); im.alpha_composite(w, (W - 960, 560))
    w = mk("prem-word-black", 900); im.alpha_composite(w, (W - 960, H - 70 - w.height))
    d.text((120, 600), "B1 PREMIUM  /  SAME MARK, MORE CRAFT", font=F(30), fill=INK)
    d.text((120, H - 110), "HOOPLIFE  /  ONE COURT. ONE FAMILY.", font=F(26), fill=(60, 60, 60, 255))
    im.convert("RGB").save(OUT / "6_premium_lockups.png")


def poster():
    W, H = 1080, 1350; im = Image.fromarray(MP.bg_door(W, H)).convert("RGBA"); d = ImageDraw.Draw(im)
    m = mk("prem-P2-white", 230); im.alpha_composite(m, ((W - m.width) // 2, 430))
    w = mk("prem-word-white", 560); im.alpha_composite(w, ((W - w.width) // 2, 760))
    d.text((W // 2, 760 + w.height + 40), "ONE COURT.  ONE FAMILY.", font=F(22), fill=INK, anchor="ma")
    p = W // 36
    d.multiline_text((p, p), "HOOPLIFE\n/ IDENTITY", font=F(22), fill=INK, spacing=5)
    d.multiline_text((W - p, p), "LOGOMARK B1\nV2  PREMIUM", font=F(22), fill=INK, anchor="ra", align="right", spacing=5)
    d.multiline_text((p, H - p), "CHENNAI\nEST. 2026", font=F(22), fill=INK, anchor="ld", spacing=5)
    d.multiline_text((W - p, H - p), "13.08 N\n80.27 E", font=F(22), fill=INK, anchor="rd", align="right", spacing=5)
    im.convert("RGB").save(OUT / "7_premium_poster.png")


if __name__ == "__main__":
    sheet(); poster(); print("ok")
