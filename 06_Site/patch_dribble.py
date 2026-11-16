"""Makes dribbling the core of the circuit: the ball lives in his hand, bounces with his steps, crossovers on sharp turns,
E spin, Q behind-the-back, Space shoots or dunks.  Run once on src-site.html:  python patch_dribble.py"""
import io, os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "src-site.html")
s = io.open(p, encoding="utf-8").read()
assert "startTrick" not in s, "already patched"

# ---------- html + css ----------
s = s.replace('<div id="joy"><i></i></div><button id="shoot"', '<div class="cap" id="cap"></div>\n  <div id="joy"><i></i></div><button id="trick" type="button" aria-label="Trick move">TRICK</button><button id="shoot"', 1)
s = s.replace('<div><kbd>Space</kbd> shoot · <kbd>R</kbd> reset ball</div>', '<div><kbd>Space</kbd> shoot · run at the hoop + <kbd>Space</kbd> dunk</div><div><kbd>E</kbd> spin · <kbd>Q</kbd> behind the back · <kbd>R</kbd> ball back in hand</div>', 1)
s = s.replace('<b>Run the circuit.</b><span>Follow the track to all six rings, then back to START. The clock starts when you move.</span>', '<b>Dribble the circuit.</b><span>Keep the ball in your hand, hit all six rings, back to START. The clock starts when you move.</span>', 1)
css = '''
  .cap { position:absolute; z-index:5; left:50%; top:24%; transform:translate(-50%,0) rotate(-2.5deg) scale(.6); background:#000; color:#fff; font:900 clamp(22px,4.4vw,40px)/1 var(--body); text-transform:uppercase; letter-spacing:-.01em; padding:.2em .5em .16em; border-radius:6px; opacity:0; pointer-events:none; box-shadow:0 8px 30px rgba(0,0,0,.5); }
  .cap.on { animation:capin .9s cubic-bezier(.2,1.5,.4,1) forwards; }
  @keyframes capin { 0% { opacity:0; transform:translate(-50%,10px) rotate(-6deg) scale(.4); } 14% { opacity:1; transform:translate(-50%,0) rotate(-2.5deg) scale(1.08); } 24% { transform:translate(-50%,0) rotate(-2.5deg) scale(1); } 80% { opacity:1; } 100% { opacity:0; transform:translate(-50%,-14px) rotate(-2.5deg) scale(1); } }
  #trick { position:absolute; z-index:4; right:max(20px,env(safe-area-inset-right,0px)); bottom:max(150px,calc(env(safe-area-inset-bottom,0px) + 130px)); width:72px; height:72px; border-radius:50%; border:1px solid var(--line); background:var(--card); color:var(--ink); font:900 12px var(--body); display:none; touch-action:none; }
  @media (pointer:coarse) { #trick { display:block; } }
  .nowebgl #trick { display:none; }
'''
s = s.replace("  /* rail */", css + "  /* rail */", 1)

# ---------- state + actions (replaces resetBall / toStart / shoot) ----------
a = s.index('  function resetBall()'); b = s.index('  var GAMEKEYS')
actions = r'''  var held = true, hsd = 1, hsTo = 1, trick = { k: null, t: 0, from: 1 }, dunkT = -1, dunkFrom = new V3(), dribPh = 0, hdx = 0, hdz = 1, shotQ = -1, pickT = 0, lastShot = 0, hintT = -9, capTimer = 0;
  var startHTML = $("startmsg").innerHTML;
  function cap(txt) { var c = $("cap"); c.textContent = txt; c.classList.remove("on"); void c.offsetWidth; c.classList.add("on"); }
  function hint(m) { if (tNow - hintT < 2.5) return; hintT = tNow; var el = $("startmsg"); el.innerHTML = "<b>" + m + "</b>"; el.classList.remove("off"); setTimeout(function () { el.classList.add("off"); }, 1700); }
  function resetBall() { held = true; BV.set(0, 0, 0); shotQ = -1; pickT = 0; }
  function toStart() { P.set(START.x - 2.2 * SDIR.x, 0, START.z - 2.2 * SDIR.z); PV.set(0, 0, 0); yaw = Math.atan2(SDIR.x, SDIR.z); lap.state = "idle"; ZONES.forEach(function (z) { z.done = false; }); resetBall(); dunkT = -1; trick.k = null; updDots(); $("startmsg").innerHTML = startHTML; $("startmsg").classList.remove("off"); }
  function addScore(label) { scoreN++; cd = 1.4; plusT = tNow; $("score").textContent = scoreN; try { localStorage.setItem("hl_score", String(scoreN)); } catch (e) {} if (label) cap(label + " +2"); }
  function startTrick(kind) { if (!held || trick.k || dunkT >= 0 || shotQ >= 0) return; trick.k = kind; trick.t = 0; trick.from = hsTo; hsTo = -hsTo; cap(kind === "spin" ? "Spin move" : kind === "behind" ? "Behind the back" : "Crossover"); }
  function shoot() {
    if (!held || dunkT >= 0 || trick.k || shotQ >= 0) return;
    var dx = RIM.x - P.x, dz = RIM.z - P.z, dist = Math.hypot(dx, dz), sp = Math.hypot(PV.x, PV.z), fd = (Math.sin(yaw) * dx + Math.cos(yaw) * dz) / (dist || 1);
    if (dist < 6.4 && sp > 3.2 && fd > 0.3) { dunkT = 0; dunkFrom.copy(P); cap("Posterised!"); return; }
    shotQ = 0; lastShot = dist;
  }
  var tkinds = ["cross", "spin", "behind"], tk = 0;
'''
s = s[:a] + actions + s[b:]

