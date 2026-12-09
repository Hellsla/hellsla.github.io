"""Luvut: the page /luvut, whose numbers are counted in the build from the sources (work queue 73.1, teacher 2026-12-09, B 334:
"tee sivu joka päivittää ruukkilab.fi/luvut tehtävien lkm ja luokittelut"). Nothing on it is typed by hand: every number is a
count of what the site publishes (a lesson whose three reviews are current, its exercise set as the page shows it, a reviewed
Sovella set, a reviewed FY9 unit) or, in a separate line, of what is written but not published yet.

Finnish only (the texts are here, not in lang/): the build writes site/luvut.html for the source language alone and nothing links
to it (General UI line: no link in the menu or on the front page without the teacher's word). No request, no tracking, no student data.

  python scripts/luvut.py          print the counts and the page's text
  gather() reads the sources; compute(data) counts; body(stats) renders. A test (test_luvut.py) gives compute() a fixture.
"""
import datetime, html, json, os, re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses, i18n, valmentaja, practice

PAGE = "luvut.html"
TITLE = "Luvut"
SOURCE_NOTE = "Luvut lasketaan rakennuksessa sisällön lähteistä."
COURSES = [c for c in ("FY1", "FY2", "FY3", "FY4", "FY5", "FY6", "FY7", "FY8")]
LEVELS = ("1", "2", "3")
KINDS = (("data", "aineisto"), ("graph", "kuvaaja"), ("experiment", "koe"), ("error", "virheanalyysi"),
         ("concept", "käsite"), ("reasoning", "perustelu"), ("model", "malli"))
FY9_TYPES = (("choice", "Valinta"), ("numeric", "Lasku"), ("interpret", "Tulkinta"), ("explain", "Selitys"), ("long", "Pitkä"))
COMP_ORDER = ("concept", "math", "graph", "experiment", "communication", "transfer")
COMP_NAMES = {"concept": "Käsitteellinen ymmärrys", "math": "Matemaattinen ratkaisu", "graph": "Kuvaajat ja aineiston analyysi",
              "experiment": "Kokeellinen päättely", "communication": "Fysikaalinen selittäminen", "transfer": "Mallin valinta ja soveltaminen"}


def esc(s): return html.escape(str(s), quote=True)


def n(x):
    """A count with a no-break space between thousands (2 618 → 2 618)."""
    return f"{x:,}".replace(",", " ")


# ---- reading the sources --------------------------------------------------------------------------------------------

def today():
    """The build's date: SOURCE_DATE_EPOCH when set (a reproducible build), else the day of the build."""
    e = os.environ.get("SOURCE_DATE_EPOCH")
    d = datetime.datetime.fromtimestamp(int(e), datetime.timezone.utc).date() if e else datetime.date.today()
    return f"{d.day}.{d.month}.{d.year}"


def gather(states=None, unit_pub=None):
    """The raw facts from the repository, in the form compute() takes. `states` is {lesson id: review status} when the build
    already has it; a lesson is on the site when its state is not draft and lesson.md and exit-ticket.json are there (build.py's
    own rule), and its exercise set is the one reviews.published_exercises gives (the working tree, or the last reviewed commit)."""
    from reviews import status as review_status, published_exercises
    lessons = []
    for folder in courses.lessons(lang=i18n.SOURCE):
        meta = json.loads((folder / "meta.json").read_text())
        if meta["course"] not in COURSES: continue
        rs = (states or {}).get(meta["id"]) or review_status(folder)
        written = (folder / "lesson.md").exists() and (folder / "exit-ticket.json").exists()
        if written and rs["state"] != "draft":
            src = published_exercises(folder)
            text = src.read(courses.lesson_rel(folder, "exercises.json")) if src else None
        else:
            f = courses.lesson_file(folder, "exercises.json")
            text = f.read_text() if f.exists() else None
        lessons.append({"course": meta["course"], "id": meta["id"], "written": written, "published": written and rs["state"] != "draft",
                        "exercises": json.loads(text) if text else None})
    sovella = []
    for code in practice.courses_with(i18n.SOURCE):
        if code not in COURSES: continue
        sovella.append({"course": code, "tasks": len(practice.load(code, i18n.SOURCE)["tasks"]),
                        "published": practice.status(code, i18n.SOURCE)["state"] == "reviewed"})
    index = valmentaja.build(i18n.SOURCE, unit_pub)
    all_units = valmentaja.fy9_units(i18n.SOURCE)
    fy9 = {"units": index["units"], "tasks": index["tasks"], "written_units": len(all_units)}
    return {"lessons": lessons, "sovella": sovella, "fy9": fy9, "date": today()}


