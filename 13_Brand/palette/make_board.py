"""Palette direction preview board (proposal aid, not a deliverable). python make_board.py"""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = r"C:/Users/amduser2/Desktop/Austin/video-studio/02_templates/fonts/"
anton = lambda s: ImageFont.truetype(F+"anton/Anton-Regular.ttf", s)
serif = lambda s: ImageFont.truetype(F+"instrumentserif/InstrumentSerif-Italic.ttf", s)
mono = lambda s: ImageFont.truetype(F+"_static/JetBrainsMono-Bold.ttf", s)
W, H = 1000, 1400
def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def grain(im, amt=14, seed=1):
    a=np.array(im).astype(float); r=np.random.default_rng(seed); a+=r.normal(0,amt,a.shape[:2])[:,:,None]; return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def glow(im, cx, cy, rad, col, k=1.0):
    y,x=np.mgrid[0:im.height,0:im.width]; d=np.hypot(x-cx,y-cy)/rad; m=np.clip(1-d,0,1)**1.6*k
    a=np.array(im).astype(float); c=np.array(hexrgb(col),float)
    a=a*(1-m[:,:,None])+c*m[:,:,None]; return Image.fromarray(a.astype(np.uint8))
def swatches(d, x, y, cols):
    for i,(n,h) in enumerate(cols):
        d.rectangle((x+i*140,y,x+i*140+128,y+70),fill=hexrgb(h)); d.text((x+i*140,y+78),n,font=mono(13),fill=(200,200,200)); d.text((x+i*140,y+96),h,font=mono(13),fill=(150,150,150))
def ball(d, cx, cy, r, fill, line):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=fill); w=max(3,r//14)
    d.line((cx-r,cy,cx+r,cy),fill=line,width=w); d.line((cx,cy-r,cx,cy+r),fill=line,width=w)
    d.arc((cx-r*1.55,cy-r,cx-r*0.1,cy+r),-65,65,fill=line,width=w); d.arc((cx+r*0.1,cy-r,cx+r*1.55,cy+r),115,245,fill=line,width=w)
def panel(name, tag, bg, fg, acc, acc2, cols, mode):
    im = Image.new("RGB",(W,H),hexrgb(bg)); 
    if mode=="night":
        im = glow(im, 760, 520, 520, '#3a4a00', .9); im=glow(im, 700, 470, 260, '#7d9a00', .55)
    if mode=="heat":
        im = glow(im, 780, 600, 700, '#5a0f16', 1.0); im=glow(im, 780, 600, 460, '#c2331b', .9); im=glow(im, 780, 600, 240, '#ff8a2a', .95); im=glow(im,780,600,110,'#ffd98a',1)
    im = grain(im, 16 if mode!="conc" else 9)
    d = ImageDraw.Draw(im)
    if mode=="conc":
        d.rectangle((0,0,W,H//2-60),fill=hexrgb(acc)); 
        pass
        ball(d,790,300,150,hexrgb(bg),hexrgb(acc))
        d.text((60,70),"HOOPLIFE · CHENNAI",font=mono(20),fill=hexrgb(bg))
        d.text((50,150),"ONE",font=anton(210),fill=hexrgb(bg)); d.text((50,330),"COURT.",font=anton(210),fill=hexrgb(bg))
        d.rectangle((0,620,W,900),fill=hexrgb(bg)); d.text((50,640),"ONE FAMILY.",font=anton(165),fill=hexrgb(acc))
        d.text((60,930),"FREE · BOYS & GIRLS · SUN 6 DEC",font=mono(22),fill=hexrgb(fg)); d.text((60,970),"Sholinganallur",font=serif(70),fill=hexrgb(fg))
    elif mode=="night":
        ball(d,740,500,170,hexrgb('#0B0B0C'),hexrgb(acc))
        d.text((60,70),"HOOPLIFE · CHENNAI",font=mono(20),fill=hexrgb(acc))
        d.text((50,640),"ONE COURT.",font=anton(150),fill=hexrgb(fg)); d.text((50,790),"ONE FAMILY.",font=anton(150),fill=hexrgb(acc))
        d.rectangle((60,990,300,1050),fill=hexrgb(acc2)); d.text((78,1004),"FREE TO PLAY",font=mono(26),fill=(255,255,255))
        d.text((60,1100),"Sunday 6 Dec · Sholinganallur",font=serif(54),fill=hexrgb(fg))
    else:
        d.text((60,70),"HL-000 // HOOPLIFE · CHENNAI",font=mono(20),fill=hexrgb('#ffd98a'))
        d.text((50,700),"ONE COURT.",font=anton(150),fill=hexrgb(fg)); d.text((50,850),"ONE FAMILY.",font=anton(150),fill=hexrgb('#ff8a2a'))
        pts=[(60,420),(300,420),(360,350),(420,480),(480,420),(900,420)]
        d.line(pts,fill=(255,255,255),width=6,joint="curve")
        d.text((60,1040),"Sunday 6 Dec · Sholinganallur",font=serif(54),fill=hexrgb(fg)); d.text((60,1110),"FREE · BOYS & GIRLS",font=mono(22),fill=hexrgb('#ffd98a'))
    d.rectangle((0,H-250,W,H),fill=(14,14,14)); d.text((40,H-235),name,font=anton(46),fill=(244,244,242)); d.text((40,H-180),tag,font=mono(15),fill=(170,170,170))
    swatches(d,40,H-130,cols); return im
P=[
 panel("1  NIGHT COURT LIME","Black + acid lime from Lawrance's jersey and floodlights. Red kept only as a stamp. Nobody in Chennai hoops looks like this.","#0B0B0C","#F4F4F2","#C6FF1A","#D7262E",[("Court black","#0B0B0C"),("Acid lime","#C6FF1A"),("Stamp red","#D7262E"),("Bone","#F4F4F2"),("Ash","#8A8D91")],"night"),
 panel("2  CONCRETE + SAFETY ORANGE","Wall-paint poster look: flat orange blocks, concrete, ink. Hoop posts and ball are orange. Loud, street, brutalist type.","#CFCDC8","#0B0B0C","#FF5A1F","#0B0B0C",[("Hoop orange","#FF5A1F"),("Ink","#0B0B0C"),("Concrete","#CFCDC8"),("Bone","#EDEBE7"),("Red stamp","#D7262E")],"conc"),
 panel("3  HEAT PULSE","The B1 heartbeat as heat: black to deep red to orange to hot white glow, grain, mono data labels. Matches your 5 logo references.","#0B0B0C","#F4F4F2","#D7262E","#FF8A2A",[("Black","#0B0B0C"),("Pulse red","#D7262E"),("Heat orange","#FF8A2A"),("Hot glow","#FFD98A"),("Bone","#F4F4F2")],"heat"),
]
B=Image.new("RGB",(W*3+40,H),(30,30,30))
for i,p in enumerate(P): B.paste(p,(i*(W+20),0))
B.save("palette-directions.png"); B.resize((B.width//2,B.height//2)).save("palette-directions_small.png"); print("ok")
