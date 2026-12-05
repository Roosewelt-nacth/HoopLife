"""Builds the review board (HTML -> PNG via render.py): each direction on dark / light / red, small-size test (128/48/24 px),
circle avatar crop, and on a real court photo. Usage: python make_board.py  -> ../HoopLife-Fresh-Logos.html"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent; F = ROOT / "files"
PHOTOS = [Path(__file__).resolve().parents[4] / "video-studio" / "04_projects" / "2026-12_trial-reel" / "01_raw" / n
          for n in ("ev1_IMG_6370_03.jpg", "ev1_IMG_6381_03.jpg")]
DIRS = [("A", "KOLAM BALL", "A-kolamball", "mark",
         "A basketball drawn the way every Chennai doorstep is drawn: dots first, then one unbroken line around them. The seams run out into four kolam petals; the one red dot is the player who shows up. Local, original, and it animates as a kolam being drawn."),
        ("B", "COURT H", "B-courth", "mark",
         "Seen from above, a basketball court is already an H: sidelines are the stems, the half-court line is the bar, the centre circle holds the ball. Reads as a court when big and as a bold H at favicon size."),
        ("C", "FAMILY LINK", "C-familylink", "wordmark2",
         "The double O of HOOPLIFE becomes two interlocked rings, woven over and under: one court, one family, held together. A wordmark that tells the tagline without words.")]


def u(p): return Path(p).resolve().as_uri()


def card(d):
    k, name, stem, kind, why = d
    wm = kind == "wordmark2"; kind = "mark"
    main = F / f"{stem}-{'wordmark' if wm else 'stacked'}-dark.svg"
    mark = F / f"{stem}-{kind}-dark.svg"; light = F / f"{stem}-{'wordmark' if wm else 'stacked'}-light.svg"
    red = F / f"{stem}-{'wordmark' if wm else kind}-red.svg"; white = F / f"{stem}-{'wordmark' if wm else kind}-mono-white.svg"
    smallk = "small" if stem == "A-kolamball" else "mark"
    pick = lambda s: u(F / (stem + "-" + (smallk if s < 100 else "mark") + "-light.svg"))
    sizes = "".join(f'<div class="sz"><img src="{pick(s)}" style="width:{s}px"><span>{s}px</span></div>' for s in (128, 48, 24))
    photo = "".join(f'<div class="ph" style="background-image:url({u(p)})"><img src="{u(white)}"></div>' for p in PHOTOS)
    return f"""<section><h2><b>{k}</b> {name}</h2><p>{why}</p>
<div class="row"><img class="big" src="{u(main)}"><img class="big" src="{u(light)}"><img class="big" src="{u(red)}"></div>
<div class="row small"><div class="av"><img src="{u(mark)}"></div><div class="av lt"><img src="{u(F / f'{stem}-{kind}-light.svg')}"></div>{sizes}{photo}</div></section>"""


html = f"""<!doctype html><!--size 1800x2960--><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#141416;color:#EDEBE7;font:16px/1.45 'Segoe UI',Arial,sans-serif;padding:60px 70px}}
h1{{font:900 44px 'Arial Black',Arial;letter-spacing:.02em;margin:0}} .sub{{color:#8E8C88;margin:8px 0 40px}}
section{{border-top:1px solid #2B2B2F;padding:34px 0 40px}} h2{{font:900 28px 'Arial Black',Arial;margin:0 0 6px}} h2 b{{color:#D7262E;margin-right:10px}}
p{{max-width:1100px;color:#CFCDC8;margin:0 0 20px}} .row{{display:flex;gap:18px;align-items:center}} .big{{width:540px;height:auto;border-radius:4px}}
.row.small{{margin-top:18px}} .av{{width:150px;height:150px;border-radius:50%;overflow:hidden;background:#0B0B0C;flex:none}} .av.lt{{background:#EDEBE7}}
.av img{{width:100%;height:100%;object-fit:cover}} .sz{{display:flex;flex-direction:column;align-items:center;gap:6px;background:#EDEBE7;padding:10px;border-radius:4px;color:#555;font-size:12px}}
.ph{{width:230px;height:300px;background-size:cover;background-position:center;position:relative;flex:none;border-radius:4px}}
.ph img{{position:absolute;left:50%;top:50%;width:150px;transform:translate(-50%,-50%);filter:drop-shadow(0 2px 8px rgba(0,0,0,.45))}}
</style></head><body><h1>HOOPLIFE · ROUND 10 · FRESH MARKS</h1><div class="sub">Three new directions, nothing reused from earlier rounds. Black / red / ash, real font outlines, vector SVG. Each tested on dark, light, red, as an avatar, at small sizes and on a court photo.</div>
{''.join(card(d) for d in DIRS)}</body></html>"""
(ROOT / "HoopLife-Fresh-Logos.html").write_text(html, encoding="utf-8"); print("board html written")
