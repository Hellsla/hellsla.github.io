"""KE1 Esimerkkikoe: every number of the answers, recomputed from the task data. Prints {"<task>-<part>": value}."""
import json

M = {"H": 1.008, "C": 12.01, "O": 16.00, "Na": 22.99, "Cl": 35.45, "Ca": 40.08}
out = {}
soda = M["Na"] + M["H"] + M["C"] + 3 * M["O"]
out["ke1-k3-a"] = round(soda, 3); out["ke1-k3-b"] = round(4.20 / soda, 5)
glycerol = 45.0 / 100 * 200.0
out["ke1-k5-a"] = round(glycerol / 1000.0 * 100, 4)
mg = 3 * M["C"] + 8 * M["H"] + 3 * M["O"]
out["ke1-k5-b"] = round(glycerol / mg / (1000.0 / 1.02 / 1000), 4)
out["ke1-k7-b"] = round(20.0 / 100 * 1180 / (M["Ca"] + 2 * M["Cl"]) / 1.00, 4)
print(json.dumps(out))
