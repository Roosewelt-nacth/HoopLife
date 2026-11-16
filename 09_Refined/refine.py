"""Refines the AI design sheet (ref/ai-reference-sheet.png) for HoopLife:
 - re-labels titles and fields (Lawrance / HoopLife), keeps the figures
 - removes the NBA player name (JAMES -> HOOPLIFE) on the hero, the small jersey sketch and the tiny back view
 - removes the Spider-Man web-pattern head studies and the invented face on the turnaround (uses our own original mask studies / the masked turnaround)
 - writes transparent cut-outs of the two hero figures
Run:  python refine.py"""
import os, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

here = os.path.dirname(os.path.abspath(__file__))
ref = Image.open(os.path.join(here, "ref", "ai-reference-sheet.png")).convert("RGB")
own = Image.open(os.path.join(here, "..", "08_Hooper", "street-hooper-lawrance.png")).convert("RGB")     # our own mask studies
S = 2
FD = "C:/Windows/Fonts/"
def font(name, px): return ImageFont.truetype(FD + name, int(px * S))

def up(img): return img.resize((img.width * S, img.height * S), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 90, 2))
def box2(b): return tuple(int(v * S) for v in b)
def paper_at_old(img, b):
    x0, y0, x1, y1 = box2(b); a = np.array(img.crop((x0 - 8 * S, y0 - 8 * S, x1 + 8 * S, y1 + 8 * S))).reshape(-1, 3)
    lum = a.sum(axis=1); keep = a[lum > np.percentile(lum, 70)]; return tuple(int(v) for v in np.median(keep, axis=0))
def paper_at(img, b):
    x0, y0, x1, y1 = box2(b); pad = 10 * S; W, H = img.size
    ring = np.array(img.crop((max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)))).reshape(-1, 3).astype(float)
    lum = ring.sum(axis=1); med = np.median(lum); keep = ring[(lum > med - 30) & (lum < med + 30)]
    return tuple(int(v) for v in np.median(keep, axis=0))
def cover(img, b, col=None):
    col = col or paper_at(img, b); x0, y0, x1, y1 = box2(b)
    lay = Image.new("RGB", img.size, col); m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rectangle((x0, y0, x1, y1), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(4 * S)); img.paste(lay, (0, 0), m)
def spaced(d, xy, text, f, fill, sp=0):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill); x += d.textlength(ch, font=f) + sp * S
    return x
def hand(img, lines, xy, angle=-13, size=19, fill=(40, 40, 46)):
    f = font("Inkfree.ttf", size); w = int(max(ImageDraw.Draw(img).textlength(l, font=f) for l in lines) + 20 * S); h = int(len(lines) * (size + 8) * S + 20 * S)
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, l in enumerate(lines): d.text((8 * S, i * (size + 8) * S), l, font=f, fill=fill + (255,))
    lay = lay.rotate(-angle, expand=True, resample=Image.BICUBIC); img.paste(lay, (int(xy[0] * S), int(xy[1] * S)), lay)
def label_block(img, y0, rows):
    """rows: list of (key, value) printed like the sheet's own field block"""
    d = ImageDraw.Draw(img); kf = font("bahnschrift.ttf", 10.5); vf = font("bahnschrift.ttf", 10.5)
    for i, (k, v) in enumerate(rows):
        y = (y0 + i * 17) * S; x = spaced(d, (64 * S, y), k, kf, (150, 150, 150), 1.6); spaced(d, (x + 10 * S, y), v, vf, (28, 28, 30), 1.6)
def title(img, y, text):
    d = ImageDraw.Draw(img); d.text((62 * S, y * S), text, font=font("segoeuil.ttf", 28), fill=(24, 24, 26))

def paste_study(img, crop_box, dest_box):
    """paste a crop of our own render into the sheet, multiplied so the paper tone matches"""
    c = own.crop(crop_box); x0, y0, x1, y1 = box2(dest_box); c = c.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    paper_own = np.array([246, 243, 236], float); base = np.array(img.crop((x0, y0, x1, y1))).astype(float)
    out = np.clip(base * (np.array(c).astype(float) / paper_own), 0, 255).astype(np.uint8); img.paste(Image.fromarray(out), (x0, y0))

def name_patch(img, bbox, text, size_px, color=(222, 64, 44), rot=0.0, interior=None):
    """inpaint the red nameplate letters inside bbox, then draw our own text"""
    x0, y0, x1, y1 = box2(bbox); a = np.array(img); roi = a[y0:y1, x0:x1].astype(int)
    m = ((roi[:, :, 0] > 130) & (roi[:, :, 1] < 150) & (roi[:, :, 0] - roi[:, :, 2] > 40)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((5, 5), np.uint8), iterations=2)
    full = np.zeros(a.shape[:2], np.uint8); full[y0:y1, x0:x1] = m
    a = cv2.inpaint(a, full, 5, cv2.INPAINT_TELEA); img.paste(Image.fromarray(a))
    f = font("arialbd.ttf", size_px); w, h = x1 - x0, y1 - y0
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); tw = d.textlength(text, font=f)
    t = Image.new("RGBA", (int(tw) + 8, int(size_px * S * 1.3)), (0, 0, 0, 0)); ImageDraw.Draw(t).text((4, 2), text, font=f, fill=color + (255,))
    bb = t.getbbox(); t = t.crop(bb).resize((w - 6 * S, h - 10 * S), Image.LANCZOS)
    lay.paste(t, (3 * S, 5 * S), t); img.paste(lay, (x0, y0), lay)

