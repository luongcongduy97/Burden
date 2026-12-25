// Cue times are film seconds from the first recorded frame (0.2 s before the cut). They are set so that the splash, the break and the spark fall on a beat.
// What happens in each shot. Runs inside the game, through the game's own rules (see stage.mjs for K).
// x to the right, z towards the camera, one floe = 1. The walker is about 1 high. yaw 0 looks at the camera, PI/2 to the right.
export const ACTS = () => {
  const V = (p, x, y, z) => [p[0] + x, y, p[2] + z], P = () => G.pos;
  window.ACTS = {
    // the far window, over the walker's shoulder
    S01: { settle: 3, set() { K.set(7, { yaw: 2.35 }); W.s = .5; }, cues: [[.9, () => { METEOR.w = 0; }]],
      cam(u) { K.dolly([[-6.7, .95, 1.1], [-1.2, 1.25, -5.2], .80], [[-6.0, 1.0, .1], [-.9, 1.25, -5.4], .70], K.ease(u)); } },
    // beside the walker, floe after floe
    S02: { speed: .62, set() { K.set(4, { at: 10 }); }, ready() { K.route([11, 12, 13, 14, 15, 16]); K.x = P()[0]; },
      cam(u) { K.x += (P()[0] - K.x) * .10; const p = [K.x, 0, P()[2]]; K.dolly([V(p, 2.1, .62, 2.1), V(p, .15, .62, 0), .62], [V(p, 1.5, .80, 2.3), V(p, .30, .60, 0), .56], u); } },
    // one floe, one foot too many
    S03: { speed: .55, set() { K.set(4, { at: 11 }); K.worn(12, 5); K.worn(21, 3); K.worn(3, 2); }, cues: [[.885, () => go(12)], [2.35, () => go(13)]],
      cam(u) { const c = [-1, 0, -1]; K.dolly([V(c, .75, .62, 1.55), V(c, 0, .12, 0), .62], [V(c, .30, .85, 1.75), V(c, .10, .04, 0), .56], u); } },
    // the walker and the four things
    S04: { set() { K.set(5, { at: 11, yaw: .45 }); }, tick() { G.yawT = .45; },
      cam(u) { const p = P(), a = 3.05 - 2.25 * K.ease(Math.min(1, u * 1.05)), r = 1.95 - .15 * u; K.cam([p[0] + Math.sin(a) * r, .95 - .12 * u, p[2] + Math.cos(a) * r], [p[0], .52, p[2]], .60); } },
    // the ice gives way
    S05: { speed: .52, set() { K.set(4, { at: 11 }); K.worn(12, 3); }, cues: [[.765, () => go(12)]],
      cam(u) { const c = [-1, 0, -1]; K.dolly([V(c, 1.15, .95, 2.5), V(c, -.1, .42, 0), .62], [V(c, .65, .75, 1.95), V(c, 0, .10, 0), .60], K.ease(u)); } },
    S06: { speed: .8, set() { K.set(4, { at: 39, yaw: .5 }); }, tick() { G.yawT = .5; }, cues: [[1.09, () => K.drop(0)]],
      cam(u) { K.dolly([[.9, .9, 4.7], [-.75, .38, 2.05], .58], [[.35, 1.55, 4.9], [-.62, .17, 2.40], .60], K.ease(u)); } },
    S07: { speed: 1.15, settle: 1, set() { K.set(4, { at: 39, yaw: .5, bag: [0, 1, 1, 1] }); }, tick() { G.yawT = .5; }, ready() { K.drop(1); for (let i = 0; i < 175; i++) { __clock.tick(1 / 60); step(1 / 60); } },
      cam(u) { K.dolly([[.7, 1.1, 4.6], [-.7, .35, 2.1], .60], [[1.2, 2.5, 7.0], [.1, .55, -1.2], .66], K.ease(u)); } },
    S08: { speed: .85, set() { K.set(4, { at: 39, yaw: .5, bag: [0, 0, 1, 1] }); }, tick() { G.yawT = .5; }, cues: [[1.125, () => K.drop(2)]],
      cam(u) { K.dolly([[.7, 1.05, 4.8], [-.75, .36, 2.1], .60], [[.2, 1.95, 5.0], [-.60, .17, 2.35], .60], K.ease(u)); } },
    S09: { speed: .8, set() { K.set(4, { at: 39, yaw: .5, bag: [0, 0, 0, 1] }); }, tick() { G.yawT = .5; }, cues: [[1.09, () => K.drop(3)]],
      cam(u) { K.dolly([[.35, .95, 4.1], [-.8, .48, 2.1], .60], [[-.1, 1.70, 4.75], [-.66, .24, 2.30], .58], K.ease(u)); } },
    // nothing left to carry, seen from high above
    S10: { speed: .55, set() { K.set(6, { at: 11, bag: [0, 0, 0, 0] }); }, ready() { K.route([12, 13, 23, 24, 34, 35]); },
      cam(u) { K.dolly([[-1.5, 2.5, 2.2], [-1.6, .1, -.9], .60], [[-.2, 6.4, 4.3], [-.4, 0, -.7], .60], K.ease(u)); } },
    // a waymark takes fire
    S11: { speed: .8, set() { K.set(4, { at: 10 }); }, cues: [[.395, () => go(1)]],
      cam(u) { const c = [-3, 0, -2]; K.dolly([V(c, 1.75, .72, 2.0), V(c, .12, .62, -.1), .62], [V(c, 1.35, .86, 1.75), V(c, .15, .70, -.2), .58], u); } },
    // the game as you play it
    S12: { speed: 1.55, set() { K.set(4, { hud: 1 }); K.path = K.solve(); }, ready() { const a = K.path.splice(0, 6); for (const j of a) { go(j); while (G.mv) { __clock.tick(1 / 60); step(1 / 60); } } K.route(K.path.slice(0, -1)); },
      cam(u) { const p = POSE.play; K.cam(p.e.map((v, i) => v - (v - p.c[i]) * .05 * u), p.c.slice(), p.f); } },
    S13: { speed: 1.1, set() { K.set(5); K.path = K.solve(); }, ready() { for (const j of K.path.splice(0, 8)) { go(j); while (G.mv) { __clock.tick(1 / 60); step(1 / 60); } } K.route(K.path); K.x = P()[0]; K.z = P()[2]; },
      cam(u) { K.x += (P()[0] - K.x) * .08; K.z += (P()[2] - K.z) * .08; K.dolly([[K.x - 1.6, 1.7, K.z + 3.4], [K.x + .3, .4, K.z - .4], .66], [[K.x - 1.0, 1.9, K.z + 3.2], [K.x + .3, .4, K.z - .4], .66], u); } },
    S14: { speed: 1.1, set() { K.set(6); K.path = K.solve(); }, ready() { for (const j of K.path.splice(0, 14)) { go(j); while (G.mv) { __clock.tick(1 / 60); step(1 / 60); } } K.route(K.path); },
      cam(u) { K.dolly([[3.6, 5.4, 6.4], [.7, 0, .1], .60], [[2.6, 5.2, 6.4], [.7, 0, 0], .60], u); } },
    // the other light keeps pace on the far shore
    S15: { speed: .7, set() { K.set(4, { at: 10, other: 1 }); }, ready() { K.route([11, 12]); K.x = P()[0]; }, cues: [[2.9, () => go(13)]],
      cam(u) { K.x += (P()[0] - K.x) * .06; K.dolly([[K.x - .9, 1.05, 1.9], [K.x + .5, .72, -3.0], .66], [[K.x - .8, 1.05, 1.5], [K.x + .45, .74, -3.2], .56], K.ease(u)); } },
    // almost there
    S16: { speed: .42, set() { K.set(7, { at: 55 }); K.light(4); posts.forEach(p => p.on = p.g = 1); }, cues: [[.1, () => go(56)], [1.5, () => go(57)], [2.7, () => { G.yawT = 2.95; }]],
      cam(u) { K.dolly([[1.5, .95, 5.9], [2.7, .95, -2.5], .70], [[2.5, 1.05, 5.2], [3.35, 1.02, -3.5], .60], K.ease(u)); } },
    // the whole night
    S17: { set() { K.set(7, { yaw: 2.35 }); }, cues: [[3.4, () => { METEOR.w = 0; }]],
      cam(u) { K.dolly([[-5.6, 1.2, 3.4], [-.6, 2.0, -5], .78], [[-6.4, 1.9, 5.6], [-.4, 2.9, -5], .84], K.ease(u)); } },
  };
};