# ---------- keys ----------
old_keys = '''var GAMEKEYS = { w: 1, a: 1, s: 1, d: 1, arrowup: 1, arrowdown: 1, arrowleft: 1, arrowright: 1, " ": 1, shift: 1, r: 1 };'''
assert old_keys in s
s = s.replace(old_keys, '''var GAMEKEYS = { w: 1, a: 1, s: 1, d: 1, arrowup: 1, arrowdown: 1, arrowleft: 1, arrowright: 1, " ": 1, shift: 1, r: 1, q: 1, e: 1 };''', 1)
s = s.replace('if (k === " ") shoot(); if (k === "r") resetBall(); });', 'if (k === " ") shoot(); if (k === "r") resetBall(); if (k === "e") startTrick("spin"); if (k === "q") startTrick("behind"); });', 1)
s = s.replace('$("shoot").addEventListener("pointerdown", function (e) { e.preventDefault(); shoot(); });', '$("shoot").addEventListener("pointerdown", function (e) { e.preventDefault(); shoot(); });\n  $("trick").addEventListener("pointerdown", function (e) { e.preventDefault(); startTrick(tkinds[tk++ % 3]); });', 1)

# ---------- step: movement, tricks, dunk, shot, pose, ball ----------
a = s.index('    var sp = (keys.shift ? 9.2 : 5.8) * il'); b = s.index('    // hoop\n    var hs =')
core = r'''    var sp = (keys.shift ? 9.2 : 5.8) * il, tvx = il > 0 ? ix / il * sp : 0, tvz = il > 0 ? iz / il * sp : 0; if (dunkT >= 0) { tvx = 0; tvz = 0; }
    PV.x = lerp(PV.x, tvx, Math.min(1, dt * 10)); PV.z = lerp(PV.z, tvz, Math.min(1, dt * 10));
    if (dunkT < 0) { P.x = clamp(P.x + PV.x * dt, -HX + 1.4, HX - 1.4); P.z = clamp(P.z + PV.z * dt, -HZ + 1.4, HZ - 1.4); }
    var speed = Math.hypot(PV.x, PV.z); if (speed > 0.4 && dunkT < 0 && !trick.k) { yaw = Math.atan2(PV.x, PV.z); if (!moved) { moved = true; $("startmsg").classList.add("off"); $("keys").style.opacity = 0.3; } }
    if (speed > 3 && dunkT < 0) { var dxn = PV.x / speed, dzn = PV.z / speed; if (held && !trick.k && shotQ < 0 && hdx * dxn + hdz * dzn < 0.15) startTrick("cross"); hdx = lerp(hdx, dxn, Math.min(1, dt * 5)); hdz = lerp(hdz, dzn, Math.min(1, dt * 5)); var hl = Math.hypot(hdx, hdz) || 1; hdx /= hl; hdz /= hl; }
    // tricks
    var tDur = trick.k === "spin" ? 0.7 : trick.k === "behind" ? 0.55 : 0.4, te = 0;
    if (trick.k) { trick.t += dt; te = Math.min(1, trick.t / tDur); if (trick.t >= tDur) { trick.k = null; te = 0; } }
    hsd = trick.k ? lerp(trick.from, hsTo, ease(te)) : hsTo;
    dribPh += dt * (2.1 + speed * 0.2); var down = Math.sin((dribPh % 1) * Math.PI);
    // dunk
    var dunkY = 0;
    if (dunkT >= 0) { dunkT += dt; var du = Math.min(1, dunkT / 0.95), de = ease(du); P.x = lerp(dunkFrom.x, RIM.x, de); P.z = lerp(dunkFrom.z, RIM.z + 1.0, de); dunkY = 1.55 * Math.sin(Math.PI * du); yaw = Math.atan2(RIM.x - dunkFrom.x, RIM.z - dunkFrom.z); if (du >= 0.62 && held) { held = false; pickT = 0.6; BP.set(RIM.x, RIM.y - 0.1, RIM.z); BV.set(0, -9, 0.6); addScore(null); cap("Posterised! +2"); } if (du >= 1) dunkT = -1; }
    // jump shot
    var jumpY = 0;
    if (shotQ >= 0) { shotQ += dt; jumpY = 0.45 * Math.sin(Math.PI * Math.min(1, shotQ / 0.6));
      if (shotQ >= 0.3 && held) { held = false; pickT = 0.6; var sdx = RIM.x - BP.x, sdz = RIM.z - BP.z, sdist = Math.hypot(sdx, sdz), T = 0.8 + sdist * 0.045, err = 0.05 + sdist * 0.03, tx = RIM.x + (Math.random() - 0.5) * err, tz = RIM.z + (Math.random() - 0.5) * err; BV.set((tx - BP.x) / T, (RIM.y - BP.y) / T + 0.5 * G * T, (tz - BP.z) / T); prevY = BP.y; }
      if (shotQ > 0.6) shotQ = -1; }
    // pose: low dribbling stance, run cycle blends in with speed
    reset(); puffs.forEach(function (q) { q.m.material.opacity = 0; });
    root.position.set(P.x, dunkY + jumpY, P.z); root.rotation.y = yaw + (trick.k === "spin" ? Math.PI * 2 * ease(te) : 0); root.scale.setScalar(1);
    var sw = Math.sin(tNow * (7 + speed * 0.9)), k = Math.min(1, speed / 5.8), br = Math.sin(tNow * 2);
    chest.rotation.x = 0.2 + 0.02 * br; head.rotation.x = -0.18; head.rotation.z = 0.015 * Math.sin(tNow * 1.3); hips.position.y = HIPY - 0.05 + 0.03 * k * Math.abs(sw);
    LL.hp.rotation.set(lerp(-0.45, sw * 0.8, k), 0, 0.12); LL.kn.rotation.x = lerp(0.6, Math.max(0, -sw) * 0.9, k); RL.hp.rotation.set(lerp(0.25, -sw * 0.8, k), 0, -0.12); RL.kn.rotation.x = lerp(0.35, Math.max(0, sw) * 0.9, k);
    var wR = (1 + hsd) / 2, wL = 1 - wR;
    RA.sh.rotation.set(lerp(-0.9, -0.55 + 0.4 * down, wR), 0, lerp(-0.55, -0.3, wR)); RA.el.rotation.x = lerp(-0.9, -0.5 + 0.3 * down, wR);
    LA.sh.rotation.set(lerp(-0.9, -0.55 + 0.4 * down, wL), 0, lerp(0.55, 0.3, wL)); LA.el.rotation.x = lerp(-0.9, -0.5 + 0.3 * down, wL);
    if (!held && shotQ < 0 && dunkT < 0) { LA.sh.rotation.set(-sw * 0.7 * k + 0.05, 0, 0.3); RA.sh.rotation.set(sw * 0.7 * k + 0.05, 0, -0.3); LA.el.rotation.x = RA.el.rotation.x = -0.3 - 0.5 * k; chest.rotation.x = 0.1 + 0.1 * k; }
    if (shotQ >= 0) { var su = Math.sin(Math.PI * Math.min(1, shotQ / 0.6)); LA.sh.rotation.set(-2.4 * su, 0, 0.3 + 0.5 * su); RA.sh.rotation.set(-2.2 * su, 0, -0.3 - 0.4 * su); LA.el.rotation.x = RA.el.rotation.x = -0.2 * su; }
    if (dunkT >= 0) { LA.sh.rotation.set(-2.9, 0, 0.3); RA.sh.rotation.set(-2.9, 0, -0.3); LA.el.rotation.x = RA.el.rotation.x = -0.1; LL.hp.rotation.x = -0.8; RL.hp.rotation.x = 0.5; }
    tails.forEach(function (tl) { tl.update(tNow, 0.55 + k * 0.5); }); sashTails.forEach(function (j, q) { j.rotation.z = Math.sin(tNow * 2.5 + q) * 0.08; j.rotation.x = Math.sin(tNow * 2 + q) * 0.06; });
    fig.updateMatrixWorld(true); var hR = handWorld(RA), hL = handWorld(LA);
    // the ball: in his hand while dribbling (bounces with the steps), loose after a shot
    if (held) {
      var bx, by, bz;
      if (dunkT >= 0) { bx = P.x; by = dunkY + 2.9; bz = P.z; }
      else if (shotQ >= 0) { var uu = Math.min(1, shotQ / 0.3), ax = (hL.x + hR.x) / 2, az = (hL.z + hR.z) / 2, ay = (hL.y + hR.y) / 2; bx = lerp(ax, P.x, uu); bz = lerp(az, P.z, uu); by = lerp(ay, 2.7 + jumpY, uu); }
      else {
        bx = lerp(hL.x, hR.x, wR); bz = lerp(hL.z, hR.z, wR); var topY = lerp(hL.y, hR.y, wR) - 0.2; by = BR + Math.max(0, topY - BR) * (1 - down);
        if (trick.k === "behind") { var Bx = P.x - Math.sin(yaw) * 0.8, Bz = P.z - Math.cos(yaw) * 0.8, ee = ease(te), q0 = 1 - ee, s0 = trick.from > 0 ? hR : hL, e0 = hsTo > 0 ? hR : hL; bx = q0 * q0 * s0.x + 2 * q0 * ee * Bx + ee * ee * e0.x; bz = q0 * q0 * s0.z + 2 * q0 * ee * Bz + ee * ee * e0.z; }
        if (trick.k) by = lerp(by, BR + 0.3, Math.sin(Math.PI * te));
      }
      BP.set(bx, by, bz); BV.set(0, 0, 0); ball.rotation.x += dt * 5;
    } else {
      pickT -= dt; var pcs = 2, sdt = dt / pcs, s;
      for (s = 0; s < pcs; s++) {
        prevY = BP.y; BV.y -= G * sdt; BP.x += BV.x * sdt; BP.y += BV.y * sdt; BP.z += BV.z * sdt;
        if (BP.y < BR) { BP.y = BR; if (BV.y < -1.6) BV.y = -BV.y * 0.74; else BV.y = 0; var dr = Math.exp(-0.7 * sdt); BV.x *= dr; BV.z *= dr; }
        if (BP.x > HX - 1) { BP.x = HX - 1; BV.x = -Math.abs(BV.x) * 0.6; } if (BP.x < -HX + 1) { BP.x = -HX + 1; BV.x = Math.abs(BV.x) * 0.6; }
        if (BP.z > HZ - 1) { BP.z = HZ - 1; BV.z = -Math.abs(BV.z) * 0.6; } if (BP.z < -HZ + 1) { BP.z = -HZ + 1; BV.z = Math.abs(BV.z) * 0.6; }
        if (BP.z < RIM.z - RIMR - 0.1 && Math.abs(BP.x) < 1.0 && BP.y > 2.7 && BP.y < 4.3 && BP.z > RIM.z - RIMR - 0.9) { BP.z = RIM.z - RIMR - 0.1; BV.z = Math.abs(BV.z) * 0.45; }
        if (cd <= 0 && prevY > RIM.y && BP.y <= RIM.y && BV.y < 0 && Math.hypot(BP.x - RIM.x, BP.z - RIM.z) < RIMR * 0.78) addScore(lastShot > 11 ? "From downtown!" : "Splash!");
        var ex = BP.x - P.x, ez = BP.z - P.z, ed = Math.hypot(ex, ez);
        if (pickT <= 0 && ed < 1.25 && BP.y < 1.5 && dunkT < 0) { held = true; BV.set(0, 0, 0); dribPh = 0; }
      }
      ball.rotation.x += BV.z * dt / BR; ball.rotation.z -= BV.x * dt / BR;
    }
    cd -= dt;
'''
s = s[:a] + core + s[b:]

# ---------- zones: only count / open while holding the ball ----------
s = s.replace('var hit = null, allDone = true;', 'var hit = null, allDone = true, needBall = false;', 1)
oldz = 'on = d < 1.9; if (on) { hit = z; if (lap.state === "run" && !z.done) { z.done = true; updDots(); } }'
assert oldz in s
s = s.replace(oldz, 'on = d < 1.9; if (on && held) { hit = z; if (lap.state === "run" && !z.done) { z.done = true; updDots(); } } if (on && !held) needBall = true;', 1)
s = s.replace('    else if (openKey) { openKey = null; panel.classList.remove("on"); }', '    else if (openKey) { openKey = null; panel.classList.remove("on"); }\n    if (needBall && !hit) hint("Pick up the ball first");', 1)
io.open(p, "w", encoding="utf-8", newline="\n").write(s)
print("dribble patch applied")
