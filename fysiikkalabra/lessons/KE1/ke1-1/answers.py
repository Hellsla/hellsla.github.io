"""Every numeric answer in exercises.json for ke1-1 (python -I answers.py). All values are invented (keksitty arvo)."""
import json
a = {}
a["ke1-1-L1-08"] = 450 / 1000                          # 450 mg = 0,45 g
a["ke1-1-L2-01"] = 6.0 * 45                            # ADI 6,0 mg/kg * 45 kg = 270 mg
a["ke1-1-L2-02"] = 12 / 100 * 750                      # 12 % of 750 g = 90 g NaOH
print(json.dumps(a))
