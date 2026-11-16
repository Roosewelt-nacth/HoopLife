"""Turns src-site.html's hero into 'The Circuit' (walkable track world). Run once:  python patch_circuit.py"""
import io, os, re
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "src-site.html")
s = io.open(p, encoding="utf-8").read()

# ---------- 1. hero markup ----------
hero_html = '''<section class="hero" id="world">
  <div id="stage"></div>
  <div class="hud">
    <div class="mono">HoopLife Community · Chennai · All levels</div>
    <h1>One court.<span> One family.</span></h1>
    <div class="stats"><div class="stat"><div class="mono">Lap</div><b id="lapT">0:00.0</b></div><div class="stat"><div class="mono">Best</div><b id="bestT">-</b></div><div class="stat"><div class="mono">Score</div><b id="score">0</b></div></div>
    <div class="dots" id="dots" aria-label="Checkpoints"></div>
  </div>
  <div class="hud-r"><button class="pill" id="toStart" type="button">↺ Back to start</button><a class="pill" href="#runs">Skip to the plain site ↓</a><div class="keys mono" id="keys"><div><kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> / arrows move · <kbd>Shift</kbd> run</div><div><kbd>Space</kbd> shoot · <kbd>R</kbd> reset ball</div></div></div>
  <div class="startmsg" id="startmsg"><b>Run the circuit.</b><span>Follow the track to all six rings, then back to START. The clock starts when you move.</span></div>
  <div id="panel"><div class="mono" id="pk">Zone</div><h2 id="pt"></h2><p id="pd"></p><div class="row" id="pb"></div></div>
  <div id="joy"><i></i></div><button id="shoot" type="button" aria-label="Shoot">SHOOT</button>
  <div class="fallback hero-copy"><div class="mono">HoopLife Community · Chennai · All levels</div><h2>One court. One family.</h2><p class="lead">Pick-up runs, trick shots and good people. Find this week's run, show up, and play.</p><div class="row"><a class="btn" href="#runs">See this week's runs ↓</a></div></div>
</section>'''
s = re.sub(r'<section class="hero">.*?</section>', lambda m: hero_html, s, count=1, flags=re.S)

# ---------- 2. css ----------
css = '''
  /* the circuit hero */
  .hero { height:100svh; min-height:520px; display:block; }
  .hud { position:absolute; z-index:3; left:max(18px,env(safe-area-inset-left,0px)); top:max(64px,calc(env(safe-area-inset-top,0px) + 56px)); pointer-events:none; max-width:min(520px,70vw); }
  .hud h1 { margin:6px 0 12px; font:900 clamp(26px,5vw,52px)/.95 var(--body); letter-spacing:-.03em; text-transform:uppercase; }
  .hud h1 span { color:var(--acc); }
  .stats { display:flex; gap:10px; }
  .stat { border:1px solid var(--line); border-radius:12px; padding:7px 12px; background:var(--card); backdrop-filter:blur(8px); min-width:76px; }
  .stat b { display:block; font:900 22px var(--mono); }
  .dots { display:flex; gap:8px; margin-top:12px; }
  .dots i { width:14px; height:14px; border-radius:50%; border:2px solid var(--line); display:block; transition:.25s; }
  .dots i.on { background:var(--gold); border-color:var(--gold); box-shadow:0 0 12px var(--gold); }
  .hud-r { position:absolute; z-index:3; right:max(16px,env(safe-area-inset-right,0px)); top:max(64px,calc(env(safe-area-inset-top,0px) + 56px)); display:grid; gap:8px; justify-items:end; }
  .hud-r .keys { text-align:right; transition:opacity .8s; display:grid; gap:6px; margin-top:6px; }
  kbd { font:700 11px var(--mono); border:1px solid var(--line); border-bottom-width:2px; border-radius:5px; padding:2px 6px; color:var(--ink); background:var(--card); }
  .startmsg { position:absolute; z-index:3; left:50%; bottom:max(28px,env(safe-area-inset-bottom,0px)); transform:translateX(-50%); text-align:center; display:grid; gap:4px; padding:14px 20px; border-radius:16px; border:1px solid var(--line); background:var(--card); backdrop-filter:blur(10px); max-width:min(480px,calc(100vw - 32px)); transition:opacity .5s; pointer-events:none; box-shadow:var(--glow); }
  .startmsg b { font:900 20px var(--body); } .startmsg span { color:var(--mute); font-size:14px; }
  .startmsg.off { opacity:0; }
  #panel { position:absolute; z-index:4; left:50%; bottom:max(24px,env(safe-area-inset-bottom,0px)); transform:translate(-50%,24px); width:min(520px,calc(100vw - 28px)); padding:18px 20px; border:1px solid var(--line); border-radius:16px; background:rgba(8,10,16,.88); backdrop-filter:blur(10px); box-shadow:0 0 0 1px var(--acc),0 12px 60px rgba(0,0,0,.5); opacity:0; pointer-events:none; transition:opacity .25s,transform .25s; color:#f4f4f2; }
  #panel.on { opacity:1; transform:translate(-50%,0); pointer-events:auto; }
  #panel h2 { margin:4px 0 6px; font:900 24px var(--body); } #panel p { margin:0 0 14px; color:#d6d6d2; line-height:1.45; font-size:15px; }
  #panel .row a,#panel .row span,#panel .row button { font:700 14px var(--body); color:#fff; background:var(--red); border-radius:999px; padding:10px 16px; text-decoration:none; border:0; cursor:pointer; }
  #panel .row a.alt { background:transparent; border:1px solid #55565e; } #panel .row span.soon { background:#2a2b30; color:#b4b6be; cursor:default; }
  #joy { position:absolute; z-index:4; left:max(20px,env(safe-area-inset-left,0px)); bottom:max(30px,env(safe-area-inset-bottom,0px)); width:130px; height:130px; border-radius:50%; border:1px solid var(--line); background:var(--card); display:none; touch-action:none; }
  #joy i { position:absolute; left:50%; top:50%; width:54px; height:54px; margin:-27px 0 0 -27px; border-radius:50%; background:rgba(215,38,46,.6); border:1px solid #ff5a63; }
  #shoot { position:absolute; z-index:4; right:max(20px,env(safe-area-inset-right,0px)); bottom:max(40px,env(safe-area-inset-bottom,0px)); width:92px; height:92px; border-radius:50%; border:1px solid #ff5a63; background:rgba(215,38,46,.45); color:#fff; font:900 14px var(--body); display:none; touch-action:none; }
  @media (pointer:coarse) { #joy,#shoot { display:block; } .hud-r .keys,.startmsg { display:none; } }
  @media (max-width:640px) { .hud-r .pill:not(#toStart) { display:none; } .hud { max-width:60vw; } }
  .fallback { display:none; }
  .nowebgl .hero { height:auto; min-height:100svh; display:grid; align-items:end; } .nowebgl .fallback { display:block; padding:0 18px 40px; } .nowebgl .hud,.nowebgl .hud-r,.nowebgl .startmsg,.nowebgl #joy,.nowebgl #shoot { display:none; }
  #stage { touch-action:pan-y; }
'''
s = s.replace("  /* rail */", css + "  /* rail */", 1)

# ---------- 3. script tail: replace everything from the stage setup to the end ----------
a = s.index('  // ---------- hero: the HoopLife ninja dribbling on his display base ----------')
b = s.index('})();\n</script>', a)
tail = io.open(os.path.join(here, "circuit.js"), encoding="utf-8").read()
s = s[:a] + tail + s[b:]
s = s.replace("$(\"hint\").remove(); ", "")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("patched")
