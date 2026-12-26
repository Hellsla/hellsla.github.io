/* Common-mistake recognition for a wrong number (work queue 17c PR 1, K5). One pure function, no page, no storage:
   window.flMistake(value, answer, tol, unit, step) -> 'sign' | 'magnitude' | 'time' | 'kelvin' | null.
   Called by lesson.js part 1 when the answer check says "no" (inquiry.js, a task's own `mistakes`, then overrides it).
   Every rule uses the check's tolerance: tol relative (the larger of 2 % and the task's own); the sign and kelvin rules also allow
   half of step, one unit of the answer's last shown digit; never when the answer is 0 or the value is 0. Order:
   1 sign (value ≈ −answer), 2 order of magnitude (value / answer ≈ 10^k, k = ±1…±9), 3 time and speed, only for a unit with time in it (ratio ≈ 3,6, 60,
   3600 or an inverse), 4 kelvin and celsius (|value − answer| ≈ 273,15, only when the unit is K or °C; tested right after the sign, before the ratios). Rules that need
   the task's formula (degrees and radians, a forgotten square or half) are not here (17c PR 2). */
(() => {
  const RATIOS = [3.6, 60, 3600];
  // the time rule only for a unit that has time in it (s, min, h, a, /s, ·s, W, kWh, Hz, A, Bq), so a force or a length is never told to check the unit of time
  const TIME_UNIT = /(?:^|[\/·*])(?:s|min|h|a|d)(?:$|[\/·*²³^⁻])|^[kMGm]?(?:W|Wh|Hz|A|Bq)$|Wh$/;
  window.flMistake = (value, answer, tol, unit, step) => {
    const v = Number(value), a = Number(answer);
    if (!Number.isFinite(v) || !Number.isFinite(a) || v === 0 || a === 0) return null;
    const rel = Math.max(0.02, Number(tol) || 0), half = (Number(step) || 0) / 2;
    const near = (x, target) => Math.abs(x - target) <= Math.max(rel * Math.abs(target), half) * (1 + 1e-9);   // the check's own width, scaled to the target
    const u = String(unit || '').replace(/[\s\u00a0\u2009]/g, '');
    if (near(v, -a)) return 'sign';
    const r = Math.abs(v / a);
    // a value that is the answer times a power of ten can also differ from it by about 273: that is an order of magnitude, not kelvin,
    // unless the difference is 273,15 itself (work queue 117.2)
    const power = Math.sign(v) === Math.sign(a) && [1, 2, 3, 4, 5, 6, 7, 8, 9].some((k) => Math.abs(r / 10 ** k - 1) <= rel || Math.abs(r * 10 ** k - 1) <= rel);
    const off = Math.abs(Math.abs(v - a) - 273.15);
    if ((u === 'K' || u === '°C' || u === '℃') && off <= Math.max(0.02 * 273.15, half) && (!power || off <= Math.max(0.5, half))) return 'kelvin';
    if (Math.sign(v) === Math.sign(a)) {
      for (let k = 1; k <= 9; k++) for (const s of [1, -1]) if (Math.abs(r / Math.pow(10, s * k) - 1) <= rel) return 'magnitude';
      if (TIME_UNIT.test(u)) for (const t of RATIOS) if (Math.abs(r / t - 1) <= rel || Math.abs(r * t - 1) <= rel) return 'time';
    }
    return null;
  };

  // The misconception engine's browser half (work queue 86.8, B 409; the derivation is scripts/virhe_saannot.py, build time).
  // window.flDiagnose(value, wrong, answer, tol, step) -> { id, need } | null. `wrong` is the page's data-wrong: [{id, v, n}], the
  // numbers a known mistake would give, derived from the task's own answer expression. A diagnosis needs sufficient evidence:
  // the value lies in the check's band of exactly one family (two families, or a value in none, is null: the general hint),
  // and not near the answer itself. `need` is how many wrong attempts with the same id are needed before it is told (1 or 2).
  // Pure: no page, no storage; never prints a number.
  window.flDiagnose = (value, wrong, answer, tol, step) => {
    const v = Number(value), a = Number(answer);
    if (!Array.isArray(wrong) || !wrong.length || !Number.isFinite(v) || !Number.isFinite(a) || a === 0) return null;
    const rel = Math.max(0.02, Number(tol) || 0), half = (Number(step) || 0) / 2;
    if (Math.abs(v - a) <= Math.max(0.05 * Math.abs(a), half) * (1 + 1e-9)) return null;   // the answer's own "Lähellä" band
    const hit = wrong.filter((w) => Number.isFinite(Number(w.v)) && Math.abs(v - w.v) <= Math.max(rel * Math.abs(w.v), half) * (1 + 1e-9));
    const ids = [...new Set(hit.map((w) => w.id))];
    if (ids.length !== 1) return null;
    return { id: ids[0], need: Math.max(1, ...hit.map((w) => Number(w.n) || 1)) };
  };

  // A typed number (teacher 2026-11-10, FY6 fixes): a decimal comma or point, spaces between digit groups (10 000),
  // a power of ten as 9,99e17, 9,99 · 10^17, 9,99×10^{17}, 9,99*10^-19 or 3,73 × 10⁻¹⁹ (teacher 2026-11-10, FY8), an optional "x =" before it and a unit
  // after it (3 Ω, 2,5 m/s). Anything else that is not one number, such as 2/3 or 2,5,3, is NaN and never another number.
  // read(s) -> { v, rest, pow } (rest: what is written after the number, the unit; pow: a power of ten was written after the
  // coefficient, 9,99e17 or 9,99 · 10^17) or null; flParse is its number, NaN when it is null.
  const plain = (s) => String(s).trim().replace(/[\u00a0\u2009\u202f]/g, ' ').replace(/[−–]/g, '-');
  const read = (s, powUnit) => {
    let t = plain(s);
    // a unit that starts with "1/" (0,023 1/a, 5 1/s): split off before the digit groups are joined, or "5 1/s" reads as 51/s.
    // Only a letter may follow the slash: "2 1/2" stays not a number.
    let inv = t.match(/^(.*\d[.,]?)\s+(1\s*\/\s*\(?\s*[\p{L}°].*)$/u);
    // powUnit (the task's own unit starts with a power of ten, 10³⁷ 1/s): the number may also end in superscripts or braces, 8,94 · 10³⁷ 1/s.
    const sup = !inv && powUnit;
    if (sup) inv = t.match(/^(.*\d\s*(?:[·⋅×xX*]|\\cdot|\\times)\s*10\s*(?:[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\s*\{\s*[+-]?\d+\s*\}))\s+(1\s*\/\s*\(?\s*[\p{L}°].*)$/u);
    if (inv) { const head = read(inv[1]); return head && !head.rest ? { v: head.v, rest: inv[2], pow: head.pow, sup } : null; }
    t = t.replace(/^[^\d+\-.,=≈]*[=≈]\s*/, '').replace(/(\d)\s+(?=\d)/g, '$1');
    t = t.replace(/10\s*([⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g, (m, e) => '10^' + [...e].map((c) => '⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c)).map((i) => '+-0123456789'[i]).join(''));   // 10⁻¹⁹
    const m = t.match(/^([+-]?)()\s*10\s*\^\s*()(\{\s*[+-]?\d+\s*\}|[+-]?\d+)(.*)$/)   // 10^-3
      || t.match(/^([+-]?)\s*(\d+(?:[.,]\d*)?|[.,]\d+)(?:\s*[eE]\s*([+-]?\d+)|\s*(?:[·⋅×xX*]|\\cdot|\\times)\s*10\s*\^\s*(\{\s*[+-]?\d+\s*\}|[+-]?\d+))?(.*)$/);
    if (!m) return null;
    const rest = m[5].trim();
    if (rest && /^[\d.,/:*·⋅×^+\-=⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹]/.test(rest)) return null;   // 2/3, 2,5,3, 3^2, 2⁵, 2-1: not one number
    const exp = m[3] !== undefined && m[3] !== '' ? Number(m[3]) : m[4] !== undefined ? Number(m[4].replace(/[{}\s]/g, '')) : 0;
    const mant = m[2] === '' ? 1 : Number(m[2].replace(',', '.'));
    return { v: Number(`${m[1] === '-' ? '-' : ''}${mant}e${exp}`), rest, pow: m[2] !== '' && (m[3] || m[4]) !== undefined };
  };
  window.flParse = (s) => { const r = read(s); return r ? r.v : NaN; };
  // The task's own unit with a leading power of ten (10¹⁵ 1/s, · 10⁵ m/s), typed after the number: cut off, so the number is judged
  // in the field's unit ("1,24 · 10⁸ m/s" in a field whose unit is · 10⁸ m/s is 1,24, not 1,24e8). Anything else is returned as it was.
  const flat = (s) => plain(s).replace(/[⁺⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, (e) => '^' + [...e].map((c) => '+-0123456789'['⁺⁻⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c)]).join(''));
  const cutUnit = (text, unit) => {
    const u = flat(unit).replace(/\s/g, '');
    const pattern = [...u].map((c) => c.replace(/[.*+?^${}()|[\]\\\/]/, '\\$&')).join('\\s*');
    const m = flat(text).match(new RegExp('^(.*\\d[.,]?)' + (u[0] === '·' ? '\\s*' : '\\s+') + pattern + '\\.?$'));
    return m ? m[1] : text;
  };

  // The unit written after a number (work queue 88.1b, B 416): window.flUnit(text) -> null when the text is not a unit this table
  // reads, else { kind, dim, f, f10 }: dim the exponents of m, kg, s, A, K, mol, cd, rad; f the factor to the SI unit; kind 'si', 'offset'
  // (a temperature on the Celsius scale, alone) or 'power10' (a leading power of ten, f10, "10⁻⁶ 1/K": the check of the unit is off for such a task unit).
  // The table is the one of scripts/yksikot.py (that file is the proposal and the report, test_yksikko.py keeps the two equal):
  // SI base units, derived units, the prefixes p ... P, products and quotients written as m/s, m s^-1, m·s⁻¹, m*s^-2, J/(kg·K).
  const DIMS = ['m', 'kg', 's', 'A', 'K', 'mol', 'cd', 'rad'];
  const D = (o) => DIMS.map((k) => o[k] || 0);
  const NONE = D({});
  const SYM = {
    m: [D({ m: 1 }), 1], g: [D({ kg: 1 }), 1e-3], s: [D({ s: 1 }), 1], A: [D({ A: 1 }), 1], K: [D({ K: 1 }), 1], mol: [D({ mol: 1 }), 1],
    N: [D({ kg: 1, m: 1, s: -2 }), 1], J: [D({ kg: 1, m: 2, s: -2 }), 1], W: [D({ kg: 1, m: 2, s: -3 }), 1], Pa: [D({ kg: 1, m: -1, s: -2 }), 1],
    V: [D({ kg: 1, m: 2, s: -3, A: -1 }), 1], 'Ω': [D({ kg: 1, m: 2, s: -3, A: -2 }), 1], C: [D({ A: 1, s: 1 }), 1], Hz: [D({ s: -1 }), 1],
    T: [D({ kg: 1, s: -2, A: -1 }), 1], Wb: [D({ kg: 1, m: 2, s: -2, A: -1 }), 1], F: [D({ kg: -1, m: -2, s: 4, A: 2 }), 1],
    H: [D({ kg: 1, m: 2, s: -2, A: -2 }), 1], S: [D({ kg: -1, m: -2, s: 3, A: 2 }), 1],
    Bq: [D({ s: -1 }), 1], Gy: [D({ m: 2, s: -2 }), 1], Sv: [D({ m: 2, s: -2 }), 1], lx: [D({ cd: 1, m: -2 }), 1],
    eV: [D({ kg: 1, m: 2, s: -2 }), 1.602176634e-19], Wh: [D({ kg: 1, m: 2, s: -2 }), 3600], Ah: [D({ A: 1, s: 1 }), 3600],
    l: [D({ m: 3 }), 1e-3], L: [D({ m: 3 }), 1e-3], bar: [D({ kg: 1, m: -1, s: -2 }), 1e5],
    u: [D({ kg: 1 }), 1.66053906660e-27], pc: [D({ m: 1 }), 3.0856775814913673e16], AU: [D({ m: 1 }), 1.495978707e11],
    rad: [D({ rad: 1 }), 1], mmHg: [D({ kg: 1, m: -1, s: -2 }), 133.322387415]
  };
  const PREFIXABLE = new Set(['m', 'g', 's', 'A', 'K', 'mol', 'N', 'J', 'W', 'Pa', 'V', 'Ω', 'C', 'Hz', 'T', 'Wb', 'F', 'H', 'S', 'Bq', 'Gy', 'Sv', 'lx',
    'eV', 'Wh', 'Ah', 'l', 'L', 'bar', 'pc', 'u', 'rad']);
  const PREFIX = { p: 1e-12, n: 1e-9, 'µ': 1e-6, 'μ': 1e-6, m: 1e-3, c: 1e-2, d: 1e-1, k: 1e3, M: 1e6, G: 1e9, T: 1e12, P: 1e15 };
  const EXACT = {
    min: [D({ s: 1 }), 60], h: [D({ s: 1 }), 3600], d: [D({ s: 1 }), 86400], vrk: [D({ s: 1 }), 86400], a: [D({ s: 1 }), 31557600],
    t: [D({ kg: 1 }), 1000], ha: [D({ m: 2 }), 1e4], '°': [D({ rad: 1 }), Math.PI / 180], '%': [NONE, 0.01], ppm: [NONE, 1e-6],
    Nm: [D({ kg: 1, m: 2, s: -2 }), 1], kt: [D({ kg: 1 }), 1e6], Mpc: [D({ m: 1 }), 3.0856775814913673e22]
  };
  const SUPERS = '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺', PLAIN = '0123456789-+';
  const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const mulD = (a, b, sg) => a.map((x, i) => x + (sg || 1) * b[i]);
  const atom = (a) => {
    if (has(EXACT, a)) return EXACT[a];
    if (has(SYM, a)) return SYM[a];
    if (a === '°C' || a === '℃') return SYM.K;   // inside a product (J/(kg·°C)): a temperature difference, the same size as a kelvin
    if (a.length > 1 && has(PREFIX, a[0]) && PREFIXABLE.has(a.slice(1))) return [SYM[a.slice(1)][0], SYM[a.slice(1)][1] * PREFIX[a[0]]];
    if (a.length > 1 && has(PREFIX, a[0]) && a.slice(1) === 't') return [EXACT.t[0], EXACT.t[1] * PREFIX[a[0]]];
    return null;
  };
  const term = (t) => {
    if (t === '1') return [NONE, 1];
    const m = t.match(/^([^\d⁰¹²³⁴⁵⁶⁷⁸⁹⁻^]+?)(?:\^?\s*([+\-−]?\d+)|([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+))?$/);
    if (!m) return null;
    const sym = m[1];
    let e = 1;
    if (m[2]) e = parseInt(m[2].replace('−', '-'), 10);
    else if (m[3]) e = parseInt([...m[3]].map((c) => PLAIN[SUPERS.indexOf(c)]).join(''), 10);
    let r = atom(sym);
    if (!r && sym.length > 1) {   // Vs = V·s, Am = A·m (two symbols written together)
      for (let i = 1; i < sym.length; i++) {
        const x = atom(sym.slice(0, i)), y = atom(sym.slice(i));
        if (x && y && !(has(PREFIX, sym.slice(0, i)) && PREFIXABLE.has(sym.slice(i)))) { r = [mulD(x[0], y[0]), x[1] * y[1]]; break; }
      }
    }
    return r ? [r[0].map((x) => x * e), Math.pow(r[1], e)] : null;
  };
  const product = (s) => {
    s = s.trim();
    if (!s) return null;
    let dim = NONE, fac = 1, any = false;
    const re = /([·*/ ]*)(\([^()]*\)|[^·*/ ()]+)/g;
    let tok, last = 0;
    while ((tok = re.exec(s))) {
      if (tok.index !== last) return null;   // a character the tokens cannot start from
      last = re.lastIndex;
      const sign = tok[1].includes('/') ? -1 : 1, t = tok[2];
      const r = t[0] === '(' ? product(t.slice(1, -1)) : term(t);
      if (!r) return null;
      dim = mulD(dim, r[0], sign); fac *= Math.pow(r[1], sign); any = true;
    }
    return any && last === s.length ? [dim, fac] : null;
  };
  const unitCache = {};
  window.flUnit = (u) => {
    const key = String(u === undefined || u === null ? '' : u);
    if (has(unitCache, key)) return unitCache[key];
    let t = key.replace(/[\u00a0\u2009\u202f]/g, ' ').replace(/Ω/g, 'Ω').replace(/\.$/, '').trim(), out = null;
    t = t.replace(/^ohm$/i, 'Ω').replace(/(?<![a-zA-Z])ohm(?![a-zA-Z])/gi, 'Ω');
    if (t === '°C' || t === '℃') out = { kind: 'offset', dim: D({ K: 1 }), f: 1 };
    else if (t) {
      const m = t.match(/^(?:·\s*)?10\s*([⁻⁺]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|\^\s*[+\-−]?\d+)\s*(.*)$/);
      let kind = 'si', rest = t, f10 = 1;
      if (m) {
        const e = m[1].replace('^', '').replace(/\s/g, '').replace('−', '-');
        kind = 'power10'; rest = m[2]; f10 = Math.pow(10, parseInt([...e].map((c) => (SUPERS.includes(c) ? PLAIN[SUPERS.indexOf(c)] : c)).join(''), 10));
      }
      const r = rest.trim() ? product(rest) : [NONE, 1];
      if (r) out = { kind, dim: r[0], f: r[1] * f10, f10 };
    }
    unitCache[key] = out;
    return out;
  };

  // The answer check of a typed number, one rule for the lesson page and the grading page (work queue 17e): the text as typed ->
  // null when it is not one number, else { value, state: 'ok' | 'close' | 'no', mistake } (mistake only for 'no', as flMistake).
  // Accepted: within 2 % of the model answer or half a unit in its shown last significant digit (step is one unit), whichever is larger,
  // or the task's own wider tolerance (an exact task: only the answer itself); 2-5 % away is 'close' (Lähellä), not a rejection (teacher 2026-11-03, 2026-11-10).
  // `exact` (a task's "exact": true, teacher 2026-11-27, work queue 29.1): a count or an index that is only right when it is the
  // number itself (a mass number, an atomic number, a number of neutrons, the order of a maximum): only the answer is accepted,
  // no 2 % band, no half unit, no "Lähellä"; a wrong value gets the task's own feedback (data-mistakes) or the general rules.
  const judgeNumber = (v, ans, t, unit, st, exact) => {
    if (exact) return Math.abs(v - ans) <= 1e-9 * (ans === 0 ? 1 : Math.abs(ans)) ? { value: v, state: 'ok', mistake: null } : { value: v, state: 'no', mistake: window.flMistake(v, ans, 0, unit, 0) };
    const a = Math.abs(ans), round = st / 2;
    const accept = ans === 0 ? Math.max(t, round) : Math.max(0.02 * a, t * a, round);
    const near = ans === 0 ? 2.5 * accept : Math.max(0.05 * a, 1.25 * accept);
    const diff = Math.abs(v - ans);
    if (diff <= accept * (1 + 1e-9)) return { value: v, state: 'ok', mistake: null };
    if (diff <= near * (1 + 1e-9)) return { value: v, state: 'close', mistake: null };
    return { value: v, state: 'no', mistake: window.flMistake(v, ans, t, unit, st) };
  };
  // The unit after the number (work queue 88.1b, B 416). A bare number is judged as before. A unit written after the number is read by
  // flUnit and compared with the task's own `unit`:
  //   the same quantity in the same or another prefix or unit (m/s, km/h, 2250 cm for 22,5 m): the value is converted to the task's unit
  //   and judged as above (state ok, close or no, the value returned is the converted one);
  //   the same quantity, the number only right in the wrong unit (22,5 km): state 'no', mistake 'unit';
  //   another quantity (22,5 kg for a length): state 'no', mistake 'dim' (the value is not judged);
  //   Celsius against kelvin: state 'no', mistake 'kelvin';
  //   a unit the table does not read (22,5 banaania): state 'hint', unit 'unknown': no attempt, the caller says how to write a unit.
  // Safety valve: a task whose own unit the table does not read (a count, a currency, a decibel) or starts with a power of ten, has no unit or is
  // an empty string is judged as before, whatever is written after the number; a wrong rejection is worse than a missed wrong unit.
  // A task whose unit starts with a power of ten (answer 6,72, unit 10⁻¹¹ N·m²/kg²): the coefficient alone is judged as before. When the
  // student wrote a power of ten too (6,72 · 10⁻¹¹, 6,72e-11 N·m²/kg²), the whole quantity is compared: the value is converted to the task's
  // unit. Only with no unit or a unit of the same quantity after it, so 6,72 · 10⁻¹¹ kg is not accepted.
  const wholeValue = (r, typed, tu) => {
    const pu = typed ? window.flUnit(typed) : null;
    if (!r.pow || (typed && (!pu || pu.kind !== 'si' || pu.dim.some((x, i) => x !== tu.dim[i])))) return null;
    return r.v * (pu ? pu.f : tu.f / tu.f10) / tu.f;
  };
  window.flJudge = (text, answer, tol, unit, step, exact) => {
    const own = window.flUnit(unit), p10 = Boolean(own) && own.kind === 'power10', cut = p10 ? cutUnit(text, unit) : text, r = read(cut, p10), ans = Number(answer), t = Number(tol), st = Number(step) || 0;
    if (!r || !Number.isFinite(r.v) || !Number.isFinite(ans)) return null;
    const typed = r.rest.replace(/\.$/, '').trim();
    const tu = typed ? window.flUnit(unit) : null;
    if (p10) {
      const j = r.sup ? null : judgeNumber(r.v, ans, t, unit, st, exact);   // r.sup: a form that was not read before, never taken as the coefficient alone
      const whole = cut === text && (!j || j.state === 'no') ? wholeValue(r, typed, own) : null;   // cut: the task's own power is already taken off
      return whole === null ? j : judgeNumber(whole, ans, t, unit, st, exact);
    }
    if (!typed || !tu || !String(unit || '').trim()) return judgeNumber(r.v, ans, t, unit, st, exact);
    const pu = tu.kind === 'offset' && /^[º°o]?\s*C$/.test(typed) ? tu : window.flUnit(typed);   // 27 C and 27 oC for 27 °C: the usual way to write it
    if (!pu || pu.kind === 'power10') return { value: r.v, state: 'hint', mistake: null, unit: 'unknown' };
    if (pu.dim.some((x, i) => x !== tu.dim[i])) return { value: r.v, state: 'no', mistake: 'dim' };
    if ((pu.kind === 'offset') !== (tu.kind === 'offset')) return { value: r.v, state: 'no', mistake: 'kelvin' };   // °C against K: the scales differ by 273,15
    const factor = pu.f / tu.f;
    if (Math.abs(factor - 1) <= 1e-9) return judgeNumber(r.v, ans, t, unit, st, exact);
    const j = judgeNumber(r.v * factor, ans, t, unit, st, exact);
    if (j.state === 'no' && judgeNumber(r.v, ans, t, unit, st, exact).state !== 'no') return { value: j.value, state: 'no', mistake: 'unit' };   // the number alone was right: the unit is the mistake
    return j;
  };
})();
