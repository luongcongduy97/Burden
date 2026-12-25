// Draws the words, one transparent picture per film frame, into captions/. Letters clear up like a breath on cold glass.  node captions.mjs [--only S06]
import { createRequire } from 'module'; import { mkdirSync, writeFileSync, readFileSync } from 'fs'; import { fileURLToPath } from 'url'; import path from 'path'; import { timeline, BAR, W, H } from './shots.mjs';
let pw; try { pw = await import('playwright'); } catch (e) { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); }
const here = path.dirname(fileURLToPath(import.meta.url)), out = path.join(here, 'captions'), i0 = process.argv.indexOf('--only'), only = i0 < 0 ? null : process.argv[i0 + 1].split(','); mkdirSync(out, { recursive: true });
const font = f => `data:font/woff2;base64,${readFileSync(path.join(here, 'fonts', f)).toString('base64')}`;
const b = await pw.chromium.launch(), p = await b.newPage({ viewport: { width: W, height: H } });
await p.setContent(`<style>@font-face{font-family:Co;font-weight:600;src:url(${font('cormorant-garamond-latin-600-normal.woff2')})}@font-face{font-family:Co;font-weight:500;font-style:italic;src:url(${font('cormorant-garamond-latin-500-italic.woff2')})}</style><canvas id=c></canvas><p style="font:600 20px Co">a</p><p style="font:italic 500 20px Co">a</p>`);
await p.evaluate(() => document.fonts.ready);
await p.evaluate(([W]) => {
  const cv = document.getElementById('c'), x = cv.getContext('2d'), cl = v => Math.max(0, Math.min(1, v)), sm = v => { v = cl(v); return v * v * (3 - 2 * v); };
  const lay = (s, font, track) => { x.font = font; x.letterSpacing = track + 'px'; const o = []; let lose = 0, red = 0, w = 0, t = '';
    for (const c of s) { if (c === '*') { lose ^= 1; if (lose) w++; continue; } if (c === '^') { red ^= 1; continue; } o.push({ c, x: x.measureText(t).width, lose, red }); t += c; } const m = x.measureText(t).width - track; o.forEach((q, i) => { q.x -= m / 2; q.w = x.measureText(q.c).width; q.i = i; }); let k = 0; o.forEach(q => { if (q.lose) q.k = k++; }); o.width = m; return o; };
  const glyph = (q, X, Y, a, blur, col, rot = 0) => { if (a <= .004) return; x.save(); x.translate(X + q.w / 2, Y); x.rotate(rot); x.globalAlpha = a; x.shadowColor = 'rgba(2,8,20,.95)'; x.shadowBlur = 16; x.filter = blur > .15 ? `blur(${blur.toFixed(2)}px)` : 'none'; x.fillStyle = col; x.fillText(q.c, -q.w / 2, 0); x.shadowBlur = 5; x.fillText(q.c, -q.w / 2, 0); x.restore(); };
  const HUES = ['#ff6a4d', '#ffb43c', '#6fd487', '#5fb0ff', '#c98bff', '#ff7fb0', '#ffd45c'];
  // one line: t frames since it appeared, n frames in all, hit = frame at which the lost word goes
  window.line = (s, t, n, hit, lose, h) => { cv.width = W; cv.height = h; x.clearRect(0, 0, W, h); x.textBaseline = 'alphabetic'; const L = lay(s, '600 74px Co', 1.2), Y = h / 2 + 22;
    for (const q of L) { const a = sm((t - q.i * .42) / 11), z = sm((n - t) / 9); let al = a * z, bl = (1 - a) * 9 + (1 - z) * 7, dy = (1 - a) * 9 - (1 - z) * 5, rot = 0, col = q.red ? '#ff4a3a' : '#eef7ff';
      if (q.lose) { const u = Math.max(0, t - hit - q.k * .7), e = cl(u / 24);
        if (lose === 'sink') { col = '#ffd79a'; dy += 92 * e * e + 5 * Math.sin(u * .35) * (e > 0 ? 1 - e : 0); rot = (q.k % 2 ? 1 : -1) * .30 * e; al *= 1 - sm((e - .35) / .65); bl += 5 * e; }
        if (lose === 'drain') { col = HUES[q.k % 7]; const g = sm(u / 14); if (g > 0) { glyph(q, W / 2 + q.x, Y + dy, al * g, bl, '#8d939b', 0); al *= 1 - g; dy += 26 * g; bl += 7 * g; } }
        if (lose === 'dim') { const g = sm(u / 16), f = g > 0 && g < 1 ? .75 + .25 * Math.sin(u * 2.3) : 1; if (al > 0) { x.save(); x.globalCompositeOperation = 'source-over'; x.restore(); } if (g < 1) glyph(q, W / 2 + q.x, Y + dy, al * (1 - g) * .8 * f, 12, '#ff9c3a'); col = '#ffd08a'; al *= (1 - g * .93) * f; }
        if (lose === 'ink') { const g = sm(u / 26); glyph(q, W / 2 + q.x + (q.k - 2.5) * 3 * g, Y + dy + 12 * g, al * g * (1 - g * .75), 5 + 13 * g, '#7f8fc4'); col = '#fff3df'; al *= 1 - g; bl += 6 * g; } }
      glyph(q, W / 2 + q.x, Y + dy, al, bl, col, rot); }
    return cv.toDataURL('image/png').slice(22); };
  // the name of the game freezes in from the middle outwards, a glint runs over it, and the two lines follow
  window.title = (t, n, h) => { cv.width = W; cv.height = h; x.textBaseline = 'alphabetic'; const S = 'BURDEN', L = lay(S, '600 268px Co', 30), Y = 300;
    for (const q of L) { const a = sm((t - 4 - Math.abs(q.i - 2.5) * 4) / 20); if (a <= 0) continue; const g = x.createLinearGradient(0, -190, 0, 8); g.addColorStop(0, '#ffffff'); g.addColorStop(.5, '#d5ebfb'); g.addColorStop(.74, '#8fc1e4'); g.addColorStop(1, '#f0faff'); x.save(); x.font = '600 268px Co'; x.letterSpacing = '0px'; x.translate(W / 2 + q.x, Y + (1 - a) * 14); x.globalAlpha = a; x.filter = a < .99 ? `blur(${((1 - a) * 16).toFixed(1)}px)` : 'none'; x.shadowColor = 'rgba(3,12,30,.9)'; x.shadowBlur = 38; x.fillStyle = g; x.fillText(q.c, 0, 0); x.shadowColor = 'rgba(120,205,255,.55)'; x.shadowBlur = 26; x.fillText(q.c, 0, 0); x.restore(); }
    const s = (t - 34) / 34; if (s > 0 && s < 1) { x.save(); x.globalCompositeOperation = 'source-atop'; const cx = W * (.18 + .64 * s), g = x.createLinearGradient(cx - 90, 60, cx + 90, 120); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.95)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, W, h); x.restore(); }
    for (const [txt, f, tr, y, at, c] of [['A short puzzle game about what we carry home', 'italic 500 58px Co', .6, 408, 44, '#ffdba6'], ['PLAY IT IN YOUR BROWSER', '600 56px Co', 9, 850, 80, '#f2f9ff']]) for (const q of lay(txt, f, tr)) { const a = sm((t - at - q.i * .35) / 12); x.font = f; x.letterSpacing = '0px'; glyph(q, W / 2 + q.x, y + (1 - a) * 8, a, (1 - a) * 8, c); }
    return cv.toDataURL('image/png').slice(22); };
}, [W]);
const map = {}; let done = 0;
for (const s of timeline()) { if (only && !only.includes(s.id)) continue; const lines = [];
  if (s.title) lines.push({ f0: s.start, n: s.len, h: 900, y: 150, k: (t, n) => ['title', t, n] });
  for (const [txt, a, z] of s.cap || []) lines.push({ txt, f0: s.start + Math.round(a * BAR) + (a ? 0 : 4), n: Math.round((z - a) * BAR) - (a ? 0 : 4) - (z === s.bars ? 6 : 0), h: 260, y: s.top ? 60 : 790, hit: s.start + 44 });
  for (const l of lines) for (let t = 0; t < l.n; t++) { const png = await p.evaluate(([l, t, lose]) => l.txt ? line(l.txt, t, l.n, l.hit - l.f0, lose, l.h) : title(t, l.n, l.h), [{ ...l, k: 0 }, t, s.lose]); const f = l.f0 + t; writeFileSync(path.join(out, `${String(f).padStart(5, '0')}.png`), Buffer.from(png, 'base64')); map[f] = l.y; done++; } }
if (!only) writeFileSync(path.join(out, 'map.json'), JSON.stringify(map)); await b.close(); console.log(done, 'caption frames');
