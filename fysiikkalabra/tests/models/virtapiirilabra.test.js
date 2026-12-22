// Physics tests of the Virtapiirilabra circuit model (templates/virtapiirilabra/model.js), run by scripts/test_models.py
// with node. Hand-solved circuits for every component and setting the lab offers (ideal and real batteries, lamps and
// meters, switches, short circuits), and Kirchhoff's laws and the energy balance on random circuits.
const M = require('../../templates/virtapiirilabra/model.js');
const { check, near, done } = require('./_assert.js');
const rel = (name, got, want, tol = 1e-9) => check(`${name}: got ${got}, expected ${want}`, Math.abs(got - want) <= tol * Math.max(Math.abs(want), 1e-12));
let uid = 0;
const mk = (type, a, b, p = {}) => ({ id: `${type}${++uid}`, type, a, b, ...p });
const wire = (a, b, len = 1) => mk('wire', a, b, { len });
const bat = (plus, minus, E, Rs = 0) => mk('battery', plus, minus, { E, Rs });
const res = (a, b, R) => mk('resistor', a, b, { R });
const lamp = (a, b, R, Un = 6, real = false) => mk('lamp', a, b, { R, Un, real });
const sw = (a, b, closed) => mk('switch', a, b, { closed });
const am = (a, b, R = 0.01) => mk('ammeter', a, b, { R });
const vm = (a, b, R = 1e7) => mk('voltmeter', a, b, { R });

