"""python3 tarkista.py   for every unit file: is each formula of the map in the unit's own text (unit.md), in the same form?
Compared without spaces, thin spaces and braces; a formula not found is listed, to be checked by hand."""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import render
norm = lambda s: re.sub(r"\\[,;!: ]|\\tfrac|\\dfrac|\\frac|\\left|\\right|\\cdot|[{}\s~&]", lambda m: "/" if "frac" in m.group() else "", s)
for path in sorted(glob.glob(os.path.join(HERE, "fy9-*.py"))):
    uid = os.path.basename(path)[:-3]; mod = render.load(uid)
    md = norm(open(os.path.join(HERE, "..", "..", "..", "content", "fi", "units", uid, "unit.md")).read())
    miss = []
    for m in mod.MAINS:
        for f in [m.get("f")] + [b.get("f") for br in m["branches"] for b in br["boxes"]]:
            if f and norm(f) not in md: miss.append(f)
    print(f"{uid}: {len(miss)} kaavaa ei löydy sellaisenaan" + "".join(f"\n    {f}" for f in miss))
