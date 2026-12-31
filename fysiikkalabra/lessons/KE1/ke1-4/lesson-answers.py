"""Every number of ke1-4's lesson text and inquiry (python -I lesson-answers.py). Prints {id: value}."""
import json

a = {}
a["kloori-atomimassa"] = 0.758 * 34.969 + 0.242 * 36.966   # natural mix of 35Cl (about 3/4) and 37Cl (about 1/4) = 35.45
a["halogeeni-ulko"] = 17 - 10                              # outer electrons of group 17
a["siirto"] = 56 - 2                                       # electrons of Ba2+ (transfer task)
a["check-2"] = 14 - 10                                     # outer electrons of group 14 (Pb)
a["ca-elektronit"] = 20                                    # worked example: electrons of neutral Ca
print(json.dumps(a, ensure_ascii=False))
