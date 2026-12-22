// Virtapiirilabra: the physics of the free DC circuit builder, free of any drawing so that a test can run it in Node
// (tests/models/virtapiirilabra.test.js, scripts/test_models.py). It lives in docs/virtapiirilabra/ until the lab gets its
// place on the site (work queue 72.2); then it moves to the simulation folders with the rest of the lab. A circuit is a list of two-terminal elements between
// named nodes; solve() returns the steady state: every element's current and voltage and every node's potential.
//
// Elements (a and b are node names; U = V_a - V_b, I = the current through the element from a to b):
//   wire       {len}              no resistance (len only weights how parallel wires share a current)
//   switch     {closed}           closed: a wire; open: nothing
//   resistor   {R}                U = R I
//   lamp       {R, Un, real}      ideal: a resistor R. real: the filament warms up, R(U) = R_k + (R - R_k)(|U|/U_n)^0,6
//                                 with R_k = R/12, so that R(U_n) = R (the same lamp model as the chapter
//                                 "Resistanssi ja Ohmin laki")
//   battery    {E, Rs}            a is the plus terminal: U = E - Rs I_out, where I_out = -I is the current the battery
//                                 drives out of its plus terminal (napajännite U = E - R_s I)
//   ammeter    {R}                a resistor with a small resistance; its reading is I (positive into terminal a)
//   voltmeter  {R}                a resistor with a large resistance; its reading is U (positive when a is higher)
//
// Method. Elements without resistance (wires, closed switches, a battery with Rs = 0) fix the potential difference of
// their ends, so they tie nodes into rigid groups: inside a group every potential is known up to one unknown (a
// union-find with potential offsets). A cycle of such elements whose source voltages do not sum to zero has no
// solution: an ideal battery is short-circuited, and the island is reported as `bad`. The unknowns that remain are one
// potential per group, solved from Kirchhoff's current law with the conductances between the groups (a real lamp by
// Newton's iteration). The currents of the resistance-free elements then follow from Kirchhoff's current law inside
// each group; where they are not unique (two wires in parallel) the split is the limit of small resistances in the
// ratio of the weights, so parallel wires share a current in inverse proportion to their lengths and identical
// ideal batteries in parallel share it equally. No small "numerical" resistance is ever added, so a voltmeter of
// 10 MΩ and an ammeter of 0,001 Ω are solved in the same circuit without losing accuracy.
(function (root) {
  const LAMP_COLD = 1 / 12, LAMP_EXP = 0.6;   // the cold filament's share of the nominal resistance; the exponent
  const BATTERY_WEIGHT = 1000;                // an ideal battery against a unit length of wire when a current must be shared
  const SHORT_U = 0.05, SHORT_OHMS = 0.2;     // a battery is called short-circuited when its terminal voltage is at most 5 % of E; an ideal one (U is always E) when what it drives is under 0,2 Ω

  const lampR = (el, U) => {
    if (!el.real) return el.R;
    const Rk = el.R * LAMP_COLD;
    return Rk + (el.R - Rk) * Math.pow(Math.abs(U) / el.Un, LAMP_EXP);
  };
  const lampI = (el, U) => U / lampR(el, U);
  const lampG = (el, U) => {                  // dI/dU, positive for every U: the lamp's curve rises monotonically
    if (!el.real) return 1 / el.R;
    const Rk = el.R * LAMP_COLD, c = (el.R - Rk) * Math.pow(Math.abs(U) / el.Un, LAMP_EXP), R = Rk + c;
    return (Rk + (1 - LAMP_EXP) * c) / (R * R);
  };

  // how the element enters the equations: open, rigid (V_a - V_b = E), a conductance G with a source current J
  // (I = G U + J), or a real lamp
  function kind(el) {
    switch (el.type) {
      case 'wire': return { k: 'rigid', E: 0, w: el.len > 0 ? el.len : 1 };
      case 'switch': return el.closed ? { k: 'rigid', E: 0, w: 1 } : { k: 'open' };
      case 'battery': return el.Rs > 0 ? { k: 'cond', G: 1 / el.Rs, J: -el.E / el.Rs } : { k: 'rigid', E: el.E, w: BATTERY_WEIGHT };
      case 'lamp': return el.R > 0 ? (el.real ? { k: 'lamp' } : { k: 'cond', G: 1 / el.R, J: 0 }) : { k: 'rigid', E: 0, w: 1 };
      case 'resistor': case 'ammeter': case 'voltmeter':
        return el.R > 0 ? { k: 'cond', G: 1 / el.R, J: 0 } : { k: 'rigid', E: 0, w: 1 };
      default: return { k: 'open' };
    }
  }

  // Gaussian elimination with partial pivoting; A is n×n (rows of arrays), b has n entries. null when singular.
  function linsolve(A, b) {
    const n = b.length;
    for (let c = 0; c < n; c++) {
      let p = c;
      for (let r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      if (!(Math.abs(A[p][c]) > 1e-300)) return null;
      if (p !== c) { [A[p], A[c]] = [A[c], A[p]]; [b[p], b[c]] = [b[c], b[p]]; }
      for (let r = c + 1; r < n; r++) {
        const f = A[r][c] / A[c][c];
        if (f === 0) continue;
        for (let k = c; k < n; k++) A[r][k] -= f * A[c][k];
        b[r] -= f * b[c];
      }
    }
    const x = new Array(n);
    for (let r = n - 1; r >= 0; r--) {
      let s = b[r];
      for (let k = r + 1; k < n; k++) s -= A[r][k] * x[k];
      x[r] = s / A[r][r];
    }
    return x;
  }

  function solve(elements) {
    // nodes
    const idx = new Map(), names = [];
    const node = (name) => { if (!idx.has(name)) { idx.set(name, names.length); names.push(name); } return idx.get(name); };
    const els = elements.map((el) => ({ el, a: node(el.a), b: node(el.b), ...kind(el) })).filter((e) => e.a !== e.b);
    const N = names.length;

    // rigid groups: parent[n] and off[n] = V_n - V_parent
    const parent = Array.from({ length: N }, (_, i) => i), off = new Array(N).fill(0), conflict = new Set();
    const find = (n) => {                      // returns the root; afterwards off[n] = V_n - V_root
      if (parent[n] === n) return n;
      const p = parent[n], r = find(p);
      off[n] += off[p]; parent[n] = r;
      return r;
    };
    for (const e of els) {
      if (e.k !== 'rigid') continue;
      const ra = find(e.a), rb = find(e.b), pa = off[e.a], pb = off[e.b];
      if (ra === rb) { if (Math.abs(pa - pb - e.E) > 1e-9 * Math.max(1, Math.abs(e.E))) conflict.add(ra); continue; }
      parent[rb] = ra; off[rb] = pa - pb - e.E;   // V_a - V_b = E
      if (conflict.has(rb)) { conflict.delete(rb); conflict.add(ra); }
    }
    const group = new Array(N), pot = new Array(N);
    for (let n = 0; n < N; n++) { group[n] = find(n); pot[n] = off[n]; }
    const badGroup = new Set([...conflict].map((r) => find(r)));

    // islands: groups joined by conducting elements
    const gAdj = new Map();
    const link = (p, q) => { if (!gAdj.has(p)) gAdj.set(p, []); gAdj.get(p).push(q); };
    for (let n = 0; n < N; n++) if (!gAdj.has(group[n])) gAdj.set(group[n], []);
    for (const e of els) if (e.k === 'cond' || e.k === 'lamp') { link(group[e.a], group[e.b]); link(group[e.b], group[e.a]); }
    const island = new Map(); const islands = [];
    for (const g of gAdj.keys()) {
      if (island.has(g)) continue;
      const list = [g]; island.set(g, islands.length);
      for (let i = 0; i < list.length; i++) for (const h of gAdj.get(list[i])) if (!island.has(h)) { island.set(h, islands.length); list.push(h); }
      islands.push({ groups: list, bad: list.some((h) => badGroup.has(h)), els: [] });
    }
    for (const e of els) if (e.k !== 'open') islands[island.get(group[e.a])].els.push(e);

    const V = new Array(N).fill(0), out = {}; let iterations = 0;
    for (const e of els) if (e.k === 'open') { e.I = 0; }

    for (const isl of islands) {
      if (isl.bad) { for (const e of isl.els) { e.I = NaN; e.bad = true; } for (const g of isl.groups) for (let n = 0; n < N; n++) if (group[n] === g) V[n] = NaN; continue; }
      // one unknown per group, the first group of the island is the reference (0 V)
      const gi = new Map(isl.groups.map((g, i) => [g, i - 1])), m = isl.groups.length - 1;
      const flow = isl.els.filter((e) => e.k === 'cond' || e.k === 'lamp'), lamps = flow.filter((e) => e.k === 'lamp');
      for (const e of lamps) e.U0 = 0;
      let x = new Array(m).fill(0), ok = true;
      for (let it = 0; it < 400; it++) {
        const A = Array.from({ length: m }, () => new Array(m).fill(0)), rhs = new Array(m).fill(0);
        for (const e of flow) {
          const p = gi.get(group[e.a]), q = gi.get(group[e.b]);
          if (p === q) continue;                                   // both ends in one group: its voltage is already known
          const G = e.k === 'lamp' ? lampG(e.el, e.U0) : e.G, J = e.k === 'lamp' ? lampI(e.el, e.U0) - G * e.U0 : e.J;
          const Jp = J + G * (pot[e.a] - pot[e.b]);                // I = G (V_p - V_q) + Jp
          if (p >= 0) { A[p][p] += G; rhs[p] -= Jp; if (q >= 0) A[p][q] -= G; }
          if (q >= 0) { A[q][q] += G; rhs[q] += Jp; if (p >= 0) A[q][p] -= G; }
        }
        const s = m ? linsolve(A, rhs) : [];
        if (!s) { ok = false; break; }
        x = s; iterations++;
        let worst = 0;
        for (const e of lamps) {
          const p = gi.get(group[e.a]), q = gi.get(group[e.b]);
          let U = (p >= 0 ? x[p] : 0) - (q >= 0 ? x[q] : 0) + pot[e.a] - pot[e.b];
          worst = Math.max(worst, Math.abs(U - e.U0) / Math.max(1, Math.abs(U)));
          if (it >= 40) U = e.U0 + 0.5 * (U - e.U0);               // damping, should a pair of lamps ever oscillate
          e.U0 = U;
        }
        if (worst < 1e-12) break;
      }
      if (!ok) { for (const e of isl.els) { e.I = NaN; e.bad = true; } continue; }
      for (const g of isl.groups) { const i = gi.get(g), Vg = i >= 0 ? x[i] : 0; for (let n = 0; n < N; n++) if (group[n] === g) V[n] = Vg + pot[n]; }
      for (const e of flow) {
        const U = V[e.a] - V[e.b];
        e.I = e.k === 'lamp' ? lampI(e.el, U) : e.G * U + e.J;
      }
      // the currents of the resistance-free elements, group by group
      for (const g of isl.groups) {
        const rig = isl.els.filter((e) => e.k === 'rigid' && group[e.a] === g);
        if (!rig.length) continue;
        const local = new Map(); const nodes = [];
        const li = (n) => { if (!local.has(n)) { local.set(n, nodes.length); nodes.push(n); } return local.get(n); };
        for (const e of rig) { li(e.a); li(e.b); }
        const k = nodes.length, inj = new Array(k).fill(0);        // the current the other elements bring into each node
        let any = false;
        for (const e of flow) {
          if (group[e.a] === g && local.has(e.a)) { inj[local.get(e.a)] -= e.I; any = any || e.I !== 0; }
          if (group[e.b] === g && local.has(e.b)) { inj[local.get(e.b)] += e.I; any = any || e.I !== 0; }
        }
        if (!any) { for (const e of rig) e.I = 0; continue; }
        const A = Array.from({ length: k - 1 }, () => new Array(k - 1).fill(0)), rhs = inj.slice(1);
        for (const e of rig) {
          const p = local.get(e.a) - 1, q = local.get(e.b) - 1, c = 1 / e.w;
          if (p >= 0) { A[p][p] += c; if (q >= 0) A[p][q] -= c; }
          if (q >= 0) { A[q][q] += c; if (p >= 0) A[q][p] -= c; }
        }
        const phi = linsolve(A, rhs);
        for (const e of rig) {
          const p = local.get(e.a) - 1, q = local.get(e.b) - 1;
          e.I = phi ? ((p >= 0 ? phi[p] : 0) - (q >= 0 ? phi[q] : 0)) / e.w : NaN;
        }
      }
    }

    const shorted = [];
    for (const e of els) {
      const el = e.el, U = e.bad ? NaN : V[e.a] - V[e.b], bad = Number.isNaN(U), I = e.I, r = { I, U, bad };   // an open switch on a short-circuited island has no voltage either
      if (el.type === 'battery') {
        r.Iout = -I;
        r.short = el.E > 0 && (bad || (el.Rs > 0 ? r.Iout > 0 && Math.abs(U) <= SHORT_U * el.E : r.Iout > el.E / SHORT_OHMS));
        if (r.short) shorted.push(el.id);
      } else if (el.type === 'lamp') {
        r.R = bad ? NaN : lampR(el, U); r.P = U * I; r.bright = r.P / (el.Un * el.Un / el.R);
      } else if (el.type === 'resistor') r.P = U * I;
      else if (el.type === 'ammeter') r.reading = I;
      else if (el.type === 'voltmeter') r.reading = U;
      out[el.id] = r;
    }
    const pots = {};
    names.forEach((name, i) => { pots[name] = V[i]; });
    return { ok: !islands.some((i) => i.bad), els: out, V: pots, shorted, iterations };
  }

  const api = { solve, lampR, lampI, lampG, LAMP_COLD, LAMP_EXP, SHORT_U, SHORT_OHMS };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.CircuitModel = api;
})(typeof window !== 'undefined' ? window : globalThis);
