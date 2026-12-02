"""Numbers of the inquiry.json for fy1-8, computed from their data (python -I lesson-answers.py); the exercises'
answers are in answers.py. Prints {id: number} as JSON on the last line."""
import json

a = {}
# kertaus: three timings 2,0 s, 2,2 s and 1,8 s; mean = sum / n
t = [2.0, 2.2, 1.8]
a["kertaus-mean"] = sum(t) / len(t)                  # 2,0 s (mistakes: largest 2,2 s, sum 6,0 s, range 0,4 s)
print(json.dumps({k: round(v, 6) for k, v in a.items()}))
