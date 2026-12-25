// Records the shots from the running game, frame by frame.  node shoot.mjs --sheet | --only S03,S05 | --jobs 4 | --size 1920x1080
import { createRequire } from 'module'; import { spawn, execFileSync } from 'child_process'; import { mkdirSync, writeFileSync, renameSync } from 'fs'; import { fileURLToPath, pathToFileURL } from 'url'; import path from 'path';
import { SHOTS, W, H, FPS, BAR, HANDLE } from './shots.mjs'; import { BOOT, STAGE } from './stage.mjs'; import { ACTS } from './acts.mjs';
let pw; try { pw = await import('playwright'); } catch (e) { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); } const { chromium } = pw;
const arg = (k, d) => { const i = process.argv.indexOf('--' + k); return i < 0 ? d : process.argv[i + 1]?.startsWith('--') || process.argv[i + 1] === undefined ? true : process.argv[i + 1]; };
const here = path.dirname(fileURLToPath(import.meta.url)), sheet = arg('sheet', false), only = arg('only', '') ? String(arg('only')).split(',') : null, jobs = +arg('jobs', 4), [w, h] = String(arg('size', sheet ? '640x360' : `${W}x${H}`)).split('x').map(Number);
const out = path.join(here, sheet ? 'preview' : 'clips'); mkdirSync(out, { recursive: true });
const list = SHOTS.filter(s => !s.still && (!only || only.includes(s.id))).sort((a, b) => b.bars - a.bars), t0 = Date.now(), say = m => console.log(`[${((Date.now() - t0) / 1000).toFixed(0)}s] ${m}`);

async function shot(s) {
  const n = s.bars * BAR + 2 * HANDLE, b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); let enc;
  try {
    const p = await b.newPage({ viewport: { width: w, height: h }, locale: 'en-US' }); p.on('pageerror', e => say(`${s.id} page error: ${e.message}`));
    await p.addInitScript(BOOT); await p.goto(pathToFileURL(path.join(here, '../../index.html')).href + '?q=full'); await p.evaluate(STAGE); await p.evaluate(ACTS);
    await p.evaluate(([id, T]) => K.begin(id, T), [s.id, n / FPS]);
    const grab = async () => s.hud ? await p.screenshot({ type: 'jpeg', quality: 97, timeout: 0 }) : Buffer.from(await p.evaluate(() => { render(); return K.jpg(.97); }), 'base64');
    if (sheet) { const at = [.06, .36, .66, .95].map(u => Math.round(u * n)); let k = 0;
      for (let f = 0; f < n; f++) { const near = at.some(a => a >= f && a - f < 4); await p.evaluate(([fps, r]) => { K.step(fps); K.dom(fps); if (r) { G.jump = 1; render(); } }, [FPS, near]); if (at.includes(f)) writeFileSync(path.join(out, `${s.id}_${k++}.jpg`), await grab()); }
      return; }
    await p.evaluate(() => { for (let i = 0; i < 7; i++) render(); });
    const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '9', '-pix_fmt', 'yuv444p', path.join(out, `${s.id}.part.mkv`)], { stdio: ['pipe', 'inherit', 'inherit'] }), done = new Promise(r => ff.on('close', r)); enc = ff;
    for (let f = 0; f < n; f++) { await p.evaluate(([fps, hud]) => { K.step(fps); if (hud) { K.dom(fps); render(); } }, [FPS, !!s.hud]); if (!ff.stdin.write(await grab())) await new Promise(r => ff.stdin.once('drain', r)); if (f % 30 === 29) say(`${s.id} ${f + 1}/${n}`); }
    ff.stdin.end(); await done; renameSync(path.join(out, `${s.id}.part.mkv`), path.join(out, `${s.id}.mkv`)); say(`${s.id} done`);
  } finally { if (enc && enc.exitCode === null) enc.kill('SIGKILL'); await b.close(); }
}
const q = list.slice(); await Promise.all(Array.from({ length: jobs }, async () => { while (q.length) { const s = q.shift(); try { await shot(s); } catch (e) { say(`${s.id} FAILED ${e.message}`); process.exitCode = 1; } } }));
if (sheet) { const ids = list.map(s => s.id).sort(); execFileSync('python3', ['-I', path.join(here, 'sheet.py'), out, path.join(here, 'preview', 'sheet.jpg'), ...ids], { stdio: 'inherit' }); }
say('finished');
