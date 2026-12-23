// Kuvamittari model (no drawing): measuring lengths on a picture the student loads. Two calibration points on a known
// length give the scale; each measurement is two points; reading precision is the uncertainty of one point in pixels.
// Quantities: px = distance in image pixels; scale = known length / px distance of the calibration points.
// Uncertainty (independent readings, quadrature): a distance of two points has u(d) = sqrt(2) * delta; so
//   u(L)/L = sqrt( (u(d)/d)^2 + (u(c)/c)^2 ),  L = d * scale, c = calibration distance in px, scale = K / c.
// Rf = d_substance / d_front, both from the start line, so the scale cancels and only the readings count:
//   u(Rf)/Rf = sqrt( (u(d1)/d1)^2 + (u(d2)/d2)^2 ).
// No data of its own: everything comes from the points the student sets on the student's own picture.
// Used by sim.js (window.KuvamittariModel) and tests/models/kuvamittari.test.js.
(function (root) {
  const dist = (a, b) => Math.hypot(b.x - a.x, b.y - a.y);
  const ud = (delta) => Math.SQRT2 * delta;                       // uncertainty of a distance of two read points (px)
  const rel = (d, delta) => (d > 0 ? ud(delta) / d : Infinity);

  // calibration: {p1, p2, known (> 0, in the chosen unit), delta}; null when the points coincide or known <= 0
  function calibrate(p1, p2, known, delta) {
    const c = dist(p1, p2);
    if (!(c > 0) || !(known > 0)) return null;
    return { c, known, scale: known / c, rel: rel(c, delta) };
  }
  // one measurement from two points: px length, and with a calibration the length and its uncertainty
  function measure(a, b, cal, delta) {
    const d = dist(a, b), r = { px: d, uPx: ud(delta), length: null, u: null };
    if (cal && d > 0) { r.length = d * cal.scale; r.u = r.length * Math.hypot(rel(d, delta), cal.rel); }
    else if (cal) { r.length = 0; r.u = cal.scale * ud(delta); }
    return r;
  }
  // Rf of two measurements (substance, front): ratio of pixel lengths; null when the front length is zero
  function rf(sub, front, delta) {
    if (!(front.px > 0)) return null;
    const v = sub.px / front.px;
    const u = sub.px > 0 ? v * Math.hypot(rel(sub.px, delta), rel(front.px, delta)) : ud(delta) / front.px;
    return { rf: v, u, plausible: v >= 0 && v <= 1 };
  }
  // number of significant decimals for value ± u: u to one significant digit (two when it starts with 1)
  function decimals(u) {
    if (!(u > 0) || !Number.isFinite(u)) return 2;
    const e = Math.floor(Math.log10(u)), lead = Math.floor(u / Math.pow(10, e));
    return lead === 1 ? 1 - e : -e;                                // negative: round to tens, hundreds
  }
  const fmt = (v, d, dec) => (d >= 0 ? v.toFixed(d) : String(Math.round(v / Math.pow(10, -d)) * Math.pow(10, -d))).replace('.', dec);
  // TSV text of the rows ([{n, label, length, u, unit, rf, urf}]) for a spreadsheet; dec is '.' or ','
  const rd = (r) => Math.max(0, decimals(r.urf));
  function tsv(rows, head, dec) {
    const out = [head.join('\t')];
    for (const r of rows) {
      const d = decimals(r.u);
      out.push([r.n, r.label, r.length === null ? '' : fmt(r.length, d, dec), r.u === null ? '' : fmt(r.u, d, dec), r.unit,
        r.rf === null || r.rf === undefined ? '' : fmt(r.rf, rd(r), dec), r.urf === null || r.urf === undefined ? '' : fmt(r.urf, rd(r), dec)].join('\t'));
    }
    return out.join('\n');
  }
  const api = { dist, ud, calibrate, measure, rf, decimals, fmt, tsv };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.KuvamittariModel = api;
})(typeof window !== 'undefined' ? window : globalThis);
