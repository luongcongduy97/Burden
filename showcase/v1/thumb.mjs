// The thumbnail: one live frame out of the game (the moment the ice gives way) and four words.  node thumb.mjs [--text]   --text keeps the live frame and only sets the words again
import { createRequire } from 'module'; import { writeFileSync, readFileSync, existsSync } from 'fs'; import { fileURLToPath, pathToFileURL } from 'url'; import path from 'path'; import { execFileSync } from 'child_process'; import { BOOT, STAGE } from './stage.mjs';
let pw; try { pw = await import('playwright'); } catch (e) { pw = createRequire('/opt/node22/lib/node_modules/')('playwright'); }
const here = path.dirname(fileURLToPath(import.meta.url)), live = path.join(here, 'stills/plunge.jpg'), b = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
if (!process.argv.includes('--text') || !existsSync(live)) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, locale: 'en-US' }); await p.addInitScript(BOOT); await p.goto(pathToFileURL(path.join(here, '../../index.html')).href + '?q=full'); await p.evaluate(STAGE);
  const d = await p.evaluate(() => { const run = s => { for (let i = 0; i < s * 60; i++) { __clock.tick(1 / 60); step(1 / 60); } };
    K.set(4, { at: 12 }); K.worn(13, 3); for (const j of [14, 4, 22]) K.worn(j, 3); run(1); go(13); run(.45 + .42 + .37); K.cam([-.62, .66, .80], [-.06, .25, -2.2], .68); for (let i = 0; i < 4; i++) { G.jump = 1; render(); } return K.jpg(.97); });
  writeFileSync(live, Buffer.from(d, 'base64')); await p.close();
}
const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }), url = (f, m) => `data:${m};base64,${readFileSync(path.join(here, f)).toString('base64')}`;
await p.setContent(`<style>@font-face{font-family:An;src:url(${url('fonts/anton-latin-400-normal.woff2', 'font/woff2')})}
*{margin:0}body{width:1920px;height:1080px;overflow:hidden;background:#04070f;position:relative;font-family:An}
.im{position:absolute;inset:0;background:url(${url('stills/plunge.jpg', 'image/jpeg')}) center/cover;filter:contrast(1.12) saturate(1.28) brightness(1.12)}
.sh{position:absolute;inset:0;background:linear-gradient(100deg,rgba(2,8,22,.88) 0,rgba(2,8,22,.66) 30%,rgba(2,8,22,0) 56%),radial-gradient(120% 100% at 60% 55%,transparent 55%,rgba(2,6,16,.6))}
.t{position:absolute;left:84px;line-height:1;text-transform:uppercase;white-space:nowrap;font-size:336px;letter-spacing:-.012em;transform-origin:0 0}
.a{top:70px;color:#f4fbff;filter:drop-shadow(0 10px 0 rgba(3,12,30,.95)) drop-shadow(0 0 46px rgba(120,210,255,.45))}
.b{top:446px;color:transparent;background:linear-gradient(#ff5a44 0,#f22f22 46%,#a3171b 66%,#3a1020 88%,#101428 100%);-webkit-background-clip:text;background-clip:text;filter:drop-shadow(0 10px 0 rgba(3,8,22,.95)) drop-shadow(0 0 50px rgba(255,60,40,.42))}
svg{position:absolute;left:0;top:0}</style><div class=im></div><div class=sh></div><div class="t a">Let go</div><div class="t b">or sink</div>`);
await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(here, 'thumbnail.png') }); await b.close();
execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', path.join(here, 'thumbnail.png'), '-vf', 'scale=1280:720:flags=lanczos', '-q:v', '2', path.join(here, 'thumbnail.jpg')]);
