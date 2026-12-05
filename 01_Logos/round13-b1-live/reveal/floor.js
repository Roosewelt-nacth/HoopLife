/* HoopLife reveal: a night street court seen through a real perspective camera (WebGL). The floor is two procedural textures
   (wide court 30 x 30 m and a 4.8 m centre detail at ~427 px/m) plus an emissive layer for the neon heartbeat; lighting is
   floodlight pools + ambient + distance fog in the shader. Uses film.html globals at call time (p3draw, pulseP, toS, C, W, H).
   World: x across the court, z along it (camera side +z), y up, metres. */
'use strict';
const FLOOR = (() => {
  const S = 2048, WIDE = 30, DET = 4.8;
  let gl, prog, U = {}, ready = false, glc;
  let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

  function fbm(n, cells0, oct, sd) {           // fractal value noise, n x n, values ~0..1
    seed = sd; const out = new Float32Array(n * n);
    let amp = 1, tot = 0;
    for (let o = 0; o < oct; o++) {
      const c = cells0 << o, g = new Float32Array((c + 1) * (c + 1)); for (let i = 0; i < g.length; i++) g[i] = rnd();
      for (let y = 0; y < n; y++) { const fy = y / n * c, iy = fy | 0, ty = fy - iy, sy = ty * ty * (3 - 2 * ty);
        for (let x = 0; x < n; x++) { const fx = x / n * c, ix = fx | 0, tx = fx - ix, sx = tx * tx * (3 - 2 * tx), k = iy * (c + 1) + ix;
          const a = g[k] + (g[k + 1] - g[k]) * sx, b = g[k + c + 1] + (g[k + c + 2] - g[k + c + 1]) * sx; out[y * n + x] += (a + (b - a) * sy) * amp; } }
      tot += amp; amp *= .5;
    }
    for (let i = 0; i < out.length; i++) out[i] /= tot; return out;
  }
  const cvs = (n = S) => { const c = document.createElement('canvas'); c.width = c.height = n; return c; };

  function asphalt(span, sd) {                  // aggregate speckle, tone drift, cracks, stains
    const c = cvs(), g = c.getContext('2d'), N = 512, big = fbm(N, 3, 5, sd), id = g.createImageData(S, S), d = id.data;
    seed = sd * 7 + 1; const fine = span < 10;
    for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
      const b = big[((y * N / S) | 0) * N + ((x * N / S) | 0)], r = rnd();
      let v = 30 + (b - .5) * 26 + (r - .5) * (fine ? 22 : 12); if (r > (fine ? .992 : .996)) v += 38; if (r < .004) v -= 14;
      const i = (y * S + x) * 4; d[i] = v; d[i + 1] = v; d[i + 2] = v + 2; d[i + 3] = 255;
    }
    g.putImageData(id, 0, 0);
    const ppm = S / span;
    g.strokeStyle = 'rgba(8,8,9,.55)'; g.lineCap = 'round';
    for (let k = 0; k < (fine ? 7 : 26); k++) {      // cracks: random walks
      let x0 = rnd() * S, y0 = rnd() * S, a = rnd() * 6.3; g.lineWidth = (fine ? 3 : 1.4) * (.6 + rnd()); g.beginPath(); g.moveTo(x0, y0);
      for (let s = 0; s < 60; s++) { a += (rnd() - .5) * .9; x0 += Math.cos(a) * ppm * .07; y0 += Math.sin(a) * ppm * .07; g.lineTo(x0, y0); } g.stroke();
    }
    for (let k = 0; k < (fine ? 5 : 18); k++) { const x0 = rnd() * S, y0 = rnd() * S, r = ppm * (.2 + rnd() * .9), gr = g.createRadialGradient(x0, y0, 0, x0, y0, r);
      gr.addColorStop(0, 'rgba(0,0,0,.22)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(x0 - r, y0 - r, 2 * r, 2 * r); }
    return c;
  }
  function wear(c, span, sd, keep = .62) {     // knock worn holes out of a paint layer
    const N = 512, n = fbm(N, span < 10 ? 10 : 24, 4, sd), m = cvs(N), g = m.getContext('2d'), id = g.createImageData(N, N);
    seed = sd + 3;
    for (let i = 0; i < N * N; i++) { const v = n[i] + (rnd() - .5) * .18; id.data[i * 4 + 3] = v > keep ? Math.min(255, (v - keep) * 2200) : 0; }
    g.putImageData(id, 0, 0); const cg = c.getContext('2d'); cg.save(); cg.globalCompositeOperation = 'destination-out'; cg.drawImage(m, 0, 0, S, S); cg.restore();
  }
  function lines(g, span, ppm) {                // FIBA lines in world metres -> canvas
    const P = (x, z) => [(x / span + .5) * S, (z / span + .5) * S];
    g.strokeStyle = 'rgba(236,234,228,.82)'; g.lineWidth = .05 * ppm; g.lineCap = 'butt';
    const L = (pts) => { g.beginPath(); pts.forEach((p, i) => { const q = P(...p); i ? g.lineTo(...q) : g.moveTo(...q); }); g.stroke(); };
    const A = (cx, cz, r, a0, a1) => { const q = P(cx, cz); g.beginPath(); g.arc(q[0], q[1], r * ppm, a0, a1); g.stroke(); };
    L([[-7.5, -14], [7.5, -14], [7.5, 14], [-7.5, 14], [-7.5, -14]]);
    L([[-7.5, 0], [-1.8, 0]]); L([[1.8, 0], [7.5, 0]]); A(0, 0, 1.8, 0, Math.PI * 2);
    for (const s of [-1, 1]) {
      L([[-2.45, s * 14], [-2.45, s * 8.2], [2.45, s * 8.2], [2.45, s * 14]]); A(0, s * 8.2, 1.8, 0, Math.PI * 2);
      const by = s * 12.425, dy = Math.sqrt(6.75 ** 2 - 6.6 ** 2), a0 = Math.asin(dy / 6.75);
      L([[-6.6, s * 14], [-6.6, by - s * dy]]); L([[6.6, s * 14], [6.6, by - s * dy]]);
      if (s < 0) A(0, by, 6.75, a0, Math.PI - a0); else A(0, by, 6.75, Math.PI + a0, 2 * Math.PI - a0);
    }
  }
  const MARK_M = 3.52;                            // P3 width in metres (disc radius 1.55 m inside the 1.8 m centre circle)
  function buildTextures() {
    // wide
    const w = asphalt(WIDE, 5), wp = cvs(); lines(wp.getContext('2d'), WIDE, S / WIDE); wear(wp, WIDE, 9, .6);
    w.getContext('2d').drawImage(wp, 0, 0);
    // centre detail: asphalt, lines, the painted P3, scuffs
    const d = asphalt(DET, 5), dp = cvs(), dg = dp.getContext('2d'), ppm = S / DET; lines(dg, DET, ppm);
    const m = cvs(); p3draw(m.getContext('2d'), S, MARK_M * ppm, '#ECEAE4', '#D7262E'); dg.drawImage(m, 0, 0);
    wear(dp, DET, 21, .71);
    const g = d.getContext('2d'); g.drawImage(dp, 0, 0);
    seed = 77; g.lineCap = 'round';
    for (let k = 0; k < 40; k++) {                // sneaker scuffs (dark rubber arcs)
      const x0 = rnd() * S, y0 = rnd() * S, r = ppm * (.15 + rnd() * .5), a = rnd() * 6.3;
      g.strokeStyle = `rgba(10,10,10,${.18 + rnd() * .25})`; g.lineWidth = ppm * (.012 + rnd() * .02); g.beginPath(); g.arc(x0, y0, r, a, a + .4 + rnd() * .9); g.stroke();
    }
    // emissive: the heartbeat only, as neon (soft halo + core)
    const e = cvs(), eg = e.getContext('2d'); eg.fillStyle = '#000'; eg.fillRect(0, 0, S, S);
    const k = MARK_M * ppm / 200, pts = toS(pulseP(1), S / 2, S / 2, k);
    const pl = (lw, col, blur) => { eg.save(); eg.filter = blur ? `blur(${blur}px)` : 'none'; eg.strokeStyle = col; eg.lineWidth = lw; eg.lineJoin = 'round'; eg.beginPath(); pts.forEach((p, i) => i ? eg.lineTo(p[0], p[1]) : eg.moveTo(p[0], p[1])); eg.stroke(); eg.restore(); };
    pl(14.5 * k * 3.2, 'rgb(150,10,16)', 60); pl(14.5 * k * 1.4, 'rgb(230,40,46)', 22); pl(8 * k * .55, 'rgb(255,120,108)', 0);
    return { w, d, e };
  }

  function init() {
    glc = document.createElement('canvas'); glc.width = W; glc.height = H;
    gl = glc.getContext('webgl', { preserveDrawingBuffer: true, antialias: true });
    if (!gl) throw new Error('no webgl');
    const vs = `attribute vec2 a; uniform mat4 M; varying vec2 v; void main(){ v=a; gl_Position=M*vec4(a.x,0.0,a.y,1.0); }`;
    const fs = `precision highp float; varying vec2 v; uniform sampler2D tW,tD,tE; uniform vec3 amb,eye,fogC; uniform vec4 L[3]; uniform vec3 Lc[3]; uniform float eI,fogK;
      void main(){ vec3 c=texture2D(tW,v/${WIDE.toFixed(1)}+0.5).rgb; float m=1.0-smoothstep(1.95,2.3,max(abs(v.x),abs(v.y)));
        c=mix(c,texture2D(tD,v/${DET.toFixed(1)}+0.5).rgb,m); vec3 li=amb;
        for(int i=0;i<3;i++){ vec2 d=v-L[i].xy; li+=Lc[i]*L[i].w*exp(-dot(d,d)/(L[i].z*L[i].z)); }
        vec3 col=c*li+texture2D(tE,v/${DET.toFixed(1)}+0.5).rgb*m*eI;
        float dist=length(vec3(v.x,0.0,v.y)-eye); col=mix(col,fogC,1.0-exp(-dist*fogK)); gl_FragColor=vec4(col,1.0); }`;
    const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); if (!gl.getShaderParameter(o, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(o)); return o; };
    prog = gl.createProgram(); gl.attachShader(prog, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(prog); gl.useProgram(prog);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); const R = 60;
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-R, -R, R, -R, -R, R, R, R]), gl.STATIC_DRAW);
    const al = gl.getAttribLocation(prog, 'a'); gl.enableVertexAttribArray(al); gl.vertexAttribPointer(al, 2, gl.FLOAT, false, 0, 0);
    ['M', 'tW', 'tD', 'tE', 'amb', 'eye', 'fogC', 'L', 'Lc', 'eI', 'fogK'].forEach(n => U[n] = gl.getUniformLocation(prog, n));
    const T = buildTextures(), an = gl.getExtension('EXT_texture_filter_anisotropic');
    [['w', 0, 'tW'], ['d', 1, 'tD'], ['e', 2, 'tE']].forEach(([k, unit, name]) => {
      const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, T[k]); gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      if (an) gl.texParameterf(gl.TEXTURE_2D, an.TEXTURE_MAX_ANISOTROPY_EXT, Math.min(16, gl.getParameter(an.MAX_TEXTURE_MAX_ANISOTROPY_EXT)));
      gl.uniform1i(U[name], unit);
    });
    ready = true;
  }

  // ---- camera maths (column-major) ----
  function persp(fov, asp, n, f) { const t = 1 / Math.tan(fov / 2); return [t / asp, 0, 0, 0, 0, t, 0, 0, 0, 0, (f + n) / (n - f), -1, 0, 0, 2 * f * n / (n - f), 0]; }
  function look(e, c) {
    const sub = (a, b) => a.map((v, i) => v - b[i]), nrm = a => { const l = Math.hypot(...a); return a.map(v => v / l); }, crs = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
    const z = nrm(sub(e, c)), up = Math.abs(z[1]) > .995 ? [0, 0, -1] : [0, 1, 0], x = nrm(crs(up, z)), y = crs(z, x);
    return [x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1];
  }
  function mul(a, b) { const o = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) o[j * 4 + i] += a[k * 4 + i] * b[j * 4 + k]; return o; }
  let Mcur = null;
  function project(p) { const m = Mcur, v = [0, 1, 2, 3].map(i => m[i] * p[0] + m[4 + i] * p[1] + m[8 + i] * p[2] + m[12 + i]); return v[3] <= 0 ? null : [(v[0] / v[3] * .5 + .5) * W, (1 - (v[1] / v[3] * .5 + .5)) * H, v[3]]; }

  /* o = {eye:[x,y,z], at:[x,y,z], fov (deg), amb:[r,g,b], lights:[[x,z,r,I],..x3], lc:[[r,g,b]..x3], eI, fogC, fogK} -> draws on the 2D ctx */
  function draw(o) {
    if (!ready) init();
    Mcur = mul(persp(o.fov * Math.PI / 180, W / H, .1, 200), look(o.eye, o.at));
    gl.viewport(0, 0, W, H); gl.clearColor(...o.fogC, 1); gl.clear(gl.COLOR_BUFFER_BIT);
    gl.uniformMatrix4fv(U.M, false, new Float32Array(Mcur)); gl.uniform3fv(U.amb, o.amb); gl.uniform3fv(U.eye, o.eye); gl.uniform3fv(U.fogC, o.fogC);
    const L = [], Lc = []; for (let i = 0; i < 3; i++) { L.push(...(o.lights[i] || [0, 0, 1, 0])); Lc.push(...(o.lc[i] || [1, 1, 1])); }
    gl.uniform4fv(U.L, L); gl.uniform3fv(U.Lc, Lc); gl.uniform1f(U.eI, o.eI); gl.uniform1f(U.fogK, o.fogK);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    x.drawImage(glc, 0, 0);
  }
  return { draw, project, init };
})();
