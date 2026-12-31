"""The teacher's page "Ydinpolku ja työmäärä" (work queue 117.6 PED-03 and PED-10; teacher 2026-12-30, B 1201): an
estimate of how long each chapter's core path takes, computed from the chapter's own files. Under Opettajalle only and
in Finnish only, the language the texts were approved in; nothing on a student's page."""
import html, json, pathlib, re

PAGE = "tyomaara.html"
TITLE = "Ydinpolku ja työmäärä"
LEAD = ("Arvio siitä, kauanko luvun ydinpolku vie. Ydinpolkuun kuuluvat Pohdinta, Ennusta, yksi tutkimus, Teoria, esimerkki, "
        "ydintehtävät sekä Testaa ja arvioi. Muut tehtävät ovat valinnaisia. Aika on esimerkkirajaus, ei määräys: ryhmät "
        "etenevät eri tahtiin.")
COLUMNS = ("Luku", "Ydintehtävät", "Muut tehtävät", "Arvio (min)")
# minutes; the approved constants (B 1201)
WORDS_PER_MINUTE, PREDICTION, INVESTIGATION, EXAMPLE, LEVEL1, LEVEL2, CHECK = 120, 2, 8, 5, 3, 5, 2


def words(text):
    text = re.sub(r"<svg\b.*?</svg>", " ", text, flags=re.S)
    text = re.sub(r"\$\$?.*?\$\$?", " kaava ", text, flags=re.S)
    text = re.sub(r"<[^>]+>|[#*_|>`\[\]()-]", " ", text)
    return len([w for w in text.split() if re.search(r"\w", w)])


def estimate(folder, core_ids):
    """{"core": tasks on the core path, "other": the other tasks, "minutes": the core path, to the nearest 5}."""
    folder = pathlib.Path(folder)
    parts = re.split(r"(?m)^## (.+)$", (folder / "lesson.md").read_text(encoding="utf-8"))
    theory = sum(words(b) for h, b in zip(parts[1::2], parts[2::2]) if not re.search(r"Esimerkki$|esimerkki$", h.strip()))
    acts = json.loads((folder / "inquiry.json").read_text(encoding="utf-8"))["activities"]
    do = lambda stage, *types: [a for a in acts if a["stage"] == stage and a["type"] in types and not a.get("optional")]
    hook = sum(words(a.get("text", "")) for a in acts if a["type"] == "hook")
    tasks = json.loads((folder / "exercises/exercises.json").read_text(encoding="utf-8"))
    core = core_ids(tasks)
    level = {e["id"]: k for k, items in tasks.items() for e in items}
    minutes = ((hook + theory) / WORDS_PER_MINUTE
               + PREDICTION * (len(do("herata", "choice")) + len(do("ennusta", "choice")))
               + (INVESTIGATION if any(a["type"] == "experiment" for a in acts) else 0)
               + (EXAMPLE if "Esimerkki" in parts[1::2] else 0)
               + sum(LEVEL1 if level[i] == "level1" else LEVEL2 for i in core)
               + CHECK * len(do("tarkista", "choice", "numeric", "explain")))
    return {"core": len(core), "other": len(level) - len(core), "minutes": int(minutes / 5 + .5) * 5}


def body(courses):
    """courses: [(code, title, [(page, chapter title, estimate)])]. A table per course."""
    esc = lambda s: html.escape(str(s), quote=True)
    out = [f"<h1>{esc(TITLE)}</h1><p class=\"lead\">{esc(LEAD)}</p>"]
    # the word "tehtävät" stays whole, so every table breaks its heading alike ("Ydin-tehtävät"; "&shy;" as text, which tablefit.py leaves)
    heading = lambda c: esc(c).replace("Ydintehtävät", "Ydin&shy;tehtävät").replace("tehtävät", '<span class="nw">tehtävät</span>')
    head = "".join(f'<th scope="col">{heading(c)}</th>' for c in COLUMNS)
    for code, title, rows in courses:
        out.append(f"<h2>{esc(code)} – {esc(title)}</h2><table class=\"tyomaara\"><thead><tr>{head}</tr></thead><tbody>" + "".join(
            f'<tr><th scope="row"><a href="{esc(page)}">{esc(name)}</a></th><td>{e["core"]}</td><td>{e["other"]}</td><td>{e["minutes"]}</td></tr>'
            for page, name, e in rows) + "</tbody></table>")
    return "".join(out)
