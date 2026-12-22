"""Tests of the YO task index (scripts/yo_index.py, work queue 47.1). Usage: python scripts/test_yo_index.py
No network: the online check gets a fake fetcher whose pages are built from the data itself. Part 1 reads the real
yo/ files; part 2 breaks one thing at a time in a copy and expects the check to name it; part 3 the online check;
part 4 what the build may show (a draft and the made-up example never)."""
import copy, json, pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import yo_index as Y
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:500]}"))
    if not cond: failures.append(name)


KERRAT, ROWS = Y.load()
LESSONS = Y.lesson_ids()

# ---- part 1: the real data -----------------------------------------------------------------------------------------------
err, warn = Y.validate(KERRAT, ROWS, LESSONS)
expect("real data passes the check", not err, err[:5])
expect("17 exams from autumn 2018 to autumn 2026", len(KERRAT) == 17 and KERRAT[0]["id"] == "2018-09-28" and KERRAT[-1]["id"] == "2026-09-22")
expect("every exam task (2-11) has a row", all(any(r["kerta"] == k["id"] and r["tehtava"] == n for r in ROWS) for k in KERRAT for n in range(k["tehtavat"][0], k["tehtavat"][1] + 1)))
expect("rows exist for the audit tasks (2019 spring - 2026 autumn)", sum(1 for r in ROWS if r["kerta"] >= "2019") >= 160)
expect("a draft row has no verified mark and a verified row has a topic and chapters", all((r["tarkistus"]["tila"] != "tarkistettu") or (r["aihe"] and r["luvut"]) for r in ROWS))
expect("a proposed module is never a classification", not any(r.get("ehdotus") and r["luvut"] for r in ROWS))
VER = [r for r in ROWS if r["tarkistus"]["tila"] == "tarkistettu"]
B394 = [r for r in VER if "B 394" in r["tarkistus"].get("toinen", "")]
B541 = [r for r in VER if "B 541" in r["tarkistus"].get("toinen", "")]
B542 = [r for r in VER if "B 542" in r["tarkistus"].get("toinen", "")]
expect("verified rows are only those decided in B 394 (the 67 FY6 pilot rows), B 541 or B 542: each has a topic and chapters, a second reader and a date", len(B394) == 67 and all(all(l.startswith("fy6-") for l in r["luvut"]) for r in B394) and len(B394) + len(B541) + len(B542) == len(VER) and len(B542) == 13 and all(r["aihe"] and r["luvut"] and r["tarkistus"].get("pvm") for r in VER))
expect("rows B 541 names as left out stay drafts: spring 2025 task 7 and spring 2020 task 4 parts 4.2-4.6", all(r["tarkistus"]["tila"] == "luonnos" for r in ROWS if r["id"].startswith("2025-03-21-t7-") or r["id"] in {f"2020-03-26-t4-4.{i}" for i in range(2, 7)}))
expect("rows the teacher kept out stay drafts: the fy6-12 candidate, the open second-reader differences and the A4 row", all(r["tarkistus"]["tila"] == "luonnos" for r in ROWS if r["id"] in ("2018-09-28-t8", "2019-03-15-t9-9.2", "2020-09-29-t3-3.2", "2024-03-27-t6-6.2", "2020-03-26-t11-11.3", "2026-09-22-t6-6.2", "2021-03-26-t11-11.5")))
expect("2020-03 task 9 is shown in fy7-2 (B 542) and not put in fy6-12 (B 394)", all(r["paaluku"] == "fy7-2" and "fy6-12" not in r["luvut"] for r in ROWS if r["id"] == "2020-03-26-t9"))
expect("FY6 pilot: drafts carry a topic and chapters as proposals, 25 tasks split into sub-rows", sum(1 for r in ROWS if r["osa"] != "-") >= 74 and sum(1 for r in ROWS if r["aihe"] and r["luvut"]) >= 68)
expect("no task has both a task-level row and sub-rows", all(not (any(x["osa"] == "-" for x in g) and len(g) > 1) for g in [[x for x in ROWS if x["kerta"] == r["kerta"] and x["tehtava"] == r["tehtava"]] for r in ROWS]))
expect("the build shows only verified rows", all(r["tarkistus"]["tila"] == "tarkistettu" for r in Y.nakyvat(ROWS)))
expect("no row keeps task text: only the keys of the schema", all(set(r) <= Y.schema_keys("rivi")[0] for r in ROWS))
expect("cli check exits 0", subprocess.run([sys.executable, str(HERE / "yo_index.py"), "check"], capture_output=True, text=True).returncode == 0)
expect("cli stats runs", "rivejä %d" % len(ROWS) in subprocess.run([sys.executable, str(HERE / "yo_index.py"), "stats"], capture_output=True, text=True).stdout)


