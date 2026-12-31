"""Every numeric answer in exercises.json for ke1-6, computed from the task data (python -I answers.py).
Readings from the chromatogram figures (figures.py ruler_paper) are the values drawn there. Prints {id: number}."""
import json
a = {}
a["ke1-6-L1-06"] = 3                                   # three separate spots in the figure t-kolme
a["ke1-6-L2-01"] = 3.0 / 8.0                           # Rf: spot 3,0 cm, front 8,0 cm = 0,375
a["ke1-6-L2-02"] = (50.50 - 45.30) / 8.00 * 100        # sand 5,20 g of 8,00 g = 65,0 %
a["ke1-6-L1-08"] = 1.85 / 5.00 * 100                   # sand 1,85 g of 5,00 g = 37,0 %
print(json.dumps(a))
