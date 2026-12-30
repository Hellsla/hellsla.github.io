"""Every answer in exercises.json for fy4-17, computed from the task data (python -I answers.py).
Each solution starts from the force diagram: the body alone as a rectangle, weight G down from the centre, buoyancy F_noste
up from the lower face (the liquid presses on it), the positive direction up unless the solution says otherwise; g = 9,81 m/s²,
water 1000 kg/m³ (fy3-4), sea water 1,02·10³ kg/m³, ice 917 kg/m³ and air 1,29 kg/m³ (MAFY tables). Prints {id: number} as JSON."""
import json

g = 9.81
a = {}
# Level 1: one formula, values given
a["fy4-17-L1-01"] = 1000 * 2.00e-3 * g                 # fully submerged 2,00 dm³: F_noste = ρ V g = 1000 · 0,00200 · 9,81 = 19,62 N
a["fy4-17-L1-02"] = 0.450 * g                          # floating, at rest: F_noste = G = mg = 0,450 · 9,81 = 4,4145 N
a["fy4-17-L1-04"] = 1.29 * 5.00e-3 * g                 # balloon in air: F_noste = ρ_ilma V g = 1,29 · 0,00500 · 9,81 = 0,06327 N
a["fy4-17-L1-05"] = 5.40 - 2.00                        # spring balance: T + F_noste − G = 0 → T = 5,40 − 2,00 = 3,40 N
a["fy4-17-L1-06"] = 14.7 / (1000 * g) * 1000           # F_noste = ρ V g → V = F/(ρ g) = 14,7/9810 m³ = 1,4985 dm³
a["fy4-17-L1-08"] = 1000 * (2.00e-3 / 2) * g           # half submerged: V_syrj = 1,00 dm³ → F_noste = 9,81 N (the student used 19,6 N)
# Level 2: two steps, a conversion or a rearrangement
a["fy4-17-L2-01"] = 600 * 3.00 / 1000                  # floating: ρ_k V = ρ_n V_syrj → V_syrj = 600 · 3,00/1000 = 1,80 dm³
a["fy4-17-L2-02"] = (1 - 917 / 1000) * 100             # ice floe: share above = 1 − ρ_ice/ρ_water = 0,083 → 8,3 %
a["fy4-17-L2-03"] = 5.00e3 * 1000 / 1020               # ship 5,00·10³ t = 5,00·10⁶ kg in sea water: V_syrj = m/ρ = 4901,96 m³
a["fy4-17-L2-04"] = 1000 * 8.0 / (8.0 - 6.0)           # graph: G = 8,0 N, reading 6,0 N, F_noste = 2,0 N → ρ_k = ρ_water G/F_noste = 4000 kg/m³
a["fy4-17-L2-05"] = 1.20e5 / (1000 * 6.00 * 20.0)      # barge: m = ρ A h → h = 1,20·10⁵/(1000 · 120) = 1,00 m
a["fy4-17-L2-07"] = (1.29 - 0.179) * 10.0 - 2.00      # helium balloon with a load, floating in the air: m_load = (ρ_air − ρ_He) V − m_shell = 11,11 − 2,00 = 9,11 kg; subtraction rule shows 9,1 kg (1,29 has two decimals)
# Level 3: reasoning, two ideas, an unfamiliar context
a["fy4-17-L3-01"] = 1.00e5 * (1 - 917 / 1020)          # iceberg: V_above = V (1 − ρ_ice/ρ_sea) = 1,00·10⁵ · 0,10098 = 10098 m³
a["fy4-17-L3-02"] = (2.00 / 1000 - 2.00 / 2.50e3) * 1000   # stone: in the boat m/ρ_water = 2,00 dm³, in water m/ρ_stone = 0,800 dm³ → 1,20 dm³ less
a["fy4-17-L3-03"] = (1000 - 520) * 8 * 0.150           # raft of 8 trunks: m_load = (ρ_water − ρ_pine) N V = 480 · 8 · 0,150 = 576 kg
a["fy4-17-L3-04"] = 1000 * g * 0.200 ** 3              # cube 0,200 m: ΔF = (p_bottom − p_top) A = ρ g L A = ρ g V = 78,48 N
a["fy4-17-L3-05"] = g * (1000 / 600 - 1)               # ball released at depth, F_noste − G = ma → a = g (ρ_water/ρ_k − 1) = 6,54 m/s²
print(json.dumps(a))
