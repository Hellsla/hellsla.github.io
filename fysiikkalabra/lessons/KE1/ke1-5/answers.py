"""Every numeric answer in exercises.json for ke1-5: counts and readings of the task figures. Prints {id: number}."""
import json

a = {}
a["ke1-5-L1-04"] = len({"single atoms", "element molecules", "compound molecules"})   # three kinds of particle units in figure kolme (two elements)
a["ke1-5-L2-01"] = 31                                                               # flat part of the cooling curve in figure tkayra
assert 0.080 / 0.250 > 0.12 / 0.500                                                  # L2-07: 0.32 g/l in X, 0.24 g/l in Y
print(json.dumps(a, ensure_ascii=False))
