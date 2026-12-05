"""Style frames for B1 LIVE in the presentation language of the user's references (tiny mark, grainy glowing field, mono
metadata). Sample players/scores are invented placeholders. Output ../frames/*.png"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; PNG = ROOT / "png"; OUT = ROOT / "frames"; OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT.parent / "round11-experimental" / "src"))
import make_posters as MP                                                  # grain-glow backgrounds (bg_door / bg_bands / bg_spot)
FONT = MP.FONT; INK = (237, 235, 231, 235); ASH = (142, 140, 136, 235)
f = lambda s: ImageFont.truetype(str(FONT), s)


def mark(name, w):
    m = Image.open(PNG / f"live-{name}-white.png").convert("RGBA"); m = m.crop(m.getbbox())
    return m.resize((w, int(m.height * w / m.width)), Image.LANCZOS)


def corners(d, W, H, tl, tr, bl, br, s=22):
    p = W // 36
    d.multiline_text((p, p), tl, font=f(s), fill=INK, spacing=5)
    d.multiline_text((W - p, p), tr, font=f(s), fill=INK, anchor="ra", align="right", spacing=5)
    d.multiline_text((p, H - p), bl, font=f(s), fill=INK, anchor="ld", spacing=5)
    d.multiline_text((W - p, H - p), br, font=f(s), fill=INK, anchor="rd", align="right", spacing=5)


def frame_master():
    W, H = 1080, 1350; im = Image.fromarray(MP.bg_door(W, H)).convert("RGBA"); m = mark("master", 240)
    im.alpha_composite(m, ((W - m.width) // 2, (H - m.height) // 2 - 30)); d = ImageDraw.Draw(im)
    d.text((W // 2, (H + m.height) // 2 + 20), "LOGOMARK V1.1  /  B1 LIVE", font=f(22), fill=INK, anchor="ma")
    corners(d, W, H, "HOOPLIFE\n/ IDENTITY", "HL-000\nMASTER PULSE", "ONE COURT.\nONE FAMILY.", "CHENNAI\n13.08 N  80.27 E")
    im.convert("RGB").save(OUT / "1_master.png")


def frame_players():
    W, H = 1080, 1350; im = Image.fromarray(MP.bg_spot(W, H)).convert("RGBA"); d = ImageDraw.Draw(im)
    ps = [("07", "ARUN", "player-07-arun"), ("23", "RAHUL", "player-23-rahul"), ("11", "MEERA", "player-11-meera"),
          ("04", "KAVIN", "player-04-kavin"), ("30", "DIVYA", "player-30-divya"), ("00", "HOOPLIFE", "master")]
    cw, x0, y0 = 300, 75, 380
    for i, (n, nm, key) in enumerate(ps):
        cx, cy = x0 + (i % 3) * (cw + 15), y0 + (i // 3) * 400; m = mark(key, 200)
        ox = cx + (cw - m.width) // 2
        im.alpha_composite(m, (ox, cy)); d.text((ox, cy + m.height + 22), f"{n}  {nm}", font=f(24), fill=INK)
    d.multiline_text((W // 36, 150), "EVERY PLAYER\nHAS A PULSE.", font=f(54), fill=INK, spacing=10)
    corners(d, W, H, "HOOPLIFE\n/ ROSTER", "HL-SQUAD\nSAMPLE DATA", "PULSE = JERSEY NO.\n+ NAME", "ONE COURT.\nONE FAMILY.")
    im.convert("RGB").save(OUT / "2_players.png")


def frame_game():
    W, H = 1080, 1920; im = Image.fromarray(MP.bg_bands(W, H)).convert("RGBA"); m = mark("game-18-22-15-25", 520)
    im.alpha_composite(m, ((W - m.width) // 2, 640)); d = ImageDraw.Draw(im)
    d.text((W // 2, 1230), "Q1 18   Q2 22   Q3 15   Q4 25", font=f(34), fill=INK, anchor="ma")
    d.text((W // 2, 1290), "FINAL 80  /  SUNDAY RUN", font=f(26), fill=ASH, anchor="ma")
    corners(d, W, H, "HOOPLIFE\n/ GAME DAY", "HL-031\nSAMPLE SCORE", "THE PULSE IS\nTHE SCORE", "ONE COURT.\nONE FAMILY.", s=26)
    im.convert("RGB").save(OUT / "3_gameday_story.png")


if __name__ == "__main__":
    frame_master(); frame_players(); frame_game(); print("frames done")
