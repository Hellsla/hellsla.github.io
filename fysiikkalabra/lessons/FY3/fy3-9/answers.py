"""Every answer in exercises.json for fy3-9, computed from the task data (python -I answers.py).
Boyle: p₁V₁ = p₂V₂ (T constant). Isobaric: V₁/T₁ = V₂/T₂. Isochoric: p₁/T₁ = p₂/T₂. Temperatures in kelvins.
Hydrostatic pressure from fy3-4: p = p₀ + ρgh. Gauge pressure (ylipaine) = absolute pressure − ilmanpaine.
Prints {exercise id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json


def K(celsius):
    return celsius + 273.15        # T = θ + 273,15 K (using 273 changes no rounded answer)


g, rho_vesi, p0 = 9.81, 1000, 101   # m/s², kg/m³, kPa
a = {}
# Level 1: one formula, values given
a["fy3-9-L1-01"] = 101 * 30.0 / 45.0                     # syringe pulled 30,0 -> 45,0 ml: p₂ = p₁V₁/V₂ = 67,33 kPa -> 67,3 kPa
a["fy3-9-L1-02"] = 160 * 24.0 / 280                      # cottage pressure tank air 24,0 l, 160 -> 280 kPa: V₂ = p₁V₁/p₂ = 13,71 l -> 13,7 l
a["fy3-9-L1-03"] = 100 * 20 / 25                          # graph fy3-9/boyle-points: (20 ml; 100 kPa) on the grid, p₂ = p₁V₁/V₂ = 80 kPa at 25 ml
a["fy3-9-L1-04"] = 3.0 * K(-18) / K(22)                  # balloon, isobaric 295,15 K -> 255,15 K: V₂ = V₁T₂/T₁ = 2,593 l -> 2,6 l
a["fy3-9-L1-05"] = 101 * K(-18) / K(22)                  # chest freezer, isochoric 295,15 K -> 255,15 K: p₂ = p₁T₂/T₁ = 87,31 kPa -> 87,3 kPa
# Level 2: two steps, a conversion or a rearrangement
p_pullo = 300 * 100                                      # 300 bar = 30 000 kPa
V_ulkona_l = p_pullo * 6.8 / 101                         # Boyle: V₂ = p₁V₁/p₂ = 30 000 kPa · 6,8 l / 101 kPa ≈ 2020 l
a["fy3-9-L2-01"] = V_ulkona_l / 1000                     # 2020 l = 2,02 m³ -> 2,0 m³
T_korkki = K(20) * 125 / 101                             # isochoric, solve T₂ = T₁p₂/p₁ = 293,15 K · 125/101 = 362,8 K
a["fy3-9-L2-02"] = T_korkki - 273.15                     # back to celsius: 89,7 °C -> 90 °C
V_ml = [10.0, 12.5, 15.0, 20.0, 25.0, 30.0]              # syringe data, ml
p_kPa = [203, 159, 134, 99, 81, 66]                      # pressures, kPa
x = [1 / v for v in V_ml]                                # new column 1/V, 1/ml
kerroin = sum(xi * pi for xi, pi in zip(x, p_kPa)) / sum(xi * xi for xi in x)   # least-squares line through origin: slope = pV = 2009 kPa·ml
a["fy3-9-L2-03"] = kerroin * 1e3 * 1e-6                        # 1 kPa·ml = 10³ Pa · 10⁻⁶ m³ = 10⁻³ J: pV = 2,01 J -> 2,0 J
V_lammin = 2800 * K(100) / K(10)                         # hot-air balloon, isobaric: V₂ = V₁T₂/T₁ = 2800 m³ · 373,15/283,15 = 3690 m³
a["fy3-9-L2-04"] = V_lammin - 2800                       # heated original air (at 100 °C) that no longer fits in the envelope: 3690 − 2800 = 890 m³
# Level 3: reasoning or an unfamiliar context
p_syva = p0 + rho_vesi * g * 20.0 / 1000                 # pressure at 20,0 m: p = p₀ + ρgh = 101 + 196,2 = 297,2 kPa
a["fy3-9-L3-01"] = p_syva * 2.0 / p0                     # Boyle to the surface: V₂ = 297,2 kPa · 2,0 cm³ / 101 kPa = 5,885 cm³ -> 5,9 cm³
p1_rengas = 250 + p0                                     # absolute pressure = gauge + atmospheric = 351 kPa
p2_rengas = p1_rengas * K(-20) / K(20)                   # isochoric 293,15 K -> 253,15 K: p₂ = 303,1 kPa (absolute)
a["fy3-9-L3-02"] = p2_rengas - p0                        # gauge reading 303,1 − 101 = 202,1 kPa -> 202 kPa
p_rengas_abs = 300 + p0                                  # tyre absolute pressure 401 kPa
L_ilma = 40.0 * p0 / p_rengas_abs                        # uniform cylinder, V ∝ length: Boyle L₂ = 40,0 cm · 101/401 = 10,07 cm
a["fy3-9-L3-03"] = 40.0 - L_ilma                         # piston travel before the valve opens: 40,0 − 10,07 = 29,93 cm -> 29,9 cm
# Exercise bank additions (MC tasks L1-06, L1-08 have no numeric answer)
a["fy3-9-L1-07"] = 101 * 1.50 / 240                      # compressor cylinder, Boyle: V₂ = p₁V₁/p₂ = 151,5 kPa·l / 240 kPa = 0,63125 l (näytetään 0,6313) -> 0,63 l
T_ab = [K(t) for t in (20.0, 40.0, 60.0, 80.0)]          # tasks L2-05: p/T (isochoric), V/T (isobaric); kelvins
p_ab = [99.8, 106.4, 113.4, 119.8]                       # kPa, rigid flask A
k_ab = sum(pp / T for pp, T in zip(p_ab, T_ab)) / 4      # mean p/T = 0,33995 kPa/K
a["fy3-9-L2-05"] = k_ab * K(100)                         # p(100 °C) = k·373,15 K = 126,9 kPa -> 127 kPa
a["fy3-9-L2-06"] = (57.1 * 40.0 - 200 * 10.0) / (200 - 57.1)   # hose volume from rows 1 and 4: p₁(V₁+V_h) = p₄(V₄+V_h) -> V_h = 284/142,9 = 1,99 ml -> 2,0 ml
k_th = (129.1 - 100.1) / 80.0                            # L2-07: line read at θ = 0 and 80 °C: slope 0,3625 kPa/K
a["fy3-9-L2-07"] = 0.0 - 100.1 / k_th                    # p = 0: θ₀ = -100,1/0,3625 = -276,1 °C -> -276 °C
p_iso = 101 * 40.0 / 10.0                                # L3-04: isothermal step 40 -> 10 ml: p' = 404 kPa
a["fy3-9-L3-04"] = K(20.0) * 481 / p_iso - 273.15        # isochoric heating 404 -> 481 kPa: T₂ = 293,15·481/404 = 349,0 K -> 75,9 °C -> 76 °C
pV_dive = sum((p0 + rho_vesi * g * h / 1000) * V for h, V in ((0, 6.0), (5, 4.0), (10, 3.0), (20, 2.0))) / 4   # mean pV = 599,5 kPa·l (rounded pressures: 599,25)
a["fy3-9-L3-05"] = (pV_dive / 1.5 - p0) / (rho_vesi * g / 1000)   # V = 1,5 l: p = 399,7 kPa, h = (p − p₀)/(ρg) = 30,4 m -> 30 m
# Added exercises (teacher 2026-11-12: MAFY table task, figure task)
a["fy3-9-L1-09"] = 101 * 2.0 / 70.1                    # MAFY 3000 m: p₂ = 70 100 Pa = 70,1 kPa; Boyle (T constant): V₂ = p₁V₁/p₂ = 202 kPa·l / 70,1 kPa = 2,882 l -> 2,9 l
# Added exercise (teacher 2026-11-13: second figure task)
a["fy3-9-L2-09"] = 120.0 * K(100) / 300.0              # figure: (300 K; 120 kPa); isochoric, p₂ = p₁T₂/T₁ = 120 kPa · 373,15 K / 300 K = 149,3 kPa -> 149 kPa
# Added exercise (teacher 2026-11-16: data task FY3-A1, PhET Gas Properties; example measurement of 16 November 2026)
T_ph = [197, 254, 300, 352, 405, 454, 511]             # K, 100 heavy particles, volume held constant, one gauge reading each
p_ph = [824, 994, 1170, 1363, 1581, 1766, 2024]        # kPa
suhteet_ph = [pp / T for pp, T in zip(p_ph, T_ph)]     # p/T per row: 4,18; 3,91; 3,90; 3,87; 3,90; 3,89; 3,96 kPa/K
k_ph = sum(pp * T for pp, T in zip(p_ph, T_ph)) / sum(T * T for T in T_ph)   # line through origin: k = Σ(pT)/Σ(T²) = 3 721 913/948 491 = 3,924 kPa/K
poikkeamat_ph = [pp - k_ph * T for pp, T in zip(p_ph, T_ph)]   # p − kT: +51; −3; −7; −18; −8; −16; +19 kPa (largest at 197 K: 51 kPa)
mT, mp = sum(T_ph) / 7, sum(p_ph) / 7                  # free line p = bT + a for the origin check
b_ph = sum((T - mT) * (pp - mp) for pp, T in zip(p_ph, T_ph)) / sum((T - mT) ** 2 for T in T_ph)   # slope 3,84 kPa/K
a_ph = mp - b_ph * mT                                  # intercept 32 kPa, the size of the gauge's fluctuation (about ±30 kPa)
p_enn = k_ph * 601                                     # prediction at 601 K (not used in the fit): 2358 kPa
ero_ph = p_enn - 2346                                  # simulation read 2346 kPa: difference 12 kPa
ero_pros = ero_ph / 2346 * 100                         # = 0,53 % -> 0,5 %
p300, p450 = k_ph * 300, k_ph * 450                    # reasonableness: model 1177 kPa and 1766 kPa
suhde_mitattu = 1766 / 1170                            # measured rows 454 K and 300 K: 1,509 -> 1,51
a["fy3-9-L2-10"] = 450 / 300                           # p = kT: p₂/p₁ = T₂/T₁ = 450 K / 300 K = 1,50 (the same for every k)
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
