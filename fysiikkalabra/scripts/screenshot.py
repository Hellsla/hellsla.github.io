"""Readable screenshots of a built page for the reviewers. Usage: python scripts/screenshot.py <id> [--lang en|fi-easy] [--if-stale] [--no-build] [--no-motion]

<id> is a lesson, an investigation (fy10-jousivakio), a TVT guide (tvt-kuvaaja), a Sovella set (FY3-sovella) or a course
unit (fy14-photoelectric, captured in its own language with every box open, its stages and its components). The
page is built first (build.py <id>, into preview/) so the captures show the content as it is now. review/shots/
stamp.txt records what they show (the content hashes, the built page, the templates): with --if-stale an unchanged
page keeps its captures and nothing is taken again. contact-N.png sheets show every capture small and numbered, for
the visual reviewer's triage before it opens the ones it needs at full size.

A full page is 15 000–20 000 px tall; scaled to what a model can read it is a 30 px wide strip. So the page is
captured in parts, each at most TILE px tall, into review/shots/ (git-ignored), and review/shots.md lists them
with what each shows, its size and its approximate image cost (w·h/750 tokens), so a reviewer opens only the
captures its questions need:

  top-390, top-1280           the first screen on a phone and a laptop (overview)
  fig-N-390                   every figure of the text (inline SVG), with its section and aria-label
  example-390[-k]             the worked example with every stage revealed
  sim-390, sim-1280           the simulation with its controls and readout
  lab-1280, fig-row-1280      the wide layout: the sim beside the experiments, the first figure beside its paragraph
  intro-1280                  the opening: title, Miksi question, illustration beside the goals, Pohjatiedot
  theory-1280[-k]             Teoriatiivistelmä: long theory with its figures on one screen width
  open-ennusta-1280           the Ennusta box open, the predictions answered (feedback showing)
  open-tarkista-1280[-k]      Tarkista osaamisesi with every hint and solution open: does an opened card leave gaps?
  open-exit-1280              the exit ticket with its answers open
  open-exercises[-Ln]-1280[-k]  every exercise level with every solution open
(the open-* captures are what check_layout.py measures in its "open" state; look at them after a layout change)
  sim-t25-390/-1280, -t50, -t100   the simulation running, at 25 %, 50 % and 100 % of one run (work queue 93; t0 is sim-<w>;
                              scripts/sim_motion.py; --no-motion leaves them out; shots.md has a "Motion" line per width)
  stage-<id>-390[-k]          every inquiry stage, in tiles
  exp-<id>-390                every experiment after "Aseta alkutila": the sim beside its buttons and table

What a static picture cannot show (does the sim make sense when you move it, does a sequence teach) still needs
the browser; scripts/test_inquiry.py and scripts/test_sims.py already prove the routine mechanics."""
import hashlib, pathlib, shutil, subprocess, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
import courses, sim_motion
TILE = 1400
MOTION = "--no-motion" not in sys.argv        # the simulation's running frames (work queue 93): extra captures, the initial state stays sim-<w>

LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else courses.SOURCE_LANG   # a translation's page (preview/<lang>/)
args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] != "--lang"]
if len(args) != 1: sys.exit(__doc__)
lid = args[0]
SUB = "" if LANG == courses.SOURCE_LANG else f"{LANG}/"


