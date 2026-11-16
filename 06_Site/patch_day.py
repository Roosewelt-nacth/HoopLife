"""Adds the Daylight theme (Chennai concrete court at golden hour), cycles 3 themes, sets Lawrance's public WhatsApp link,
and gives the character Lawrance's red mask.  python patch_day.py (once)"""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "src-site.html")
s = io.open(p, encoding="utf-8").read()
assert "t-day" not in s, "already patched"
def rep(a, b):
    global s
    assert a in s, "missing: " + a[:60]
    s = s.replace(a, b, 1)

rep("  body.t-night {", "  body.t-day { --bg:#fbf1e4; --bg2:#f1dcc4; --ink:#17171b; --mute:#6a6054; --line:rgba(23,23,27,.22); --card:rgba(255,255,255,.62); --acc:#D7262E; --glow:0 10px 40px rgba(215,38,46,.22); }\n  body.t-night {")
rep('var theme = "blue"; try { theme = localStorage.getItem("hl_theme") || "blue"; } catch (e) {}',
    'var THEMES = ["day", "blue", "night"], TNAME = { day: "Daylight", blue: "Blueprint", night: "Night" }, theme = "day"; try { theme = localStorage.getItem("hl_theme") || "day"; } catch (e) {} if (THEMES.indexOf(theme) < 0) theme = "day";')
rep('theme = theme === "blue" ? "night" : "blue";', 'theme = THEMES[(THEMES.indexOf(theme) + 1) % 3];')
rep('$("theme").textContent = theme === "blue" ? "Night" : "Blueprint";', '$("theme").textContent = TNAME[THEMES[(THEMES.indexOf(theme) + 1) % 3]];')
rep('var LINKS = { whatsapp: "" /* paste the group invite link here, e.g. https://chat.whatsapp.com/XXXX */ };',
    'var LINKS = { whatsapp: "https://chat.whatsapp.com/B7XhpDapRdiH39FPcTeoAs" /* the group link in Lawrance\'s public Instagram bio. Change or clear it to switch the join buttons. */ };')
rep('    night: { bg: 0x07070a,', '    day:   { bg: 0xf0b48a, floor: "#b8b0a3", line: "rgba(255,255,255,.92)", lane: "rgba(241,178,28,.38)", edge: "#f1b21c", chev: "rgba(30,26,20,.72)", acc: "#D7262E", ring: 0xD7262E, side: 0x8d867b },\n    night: { bg: 0x07070a,')
a = s.index('  applyTheme = function (t) {'); b = s.index('  applyTheme(theme);', a)
new = r'''  applyTheme = function (t) {
    themeName = t; var T = TH[t], blue = t === "blue", day = t === "day";
    if (day) {                                                          // golden-hour sky over a concrete court
      var gc = document.createElement("canvas"); gc.width = 8; gc.height = 256; var gx = gc.getContext("2d"), gr = gx.createLinearGradient(0, 0, 0, 256); gr.addColorStop(0, "#8d93d6"); gr.addColorStop(0.45, "#f3b38a"); gr.addColorStop(1, "#fbd9b4"); gx.fillStyle = gr; gx.fillRect(0, 0, 8, 256);
      var gt = new THREE.CanvasTexture(gc); gt.encoding = THREE.sRGBEncoding; scene.background = gt; scene.fog = new THREE.Fog(0xf3b38a, 55, 120);
    } else { scene.background = new THREE.Color(T.bg); scene.fog = new THREE.Fog(T.bg, 40, 95); }
    amb.intensity = day ? 0.75 : blue ? 1.15 : 0.5; amb.color.setHex(day ? 0xd6cfff : blue ? 0xdfe8ff : 0x23252f);
    moon.intensity = day ? 2.4 : blue ? 1.5 : 0.3; moon.color.setHex(day ? 0xffc88a : blue ? 0xffffff : 0x8fa3c8); if (day) moon.position.set(-16, 10, 11); else moon.position.set(-8, 18, 12);
    spots.forEach(function (s) { s.intensity = (blue || day) ? 0 : 1.1; });
    barGlow.color.setHex(day ? 0xf1b21c : blue ? 0xe8f1fc : 0xff2b36); barMat.color.setHex(day ? 0x7b746a : 0x15161b); startRing.material.color.setHex(blue ? 0xe8f1fc : 0xffffff);
    ZONES.forEach(function (z) { z.baseCol = day ? 0xD7262E : blue ? 0xe8f1fc : 0xff2b36; }); paintFloor(t);
  };
'''
s = s[:a] + new + s[b:]
# Lawrance's character: the red full-face mask (his avatar). Applied right after the figure code is spliced.
rep("  // ===== world =====", "  // ===== world =====\n  M.skin.color.setHex(0xc4121b); M.skin.roughness = 0.6;   // Lawrance's red mask")
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("day patch applied")
