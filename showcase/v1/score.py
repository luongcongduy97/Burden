# The music of the trailer: an original waltz in B minor that comes home to D major. Every sound is computed here, there are no samples.
# The four things the walker carries are the four layers of the arrangement, and each one leaves the music in the shot where it is let go:
#   song = the music box tune · colours = the thirds in the strings · lantern = the bass and cello · letter = the felt piano
import sys, wave
import numpy as np
SR = 48000; BEAT = 2.2 / 3; BAR = 2.2; BARS = 33; N = int((BARS * BAR + 4) * SR); TAU = 2 * np.pi
rng = np.random.default_rng(1231)
out_path = sys.argv[1] if len(sys.argv) > 1 else 'music.wav'
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n):
    k = NOTE[n[0]] + (n.count('#')) - (n.count('b')); return 440 * 2 ** ((k + 12 * (int(n[-1]) + 1) - 69) / 12)
bus = {k: np.zeros((N, 2)) for k in ('box', 'piano', 'strings', 'cello', 'glass', 'choir', 'low', 'air')}
def at(bar, beat=0.): return (bar + beat / 3) * BAR
def put(b, t, x, amp=1., pan=0.):
    i = int(round(t * SR)); 
    if i < 0: x = x[-i:]; i = 0
    if x.ndim == 1: a = (pan + 1) * np.pi / 4; x = np.stack([x * np.cos(a), x * np.sin(a)], 1) * 1.2
    n = min(len(x), N - i)
    if n > 0: bus[b][i:i + n] += x[:n] * amp
