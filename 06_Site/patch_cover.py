"""Adds the painted hero landing (rim-hang figure) above the circuit, and the back-view figure in 'Who we are'. Run once."""
import io, os, re
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "src-site.html")
s = io.open(p, encoding="utf-8").read()
assert 'class="cover"' not in s, "already patched"
def rep(a, b, n=1):
    global s
    assert a in s, "missing: " + a[:70]
    s = s.replace(a, b, n)

# the circuit's own heading stops being the page h1
rep(".hud h1 {", ".hud .ttl {"); rep(".hud h1 span {", ".hud .ttl span {"); rep(".hud h1 { font-size:24px; }", ".hud .ttl { font-size:24px; }")
rep('<h1>One court.<span> One family.</span></h1>\n    <div class="stats">', '<div class="ttl">Dribble the <span>circuit</span></div>\n    <div class="stats">')

cover_html = '''<section class="cover" id="cover">
  <figure class="cover-art" aria-hidden="false"><img id="coverImg" src="assets/hero-rim-hang.png" width="730" height="976" alt="Lawrance in a red mask and black hoodie hanging from a basketball rim"></figure>
  <div class="wrap"><div class="cover-copy">
    <div class="mono">HoopLife Community · Chennai</div>
    <h1>One court.<span> One family.</span></h1>
    <p class="lead">Free, beginner-friendly basketball for Chennai, led by Lawrance. Find this week's run, show up, play.</p>
    <div class="row"><a class="btn" href="#world">Enter the court ↓</a><a class="btn alt" id="coverJoin" href="#join">Join the group</a></div>
    <div class="mono cover-note">Scroll to run the circuit · or <a href="#runs">jump to this week's runs</a></div>
  </div></div>
</section>
'''
rep('<section class="hero" id="world">', cover_html + '<section class="hero" id="world">')

css = '''
  /* painted hero landing */
  body.t-day { --cover-bg:linear-gradient(180deg,#8d93d6 0%,#f3b38a 58%,#fbd9b4 100%); }
  body.t-blue { --cover-bg:radial-gradient(70% 70% at 70% 35%,#245c95,#0b2140); }
  body.t-night { --cover-bg:radial-gradient(60% 60% at 72% 38%,#3a0d12,#07070a 70%); }
  .cover { position:relative; z-index:1; min-height:100svh; overflow:hidden; display:grid; align-items:center; background:var(--cover-bg); }
  .cover-art { position:absolute; z-index:1; top:0; right:max(1vw,calc(50vw - 600px)); height:min(100svh,120vw); margin:0; pointer-events:none; transform-origin:57% 2%; animation:hang 5.5s ease-in-out infinite alternate; }
  .cover-art img { height:100%; width:auto; display:block; transform:translate(calc(var(--px,0) * 14px), calc(var(--py,0) * 8px)); transition:transform .25s ease-out; filter:drop-shadow(0 26px 36px rgba(0,0,0,.32)); }
  body.t-night .cover-art img { filter:drop-shadow(0 0 46px rgba(215,38,46,.38)); }
  @keyframes hang { from { transform:rotate(-1.3deg); } to { transform:rotate(1.3deg); } }
  .cover-copy { position:relative; z-index:2; max-width:min(560px,92vw); padding:110px 0 70px; }
  .cover h1 { margin:12px 0 16px; font:900 clamp(48px,9.5vw,118px)/.86 var(--body); letter-spacing:-.04em; text-transform:uppercase; }
  .cover h1 span { display:block; color:var(--acc); }
  .cover .lead { margin:0 0 22px; font-size:clamp(16px,2.2vw,20px); line-height:1.45; max-width:32ch; }
  .cover-note { margin-top:18px; } .cover-note a { color:inherit; }
  body.t-day .cover .mono { color:#4a4152; }
  @media (max-width:760px) { .cover { align-items:end; } .cover-art { height:58svh; right:-14vw; } .cover-copy { padding:0 0 40px; } .cover .lead { max-width:100%; } }
  .fam-art { display:block; height:min(420px,60vw); width:auto; margin:22px 0 0; filter:drop-shadow(0 18px 26px rgba(0,0,0,.25)); }
  @media (prefers-reduced-motion:reduce) { .cover-art { animation:none; } }
'''
rep("  /* rail */", css + "  /* rail */")

rep('<p class="quote">Passion <span class="hand">→</span> Purpose <span class="hand">→</span> Content. <span style="color:var(--mute)">A basketball family for Chennai, built around Lawrance\'s courts.</span></p></div>',
    '<p class="quote">Passion <span class="hand">→</span> Purpose <span class="hand">→</span> Content. <span style="color:var(--mute)">A basketball family for Chennai, built around Lawrance\'s courts.</span></p>\n    <img class="fam-art" src="assets/hero-back-view.png" width="380" height="944" alt="Lawrance from behind in a black hooded jersey with HOOPLIFE and 23" loading="lazy"></div>')

js = '''
  // painted hero: parallax and the join link
  (function () { var cv = $("cover"); if (!cv) return; if (LINKS.whatsapp) { var cj = $("coverJoin"); cj.href = LINKS.whatsapp; cj.target = "_blank"; cj.rel = "noopener"; }
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    cv.addEventListener("pointermove", function (e) { cv.style.setProperty("--px", (e.clientX / innerWidth * 2 - 1).toFixed(3)); cv.style.setProperty("--py", (e.clientY / innerHeight * 2 - 1).toFixed(3)); }, { passive: true }); })();
'''
rep("  // ---------- theme ----------", js + "\n  // ---------- theme ----------")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("cover patched")
