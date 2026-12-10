// Physics tests of the thermal-insulation model (assets/sims/transatlantic/thermal-insulation/model.js), run by scripts/test_models.py
// with node (71.1 PR 2.5b). Every material, a spread of thicknesses and every surroundings of the sim: P = kAΔT/d; the closed-form curve
// T(t) = T_out + (T0 - T_out)e^{-t/τ} equals a numeric integration (Heun) of C dT/dt = -P; the energy that left the water equals ∫P dt;
// the stop time at 0 °C; τ proportional to d and inversely proportional to k.
const M = require('../../assets/sims/transatlantic/thermal-insulation/model.js');
const { check, near, done } = require('./_assert.js');
near('C = c m = 4190 J/(kg K) · 0,200 kg', M.C, 838, 1e-12);
for (const [mat, k] of Object.entries(M.MATERIALS)) for (const dmm of [1, 5, 10, 15]) for (const [env, Tout] of Object.entries(M.SURROUNDINGS)) {
  const d = dmm / 1000, id = `${mat} ${dmm} mm ${env}`, tau = M.tau(k, d);
  for (const T of [M.T_START, 30, 10, Tout]) near(`${id}: P = kAΔT/d at ${T} °C`, M.power(k, d, T, Tout), k * M.AREA * (T - Tout) / d, 1e-12);
  const tEnd = Math.min(4 * 3600, M.tStop(k, d, Tout));
  let T = M.T_START, Q = 0; const dt = Math.min(1, tau / 500);   // Heun's method (second order), steps well under τ
  const steps = Math.floor(tEnd / dt);
  for (let i = 0; i < steps; i++) {
    const P1 = M.power(k, d, T, Tout), T1 = T - P1 * dt / M.C, P2 = M.power(k, d, T1, Tout), P = (P1 + P2) / 2;
    T -= P * dt / M.C; Q += P * dt;
  }
  const t = steps * dt, exact = M.temp(t, k, d, Tout);
  check(`${id}: closed form equals the numeric integration (${T} vs ${exact})`, Math.abs(T - exact) < 0.02 * Math.max(1, (M.T_START - Tout) / 24));
  near(`${id}: energy lost equals ∫P dt`, Q, M.energy(exact), 2e-3);
  check(`${id}: T stays between T_out and the start`, exact <= M.T_START + 1e-12 && exact >= Math.min(Tout, M.T_START) - 1e-12);
  if (Tout < M.T_STOP) near(`${id}: the water is at 0 °C at the stop time`, M.temp(M.tStop(k, d, Tout), k, d, Tout), 0, 1e-9);
  else check(`${id}: a room never stops the run`, M.tStop(k, d, Tout) === Infinity);
  near(`${id}: τ ∝ d`, M.tau(k, 2 * d) / tau, 2, 1e-12);
  near(`${id}: τ ∝ 1/k`, M.tau(2 * k, d) / tau, 0.5, 1e-12);
  near(`${id}: after one τ the difference has fallen to 1/e`, (M.temp(tau, k, d, Tout) - Tout) / (M.T_START - Tout), Math.exp(-1), 1e-12);
}
done();