// 1. series: 6 V, 10 Ω and 20 Ω
{
  const B = bat('p', 'm', 6), R1 = res('p', 'x', 10), R2 = res('x', 'y', 20), W = wire('y', 'm'), s = M.solve([B, R1, R2, W]);
  rel('series I', s.els[R1.id].I, 0.2); rel('series I in R2', s.els[R2.id].I, 0.2); rel('series wire I', s.els[W.id].I, 0.2);
  rel('series U1', s.els[R1.id].U, 2); rel('series U2', s.els[R2.id].U, 4);
  rel('series battery U', s.els[B.id].U, 6); rel('series battery Iout', s.els[B.id].Iout, 0.2);
  rel('series P1', s.els[R1.id].P, 0.4);
  check('series: ok, nothing shorted', s.ok && !s.shorted.length);
}
// 2. parallel: 6 V over 10 Ω and 20 Ω, the wires of the branches carry the branch currents
{
  const B = bat('p', 'm', 6), W1 = wire('p', 'a'), W2 = wire('a', 'b'), R1 = res('a', 'c', 10), R2 = res('b', 'd', 20), W3 = wire('d', 'c'), W4 = wire('c', 'm');
  const s = M.solve([B, W1, W2, R1, R2, W3, W4]);
  rel('parallel I1', s.els[R1.id].I, 0.6); rel('parallel I2', s.els[R2.id].I, 0.3);
  rel('parallel total in the feeding wire', s.els[W1.id].I, 0.9); rel('parallel branch wire', s.els[W2.id].I, 0.3);
  rel('parallel return wire', s.els[W4.id].I, 0.9); rel('parallel battery', s.els[B.id].Iout, 0.9);
}
// 3. internal resistance: U = E - Rs I for every setting of the sliders
for (const E of [1.5, 6, 24]) for (const Rs of [0.1, 0.5, 2, 10]) for (const R of [1, 10, 1000]) {
  const B = bat('p', 'm', E, Rs), R1 = res('p', 'm', R), s = M.solve([B, R1]), I = E / (R + Rs);
  rel(`E=${E} Rs=${Rs} R=${R}: I`, s.els[R1.id].I, I); rel(`E=${E} Rs=${Rs} R=${R}: terminal voltage`, s.els[B.id].U, E - Rs * I);
  check(`E=${E} Rs=${Rs} R=${R}: not called a short circuit`, !s.els[B.id].short);
}
{ // a heavy load is not a short circuit
  const B = bat('p', 'm', 24), R = res('p', 'm', 1), s = M.solve([B, R]); check('ideal 24 V over 1 Ω: not called a short circuit', !s.els[B.id].short);
  const a = bat('p', 'x', 1.5, 1), b = bat('x', 'm', 24), L = res('p', 'm', 10), t = M.solve([a, b, L]); check('a weak battery in series with a strong one: not called a short circuit', !t.els[a.id].short);
}
// 4. a battery with internal resistance short-circuited by a wire: I = E/Rs, U = 0
{
  const B = bat('p', 'm', 6, 0.5), W = wire('p', 'm'), s = M.solve([B, W]);
  rel('short: Iout = E/Rs', s.els[B.id].Iout, 12); rel('short: the wire carries it', s.els[W.id].I, 12);
  near('short: terminal voltage 0', s.els[B.id].U, 0, 1e-12); check('short: flagged', s.els[B.id].short && s.ok && s.shorted[0] === B.id);
}
// 5. an ideal battery short-circuited by a wire: no solution, reported
{
  const B = bat('p', 'm', 6), W = wire('p', 'x'), W2 = wire('x', 'm'), R1 = res('p', 'm', 10), s = M.solve([B, W, W2, R1]);
  check('ideal short: not ok', !s.ok && s.els[B.id].short && s.els[B.id].bad && Number.isNaN(s.els[B.id].I) && s.els[R1.id].bad);
  // another, separate circuit on the same board is still solved
  const B2 = bat('q', 'n', 3), R2 = res('q', 'n', 6), t = M.solve([B, W, W2, B2, R2]);
  check('ideal short: the other island is solved', !t.ok && !t.els[R2.id].bad); rel('ideal short: other island I', t.els[R2.id].I, 0.5);
}
// 6. the ammeter: in series it reads the current and lowers it a little; across an ideal battery it is a short circuit
for (const RA of [0.001, 0.01, 0.1, 1]) {
  const B = bat('p', 'm', 6), A = am('p', 'x', RA), R1 = res('x', 'm', 10), s = M.solve([B, A, R1]);
  rel(`ammeter ${RA} Ω in series`, s.els[A.id].reading, 6 / (10 + RA)); rel(`ammeter ${RA} Ω: its own voltage`, s.els[A.id].U, RA * 6 / (10 + RA), 1e-7);
  const A2 = am('m', 'x', RA), R1b = res('p', 'x', 10), u = M.solve([B, R1b, A2]);   // the meter turned round
  rel(`ammeter ${RA} Ω turned round reads negative`, u.els[A2.id].reading, -6 / (10 + RA));
  const A3 = am('p', 'm', RA), v = M.solve([B, A3]);
  rel(`ammeter ${RA} Ω across an ideal battery`, v.els[A3.id].reading, 6 / RA); check(`ammeter ${RA} Ω across the battery: short flagged ${RA < 0.2}`, v.els[B.id].short === (RA < 0.2));
  const B2 = bat('p', 'm', 6, 0.5), w = M.solve([B2, A3]);
  rel(`ammeter ${RA} Ω across a real battery`, w.els[A3.id].reading, 6 / (0.5 + RA)); check(`ammeter ${RA} Ω across a real battery: short ${RA <= 0.01}`, w.els[B2.id].short === (6 / (0.5 + RA) >= 0.95 * 12));
}
// 7. the voltmeter: across a component it reads its voltage; in series it stops the current and reads the battery
for (const RV of [1e4, 1e5, 1e6, 1e7]) {
  const B = bat('p', 'm', 6), R1 = res('p', 'x', 10), R2 = res('x', 'm', 20), Vm = vm('x', 'm', RV), s = M.solve([B, R1, R2, Vm]);
  const Rp = 20 * RV / (20 + RV), U = 6 * Rp / (10 + Rp);
  rel(`voltmeter ${RV} Ω across 20 Ω`, s.els[Vm.id].reading, U); rel(`voltmeter ${RV} Ω: its own current`, s.els[Vm.id].I, U / RV);
  const V2 = vm('p', 'x', RV), L = lamp('x', 'm', 12), t = M.solve([B, V2, L]);
  rel(`voltmeter ${RV} Ω in series reads nearly E`, t.els[V2.id].reading, 6 * RV / (RV + 12)); rel(`voltmeter ${RV} Ω in series: lamp current`, t.els[L.id].I, 6 / (RV + 12));
  check(`voltmeter ${RV} Ω in series: the lamp is dark`, t.els[L.id].bright < 1e-4);
  const V3 = vm('m', 'p', RV), u = M.solve([B, V3]);
  rel(`voltmeter ${RV} Ω turned round across the battery`, u.els[V3.id].reading, -6);
}
// 8. a voltmeter of 10 kΩ loads a divider of two 1 kΩ resistors; an ammeter of 0,001 Ω in the same circuit
{
  const B = bat('p', 'm', 12), A = am('p', 'a', 0.001), R1 = res('a', 'x', 1000), R2 = res('x', 'm', 1000), Vm = vm('x', 'm', 1e4), s = M.solve([B, A, R1, R2, Vm]);
  const Rp = 1000 * 1e4 / 1.1e4, I = 12 / (0.001 + 1000 + Rp);
  rel('loaded divider: voltmeter', s.els[Vm.id].reading, I * Rp); rel('loaded divider: ammeter', s.els[A.id].reading, I);
  const Vb = vm('x', 'm', 1e7), t = M.solve([B, A, R1, R2, Vb]);
  rel('divider with a 10 MΩ voltmeter reads nearly 6 V', t.els[Vb.id].reading, 6, 1e-4);
}
// 9. the switch
{
  const B = bat('p', 'm', 6), S = sw('p', 'x', false), L = lamp('x', 'm', 12), Vm = vm('p', 'x'), s = M.solve([B, S, L, Vm]);
  rel('open switch: lamp current (only the voltmeter\'s)', s.els[L.id].I, 6 / (1e7 + 12)); rel('open switch: voltmeter across it reads nearly E', s.els[Vm.id].reading, 6, 1e-5);
  check('open switch: no current through it', s.els[S.id].I === 0);
  const S2 = sw('p', 'x', true), t = M.solve([B, S2, L, Vm]);
  rel('closed switch: lamp current', t.els[L.id].I, 0.5); rel('closed switch: switch current', t.els[S2.id].I, 0.5 + 0); near('closed switch: voltmeter 0', t.els[Vm.id].reading, 0, 1e-12);
  rel('closed switch: lamp at its nominal voltage is at full brightness', t.els[L.id].bright, 1);
  const u = M.solve([B, sw('p', 'x', false), L]);
  check('open switch without a meter: everything is 0', u.els[L.id].I === 0 && u.els[B.id].Iout === 0 && u.ok);
}
// 10. the real lamp: R(U) = Rk + (R - Rk)(|U|/Un)^0,6
{
  const Rof = (R, Un, U) => R / 12 + (R - R / 12) * Math.pow(Math.abs(U) / Un, 0.6);
  for (const R of [1, 12, 100]) for (const Un of [1.5, 6, 24]) {
    const L = lamp('p', 'm', R, Un, true), s = M.solve([bat('p', 'm', Un), L]);
    rel(`real lamp R=${R} Un=${Un} at its nominal voltage: R`, s.els[L.id].R, R); rel(`real lamp R=${R} Un=${Un} at nominal: I`, s.els[L.id].I, Un / R);
    rel(`real lamp R=${R} Un=${Un} at nominal: brightness 1`, s.els[L.id].bright, 1);
    const t = M.solve([bat('p', 'm', Un / 2), L]);
    rel(`real lamp R=${R} Un=${Un} at half voltage: R`, t.els[L.id].R, Rof(R, Un, Un / 2)); check(`real lamp R=${R} Un=${Un}: colder filament, smaller R`, t.els[L.id].R < R);
    // two equal real lamps in series on the nominal voltage: each gets half
    const L1 = lamp('p', 'x', R, Un, true), L2 = lamp('x', 'm', R, Un, true), u = M.solve([bat('p', 'm', Un), L1, L2]);
    rel(`two real lamps R=${R} Un=${Un} in series: U`, u.els[L1.id].U, Un / 2); rel(`two real lamps R=${R} Un=${Un} in series: I`, u.els[L1.id].I, (Un / 2) / Rof(R, Un, Un / 2));
    check(`two real lamps in series carry more than half the current of one (R=${R}, Un=${Un})`, u.els[L1.id].I > 0.5 * Un / R);
    // a real lamp in series with a resistor and a battery with internal resistance, against a bisection of the same equation
    for (const Rser of [1, 10, 200]) for (const E of [1.5, 6, 24]) for (const dir of [1, -1]) {
      const B = dir > 0 ? bat('p', 'm', E, 0.5) : bat('m', 'p', E, 0.5), LL = lamp('p', 'x', R, Un, true), RR = res('x', 'm', Rser), v = M.solve([B, LL, RR]);
      let lo = 0, hi = E;
      for (let i = 0; i < 200; i++) { const U = (lo + hi) / 2; if (U / Rof(R, Un, U) * (Rser + 0.5) + U > E) hi = U; else lo = U; }
      rel(`real lamp R=${R} Un=${Un} with ${Rser} Ω on ${dir * E} V: U`, v.els[LL.id].U, dir * lo, 1e-9);
      rel(`real lamp R=${R} Un=${Un} with ${Rser} Ω on ${dir * E} V: I`, v.els[LL.id].I, dir * lo / Rof(R, Un, lo), 1e-9);
    }
  }
  // the model's own curve: odd, rising, R grows with |U|
  const L = { R: 12, Un: 6, real: true };
  for (let U = 0.25; U <= 12; U += 0.25) {
    check(`lamp curve rises at ${U} V`, M.lampI(L, U + 0.01) > M.lampI(L, U) && M.lampG(L, U) > 0);
    rel(`lamp curve is odd at ${U} V`, M.lampI(L, -U), -M.lampI(L, U));
    rel(`lampG is the slope at ${U} V`, M.lampG(L, U), (M.lampI(L, U + 1e-6) - M.lampI(L, U - 1e-6)) / 2e-6, 1e-6);
  }
  rel('cold filament: R/12', M.lampR(L, 0), 1);
  // an ideal lamp keeps its resistance
  const Li = lamp('p', 'm', 12, 6, false), s = M.solve([bat('p', 'm', 3), Li]);
  rel('ideal lamp at half voltage keeps R', s.els[Li.id].R, 12); rel('ideal lamp at half voltage: a quarter of the power', s.els[Li.id].bright, 0.25);
}
// 11. an unbalanced Wheatstone bridge (not a series-parallel circuit): 10 V, arms 10/20 and 30/40, bridge 50 Ω
{
  const B = bat('p', 'm', 10), R1 = res('p', 'a', 10), R2 = res('a', 'm', 20), R3 = res('p', 'b', 30), R4 = res('b', 'm', 40), R5 = res('a', 'b', 50), s = M.solve([B, R1, R2, R3, R4, R5]);
  // node equations: (Va-10)/10 + Va/20 + (Va-Vb)/50 = 0, (Vb-10)/30 + Vb/40 + (Vb-Va)/50 = 0
  const a11 = 1 / 10 + 1 / 20 + 1 / 50, a12 = -1 / 50, a22 = 1 / 30 + 1 / 40 + 1 / 50, b1 = 1, b2 = 1 / 3, det = a11 * a22 - a12 * a12;
  const Va = (b1 * a22 - a12 * b2) / det, Vb = (a11 * b2 - a12 * b1) / det;
  rel('bridge Va', s.V.a - s.V.m, Va); rel('bridge Vb', s.V.b - s.V.m, Vb); rel('bridge current', s.els[R5.id].I, (Va - Vb) / 50);
  rel('bridge battery current', s.els[B.id].Iout, (10 - Va) / 10 + (10 - Vb) / 30);
  const t = M.solve([B, R1, R2, res('p', 'b', 20), R4, R5]);   // balanced: 10/20 = 20/40
  near('balanced bridge: no bridge current', t.els[R5.id].I, 0, 1e-12);
}
// 12. batteries together
{
  const L = res('p', 'm', 10);
  const s = M.solve([bat('p', 'x', 6), bat('x', 'm', 6), L]); rel('two ideal batteries in series', s.els[L.id].I, 1.2);
  const t = M.solve([bat('p', 'x', 6), bat('m', 'x', 4.5), L]); rel('two ideal batteries against each other', t.els[L.id].I, 0.15);
  const B1 = bat('p', 'm', 6), B2 = bat('p', 'm', 6), u = M.solve([B1, B2, L]);
  rel('identical ideal batteries in parallel: load current', u.els[L.id].I, 0.6); rel('identical ideal batteries in parallel share equally', u.els[B1.id].Iout, 0.3); rel('… the other one too', u.els[B2.id].Iout, 0.3);
  const v = M.solve([bat('p', 'm', 6), bat('p', 'm', 4.5), L]); check('different ideal batteries in parallel: no solution, both flagged', !v.ok && v.shorted.length === 2);
  const w = M.solve([bat('p', 'm', 6), bat('m', 'p', 6), L]); check('an ideal battery turned against another in parallel: no solution', !w.ok);
  // two real batteries in parallel (Millman): U = (E1/R1 + E2/R2)/(1/R1 + 1/R2 + 1/R)
  const C1 = bat('p', 'm', 6, 0.5), C2 = bat('p', 'm', 4.5, 1), y = M.solve([C1, C2, L]), U = (6 / 0.5 + 4.5 / 1) / (1 / 0.5 + 1 / 1 + 1 / 10);
  rel('real batteries in parallel: U', y.els[L.id].U, U); rel('real batteries in parallel: I1', y.els[C1.id].Iout, (6 - U) / 0.5); rel('real batteries in parallel: I2 (negative: it is being charged)', y.els[C2.id].Iout, (4.5 - U) / 1);
  check('the weaker battery is charged', y.els[C2.id].Iout < 0);
  // an ideal and a real battery in parallel: the ideal one fixes the voltage
  const D1 = bat('p', 'm', 6), D2 = bat('p', 'm', 4.5, 1), z = M.solve([D1, D2, L]);
  rel('ideal + real battery in parallel: U', z.els[L.id].U, 6); rel('ideal + real: real battery current', z.els[D2.id].Iout, -1.5); rel('ideal + real: ideal battery current', z.els[D1.id].Iout, 0.6 + 1.5);
}
// 13. wires in parallel share a current in inverse proportion to their lengths; a wire across a lamp takes all of it
{
  const B = bat('p', 'm', 6), R1 = res('p', 'a', 10), W1 = wire('a', 'm', 1), W2a = wire('a', 'c', 1), W2b = wire('c', 'd', 1), W2c = wire('d', 'm', 1), s = M.solve([B, R1, W1, W2a, W2b, W2c]);
  rel('parallel wires: the short one takes 3/4', s.els[W1.id].I, 0.45); rel('parallel wires: the long one takes 1/4', s.els[W2b.id].I, 0.15);
  const L = lamp('a', 'm', 12), t = M.solve([B, R1, L, W1]);
  check('a wire across a lamp: the lamp is dark', t.els[L.id].I === 0 && t.els[L.id].bright === 0); rel('a wire across a lamp: the wire carries the current', t.els[W1.id].I, 0.6);
}
// 14. loose parts: nothing flows, nothing is NaN
{
  const R1 = res('a', 'b', 10), W = wire('b', 'c'), L = lamp('x', 'y', 12, 6, true), B = bat('q', 'r', 6), s = M.solve([R1, W, L, B]);
  check('loose parts: all currents 0', s.ok && [R1, W, L, B].every((e) => s.els[e.id].I === 0)); rel('loose battery: terminal voltage E', s.els[B.id].U, 6);
  check('empty board', M.solve([]).ok);
}
// 15. random circuits on a small grid: Kirchhoff's current law at every node, every element's own law, the energy balance
{
  let seed = 12345; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  const pick = (a) => a[Math.floor(rnd() * a.length)];
  let solved = 0, bad = 0;
  for (let trial = 0; trial < 400; trial++) {
    const NX = 4, NY = 3, els = [], edges = [];
    for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) { if (x + 1 < NX) edges.push([`${x},${y}`, `${x + 1},${y}`]); if (y + 1 < NY) edges.push([`${x},${y}`, `${x},${y + 1}`]); }
    for (const [p, q] of edges) {
      const r = rnd(), [a, b] = rnd() < 0.5 ? [p, q] : [q, p];
      if (r < 0.25) continue;
      else if (r < 0.55) els.push(wire(a, b));
      else if (r < 0.67) els.push(res(a, b, pick([1, 10, 47, 1000])));
      else if (r < 0.77) els.push(lamp(a, b, pick([1, 12, 100]), pick([1.5, 6, 24]), rnd() < 0.6));
      else if (r < 0.87) els.push(bat(a, b, pick([1.5, 6, 24]), trial % 3 === 0 ? 0 : pick([0, 0.1, 0.5, 10])));
      else if (r < 0.91) els.push(sw(a, b, rnd() < 0.6));
      else if (r < 0.96) els.push(am(a, b, pick([0.001, 0.01, 1])));
      else els.push(vm(a, b, pick([1e4, 1e7])));
    }
    const s = M.solve(els), net = {}; let Pin = 0, Pout = 0, scale = 1e-9, worstLaw = 0, Pmax = 0;
    if (!s.ok) bad++;
    for (const e of els) {
      const r = s.els[e.id]; if (!r || r.bad) { check(`trial ${trial} ${e.id}: a short-circuited island gives no numbers`, r && Number.isNaN(r.U)); continue; }
      solved++;
      check(`trial ${trial} ${e.id}: finite`, Number.isFinite(r.I) && Number.isFinite(r.U));
      net[e.a] = (net[e.a] || 0) - r.I; net[e.b] = (net[e.b] || 0) + r.I; scale = Math.max(scale, Math.abs(r.I));
      let law = 0;                                   // the element's own equation, relative
      if (e.type === 'wire' || (e.type === 'switch' && e.closed)) law = Math.abs(r.U);
      else if (e.type === 'switch') law = Math.abs(r.I);
      else if (e.type === 'battery') law = Math.abs(r.U - (e.E + e.Rs * r.I)) / e.E;
      else if (e.type === 'lamp') law = Math.abs(r.U - M.lampR(e, r.U) * r.I) / Math.max(1e-9, Math.abs(r.U));
      else law = Math.abs(r.U - e.R * r.I) / Math.max(1e-9, Math.abs(r.U), Math.abs(e.R * r.I));
      worstLaw = Math.max(worstLaw, law);
      if (e.type === 'battery') Pin += -r.U * r.I; else Pout += r.U * r.I;
      Pmax = Math.max(Pmax, Math.abs(r.U * r.I));
    }
    check(`trial ${trial}: every element obeys its own law (${worstLaw})`, worstLaw < 1e-6);
    const worst = Math.max(0, ...Object.values(net).filter(Number.isFinite).map(Math.abs));
    // rounding: the potentials are right to about 1e-16 of their size, so a current is right to about 1e-12 of the largest one
    // in the circuit (and to 1e-11 A beside an ammeter of 0,001 Ω at 24 V)
    check(`trial ${trial}: Kirchhoff's current law at every node (${worst} of ${scale})`, worst <= 1e-9 * scale + 1e-10);
    // energy: what the batteries' terminals deliver is what the other elements take
    check(`trial ${trial}: energy balance (${Pin} vs ${Pout})`, Math.abs(Pin - Pout) <= 1e-9 * Pmax + 1e-8);
  }
  check(`random circuits: most are solved (${solved} element solutions, ${bad} boards with a short-circuited ideal battery)`, solved > 2000 && bad < 300);
}
done();
