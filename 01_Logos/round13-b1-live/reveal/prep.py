"""Assets for film.html: wordmark glyph paths (data.js), grain-free glow fields (img/*.png; grain is animated in the film),
and the two OFL fonts copied in so the folder is self-contained. Run once: python prep.py"""
import json, shutil, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; L = HERE.parent.parent          # 01_Logos
sys.path.insert(0, str(L / "round10-fresh" / "src")); sys.path.insert(0, str(L / "round11-experimental" / "src"))
import make_fresh as MF
import make_posters as MP
import cv2

(HERE / "img").mkdir(exist_ok=True); (HERE / "fonts").mkdir(exist_ok=True)

# ---- wordmark: same maths as make_premium.wordmark (cap 100, track 0.16, ball 1.25 cap) ----
F = MF.Font(MF.FONTDIR / "_static" / "Outfit-Light.ttf")
cap, track, ball_k = 100, 0.16, 1.25
stem = 0.106 * cap; D = ball_k * cap; R = stem * 168 / (D - stem); s = D / (168 + R)
x, base, letters, ball = 0.0, cap * 1.4, [], None
for i, ch in enumerate("HOOPLIFE"):
    if i == 2:
        bx = x + 0.05 * cap; by = base - cap / 2 - D / 2
        ox, oy = bx - (16 - R / 2) * s, by - (16 - R / 2) * s
        ball = {"cx": ox + 100 * s, "cy": oy + 100 * s, "s": s, "rim": R, "seam": R * 0.6, "pulse": R * 0.85}
        x += D + 0.07 * cap + track * cap
    else:
        a = F.adv(ch, cap); letters.append({"ch": ch, "d": F.glyph(ch, x, base, cap), "x0": x, "x1": x + a}); x += a + track * cap
W = x - track * cap
data = {"word": {"W": W, "cap": cap, "base": base, "top": base - cap, "letters": letters, "ball": ball}}
(HERE / "data.js").write_text("window.HL = " + json.dumps(data) + ";\n", encoding="utf-8")

# ---- glow fields without grain (the film adds moving grain) ----
_finish = MP.finish
MP.finish = lambda img, blur, grain=16, vig=0.55: _finish(img, blur, 0, vig)
for name, fn in (("bg_door", MP.bg_door), ("bg_spot", MP.bg_spot), ("bg_bands", MP.bg_bands)):
    cv2.imwrite(str(HERE / "img" / f"{name}.png"), cv2.cvtColor(fn(1080, 1920), cv2.COLOR_RGB2BGR))

# ---- fonts (OFL; licence copied with them) ----
FD = MF.FONTDIR
for f in ("_static/JetBrainsMono-Regular.ttf", "_static/JetBrainsMono-Medium.ttf", ):
    shutil.copy(FD / f, HERE / "fonts" / Path(f).name)
shutil.copy(FD / "_static/Outfit-Light.ttf", HERE / "fonts")
shutil.copy(FD / "jetbrainsmono/OFL.txt", HERE / "fonts/OFL-JetBrainsMono.txt"); shutil.copy(FD / "outfit/OFL.txt", HERE / "fonts/OFL-Outfit.txt")
print("prep ok", round(W, 1), ball)