# ---- part 2: the check names what is broken ------------------------------------------------------------------------------
def broken(label, want, mut):
    k, r = copy.deepcopy(KERRAT), copy.deepcopy(ROWS)
    mut(k, r)
    e, _ = Y.validate(k, r, LESSONS)
    expect(f"check names: {label}", any(want in x for x in e), e[:3])


# a whole-task draft of a 15 p. task: picked by what it is, not by its place in the file (rows get split into parts over time)
def row(r): return next(x for x in r if x["osa"] == "-" and x["tarkistus"]["tila"] == "luonnos" and x["kerta"] >= "2019-03-16" and x["tehtava"] <= 8)
broken("a wrong HTML link pattern", "HTML-linkin malli", lambda k, r: k[10].update(linkki="https://example.org/x"))
broken("a link whose date differs from the id", "ei vastaa id", lambda k, r: k[10].update(linkki=k[11]["linkki"]))
broken("a wrong PDF link", "PDF-linkin malli", lambda k, r: k[1].update(linkki="https://info.ylioppilastutkinto.fi/x.pdf"))
broken("a PDF link of the wrong season", "vuosi/kausi", lambda k, r: k[1].update(linkki=k[2]["linkki"]))
broken("an anchor not in the allowed set", "ankkuri", lambda k, r: k[12].update(ankkuri="nr-{n}"))
broken("exams out of order", "nousevassa", lambda k, r: k.reverse())
broken("a row of an unknown exam", "ei ole kerrat.json", lambda k, r: row(r).update(kerta="1999-01-01"))
broken("a task number outside the exam", "ei ole kerran", lambda k, r: row(r).update(tehtava=40))
broken("a wrong row id", "id pitäisi olla", lambda k, r: row(r).update(id="x"))
broken("a duplicate id", "kahdesti", lambda k, r: r.append(copy.deepcopy(r[0])))
broken("a link that is not the exam's anchor", "linkki ei ole", lambda k, r: row(r).update(linkki="https://example.org/"))
broken("points that differ from the structure", "pisteet 20 ≠", lambda k, r: row(r).update(pisteet=20))
broken("an unknown chapter", "ei ole curriculum.json", lambda k, r: row(r).update(luvut=["fy99-1"]))
broken("a state outside the three", "tarkistus.tila", lambda k, r: row(r).update(tarkistus={"tila": "valmis"}))
broken("an unknown field", "tuntematon kenttä", lambda k, r: row(r).update(vastaus="x"))
broken("a task with no row", "puuttuu rivi", lambda k, r: r.remove(row(r)))
broken("a topic that is a question", "kysymys", lambda k, r: row(r).update(aihe="Mikä on kiihtyvyys?"))
broken("a topic with a number", "numero", lambda k, r: row(r).update(aihe="liike kolmella eri tavalla 12"))
broken("a topic that is too long", "yli 12 sanaa", lambda k, r: row(r).update(aihe=" ".join(["sana"] * 13)))
broken("an old curriculum row without its difference", "ero", lambda k, r: row(r).update(ops="lops2016-ero"))
broken("a verified row without topic, chapter and second reader", "tarkistettu rivi", lambda k, r: row(r).update(tarkistus={"tila": "tarkistettu"}))
broken("the made-up example", "kuvitteellinen", lambda k, r: r.append({"id": "KUVITTEELLINEN-esim", "kerta": "KUVITTEELLINEN"}))
broken("a part without its siblings' points", "osien pisteet", lambda k, r: (r.__setitem__(slice(0, 1), [dict(copy.deepcopy(r[0]), id=r[0]["kerta"] + "-t2-a", osa="a", pisteet=5), dict(copy.deepcopy(r[0]), id=r[0]["kerta"] + "-t2-b", osa="b", pisteet=5)])))
broken("a part next to a whole-task row", "osa=-", lambda k, r: r.append(dict(copy.deepcopy(row(r)), id=row(r)["id"] + "-a", osa="a")))

