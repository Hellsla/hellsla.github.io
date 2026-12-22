"""Every answer in exercises.json for fy6-7, computed from the task data (python -I answers.py).
Electrical energy E = P t (kW · h = kWh, W · s = J), with P = U I; 1 kWh = 1000 W · 3600 s = 3,6 MJ.
Cost = price per kWh · E + fixed fees. Devices run at their rated power the whole time given.
Prints {exercise id: number} as JSON on the last line; the lint and the gate compare it with exercises.json."""
import json
import math


def mant(x): return x / 10 ** math.floor(math.log10(x))


def decade(x):
    n = math.floor(math.log10(x))
    return n if mant(x) < 3 else n + 1


a = {}
# Level 1: one formula, values given
a["fy6-7-L1-01"] = 0.045 * 4.0                            # laptop 45 W = 0,045 kW for 4,0 h: 0,18 kWh
a["fy6-7-L1-02"] = 0.15 * 3.6                             # 0,15 kWh = 0,15 · 3,6 MJ = 0,54 MJ
a["fy6-7-L1-03"] = 1200 / 230                             # iron 1200 W on 230 V: I = P : U = 5,22 A
a["fy6-7-L1-04"] = 350 * 0.150                            # 350 kWh at 15,0 snt/kWh = 0,150 EUR/kWh: 52,5 EUR
a["fy6-7-L1-05"] = 0.0060 * 5.0 * 365                     # LED 6,0 W, 5,0 h a day, 365 days: 10,95 kWh
a["fy6-7-L1-07"] = 0.18 * 0.90 * (30 * 15 / 60)           # coffee maker 0,90 kW, 15 min a day for 30 days = 7,5 h: 6,75 kWh at 0,18 EUR/kWh = 1,215 EUR
a["fy6-7-L1-08"] = 1.0 / 0.040                            # 1,0 kWh : 0,040 kW = 25 h (the student multiplied instead of dividing)
# Level 2: two steps, a conversion or a figure
# figure fy6-7/washer: 2,0 kW for 0,25 h, 0,20 kW for 1,0 h, 0,40 kW for 0,25 h
a["fy6-7-L2-01"] = 2.0 * 0.25 + 0.20 * 1.0 + 0.40 * 0.25  # areas: 0,50 + 0,20 + 0,10 = 0,80 kWh
a["fy6-7-L2-02"] = 230 * 8.7 * 4.0 * 60 / 1000            # kettle 230 V, 8,7 A, 4,0 min = 240 s: E = U I t = 480 kJ
a["fy6-7-L2-03"] = 0.0045 * 24 * 365 * 0.17               # standby 4,5 W all year (8760 h) = 39,42 kWh at 17 snt: 6,70 EUR
a["fy6-7-L2-04"] = (0.060 - 0.0080) * 4.0 * 365           # 60 W -> 8,0 W LED, 4,0 h a day: 52 W · 1460 h = 75,9 kWh
# example data (esimerkkiaineisto): appliance list P (kW) and t (h/day): lighting, TV, computer, vacuum cleaner, toaster
E_day = 0.090 * 5.0 + 0.110 * 4.0 + 0.060 * 6.0 + 1.200 * 0.50 + 0.800 * 0.20   # 0,45+0,44+0,36+0,60+0,16 = 2,01 kWh a day
a["fy6-7-L2-05"] = E_day * 365                            # 2,01 kWh a day for 365 days: 733,65 kWh
# meter readings 12437,2 ... 12493,5 kWh after 7 days (168 h)
a["fy6-7-L2-06"] = (12493.5 - 12437.2) / (7 * 24) * 1000  # E = 56,3 kWh; P_ka = 56,3 kWh : 168 h = 0,3351 kW = 335,1 W
# fridge meter readings, line through the origin ends at (48 h; 1,64 kWh): P = 1,64 kWh : 48 h
a["fy6-7-L2-07"] = 1.64 / 48 * 24 * 365                   # 0,03417 kW for 8760 h = 299,3 kWh
# Level 3: reasoning
a["fy6-7-L3-01"] = 2200 * 3.0 / 15 / 60                   # same energy: 2200 W · 3,0 min = 15 W · t -> t = 440 min = 7,33 h
a["fy6-7-L3-02"] = (64.20 - 8.50) / 0.150                 # bill: 64,20 EUR - 8,50 EUR fixed = 55,70 EUR at 0,150 EUR/kWh: 371 kWh
I_el = 230 / 26.5                                         # heating element 26,5 ohm on 230 V: I = U : R = 8,68 A
a["fy6-7-L3-03"] = 230 * I_el * 2.50 / 1000               # P = U I = 1996 W; E = P t = 1,996 kW · 2,50 h = 4,99 kWh
# example data: 4 h periods, E (kWh) and price (snt/kWh); water heater 2,0 kW for 3,0 h in the 16-20 period moved to 00-04
E_p = [1.2, 1.8, 2.6, 2.0, 8.4, 3.0]
a_p = [3.9, 7.2, 12.4, 9.6, 19.4, 11.8]
cost_snt = sum(e * c for e, c in zip(E_p, a_p))           # 267,44 snt = 2,67 EUR, mean 14,08 snt/kWh
a["fy6-7-L3-04"] = 2.0 * 3.0 * (19.4 - 3.9) / 100         # 6,0 kWh · 15,5 snt/kWh = 93,0 snt = 0,930 EUR
# old fridge 320 kWh/a, new 98 kWh/a, price 489 EUR, 0,17 EUR/kWh: saving 222 kWh = 37,74 EUR a year
a["fy6-7-L3-05"] = 489 / ((320 - 98) * 0.17)              # payback 489 : 37,74 = 12,96 a (life 15 a: 566,1 - 489 = 77,1 EUR gain)
# L1-09 is multiple choice (order of magnitude): 1,2 kW · 3,0 min = 1,2 kW · 0,050 h = 0,060 kWh; no number
# MAFY table (Yksikkömuunnoksia): 1 kWh = 3,6 MJ; radiator 1,5 kW for 2,0 h = 3,0 kWh
a["fy6-7-L1-10"] = 1.5 * 2.0 * 3.6                        # 10,8 MJ
# figure fy6-7/dryer: 2,4 kW for 0,5 h, 1,2 kW for 1,0 h, 0,2 kW for 0,5 h; price 0,18 EUR/kWh
a["fy6-7-L2-08"] = (2.4 * 0.5 + 1.2 * 1.0 + 0.2 * 0.5) * 0.18   # 2,5 kWh -> 0,45 EUR
# ENERGY STAR product finder, 15 November 2026 (Top Freezer, 17,5 ft3): model A 344 kWh/a, model B 440 kWh/a
E_A, E_B = 344, 440
V_l = 17.5 * 28.3                                         # 17,5 ft3 · 28,3 l/ft3 = 495,25 l
dE, ratio = E_B - E_A, E_B / E_A                          # a) 96 kWh more, ratio 1,279: about 28 % more
P_B = E_B / (365 * 24) * 1000                             # b) 440 kWh : 8760 h = 0,05023 kW = 50,23 W
K_A, K_B = 10 * 0.20 * E_A, 10 * 0.20 * E_B               # c) ten years at 0,20 EUR/kWh: 688 EUR and 880 EUR, difference 192 EUR
a["fy6-7-L2-09"] = E_A / (365 * 24) * 1000                # b) 344 kWh : 8760 h = 0,03927 kW = 39,27 W
k_A = a["fy6-7-L2-09"] / 100                              # d) a 100 W compressor would run 0,39 of the time
# L2-10 is multiple choice (order of magnitude): sauna heater 8,0 kW for about 2 h, 1 kWh = 3,6 MJ; no printed key
ref = 8.0 * 2.0 * 3.6e6                                   # 16 kWh = 5,76e7 J (R1: mantissa 5,76 is not in 2,5...3,5)
lo, hi = 8.0 * 1.5 * 3.6e6, 8.0 * 2.5 * 3.6e6             # defensible t 1,5...2,5 h: 4,3e7 ... 7,2e7 J (R2)
assert decade(lo) == decade(ref) == decade(hi) == 8 and not 2.5 <= mant(ref) < 3.5
# the wrong choices: 2 s -> 1,6e4 J; 120 s -> 9,6e5 J; kilo twice -> 5,76e10 J
assert [decade(x) for x in (8000 * 2, 8000 * 120, 8e6 * 7200)] == [4, 6, 11]
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
