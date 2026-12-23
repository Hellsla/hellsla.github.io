// Tests of the kuvamittari model (assets/sims/csi/kuvamittari/model.js), run by scripts/test_models.py.
const M = require('../../assets/sims/csi/kuvamittari/model.js');
const { check, near, done } = require('./_assert.js');

// scale: 100 px = 2,0 mm -> 0,02 mm/px; a 250 px line is 5,0 mm, at every orientation
for (const [dx, dy] of [[100, 0], [0, 100], [60, 80], [-60, -80]]) {
  const cal = M.calibrate({ x: 10, y: 20 }, { x: 10 + dx, y: 20 + dy }, 2, 1);
  near(`scale ${dx},${dy}`, cal.scale, 0.02, 1e-12);
  for (const [ex, ey] of [[250, 0], [0, 250], [150, 200]]) near(`length ${ex},${ey}`, M.measure({ x: 0, y: 0 }, { x: ex, y: ey }, cal, 1).length, 5, 1e-12);
}
check('coincident calibration points give none', M.calibrate({ x: 1, y: 1 }, { x: 1, y: 1 }, 2, 1) === null);
check('known length zero or negative gives none', M.calibrate({ x: 0, y: 0 }, { x: 5, y: 0 }, 0, 1) === null && M.calibrate({ x: 0, y: 0 }, { x: 5, y: 0 }, -1, 1) === null);

// uncertainty: quadrature; shrinks with a longer baseline and grows with delta; zero-length measurement still has u
const cal = M.calibrate({ x: 0, y: 0 }, { x: 100, y: 0 }, 2, 1), m = M.measure({ x: 0, y: 0 }, { x: 250, y: 0 }, cal, 1);
near('u of a measurement', m.u, 5 * Math.hypot(Math.SQRT2 / 250, Math.SQRT2 / 100), 1e-12);
const calLong = M.calibrate({ x: 0, y: 0 }, { x: 400, y: 0 }, 8, 1);
check('a longer calibration baseline gives a smaller relative uncertainty', calLong.rel < cal.rel);
check('a larger reading error gives a larger u', M.measure({ x: 0, y: 0 }, { x: 250, y: 0 }, M.calibrate({ x: 0, y: 0 }, { x: 100, y: 0 }, 2, 3), 3).u > m.u);
check('a zero-length measurement is 0 with u > 0', (() => { const z = M.measure({ x: 5, y: 5 }, { x: 5, y: 5 }, cal, 1); return z.length === 0 && z.u > 0 && Number.isFinite(z.u); })());
check('no calibration: pixels only, length null', (() => { const z = M.measure({ x: 0, y: 0 }, { x: 3, y: 4 }, null, 1); return z.px === 5 && z.length === null && z.u === null; })());

// Rf is independent of the scale and of the picture size, and lies in [0,1] for a spot within the front
const a = M.measure({ x: 0, y: 0 }, { x: 0, y: 120 }, null, 1), f = M.measure({ x: 0, y: 0 }, { x: 0, y: 300 }, null, 1);
near('Rf', M.rf(a, f, 1).rf, 0.4, 1e-12);
const a2 = M.measure({ x: 0, y: 0 }, { x: 0, y: 240 }, null, 1), f2 = M.measure({ x: 0, y: 0 }, { x: 0, y: 600 }, null, 1);
near('Rf unchanged when the picture is twice as large', M.rf(a2, f2, 1).rf, 0.4, 1e-12);
check('Rf u is smaller for the larger picture', M.rf(a2, f2, 1).u < M.rf(a, f, 1).u);
check('Rf with a zero front is null', M.rf(a, M.measure({ x: 1, y: 1 }, { x: 1, y: 1 }, null, 1), 1) === null);
check('Rf above 1 is flagged implausible', M.rf(f, a, 1).plausible === false && M.rf(a, f, 1).plausible === true);
check('Rf of a spot at the start is 0 with u > 0', (() => { const r = M.rf(M.measure({ x: 0, y: 0 }, { x: 0, y: 0 }, null, 1), f, 1); return r.rf === 0 && r.u > 0; })());

// rounding and the TSV
check('decimals: u 0,23 -> 1, u 0,12 -> 2 (leading 1 keeps two digits), u 2,4 -> 0, u 17 -> 0', M.decimals(0.23) === 1 && M.decimals(0.12) === 2 && M.decimals(2.4) === 0 && M.decimals(17) === 0 && M.decimals(24) === -1 && M.decimals(240) === -2);
check('fmt rounds to tens for u = 24: 1234 -> 1230', M.fmt(1234, M.decimals(24), ',') === '1230' && M.fmt(5.04, 2, ',') === '5,04');
check('decimals of nonsense', M.decimals(0) === 2 && M.decimals(NaN) === 2 && M.decimals(Infinity) === 2);
const t = M.tsv([{ n: 1, label: 'a', length: 5.04, u: 0.12, unit: 'mm', rf: 0.4, urf: 0.01 }, { n: 2, label: 'b', length: null, u: null, unit: 'mm' }], ['#', 'x', 'L', 'u', 'yks', 'Rf', 'u(Rf)'], ',');
check('TSV: header, comma decimals, tabs, empty cells', t.split('\n').length === 3 && t.split('\n')[1] === '1\ta\t5,04\t0,12\tmm\t0,400\t0,010' && t.split('\n')[2] === '2\tb\t\t\tmm\t\t', t);
check('TSV with a dot', M.tsv([{ n: 1, label: 'a', length: 5, u: 0.5, unit: 'mm' }], ['h'], '.').split('\n')[1] === '1\ta\t5.0\t0.5\tmm\t\t');
done();
