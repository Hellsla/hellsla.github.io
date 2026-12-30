"""Every numeric answer in exercises.json for ke1-4 (python -I answers.py). Prints {exercise id: number} as JSON."""
import json

a = {}
a["ke1-4-L1-01"] = 35                          # protons = atomic number read from the tile in the task figure (Br)
a["ke1-4-L1-04"] = 15 - 10                     # outer electrons of Sb: group 15, so the group number minus ten
a["ke1-4-L1-07"] = 29                          # electrons of a neutral Cu atom = Z
# L3-01 and L3-04 are answered in words; their numbers, recomputed here:
covered_z = 33 + 1                             # the covered cell between As (33) and Br (35)
ge_from_si_sn = (28.09 + 118.7) / 2            # 73.395 u
ge_from_ga_as = (69.72 + 74.92) / 2            # 72.32 u (measured 72.63 u)
assert covered_z == 34 and round(ge_from_si_sn - 72.63, 1) == 0.8 and round(72.63 - ge_from_ga_as, 1) == 0.3
print(json.dumps(a, ensure_ascii=False))
