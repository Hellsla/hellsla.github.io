"""Every numeric answer in exercises.json for ke1-4 (python -I answers.py). Prints {exercise id: number} as JSON."""
import json

a = {}
a["ke1-4-L1-01"] = 35                          # protons = atomic number read from the tile in the task figure (Br)
a["ke1-4-L1-04"] = 2                           # outer electrons of Sr: group 2, so the group number
a["ke1-4-L1-07"] = 29                          # electrons of a neutral Cu atom = Z
a["ke1-4-L3-01"] = 33 + 1                      # the covered cell between As (33) and Br (35): Z = 34
a["ke1-4-L3-04"] = (28.09 + 118.7) / 2         # Mendeleev-style estimate of Ge from Si and Sn: 73.395 -> 73,40 (measured 72,63)
print(json.dumps(a, ensure_ascii=False))
