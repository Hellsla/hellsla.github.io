"""Every answer in exercises.json for fy2-1, computed from the task data (python -I answers.py).
Energy balance of an isolated system: E_alussa = E_lopussa, with every energy form counted (mechanical, thermal, chemical, radiant,
electrical, nuclear). Prints {id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json
import math

a = {}
# Level 1: one formula, values given
a["fy2-1-L1-01"] = 50.0 + 0.0                        # stone: E_p at the top 50 J, E_k = 0, E_p at the ground 0 -> E_k = 50 J
a["fy2-1-L1-02"] = 245.0 - 6.0                       # leaf: 245 J of radiation = 6,0 J chemical + thermal -> 239 J
# skater, read off fy2-1/kitka-pylvaat: E_p + E_k at A 700 J + 0 J, at C 0 J + 500 J; friction turned the difference into thermal energy
a["fy2-1-L1-03"] = (700.0 + 0.0) - (0.0 + 500.0)
# fy2-1-L1-04 is answered in words (naming the forms): no number; L1-06 and L1-07 are multiple choice and L1-08 words: no number
a["fy2-1-L1-05"] = 600.0 - 90.0                      # sledge: E_p 600 J = E_k + 90 J -> E_k = 510 J
a["fy2-1-L1-10"] = 43.4 * 2.0                        # petrol: MAFY (Polttoaineiden LHV-lämpöarvoja) H = 43,4 MJ/kg, m 2,0 kg -> E = Hm = 86,8 MJ
# Level 2: a conversion, a rearrangement or two steps
a["fy2-1-L2-01"] = 3.00 * 1000 - 2150                # scooter: 3,00 kJ = 3000 J; thermal = 3000 − 2150 = 850 J
a["fy2-1-L2-02"] = 2400 * 0.001 + 0.60               # slide: 2400 J = 2,4 kJ; E_p = E_k + E_lämpö = 2,4 kJ + 0,60 kJ = 3,0 kJ
a["fy2-1-L2-03"] = 0.36 * 1000                       # swing: all of E_p = 0,36 kJ = 360 J ends up as thermal energy
a["fy2-1-L2-04"] = (360 - 331) * 1000                # kettle: 360 kJ − 331 kJ = 29 kJ = 29 000 J
a["fy2-1-L2-05"] = 100 * 36.0 / (36.0 + 10.5 + 9.0 + 4.5)   # home: total 60,0 GJ, heating share 60 %
a["fy2-1-L2-06"] = 100 - 80                          # perpetual-motion claim: 100 J from the generator − 80 J to the pump = 20 J created
a["fy2-1-L2-07"] = (216 - 11) - (216 - 54)            # filament 205 kJ thermal, LED 162 kJ -> 43 kJ more
a["fy2-1-L2-08"] = 100 * ((700 + 0) - (300 + 300)) / (700 + 0)   # skater at B: 100 J thermal of 700 J -> 14,3 %
# Level 3: reasoning or an unfamiliar context
a["fy2-1-L3-01"] = (2400 - 1200) - (2400 - 1800) / 2   # sledge: thermal A-C 600 J, A-B 300 J; E_k,B = 2400 - 1200 - 300 = 900 J
_e = 5.00
while _e >= 2.00:                                    # ball loses 1/5 of its mechanical energy per bounce: 4,00; 3,20; 2,56; 2,048; 1,638 -> 5 bounces
    _e *= 0.8
a["fy2-1-L3-02"] = 5.00 - _e                         # thermal energy by then 5,00 - 1,638 = 3,36 J
a["fy2-1-L3-04"] = 100 * (290 + 100 + 80) / (380 + 290 + 230 + 120 + 100 + 80)   # fossil 470 PJ of 1200 PJ -> 39,2 %
# (per resident: 1200 PJ = 1,2e9 GJ over 5,5e6 people = 218 GJ; c) replace > 470 - 1200/3 = 70 PJ, shown in the solution)
a["fy2-1-L3-05"] = (5.00 - 0.80) + (0.80 - 0.64) + (0.64 - 0.56) + (0.56 - 0.14)   # thermal per step 4,20+0,16+0,08+0,42 = 4,86 MJ
# fy2-1-L3-03 is answered in words (forms in a nuclear plant, where the other two thirds go): no number
# fy2-1-L1-11 (order-of-magnitude task, no printed key): reference and defensible extremes (R1, R2)
def mant(x): return x / 10 ** math.floor(math.log10(x))
def decade(x): n = math.floor(math.log10(x)); return n if mant(x) < 3 else n + 1
H = 16.2e6                                           # dry wood: MAFY (Polttoaineiden LHV-lämpöarvoja) H = 16,2 MJ/kg (given)
ref = H * 4 * 1.0; lo = H * 4 * 0.8; hi = H * 4 * 1.5   # 4 logs of 1,0 kg: 64,8 MJ; 51,8...97,2 MJ (log 0,8...1,5 kg)
assert decade(lo) == decade(ref) == decade(hi) == 8 and not 2.5 <= mant(ref) < 3.5
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
