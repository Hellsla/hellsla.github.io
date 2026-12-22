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
# steepest and shallowest lines through every ±2 kPa bar (the method of fy3-13): the slope through two bar ends that
# misses no other bar
E = 2.0
lines = []
for i in range(5):
    for j in range(i + 1, 5):
        for s in (1, -1):
            m = (ps[j] + s * E - (ps[i] - s * E)) / (hs[j] - hs[i]); b = ps[i] - s * E - m * hs[i]
            if all(abs(m * h + b - p) <= E + 1e-9 for h, p in zip(hs, ps)): lines.append((m, b))
(m_lo, b_lo), (m_hi, b_hi) = min(lines), max(lines)
a["exp-3-slope-max"], a["exp-3-slope-min"] = m_hi, m_lo                            # 12,275 and 12,042 kPa/m
a["exp-3-rho-max"], a["exp-3-rho-min"] = m_hi * 1000 / g, m_lo * 1000 / g          # 1251 and 1227 kg/m³
a["exp-3-drho"] = (a["exp-3-rho-max"] - a["exp-3-rho-min"]) / 2                    # 12 kg/m³
a["exp-3-p0-steep"], a["exp-3-p0-shallow"] = b_hi, b_lo                            # 100,6 and 102,5 kPa

print(json.dumps({k: round(v, 6) for k, v in a.items()}))
