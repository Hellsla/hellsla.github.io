"""python3 tarkista.py   for every unit file: is each formula of the map in the unit's own text (unit.md), in the same form?
Compared without spaces, thin spaces and braces. A formula that is not found is listed. A unit file names the ones that
differ on purpose in POIKKEAMAT = {formula: why}: the teacher's corrections of 2026-12-15 and forms the unit only derives.
python3 tarkista.py --md   also writes poikkeamat.md: those formulas with their reasons, map by map."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
norm = lambda s: re.sub(r"\\[,;!: ]|\\tfrac|\\dfrac|\\frac|\\left|\\right|\\cdot|\\displaystyle|[{}\s~&]", lambda m: "/" if "frac" in m.group() else "", s)
bad = 0; rows = []
for uid in K.ORDER:
    mod = render.load(uid); known = getattr(mod, "POIKKEAMAT", {})
    md = norm(open(os.path.join(HERE, "..", "..", "..", "content", "fi", "units", uid, "unit.md")).read())
    fs = [f for m in mod.MAINS for f in K.flist(m.get("f")) + [x for br in m["branches"] for b in br["boxes"] for x in K.flist(b.get("f"))]]
    miss = [f for f in fs if norm(f) not in md]; new = [f for f in miss if f not in known]; bad += len(new)
    stale = [f for f in known if f not in fs]
    if known: rows += [f"\n## {K.ORDER.index(uid) + 1} {K.TITLES[uid]} (`{uid}`)\n", "| Kartassa | Miksi eri kuin jakson tekstissä |", "|---|---|"] + [f"| ${f.replace('|', chr(92) + 'vert ')}$ | {known[f]} |" for f in fs if f in known]
    print(f"{uid}: {len(fs)} kaavaa, {len(fs) - len(miss)} jakson tekstissä sellaisenaan, {len(miss) - len(new)} nimettyä poikkeamaa, {len(new)} selittämätöntä"
          + "".join(f"\n    ? {f}" for f in new) + "".join(f"\n    (POIKKEAMAT: ei enää kartassa: {f})" for f in stale))
if "--md" in sys.argv:
    head = ("# FY9-käsitekartat: kaavat, jotka on kirjoitettu toisin kuin jakson tekstissä\n\nKoneellisesti koottu (`python3 tarkista.py --md`) "
            "karttojen tiedostoista (`POIKKEAMAT`). Kaikki muut karttojen kaavat ovat jakson tekstissä (`content/fi/units/<jakso>/unit.md`) samassa muodossa. "
            "Jaksojen tekstejä ei ole muutettu.")
    open(os.path.join(HERE, "poikkeamat.md"), "w").write("\n".join([head] + rows) + "\n")
sys.exit(1 if bad else 0)
