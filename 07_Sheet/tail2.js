  // ---------- the views (layout follows the reference sheet: head study, uniform detail, big low-angle hero, turnaround, footwear, notes) ----------
  var S = 1.6, V = {};
  function bodyBox() { return new THREE.Box3().setFromObject(root); }
  function holdBall(hand, dy) { var hd = hand.hand.getWorldPosition(new V3()); ball.visible = true; ball.scale.setScalar(1.7); ball.position.set(hd.x, hd.y - (dy || 0.38), hd.z + 0.03); ball.rotation.set(0.1, 0.4, 0); fig.updateMatrixWorld(true); }
  function build() {
    var out = {}, i;
    setPose("stance"); var box = bodyBox(), BH = box.max.y - box.min.y, headH = HH; out.BH = BH; out.heads = BH / headH;
    // 01 head study
    [["h_front", 0], ["h_tq", 0.8]].forEach(function (v) { setPose("stance"); root.rotation.y = v[1]; fig.updateMatrixWorld(true); out[v[0]] = shoot(fit(head, 320, 300, 1.22), 320, 300, S); });
    // 02 uniform detail
    setPose("stance"); root.rotation.y = 0; fig.updateMatrixWorld(true);
    out.jersey = shoot(ortho(0, box.min.y + BH * 0.5, BH * 0.34, 220, 270), 220, 270, S);
    out.shorts = shoot(ortho(0, box.min.y + BH * 0.27, BH * 0.3, 220, 270), 220, 270, S);
    setPose("stance"); root.rotation.y = 0.9; fig.updateMatrixWorld(true); out.arm = shoot(fit(LA.sh, 220, 270, 1.3), 220, 270, S);
    // 03 turnaround
    [["t_front", 0], ["t_side", Math.PI / 2], ["t_back", Math.PI]].forEach(function (v) { setPose("stance"); root.rotation.y = v[1]; fig.updateMatrixWorld(true); out[v[0]] = shoot(fit(root, 210, 430, 1.1), 210, 430, S); });
    // 04 footwear
    [["f_side", Math.PI / 2], ["f_back", Math.PI], ["f_tq", 0.7]].forEach(function (v) { setPose("stance"); root.rotation.y = v[1]; fig.updateMatrixWorld(true); out[v[0]] = shoot(fit(RL.ft, 210, 160, 2.4), 210, 160, S); });
    // 05 small action pose for the notes
    setPose("dribble"); root.rotation.y = 0.5; fig.updateMatrixWorld(true); holdBall(RA, 0.38); out.note = shoot(fit(root, 200, 260, 1.15), 200, 260, S);
    // hero: low angle, ball held at his side, looking down at the viewer
    setPose("stance"); root.rotation.y = -0.35; head.rotation.x = 0.12; fig.updateMatrixWorld(true); holdBall(RA, 0.38);
    out.hero = shoot(persp(36, 700, 1100, 1.2, 0.25, 4.1, 0, 1.38, 0), 700, 1100, S);
    return out;
  }

  // ---------- the sheet ----------
  var CW = 2300, CH = 1250, cvs = document.getElementById("sheet"), g = cvs.getContext("2d"), PEN = "#26262c", FAINT = "rgba(38,38,44,.38)";
  function T(str, x, y, font, col, al) { g.font = font; g.fillStyle = col || PEN; g.textAlign = al || "left"; g.fillText(str, x, y); }
  function line(x1, y1, x2, y2, w, col) { g.strokeStyle = col || PEN; g.lineWidth = w || 1.6; g.lineCap = "round"; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); }
  function arrow(x1, y1, cx, cy, x2, y2) { g.strokeStyle = PEN; g.lineWidth = 1.7; g.lineCap = "round"; g.beginPath(); g.moveTo(x1, y1); g.quadraticCurveTo(cx, cy, x2, y2); g.stroke(); var a = Math.atan2(y2 - cy, x2 - cx); g.beginPath(); g.moveTo(x2, y2); g.lineTo(x2 - 11 * Math.cos(a - 0.45), y2 - 11 * Math.sin(a - 0.45)); g.moveTo(x2, y2); g.lineTo(x2 - 11 * Math.cos(a + 0.45), y2 - 11 * Math.sin(a + 0.45)); g.stroke(); }
  function cross(x, y, r) { r = r || 12; g.strokeStyle = FAINT; g.lineWidth = 1.2; g.beginPath(); g.moveTo(x - r, y); g.lineTo(x + r, y); g.moveTo(x, y - r); g.lineTo(x, y + r); g.stroke(); }
  function label(str, x, y) { T(str, x, y, "700 13px 'JetBrains Mono', monospace", FAINT); }
  function cap(str, x, y, sz) { T(str, x, y, "700 " + (sz || 24) + "px Caveat, cursive"); }
  function cell(img, x, y, w, h) { g.strokeStyle = "rgba(38,38,44,.16)"; g.lineWidth = 1.2; g.strokeRect(x, y, w, h); g.drawImage(img, x, y, w, h); }
  function ruler(x, y0, y1, n) { line(x, y0, x, y1, 1.4, FAINT); for (var i = 0; i <= n; i++) { var y = y0 + (y1 - y0) * i / n, long = i % 5 === 0; line(x - (long ? 12 : 6), y, x, y, 1.2, FAINT); } }
  function sheet(V) {
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = "#f6f3ec"; g.fillRect(0, 0, CW, CH);
    var r = 11; for (var i = 0; i < 60000; i++) { r = (r * 16807) % 2147483647; var a = r / 2147483647; r = (r * 16807) % 2147483647; var b = r / 2147483647; g.fillStyle = "rgba(90,70,40," + (0.012 + a * 0.03) + ")"; g.fillRect(a * CW, b * CH, 1.2, 1.2); }
    [[34, 34], [CW - 34, 34], [34, CH - 34], [CW - 34, CH - 34], [CW / 2, 34], [CW / 2, CH - 34], [770, CH / 2], [1530, CH / 2]].forEach(function (p) { cross(p[0], p[1]); });
    g.strokeStyle = "rgba(38,38,44,.25)"; g.lineWidth = 1.4; g.strokeRect(20, 20, CW - 40, CH - 40);
    // ---- left column ----
    T("Street Hooper", 70, 108, "900 62px Archivo, sans-serif"); line(70, 126, 760, 126, 1.5, FAINT);
    label("CHARACTER", 70, 158); T("Lawrance", 220, 158, "700 22px Caveat, cursive"); label("CONCEPT", 420, 158); T("masked street hooper", 520, 158, "700 22px Caveat, cursive");
    label("BASE", 70, 190); T("Chennai concrete courts", 220, 190, "700 22px Caveat, cursive"); label("ID", 560, 190); T("HL-01", 600, 190, "700 22px Caveat, cursive");
    label("[01]  HEAD STUDY", 70, 262); cell(V.h_front, 70, 280, 320, 300); cell(V.h_tq, 410, 280, 320, 300);
    cap("red full-face mask,", 74, 604); cap("white angular eyes", 74, 632); arrow(300, 600, 340, 590, 360, 520); cap("hood always up", 430, 612); arrow(520, 596, 540, 580, 560, 540);
    label("[02]  UNIFORM DETAIL", 70, 690); cell(V.jersey, 70, 708, 220, 270); cell(V.shorts, 310, 708, 220, 270); cell(V.arm, 550, 708, 220, 270);
    cap("jersey, black + lime", 72, 1004, 22); cap("shorts, red + white", 312, 1004, 22); cap("bare arm, wristband", 552, 1004, 22);
    cap("kit from his own reels:", 74, 1066, 26); cap("black + lime jersey, red + white shorts,", 74, 1096, 26); cap("black leggings under, white sneakers.", 74, 1126, 26);
    T("MADE BY HOOPLIFE", 70, 1212, "700 13px 'JetBrains Mono', monospace", FAINT);
    // ---- hero ----
    ruler(800, 130, 1190, 20); label("HEAD", 806, 168); label("2 HEADS", 806, 656); T("≈ " + V.heads.toFixed(1) + " heads tall", 812, 1205, "700 22px Caveat, cursive");
    g.drawImage(V.hero, 810, 80, 700, 1100);
    g.save(); g.translate(1420, 520); g.rotate(-0.17); cap("One court.", 0, 0, 40); cap("One family.", 18, 44, 40); g.restore();
    // ---- right column ----
    label("[03]  TURNAROUND", 1560, 100); [["t_front", "front"], ["t_side", "side"], ["t_back", "back"]].forEach(function (t, i) { var x = 1560 + i * 230; cell(V[t[0]], x, 118, 210, 430); cap(t[1], x + 6, 540, 22); });
    line(2262, 130, 2262, 540, 1.4, FAINT); line(2254, 130, 2270, 130, 1.4, FAINT); line(2254, 540, 2270, 540, 1.4, FAINT);
    label("[04]  FOOTWEAR DETAIL", 1560, 610); [["f_side", "side view"], ["f_back", "back view"], ["f_tq", "detail"]].forEach(function (t, i) { var x = 1560 + i * 230; cell(V[t[0]], x, 628, 210, 160); cap(t[1], x + 6, 812, 22); });
    label("[05]  NOTES", 1560, 880); cell(V.note, 2040, 892, 200, 260);
    ["mask on, hood up, always.", "ball never far from his hand:", "crossover, spin, behind the back.", "captions pop in black labels,", "like his reels.", "home court: Chennai concrete,", "orange hoop posts."].forEach(function (n, i) { cap("· " + n, 1560, 930 + i * 34, 25); });
  }

  (document.fonts ? document.fonts.ready : Promise.resolve()).then(function () { var V0 = build(); window.__V = V0; sheet(V0); document.title = "Street Hooper · SHEET READY"; });
