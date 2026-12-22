// Jäähtymiskäyrä (Kiviruukki CSI, work queue 81 pilot PR 1): Newton's law of cooling, free of any drawing so that a test
// can run it in Node. A body with ONE temperature T in surroundings at a constant temperature T_a:
//   dT/dt = -(T - T_a)/τ   ->   T(t) = T_a + (T0 - T_a) e^{-t/τ}
// Read backwards: a reading T_m was reached at t = τ ln((T0 - T_a)/(T_m - T_a)). With T_a known to ±u the time lies
// between the times of T_a - u (shorter) and T_a + u (longer); when T_m could be the surroundings' own temperature there is
// no upper end. Assumptions: one temperature for the whole body, constant surroundings, constant τ. Times in minutes, °C.
// General values only: the simulation never carries a case's readings or clock times.
(function (root) {
  const temp = (t, T0, Ta, tau) => Ta + (T0 - Ta) * Math.exp(-t / tau);
  // minutes from T0 to the reading Tm; null when the curve never has that value (above T0, or at T_a or below)
  const timeTo = (Tm, T0, Ta, tau) => (Tm > T0 || Tm <= Ta ? null : tau * Math.log((T0 - Ta) / (Tm - Ta)));
  const lnDiff = (T, Ta) => Math.log(T - Ta);
  // {t, lo, hi}: the time at T_a, the shortest and the longest time when T_a is T_a ± u. lo null: never reached.
  // hi Infinity: no upper end. t null: not reached at T_a itself.
  function bracket(Tm, T0, Ta, u, tau) {
    const t = timeTo(Tm, T0, Ta, tau), lo = timeTo(Tm, T0, Ta - u, tau);
    const hi = lo === null ? null : (Tm <= Ta + u && u > 0 ? Infinity : timeTo(Tm, T0, Ta + u, tau));
    return { t, lo, hi };
  }
  // the limits as printed, in whole minutes, rounded OUTWARDS: the shorter time down, the longer up, so that the printed
  // range never claims less than the model gives (and never collapses to "4 min - 4 min")
  const outward = (b) => ({ lo: Math.floor(b.lo + 1e-9), hi: b.hi === Infinity ? Infinity : Math.ceil(b.hi - 1e-9) });
  const api = { temp, timeTo, lnDiff, bracket, outward };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.JaahtymisModel = api;
})(typeof window !== 'undefined' ? window : globalThis);
