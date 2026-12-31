"""Every numeric answer in exercises.json for ke1-1 (python -I answers.py). All values are invented (keksitty arvo)."""
import json
a = {}
a["ke1-1-L1-08"] = 450 / 1000                          # 450 mg = 0,45 g
a["ke1-1-L2-01"] = int(40 * 48 // 210)                 # aspartame ADI 40 mg/kg (EFSA 2013) * 48 kg = 1920 mg; whole 210 mg glasses: 9
a["ke1-1-L2-02"] = 12 / 100 * 750                      # 12 % of 750 g = 90 g NaOH
print(json.dumps(a))
