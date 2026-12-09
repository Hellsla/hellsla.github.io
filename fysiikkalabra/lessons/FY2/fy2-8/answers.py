"""Every answer in exercises.json for fy2-8, computed from the task data (python -I answers.py).
Emission m = e · E with e from the lesson's table (IPCC AR5 WG3 Annex III medians, g CO2-eq/kWh); petrol and diesel
combustion factors in g/MJ (IPCC 2006 default values). Prints {exercise id: number} as JSON on the last line."""
import json, math

e_kivihiili, e_kaasu, e_biomassa, e_katto, e_vesi, e_ydin, e_tuuli = 820, 490, 230, 41, 24, 12, 12   # g/kWh, lesson table
a = {}
# Level 1: one formula, values given
a["fy2-8-L1-01"] = e_vesi * 3000 / 1e3                 # hydro: m = 24 g/kWh · 3000 kWh = 72 000 g -> 72 kg
a["fy2-8-L1-02"] = e_kivihiili * 3.0 / 1e3             # coal sauna: m = 820 · 3,0 kWh = 2460 g -> 2,5 kg
a["fy2-8-L1-03"] = e_tuuli * 18                        # wind, electric car 100 km: m = 12 · 18 kWh = 216 g -> 220 g
a["fy2-8-L1-04"] = e_kaasu / e_katto                  # same energy, gas vs rooftop PV: 490 : 41 = 11,95 -> 12 times
a["fy2-8-L1-05"] = e_kaasu * 2.4 / 1e3                 # gas, laundry, e read off fy2-8/emissions: m = 490 · 2,4 kWh = 1176 g -> 1,2 kg
# Level 2: a conversion or a rearrangement
a["fy2-8-L2-01"] = e_biomassa * 2.0e6 / 1e6            # biomass, 2,0 GWh = 2,0·10^6 kWh: m = 230 · 2,0·10^6 g = 4,6·10^8 g -> 460 t
a["fy2-8-L2-02"] = (e_kivihiili - e_tuuli) * 3600 / 1e6   # switch coal -> wind, 3600 kWh: saving (820 − 12) · 3600 g = 2 908 800 g -> 2,9 t
a["fy2-8-L2-03"] = 12e6 / e_kaasu                      # 12 t = 12·10^6 g; E = m / e = 12·10^6 g / (490 g/kWh) = 24 490 kWh -> 24 000 kWh
a["fy2-8-L2-04"] = 69 * 3.6                            # petrol 69 g/MJ · 3,6 MJ/kWh = 248,4 g/kWh -> 250 g/kWh
# Level 3: reasoning or an unfamiliar context
m_bensa = 6.0 * 32 * 69                                # petrol car 100 km: 6,0 l · 32 MJ/l = 192 MJ; · 69 g/MJ = 13 248 g
a["fy2-8-L3-01"] = m_bensa / 18                        # equal emission with an electric car (18 kWh): e = 13 248 g / 18 kWh = 736 g/kWh -> 740 g/kWh
A_bio_ha = 100 / 0.010                                 # land use: 100 GWh : 0,010 GWh/ha = 10 000 ha of energy crops
A_bio = A_bio_ha * 0.01                                # 1 ha = 0,01 km^2: 100 km^2
A_sol = 100 / 0.50 * 0.01                              # solar park 100 : 0,50 = 200 ha = 2,0 km^2
a["fy2-8-L3-02"] = A_bio / A_sol                       # ratio of areas: 100 : 2,0 = 50 times
m_bussi = 30 * 36 * 74 / 25                            # bus per passenger: 30 l · 36 MJ/l · 74 g/MJ = 79 920 g, / 25 = 3196,8 g
a["fy2-8-L3-03"] = m_bensa / m_bussi                   # car alone / bus per passenger = 13 248 / 3196,8 = 4,14 -> 4,1
# Exercise bank additions (teacher 2026-11-04): L1-06, L1-07, L2-07 and L2-08 are multiple choice (no number)
a["fy2-8-L1-08"] = 12 * 40000 / 1e3                    # nuclear, school 40 000 kWh: m = 12 · 40 000 g = 480 000 g -> 480 kg
a["fy2-8-L2-05"] = (414 - 380) / (2020 - 2005)          # CO2 data (NOAA, rounded): slope 34 ppm / 15 a = 2,27 -> 2,3 ppm/a
m10, m20 = 30 + 12 + 10 + 6 + 3, 18 + 10 + 9 + 6 + 2   # sector data: totals 61 Mt and 45 Mt
a["fy2-8-L2-06"] = (m10 - m20) / m10 * 100             # reduction 16 / 61 = 26,2 % -> 26 %
k_viim = (414 - 370) / 20                                # last period 2000-2020: 2,2 ppm/a (earlier: 1,1 and 1,55)
a["fy2-8-L3-04"] = 414 + k_viim * 20                    # forecast 2040: 414 + 44 = 458 ppm (whole-data slope 97/60 gives 446)
m_nyt = (820 * 40 + 490 * 30 + 230 * 20 + 12 * 10) * 1e6 / 1e6   # g/kWh · GWh -> t: 52 220 t
m_uusi = (490 * 40 + 230 * 20 + 12 * 40) * 1e6 / 1e6            # coal -> 30 GWh wind + 10 GWh gas: 24 680 t
a["fy2-8-L3-05"] = (m_nyt - m_uusi) / m_nyt * 100       # reduction 27 540 / 52 220 = 52,7 % -> 53 %
a["fy2-8-L1-09"] = 47 * 2.0 * 55 / 1000                  # MAFY (Polttoaineiden LHV-lämpöarvoja) maakaasu H = 47 MJ/kg: E = 94 MJ; e = 55 g/MJ (given, Tilastokeskus 2024): 5170 g = 5,17 kg
a["fy2-8-L2-09"] = (820 - 490) * 20000 / 1e6              # read off fy2-8/emissions: coal 820, gas 490 g/kWh; 330 g/kWh · 20 000 kWh = 6,6 t
# Teacher's brief, work queue 19 (aineistotehtävät FY2-A1, A5, A3): values read 16.11.2026 (docs/audits/2026-11-16-fy2-aineistot.md)
a["fy2-8-L2-10"] = 5.0 * 588.6 / 1e3                      # OWID/Ember 2025, Poland 588,6 g/kWh: m = e · E = 588,6 · 5,0 kWh = 2943 g -> 2,9 kg (Finland 287 g, Sweden 176 g; max : min = 588,6 : 35,26 = 16,7)
a["fy2-8-L2-11"] = 10 * 15.0                              # Fingrid 16.11.2026 klo 10.00, consumed-electricity estimate 15,0 g/kWh: m = 15,0 · 10 kWh = 150 g (1.00: 98 g, 8.00: 137 g)
a["fy2-8-L3-06"] = (57.47 - 246.82) / 246.82 * 100        # OWID/Ember, Finland lifecycle e 2000 -> 2025: (57,47 − 246,82) : 246,82 = −76,7 % -> −77 % (Poland −38 %, Denmark −82 %)
# fy2-8-L2-12 (order-of-magnitude task, no printed key): annual natural gas mass of a detached house, m = E_heat / (eta H); R1, R2
def mant(x): return x / 10 ** math.floor(math.log10(x))
def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1
H_gas, kWh = 47, 3.6                                      # MJ/kg (MAFY, Polttoaineiden LHV-lämpöarvoja), MJ per kWh
ref = 20000 * kWh / 0.90 / H_gas                          # 20 000 kWh heat, eta = 90 % (given): 80 000 MJ / 47 MJ/kg = 1702 kg
lo = 15000 * kWh / 0.95 / H_gas; hi = 25000 * kWh / 0.85 / H_gas   # 1209...2253 kg (typical demand 15 000...25 000 kWh, eta 85...95 %)
assert decade(lo) == decade(ref) == decade(hi) == 3 and not 2.5 <= mant(ref) < 3.5
w_month = ref / 12                                        # option 10^2: one month instead of the year: 141,8 kg
w_36 = 20000 * 36 / 0.90 / H_gas; w_3600 = 20000 * 3600 / 0.90 / H_gas   # options 10^4 (1 kWh = 36 MJ): 17 021 kg; 10^6 (3600 MJ): 1,70e6 kg
assert (decade(w_month), decade(w_36), decade(w_3600)) == (2, 4, 6)
r_eta = 0.90 * 20000 * kWh / H_gas                        # reason eta·E/H: 1378,7 kg, heat 0,90·1378,7·47 = 58 320 MJ = 16 200 kWh < 20 000 kWh
r_prod = 20000 * kWh / 0.90 * H_gas                       # reason m = H·E: 80 000 MJ · 47 MJ/kg = 3,76e6 MJ^2/kg (not a mass)
r_light = 50 * H_gas * 0.90 / kWh                         # reason "tens of kg": 50 kg · 47 MJ/kg = 2350 MJ -> 588 kWh of heat, 2,9 % of 20 000 kWh
print(json.dumps({"fy2-8-L2-12": ref, "month": w_month, "w36": w_36, "w3600": w_3600, "r_eta": r_eta, "r_prod": r_prod, "r_light": r_light, "lo": lo, "hi": hi}), file=__import__("sys").stderr)
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