# ---------------- sheet A: the back view (game kit) ----------------
A = up(ref.crop((0, 0, 1536, 512)))
cover(A, (60, 22, 396, 60)); title(A, 24, "Street Hooper — Lawrance")
cover(A, (60, 56, 335, 152)); label_block(A, 68, [("CHARACTER", "LAWRANCE"), ("CONCEPT", "MASKED STREET HOOPER"), ("BASE", "CHENNAI CONCRETE COURTS"), ("MADE BY", "HOOPLIFE")])
name_patch(A, (730, 112, 792, 144), "HOOPLIFE", 30)                                   # hero nameplate
cover(A, (76, 388, 121, 414)); ImageDraw.Draw(A).text((89 * S, 393 * S), "HL", font=font("arialbd.ttf", 16), fill=(108, 108, 114))               # small jersey sketch
cover(A, (1376, 82, 1403, 93))                                                       # tiny name on the back view of the turnaround
# our own masked studies replace the invented face
cover(A, (218, 214, 330, 340)); heads_from_B = None
# turnaround: use the masked figures from sheet B for front and side
Bsrc = up(ref.crop((0, 512, 1536, 1024)))
for (x0, x1) in [(1132, 1200), (1258, 1302)]:
    src = Bsrc.crop(box2((x0, 36, x1, 214))); cover(A, (x0, 38, x1, 216)); A.paste(src, box2((x0, 38, x1, 216))[:2])

# mask-on head from the rim-hang hero (B-local coords), used in both sheets
def head_crop():
    return Bsrc.crop(box2((731, 84, 797, 148)))
def paste_painted(img, dest):
    c = head_crop(); x0, y0, x1, y1 = box2(dest); c = c.resize((x1 - x0, y1 - y0), Image.LANCZOS)
    base = np.array(img.crop((x0, y0, x1, y1))).astype(float); paper = np.array([249, 245, 241], float)
    mix = np.clip(base * (np.array(c).astype(float) / paper), 0, 255)
    yy, xx = np.mgrid[0:base.shape[0], 0:base.shape[1]]; cx, cy = base.shape[1] / 2, base.shape[0] / 2
    m = np.clip(1.6 - 1.6 * np.sqrt(((xx - cx) / (cx * 0.95)) ** 2 + ((yy - cy) / (cy * 0.95)) ** 2), 0, 1)[:, :, None]
    img.paste(Image.fromarray((base * (1 - m) + mix * m).astype(np.uint8)), (x0, y0))
paste_painted(A, (232, 226, 322, 334))   # mask-on view next to the back-of-head study
# ---------------- sheet B: the rim hang ----------------
B = Bsrc.copy()
cover(B, (60, 18, 426, 54)); title(B, 18, "Street Hooper — Rim Hang")
cover(B, (60, 52, 335, 150)); label_block(B, 66, [("CHARACTER", "LAWRANCE"), ("CONCEPT", "RIM HANG"), ("STYLE", "HOODIE + RED MASK"), ("MADE BY", "HOOPLIFE")])
cover(B, (270, 116, 380, 210)); hand(B, ["red mask", "with hoodie", "street style"], (276, 126), angle=-13, size=19)
cover(B, (72, 188, 162, 320)); paste_painted(B, (78, 196, 156, 300))
cover(B, (172, 204, 264, 306)); hand(B, ["full-face red", "mask, white", "lens eyes"], (174, 214), angle=-3, size=15)

# ---------------- cut-outs of the two heroes ----------------
def cutout(img, region, name):
    x0, y0, x1, y1 = box2(region); c = img.crop((x0, y0, x1, y1)); a = np.array(c).astype(float)
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]]); paper = np.median(border, axis=0)
    bg = (np.linalg.norm(a - paper, axis=2) < 42).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(bg); drop = np.zeros_like(bg, bool)
    for i in range(1, n):
        touches = (lab[0] == i).any() or (lab[-1] == i).any() or (lab[:, 0] == i).any() or (lab[:, -1] == i).any()
        if touches or st[i, cv2.CC_STAT_AREA] > 9000: drop |= (lab == i)
    fg = (~drop).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(fg); keepc = np.zeros_like(fg, bool)
    for i in range(1, n2):
        if st2[i, cv2.CC_STAT_AREA] > 2500: keepc |= (lab2 == i)
    alpha = keepc.astype(np.uint8) * 255
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); alpha = cv2.GaussianBlur(alpha, (0, 0), 1.1)
    rgba = np.dstack([np.array(c), alpha]); Image.fromarray(rgba, "RGBA").save(os.path.join(here, name))
cutout(A, (655, 28, 845, 500), "hero-back-view-cutout.png")
cutout(B, (570, 4, 935, 492), "hero-rim-hang-cutout.png")

for im, n in [(A, "sheet-A-back-view.png"), (B, "sheet-B-rim-hang.png")]: im.save(os.path.join(here, n))
stack = Image.new("RGB", (A.width, A.height + B.height), (248, 245, 240)); stack.paste(A, (0, 0)); stack.paste(B, (0, A.height)); stack.save(os.path.join(here, "street-hooper-lawrance-refined.png"))
print("done", A.size, B.size)
