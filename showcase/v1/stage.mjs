// What runs inside the game page. BOOT goes in before the game loads: it takes the clock and the dice away from the browser, so the same shot always comes out the same.
export const BOOT = () => {
  let s = 1, vt = 0, id = 0; const q = [];
  Math.random = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  window.requestAnimationFrame = () => 0;
  window.setTimeout = (f, ms = 0) => (q.push({ t: vt + ms, f, id: ++id }), id); window.clearTimeout = i => { const k = q.findIndex(e => e.id === i); if (k >= 0) q.splice(k, 1); };
  window.__clock = { seed: n => s = n | 0, tick: dt => { vt += dt * 1000; for (let i = 0; i < q.length; i++) if (q[i].t <= vt) { const e = q.splice(i, 1)[0]; i = -1; e.f(); } }, clear: () => q.length = 0 };
};
// STAGE goes in after the game has loaded: a small film set on top of the game's own functions.
export const STAGE = () => {
  const css = document.createElement('style'); css.textContent = '#say,#title,#card,#end,#cred,#black,#breset,#bsnd,#blang,#lvname{display:none!important}body.nohud #hud{display:none!important}*{cursor:none!important}'; document.head.appendChild(css);
  const mix3 = (a, b, u) => a.map((v, i) => v + (b[i] - v) * u);
  const K = window.K = {
    ease: u => u * u * (3 - 2 * u), out: u => 1 - (1 - u) ** 2,
    // a crossing, ready to walk: where the walker stands, what is still carried
    set(lv, o = {}) {
      __clock.clear(); __clock.seed(o.seed || 7 + lv); const bag = o.bag || [1, 1, 1, 1];
      G.bag0 = bag.slice(); G.cued = [1, 1, 1, 1]; build(lv); reset(); G.st = 'play'; G.moved = 1; show('hud', 1); FXV.fade = FXV.fadeT = 0; CAM.key = 'cine'; CAM.b = null; CAM.t = CAM.d = 1; FXV.dark = FXV.darkT; FXV.wet = -1;
      saw.add('door'); saw.add('mitten'); if (!o.events) saw.add('stranger').add('out'); G.isle = 9; METEOR.w = 99;
      if (o.at !== undefined) K.at(o.at); if (o.yaw !== undefined) G.yaw = G.yawT = o.yaw; if (o.other === undefined) C.on = 0; document.body.classList.toggle('nohud', !o.hud); hud();
    },
    at(j) { G.p = j; const t = tileOf[j]; G.pos = t ? [t.x, 0, t.z] : [wx(G.L, j), scene.hgt(wx(G.L, j), wz(G.L, j)), wz(G.L, j)]; ST.x = 99; },
    id: (x, y) => y * G.L.w + x,
    worn(j, d) { G.cell[j] = d; const t = tileOf[j]; if (t) { t.d = d; t.D = d; } },
    light(n) { for (let k = 0; k < n; k++) { G.lit.push(k); posts[k].on = posts[k].g = 1; } hud(); },
    // walk a list of cells, one after another, without stopping
    route(list) { K.q = list.slice(); }, q: [],
    solve(w = 5) { return solveLevel(G.L, w).slice(1); },
    drop(k) { press(k); press(k); },
    cam(e, c, f) { CAM.e = e; CAM.c = c; CAM.f = f; },
    // camera from a to b; both [eye, look, lens]
    dolly(a, b, u) { K.cam(mix3(a[0], b[0], u), mix3(a[1], b[1], u), a[2] + (b[2] - a[2]) * u); },
    act: null, t: 0, T: 1, cues: [],
    begin(id, T) { const A = K.act = ACTS[id]; K.q = []; K.cues = (A.cues || []).slice(); K.speed = A.speed || 1; K.shut = 0; A.set(); for (let i = 0; i < (A.settle ?? 2) * 60; i++) { __clock.tick(1 / 60); step(1 / 60); } A.ready && A.ready(); K.t = 0; K.T = T; K.look(); },
    look() { K.act.cam(Math.min(1, K.t / K.T), K.t); },
    // one film frame; the picture itself is drawn only when it is wanted
    step(fps) { while (K.cues.length && K.cues[0][0] <= K.t) K.cues.shift()[1](); const dt = K.speed / fps, n = Math.ceil(dt * 60 - 1e-6); for (let i = 0; i < n; i++) { if (K.q.length && G.st === 'play' && !G.mv && !(G.hold > 0)) go(K.q.shift()); __clock.tick(dt * 1000 / n / 1000); step(dt / n); } K.act.tick && K.act.tick(K.t); K.t += 1 / fps; K.look(); },
    draw() { render(); },
    // css transitions of the game's own HUD follow the film clock too
    dom(fps) { for (const a of document.getAnimations()) { try { a.pause(); a.currentTime = (a.currentTime || 0) + K.speed * 1000 / fps; } catch (e) {} } },
    jpg(q) { return cv.toDataURL('image/jpeg', q).slice(23); },
  };
};
