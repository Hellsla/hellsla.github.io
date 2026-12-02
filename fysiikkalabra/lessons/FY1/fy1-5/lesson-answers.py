"""Numbers of the lesson text and inquiry.json for fy1-5, computed from their data (python -I lesson-answers.py); the
exercises' answers are in answers.py. Same model and symbols as there. Prints {id: number} as JSON on the last line."""
import json

a = {}
# Worked example, unit step: v = 15,341 km/s -> km/day -> AU/day
AU = 149_597_870.7
a["lesson-v-km-day"] = 15.341 * 86_400              # 1 325 462 km/day
a["lesson-v-au-day"] = 15.341 * 86_400 / AU         # 0,0088602 AU/day
# Stop-and-think: position falls from 12 m at 0 s to 4,0 m at 4,0 s
a["lesson-stop-slope"] = (4.0 - 12) / 4.0           # -2,0 m/s; speed |v| = 2,0 m/s
# inquiry.json "aineisto": example measurement, example data (not a real experiment)
pts = [(0, 0.4), (1, 0.9), (2, 1.5), (3, 1.9), (4, 2.5), (5, 2.8)]
a["inq-aineisto-v-eye"] = (2.8 - 0.9) / (5.0 - 1.0)  # 0,475 -> about 0,5 m/s (by eye from 1,0 s and 5,0 s)
tm, sm = sum(t for t, _ in pts) / 6, sum(s for _, s in pts) / 6
k = sum((t - tm) * (s - sm) for t, s in pts) / sum((t - tm) ** 2 for t, _ in pts)   # least squares 0,49 m/s
a["inq-aineisto-v-fit"] = k
a["inq-aineisto-s0-fit"] = sm - k * tm              # 0,44 m -> about 0,4 m
for t, s in pts[1:]:
    a[f"inq-aineisto-ratio-{t}"] = s / t            # 0,90; 0,75; 0,63; 0,62; 0,56 m/s: decreasing, so s is not proportional to t
print(json.dumps({k_: round(v, 6) for k_, v in a.items()}))