# ---- part 3: the online check against a fake site -------------------------------------------------------------------------
def site():
    pages = {}
    for k in KERRAT:
        rs = [r for r in ROWS if r["kerta"] == k["id"]]
        if k["tyyppi"] == "html":
            if k["ankkuri"] == "{n}":
                body = "".join(f'<div id="{r["tehtava"]}"><h3 class="exam-question-title"><strong class="n">{r["tehtava"]}. </strong> <span lang="fi-FI">{r["nimi"]}</span> <span class="e-score e-nowrap">{r["pisteet"]} p.</span></h3></div>' for r in rs)
            else:
                body = "".join(f'<li data-list-number="{r["tehtava"]}." class="x"><span><a href="#question-nr-{r["tehtava"]}"><span> <span lang="fi-FI">{r["nimi"]}</span> </span></a></span><span class="s">{r["pisteet"]} p.</span></li><i id="question-nr-{r["tehtava"]}"></i>' for r in rs)
            pages[k["linkki"]] = body.encode()
        else:
            pages[k["linkki"]] = "\n".join(f'{r["tehtava"]}. {r["nimi"]} ({r["pisteet"]} p.)' for r in rs).encode()
    for k in KERRAT:
        if k.get("vara"): pages[k["vara"]] = b"ok"
    return pages


def online(mut=None):
    pages = site()
    if mut: mut(pages)
    return Y.check_online(KERRAT, ROWS, fetcher=lambda u: (200, pages[u]) if u in pages else (404, b""), pdftotext=lambda b: b.decode())[0]


expect("online check passes against a faithful site", online() == [], online()[:3])
first_html = next(k for k in KERRAT if k["tyyppi"] == "html" and k["ankkuri"] == "{n}")
second_html = next(k for k in KERRAT if k["tyyppi"] == "html" and k["ankkuri"] != "{n}")
first_pdf = next(k for k in KERRAT if k["tyyppi"] == "pdf")
expect("online names a wrong task name", any("nimi" in x for x in online(lambda p: p.update({second_html["linkki"]: p[second_html["linkki"]].replace(b"Sulkapallo", b"Muu").replace(b"Pirttikoski", b"Muu")}))))
expect("online names wrong points", any("pisteet" in x for x in online(lambda p: p.update({first_pdf["linkki"]: p[first_pdf["linkki"]].replace(b"(15 p.)", b"(14 p.)", 1)}))))
expect("online names a missing anchor", any("ankkuri" in x for x in online(lambda p: p.update({second_html["linkki"]: p[second_html["linkki"]].replace(b'id="question-nr-4"', b"")}))))
expect("online names a page that is gone", any("404" in x for x in online(lambda p: p.pop(first_html["linkki"]))))
expect("online names a task the exam has but the data lacks", any("puuttuu" in x or "rakenne" in x for x in online(lambda p: p.update({first_pdf["linkki"]: p[first_pdf["linkki"]] + "\n12. Ylimääräinen (15 p.)".encode()}))))
expect("online names a broken fallback link", any("vara" in x for x in online(lambda p: [p.pop(k["vara"], None) for k in KERRAT if k.get("vara")])))
calls = []
pages = site()
Y.check_online(KERRAT, ROWS, fetcher=lambda u: (calls.append(u), (200, pages[u]))[1], pdftotext=lambda b: b.decode())
expect("each exam page is fetched once", len([c for c in calls if c in {k["linkki"] for k in KERRAT}]) == 17, len(calls))

# ---- part 4: what the build may show ---------------------------------------------------------------------------------------
good = dict(copy.deepcopy(ROWS[0]), aihe="virtapiirin jännite ja virta", luvut=["fy6-3"], paaluku="fy6-3", tarkistus={"tila": "tarkistettu", "toinen": "s2", "pvm": "2026-12-04"})
fict = dict(copy.deepcopy(good), id="KUVITTEELLINEN-esim", kerta="KUVITTEELLINEN")
draft = dict(copy.deepcopy(good), id="d")
draft["tarkistus"] = {"tila": "luonnos"}
shown = Y.nakyvat([good, fict, draft, next(x for x in ROWS if x["tarkistus"]["tila"] == "luonnos")])
expect("only verified rows are shown, never a draft or the made-up example", shown == [good], shown)
k, r = copy.deepcopy(KERRAT), copy.deepcopy(ROWS)
r[0].update(good, id=ROWS[0]["id"])
e, _ = Y.validate(k, r, LESSONS)
expect("a fully verified row passes the check", not [x for x in e if ROWS[0]["id"] in x], e[:3])

# ---- part 4b: the chapter block (work queue 47.4) ------------------------------------------------------------------------------
import html as _html
from i18n import t as _T
esc = lambda x: _html.escape(str(x), quote=True)
def vrow(i, kerta, tehtava, osa, luvut, aihe="aihe " + "x", **kw):
    return dict(copy.deepcopy(ROWS[0]), id=f"v{i}", kerta=kerta, tehtava=tehtava, osa=osa, aihe=aihe, luvut=luvut, nimi="SALAINEN NIMI", pisteet=77,
                tarkistus={"tila": "tarkistettu", "toinen": "s2", "pvm": "2026-12-13"}, **kw)
