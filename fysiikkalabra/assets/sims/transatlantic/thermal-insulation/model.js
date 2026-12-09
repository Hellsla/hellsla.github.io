// Thermal insulation (Transatlantic Space Camp, lesson 2): the physics of the simulation, free of any drawing so that a test
// can run it in Node. One warm container of water with ONE lumped temperature T, wrapped in one flat layer of thickness d
// and thermal conductivity k; the outer face of the layer stays at the constant temperature T_out.
//   heat power through the layer   P = k A (T - T_out) / d             (conduction through a flat layer)
//   energy lost by the water       Q = C (T0 - T),  C = c m            (Q = c m ΔT)
//   energy balance                 C dT/dt = -P   ->   T(t) = T_out + (T0 - T_out) e^{-t/τ},  τ = C d / (k A)   (Newton's cooling)
// Assumptions (the page's "Mallin oletukset" box): one temperature for all the water, a constant outside temperature, the
// layer's own heat capacity, the cup's wall, evaporation, the lid, convection and radiation are left out, and the model stops
// when the water reaches 0 °C (freezing is not modelled).
(function (root) {
  const WATER_C = 4190;                       // J/(kg·K), water (MAFY; the course value)
  const MASS = 0.200;                         // kg, 200 mL of water (the experiment's cup)
  const AREA = 0.040;                         // m², the surface of the cup the layer covers (a cup of about 200 mL)
  const T_START = 45;                         // °C, the experiment's starting temperature
  const T_STOP = 0;                           // °C, the model ends here
  // Thermal conductivities at about 300 K, W/(m·K). Aluminium is MAFY's table value (Lämmönjohtavuuksia: kiinteät aineet);
  // the others are indicative values of the Engineering ToolBox table (still air 0,026; felt 0,04; expanded polystyrene
  // 0,033; dry sand 0,15–0,25, here 0,20), which the unit page lists among its sources.
  const MATERIALS = { air: 0.026, wool: 0.040, foam: 0.033, sand: 0.20, alu: 237 };
  const SURROUNDINGS = { room: 21, frost: -20, moon: -100 };   // °C, the temperature of the outer face of the layer

  const C = WATER_C * MASS;                                    // J/K, the heat capacity of the water
  const power = (k, d, T, Tout) => k * AREA * (T - Tout) / d;  // W, d in m
  const tau = (k, d) => C * d / (k * AREA);                    // s
  const temp = (t, k, d, Tout, T0 = T_START) => Tout + (T0 - Tout) * Math.exp(-t / tau(k, d));
  // the time at which the water reaches T_STOP, or Infinity when the surroundings are warmer than that
  const tStop = (k, d, Tout, T0 = T_START) => (Tout < T_STOP ? tau(k, d) * Math.log((T0 - Tout) / (T_STOP - Tout)) : Infinity);
  const energy = (T, T0 = T_START) => C * (T0 - T);            // J, the heat that has left the water
  const api = { WATER_C, MASS, AREA, T_START, T_STOP, MATERIALS, SURROUNDINGS, C, power, tau, temp, tStop, energy };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.ThermalModel = api;
})(typeof window !== 'undefined' ? window : globalThis);
