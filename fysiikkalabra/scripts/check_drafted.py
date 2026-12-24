"""A unit that is reviewed on main must not become a draft (work queue 103.3; a branch of lesson slides once staled en/fy6-15 and
en/fy5-16 and no check said so).

  python scripts/check_drafted.py <base fysiikkalabra/> [<head fysiikkalabra/>]     exit 1 when a unit reviewed in base is not in head
  python scripts/check_drafted.py --states <fysiikkalabra/>                         the reviewed state of every unit there, as JSON

Both trees are judged by their own scripts and their own content, so a change to the hashing or to a review rule that stales a
unit is found too. A unit is every part the review gate concerns, in every language: a lesson and its exercise set, an
investigation, a TVT guide, a course unit, a Sovella set, an example exam, a FY9 task bank and a routine template. A unit that
is gone from head is not this check's matter (scripts/check_site_removals.py). Base is a git checkout with history (a worktree):
carried reviews are re-read from it."""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parents[1]


def states(root):
    """{"kind lang id part": state} of every unit under `root`, computed by the scripts under `root`."""
    sys.path.insert(0, str(pathlib.Path(root).resolve() / "scripts"))
    import courses, i18n, pankki, reviews, rutiini_sivu, units
    out = {f"{kind} {lang} {iid} {part}": st()["state"] for kind, lang, iid, part, _, st in reviews._baseline_items()}
    for lang in units.languages():
        out.update({f"unit {lang} {u} -": units.status(u, lang)["state"] for u in units.ids(lang)})
    out.update({f"pankki fi {u} -": pankki.status(u)["state"] for u in pankki.units_with_bank()})
    for code in courses.curriculum():
        out.update({f"rutiini fi {t['id']} -": rutiini_sivu.status(code, t["id"])["state"] for t, _ in rutiini_sivu.templates(code)})
    return out


def states_of(root):
    r = subprocess.run([sys.executable, str(HERE), "--states", str(root)], capture_output=True, text=True, cwd=root)
    if r.returncode: sys.exit(f"check_drafted: the states of {root} could not be computed:\n{r.stdout}{r.stderr}")
    return json.loads(r.stdout.strip().splitlines()[-1])


def drafted(base, head):
    """[(unit, state in head)] of the units reviewed in `base` that `head` still has but no longer counts as reviewed."""
    return sorted((k, head[k]) for k, v in base.items() if v == "reviewed" and k in head and head[k] != "reviewed")


def main(argv):
    if argv[:1] == ["--states"]:
        print(json.dumps(states(argv[1]))); return 0
    if not argv: sys.exit(__doc__)
    base, head = states_of(argv[0]), states_of(argv[1] if len(argv) > 1 else ROOT)
    if not base or not head: sys.exit("check_drafted: no unit found: nothing was checked")
    bad = drafted(base, head)
    for k, s in bad:
        kind, lang, iid, part = k.split(" ")
        print(f"::error::{lang} {kind} {iid}{' exercises' if part == 'exercises' else ''}: reviewed on the base, {s} now")
    n = sum(v == "reviewed" for v in base.values())
    print(f"FAILED: {len(bad)} unit(s) reviewed on the base are no longer reviewed (python scripts/reviews.py status|scope|carry, "
          f"or a new review)" if bad else f"OK: all {n} units reviewed on the base are still reviewed ({len(head)} units now)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
