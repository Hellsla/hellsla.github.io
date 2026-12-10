"""Every answer in exercises.json for fy2-5, computed from the task data (python -I answers.py).
E = H m with H in MJ/kg (rounded table values of the lesson); hyötysuhde eta = E_hyöty : E_sisään.
Prints {exercise id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json, math


def mant(x): return x / 10 ** math.floor(math.log10(x))
def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1


H = {"bensiini": 43, "diesel": 43, "maakaasu": 48, "kivihiili": 26, "turve": 10, "polttopuu": 15, "pelletti": 17}   # MJ/kg, lesson table
a = {}
# Level 1: E = H m, values given
a["fy2-5-L1-01"] = H["bensiini"] * 2.0                    # 43 MJ/kg · 2,0 kg = 86 MJ
a["fy2-5-L1-02"] = H["maakaasu"] * 2.0                    # H read off fy2-5/lampoarvot: 48 MJ/kg · 2,0 kg = 96 MJ
a["fy2-5-L1-03"] = H["kivihiili"] * 12000                  # 26 MJ/kg · 12 000 kg = 312 000 MJ -> 310 000 MJ
a["fy2-5-L1-04"] = H["turve"] * 400                       # 10 MJ/kg · 400 kg = 4000 MJ
a["fy2-5-L1-05"] = 24 * 0.040                             # 24 MJ/kg · 0,040 kg = 0,96 MJ
# Level 2: a conversion, a rearrangement, one efficiency
H_leipa = 1200 / 1000 / 0.100                             # label 1200 kJ per 100 g: 1,2 MJ : 0,100 kg = 12 MJ/kg
a["fy2-5-L2-01"] = H_leipa * 0.040 * 1000                 # 12 MJ/kg · 0,040 kg = 0,48 MJ = 480 kJ
a["fy2-5-L2-02"] = (1.8 * 1000) / H["diesel"]             # 1,8 GJ = 1800 MJ; m = E : H = 1800 : 43 = 41,86 kg -> 42 kg
E_pelletti = H["pelletti"] * 40                           # 17 · 40 = 680 MJ released
a["fy2-5-L2-03"] = 0.85 * E_pelletti                      # E_hyöty = eta · E_sisään = 0,85 · 680 = 578 MJ -> 580 MJ
E_in_auto = 48 / 0.25                                     # E_sisään = E_hyöty : eta = 48 MJ : 0,25 = 192 MJ
a["fy2-5-L2-04"] = E_in_auto / H["bensiini"]              # m = 192 : 43 = 4,465 kg -> 4,5 kg
# Level 3: comparison, two ideas, power plant
a["fy2-5-L3-01"] = 120 / H["polttopuu"] - 120 / 40.6        # m_puu = 120 : 15 = 8,0 kg; m_öljy = 120 : 40,6 = 2,96 kg (MAFY, kevyt polttoöljy); difference = 5,04 kg -> 5,0 kg
a["fy2-5-L3-02"] = (18 * 2.4) / 12                        # E = 18 · 2,4 = 43,2 MJ; 43,2 : 12 = 3,6 daily rations
E_h = H["turve"] * 36 * 1000                              # 36 t/h = 36 000 kg per hour: 360 000 MJ per hour
a["fy2-5-L3-03"] = 0.35 * E_h / 3600                      # E_hyöty = 126 000 MJ per 3600 s = 35 MJ/s = 35 MW
# Bank additions (L1-06 and L2-06 are multiple choice: no number)
a["fy2-5-L1-07"] = 255 / H["pelletti"]                    # m = E : H = 255 : 17 = 15,0 kg
a["fy2-5-L1-08"] = 144 / 3.6                            # given E = 144 MJ; 1 kWh = 3,6 MJ (exact): 144 : 3,6 = 40 kWh
H_w = {20: 14.7, 40: 10.4}                                # example table: H (MJ/kg) at moisture 20 % and 40 %
a["fy2-5-L2-05"] = 200 / H_w[40] - 200 / H_w[20]          # 200 : 10,4 = 19,23 kg; 200 : 14,7 = 13,61 kg; difference 5,62 kg -> 5,6 kg
slope = (9.40 - 12.00) / (40 - 0)                         # kg/min from the fitted line's ends (0, 12,00) and (40, 9,40): -0,065
a["fy2-5-L2-07"] = H["pelletti"] * (-slope) / 60 * 1000   # 17 MJ/kg · 0,065 kg/min : 60 s/min = 0,01842 MJ/s = 18,4 kW -> 18 kW
kWh_year = 2100 + 1900 + 1600 + 1100 + 600 + 250 + 200 + 250 + 600 + 1100 + 1600 + 2000   # 13 300 kWh
E_year = kWh_year * 3.6                                   # 47 880 MJ useful
a["fy2-5-L3-04"] = E_year / 0.85 / H["pelletti"]          # pellets: 47 880 : 0,85 : 17 = 3313 kg -> 3300 kg
# L3-04 c) oil 47 880 : 0,90 : 40,6 = 1310 kg; d) eta 0,70: 4023,5 kg, i.e. 710 kg more
a["fy2-5-L3-05"] = 36000 / 0.70 / H["polttopuu"] - 36000 / 0.85 / H["pelletti"]   # wood 3429 kg - pellets 2491 kg = 937 kg -> 940 kg (oil 36 000 : 0,90 : 40,6 = 985 kg; pellets at eta 0,75: 2824 kg)
a["fy2-5-L1-09"] = 26.7 * 0.50                          # ethanol: MAFY (Polttoaineiden LHV-lämpöarvoja) H = 26,7 MJ/kg · 0,50 kg = 13,35 MJ -> 13 MJ
a["fy2-5-L2-09"] = H["bensiini"] * 12 / H["polttopuu"]   # H read off fy2-5/lampoarvot: 43 · 12 = 516 MJ; 516 : 15 = 34,4 kg -> 34 kg
# fy2-5-L1-10 (order-of-magnitude task, no printed key): reference and defensible extremes (R1, R2)
ref = 43.4 * 0.75 * 50;  lo = 43.4 * 0.72 * 40;  hi = 43.4 * 0.78 * 60   # 1627,5 MJ; 1250...2031 MJ
assert decade(lo) == decade(ref) == decade(hi) == 3 and not 2.5 <= mant(ref) < 3.5
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
