"""tiekartta.py check: one case per rule E1–E10, E14, E16 on fixed input (work queue 70.1). No network.
Usage: python scripts/test_tiekartta.py. Exit status 1 on any failure."""
import json, pathlib, sys, tempfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import tiekartta as t

fails = 0


def check(name, ok):
    global fails
    print(("ok   " if ok else "FAIL ") + name)
    fails += 0 if ok else 1


def pr(n, state="open", draft=False, merged=None, ref=None):
    return {"number": n, "state": "closed" if state in ("merged", "closed") else "open", "draft": draft,
            "merged_at": merged if state == "merged" else None, "head": {"ref": ref or f"claude/x-{n}"}}


PULLS = [
    pr(1000, "merged", merged="2026-12-05T08:53:00Z", ref="claude/a"),   # 10.53 Helsinki
    pr(1001, "merged", merged="2026-12-06T22:30:00Z", ref="claude/b"),   # 7.12. 00.30 Helsinki
    pr(1002, "closed", ref="claude/c"),
    pr(1003, "open", draft=True, ref="claude/d"),
    pr(1004, "open", ref="claude/e"),
]
APPR = "| 325 | #1 | x | y |\n| 326 | #2 | x | y |\n"


def codes(found):
    return sorted(x.code for x in found)


def q(queue, loki="", pulls=PULLS, appr=APPR):
    p = {x["number"]: x for x in pulls}
    b = {x["head"]["ref"]: x for x in pulls}
    return t.check_queue(queue, loki, appr, p, b)


# E1: called done, GitHub says not merged
check("E1 TEHTY on a closed-unmerged and on an open PR", codes(q("5.1 TEHTY (#1002)\n5.2 yhdistetty #1004\n")) == ["E1", "E1"])
check("two references on one line are judged each by its own words", codes(q("5.1 #1000 TEHTY, #1004 luonnos\n")) == [] and codes(q("5.1 #1004 TEHTY, #1000 luonnos\n")) == ["E1", "E2"])
check("E1 not raised for a merged PR", q("5.1 TEHTY (#1000)\n") == [])
# E2: merged PR called open
check("E2 merged PR called luonnos", codes(q("5.1 luonnos #1000\n")) == ["E2"])
check("E2 'TEHTY (#N; odottaa yhdistämistä)' on an open PR is fine", q("5.1 TEHTY (#1004; odottaa yhdistämistä)\n") == [])
# E3: closed-unmerged called open
check("E3 closed-unmerged PR called työn alla", codes(q("5.1 työn alla #1002\n")) == ["E3"])
# E7
check("E7 unknown PR number", codes(q("5.1 TEHTY (#9999)\n")) == ["E7"])
check("E7 dependency on a step nowhere defined", codes(q("5.1 vasta 9.9:n jälkeen\n")) == ["E7"])
check("E7 dependency on a step defined in the queue or in the log", q("5.1 vasta 5.2:n jälkeen\n5.2 x\n") == [] and q("5.1 Edellyttää 7.3\n", loki="## 7.3 Tehty\n") == [])
check("E7 B row must exist", codes(q("5.1 (B 999)\n")) == ["E7"] and q("5.1 (B 325)\n") == [])
# E8
check("E8 same step id twice", codes(q("5.1 a\n5.1 b\n")) == ["E8"])
check("E8 `rinnakkain` allows the repeat", q("5.1 a rinnakkain\n5.1 b\n") == [])
check("E8 same Varattu branch twice", "E8" in codes(q("5.1 Varattu: claude/d\n5.2 Varattu: claude/d\n")))
check("E8 the template word `Varattu: <haara>` is not a branch", q("Varattu: <haara>\nVarattu: <haara>\n") == [])
# E10 / E14 / E16
check("E10 Arvio without estimator and dates", codes(q("5.1 Arvio: ~2 pv\n")) == ["E10"])
check("E10 dated Arvio is fine", q("5.1 Arvio: 2026-12-12 (koordinaattori 2026-12-08)\n") == [])
check("E10 % and ~ in generated text", codes(t.check_generated_text("a 50 % valmis\nb ~3 pv\nc 1/4\n")) == ["E10", "E10"])
f = q("5.1 Varattu: claude/a\n5.2 TEHTY Varattu: claude/b\n5.3 Varattu: claude/d\n")
check("E14 merged branch without TEHTY is a note, not a failure", codes(f) == ["E14"] and not f[0].fatal)
f = q("x\n" * 201)
check("E16 queue of 200 lines is a note, 199 is not", codes(f) == ["E16"] and not f[0].fatal and q("x\n" * 199) == [])

