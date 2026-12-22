// Physics tests of the Kiviruukki CSI cooling model (assets/sims/csi/jaahtyminen/model.js), run by scripts/test_models.py
// with node (work queue 81, pilot PR 1). Newton's law of cooling, T(t) = T_a + (T0 - T_a)e^{-t/τ}: the closed form equals a
// numeric integration (Heun) of dT/dt = -(T - T_a)/τ; the time of a reading is its inverse; the time bracket that the
// surroundings' uncertainty u gives runs from T_a - u (shorter) to T_a + u (longer) and has no upper end when the reading
// can be the surroundings' own temperature. General values only, never a case's readings.
const M = require('../../assets/sims/csi/jaahtyminen/model.js');
const { check, near, done } = require('./_assert.js');

for (const T0 of [30, 55, 60]) for (const Ta of [0, 20, 25]) for (const tau of [5, 25, 60]) {
  const id = `T0 ${T0} Ta ${Ta} tau ${tau}`;
  near(`${id}: starts at T0`, M.temp(0, T0, Ta, tau), T0, 1e-12);
  near(`${id}: after one tau the difference has fallen to 1/e`, (M.temp(tau, T0, Ta, tau) - Ta) / (T0 - Ta), Math.exp(-1), 1e-12);
  let T = T0; const dt = tau / 1000, steps = 3000;
  for (let i = 0; i < steps; i++) { const f = (x) => -(x - Ta) / tau, a = f(T), b = f(T + a * dt); T += (a + b) * dt / 2; }
  near(`${id}: closed form equals the numeric integration`, T, M.temp(steps * dt, T0, Ta, tau), 1e-5);
  const Tm = Ta + 0.4 * (T0 - Ta);
  near(`${id}: the time of a reading inverts the curve`, M.temp(M.timeTo(Tm, T0, Ta, tau), T0, Ta, tau), Tm, 1e-12);
  near(`${id}: the start reading takes no time`, M.timeTo(T0, T0, Ta, tau), 0, 1e-12);
  check(`${id}: a reading above the start has no time`, M.timeTo(T0 + 1, T0, Ta, tau) === null);
  check(`${id}: a reading at the surroundings or below has no time`, M.timeTo(Ta, T0, Ta, tau) === null && M.timeTo(Ta - 1, T0, Ta, tau) === null);
  near(`${id}: ln of the difference falls in a straight line, slope -1/tau`, (M.lnDiff(M.temp(10, T0, Ta, tau), Ta) - M.lnDiff(M.temp(0, T0, Ta, tau), Ta)) / 10, -1 / tau, 1e-9);
}

const b = M.bracket(35, 55, 20, 1, 25);
near('bracket: centre', b.t, 25 * Math.log(35 / 15), 1e-12);
near('bracket: the colder surroundings give the shorter time', b.lo, 25 * Math.log((55 - 19) / (35 - 19)), 1e-12);
near('bracket: the warmer surroundings give the longer time', b.hi, 25 * Math.log((55 - 21) / (35 - 21)), 1e-12);
check('bracket: lo < t < hi', b.lo < b.t && b.t < b.hi);
const z = M.bracket(35, 55, 20, 0, 25);
check('bracket: no uncertainty, one time', z.lo === z.t && z.hi === z.t);
const open = M.bracket(21, 55, 20, 2, 25);
check('bracket: reading inside the uncertainty of the surroundings has no upper end', open.hi === Infinity && open.lo !== null && open.t !== null);
const centreGone = M.bracket(19, 55, 20, 2, 25);
check('bracket: reading below T_a but above T_a - u: no centre time, a lower end, no upper end', centreGone.t === null && centreGone.lo !== null && centreGone.hi === Infinity);
const never = M.bracket(10, 55, 20, 2, 25);
check('bracket: reading below T_a - u is never reached', never.t === null && never.lo === null && never.hi === null);
const above = M.bracket(58, 55, 20, 1, 25);
check('bracket: reading above the start is never reached', above.t === null && above.lo === null && above.hi === null);
const r = M.outward(M.bracket(35, 55, 20, 1, 5));
check('limits are rounded outwards, never to the same minute (tau 5: 4,05-4,44 is 4-5)', r.lo === 4 && r.hi === 5);
const r2 = M.outward(M.bracket(22, 55, 20, 2, 25));
check('a lower limit is rounded down (55,62 is 55); no upper end stays', r2.lo === 55 && r2.hi === Infinity);
check('a whole minute stays itself', M.outward({ lo: 3, hi: 7 }).lo === 3 && M.outward({ lo: 3, hi: 7 }).hi === 7);
done();
