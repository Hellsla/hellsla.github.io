"""Every numeric answer in exercises.json for ke1-3: particle counts from the task data. Prints {exercise id: number} as JSON."""
import json

shells = lambda *k: sum(k)
a = {}
a["ke1-3-L1-01"] = 27 - 13                                 # neutrons of 27Al: A - Z
a["ke1-3-L1-02"] = 8 + 8                                   # mass number: Z + N
a["ke1-3-L1-05"] = 5                                       # outer electrons read from the task figure (shells 2, 8, 5)
a["ke1-3-L2-02"] = shells(2, 8, 8, 1) + 20                 # neutral atom: Z = electrons = 19 (potassium), A = 19 + 20
print(json.dumps(a, ensure_ascii=False))