def T(d): return np.arange(int(d * SR)) / SR
def seg(t, pts): return np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
def fft_eq(x, curve):
    n = 1 << int(np.ceil(np.log2(len(x) + SR // 4))); f = np.fft.rfftfreq(n, 1 / SR); return np.fft.irfft(np.fft.rfft(x, n, axis=0) * (curve(f)[:, None] if x.ndim > 1 else curve(f)), n, axis=0)[:len(x)]
lp = lambda c, o=2: (lambda f: 1 / (1 + (f / c) ** (2 * o)) ** .5)
hp = lambda c, o=2: (lambda f: 1 / (1 + (c / np.maximum(f, 1e-3)) ** (2 * o)) ** .5)

# ---------------------------------------------------------------- instruments
def tine(f, v=1.):   # one steel tooth of a music box: a pure note, a short glassy knock on top, the comb humming along
    d = min(4.2, 2.7 * (880 / f) ** .5); t = T(d); x = np.zeros_like(t)
    for r, a, k in ((1, 1, 1.35), (1.0017, .45, 1.1), (2.003, .16, 2.4), (3.01, .045, 4), (6.27, .11 * v, 17), (11.2, .03 * v, 32)):
        if f * r < 15000: x += a * np.sin(TAU * f * r * t + rng.random() * .4) * np.exp(-t * k * (f / 880) ** .35)
    x += .05 * v * rng.standard_normal(len(t)) * np.exp(-t * 420)
    return x * np.minimum(1, t / .0012) * np.minimum(1, (d - t) / .2)
def felt(f, v=.6, d=3.4):   # an upright with felt between hammer and string
    t = T(d); x = np.zeros_like(t); B = .00038
    for h in range(1, 15):
        fh = f * h * np.sqrt(1 + B * h * h)
        if fh > 5200: break
        a = np.exp(-fh / (620 + 900 * v)) / h ** .55
        for q in (-.35, .42): x += a * .5 * np.sin(TAU * (fh + q * h * .16) * t + rng.random() * 6.28) * (.75 * np.exp(-t * (1.1 + h * .42) * (f / 220) ** .3) + .25 * np.exp(-t * .55))
    n = fft_eq(rng.standard_normal(len(t)) * np.exp(-t * 55), lp(420)); x += n * .35 * v
    return x * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .35)
BODY = lambda f: .35 + 1.0 * np.exp(-((np.log2(f / 290)) / .55) ** 2) + .85 * np.exp(-((np.log2(f / 560)) / .5) ** 2) + .55 * np.exp(-((np.log2(f / 1150)) / .5) ** 2) + .22 * np.exp(-((np.log2(f / 2600)) / .5) ** 2)
def bowed(f, d, voices=5, atk=.5, rel=.9, bright=1., vib=.0032, slow=.35, width=.8, swell=None):
    t = T(d + rel); L = np.zeros((len(t), 2)); env = np.minimum(1, t / atk) ** 1.5 * np.clip((d + rel - t) / rel, 0, 1) ** 1.6
    if swell: env = env * seg(t / d, swell)
    H = int(min(26, 6500 / f)); hs = np.arange(1, H + 1); w = hs ** -1.02 * BODY(hs * f) * np.exp(-hs * f / (2600 * bright))
    for v in range(voices):
        det = 2 ** (rng.normal(0, 5.5) / 1200) if voices > 1 else 1; r = 5.1 + rng.normal(0, .35); dr = np.cumsum(rng.standard_normal(len(t) // 2400 + 2)) * .00035; dr = np.interp(t, np.arange(len(dr)) * .05, dr - np.linspace(0, dr[-1], len(dr)))
        fr = f * det * (1 + vib * np.sin(TAU * r * t + rng.random() * 6.28) * np.minimum(1, t / (slow + .01)) + dr); z = np.exp(1j * (np.cumsum(fr) * TAU / SR + rng.random() * 6.28)); p = z.copy(); x = np.zeros(len(t))
        for a in w: x += a * p.imag; p *= z
        a = (np.clip((v / (voices - 1) * 2 - 1) if voices > 1 else 0, -1, 1) * width + 1) * np.pi / 4; L[:, 0] += x * np.cos(a); L[:, 1] += x * np.sin(a)
    br = fft_eq(rng.standard_normal(len(t)), lambda q: lp(3800)(q) * hp(900)(q)) * .035 * bright; L += br[:, None]
    return L * env[:, None] / voices ** .62 * .5
def voices(f, d, vowel=((330, .6, 1), (760, .5, .5), (2500, .3, .06)), n=6, atk=.8, rel=1.2, swell=None):   # people humming, far away
    t = T(d + rel); L = np.zeros((len(t), 2)); env = np.minimum(1, t / atk) ** 1.4 * np.clip((d + rel - t) / rel, 0, 1) ** 1.5
    if swell: env = env * seg(t / d, swell)
    hs = np.arange(1, int(min(20, 3800 / f)) + 1); w = hs ** -.9 * sum(a * np.exp(-((np.log2(hs * f / c)) / b) ** 2) for c, b, a in vowel) + (hs == 1) * .25
    for v in range(n):
        fr = f * 2 ** (rng.normal(0, 7) / 1200) * (1 + .0048 * np.sin(TAU * (4.7 + rng.normal(0, .3)) * t + rng.random() * 6) * np.minimum(1, t / .9)) * (1 - .012 * np.exp(-t * 9)); z = np.exp(1j * (np.cumsum(fr) * TAU / SR + rng.random() * 6)); p = z.copy(); x = np.zeros(len(t))
        for a in w: x += a * p.imag; p *= z
        a = (v / (n - 1) * 1.6 + .2) * np.pi / 4; L[:, 0] += x * np.cos(a); L[:, 1] += x * np.sin(a)
    return L * env[:, None] / n ** .6
def glass(f, d, atk=1.1, rel=1.8):   # a wet finger on the rim of a glass
    t = T(d + rel); env = np.minimum(1, t / atk) ** 2 * np.clip((d + rel - t) / rel, 0, 1) ** 2; o = []
    for q in (-1, 1): o.append((np.sin(TAU * f * (1 + q * .0011) * t + q) + .16 * np.sin(TAU * f * 2.003 * t) + .05 * np.sin(TAU * f * 3.01 * t)) * (1 + .18 * np.sin(TAU * (.7 + .23 * q) * t + q)))
    return np.stack(o, 1) * env[:, None] * .5
def pluck(f, v=1., d=1.9):   # double bass, one finger
    t = T(d); x = sum(np.exp(-t * (1.7 + h * 1.25)) * np.sin(TAU * f * h * np.sqrt(1 + .0002 * h * h) * t + h) / h ** 1.05 * np.exp(-h * f / 900) for h in range(1, 12)); return x * np.minimum(1, t / .007) * np.minimum(1, (d - t) / .3) * v
def drum(f=46, d=2.6, v=1., snap=.35):   # a very big, very soft drum
    t = T(d); ph = np.cumsum(f * (1 + 1.3 * np.exp(-t * 26))) * TAU / SR; n = fft_eq(rng.standard_normal(len(t)) * np.exp(-t * 16), lp(260)); return (np.sin(ph) * np.exp(-t * 2.1) + .4 * np.sin(ph * 1.59) * np.exp(-t * 5) + n * snap * 2.2) * np.minimum(1, t / .004) * v
def lake(f, v=1., d=1.7, up=9.):   # the note a frozen lake sings when it cracks: high frequencies arrive first and slide down onto the pitch
    t = T(d); fr = f * (1 + up * np.exp(-t * 24) + 1.2 * np.exp(-t * 5.5)); x = np.sin(np.cumsum(fr) * TAU / SR) * np.exp(-t * 3.4); return (x + .35 * np.sin(np.cumsum(fr * 2.41) * TAU / SR) * np.exp(-t * 7)) * np.minimum(1, t / .003) * v
def bells(v=1.):   # harness bells, one shake
    t = T(.5); x = sum(rng.random() * np.sin(TAU * q * t + rng.random() * 6) * np.exp(-t * rng.uniform(11, 20)) for q in rng.uniform(3900, 8200, 16)); return x * np.minimum(1, t / .006) * v * .12

# ---------------------------------------------------------------- the piece
hum = lambda: rng.normal(0, .006)
def tune(notes, amp=1., b='box', oct=1., pan=.12, delay=0., inst=tine):
    for bar, beat, n, v in notes: put(b, at(bar, beat) + delay + hum(), inst(hz(n) * oct, v), amp * v, pan)
def waltz(bar, bass, chord, v=.5, low=True):   # left hand: one, two, three, never quite the same
    if low: put('piano', at(bar) + hum(), felt(hz(bass), v), .62, -.25)
    for k in (1, 2):
        for j, n in enumerate(chord): put('piano', at(bar, k) + hum() + j * .011, felt(hz(n), v * (.72 if k == 1 else .60), 2.4), .36, -.1 + .13 * j)
def pad(bar, bars, notes, amp=.5, **k):
    for n in notes: put('strings', at(bar) - .10, bowed(hz(n), bars * BAR, **{'voices': 5, 'atk': .7, 'rel': 1.1, **k}), amp / len(notes) ** .5)
def bassline(bar, n, v=1.): put('low', at(bar) + hum(), pluck(hz(n), v), .85)

# 0 · the thumbnail: the lake answers one blow, the music box is wound up
put('low', 0, drum(41, 3.2, 1, .5), .95); put('air', .02, lake(hz('F#4'), .5), .55, -.5); put('air', .21, lake(hz('B4'), .35), .5, .55)
tune([(0, 0, 'B4', .6), (0, .5, 'F#5', .6), (0, 1, 'C#6', .7), (0, 1.5, 'D6', .7), (0, 2, 'F#6', .8), (0, 2.5, 'C#6', .5)], .8)
put('glass', 0, glass(hz('F#5'), 2.2, .25), .16); pad(0, 1, ['B2', 'F#3', 'C#4'], .5, atk=.25)
# 1-4 · the window, the walk: the song by itself, then somebody sits down at the piano
A = [(1, 0, 'F#5', .75), (1, 1, 'B5', .8), (1, 2, 'C#6', .75), (2, 0, 'D6', .95), (2, 2, 'B5', .65), (3, 0, 'A5', .85), (3, 1.5, 'G5', .6), (3, 2, 'F#5', .7), (4, 0, 'E5', .85), (4, 1.5, 'A5', .45), (4, 2, 'C#6', .5)]
tune(A); 
for n in ('B4', 'F#5'): put('glass', at(1) - .3, glass(hz(n), 4.4), .15)
for n in ('A4', 'E5'): put('glass', at(3) - .3, glass(hz(n), 4.2), .13)
pad(1, 2, ['B3', 'D4'], .22, atk=1.6); waltz(3, 'F#2', ['D4', 'A4'], .45); waltz(4, 'A2', ['D4', 'E4'], .48); pad(3, 1, ['D4', 'F#4'], .30); pad(4, 1, ['C#4', 'E4'], .32)
# 5-6 · thin ice: the harmony loses its footing, plucked high strings like hairline cracks
tune([(5, 0, 'G5', .8), (5, 1, 'B5', .75), (5, 2, 'E6', .85), (6, 0, 'C#6', .95), (6, 2, 'A#5', .8)])
waltz(5, 'E2', ['G4', 'B4'], .5); waltz(6, 'F#2', ['A#3', 'E4'], .5); pad(5, 1, ['E3', 'G4', 'F#4'], .38); pad(6, 1.05, ['F#3', 'A#4', 'E5'], .42, swell=[(0, .6), (1, 1.25)])
put('low', at(5, 2), drum(52, 1.4, .5, .6), .5); put('low', at(6, 1), drum(48, 2, .8, .7), .75); put('air', at(5, 2) + .02, lake(hz('E5'), .4), .5, .4); put('air', at(6, 1) + .02, lake(hz('C#5'), .55), .6, -.35)
# 7-8 · four things: the four layers come in one after another, a beat apart
tune([(7, 0, 'F#5', .8), (7, 1, 'B5', .85), (7, 2, 'C#6', .8), (8, 0, 'D6', .95), (8, 1, 'E6', .8), (8, 2, 'C#6', .85)])
waltz(7, 'B2', ['F#3', 'D4'], .42); pad(7, 1, ['F#3', 'B3'], .26)
put('strings', at(8, 0) + .12, bowed(hz('B4'), 1.9, 5, .3, .8), .24); put('strings', at(8, 0) + .12, bowed(hz('G4'), 1.9, 5, .3, .8), .24)
put('cello', at(8, 1), bowed(hz('G2'), 1.5, 2, .15, .6, 1.1, .004, .3, .25), .62); bassline(8, 'G2', .5); waltz(8, 'G2', ['D4', 'B3'], .5)
put('piano', at(8, 2) + .02, felt(hz('A5'), .5), .40, .3); put('piano', at(8, 2.5) + .02, felt(hz('E5'), .45), .36, .3)
# 9-10 · too heavy: it leans forward, then the floor goes on the first beat of bar 10
tune([(9, 0, 'E6', .9), (9, .5, 'D6', .7), (9, 1, 'B5', .8), (9, 1.5, 'E6', .85), (9, 2, 'F#6', .9), (9, 2.5, 'G6', .95)]); waltz(9, 'E2', ['G3', 'C#4', 'B3'], .62)
pad(9, .97, ['E3', 'B3', 'C#4', 'G4'], .62, atk=.35, rel=.15, bright=1.35, swell=[(0, .4), (1, 1.5)])
for k in range(6): put('low', at(9, k * .5), drum(50, .8, .25 + .10 * k, .5), .7)
D0 = at(10); put('low', D0, drum(36, 4, 1.3, .9), 1.15); put('low', D0, felt(hz('F#1'), 1, 4), .9)
for n, q in (('F#3', -.4), ('G3', .4), ('C#4', 0)): put('air', D0 + .01, lake(hz(n), .8, 2.4, 14), .5, q)
for n in ('F#2', 'C#3', 'G3'): put('strings', D0, bowed(hz(n), .9, 5, .02, 1.5, 1.3, swell=[(0, 1.3), (1, .5)]), .42)
# 11-12 · the song: the box goes on alone, meets the water on beat three, and runs down
box = np.zeros(int(7 * SR))
for beat, n, v in [(0, 'F#5', .8), (1, 'B5', .85), (2, 'C#6', .85), (3, 'D6', .95), (4, 'B5', .8), (5, 'A5', .8), (6, 'F#5', .7), (7, 'B5', .7)]:
    x = tine(hz(n), v) * v; i = int(beat * BEAT * SR); box[i:i + len(x)] += x[:len(box) - i]
tt = T(4.6); s0 = 2 * BEAT; rate = np.where(tt < s0, 1, np.maximum(.10, 1 - (np.maximum(0, tt - s0) / 2.7) ** 1.15 * .92)); pos = np.cumsum(rate) / SR; box2 = np.interp(pos * SR, np.arange(len(box)), box) * seg(tt, [(0, 1), (s0, 1), (3.6, .55), (4.3, 0)])
put('box', at(11), box2, 1.1, .1); put('low', at(11, 2), drum(44, 1.8, .55, .4), .6)
pad(11, 2, ['B3', 'D4', 'F#4'], .30, atk=1.2); put('cello', at(11) + .2, bowed(hz('B2'), 4.1, 2, 1, .8, .9, .004, .5, .3), .42)
# 13-14 · the colours: the thirds drain out of the chord, open fifths stay
pad(13, 1.55, ['B3', 'D4', 'G4'], .40, atk=.5, rel=1.7, swell=[(0, 1), (.35, .9), (1, .05)]); pad(13, 2, ['G3', 'D4'], .20); put('cello', at(13), bowed(hz('G2'), 2.1, 2, .3, .6, .9, .004, .4, .3), .52); put('cello', at(14), bowed(hz('B2'), 2.1, 2, .3, .8, .9, .004, .4, .3), .5)
pad(14, 1, ['B3', 'F#4', 'B4'], .26, vib=.0008); put('low', at(13), drum(46, 1.6, .5, .3), .6); put('low', at(14), drum(43, 1.8, .6, .3), .6)
for b, n in ((13, 'D5'), (13.667, 'B4'), (14, 'F#5'), (14.667, 'B4')): put('piano', at(b) + hum(), felt(hz(n), .4), .40, .2)
# 15-16 · the lantern: the bass sinks and does not come back
t = T(3.2); g = hz('G2') * np.where(t < 2 * BEAT, 1, 2 ** (-(np.maximum(0, t - 2 * BEAT) / 1.6) ** 1.3 * 1.1)); ph = np.cumsum(g) * TAU / SR; x = sum(np.sin(ph * h) / h ** 1.25 * BODY(np.array([98. * h]))[0] for h in range(1, 9)) * np.minimum(1, t / .4) * seg(t, [(0, 1), (1.5, 1), (3.1, 0)]); put('cello', at(15), x, .34, -.1)
put('low', at(15, 2), drum(38, 3, .9, .5), .85); put('glass', at(15), glass(hz('B5'), 4.4, .8), .10); put('glass', at(16), glass(hz('F#6'), 2.2, 1.2), .06)
pad(15, 2, ['B4', 'F#5'], .13, vib=.0006, atk=1.2)
for b, n in ((15, 'E5'), (15.667, 'D5'), (16, 'B4'), (16.667, 'F#4')): put('piano', at(b) + hum(), felt(hz(n), .38), .40, .15)
# 17-18 · the letter: the piano tries the tune and leaves holes in it
for b, n, v in ((17, 'F#5', .42), (17.333, 'B5', .38), (18, 'D6', .34)): put('piano', at(b) + hum(), felt(hz(n) / 2, v), .52, .1)
put('piano', at(18, 2) + .09, felt(hz('F#4'), .25), .34, .1); put('low', at(17, 2), drum(42, 1.8, .45, .3), .6); put('glass', at(17), glass(hz('F#5'), 4.2, .9), .10)
for b in (17, 18, 19, 20): put('low', at(b), drum(47, .7, .35, .1), .75); put('low', at(b) + .27, drum(44, .6, .24, .1), .75)
# 19-20 · nothing left: a heartbeat, one far voice; then something takes a breath in
put('choir', at(19) - .2, voices(hz('B4'), 3.4, n=2, atk=1.2), .16); put('choir', at(20), voices(hz('A4'), 1.9, n=4, atk=1, rel=.25, swell=[(0, .3), (1, 1.4)]), .22)
put('glass', at(19), glass(hz('F#6'), 4.0, 1.5, .4), .05)
pad(20, .96, ['A3', 'E4', 'A4', 'C#5'], .62, atk=1.6, rel=.12, bright=1.3, swell=[(0, .1), (.5, .5), (1, 1.6)]); r = T(2.15); nz = fft_eq(rng.standard_normal((len(r), 2)), lambda f: lp(7500)(f) * hp(1500)(f)); put('air', at(20), nz * (r / 2.15)[:, None] ** 4, .10)
# 21-25 · or carry it all: everything comes back at once, louder than it left
W = [(21, 'G2', ['B3', 'D4', 'G4'], ['G3', 'B3', 'D4', 'B4']), (22, 'F#2', ['A3', 'D4', 'F#4'], ['F#3', 'A3', 'D4', 'A4']), (23, 'E2', ['G3', 'B3', 'E4'], ['E3', 'B3', 'G4', 'C#5']), (24, 'B1', ['F#3', 'B3', 'D4'], ['F#3', 'B3', 'D4', 'F#4']), (25, 'G2', ['B3', 'D4', 'G4'], ['G3', 'B3', 'E4', 'C#5'])]
M = [(21, 0, 'D6', 1), (21, 2, 'E6', .85), (22, 0, 'F#6', 1), (22, 1.5, 'E6', .7), (22, 2, 'D6', .85), (23, 0, 'E6', .95), (23, 1.5, 'D6', .7), (23, 2, 'C#6', .85), (24, 0, 'D6', .95), (24, 1, 'B5', .8), (24, 2, 'F#6', .95), (25, 0, 'G6', 1), (25, 1, 'F#6', .85), (25, 2, 'E6', .9)]
for b, ba, ch, st in W:
    waltz(b, ba if ba != 'B1' else 'B2', ch, .72); bassline(b, ba, 1); put('low', at(b), drum(48, 1.4, .8 if b in (21, 24) else .55, .5), .7); pad(b, 1, st, .74, atk=.18, rel=.6, bright=1.25)
    put('cello', at(b) - .02, bowed(hz(ba) * (2 if ba == 'B1' else 1), 2.1, 3, .12, .4, 1.15, .004, .2, .3), .62)
    for k in (0, 1, 2): put('air', at(b, k) + hum(), bells(1 if k == 0 else .6), .34, .45); 
    for k in (1, 2): put('low', at(b, k), drum(62, .5, .22, .8), .6)
def lead(notes, end, amp):   # violins sing the tune under the box
    for i, (b, k, n, v) in enumerate(notes): nx = at(*notes[i + 1][:2]) if i + 1 < len(notes) else end; put('strings', at(b, k) - .04, bowed(hz(n), nx - at(b, k), 6, .10, .35, 1.35, .0042, .18), amp * v)
tune(M, .95); tune(M, .30, oct=.5, pan=-.25); lead(M, at(26), .36)
put('low', at(21), drum(38, 3, 1.1, .7), .9); put('air', at(21), lake(hz('G4'), .7), .5, -.3)
for j, n in enumerate(('D7', 'B6', 'G6', 'D7', 'A6', 'E7')): put('box', at(21, 1) + j * .075, tine(hz(n), .6), .30, .5 - j * .15)   # the waymark takes fire
for b, n in ((22, 'A4'), (23, 'B4'), (24, 'B4'), (25, 'B4')): put('choir', at(b) - .1, voices(hz(n), 2.1, ((620, .5, 1), (1050, .4, .6), (2600, .3, .12)), 6, .3, .6), .17)
# 26-27 · the other light: the same tune, one step behind, in the other ear
K = [(26, 0, 'E6', .8), (26, 1, 'B5', .7), (26, 2, 'G5', .7), (27, 0, 'F#6', .85), (27, 1, 'C#6', .7), (27, 2, 'A5', .7)]
tune(K, .9, pan=.55); tune(K, .75, oct=.5, pan=-.75, delay=BEAT * .5)
pad(26, 1.05, ['E3', 'B3', 'F#4'], .42, atk=.4); pad(27, 1.05, ['F#3', 'C#4', 'A4'], .44, atk=.4); put('cello', at(26), bowed(hz('E2'), 2.2, 2, .2, .5, 1, .004, .3, .3), .5); put('cello', at(27), bowed(hz('F#2'), 2.2, 2, .2, .5, 1, .004, .3, .3), .5)
for b in (26, 27): put('low', at(b), drum(46, 1.2, .5, .2), .7); put('low', at(b) + .27, drum(43, 1, .3, .2), .7)
put('glass', at(26), glass(hz('B5'), 4.2, .6), .09)
# 28-29 · nearly there
R = [(28, 0, 'G5', .85), (28, 1, 'B5', .85), (28, 2, 'D6', .9), (29, 0, 'E6', 1), (29, 1, 'C#6', .85), (29, 2, 'E6', .95), (29, 2.5, 'G6', .95)]
tune(R, .95); lead(R, at(30) - .1, .32); waltz(28, 'G2', ['B3', 'D4', 'G4'], .62); waltz(29, 'A2', ['C#4', 'E4', 'G4'], .7); bassline(28, 'G2'); bassline(29, 'A2')
pad(28, 1, ['G3', 'B3', 'D4', 'B4'], .60, atk=.3, bright=1.1); pad(29, .97, ['A3', 'D4', 'E4', 'G4', 'C#5'], .74, atk=.2, rel=.3, bright=1.3, swell=[(0, .75), (1, 1.5)])
put('cello', at(28), bowed(hz('G2'), 2.2, 3, .15, .4, 1.1, .004, .2, .3), .6); put('cello', at(29), bowed(hz('A2'), 2.1, 3, .1, .3, 1.2, .004, .2, .3), .7)
for b in (28, 29):
    for k in (0, 1, 2): put('air', at(b, k) + hum(), bells(.8), .30, .45)
put('low', at(28), drum(48, 1.4, .7, .5), .7); [put('low', at(29, k * .5), drum(50, .8, .3 + .09 * k, .5), .7) for k in range(6)]
# 30-32 · home, in D major. The box has the last word and slows down before it
put('low', at(30), drum(37, 4.5, 1.25, .7), 1.05); put('low', at(30), pluck(hz('D2'), 1.1, 3.5), .9); put('piano', at(30), felt(hz('D2'), .9, 5), .8, -.2); put('air', at(30), lake(hz('D4'), .7, 2.2), .45, .3)
pad(30, 2.3, ['D3', 'A3', 'F#4', 'E4', 'A4'], .82, atk=.10, rel=2.4, bright=1.15, swell=[(0, 1.2), (.4, .8), (1, .45)]); put('cello', at(30), bowed(hz('D2'), 5, 3, .08, 2, 1.1, .004, .3, .4), .66)
for n in ('F#4', 'A4', 'D5'): put('choir', at(30), voices(hz(n), 4.0, ((620, .5, 1), (1050, .4, .6), (2600, .3, .12)), 6, .25, 2.2, [(0, 1), (1, .5)]), .15)
for b, k, n, v, late in ((30, 0, 'F#6', 1, 0), (30, 2, 'E6', .8, 0), (31, 0, 'D6', .9, .02), (31, 1, 'A5', .75, .05), (31, 2, 'E6', .7, .12), (32, 0, 'D6', .8, .30)): put('box', at(b, k) + late, tine(hz(n), v), .95 * v, .1)
for n, q in (('D3', 0), ('A3', .03), ('F#4', .06)): put('piano', at(32) + .32 + q, felt(hz(n), .4, 4), .42, -.1)
for k in (0, 1, 2): put('air', at(30, k), bells(.8), .26, .45)

# ---------------------------------------------------------------- the room: a wide valley of snow, dark and long
def space(sec=3.6):
    t = T(sec); out = np.zeros((len(t), 2))
    for c in (0, 1):
        for lo, hi, rt, a in ((60, 300, 3.0, .8), (300, 1200, 3.3, 1), (1200, 3500, 2.3, .75), (3500, 9000, 1.2, .42)): out[:, c] += fft_eq(rng.standard_normal(len(t)), lambda f: lp(hi, 3)(f) * hp(lo, 3)(f)) * 10 ** (-3 * t / rt) * a
        for k in range(9): out[int(rng.uniform(.012, .11) * SR), c] += rng.choice([-1, 1]) * 1.6 * (1 - k / 12)
    out *= np.minimum(1, t / .02)[:, None]; return out / np.sqrt((out ** 2).sum(0))
def conv(x, h):
    n = 1 << int(np.ceil(np.log2(len(x) + len(h)))); return np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(h, n, axis=0), n, axis=0)[:len(x)]
bus['strings'] = fft_eq(bus['strings'], lambda f: hp(130)(f) * (1 - .30 * np.exp(-(np.log2(np.maximum(f, 1) / 2900) / .5) ** 2))); bus['piano'] = fft_eq(bus['piano'], hp(45)); bus['box'] = fft_eq(bus['box'], hp(240))
MIX = {'box': (.27, .36), 'piano': (.48, .22), 'strings': (.70, .34), 'cello': (.50, .22), 'glass': (.9, .5), 'choir': (.9, .7), 'low': (.60, .10), 'air': (.40, .55)}
if '--levels' in sys.argv:
    for k, x in bus.items(): print(k, 'peak %.2f rms %.3f' % (abs(x * MIX[k][0]).max(), (x ** 2).mean() ** .5 * MIX[k][0]))
IR = space(); dry = sum(bus[k] * MIX[k][0] for k in bus); wet = conv(sum(bus[k] * MIX[k][0] * MIX[k][1] for k in bus), IR) * 1.0; mixd = dry + fft_eq(wet, lambda f: hp(140)(f))
# bar 10: under water. The whole orchestra goes behind the ice and is gone before bar 11
t = np.arange(N) / SR; dull = fft_eq(mixd, lp(210, 2)); u = np.clip((t - D0 - .10) / .35, 0, 1) * (t < at(11) - .02); mixd = mixd * (1 - u)[:, None] + dull * (u * 1.25)[:, None]; mixd *= np.where((t > D0) & (t < at(11)), seg(t, [(D0, 1), (D0 + .7, .9), (at(11) - .12, .10), (at(11), 1)]), 1)[:, None]
mixd *= seg(t, [(0, 1), (BARS * BAR - 1.3, 1), (BARS * BAR - .03, 0)])[:, None]; shelf = lambda f: 10 ** ((4.5 / (1 + (1900 / np.maximum(f, 1)) ** 2.5) + 3 / (1 + (6000 / np.maximum(f, 1)) ** 3) - 1.5 * np.exp(-(np.log2(np.maximum(f, 1) / 1250) / .4) ** 2)) / 20)
mixd = fft_eq(mixd, lambda f: hp(28)(f) * shelf(f))[:int(BARS * BAR * SR)]
mixd = np.tanh(mixd / (np.percentile(abs(mixd), 99.9) * 1.5)) * .9
with wave.open(out_path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mixd, -1, 1) * 32767 + rng.random(mixd.shape) - .5).astype('<i2').tobytes())
e = np.array([20 * np.log10((mixd[int(b * BAR * SR):int((b + 1) * BAR * SR)] ** 2).mean() ** .5 + 1e-9) for b in range(BARS)]); print('bars dB', ' '.join('%d' % v for v in e))
