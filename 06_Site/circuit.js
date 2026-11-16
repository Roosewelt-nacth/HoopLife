  // ---------- hero: THE CIRCUIT, a walkable track world (idea from Bruno Simon's drivable portfolio; everything here is original) ----------
  var stage = $("stage"), ok = true;
  try { var tc = document.createElement("canvas"); ok = !!(tc.getContext("webgl2") || tc.getContext("webgl")); } catch (e) { ok = false; }
  if (!ok) { document.documentElement.classList.add("nowebgl"); stage.remove(); setTheme(); return; }
  var Q = {};
/*FIGURE*/

  // ===== world =====
  controls.enabled = false; floor.visible = false; base.visible = false;
  scene.remove(key); scene.remove(rimL); scene.remove(rimR); scene.children.filter(function (c) { return c.isHemisphereLight; }).forEach(function (h) { scene.remove(h); });
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 1.75)); renderer.toneMappingExposure = 0.78; scene.environment = null;
  camera.near = 0.5; camera.far = 140;
  function lerp(a, b, k) { return a + (b - a) * k; } function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function rng(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  var HX = 26, HZ = 17, K = 48, G = 22, BR = 0.45, TW = 2.8;                                   // slab half sizes, px per unit, gravity, ball radius, track width
  var RIM = new V3(0, 3.05, -3.4), RIMR = 0.44;
  var V2 = THREE.Vector2;

  // the track: a closed loop. START is where it begins, and where the ninja stands when the page loads.
  var pts = [[0, 12], [10, 12.6], [19, 8.5], [22.5, 0], [18.5, -8.5], [9, -13], [0, -11.5], [-9, -13], [-18.5, -8.5], [-22.5, 0], [-19, 8.5], [-10, 12.6]].map(function (p) { return new V3(p[0], 0, p[1]); });
  var curve = new THREE.CatmullRomCurve3(pts, true, "catmullrom", 0.5), PL = curve.getSpacedPoints(480), TLEN = curve.getLength();
  var START = curve.getPointAt(0), SDIR = curve.getTangentAt(0);

  // ---------- lights ----------
  var amb = new THREE.AmbientLight(0xffffff, 0.8); scene.add(amb);
  var moon = new THREE.DirectionalLight(0xdfe8ff, 1.4); moon.position.set(-8, 18, 12); moon.castShadow = true; moon.shadow.mapSize.set(2048, 2048); moon.shadow.bias = -0.0004; moon.shadow.normalBias = 0.03;
  Object.assign(moon.shadow.camera, { left: -16, right: 16, top: 12, bottom: -12, near: 1, far: 50 }); scene.add(moon); scene.add(moon.target);
  var steel = new THREE.MeshStandardMaterial({ color: 0x23242a, roughness: 0.5, metalness: 0.6 }), spots = [];
  [[-24.5, -15.5], [24.5, -15.5], [-24.5, 15.5], [24.5, 15.5], [0, -15.5]].forEach(function (p) {
    var pole = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.14, 9, 10), steel); pole.position.set(p[0], 4.5, p[1]); pole.castShadow = true; scene.add(pole);
    var head = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.3, 0.6), new THREE.MeshBasicMaterial({ color: 0xfff3d8 })); head.position.set(p[0], 9.1, p[1]); head.lookAt(0, 0, 0); scene.add(head);
    var sp = new THREE.SpotLight(0xffe9c8, 0, 60, 0.9, 0.8, 1.2); sp.position.set(p[0], 9.1, p[1]); sp.target.position.set(p[0] * 0.3, 0, p[1] * 0.3); scene.add(sp); scene.add(sp.target); spots.push(sp);
  });

  // ---------- floor: a canvas painted per theme (grid or asphalt), the track, START line, centre court ----------
  var FWc = HX * 2 * K, FHc = HZ * 2 * K, fc = document.createElement("canvas"); fc.width = FWc; fc.height = FHc;
  function px(x, z) { return [(x + HX) * K, (z + HZ) * K]; }
  var ftex = new THREE.CanvasTexture(fc); ftex.encoding = THREE.sRGBEncoding; ftex.anisotropy = 8;
  var sideMat = new THREE.MeshStandardMaterial({ color: 0x0d0d10, roughness: 0.8 }), topMat = new THREE.MeshStandardMaterial({ map: ftex, roughness: 0.85 });
  var slab = new THREE.Mesh(new THREE.BoxGeometry(HX * 2, 0.5, HZ * 2), [sideMat, sideMat, topMat, sideMat, sideMat, sideMat]); slab.position.y = -0.25; slab.receiveShadow = true; scene.add(slab);
  var TH = {
    blue:  { bg: 0x0b2140, floor: "#123a66", line: "rgba(232,241,252,.8)", lane: "rgba(232,241,252,.10)", edge: "rgba(232,241,252,.85)", chev: "rgba(232,241,252,.7)", acc: "#ff6b70", ring: 0xe8f1fc, side: 0x0d2a4c },
    night: { bg: 0x07070a, floor: "#17171b", line: "rgba(240,238,230,.7)", lane: "rgba(120,16,26,.55)", edge: "#ff3b45", chev: "rgba(255,90,100,.85)", acc: "#ff3b45", ring: 0xff2b36, side: 0x0d0d10 }
  };
  function paintFloor(name) {
    var T = TH[name], g = fc.getContext("2d"), r = rng(7), i, j; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.fillStyle = T.floor; g.fillRect(0, 0, FWc, FHc);
    if (name === "blue") {
      g.lineWidth = 1; g.strokeStyle = "rgba(232,241,252,.1)"; g.beginPath(); for (i = 0; i <= FWc; i += K / 2.4) { g.moveTo(i, 0); g.lineTo(i, FHc); } for (i = 0; i <= FHc; i += K / 2.4) { g.moveTo(0, i); g.lineTo(FWc, i); } g.stroke();
      g.lineWidth = 1.6; g.strokeStyle = "rgba(232,241,252,.26)"; g.beginPath(); for (i = 0; i <= FWc; i += K * 5) { g.moveTo(i, 0); g.lineTo(i, FHc); } for (i = 0; i <= FHc; i += K * 5) { g.moveTo(0, i); g.lineTo(FWc, i); } g.stroke();
    } else {
      for (i = 0; i < 90000; i++) { g.fillStyle = "rgba(" + (r() > 0.5 ? "255,255,255" : "0,0,0") + "," + r() * 0.05 + ")"; g.fillRect(r() * FWc, r() * FHc, 1 + r() * 2, 1 + r() * 2); }
      g.strokeStyle = "rgba(0,0,0,.5)"; g.lineWidth = 1.4; for (i = 0; i < 22; i++) { var qx = r() * FWc, qy = r() * FHc; g.beginPath(); g.moveTo(qx, qy); for (j = 0; j < 22; j++) { qx += (r() - 0.35) * 40; qy += (r() - 0.5) * 40; g.lineTo(qx, qy); } g.stroke(); }
    }
    // centre court island
    g.strokeStyle = T.line; g.lineWidth = 5; g.lineCap = "round"; g.lineJoin = "round";
    var a0 = px(-6.5, -7), a1 = px(6.5, 5.6); g.strokeRect(a0[0], a0[1], a1[0] - a0[0], a1[1] - a0[1]);
    var k0 = px(-2.4, -7), k1 = px(2.4, -1.2); g.fillStyle = name === "blue" ? "rgba(255,107,112,.18)" : "rgba(150,20,30,.42)"; g.fillRect(k0[0], k0[1], k1[0] - k0[0], k1[1] - k0[1]); g.strokeRect(k0[0], k0[1], k1[0] - k0[0], k1[1] - k0[1]);
    var fp = px(0, -1.2); g.beginPath(); g.arc(fp[0], fp[1], 1.8 * K, 0, Math.PI); g.stroke();
    var tp = px(0, 0.5); g.beginPath(); g.arc(tp[0], tp[1], 6.2 * K, Math.PI * 0.15, Math.PI * 0.85); g.stroke();
    g.save(); var cp = px(0, 3.2); g.translate(cp[0], cp[1]); g.lineWidth = 6; g.strokeStyle = T.line; var BS = 1.4 * K / 100; g.scale(BS, BS); g.translate(-100, -100); g.beginPath(); g.arc(100, 100, 84, 0, 6.283); g.stroke();
    g.beginPath(); g.moveTo(42, 42); g.bezierCurveTo(64, 76, 64, 124, 42, 158); g.moveTo(158, 42); g.bezierCurveTo(136, 76, 136, 124, 158, 158); g.moveTo(16, 100); g.lineTo(58, 100); g.moveTo(142, 100); g.lineTo(184, 100); g.moveTo(100, 16); g.lineTo(100, 60); g.moveTo(100, 140); g.lineTo(100, 184); g.stroke();
    g.strokeStyle = T.acc; g.lineWidth = 9; g.beginPath(); g.moveTo(58, 100); g.lineTo(81, 100); g.lineTo(90, 72); g.lineTo(100, 128); g.lineTo(110, 100); g.lineTo(142, 100); g.stroke(); g.restore();
    // the track lane
    function lane(w, style, glow, dash) { g.beginPath(); PL.forEach(function (p, n) { var q = px(p.x, p.z); if (n) g.lineTo(q[0], q[1]); else g.moveTo(q[0], q[1]); }); g.closePath(); g.lineWidth = w; g.strokeStyle = style; g.shadowColor = glow || "transparent"; g.shadowBlur = glow ? 26 : 0; g.setLineDash(dash || []); g.stroke(); g.shadowBlur = 0; g.setLineDash([]); }
    lane(TW * K + 10, T.edge, name === "night" ? "#ff2b36" : null); lane(TW * K - 2, T.floor, null); lane(TW * K - 2, T.lane, null);
    g.globalAlpha = 0.5; lane(5, T.chev, null, [26, 26]); g.globalAlpha = 1;
    for (i = 0; i < 28; i++) { var u = i / 28 + 0.5 / 28, c = curve.getPointAt(u), d = curve.getTangentAt(u), q = px(c.x, c.z); g.save(); g.translate(q[0], q[1]); g.rotate(Math.atan2(d.z, d.x)); g.strokeStyle = T.chev; g.lineWidth = 7; g.beginPath(); g.moveTo(-14, -16); g.lineTo(6, 0); g.lineTo(-14, 16); g.stroke(); g.restore(); }
    // START / FINISH line: a chequered strip across the track
    var sq = px(START.x, START.z); g.save(); g.translate(sq[0], sq[1]); g.rotate(Math.atan2(SDIR.z, SDIR.x)); var cell = 0.36 * K; for (i = 0; i < 2; i++) for (j = -Math.floor(TW * K / cell / 2); j < Math.floor(TW * K / cell / 2); j++) { g.fillStyle = (i + j) & 1 ? "#f4f4f2" : "#0b0b0c"; g.fillRect(i * cell - cell, j * cell, cell, cell); }
    g.rotate(-Math.PI / 2); g.fillStyle = T.chev; g.font = "900 " + 1.1 * K + "px Archivo, sans-serif"; g.textAlign = "center"; g.fillText("START", 0, -TW * K * 0.62); g.restore();
    g.fillStyle = T.chev; g.globalAlpha = 0.55; g.font = "900 " + 0.9 * K + "px Archivo, sans-serif"; g.textAlign = "center"; var tg = px(0, 14.6); g.fillText("ONE COURT. ONE FAMILY.", tg[0], tg[1]); g.globalAlpha = 1;
    ftex.needsUpdate = true; sideMat.color.setHex(T.side);
  }
  // low barrier around the slab
  var barMat = new THREE.MeshStandardMaterial({ color: 0x15161b, roughness: 0.6 }), barGlow = new THREE.MeshBasicMaterial({ color: 0xff2b36 });
  [[0, -HZ + 0.3, HX * 2, 0.5], [0, HZ - 0.3, HX * 2, 0.5], [-HX + 0.3, 0, 0.5, HZ * 2], [HX - 0.3, 0, 0.5, HZ * 2]].forEach(function (b) { var m = new THREE.Mesh(new THREE.BoxGeometry(b[2], 0.7, b[3]), barMat); m.position.set(b[0], 0.35, b[1]); m.castShadow = true; m.receiveShadow = true; scene.add(m); var gl = new THREE.Mesh(new THREE.BoxGeometry(b[2] + 0.02, 0.06, b[3] + 0.02), barGlow); gl.position.set(b[0], 0.72, b[1]); scene.add(gl); });

  // ---------- hoop on the centre island ----------
  var rimMat = new THREE.MeshStandardMaterial({ color: 0xd9531e, roughness: 0.35, metalness: 0.5, emissive: 0x000000 });
  var hpole = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.14, 4.4, 14), steel); hpole.position.set(0, 2.2, RIM.z - 2.3); hpole.castShadow = true; scene.add(hpole);
  var harm = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.12, 1.6), steel); harm.position.set(0, 3.95, RIM.z - 1.5); scene.add(harm);
  var bb = new THREE.Mesh(new THREE.BoxGeometry(2.0, 1.25, 0.08), new THREE.MeshStandardMaterial({ color: 0xf4f4f2, roughness: 0.25, transparent: true, opacity: 0.9 })); bb.position.set(0, 3.5, RIM.z - RIMR - 0.16); bb.castShadow = true; scene.add(bb);
  var bsq = new THREE.Mesh(new THREE.BoxGeometry(0.7, 0.5, 0.09), new THREE.MeshBasicMaterial({ color: 0xD7262E })); bsq.position.set(0, 3.3, RIM.z - RIMR - 0.1); scene.add(bsq);
  var rim = new THREE.Mesh(new THREE.TorusGeometry(RIMR, 0.04, 12, 40), rimMat); rim.rotation.x = Math.PI / 2; rim.position.copy(RIM); rim.castShadow = true; scene.add(rim);
  var net = new THREE.Group(); net.position.copy(RIM); scene.add(net);
  for (var ni = 0; ni < 12; ni++) { var na = ni / 12 * 6.283, nl = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.7, 5), new THREE.MeshBasicMaterial({ color: 0xf4f4f2 })); nl.position.set(Math.cos(na) * RIMR * 0.82, -0.34, Math.sin(na) * RIMR * 0.82); nl.rotation.z = Math.cos(na) * 0.2; nl.rotation.x = -Math.sin(na) * 0.2; net.add(nl); }
  var plus = (function () { var c = document.createElement("canvas"); c.width = c.height = 256; var t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; var sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthTest: false })); sp.scale.set(2.4, 2.4, 1); sp.renderOrder = 9; sp.material.opacity = 0; scene.add(sp); var x = c.getContext("2d"); x.font = "900 170px Archivo, sans-serif"; x.textAlign = "center"; x.fillStyle = "#ff3b45"; x.strokeStyle = "#fff"; x.lineWidth = 8; x.strokeText("+2", 128, 180); x.fillText("+2", 128, 180); t.needsUpdate = true; return sp; })();

  // ---------- checkpoints: the sections of this page, laid along the track ----------
  function runLine() { var best = null; SCHEDULE.forEach(function (r) { var n = nextOcc(r); if (!best || n < best.n) best = { r: r, n: n }; }); return best ? FULL[best.r.dow] + " " + fmtTime(best.r.hh, best.r.mm) + " · " + best.r.name + (best.r.sample ? " (sample)" : "") : "Runs announced soon"; }
  var IG = "https://www.instagram.com/lawrance_hooplife/";
  var JOINB = function () { return LINKS.whatsapp ? [{ t: "Join the WhatsApp group", href: LINKS.whatsapp }] : [{ t: "WhatsApp link goes live at launch", soon: true }]; };
  var ZONES = [
    { t: 0.12, name: "RUNS", title: "This week's runs", text: function () { return "Next up: " + runLine() + ". Pick a run, add it to your calendar, show up."; }, btns: [{ t: "See all runs ↓", href: "#runs" }] },
    { t: 0.28, name: "FAMILY", title: "Who we are", text: function () { return "Passion → Purpose → Content. A basketball family for Chennai, built around Lawrance's courts. All levels."; }, btns: [{ t: "Who we are ↓", href: "#family" }, { t: "Instagram", href: IG, alt: true }] },
    { t: 0.43, name: "WATCH", title: "Watch & play", text: function () { return "The 13-second intro, the ninja court game and the 3D mascot."; }, btns: [{ t: "Open ↓", href: "#watch" }, { t: "Play Ninja Court", href: "game-5v5.html", alt: true }] },
    { t: 0.58, name: "MERCH", title: "Ball keychain + jock tag", text: function () { return "A 40 mm printable basketball keychain with the pulse H. Six colourways, one first drop."; }, btns: [{ t: "See merch ↓", href: "#merch" }, { t: "Open the 3D keychain", href: "merch-ball-keychain.html", alt: true }] },
    { t: 0.73, name: "SPONSORS", title: "Back the court", text: function () { return "Court boards, jerseys, reels. Brands and promoters: DM for collaborations."; }, btns: [{ t: "Sponsor tiers ↓", href: "#sponsors" }, { t: "DM Lawrance", href: IG, alt: true }] },
    { t: 0.88, name: "JOIN", title: "Join the family", text: function () { return "The last ring before the finish. Join the group and show up for your first run."; }, btns: [{ t: "Join section ↓", href: "#join" }].concat(JOINB()) }
  ];
  function glowTex() { var c = document.createElement("canvas"); c.width = 4; c.height = 128; var x = c.getContext("2d"), gr = x.createLinearGradient(0, 0, 0, 128); gr.addColorStop(0, "rgba(255,255,255,0)"); gr.addColorStop(1, "rgba(255,255,255,0.9)"); x.fillStyle = gr; x.fillRect(0, 0, 4, 128); return new THREE.CanvasTexture(c); }
  var GT = glowTex();
  function labelSprite(txt, n) { var c = document.createElement("canvas"); c.width = 512; c.height = 160; var x = c.getContext("2d"); x.font = "900 70px Archivo, sans-serif"; x.textAlign = "center"; x.fillStyle = "#fff"; x.shadowColor = "#ff2b36"; x.shadowBlur = 20; x.fillText(n + " · " + txt, 256, 90); var t = new THREE.CanvasTexture(c); t.encoding = THREE.sRGBEncoding; var s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false })); s.scale.set(4.4, 1.38, 1); return s; }
  ZONES.forEach(function (z, i) {
    var c = curve.getPointAt(z.t); z.x = c.x; z.z = c.z; z.done = false; z.k = 0;
    var gp = new THREE.Group(); gp.position.set(c.x, 0.04, c.z); scene.add(gp); z.g = gp;
    z.ringM = new THREE.MeshBasicMaterial({ color: 0xff2b36 }); z.ring = new THREE.Mesh(new THREE.TorusGeometry(1.7, 0.09, 12, 72), z.ringM); z.ring.rotation.x = Math.PI / 2; gp.add(z.ring);
    z.discM = new THREE.MeshBasicMaterial({ color: 0xff2b36, transparent: true, opacity: 0.14, depthWrite: false }); z.disc = new THREE.Mesh(new THREE.CircleGeometry(1.7, 48), z.discM); z.disc.rotation.x = -Math.PI / 2; gp.add(z.disc);
    z.beamM = new THREE.MeshBasicMaterial({ map: GT, color: 0xff2b36, transparent: true, opacity: 0.2, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide }); z.beam = new THREE.Mesh(new THREE.CylinderGeometry(1.6, 1.6, 5.5, 40, 1, true), z.beamM); z.beam.scale.y = -1; z.beam.position.y = 2.75; gp.add(z.beam);
    z.lbl = labelSprite(z.name, i + 1); z.lbl.position.y = 5; gp.add(z.lbl);
  });
  var dotsEl = $("dots"); dotsEl.innerHTML = ZONES.map(function () { return "<i></i>"; }).join("");
  var startRing = new THREE.Mesh(new THREE.RingGeometry(1.6, 1.78, 64), new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide, transparent: true })); startRing.rotation.x = -Math.PI / 2; startRing.position.set(START.x, 0.05, START.z - 3.6 * 0); scene.add(startRing);

  // ---------- ninja, ball, input ----------
  var P = new V3(START.x - 2.2 * SDIR.x, 0, START.z - 2.2 * SDIR.z), PV = new V3(), yaw = Math.atan2(SDIR.x, SDIR.z), shotT = -1, scoreN = 0, cd = 0, keys = {}, joy = new THREE.Vector2(), tNow = 0, worldVisible = true;
  try { scoreN = parseInt(localStorage.getItem("hl_score") || "0", 10) || 0; } catch (e) {} $("score").textContent = scoreN;
  var BP = ball.position, BV = new V3(), prevY = 0; BP.set(START.x + 3.2, BR, START.z - 2.4); ball.scale.setScalar(BR / 0.2); ball.castShadow = true;
  function resetBall() { BP.set(P.x + SDIR.x * 2 + SDIR.z * 1.4, BR + 0.5, P.z + SDIR.z * 2 - SDIR.x * 1.4); BV.set(0, 0, 0); }
  function toStart() { P.set(START.x - 2.2 * SDIR.x, 0, START.z - 2.2 * SDIR.z); PV.set(0, 0, 0); yaw = Math.atan2(SDIR.x, SDIR.z); lap.state = "idle"; ZONES.forEach(function (z) { z.done = false; }); resetBall(); updDots(); $("startmsg").classList.remove("off"); }
  function shoot() {
    var dx = RIM.x - BP.x, dz = RIM.z - BP.z, dist = Math.hypot(dx, dz), near = Math.hypot(BP.x - P.x, BP.z - P.z); shotT = 0; if (near > 2.4 || BP.y > 2.2) return;
    BP.y = Math.max(BP.y, 1.6); var T = 0.8 + dist * 0.045, err = 0.05 + dist * 0.03, tx = RIM.x + (Math.random() - 0.5) * err, tz = RIM.z + (Math.random() - 0.5) * err;
    BV.set((tx - BP.x) / T, (RIM.y - BP.y) / T + 0.5 * G * T, (tz - BP.z) / T); prevY = BP.y;
  }
  var GAMEKEYS = { w: 1, a: 1, s: 1, d: 1, arrowup: 1, arrowdown: 1, arrowleft: 1, arrowright: 1, " ": 1, shift: 1, r: 1 };
  addEventListener("keydown", function (e) { var k = e.key.toLowerCase(); if (!worldVisible || !GAMEKEYS[k] || /input|textarea|select/i.test((e.target.tagName || ""))) return; if (k !== "shift" && k !== "r") e.preventDefault(); keys[k] = true; if (k === " ") shoot(); if (k === "r") resetBall(); });
  addEventListener("keyup", function (e) { keys[e.key.toLowerCase()] = false; });
  addEventListener("blur", function () { keys = {}; });
  $("shoot").addEventListener("pointerdown", function (e) { e.preventDefault(); shoot(); });
  $("toStart").addEventListener("click", toStart);
  var joyEl = $("joy"), knob = joyEl.firstElementChild, joyId = null;
  function joyMove(e) { var b = joyEl.getBoundingClientRect(), dx = (e.clientX - (b.left + b.width / 2)) / 52, dy = (e.clientY - (b.top + b.height / 2)) / 52, l = Math.hypot(dx, dy); if (l > 1) { dx /= l; dy /= l; } joy.set(dx, dy); knob.style.transform = "translate(" + dx * 38 + "px," + dy * 38 + "px)"; }
  joyEl.addEventListener("pointerdown", function (e) { joyId = e.pointerId; joyEl.setPointerCapture(joyId); joyMove(e); });
  joyEl.addEventListener("pointermove", function (e) { if (e.pointerId === joyId) joyMove(e); });
  function joyEnd(e) { if (e.pointerId === joyId) { joyId = null; joy.set(0, 0); knob.style.transform = ""; } }
  joyEl.addEventListener("pointerup", joyEnd); joyEl.addEventListener("pointercancel", joyEnd);

  // ---------- lap logic: the game starts the moment you leave the START ring ----------
  var lap = { state: "idle", t0: 0, time: 0, best: 0 }; try { lap.best = parseFloat(localStorage.getItem("hl_best") || "0") || 0; } catch (e) {}
  function fmt(s) { var m = Math.floor(s / 60); return m + ":" + pad(Math.floor(s % 60)) + "." + Math.floor(s * 10 % 10); }
  if (lap.best) $("bestT").textContent = fmt(lap.best);
  function updDots() { var d = dotsEl.children; for (var i = 0; i < d.length; i++) d[i].classList.toggle("on", ZONES[i].done); }
  var panel = $("panel"), openKey = null;
  function showPanel(key, kicker, title, text, btns) {
    if (key === openKey) return; openKey = key; if (!key) { panel.classList.remove("on"); return; }
    $("pk").textContent = kicker; $("pt").textContent = title; $("pd").textContent = text; var row = $("pb"); row.innerHTML = "";
    btns.forEach(function (b) { var el = document.createElement(b.soon ? "span" : (b.fn ? "button" : "a")); el.textContent = b.t; if (b.soon) el.className = "soon"; else if (b.fn) el.addEventListener("click", b.fn); else { el.href = b.href; if (b.alt) el.className = "alt"; if (/^https?:/.test(b.href)) { el.target = "_blank"; el.rel = "noopener"; } } row.appendChild(el); });
    panel.classList.add("on");
  }
  var doneAt = -99;

  // ---------- themes ----------
  var themeName = "blue";
  applyTheme = function (t) {
    themeName = t; var T = TH[t], blue = t === "blue"; scene.background = new THREE.Color(T.bg); scene.fog = new THREE.Fog(T.bg, 40, 95);
    amb.intensity = blue ? 1.15 : 0.5; amb.color.setHex(blue ? 0xdfe8ff : 0x23252f); moon.intensity = blue ? 1.5 : 0.3; moon.color.setHex(blue ? 0xffffff : 0x8fa3c8); spots.forEach(function (s) { s.intensity = blue ? 0 : 1.1; });
    barGlow.color.setHex(blue ? 0xe8f1fc : 0xff2b36); startRing.material.color.setHex(blue ? 0xe8f1fc : 0xffffff);
    ZONES.forEach(function (z) { z.baseCol = blue ? 0xe8f1fc : 0xff2b36; }); paintFloor(t);
  };
  applyTheme(theme);

  // ---------- frame ----------
  var camTgt = new V3(), CAMOFF = new V3(0, 13, 15.5), last = performance.now(), plusT = -9, hudT = 0, moved = false, GOLD = new THREE.Color(0xC9A24A), tmpC = new THREE.Color();
  function step(dt) {
    tNow += dt;
    var ix = (keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0) + joy.x, iz = (keys.s || keys.arrowdown ? 1 : 0) - (keys.w || keys.arrowup ? 1 : 0) + joy.y, il = Math.hypot(ix, iz);
    if (il > 1) { ix /= il; iz /= il; il = 1; }
    var sp = (keys.shift ? 9.2 : 5.8) * il, tvx = il > 0 ? ix / il * sp : 0, tvz = il > 0 ? iz / il * sp : 0; PV.x = lerp(PV.x, tvx, Math.min(1, dt * 10)); PV.z = lerp(PV.z, tvz, Math.min(1, dt * 10));
    P.x = clamp(P.x + PV.x * dt, -HX + 1.4, HX - 1.4); P.z = clamp(P.z + PV.z * dt, -HZ + 1.4, HZ - 1.4);
    var speed = Math.hypot(PV.x, PV.z); if (speed > 0.4) { yaw = Math.atan2(PV.x, PV.z); if (!moved) { moved = true; $("startmsg").classList.add("off"); $("keys").style.opacity = 0.3; } }
    // ball
    var pcs = 2, sdt = dt / pcs, s;
    for (s = 0; s < pcs; s++) {
      prevY = BP.y; BV.y -= G * sdt; BP.x += BV.x * sdt; BP.y += BV.y * sdt; BP.z += BV.z * sdt;
      if (BP.y < BR) { BP.y = BR; if (BV.y < -1.6) BV.y = -BV.y * 0.74; else BV.y = 0; var dr = Math.exp(-0.7 * sdt); BV.x *= dr; BV.z *= dr; }
      if (BP.x > HX - 1) { BP.x = HX - 1; BV.x = -Math.abs(BV.x) * 0.6; } if (BP.x < -HX + 1) { BP.x = -HX + 1; BV.x = Math.abs(BV.x) * 0.6; }
      if (BP.z > HZ - 1) { BP.z = HZ - 1; BV.z = -Math.abs(BV.z) * 0.6; } if (BP.z < -HZ + 1) { BP.z = -HZ + 1; BV.z = Math.abs(BV.z) * 0.6; }
      if (BP.z < RIM.z - RIMR - 0.1 && Math.abs(BP.x) < 1.0 && BP.y > 2.7 && BP.y < 4.3 && BP.z > RIM.z - RIMR - 0.9) { BP.z = RIM.z - RIMR - 0.1; BV.z = Math.abs(BV.z) * 0.45; }
      if (cd <= 0 && prevY > RIM.y && BP.y <= RIM.y && BV.y < 0 && Math.hypot(BP.x - RIM.x, BP.z - RIM.z) < RIMR * 0.78) { scoreN++; cd = 1.4; plusT = tNow; $("score").textContent = scoreN; try { localStorage.setItem("hl_score", String(scoreN)); } catch (e) {} }
      var ex = BP.x - P.x, ez = BP.z - P.z, ed = Math.hypot(ex, ez);
      if (ed < 0.95 && BP.y < 2.2) { var nx = ex / (ed || 1), nz = ez / (ed || 1); BP.x = P.x + nx * 0.95; BP.z = P.z + nz * 0.95; BV.x = nx * 3.2 + PV.x * 1.15; BV.z = nz * 3.2 + PV.z * 1.15; if (BV.y < 3) BV.y = 3; }
    }
    cd -= dt; ball.rotation.x += BV.z * dt / BR; ball.rotation.z -= BV.x * dt / BR;
    // pose
    reset(); puffs.forEach(function (q) { q.m.material.opacity = 0; });
    root.position.set(P.x, 0, P.z); root.rotation.y = yaw; root.scale.setScalar(1);
    var sw = Math.sin(tNow * (7 + speed * 0.9)), k = Math.min(1, speed / 5.8), br = Math.sin(tNow * 2);
    chest.rotation.x = 0.02 * br + 0.14 * k; head.rotation.z = 0.015 * Math.sin(tNow * 1.3); hips.position.y = HIPY - 0.03 * k + 0.035 * k * Math.abs(sw);
    LL.hp.rotation.x = sw * 0.8 * k; RL.hp.rotation.x = -sw * 0.8 * k; LL.kn.rotation.x = Math.max(0, -sw) * 0.9 * k; RL.kn.rotation.x = Math.max(0, sw) * 0.9 * k; LL.hp.rotation.z = 0.1; RL.hp.rotation.z = -0.1;
    LA.sh.rotation.set(-sw * 0.7 * k + 0.05, 0, 0.3); RA.sh.rotation.set(sw * 0.7 * k + 0.05, 0, -0.3); LA.el.rotation.x = RA.el.rotation.x = -0.3 - 0.5 * k;
    if (shotT >= 0) { shotT += dt; var u = shotT / 0.55; if (u >= 1) shotT = -1; else { var up = Math.sin(Math.PI * u); LA.sh.rotation.set(-2.4 * up, 0, 0.3 + 0.5 * up); RA.sh.rotation.set(-2.2 * up, 0, -0.3 - 0.4 * up); LA.el.rotation.x = RA.el.rotation.x = -0.2 * up; root.position.y = 0.5 * up; } }
    tails.forEach(function (tl) { tl.update(tNow, 0.55 + k * 0.5); }); sashTails.forEach(function (j, q) { j.rotation.z = Math.sin(tNow * 2.5 + q) * 0.08; j.rotation.x = Math.sin(tNow * 2 + q) * 0.06; });
    // hoop
    var hs = Math.max(0, 1 - (tNow - plusT) / 1.2); rimMat.emissive.setRGB(0.9 * hs, 0.12 * hs, 0.1 * hs); net.scale.set(1, 1 + 0.35 * Math.sin(Math.min(1, (tNow - plusT) / 0.5) * Math.PI) * (hs > 0 ? 1 : 0), 1);
    plus.material.opacity = Math.max(0, Math.min(1, (tNow - plusT) * 6)) * Math.max(0, 1 - (tNow - plusT) / 1.5); plus.position.set(RIM.x, RIM.y + 0.9 + (tNow - plusT) * 0.9, RIM.z + 0.4);
    // lap + checkpoints
    var dStart = Math.hypot(P.x - START.x, P.z - START.z);
    if (lap.state === "idle" && dStart > 3.2 && moved) { lap.state = "run"; lap.t0 = tNow; ZONES.forEach(function (z) { z.done = false; }); updDots(); }
    var hit = null, allDone = true;
    ZONES.forEach(function (z, i) {
      var d = Math.hypot(P.x - z.x, P.z - z.z), on = d < 1.9; if (on) { hit = z; if (lap.state === "run" && !z.done) { z.done = true; updDots(); } }
      if (!z.done) allDone = false; z.k = lerp(z.k, on ? 1 : 0, Math.min(1, dt * 8));
      var next = lap.state === "run" && !z.done && ZONES.every(function (q, j) { return j >= i || q.done; });          // the ring you should go to next pulses
      var pulse = 1 + 0.03 * Math.sin(tNow * 3 + i) + 0.12 * z.k + (next ? 0.08 * Math.sin(tNow * 6) : 0);
      z.ring.scale.set(pulse, pulse, pulse); tmpC.setHex(z.baseCol || 0xff2b36); if (z.done) tmpC.copy(GOLD); z.ringM.color.copy(tmpC); z.discM.color.copy(tmpC); z.beamM.color.copy(tmpC);
      z.discM.opacity = 0.12 + 0.36 * z.k + (next ? 0.1 : 0); z.beamM.opacity = 0.2 + 0.4 * z.k + (next ? 0.15 : 0); z.lbl.position.y = 5 + 0.15 * Math.sin(tNow * 2 + i);
    });
    if (lap.state === "run") { lap.time = tNow - lap.t0; if (allDone && dStart < 2.6) { lap.state = "done"; if (!lap.best || lap.time < lap.best) { lap.best = lap.time; $("bestT").textContent = fmt(lap.best); try { localStorage.setItem("hl_best", String(lap.best)); } catch (e) {} } doneAt = tNow; } }
    var pulseS = 1 + 0.05 * Math.sin(tNow * 3); startRing.scale.set(pulseS, pulseS, pulseS); startRing.material.opacity = lap.state === "idle" ? 1 : 0.35;
    if (lap.state === "done") { showPanel("lap", "Lap complete", fmt(lap.time) + (lap.best === lap.time ? " · new best!" : ""), "You ran the whole circuit. The last step is yours: join the family and show up for a run.", JOINB().concat([{ t: "Run again", fn: function () { lap.state = "idle"; ZONES.forEach(function (z) { z.done = false; }); updDots(); showPanel(null); openKey = null; panel.classList.remove("on"); } }])); if (tNow - doneAt > 12) { lap.state = "idle"; ZONES.forEach(function (z) { z.done = false; }); updDots(); openKey = null; panel.classList.remove("on"); } }
    else if (hit) { var zi = ZONES.indexOf(hit); showPanel("z" + zi, "Checkpoint " + (zi + 1) + " of 6", hit.title, hit.text(), hit.btns); }
    else if (openKey) { openKey = null; panel.classList.remove("on"); }
    hudT += dt; if (hudT > 0.09) { hudT = 0; $("lapT").textContent = fmt(lap.state === "idle" ? 0 : lap.time); }
    // camera
    camTgt.lerp(new V3(P.x * 0.9, 1.0, P.z * 0.9 - 1.2), Math.min(1, dt * 4)); camera.position.copy(camTgt).add(CAMOFF); camera.lookAt(camTgt);
  }
  function resize() { var W = stage.clientWidth, H = stage.clientHeight; renderer.setSize(W, H, false); camera.aspect = W / H; camera.fov = W < H ? 56 : (W / H < 1.5 ? 42 : 34); camera.updateProjectionMatrix(); }
  addEventListener("resize", resize); resize();
  camTgt.set(P.x * 0.9, 1, P.z * 0.9 - 1.2); camera.position.copy(camTgt).add(CAMOFF);
  function frame(now) { requestAnimationFrame(frame); var dt = Math.min(0.05, (now - last) / 1000); last = now; if (!worldVisible || document.hidden) return; step(dt); renderer.render(scene, camera); }
  if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { worldVisible = es[0].isIntersecting; if (!worldVisible) { keys = {}; panel.classList.remove("on"); openKey = null; } }, { threshold: 0.15 }).observe($("world"));
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { paintFloor(themeName); step(0.016); renderer.render(scene, camera); requestAnimationFrame(frame); });
