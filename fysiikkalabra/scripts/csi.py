"""Kiviruukki CSI course base checker (work queue 81.1, B0; plan docs/audits/2026-12-12-csi-suunnittelu/D2 B1, B5, B8).

  python scripts/csi.py check      exit 0 when the base is sound, 1 with every problem named

Three things, nothing else (the units themselves are checked by units.py, the registry by local_courses.py):
  (a) local-courses.json has the row CSI, its status is "pilot", its theme "csi" and its language "fi" (no credits, no
      official goals until the teacher confirms them; the pilot is public from 2026-12-13, B1), and the technical zero test
      csi00-nollakoe sits in a chapter marked "hidden" (it is not on the course page);
  (b) every unit whose course is CSI has an id of the form csi<digits>-<name> (csi00-nollakoe), and a unit folder named
      csi* belongs to the course CSI;
  (c) THE KEY GUARD: the teacher's solution key never reaches the repository, the browser or the site. In every folder
      that belongs to CSI (content/*/units/csi*, csi/, assets/sims/csi/, assets/units/csi/, tyokalut/csi/,
      lessons/units/csi*) and in the CSI row of local-courses.json the check rejects
        - a file whose name contains "avain", "ratkaisu" or "solution" (any case);
        - the text marks "EI REPOON", "AVAIN:" and "ratkaisuavain" (any case) in any text file;
        - a generating script or data file: a *.py or *.csv whose name contains "generoi", "esimerkkidata" or "tarkistus";
        - the string "AVAIN" or "ratkaisuavain" in any JavaScript file (the code a browser loads).
      There is no exception: no file of the course needs these words. Example data is always safe for the student.
The functions take the project root, so test_csi_ei_avainta.py can run them on a planted copy.
"""
import json, os, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(os.environ.get("FYSIIKKALABRA_ROOT") or HERE.parent)
CODE = "CSI"
REGISTRY = "local-courses.json"
UNIT_ID = re.compile(r"csi\d+-[a-z0-9-]+")
NAME_WORDS = ("avain", "ratkaisu", "solution")                      # in a file name, any case
MARKS = (re.compile(r"EI REPOON"), re.compile(r"AVAIN:"), re.compile(r"ratkaisuavain", re.I))   # in any text
GENERATOR_WORDS = ("generoi", "esimerkkidata", "tarkistus")         # in the name of a *.py or *.csv
JS_WORDS = (re.compile(r"AVAIN"), re.compile(r"ratkaisuavain", re.I))   # in a *.js file
GLOBS = ("content/*/units/csi*", "csi", "assets/sims/csi", "assets/units/csi", "tyokalut/csi", "lessons/units/csi*")


def csi_files(root):
    """Every file under the folders that belong to CSI."""
    out = []
    for g in GLOBS:
        for d in sorted(root.glob(g)):
            if d.is_file(): out.append(d)
            elif d.is_dir(): out += sorted(p for p in d.rglob("*") if p.is_file())
    return out


def check_registry(root):
    f = root / REGISTRY
    try: reg = json.loads(f.read_text())
    except (OSError, ValueError) as e: return [f"{REGISTRY}: {e}"]
    row = reg.get(CODE)
    if not isinstance(row, dict): return [f"{REGISTRY}: no row {CODE}"]
    errs = []
    if row.get("status") != "pilot": errs.append(f"{REGISTRY} {CODE}: status is 'pilot' (no credits or official goals until the teacher confirms them), not {row.get('status')!r}")
    if row.get("theme") != "csi": errs.append(f"{REGISTRY} {CODE}: theme is 'csi', not {row.get('theme')!r}")
    if row.get("hidden"): errs.append(f"{REGISTRY} {CODE}: the course is public (no 'hidden', teacher 2026-12-13)")
    for ch in row.get("chapters", []):
        if any(u.get("id") == "csi00-nollakoe" for u in ch.get("units", [])) and not ch.get("hidden"): errs.append(f"{REGISTRY} {CODE}: the chapter of csi00-nollakoe is 'hidden' (the technical zero test is not on the course page)")
    if row.get("language") != "fi": errs.append(f"{REGISTRY} {CODE}: language is 'fi', not {row.get('language')!r}")
    return errs


def check_units(root):
    errs = []
    for f in sorted(root.glob("content/*/units/*/unit.json")):
        uid = f.parent.name
        try: course = json.loads(f.read_text()).get("course")
        except (OSError, ValueError): course = None
        if course == CODE and not UNIT_ID.fullmatch(uid): errs.append(f"{f.relative_to(root)}: a unit of {CODE} has an id csi<digits>-<name> (csi00-nollakoe), not {uid!r}")
        if course != CODE and uid.startswith("csi"): errs.append(f"{f.relative_to(root)}: a folder named csi* belongs to the course {CODE}, not {course!r}")
    return errs


def scan_text(label, text, js=False):
    errs = [f"{label}: the text {m.pattern!r} (the solution key never goes in the repository)" for m in MARKS if m.search(text)]
    if js: errs += [f"{label}: {m.pattern!r} in code a browser loads" for m in JS_WORDS if m.search(text)]
    return errs


def check_key_guard(root):
    errs = []
    for p in csi_files(root):
        rel = p.relative_to(root); name = p.name.lower()
        for w in NAME_WORDS:
            if w in name: errs.append(f"{rel}: the file name contains {w!r}")
        if p.suffix in (".py", ".csv") and any(w in name for w in GENERATOR_WORDS):
            errs.append(f"{rel}: a generating or checking {p.suffix} file (names with {', '.join(GENERATOR_WORDS)}) does not belong to CSI")
        try: text = p.read_text()
        except (OSError, UnicodeDecodeError): continue                  # a picture or other binary: only its name counts
        errs += scan_text(str(rel), text, js=p.suffix == ".js")
    f = root / REGISTRY
    try: row = json.loads(f.read_text()).get(CODE)
    except (OSError, ValueError): row = None
    if row is not None: errs += scan_text(f"{REGISTRY} {CODE}", json.dumps(row, ensure_ascii=False))
    return errs


def check(root=ROOT):
    root = pathlib.Path(root)
    return check_registry(root) + check_units(root) + check_key_guard(root)


def main(argv):
    if argv[1:] != ["check"]:
        print(__doc__); return 2
    errs = check()
    for e in errs: print("FAIL", e)
    print(f"csi.py check: {'FAILED, ' + str(len(errs)) + ' problem(s)' if errs else 'ok'}")
    return 1 if errs else 0


if __name__ == "__main__": sys.exit(main(sys.argv))
