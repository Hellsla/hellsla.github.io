"""Numbers of the inquiry.json of fy3-4, computed from their data (python -I lesson-answers.py); the exercises' answers
are in answers.py. Prints {id: number} as JSON on the last line."""
import json

g = 9.81                                   # m/s²
a = {}
# kertaus: weight of a 3000 kg water column
a["kertaus-G"] = 3000 * g                             # 29 430 N -> about 29 kN
a["kertaus-jako"] = 3000 / g                          # mistake: 305,8 -> 306 N

# exp-3: the straight line through the five scattered pressures of the exported file (scripts/export_noise.py, work queue 52.2)
hs, ps = [4, 8, 12, 16, 20], [151.7, 196.8, 246.6, 296.2, 345.3]
mh, mp = sum(hs) / 5, sum(ps) / 5
sxx = sum((h - mh) ** 2 for h in hs)                  # 160 m²
a["exp-3-slope"] = sum((h - mh) * (p - mp) for h, p in zip(hs, ps)) / sxx          # 12,165 kPa/m
a["exp-3-intercept"] = mp - a["exp-3-slope"] * mh                                  # 101,34 kPa
a["exp-3"] = a["exp-3-slope"] * 1000 / g                                           # 1240 kg/m³
worst = max(abs(p - a["exp-3-slope"] * h - a["exp-3-intercept"]) for h, p in zip(hs, ps))   # 1,86 kPa
a["exp-3-dslope"] = worst / sxx ** 0.5                                             # 0,15 kPa/m
a["exp-3-drho"] = a["exp-3-dslope"] * 1000 / g                                     # 15 kg/m³
a["exp-3-dp0"] = worst * (1 / 5 + mh ** 2 / sxx) ** 0.5                            # 2,0 kPa
a["exp-3-mistake-mg"] = a["exp-3-slope"] * g                                       # 119

print(json.dumps({k: round(v, 6) for k, v in a.items()}))