def target(pid):
    """(kind, review folder, content hashes) of a page id: a lesson, an investigation, a TVT guide, <COURSE>-sovella or a
    course unit (scripts/units.py: captured in the language it is written in, or its translation with --lang)."""
    import guides, investigations, practice, reviews, units
    ul = LANG if LANG != courses.SOURCE_LANG and pid in units.ids(LANG) else units.lang_of(pid)   # a unit's translation with --lang
    if ul:
        global SUB
        SUB = "" if ul == courses.SOURCE_LANG else f"{ul}/"
        return "unit", units.folder(pid, ul) / "review", units.content_hash(pid, ul)
    if SUB and (pid.endswith("-sovella") or pid.endswith("-koe") or pid in investigations.ids() or pid in guides.ids()):
        sys.exit(f"--lang captures a translated lesson; {pid} is captured in {courses.SOURCE_LANG}")
    if pid.endswith("-sovella"):
        code = pid[:-len("-sovella")]; return "sovella", practice.folder(code) / "review", practice.content_hash(code)
    if pid.endswith("-koe"):
        code = pid[:-len("-koe")] + practice.EXAM; return "koe", practice.folder(code) / "review", practice.content_hash(code)
    if pid in investigations.ids(): return "investigation", investigations.folder(pid) / "review", investigations.content_hash(pid)
    if pid in guides.ids(): return "guide", guides.folder(pid) / "review", guides.content_hash(pid)
    f = courses.find_lesson(pid, LANG)
    return "lesson", f / "review", f"{reviews.content_hash(f)} exercises {reviews.content_hash(f, 'exercises')}"


kind, review, hashes = target(lid)
if "--no-build" not in sys.argv:                       # the captures show the content as it is now, never an older preview
    r = subprocess.run([sys.executable, str(courses.ROOT / "scripts/build.py"), lid], cwd=courses.ROOT, capture_output=True, text=True)
    if r.returncode: sys.exit(f"build.py {lid} failed:\n{r.stdout[-800:]}{r.stderr[-800:]}")
page_file = courses.ROOT / "preview" / SUB / ("ke" if courses.is_chemistry(lid.split("-")[0].upper() if lid.endswith(("-sovella", "-koe", "-rutiinit")) else lid) else "") / f"{lid}.html"   # a chemistry chapter's page is in ke/
if not page_file.exists(): sys.exit(f"no built page for {lid}: run python scripts/build.py {lid}")   # preview/ only: site/ is built by CI, not by an agent (work queue 0g PR 2)


def stamp():
    """What the captures depend on: the content hashes, the built page and the shared templates (its rendering)."""
    h = hashlib.sha256(page_file.read_bytes())
    for f in sorted((courses.ROOT / "templates").rglob("*")):
        if f.is_file(): h.update(f.name.encode() + f.read_bytes())
    return f"{hashes} page {h.hexdigest()[:16]} motion {sim_motion.VERSION if MOTION else 0}"   # motion frames asked for or not, and how they are taken (work queue 93)


OUT = review / "shots"
STAMP = OUT / "stamp.txt"
if "--if-stale" in sys.argv and STAMP.is_file() and STAMP.read_text().strip() == stamp() and (review / "shots.md").is_file():
    print(f"captures of {lid} are current ({STAMP.relative_to(courses.ROOT)}): reused"); sys.exit(0)
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir(parents=True)
for old in review.glob(f"{lid}-*.png"): old.unlink()          # the full-page captures of the earlier script
rows = []
motion_notes, motion_cache = [], {}


