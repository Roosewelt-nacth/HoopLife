  // ===== Hooper makeover (shared by the sheet and the site) =====
  // Not a ninja any more: a street hooper in a black hoodie (hood up), a red full-face mask with white angular lens eyes
  // (from his profile picture; an original mask design), shorts, socks and white sneakers.
  function hooperLook(kit) {
    var tan = 0xb27a50, redHex = [0xae0d14, 0x700a0e];
    var maskM = vinyl(0xc4121b, { roughness: 0.5, clearcoat: 0.3 }), legM = vinyl(tan, { roughness: 0.55 }), sockM = vinyl(0xf1f1ee, { roughness: 0.8 }), shortsM = vinyl(0x1a1a1f, { roughness: 0.75 }),
      shoeM = vinyl(0xf4f4f1, { roughness: 0.45, clearcoat: 0.3 }), soleM = vinyl(0xD7262E, { roughness: 0.6 }), cordM = vinyl(0xe9e9e4, { roughness: 0.7 }), lensM = new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 0.45, roughness: 0.3 }), lineM = new THREE.MeshBasicMaterial({ color: 0x0c0c0e });
    // 1. face = red mask (the hood cut-out shows it); hands and legs get a skin tone
    head.children.forEach(function (c) { if (c.material === M.skin) c.material = maskM; });
    M.skin.color.setHex(tan);
    // 2. take away the ninja pieces: bandana, knot, tails, rolled edges, brows, sash, lapels, belt knot, red line, old eyes
    head.traverse(function (o) { var ms = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : []; ms.forEach(function (m) { if (m.color && redHex.indexOf(m.color.getHex()) >= 0) o.visible = false; if (m === M.brow || m === M.eye || m === M.shine) o.visible = false; }); });
    chest.children.forEach(function (o) { if (o.material === M.sash || o.material === M.rimRed || (o.geometry && o.geometry.type === "TubeGeometry")) o.visible = false; if (o.isGroup) o.traverse(function (q) { if (q.material === M.sash) q.visible = false; }); });
    sashTails.forEach(function (j) { j.visible = false; });
    // 3. white lens eyes with a black outline, angled in
    [-1, 1].forEach(function (s) {
      var P = [[-0.092, -0.03], [-0.02, 0.014], [0.076, 0.052], [0.118, 0.036], [0.106, -0.006], [0.02, -0.052]].map(function (p) { return new THREE.Vector2(s * p[0], p[1]); }); if (s < 0) P.reverse();
      var shp = new THREE.Shape(P), x = s * 0.185, y = 0.005, z = frontZ(x, y, 0.985), pad = 1.2;
      var line = new THREE.Mesh(new THREE.ShapeGeometry(shp), lineM); line.scale.set(pad * 1.28, pad * 1.62, 1); line.position.set(x - s * 0.006, y, z + 0.003); line.rotation.y = s * 0.3; head.add(line);
      var lens = new THREE.Mesh(new THREE.ShapeGeometry(shp), lensM); lens.scale.set(1.3, 1.42, 1); lens.position.set(x, y, z + 0.007); lens.rotation.y = s * 0.3; head.add(lens);
    });
    if (kit !== "game") {
    // 4. hoodie details: ribbed hem, kangaroo pocket, two drawstrings
    var hem = add(lathe([[0.164, 0.0], [0.172, 0.0], [0.172, 0.045], [0.164, 0.045]], 72), M.suit2, chest); hem.scale.set(SX, 1, SZ);
    var pocket = add(new THREE.BoxGeometry(0.19, 0.085, 0.03), M.suit2, chest, 0, 0.13, frontBody(0, 0.13) + 0.012); pocket.rotation.x = -0.12;
    [-1, 1].forEach(function (s) { var cd = add(new THREE.CapsuleGeometry(0.0065, 0.13, 4, 8), cordM, chest, s * 0.04, 0.4, frontBody(s * 0.04, 0.4) + 0.017); cd.rotation.z = s * 0.06; add(new THREE.SphereGeometry(0.011, 10, 8), cordM, chest, s * 0.046, 0.325, frontBody(s * 0.046, 0.325) + 0.019); });
    }
    // 5. shorts, bare knee and calf, white socks and sneakers
    [LL, RL].forEach(function (L) {
      add(lathe([[0, 0.035], [0.104, 0.035], [0.116, -0.06], [0.126, -0.205], [0, -0.205]], 40), shortsM, L.hp);
      var hemT = add(new THREE.TorusGeometry(0.126, 0.007, 8, 40), soleM, L.hp, 0, -0.205, 0); hemT.rotation.x = Math.PI / 2;
      L.kn.children.forEach(function (c, i) { if (i === 0 || i === 1) c.material = legM; if (i === 2) c.material = sockM; });
      add(new THREE.CylinderGeometry(0.058, 0.064, 0.115, 28), sockM, L.kn, 0, -0.105, 0);
      L.ft.children.forEach(function (c, i) { c.material = (i === 0 || i === 1) ? shoeM : (i === 2 ? soleM : sockM); });
      L.ft.scale.set(1.12, 1.12, 1.12);
    });
  }

  // Game kit from his pinned reels: black + lime sleeveless jersey, red + white shorts over black leggings, bare arms.
  function gameKit() {
    var lime = vinyl(0xb8e61e, { roughness: 0.6 }), jersey = vinyl(0x0f0f12, { roughness: 0.7 }), arm = vinyl(0x5a3622, { roughness: 0.55 }), shortsR = vinyl(0xD7262E, { roughness: 0.7 }), white = vinyl(0xf3f3ef, { roughness: 0.7 }), blk = vinyl(0x101013, { roughness: 0.7 });
    M.skin.color.setHex(0x5a3622);
    torso.material = jersey;
    [LA, RA].forEach(function (A) { A.sh.children.forEach(function (c, i) { if (i < 2) c.material = arm; }); A.el.children.forEach(function (c, i) { if (i < 2) c.material = arm; if (i === 2) c.material = shortsR; }); });
    var neck = add(new THREE.TorusGeometry(0.1, 0.011, 8, 40), lime, chest, 0, 0.49, 0.02); neck.rotation.x = Math.PI / 2 - 0.35;
    var hem = add(lathe([[0.164, 0.0], [0.172, 0.0], [0.172, 0.04], [0.164, 0.04]], 72), lime, chest); hem.scale.set(SX, 1, SZ);
    var cv = document.createElement("canvas"); cv.width = 128; cv.height = 96; var cx = cv.getContext("2d"); cx.fillStyle = "#b8e61e"; cx.font = "900 70px Archivo, Arial, sans-serif"; cx.textAlign = "center"; cx.fillText("HL", 64, 72); var tx = new THREE.CanvasTexture(cv); tx.encoding = THREE.sRGBEncoding;
    var num = new THREE.Mesh(new THREE.PlaneGeometry(0.12, 0.09), new THREE.MeshBasicMaterial({ map: tx, transparent: true })); num.position.set(0, 0.3, frontBody(0, 0.3) + 0.016); chest.add(num);

    // shorts: red body, white hem; leggings stay black below the knee
    [LL, RL].forEach(function (L) { L.hp.children.forEach(function (c) { if (c.geometry && c.geometry.type === "LatheGeometry" && c.material !== M.suit) c.material = shortsR; if (c.geometry && c.geometry.type === "TorusGeometry") c.material = white; }); L.kn.children.forEach(function (c, i) { if (i === 0 || i === 1) c.material = blk; }); });
  }