# ---- counting -------------------------------------------------------------------------------------------------------

def _count_exercises(sets):
    """{levels: {1,2,3}, kinds: {kind: n}, with_kind, total} of exercise sets ({levelN: [exercise]})."""
    out = {"levels": {l: 0 for l in LEVELS}, "kinds": {k: 0 for k, _ in KINDS}, "with_kind": 0, "total": 0}
    for ex in sets:
        for lvl, items in (ex or {}).items():
            for e in items:
                out["levels"][lvl[-1]] = out["levels"].get(lvl[-1], 0) + 1
                out["total"] += 1
                ks = e.get("kind") or []
                if ks: out["with_kind"] += 1
                for k in ks: out["kinds"][k] = out["kinds"].get(k, 0) + 1
    return out


def _primary_long(comp):
    """The primary competency of a long task: the one with most rubric points, a tie going to the framework's order."""
    return max(comp, key=lambda c: (comp[c], -COMP_ORDER.index(c) if c in COMP_ORDER else -99)) if comp else None


def compute(data):
    """All the numbers of the page from gather()'s facts. Pure: the same facts give the same numbers."""
    per, wr = {}, {}
    for c in COURSES:
        pub = [l for l in data["lessons"] if l["course"] == c and l["published"]]
        unp = [l for l in data["lessons"] if l["course"] == c and l["written"] and not l["published"]]
        per[c] = {"chapters": len(pub), "ex": _count_exercises(l["exercises"] for l in pub),
                  "sovella": sum(s["tasks"] for s in data["sovella"] if s["course"] == c and s["published"])}
        wr[c] = {"chapters": len(unp), "ex": _count_exercises(l["exercises"] for l in unp)["total"],
                 "sovella": sum(s["tasks"] for s in data["sovella"] if s["course"] == c and not s["published"])}
    tot = {"chapters": sum(p["chapters"] for p in per.values()), "sovella": sum(p["sovella"] for p in per.values()),
           "ex": _count_exercises(l["exercises"] for l in data["lessons"] if l["published"] and l["course"] in COURSES)}
    fy = data["fy9"]
    units = {u["id"]: {"n": u.get("n"), "title": u["title"], "types": {t: 0 for t, _ in FY9_TYPES}} for u in fy["units"]}
    comps = {c: {"short": 0, "long": 0} for c in COMP_ORDER}
    for t in fy["tasks"]:
        if t["unit"] in units: units[t["unit"]]["types"][t["kind"]] = units[t["unit"]]["types"].get(t["kind"], 0) + 1
        c = _primary_long(t["comp"]) if isinstance(t["comp"], dict) else (t["comp"][0] if t["comp"] else None)
        if c: comps.setdefault(c, {"short": 0, "long": 0})["long" if t["kind"] == "long" else "short"] += 1
    return {"courses": per, "total": tot, "written": wr, "fy9": {"units": units, "comps": comps, "tasks": len(fy["tasks"]),
            "written_units": fy["written_units"]}, "date": data["date"]}


# ---- the page -------------------------------------------------------------------------------------------------------

def table(caption, head, rows, foot=None):
    """A table with its caption, column headers and row headers (the first cell of a row is its header)."""
    def row(cells, tag_first="th"):
        return "<tr>" + f'<th scope="row">{esc(cells[0])}</th>' + "".join(f"<td>{esc(c)}</td>" for c in cells[1:]) + "</tr>"
    h = "<tr>" + "".join(f'<th scope="col">{esc(c)}</th>' for c in head) + "</tr>"
    f = f"<tfoot>{row(foot)}</tfoot>" if foot else ""
    return f"<table><caption>{esc(caption)}</caption><thead>{h}</thead><tbody>{''.join(row(r) for r in rows)}</tbody>{f}</table>"


