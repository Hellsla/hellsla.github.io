// Data tests of the TSC lesson 1 timeline model (assets/sims/transatlantic/space-timeline/model.js), run by scripts/test_models.py
// with node (75.G). The model is data, no physics: every event of every theme is checked for order, its date against its year and
// its place on the scale bar, its picture, alt text and source; the numbers the lesson text states (25 events, 1957 to 2026, the
// decade with the most events) are recomputed here.
const fs = require('fs');
const path = require('path');
const { check, done } = require('./_assert.js');
const dir = path.join(__dirname, '../../assets/sims/transatlantic/space-timeline');
global.window = {};
require(path.join(dir, 'model.js'));
const { EVENTS, THEMES } = window.TimelineData;
check('25 events from 1957 to 2026', EVENTS.length === 25 && EVENTS[0].y === 1957 && EVENTS[24].y === 2026);
check('ids are unique', new Set(EVENTS.map((e) => e.id)).size === EVENTS.length);
const keys = THEMES.map((t) => t[0]);
EVENTS.forEach((e, i) => {
  check(`${e.id}: not before the previous event`, i === 0 || EVENTS[i - 1].t <= e.t);
  check(`${e.id}: the decimal year lies in its year`, Math.floor(e.t) === e.y);
  check(`${e.id}: the date names its year`, e.d.includes(String(e.y)));
  check(`${e.id}: themes exist`, e.th.length > 0 && e.th.every((t) => keys.includes(t)));
  check(`${e.id}: the picture exists and has an alt text`, fs.existsSync(path.join(dir, 'img', e.img)) && e.alt.length >= 20);
  check(`${e.id}: text, credit and a NASA or ESA source`, e.x && e.c && /^https:\/\/(www\.nasa\.gov|science\.nasa\.gov|www\.esa\.int)\//.test(e.src.url));
});
keys.forEach((k) => check(`theme ${k} shows at least one event`, EVENTS.some((e) => e.th.includes(k))));
check('the theme filter The Moon shows Apollo 8, 11, 13, 17 and Artemis I and II', EVENTS.filter((e) => e.th.includes('moon')).map((e) => e.id).join() === 'apollo8,apollo11,apollo13,apollo17,artemis1,artemis2');
const decades = {};
EVENTS.forEach((e) => { const d = Math.floor(e.y / 10) * 10; decades[d] = (decades[d] || 0) + 1; });
check('the 2020s have the most events, alone', Object.entries(decades).every(([d, n]) => d === '2020' || n < decades[2020]));
done();
