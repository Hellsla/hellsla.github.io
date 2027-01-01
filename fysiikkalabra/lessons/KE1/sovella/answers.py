"""KE1 Sovella itsenäisesti: every number of the answers, recomputed from the task data. Prints {"<task>-<part>[-<name>]": value}."""
import json

M = {"H": 1.008, "Li": 6.94, "C": 12.01, "O": 16.00, "Na": 22.99, "Cl": 35.45}
out = {}
out["ke1-s1-c"] = 4.0 / 100 * 2500                                          # g NaOH
out["ke1-s4-c-li"] = round(1.50 * M["Li"], 3); out["ke1-s4-c-na"] = round(1.50 * M["Na"], 3)
for name, m in (("niitit", 12.4), ("a", 231.0), ("b", 158.5), ("c", 96.1)):
    out[f"ke1-s6-b-{name}"] = round(m / 500.0 * 100, 4)
out["ke1-s8-a-nacl"] = round(18.0 / 100 * 40.0, 3); out["ke1-s8-a-vesi"] = round(40.0 - 18.0 / 100 * 40.0, 3)
w = 4.27 / 27.9
out["ke1-s8-b-w"] = round(w * 100, 4); out["ke1-s8-b-c"] = round(4.27 / (M["Na"] + M["Cl"]) / 0.0250, 4)
out["ke1-s8-c"] = round(w * 38.5, 4)
out["ke1-s8-d"] = round((0.180 * 38.5 - w * 38.5) / (1 - 0.180), 4)
print(json.dumps(out))