def body(s):
    c, t, w, fy = s["courses"], s["total"], s["written"], s["fy9"]
    # (1) Lukuja
    out = [f'<h1>{TITLE}</h1><p class="lead">{esc(SOURCE_NOTE)} Rakennettu {esc(s["date"])}.</p>']
    out.append("<h2>Lukuja</h2>")
    out.append(table("Julkaistut luvut kursseittain", ["Kurssi", "Lukuja"], [[k, n(c[k]["chapters"])] for k in COURSES],
                     ["FY1–FY8 yhteensä", n(t["chapters"])]))
    unp = [f'{k}: {n(w[k]["chapters"])}' for k in COURSES if w[k]["chapters"]]
    out.append(f'<p>FY9: {n(len(fy["units"]))} julkaistua yksikköä.</p>')
    extra = (f'{n(sum(w[k]["chapters"] for k in COURSES))} lukua ({", ".join(unp)})' if unp else "ei lukuja")
    fy_unp = fy["written_units"] - len(fy["units"])
    out.append(f'<p class="luvut-huom"><small>Kirjoitettu, ei vielä julkaistu: {extra}'
               + (f"; FY9: {n(fy_unp)} yksikköä" if fy_unp else "") + ".</small></p>")
    # (2) Tehtävät
    out.append("<h2>Tehtävät</h2>")
    out.append(table("Julkaistut tehtävät kursseittain ja tasoittain", ["Kurssi", "Taso 1", "Taso 2", "Taso 3", "Yhteensä"],
                     [[k, *[n(c[k]["ex"]["levels"][l]) for l in LEVELS], n(c[k]["ex"]["total"])] for k in COURSES],
                     ["FY1–FY8 yhteensä", *[n(t["ex"]["levels"][l]) for l in LEVELS], n(t["ex"]["total"])]))
    wex = sum(w[k]["ex"] for k in COURSES)
    out.append(f'<p class="luvut-huom"><small>Kirjoitettu, ei vielä julkaistu: {n(wex)} tehtävää.</small></p>')
    # (3) Lajit
    out.append("<h2>Tehtävien lajit</h2>")
    out.append("<p>Tehtävällä voi olla monta lajia, joten lajien määrät eivät summaudu.</p>")
    out.append(table("Tehtäviä lajeittain (FY1–FY8)", ["Laji", "Merkintä", "Tehtäviä"],
                     [[name, k, n(t["ex"]["kinds"].get(k, 0))] for k, name in KINDS],
                     ["Ei lajia merkitty", "–", n(t["ex"]["total"] - t["ex"]["with_kind"])]))
    out.append(table("Aineistotehtävät (laji data) kursseittain", ["Kurssi", "Aineistotehtäviä", "Ilman lajia"],
                     [[k, n(c[k]["ex"]["kinds"].get("data", 0)), n(c[k]["ex"]["total"] - c[k]["ex"]["with_kind"])] for k in COURSES],
                     ["FY1–FY8 yhteensä", n(t["ex"]["kinds"].get("data", 0)), n(t["ex"]["total"] - t["ex"]["with_kind"])]))
    # (4) Sovella itsenäisesti
    out.append("<h2>Sovella itsenäisesti</h2>")
    out.append(table("Julkaistut Sovella-tehtävät kursseittain", ["Kurssi", "Tehtäviä"], [[k, n(c[k]["sovella"])] for k in COURSES],
                     ["FY1–FY8 yhteensä", n(t["sovella"])]))
    ws = sum(w[k]["sovella"] for k in COURSES)
    if ws: out.append(f'<p class="luvut-huom"><small>Kirjoitettu, ei vielä julkaistu: {n(ws)} tehtävää.</small></p>')
    # (5) FY9
    out.append("<h2>FY9</h2>")
    out.append(f'<p>{n(fy["tasks"])} tehtävää {n(len(fy["units"]))} yksikössä. FY9-tehtäviin ei ole merkitty tasoa eikä aineistotehtävän lajia.</p>')
    total = {k: 0 for k, _ in FY9_TYPES}
    rows = []
    for u in fy["units"].values():
        for k in total: total[k] += u["types"].get(k, 0)
        rows.append([u["title"], *[n(u["types"].get(k, 0)) for k, _ in FY9_TYPES], n(sum(u["types"].values()))])
    out.append(table("FY9-tehtävät yksiköittäin ja tyypeittäin", ["Yksikkö", *[name for _, name in FY9_TYPES], "Yhteensä"], rows,
                     ["Yhteensä", *[n(total[k]) for k, _ in FY9_TYPES], n(sum(total.values()))]))
    crow = [[COMP_NAMES.get(k, k), n(v["short"]), n(v["long"]), n(v["short"] + v["long"])] for k, v in fy["comps"].items()]
    out.append(table("FY9-tehtävät ensisijaisen osaamisen mukaan", ["Osaaminen", "Lyhyet", "Pitkät", "Yhteensä"], crow,
                     ["Yhteensä", n(sum(v["short"] for v in fy["comps"].values())), n(sum(v["long"] for v in fy["comps"].values())),
                      n(fy["tasks"])]))
    out.append("<p><small>Lyhyt tehtävä on valinta, lasku, tulkinta tai selitys; pitkän tehtävän ensisijainen osaaminen on se, jonka arviointikriteereistä tulee eniten pisteitä.</small></p>")
    return "".join(out)


if __name__ == "__main__":
    s = compute(gather())
    print(json.dumps(s, ensure_ascii=False, indent=1)[:6000])
