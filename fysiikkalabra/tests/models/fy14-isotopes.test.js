// The Isotope Builder's decay sentences (assets/units/fy14/fx/isotopes.js), run by scripts/test_models.py with node.
// Reference: fy14-isotope-decay-reference.json, every radioactive nuclide of the builder's chart with its NUBASE2020
// decay modes [mode, intensity %, 1 if only expected], as copied in the mendeleev 1.4.0 Python package.
// The builder must name the decay with the largest intensity, and must not name any other kind of main decay.
const { check, done } = require('./_assert.js');
global.window = { FX: {} };
require('../../assets/units/fy14/fx/isotopes.js');
const data = require('../../assets/units/fy14/data/nuclides.json');
const ref = require('./fy14-isotope-decay-reference.json');

const PHRASE = { 'B-': 'β-', 'B+': 'β+', EC: 'captures an electron', A: 'α decay', p: 'emits a proton', n: 'emits a neutron', '2p': 'emits two protons',
  '2n': 'emits two neutrons', '3n': 'emits three neutrons', '3p': 'emits three protons', '4n': 'emits four neutrons', SF: 'spontaneous fission',
  '2B-': 'two neutrons turn into protons', '2B+': 'two protons turn into neutrons' };
const plain = (z, n) => window.FX.isotopes.decayNote(data, z, n, 'element').replaceAll('$\\beta^-$', 'β-').replaceAll('$\\beta^+$', 'β+').replaceAll('$\\alpha$', 'α');
// the decay part of the sentence: what follows the remark about the number of neutrons
const decayPart = (t) => t.slice(Math.max(t.indexOf(' When it decays'), t.indexOf(' It decays in'), t.indexOf(' How it decays')));

const radioactive = Object.keys(data.chart).filter((k) => data.chart[k] !== 'stable' && !/^unbound/.test(data.chart[k]));
for (const k of radioactive) {
  const [z, n] = k.split('-').map(Number), modes = (ref[k] || []).filter((m) => m[0] in PHRASE);
  check(`${k}: in the reference table`, modes.length);
  if (!modes.length) continue;
  const observed = modes.filter((m) => !m[2]), pool = observed.length ? observed : modes;
  const main = pool.reduce((a, b) => ((b[1] ?? -1) > (a[1] ?? -1) ? b : a))[0];
  const text = decayPart(plain(z, n));
  check(`${k}: names the main decay ${main}: ${text}`, text.indexOf(PHRASE[main]) >= 0);
  check(`${k}: hedges an unobserved decay`, observed.length > 0 || text.includes('has not been confirmed'));
  for (const [code, words] of Object.entries(PHRASE)) if (text.includes(words))
    check(`${k}: ${code} is named but is not a decay of it of 1 % or more`, code === main || pool.some((m) => m[0] === code && (m[1] ?? 0) >= 1));
}
check('only radioactive nuclides have a decay', Object.keys(data.decay).every((k) => radioactive.includes(k)));
check('the chart is covered', radioactive.length > 2500);

// Anchors written by hand from textbook nuclear physics, independent of the table above.
for (const [z, n, name, want] of [[1, 2, 'tritium', 'β-'], [1, 3, 'H-4', 'emits a neutron'], [2, 3, 'He-5', 'emits a neutron'], [2, 4, 'He-6', 'β-'],
  [4, 3, 'Be-7', 'captures an electron'], [4, 4, 'Be-8', 'α decay'], [6, 8, 'C-14', 'β-'], [9, 9, 'F-18', 'β+'], [19, 21, 'K-40', 'β-'], [19, 21, 'K-40', 'β+'],
  [84, 126, 'Po-210', 'α decay'], [0, 1, 'neutron', 'β-']]) check(`${name} says ${want}: ${plain(z, n)}`, plain(z, n).includes(want));
for (const [z, n, name] of [[1, 3, 'H-4'], [2, 3, 'He-5'], [4, 4, 'Be-8'], [4, 3, 'Be-7']]) check(`${name} has no beta decay`, !plain(z, n).includes('β'));
done();