# the day log: E5, E6, E9
LOG = "### 2026-12-05 (1)\n- 10.53 #1000 a\n### 2026-12-07 (1)\n- 00.30 #1001 b\n"
LP = {x["number"]: x for x in PULLS}
check("clean log (Helsinki times and days) has no finding", t.check_log(LOG, LP) == [])
f = t.check_log(LOG.replace("10.53", "08.53"), LP)
check("E9 UTC time shown as Helsinki time", codes(f) == ["E9"])
f = t.check_log("### 2026-12-05 (2)\n- 10.53 #1000 a\n- 00.30 #1001 b\n", LP)
check("E9 PR under the wrong day, E5 for the day's count", codes(f) == ["E5", "E9"])
f = t.check_log(LOG.replace("2026-12-05 (1)", "2026-12-05 (2)"), LP)
check("E5 header count differs from rows", codes(f) == ["E5"])
f = t.check_log("### 2026-12-05 (1)\n- 10.53 #1000 a\n", LP)
check("E6 merged PR missing from the log", codes(f) == ["E6"])
f = t.check_log("### 2026-12-05 (2)\n- 10.53 #1000 a\n- 10.53 #1000 a\n### 2026-12-07 (1)\n- 00.30 #1001 b\n", LP)
check("E6 a PR twice in the log", "E6" in codes(f))
exc = t.parse_exceptions("# c\nE6\t#1001\tbefore the log began\n")
check("E6 exception row excuses its PR", t.check_log("### 2026-12-05 (1)\n- 10.53 #1000 a\n", LP, exc) == [])
try:
    t.parse_exceptions("E6\t#1\n"); check("exception row without a reason is rejected", False)
except ValueError:
    check("exception row without a reason is rejected", True)
f = t.check_log("no headers here\n", LP)
check("a log without day headers skips E5/E6/E9 with a note", len(f) == 1 and not f[0].fatal)
check("summer time: 2026-07-01T12:00Z is 15.00", t.helsinki("2026-07-01T12:00:00Z").hour == 15)

# the whole command on a temp docs folder, and --pulls
with tempfile.TemporaryDirectory() as tmp:
    d = pathlib.Path(tmp)
    (d / "tyojono.md").write_text("5.1 TEHTY (#1002)\n", encoding="utf-8")
    check("run_check returns the findings of a docs folder", codes(t.run_check(PULLS, d)) == ["E1", "E5"])
    (d / "tyojono.md").write_text("5.1 TEHTY (#1000)\n", encoding="utf-8")
    pj = d / "pulls.json"; pj.write_text(json.dumps(PULLS), encoding="utf-8")
    (d / "tyojono.md").write_text("5.1 TEHTY (#1004)\n", encoding="utf-8")
    t.DOCS = d
    check("main --pulls exits 1 on a failure and 0 on a clean queue", (t.run_check(PULLS, d) and True) and t.main(["check", "--pulls", str(pj)]) == 1)
    (d / "tyojono.md").write_text("5.1 TEHTY (#1000)\n", encoding="utf-8")
    check("main --pulls exits 0 when only notes remain", t.main(["check", "--pulls", str(pj)]) == 0)
    check("run_check with a clean queue has only the log note", [x.fatal for x in t.run_check(PULLS, d)] == [False])

check("E10 Arvio needs an estimator, not only a date", codes(q("5.1 Arvio: 2026-12-12 (2026-12-08)\n")) == ["E10"])
with tempfile.TemporaryDirectory() as tmp2:
    (pathlib.Path(tmp2) / "tyojono.md").write_text("5.1 Varattu: b\n", encoding="utf-8")
    check("E14 branch: an open PR wins over an older closed PR of the same branch", codes(t.run_check([pr(1, "closed", ref="b"), pr(2, "open", ref="b")], pathlib.Path(tmp2))) == ["E5"])
f = t.check_log("### 2026-12-05 (1)\n#### sub\n- 10.53 #1000, #1001 a\n", LP)
check("log: a sub-heading keeps the day, a row may list several PRs", "E5" in codes(f) and not any("count" in x.text for x in f))
sys.exit(1 if fails else 0)
