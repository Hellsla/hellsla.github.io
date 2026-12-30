"""Every numeric answer in exercises.json for ke1-3: particle counts from the task data. Prints {exercise id: number} as JSON."""
import json

shells = lambda *k: sum(k)
a = {}
a["ke1-3-L1-01"] = 27 - 13                                 # neutrons of 27Al: A - Z
a["ke1-3-L1-02"] = 8 + 8                                   # mass number: Z + N
a["ke1-3-L1-05"] = 5                                       # outer electrons read from the task figure (shells 2, 8, 5)
a["ke1-3-L2-02"] = shells(2, 8, 8, 1) + 20                 # neutral atom: Z = electrons = 19 (potassium), A = 19 + 20
# L3-03 (worded answer): share of boron-11 from the atomic mass 10,81 between the mass numbers 10 and 11
assert abs((10.81 - 10) / (11 - 10) - 0.81) < 1e-9     # about four fifths
print(json.dumps(a, ensure_ascii=False))