def save(pg, name, what, box=None, locator=None):
    """One capture (a locator, or a clip box in page coordinates), split into tiles when it is taller than TILE."""
    if locator is not None:
        if not locator.is_visible(): return          # e.g. a task's figure inside a closed exercise level
        locator.scroll_into_view_if_needed(); pg.wait_for_timeout(150)
        b = locator.bounding_box()
        if not b or b["width"] < 2 or b["height"] < 2: return
        sy = pg.evaluate("window.scrollY"); box = {"x": b["x"], "y": b["y"] + sy, "width": b["width"], "height": b["height"]}
    parts = max(1, -(-int(box["height"]) // TILE))
    for k in range(parts):
        h = min(TILE, box["height"] - k * TILE)
        clip = {"x": max(0, box["x"] - 4), "y": max(0, box["y"] + k * TILE - 4), "width": box["width"] + 8, "height": h + 8}
        fname = f"{lid}-{name}" + (f"-{k + 1}" if parts > 1 else "") + ".png"
        pg.evaluate(f"window.scrollTo({{top: {clip['y']}, behavior: 'instant'}})"); pg.wait_for_timeout(100)   # within the viewport: a full-page capture resizes it
        sy = pg.evaluate("window.scrollY")                                        # and a sim redrawn mid-capture came out at the wrong scale
        vw, vh = pg.viewport_size["width"], pg.viewport_size["height"]; y0 = clip["y"] - sy
        pg.screenshot(path=str(OUT / fname), clip={"x": clip["x"], "y": max(0, y0), "width": min(clip["width"], vw - clip["x"]), "height": min(clip["height"], vh - max(0, y0))})
        w, hh = int(clip["width"]), int(clip["height"])
        rows.append((fname, what + (f" (part {k + 1}/{parts})" if parts > 1 else ""), w, hh))


def motion(b, w, hgt):
    """sim-t25-<w>, sim-t50-<w>, sim-t100-<w>: the sim running (scripts/sim_motion.py), on a page of its own so that the
    captures that follow start from the page as it was. Only added captures: a failure here never stops the others."""
    if not MOTION or not page_file.exists(): return
    mp = b.new_page(viewport={"width": w, "height": TILE + 16})
    try:
        def reload():
            mp.goto(page_file.resolve().as_uri()); mp.evaluate("try { localStorage.clear() } catch (e) {}"); mp.reload(); mp.wait_for_timeout(700)
            mp.add_style_tag(content="header.top, nav.toc, nav.crumbs { visibility: hidden !important; }")
            mp.locator("#sim").first.scroll_into_view_if_needed(); mp.wait_for_timeout(300)
        n0 = len(rows)
        frames, note = sim_motion.capture(mp, reload, lambda sfx, what: save(mp, f"sim-{sfx}-{w}", f"{what} (at {w} px)", locator=mp.locator("#sim").first), motion_cache)
        saved = [r[0] for r in rows[n0:]]                         # what was really written: save() returns quietly when #sim is not visible
        if saved: motion_notes.append(f"Motion, {w} px: {note}; frames saved: {len(saved)}")
        else: motion_notes.append(f"No motion frames, {w} px: " + (note if not frames else "the captures were not saved (the sim was not visible)") + "; only the initial state is captured")
    except Exception as e:
        motion_notes.append(f"No motion frames, {w} px: failed ({type(e).__name__}: {str(e)[:120]}); only the initial state is captured")
    finally:
        mp.close()


with sync_playwright() as pw:
    b = launch(pw)
    for w, hgt in ((390, 844), (1280, 900)):
        pg = b.new_page(viewport={"width": w, "height": hgt}); pg.goto(page_file.resolve().as_uri())
        pg.evaluate("try { localStorage.clear() } catch (e) {}"); pg.reload(); pg.wait_for_timeout(700)
        pg.evaluate("window.scrollTo(0, 0)"); pg.wait_for_timeout(200)
        pg.screenshot(path=str(OUT / f"{lid}-top-{w}.png")); rows.append((f"{lid}-top-{w}.png", f"first screen at {w} px", w, hgt))
        pg.add_style_tag(content="header.top, nav.toc, nav.crumbs { visibility: hidden !important; }")
        pg.set_viewport_size({"width": w, "height": TILE + 16}); pg.wait_for_timeout(300)   # sticky bars would be drawn into the captures (hidden, not unstuck: the
        # table of contents scrolls its active link into view, which scrolled an unstuck bar's page back up); every tile fits the viewport
        if kind == "unit":                            # a course unit: its stages, components and the end of the page, every box open
            pg.evaluate("document.querySelectorAll('main details').forEach((d) => { d.open = true; })"); pg.wait_for_timeout(500)
            if pg.locator(".intro").count(): save(pg, f"intro-{w}", f"the opening at {w} px", locator=pg.locator(".intro").first)
            for st in pg.locator("section.stage").all():
                sid = st.get_attribute("id"); save(pg, f"stage-{sid}-{w}", f"stage {sid} at {w} px, every box open", locator=st)
            if pg.locator("#sim").count(): save(pg, f"sim-{w}", f"simulation with controls and readout at {w} px", locator=pg.locator("#sim")); motion(b, w, hgt)
            for k, fx in enumerate(pg.locator(".fx").all()):
                save(pg, f"fx-{k + 1}-{w}", f"component {k + 1} ({fx.get_attribute('data-fx')}) at {w} px", locator=fx)
            for sel, nm in ((".unit-credits", "credits"), (".unit-sources", "sources"), (".unit-teacher", "teacher")):
                if pg.locator(sel).count(): save(pg, f"{nm}-{w}", f"{nm} at {w} px", locator=pg.locator(sel).first)
            pg.close(); continue
        if kind != "lesson":                          # an investigation, a guide or a Sovella set: the whole text, every box open, in tiles
            pg.evaluate("document.querySelectorAll('main details').forEach((d) => { d.open = true; })"); pg.wait_for_timeout(300)
            art = pg.locator("main article").first if pg.locator("main article").count() else pg.locator("main").first
            save(pg, f"page-{w}", f"the whole page at {w} px, every box open (teacher's notes included)", locator=art)
        if pg.locator("#sim").count(): save(pg, f"sim-{w}", f"simulation with controls and readout at {w} px", locator=pg.locator("#sim")); motion(b, w, hgt)
        if w != 390:
            if pg.locator(".lab").count(): save(pg, f"lab-{w}", f"Tutki at {w} px: the simulation beside the experiments", locator=pg.locator(".lab").first)
            if pg.locator(".fig-row").count(): save(pg, f"fig-row-{w}", f"the first theory figure beside its paragraph at {w} px", locator=pg.locator(".fig-row").first)
            if pg.locator(".intro").count(): save(pg, f"intro-{w}", f"the opening at {w} px", locator=pg.locator(".intro").first)
            if pg.locator("#selita .act-theory").count(): save(pg, f"theory-{w}", f"Teoriatiivistelmä at {w} px: theory and figures", locator=pg.locator("#selita .act-theory").first)
            pg.evaluate("""() => { document.querySelectorAll('details.fold, .hints details, details.solution, details.answer').forEach((d) => { d.open = true; });
              document.querySelectorAll('fieldset.choice').forEach((f) => { const r = f.querySelector('input[type=radio]'); const b = f.querySelector('button.commit');
                if (r && b && !f.dataset.reveal) { r.checked = true; b.click(); } }); }""")
            pg.wait_for_timeout(400)
            for sid in ("ennusta", "tarkista"):
                if pg.locator(f"#{sid}").count(): save(pg, f"open-{sid}-{w}", f"{sid} at {w} px with hints, solutions and feedback open", locator=pg.locator(f"#{sid}"))
            if pg.locator("#exit").count(): save(pg, f"open-exit-{w}", f"the exit ticket at {w} px, answers open", locator=pg.locator("#exit"))
            for k, lvl in enumerate(pg.locator("#exercises details.level").all()):   # every level: the visual reviewer reads every solution
                lvl.evaluate("(d) => { d.open = true; d.querySelectorAll('details').forEach((x) => { x.open = true; }); }"); pg.wait_for_timeout(300)
                save(pg, f"open-exercises{'' if k == 0 else '-L' + str(k + 1)}-{w}", f"exercise level {k + 1} at {w} px, every solution open", locator=lvl)
            pg.close(); continue
        pg.evaluate("document.querySelectorAll('details.fold').forEach((d) => { d.open = true; })")   # the Ennusta box starts closed; reviewers read its predictions
        figs = pg.locator("main svg:not(#sim-root svg):not(.katex svg):not(.zoom-btn svg):not([aria-hidden='true'])")   # figures only: the zoom button's icon and KaTeX's own drawings (a root sign) were captured as empty 28×28 px "figures" (work queue 4 batch 1)
        for i in range(figs.count()):
            f = figs.nth(i)
            label = f.get_attribute("aria-label") or ""
            section = f.evaluate("(e) => { const h = document.evaluate('preceding::*[self::h2 or self::h3][1]', e, null, 9, null).singleNodeValue; "
                                 "return h ? h.textContent.trim() : ''; }")
            save(pg, f"fig-{i + 1}-390", f"figure {i + 1} in “{section}”: {label[:90]}", locator=f)
        if pg.locator(".worked").count():
            pg.locator(".worked").first.evaluate("(e) => { for (let d = e.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true; }")   # an optional example sits in a closed box
            all_btn = pg.locator(".worked .all-steps")
            if all_btn.count(): all_btn.first.click(); pg.wait_for_timeout(200)
            save(pg, "example-390", "worked example, every stage revealed", locator=pg.locator(".worked").first.locator("xpath=.."))
        for s in pg.locator("section.stage").all():
            sid = s.get_attribute("id"); title = " ".join(s.locator("h2").inner_text().split()[1:])   # without the stage number
            save(pg, f"stage-{sid}-390", f"inquiry stage {title}", locator=s)
        for ex in pg.locator(".experiment").all():
            aid = ex.evaluate("(e) => e.closest('.activity').id")
            ex.evaluate("(e) => { for (let d = e.closest('details'); d; d = d.parentElement && d.parentElement.closest('details')) d.open = true; }")   # an optional experiment sits in a closed box
            start = ex.locator(".exp-start")
            if start.count() and start.is_visible(): start.click(); pg.wait_for_timeout(1500)   # the sim redraws its canvas after the reset
            save(pg, f"exp-{aid}-390", f"experiment {aid} after Aseta alkutila: the sim next to its buttons and table", locator=ex.locator("xpath=ancestor::div[contains(@class,'activity')][1]"))
        pg.close()
    b.close()



def contact_sheets(per=12, cols=4, thumb=300):
    """contact-N.png: the captures small and numbered (the # column of shots.md), for triage. Needs Pillow; without
    it the list alone serves."""
    try: from PIL import Image, ImageDraw
    except ImportError: return []
    out = []
    for k in range(0, len(rows), per):
        chunk = rows[k:k + per]; ims = []
        for f, *_ in chunk:
            im = Image.open(OUT / f).convert("RGB"); im.thumbnail((thumb, thumb * 2)); ims.append(im)
        rh = max(i.height for i in ims) + 28; n_rows = -(-len(ims) // cols)
        sheet = Image.new("RGB", (cols * (thumb + 12) + 12, n_rows * (rh + 12) + 12), "white"); d = ImageDraw.Draw(sheet)
        for j, im in enumerate(ims):
            x, y = 12 + (j % cols) * (thumb + 12), 12 + (j // cols) * (rh + 12)
            d.rectangle([x - 1, y + 27, x + im.width, y + 28 + im.height], outline="#9aa1a9"); sheet.paste(im, (x, y + 28))
            d.text((x, y + 6), f"#{k + j + 1}", fill="#c92a2a")
        name = f"contact-{k // per + 1}.png"; sheet.save(OUT / name); out.append((name, f"contact sheet: captures #{k + 1}–#{k + len(chunk)}", sheet.width, sheet.height))
    return out


sheets = contact_sheets()
lines = [f"# Screenshots of {lid} ({page_file.parent.name}/{page_file.name})", "",
         f"Captured for: {stamp()} (review/shots/stamp.txt). Open the contact sheets first, then only the captures your questions need (Read tool). Cost ≈ width·height/750 tokens each.", "",
         "| file | shows | px | ≈ tokens |", "|---|---|---|---|"]
lines += [f"| review/shots/{f} | {what} | {w}×{h} | {w * h // 750} |" for f, what, w, h in sheets]
lines += [f"| review/shots/{f} | #{i + 1} {what} | {w}×{h} | {w * h // 750} |" for i, (f, what, w, h) in enumerate(rows)]
if motion_notes: lines += [""] + motion_notes
(review / "shots.md").write_text("\n".join(lines) + "\n")
STAMP.write_text(stamp() + "\n")
print(f"wrote {len(rows)} captures and {len(sheets)} contact sheet(s) to {OUT.relative_to(courses.ROOT)}/ and the list to {(review / 'shots.md').relative_to(courses.ROOT)}")
