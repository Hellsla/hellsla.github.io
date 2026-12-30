"""Every number of ke1-3's lesson text and inquiry (python -I lesson-answers.py). Prints {id: value}."""
import json

a = {}
a["atomi-herne-stadion"] = 100 / 0.005                     # analogy: nucleus 5 mm, stadium 100 m: ratio 20 000 (order of magnitude of atom/nucleus)
a["na-neutronit"] = 23 - 11                                # example a: neutrons of 23Na
a["na-elektronit"] = 11 - 0                                # example a: electrons of the neutral atom
a["ca2-elektronit"] = 20 - 2                               # example b: electrons of Ca2+
a["siirto"] = 17 - (-1)                                    # electrons of Cl- (transfer task)
a["check-2"] = 37 - 17                                     # neutrons of 37Cl
a["k-shell-max"] = 2 * 1 ** 2                              # 2n^2
a["l-shell-max"] = 2 * 2 ** 2
a["m-shell-max"] = 2 * 3 ** 2
a["n-shell-max"] = 2 * 4 ** 2
print(json.dumps(a, ensure_ascii=False))
