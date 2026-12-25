# Joins everything: clips + ice transitions + captions + music.   python3 edit.py [--out burden-trailer.mp4] [--from F --to F]   (frame numbers, for a quick look at one part)
import sys, os, json, subprocess
import numpy as np
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
arg = lambda k, d: sys.argv[sys.argv.index('--' + k) + 1] if '--' + k in sys.argv else d
J = json.loads(subprocess.check_output(['node', '--input-type=module', '-e', "import('./shots.mjs').then(m=>console.log(JSON.stringify({s:m.timeline(),W:m.W,H:m.H,F:m.FPS,K:m.HANDLE})))"]))
S, W, H, FPS, K = J['s'], J['W'], J['H'], J['F'], J['K']; TOTAL = S[-1]['start'] + S[-1]['len']; F0, F1 = int(arg('from', 0)), min(TOTAL, int(arg('to', TOTAL))); out = arg('out', 'burden-trailer.mp4')
CAP = {int(k): v for k, v in json.load(open('captions/map.json')).items()}
sm = lambda v: (lambda c: c * c * (3 - 2 * c))(np.clip(v, 0, 1))

class Clip:   # one shot, read forward only
    def __init__(s, shot, at):
        s.n = max(0, at); s.last = None; s.still = Image.open(shot['still']).convert('RGB') if shot.get('still') else None; s.len = shot['len']
        if not s.still: s.p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-ss', f'{s.n / FPS:.5f}', '-i', f"clips/{shot['id']}.mkv", '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=W * H * 3)
    def get(s, i):
        if s.still:   # the thumbnail breathes in by four per cent
            z = 1 / (1 + .045 * sm((i - K) / (s.len + K))); w, h = W * z, H * z; x, y = (W - w) * .62, (H - h) * .55; return np.asarray(s.still.transform((W, H), Image.AFFINE, (z, 0, x, 0, z, y), Image.BICUBIC), np.float32)
        while s.n <= i:
            b = s.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            s.last = b; s.n += 1
        return np.frombuffer(s.last, np.uint8).reshape(H, W, 3).astype(np.float32)
    def close(s):
        if not s.still: s.p.stdout.close(); s.p.kill(); s.p.wait()

def shatter(seed):   # a pane of ice: when each piece turns into the next shot, and where the cracks run
    r = np.random.default_rng(900 + seed); w, h = W // 2, H // 2; imp = np.array([r.uniform(.3, .7) * w, r.uniform(.35, .75) * h]); n = 170; a = r.random(n) * 2 * np.pi; q = r.random(n) ** .75 * np.hypot(w, h) * .62
    P = np.concatenate([imp + np.stack([np.cos(a) * q, np.sin(a) * q], 1), r.random((60, 2)) * [w, h]]); yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); wob = 5 * np.sin(yy / 23 + seed) + 3 * np.sin(yy / 9.1); wob2 = 5 * np.sin(xx / 27 + seed) + 3 * np.sin(xx / 8.3)
    d1 = np.full((h, w), 1e9, np.float32); d2 = d1.copy(); t1 = np.zeros((h, w), np.float32); far = np.hypot(w, h) * .62
    for p in P:
        d = np.hypot(xx + wob - p[0], yy + wob2 - p[1]); t = np.hypot(*(p - imp)) / far * .58 + r.random() * .17; near = d < d1; d2 = np.where(near, d1, np.minimum(d2, d)); t1 = np.where(near, t, t1); d1 = np.where(near, d, d1)
    up = lambda m: np.asarray(Image.fromarray(m.astype(np.float32)).resize((W, H), Image.BILINEAR)); return up(t1), up(np.exp(-(d2 - d1) / 1.5)), up(np.exp(-(d2 - d1) / 9))

wav = 'music.wav'
enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-ss', f'{F0 / FPS:.5f}', '-t', f'{(F1 - F0) / FPS:.5f}', '-i', wav, '-map', '0:v', '-map', '1:a',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', arg('preset', 'medium'), '-crf', arg('crf', '17'), '-tune', 'film', '-profile:v', 'high', '-g', str(FPS * 2), '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart', '-metadata', 'title=BURDEN: trailer', out], stdin=subprocess.PIPE)
gy = np.arange(H, dtype=np.float32); low = (.62 * sm((gy - 700) / 330))[:, None, None]; high = (.55 * sm((330 - gy) / 300))[:, None, None]
open_, pane, pk = {}, None, -1
def clip(i, f):
    if i not in open_: open_[i] = Clip(S[i], f - S[i]['start'] + K)
    return open_[i].get(f - S[i]['start'] + K)
for f in range(F0, F1):
    i = max(k for k in range(len(S)) if S[k]['start'] <= f); s = S[i]; r = f - s['start']; left = s['len'] - r; nxt = S[i + 1] if i + 1 < len(S) else None
    for k in [k for k in open_ if k < i - 1 or (k == i - 1 and r >= K)]: open_.pop(k).close()
    c = i if s.get('cut') == 'ice' and r < K else i + 1 if nxt and nxt['cut'] == 'ice' and left <= K else None
    if c is None: im = clip(i, f)
    else:
        if pk != c: pane, pk = shatter(c), c
        u = (f - S[c]['start'] + K + .5) / (2 * K); a, b = clip(c - 1, f), clip(c, f); t, line, glow = pane; g = sm((u - t) / .20); fl = np.clip(1 - np.abs(u - t - .04) / .20, 0, 1)
        im = a * (1 - g)[..., None] + b * (g * (1 + .22 * fl))[..., None] + ((line * 205 + glow * 46) * fl)[..., None] * np.array([.80, .95, 1.0], np.float32)
    if s.get('cut') == 'dip' and r < 9: im = im * float(sm((r + 1) / 9))
    if nxt and nxt['cut'] == 'dip' and left <= 9: im = im * float(sm((left - 1) / 9))
    if f in CAP:
        p = np.asarray(Image.open(f'captions/{f:05d}.png').convert('RGBA'), np.float32); al = p[..., 3:] / 255; y = CAP[f]; k = float(min(1, al.max() * 1.05))
        if s.get('title'): k = float(sm((r - 76) / 26))   # the last shot darkens only once its bottom line comes
        im = im * (1 - k * (high if s.get('top') else low))
        im = im.copy() if not im.flags.writeable else im; im[y:y + p.shape[0]] = im[y:y + p.shape[0]] * (1 - al) + p[..., :3] * al
    if TOTAL - f <= 34: im = im * float(sm((TOTAL - f - 2) / 32))
    enc.stdin.write(np.clip(im + .5, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); sys.exit(enc.wait())
