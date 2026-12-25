// The timeline. Everything is counted in bars of the music: 3/4 at 81.8 BPM, so one bar is 2.2 s = 66 frames and every cut lands on a downbeat.
export const W = 1920, H = 1080, FPS = 30, BAR = 66, HANDLE = 6;   // HANDLE: extra frames on both sides of a cut, used by the ice transition (12 frames in all)
// cap: [text, from bar, to bar]. *word* = the thing you lose: it leaves the line in its own way on beat three (lose: sink, drain, dim or ink). ^word^ = red.  cut: how the shot starts: ice (cracks open), dip (from black), hard
export const SHOTS = [
  { id: 'T00', bars: 1, still: 'thumbnail.png' },
  { id: 'S01', bars: 2, cut: 'ice', cap: [["New Year’s Eve.", 0, .85], ['Across the lake, one window is still lit.', .85, 2]] },
  { id: 'S02', bars: 2, cut: 'ice', cap: [['You are walking home.', .1, 2]] },
  { id: 'S03', bars: 2, cut: 'ice', cap: [['The ice is thin.', .1, 2]] },
  { id: 'S04', bars: 2, cut: 'ice', cap: [['You carry four things.', 0, .8], ['A song. Your colours. A lantern. A letter.', .8, 2]] },
  { id: 'S05', bars: 2, cut: 'ice', cap: [['Together, they are too heavy.', 0, 1.05]] },
  { id: 'S06', bars: 2, lose: 'sink', cut: 'dip', cap: [['Let go of the *song*', .1, 1], ['and the music stops.', 1, 2]] },
  { id: 'S07', bars: 2, lose: 'drain', cut: 'ice', cap: [['Let go of your *colours*', 0, .95], ['and only ^red^ remains.', .95, 2]] },
  { id: 'S08', bars: 2, lose: 'dim', cut: 'ice', cap: [['Let go of the *lantern*', 0, .95], ['and the dark moves closer.', .95, 2]] },
  { id: 'S09', bars: 2, lose: 'ink', cut: 'ice', cap: [['Let go of the *letter*', 0, .95], ['and you forget why you are walking.', .95, 2]] },
  { id: 'S10', bars: 2, cut: 'ice', cap: [['You can’t get any of it back.', .1, 1.75]] },
  { id: 'S11', bars: 1, cut: 'hard', cap: [['Or carry it all', 0, 1]] },
  { id: 'S12', bars: 2, cut: 'hard', hud: 1, top: 1, cap: [['and find a way across.', 0, 2]] },
  { id: 'S13', bars: 1, cut: 'hard', cap: [['8 crossings', 0, 1]] },
  { id: 'S14', bars: 1, cut: 'hard', cap: [['3 endings', 0, 1]] },
  { id: 'S15', bars: 2, cut: 'ice', cap: [['You are not the only light on the lake.', .15, 2]] },
  { id: 'S16', bars: 2, cut: 'ice', cap: [['What will you still be carrying', 0, 1], ['when you get there?', 1, 2]] },
  { id: 'S17', bars: 3, cut: 'dip', title: 1 },
];
export function timeline() { let f = 0; return SHOTS.map(s => { const o = { ...s, start: f, len: s.bars * BAR }; f += o.len; return o; }); }