vk = [k["id"] for k in KERRAT]
vrows = [vrow(i, vk[-1 - i], 6, "6.3", ["fy6-4"]) for i in range(8)]              # eight verified rows in fy6-4
vrows += [vrow(20, vk[-1], 4, "4.2", ["fy6-3", "fy6-6"]), vrow(21, vk[-2], 5, "b", ["fy6-6"]), vrow(22, vk[-3], 7, "-", ["fy6-6"], ops="lops2016-ero")]
vrows += [dict(vrows[0], id="d1", tarkistus={"tila": "luonnos"}), dict(vrows[0], id="KUVITTEELLINEN-1", kerta="KUVITTEELLINEN")]
sel = Y.rows_for_lesson("fy6-4", vrows, KERRAT)
expect("a chapter shows at most six rows, newest exam first", len(sel) == 6 and [r["kerta"] for r in sel] == sorted((r["kerta"] for r in sel), reverse=True) and sel[0]["kerta"] == vk[-1], [r["id"] for r in sel])
expect("a row with several chapters is shown only in the last of them", [r["id"] for r in Y.rows_for_lesson("fy6-6", vrows, KERRAT)] == ["v20", "v21"] and not any(r["id"] == "v20" for r in sel) and not Y.rows_for_lesson("fy6-3", vrows, KERRAT))
expect("an old-curriculum row that differs is left out; drafts and the made-up row never shown", all(r["id"] not in ("v22", "d1", "KUVITTEELLINEN-1") for lid in ("fy6-4", "fy6-6") for r in Y.rows_for_lesson(lid, vrows, KERRAT)))
orig_load = Y.load
Y.load = lambda root=None: (KERRAT, vrows)
try:
    blk = Y.lesson_block("fy6-4", _T, esc)
    empty = Y.lesson_block("fy6-5", _T, esc)
    blk6 = Y.lesson_block("fy6-6", _T, esc)
finally:
    Y.load = orig_load
expect("a chapter without verified rows gets no block and no text", empty == "")
expect("the block is a closed details with six one-link rows opening in a new tab", blk.startswith("<details") and " open" not in blk.split(">")[0] and blk.count('<a class="yo-row"') == 6 and blk.count('target="_blank" rel="noopener noreferrer"') == 6)
expect("the block shows only reference, own topic and the approved texts", "SALAINEN NIMI" not in blk and "77" not in blk and "Näin tätä on kysytty YO-kokeessa" in blk and "Avaa YTL:n sivulla" in blk and "Yritä ensin itse" in blk, blk[:400])
expect("no aria-label hides the Finnish topic's language from a screen reader", "aria-label" not in blk and 'class="visually-hidden">Avaa YTL' in blk and 'class="yo-topic" lang="fi"' in blk)
expect("reference reads season, year and task number; a letter part follows its task", "Syksy 2026 · tehtävä 6.3" in blk and "tehtävä 5b" in blk6, blk6[:900])
expect("every link is to the exam's own page", all(h.startswith("https://") and "ylioppilastutkinto.fi" in h for h in __import__("re").findall(r'href="([^"]+)"', blk)))

# ---- part 5: the weekly workflow's script (scripts/yo_linkit.sh, work queue 47.2): a failure fails the run with a report -----------
import os, subprocess, tempfile
def linkit(cmd):
    with tempfile.TemporaryDirectory() as d:
        summ = pathlib.Path(d) / "summary.md"
        p = subprocess.run(["bash", str(pathlib.Path(__file__).resolve().parent / "yo_linkit.sh"), str(pathlib.Path(d) / "raportti")],
                           env=dict(os.environ, YO_CHECK_CMD=cmd, GITHUB_STEP_SUMMARY=str(summ)), capture_output=True, text=True)
        rep = (pathlib.Path(d) / "raportti" / "raportti.md").read_text()
        return p.returncode, rep, summ.read_text()
rc, rep, summ = linkit("echo 'FAIL kerta 2019-03-20: https://x palautti 404'; echo 'PASS'; exit 1")
expect("a broken link fails the run", rc == 1, rc)
expect("the report names the broken link and is in the step summary", "404" in rep and "VIRHE" in rep and rep.strip() == summ.strip(), rep)
rc, rep, _ = linkit("echo 'WARN kerralta puuttuu vara-linkki'; echo 'PASS: 17 kertaa'; exit 0")
expect("warnings alone do not fail the run", rc == 0 and "kunnossa" in rep and "varoituksia: 1" in rep, (rc, rep))

print("\n" + ("ALL PASS" if not failures else f"{len(failures)} FAILED: " + ", ".join(failures)))
sys.exit(1 if failures else 0)
