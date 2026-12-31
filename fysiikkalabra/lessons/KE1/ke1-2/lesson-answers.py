"""Numbers of the ke1-2 lesson text and inquiry (python -I lesson-answers.py). Source values: Kemianteollisuus ry,
charts of 23.6.2026 (statistics: Customs), exports of 2025."""
import json
out = {}
shares = [33, 29, 20, 7, 5, 4, 1, 1]
out["shares_sum"] = sum(shares)          # 100
out["oil_and_basic"] = shares[0] + shares[1]   # 62
print(json.dumps(out))
