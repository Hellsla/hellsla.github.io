"""Every numeric answer in exercises.json for ke1-5: counts and readings of the task figures. Prints {id: number}."""
import json

a = {}
a["ke1-5-L1-04"] = len({"single atoms", "element molecules", "compound molecules"})   # three kinds of particle units in figure kolme
a["ke1-5-L2-01"] = 31                                                               # flat part of the cooling curve in figure tkayra
print(json.dumps(a, ensure_ascii=False))
