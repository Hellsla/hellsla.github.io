"""Numbers of the inquiry.json of fy3-9, computed from their data (python -I lesson-answers.py); the exercises' answers
are in answers.py. Prints {id: number} as JSON on the last line."""
import json

a = {}
# check-c2: a rigid bottle of air warms from 7 °C to 35 °C: p2/p1 = T2/T1 (kelvins)
T1, T2 = 7 + 273.15, 35 + 273.15                          # 280,15 K and 308,15 K
a["inq-c2-suhde"] = T2 / T1                               # 1,0999 -> about 10 %
a["inq-c2-prosentti"] = (T2 / T1 - 1) * 100               # 9,99 %
a["inq-c2-celsius-suhde"] = 35 / 7                        # mistake: ratio of the Celsius values = 5
a["inq-c2-28"] = (T2 - T1) / T1 * 100                     # mistake 28 % from 28 degrees: the true relative change is 9,99 %
# kertaus: bag side 0,020 m², air pressure 101 kPa
a["kertaus-F"] = 101e3 * 0.020                       # 2020 N -> 2,0 kN (mistakes: 2,0 N, 5,1 MN = p / A)
a["kertaus-jako"] = 101e3 / 0.020

# exit question: gas at constant pressure, 7 °C -> 35 °C (B 1169)
a["exit-V2"] = 2.00 * (35 + 273.15) / (7 + 273.15)     # 2,20 l
a["exit-V2-celsius"] = 2.00 * 35 / 7                     # mistake: 10 l

print(json.dumps({k: round(v, 6) for k, v in a.items()}))
