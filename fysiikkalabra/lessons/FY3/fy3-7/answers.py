"""Every answer in exercises.json for fy3-7, computed from the task data (python -I answers.py).
Q = s m (melting/freezing), Q = r m (boiling/condensing), Q = c m ΔT between them.
Prints {exercise id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json
import math

s, r = 334e3, 2260e3                     # water: specific latent heats, J/kg (lesson)
c_vesi, c_jaa = 4190, 2100               # J/(kg·K): water, ice (fy3-6 table)
a = {}
# Level 1: one formula, values given
a["fy3-7-L1-01"] = s * 1.20 / 1e3                      # cool-box ice melts: Q = 334 kJ/kg · 1,20 kg = 400,8 kJ -> 401 kJ
a["fy3-7-L1-02"] = r * 0.40 / 1e6                      # potato pot boils off 0,40 kg: Q = 2260 kJ/kg · 0,40 kg = 904 kJ -> 0,90 MJ
a["fy3-7-L1-03"] = s * 45 / 1e6                        # lake water freezes, 45 kg per m², heat released = 334 kJ/kg · 45 kg = 15 030 kJ -> 15 MJ
a["fy3-7-L1-04"] = r * 0.030 / 1e3                     # milk-frother steam condenses: Q = 2260 kJ/kg · 0,030 kg = 67,8 kJ -> 68 kJ
a["fy3-7-L1-05"] = (220 - 20) / 0.60                    # figure fy3-7/melting-curve: flat part at 0 °C from 20 kJ to 220 kJ, s = Q/m = 200 kJ/0,60 kg = 333 kJ/kg
# Level 2: two steps, one conversion or one rearrangement
a["fy3-7-L2-01"] = r * 0.50 / 2.0e3 / 60               # hotplate: P t = r m -> t = 2260 kJ/kg · 0,50 kg / 2000 W = 565 s = 9,42 min -> 9,4 min
Q_jaa_lampenee = c_jaa * (750 / 1000) * (0 - (-18))     # 750 g = 0,750 kg ice warms −18 -> 0 °C: 2100 · 0,750 · 18 = 28 350 J
Q_jaa_sulaa = s * (750 / 1000)                          # then melts: 334 000 · 0,750 = 250 500 J
a["fy3-7-L2-02"] = (Q_jaa_lampenee + Q_jaa_sulaa) / 1e3  # total 278 850 J -> 280 kJ (2 sf from −18 °C)
a["fy3-7-L2-03"] = 12e6 / s                            # spring lake ice: m = Q / s = 12 000 000 J / 334 000 J/kg = 35,9 kg -> 36 kg
Q_kattila_lampenee = c_vesi * 2.0 * (100 - 15)          # pasta pot: 2,0 kg water heats 15 -> 100 °C: 4190 · 2,0 · 85 = 712 300 J
Q_kattila_kiehuu = r * 0.10                             # 0,10 kg boils away: 2 260 000 · 0,10 = 226 000 J
a["fy3-7-L2-04"] = (Q_kattila_lampenee + Q_kattila_kiehuu) / 1e6   # total 938 300 J -> 0,94 MJ
# Level 3: reasoning or an unfamiliar context
# Drink: 0,35 kg juice (c of water) at 25 °C, 60 g ice at 0 °C. Juice cools to T, ice melts, melt water warms 0 -> T:
# c m_j (25 − T) = s m_i + c m_i (T − 0)  ->  T = (c m_j · 25 − s m_i) / (c (m_j + m_i))
Q_mehu_0 = c_vesi * 0.35 * 25                           # juice cooling all the way to 0 °C would release 36 662,5 J
assert Q_mehu_0 > s * 0.060                             # > 20 040 J needed to melt the ice, so all the ice melts
a["fy3-7-L3-01"] = (c_vesi * 0.35 * 25 - s * 0.060) / (c_vesi * (0.35 + 0.060))   # = 9,68 °C -> 9,7 °C
# Sauna: 0,25 kg löyly water at 20 °C heats to 100 °C and evaporates; energy from 30 kg of stones, c = 800 J/(kg·K)
Q_loyly = c_vesi * 0.25 * (100 - 20) + r * 0.25         # 83 800 J + 565 000 J = 648 800 J
a["fy3-7-L3-02"] = Q_loyly / (800 * 30)                  # stones cool ΔT = Q / (c m) = 648 800 / 24 000 = 27,0 K -> 27 K
# Two-power measurement: boiling water on a scale, heater 800 W then 400 W, 10,0 min each; the scale drops 196 g and 90,0 g.
# The water is at 100 °C both times, so the same loss power P_h goes to the air: (P − P_h) t = r Δm for each run.
P1, P2, t_mitt, dm1, dm2 = 800, 400, 10.0 * 60, 0.196, 0.0900
r_mitattu = (P1 - P2) * t_mitt / (dm1 - dm2)             # subtract the equations: r = 400 W · 600 s / 0,106 kg = 2 264 151 J/kg
P_havio = P1 - r_mitattu * dm1 / t_mitt                  # loss power 800 − 739,6 = 60,4 W (sanity check only)
a["fy3-7-L3-03"] = r_mitattu / 1e6                       # -> 2,26 MJ/kg; single runs alone give 2,45 and 2,67 MJ/kg (too large)
a["fy3-7-L1-08"] = 1.36e6 / r                          # unattended pot: m = Q/r = 1 360 000 J / 2 260 000 J/kg = 0,602 kg
# Level 2 additions
a["fy3-7-L2-05"] = 600 * (157 - 18) / 0.250 / 1e3      # ice heated at 600 W, flat part 18 s -> 157 s read from the table: s = P t/m = 83 400 J/0,250 kg = 333,6 kJ/kg -> 334
a["fy3-7-L2-06"] = 3000 * 300 / r                      # boil-off at 3,0 kW in 5,0 min: m = P t/r = 900 000 J / 2 260 000 J/kg = 0,398 kg -> 0,40 kg
a["fy3-7-L2-07"] = 100.0 - (81.3 + 90.0) / 2             # 60,0 kPa is midway between 50,0 kPa (81,3 °C) and 70,0 kPa (90,0 °C): 85,65 °C, difference 14,35 K -> 14,4 K
# Level 3 additions
P_stear = 2200 * 0.100 * (80.0 - 70.2) / (3 * 60)       # liquid stearin cools 9,8 K in 3 min: P = c m ΔT/Δt = 2156 J/180 s = 11,98 W
a["fy3-7-L3-04"] = P_stear * (30.9 - 3.2) * 60 / 1e3     # solidifying 3,2 -> 30,9 min (27,7 min): Q = P Δt = 19,9 kJ -> 20 kJ (s = Q/m = 199 kJ/kg)
a["fy3-7-L3-05"] = c_vesi * 0.300 * (65.0 - 20.0) / (r + c_vesi * (100 - 65.0)) * 1e3   # steam: c M (T − T0) = m_h (r + c (100 − T)) -> 56 565 J / 2 406 650 J/kg = 23,5 g
a["fy3-7-L1-09"] = 840 * 0.0050                              # ethanol 5,0 g evaporates: r = 840 kJ/kg (MAFY), Q = r m = 4,2 kJ
a["fy3-7-L2-09"] = (20e3) / (0.60 * (0 - (-16)))             # figure fy3-7/melting-curve: ice warms (0 kJ; −16 °C) to (20 kJ; 0 °C): c = Q/(m ΔT) = 20 000 J/(0,60 kg · 16 K) = 2083 J/(kg·K)
# Level 2 data task FY3-A5 (PhET States of Matter: Basics): the task gives s = 334 kJ/kg (teacher 2026-11-16), mass 0,20 kg at 0 °C
s_A5, m_A5 = 334, 0.20                                      # kJ/kg as the task states it; kg
Q_A5 = s_A5 * m_A5                                          # Q = s m = 334 kJ/kg · 0,20 kg = 66,8 kJ -> 67 kJ (2 sf from 0,20 kg)
dT_A5 = Q_A5 * 1e3 / (c_vesi * m_A5)                        # check: the same 66 800 J would warm the melt water by Q/(c m) = 79,7 K -> about 80 K
assert round(dT_A5) == 80 and abs(a["fy3-7-L1-01"] / Q_A5 - 1.20 / m_A5) < 1e-9   # one sixth of L1-01's 400,8 kJ, as the masses 0,20 kg : 1,20 kg
a["fy3-7-L2-10"] = Q_A5
# fy3-7-L1-10 (order-of-magnitude task, no printed key): reference and defensible extremes (R1, R2)
def mant(x): return x / 10 ** math.floor(math.log10(x))
def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1
s_MAFY = 333e3                                       # ice: MAFY (Aineiden olomuodon muutokset: Nesteet, vesi) s = 333 kJ/kg
ref = s_MAFY * 2.0; lo = s_MAFY * 1.5; hi = s_MAFY * 3.0   # 2,0 kg bag: 666 kJ; 1,5...3,0 kg: 500...999 kJ
assert decade(lo) == decade(ref) == decade(hi) == 6 and not 2.5 <= mant(ref) < 3.5
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
