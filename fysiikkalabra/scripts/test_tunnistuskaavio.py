"""The recognition chart in two layouts (scripts/tunnistuskaavio.py, work queue 60; teacher 2026-12-05, B 274 and B 279).

Without a browser:
  - the one- and the two-column drawing come from the same rows: the same labels in the same order, the same description,
    the same card width, so no text is smaller in two columns; 358 and 716 units wide;
  - one frame per card and no other (B 274, 3): no line element outside the pictures, the card and the question box in
    the page's own colours with a fallback (figlib.theme);
  - in a row of two the cards are as tall as each other and the pictures stand level; a last odd card is on the left;
  - figsize.py gives each layout its own width; svgids.py gives the second layout its own definition ids;
  - the catalog lists a figure with LAYOUTS once (figcat.py);
  - every converted unit holds both layouts in every language, drawn from figures.py, with the same labels.
With a browser (the built pages of every unit that still draws cards, site/ or preview/; skipped with a note when there is none;
when no unit draws cards, no unit's text may hold a fig-cols drawing):
  - from 1024 px the two-column layout shows and may be wider than the reading column, under it the one-column layout;
    the other is display:none (read aloud once, and check_layout.py skips it: no box); the text over the figure stays
    in the column; the page never scrolls sideways; one zoom button shows; in print one column.

The compact chart (rivit(), work queue 67; teacher 2026-12-06, B 300 and B 301), without a browser:
  - one, two and three columns come from the same rows: the same labels in the same order, the same description, a
    column 336 units wide in each; 344, 702 and 1060 units wide; four columns are refused;
  - no frame: no rect but the laws' pills (and what an icon draws), a hairline under the heading row and under every row
    in the page's line colour with a fallback; the rows of a line are as tall as each other; an icon is not scaled;
  - a pill that does not fit beside the choice stands on a line of its own; a long sign is cut onto two lines;
  - the icon kit draws with the four colours only, and its symbols are in the outline colour;
  - every unit that uses rivit() holds the three layouts in every language, drawn from figures.py.
With a browser (the built pages of the pilots fy9-kaasut and fy9-liike): one column under 768 px and in print, two from
768 px, three from 1024 px; the others have no box; no label is wider than its box; the page never scrolls sideways.
Usage: python scripts/test_tunnistuskaavio.py"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import figcat, figlib, figsize, svgids, units
import tunnistuskaavio as K
ROOT = HERE.parent
fails = 0


def check(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f": {detail}")); fails += not ok


def pic(f):
    f.rect(10, 10, 40, 30, K.SAND_LIGHT, "#a97a35", 2, 2); K.arr(f, 60, 30, 100, 30); K.t(f, 80, 18, r"Q")


ROWS = [(rf"\text{{tunnusmerkki {k}}}", [r"\to\ \text{valinta}"] * (2 if k == 2 else 1), rf"Q_{k} = cm", 120, pic, k in (3, 4)) for k in range(1, 6)]
one, two = (K.kaavio("t-kartta", "Kuvaus.", r"\textbf{otsikko}", r"\text{kysymys}", ROWS, c) for c in (1, 2))
labels = lambda s: re.findall(r"\$(.*?)\$</div>", s)
cards = lambda s: [tuple(float(m.group(k)) for k in (1, 2, 3, 4)) for m in re.finditer(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" rx="10"', s)]
pics = lambda s: [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\) scale', s)]

check("one column is 358 units wide, two columns 716", 'viewBox="0 0 358 ' in one and 'viewBox="0 0 716 ' in two, one[:60] + two[:60])
check("each layout carries its class", 'class="fig-cols1"' in one[:400] and 'class="fig-cols2"' in two[:400])
check("the same labels in the same order", labels(one) == labels(two) and len(labels(one)) == 2 + 5 * 3 + 1 + 5, labels(two))
check("the same description", re.search(r'aria-label="[^"]*"', one).group(0) == re.search(r'aria-label="[^"]*"', two).group(0))
check("a card is 342 units wide in both", {c[2] for c in cards(one)} == {342.0} == {c[2] for c in cards(two)} and len(cards(one)) == len(cards(two)) == 5)
h1, h2 = (int(re.search(r'viewBox="0 0 \d+ (\d+)"', s).group(1)) for s in (one, two))
check("two columns are clearly lower", h2 < 0.7 * h1, f"{h1} -> {h2}")
c2 = cards(two)
check("reading order by rows: 1 2 / 3 4 / 5", [c[0] for c in c2] == [8, 366, 8, 366, 8] and c2[0][1] == c2[1][1] < c2[2][1] == c2[3][1] < c2[4][1], c2)
check("a row's cards are as tall as each other", c2[0][3] == c2[1][3] and c2[2][3] == c2[3][3], c2)
check("the shorter card grew to the taller one's height", c2[0][3] == K.card_height(ROWS[1]) > K.card_height(ROWS[0]))
p2 = pics(two)
check("the pictures of a row stand level, at the card's foot", p2[0][1] == p2[1][1] == c2[0][1] + c2[0][3] - K.PHF and p2[2][1] == p2[3][1], p2)
check("one column: the cards one under the other without overlap", all(a[1] + a[3] < b[1] for a, b in zip(cards(one), cards(one)[1:])))
frame = re.sub(r"<g transform.*?</g>", "", one, flags=re.S)
check("no spine, rule or top line: no line outside the pictures", "<line" not in frame and "<path" not in frame, frame[:200])
check("the only boxes are the question, the cards and the pills", len(re.findall(r"<rect", frame)) == 1 + 5 + 5)
check("the card is the page's surface with its 1 px line, with fallbacks",
      'stroke-width="1" style="fill:var(--surface,#fff);stroke:var(--line,#e3dccb)"' in one and 'fill="#ffffff" stroke="#e3dccb"' in one)
check("the question box is drawn as details.fold", "color-mix(in srgb,var(--accent-soft,#ecf5ee) 55%,var(--bg,#f7f3ec))" in one
      and "color-mix(in srgb,var(--accent-soft) 55%,var(--bg))" in re.search(r"details\.fold\{[^}]*\}", (ROOT / "templates/site.css").read_text()).group(0))
check("every var() has a fallback", not re.search(r"var\(--[a-z-]+\)", one + two))
check("theme() writes a style attribute", figlib.theme(fill="var(--a,#fff)", stroke="var(--b,#000)") == 'style="fill:var(--a,#fff);stroke:var(--b,#000)"' and figlib.theme(fill="red") == 'style="fill:red"')
try: K.kaavio("t", "x", "a", "b", ROWS, 3); three = True
except AssertionError: three = False
check("three columns are refused (B 274, 1)", not three)

page = figsize.natural(svgids.namespace(f"<p>{one}\n{two}</p>"))
check("figsize: each layout has its own width", 'width="358"' in page and 'width="716"' in page, re.findall(r"<svg[^>]{0,40}", page))
def grad_pic(f): f.defs_add('<linearGradient id="t-g"><stop/></linearGradient>'); f.rect(0, 0, 10, 10, "url(#t-g)")
g1, g2 = (K.kaavio("t", "x", "a", "b", [("s", ["c"], "l", 100, grad_pic, False)], c) for c in (1, 2))
out = svgids.namespace(g1 + g2)
check("svgids: the second layout refers to its own definitions", svgids.duplicates(out) == [] and 'id="t-g-2"' in out and "url(#t-g-2)" in out, svgids.duplicates(out))

css = (ROOT / "templates/site.css").read_text()
check("site.css: two columns only on a screen from 64 rem, one column in print",
      "@media print,not all and (min-width:64rem){svg.fig-cols2,svg.fig-cols2+.zoom-btn{display:none!important}}" in css
      and re.search(r"@media screen and \(min-width:64rem\)\{\s*svg\.fig-cols1,svg\.fig-cols1\+\.zoom-btn\{display:none!important\}", css) is not None)

# the converted units: both layouts in every language, drawn from figures.py
converted = sorted(p.parent.name for p in (ROOT / "lessons/units").glob("*/figures.py") if "K.kaavio(" in p.read_text())
compact = sorted(p.parent.name for p in (ROOT / "lessons/units").glob("*/figures.py") if "K.rivit(" in p.read_text())
check("every unit that uses the shared chart is in one of the two layouts' lists", all(u in converted + compact for u in
      (p.parent.name for p in (ROOT / "lessons/units").glob("*/figures.py") if "import tunnistuskaavio" in p.read_text())))
check("fy9-lampo, the pilot of the cards, is still a unit with the chart (work queue 67.3 moved it to the rows)", "fy9-lampo" in converted + compact, converted)
if not converted:   # no unit draws cards any more: then no unit's text may hold an old drawing either
    stale = sorted(str(p.relative_to(ROOT)) for p in [*(ROOT / "content").rglob("*.md"), *(ROOT / "jaksot").rglob("*.md")]
                   if re.search(r'<svg\b[^>]*class="fig-cols[12]"', p.read_text()))
    check("no unit uses the card layouts: no svg.fig-cols1 or fig-cols2 in any unit's text", not stale, stale)
for uid in converted:
    mod = figcat.module(str(ROOT / "lessons/units" / uid))
    check(f"{uid}: LAYOUTS names the wide layout", getattr(mod, "LAYOUTS", {}) == {"kartta-2": "kartta"} and "kartta-2" in mod.FIGURES)
    for lang in units.holders(uid):
        md = (units.folder(uid, lang) / "unit.md").read_text()
        a = re.search(r'<svg data-fig="kartta" [^>]*>.*?</svg>', md, re.S); b = re.search(r'<svg data-fig="kartta-2" [^>]*>.*?</svg>', md, re.S)
        ok = bool(a and b) and md[a.end():b.start()] == "\n"
        check(f"{uid} {lang}: the two layouts stand together in unit.md", ok)
        if not ok: continue
        check(f"{uid} {lang}: the same labels and description in both", labels(a.group(0)) == labels(b.group(0)) and len(labels(a.group(0))) > 10
              and re.search(r'aria-label="[^"]*"', a.group(0)).group(0) == re.search(r'aria-label="[^"]*"', b.group(0)).group(0))
        check(f"{uid} {lang}: classes and widths", 'class="fig-cols1"' in a.group(0)[:9000] and 'class="fig-cols2"' in b.group(0)[:9000]
              and 'viewBox="0 0 358 ' in a.group(0) and 'viewBox="0 0 716 ' in b.group(0))
        check(f"{uid} {lang}: drawn from figures.py", units.figures(uid, lang, write=False))

# the catalog: a figure with another layout is one figure
check("figcat.py skips a layout and names it on its figure", 'if name in layouts: continue' in (HERE / "figcat.py").read_text() and 'entry["layouts"]' in (HERE / "figcat.py").read_text())

# the review gate (reviews.py item_view): an approved layout of an approved figure is that figure, any other layout is a new figure
import reviews
real = reviews.approved
CODE = 'FIGURES = {"kartta": 1, "kartta-2": 2, "muu": 3}\nLAYOUTS = {"kartta-2": "kartta"}\n'
try:
    reviews.approved = lambda fid: fid in ("x/kartta", "x/kartta-2")
    check("reviews: a layout is left out when it and its figure are approved", reviews._approved_layouts(CODE, "x") == {"kartta-2"})
    reviews.approved = lambda fid: fid == "x/kartta"
    check("reviews: a layout that is not approved is judged as a figure", reviews._approved_layouts(CODE, "x") == set())
    reviews.approved = lambda fid: fid == "x/kartta-2"
    check("reviews: a layout of a figure that is not approved is judged as a figure", reviews._approved_layouts(CODE, "x") == set())
    reviews.approved = lambda fid: True
    check("reviews: a figures.py without LAYOUTS has none", reviews._approved_layouts('FIGURES = {"kartta": 1}\n', "x") == set() and reviews._approved_layouts(None, "x") == set())
finally:
    reviews.approved = real
for uid in converted + compact:
    for lang in units.holders(uid):
        check(f"{uid} {lang}: the reviews hold (teacher-approved figures, B 282)", units.status(uid, lang)["state"] == "reviewed", units.status(uid, lang))

# ---- the compact chart: rows without frames (rivit) ----
def icon(f):
    f.rect(10, 20, 40, 30, K.L, K.G, 1.5, 2); K.iarr(f, 30, 4, 30, 18); K.it(f, 40, 9, r"Q"); K.idots(f, [(20, 30)]); K.idim(f, 56, 20, 50)


RROWS = [(rf"\text{{tunnusmerkki {k}}}", r"\to\ \text{valinta}", rf"Q_{k} = cm", 250 if k == 2 else 90, icon) for k in range(1, 8)]
RROWS[4] = (r"\text{hyvin pitkä tunnusmerkki, joka ei mahdu yhdelle riville}",) + RROWS[4][1:]
r1, r2, r3 = (K.rivit("t-rivit", "Kuvaus.", r"\textbf{otsikko}", r"\text{kysymys}", RROWS, c) for c in (1, 2, 3))
vb = lambda s: tuple(int(v) for v in re.search(r'viewBox="0 0 (\d+) (\d+)"', s).groups())
check("rows: 344, 702 and 1060 units wide", [vb(s)[0] for s in (r1, r2, r3)] == [344, 702, 1060], [vb(s) for s in (r1, r2, r3)])
check("rows: each layout carries its class", all(f'class="fig-rows{c}"' in s[:400] for c, s in ((1, r1), (2, r2), (3, r3))))
check("rows: the same labels in the same order", labels(r1) == labels(r2) == labels(r3) and len(labels(r1)) == 2 + 7 * 4 + 1, labels(r3))
check("rows: the same description", len({re.search(r'aria-label="[^"]*"', s).group(0) for s in (r1, r2, r3)}) == 1)
check("rows: more columns are clearly lower", vb(r3)[1] < 0.5 * vb(r1)[1] and vb(r2)[1] < 0.65 * vb(r1)[1], [vb(s) for s in (r1, r2, r3)])
try: K.rivit("t", "x", "a", "b", RROWS, 4); four = True
except AssertionError: four = False
check("rows: four columns are refused (B 301, 3)", not four)
icons = lambda s: [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<g transform="translate\(([\d.]+),([\d.]+)\)">', s)]
hairs = lambda s: [tuple(float(v) for v in m.groups()) for m in re.finditer(r'<path d="M([\d.]+),([\d.]+) h([\d.]+)" fill="none" stroke="#e3dccb" stroke-width="1" style="stroke:var\(--line,#e3dccb\)"/>', s)]
noicons = lambda s: re.sub(r'<g transform="translate\([\d.,]+\)">.*?</g>', "", s, flags=re.S)
check("rows: an icon is drawn at its own size (no scale)", len(icons(r3)) == 7 and "scale(" not in r1 + r2 + r3)
check("rows: no frame, only the laws' pills are boxes", all(len(re.findall(r"<rect", noicons(s))) == 7 and "<line" not in noicons(s) for s in (r1, r2, r3)))
check("rows: a hairline under the heading and under every row, in the page's line colour", all(len(hairs(s)) == 8 for s in (r1, r2, r3)), [len(hairs(s)) for s in (r1, r2, r3)])
check("rows: a column is 336 units in every layout", all({h[2] for h in hairs(s)[1:]} == {336.0} for s in (r1, r2, r3)) and [hairs(s)[0][2] for s in (r1, r2, r3)] == [336, 694, 1052])
h3 = hairs(r3)[1:]
check("rows: reading order by lines, 1 2 3 / 4 5 6 / 7", [h[0] for h in h3] == [4, 362, 720, 4, 362, 720, 4] and h3[0][1] == h3[1][1] == h3[2][1] < h3[3][1] == h3[5][1] < h3[6][1], h3)
check("rows: the icons of a line stand level", icons(r3)[0][1] == icons(r3)[1][1] == icons(r3)[2][1])
check("rows: a pill too wide for the choice's line stands under it, and its row is taller", K.row_height(RROWS[1]) > K.row_height(RROWS[0]) and not K._inline(RROWS[1]) and K._inline(RROWS[0]))
check("rows: a long sign is cut onto two lines at a space", K.sign_lines(RROWS[4]) == [r"\text{hyvin pitkä tunnusmerkki,}", r"\text{joka ei mahdu yhdelle riville}"] and K.sign_lines(RROWS[0]) == [RROWS[0][0]], K.sign_lines(RROWS[4]))
check("rows: every var() has a fallback", not re.search(r"var\(--[a-z-]+\)", r1 + r2 + r3))
check("rows: the kit's four colours (B 301, 5)", (K.G, K.O, K.L, K.Q) == ("#1a4b2e", "#d76a10", "#dfe6d5", "#7d9a86"))
check("site.css: one layout of the rows shows: one column in print and under 48 rem, two from 48 rem, three from 64 rem",
      "@media print,not all and (min-width:48rem){svg.fig-rows2,svg.fig-rows2+.zoom-btn,svg.fig-rows3,svg.fig-rows3+.zoom-btn{display:none!important}}" in css
      and re.search(r"@media screen and \(min-width:48rem\)\{\s*svg\.fig-rows1,svg\.fig-rows1\+\.zoom-btn\{display:none!important\}", css) is not None
      and re.search(r"@media screen and \(min-width:48rem\) and \(max-width:63\.999rem\)\{\s*svg\.fig-rows3,svg\.fig-rows3\+\.zoom-btn\{display:none!important\}", css) is not None
      and "@media screen and (min-width:64rem){svg.fig-rows2,svg.fig-rows2+.zoom-btn{display:none!important}}" in css)
check("the pilots use the rows", {"fy9-kaasut", "fy9-liike"} <= set(compact), compact)
PALETTE = {K.G, K.O, K.L, K.Q, "#e3dccb", "#ffffff", "none"}
for uid in compact:
    mod = figcat.module(str(ROOT / "lessons/units" / uid))
    check(f"{uid}: LAYOUTS names the two wider layouts", getattr(mod, "LAYOUTS", {}) == {"kartta-2": "kartta", "kartta-3": "kartta"} and {"kartta-2", "kartta-3"} <= set(mod.FIGURES))
    for lang in units.holders(uid):
        md = (units.folder(uid, lang) / "unit.md").read_text()
        got = [re.search(rf'<svg data-fig="{name}" [^>]*>.*?</svg>', md, re.S) for name in ("kartta", "kartta-2", "kartta-3")]
        ok = all(got) and md[got[0].end():got[1].start()] == "\n" == md[got[1].end():got[2].start()]
        check(f"{uid} {lang}: the three layouts stand together in unit.md", ok)
        if not ok: continue
        a, b, c = (g.group(0) for g in got)
        check(f"{uid} {lang}: the same labels and description in all three", labels(a) == labels(b) == labels(c) and len(labels(a)) > 10
              and len({re.search(r'aria-label="[^"]*"', s).group(0) for s in (a, b, c)}) == 1)
        check(f"{uid} {lang}: classes and widths", all(f'class="fig-rows{k}"' in s[:9000] and f'viewBox="0 0 {w} ' in s for k, w, s in ((1, 344, a), (2, 702, b), (3, 1060, c))))
        used = set(re.findall(r'(?:fill|stroke)="([^"]+)"', a)) | set(re.findall(r"color:(#[0-9a-f]+)", a))
        check(f"{uid} {lang}: the four colours, the hairline, white on the pill and the page's two text colours only", used <= PALETTE | {figlib.MUTED}, sorted(used - PALETTE))
        check(f"{uid} {lang}: drawn from figures.py", units.figures(uid, lang, write=False))

# ---- the built pages of the card layouts: every unit that still draws cards (none once 67.3 is in) ----
def built_pages(uids):
    found = [p for uid in uids for lang in units.holders(uid) for root in (ROOT / "site", ROOT / "preview")
             for p in [root / ("" if lang == "fi" else lang) / f"{uid}.html"] if p.is_file()]
    return sorted({(p.parent.name, p.name): p for p in reversed(found)}.values())       # site/ before preview/


STATE = """() => { const q = (c) => document.querySelector('main svg.' + c), box = (e) => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.width), Math.round(r.height)]; };
      const a = q('fig-cols1'), b = q('fig-cols2'), row = a.closest('.fig-row'); let d = a; while (d) { if (d.tagName === 'DETAILS') d.open = true; d = d.parentElement; }
      const text = row.querySelector('.fig-text').getBoundingClientRect(), rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
      return {one: a.checkVisibility(), two: b.checkVisibility(), a: box(a), b: box(b), sameHost: a.parentElement === b.parentElement, textLeft: Math.round(text.left), textRem: text.width / rem,
              scroll: document.documentElement.scrollWidth - innerWidth, right: Math.round(Math.max(a.getBoundingClientRect().right, b.getBoundingClientRect().right)),
              zoom: [...row.querySelectorAll('.zoom-btn')].filter((z) => z.checkVisibility()).length, zooms: row.querySelectorAll('.zoom-btn').length}; }"""
cards = built_pages(converted)
if not converted:
    print("note: no unit draws the card layouts, so there is no page of theirs to open")
elif not cards:
    print("note: no built page of a unit with the card layouts (python scripts/build.py <unit>): the browser part was not run")
else:
    from playwright.sync_api import sync_playwright
    from _browser import launch
    with sync_playwright() as p:
        b = launch(p)
        for built in cards:
            name = f"{built.parent.name}/{built.name}" if built.parent.name in ("en", "fi-easy") else built.name
            for w, wide in ((360, False), (390, False), (768, False), (1023, False), (1024, True), (1280, True), (1920, True)):
                pg = b.new_page(viewport={"width": w, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900)
                s = pg.evaluate(STATE)
                check(f"{name} {w} px: {'two columns' if wide else 'one column'} shows, the other has no box", s["one"] != wide and s["two"] == wide and (s["a"] if wide else s["b"])[1:] == [0, 0], s)
                check(f"{name} {w} px: the page does not scroll sideways and the figure ends inside the window", s["scroll"] <= 0 and s["right"] <= w, s)
                check(f"{name} {w} px: one zoom button shows of the two", s["zoom"] == 1 and s["zooms"] == 2 and s["sameHost"], s)
                if wide:
                    check(f"{name} {w} px: the figure is 716 px, starts at the column's left edge, and the text stays in the column", s["b"][1] == 716 and s["b"][0] == s["textLeft"] and s["textRem"] <= 38.01, s)
                elif w >= 390:
                    check(f"{name} {w} px: the figure is 358 px wide", s["a"][1] == 358, s)
                pg.close()
            pg = b.new_page(viewport={"width": 1280, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900); pg.emulate_media(media="print")
            s = pg.evaluate(STATE)
            check(f"{name} print (also on a wide page): one column", s["one"] and not s["two"], s)
            pg.close()
        b.close()

# ---- the built pages of the compact chart ----
RSTATE = """() => { const q = (k) => document.querySelector('main svg.fig-rows' + k), S = [1, 2, 3].map(q), row = S[0].closest('.fig-row') || S[0].parentElement; let d = S[0]; while (d) { if (d.tagName === 'DETAILS') d.open = true; d = d.parentElement; }
  const text = row.querySelector('.fig-text')?.getBoundingClientRect(), rem = parseFloat(getComputedStyle(document.documentElement).fontSize), shown = S.filter((s) => s.checkVisibility());
  const wide = shown.flatMap((s) => [...s.querySelectorAll('foreignObject')].map((f) => { const k = f.querySelector('.katex'); if (!k) return null; const a = f.getBoundingClientRect(), b = k.getBoundingClientRect(); return b.width > a.width + 1 ? k.textContent.slice(0, 30) + ' ' + Math.round(b.width) + '>' + Math.round(a.width) : null; }).filter(Boolean));
  return {shown: S.map((s) => s.checkVisibility()), box: S.map((s) => { const r = s.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.width), Math.round(r.height)]; }), sameHost: S.every((s) => s.parentElement === S[0].parentElement),
          textLeft: text ? Math.round(text.left) : null, textRem: text ? text.width / rem : 0, scroll: document.documentElement.scrollWidth - innerWidth, right: Math.round(Math.max(...S.map((s) => s.getBoundingClientRect().right))),
          zoom: [...row.querySelectorAll('.zoom-btn')].filter((z) => z.checkVisibility()).length, wide}; }"""
pages = [p for uid in compact for lang in units.holders(uid) for root in (ROOT / "site", ROOT / "preview")
         for p in [root / ("" if lang == "fi" else lang) / f"{uid}.html"] if p.is_file()]
pages = list({(p.parent.name, p.name): p for p in reversed(pages)}.values())       # site/ before preview/
if not pages:
    print("note: no built page of a unit with the compact chart (python scripts/build.py fy9-kaasut): the browser part was not run")
else:
    from playwright.sync_api import sync_playwright
    from _browser import launch
    with sync_playwright() as p:
        b = launch(p)
        for built in sorted(pages):
            name = f"{built.parent.name}/{built.name}" if built.parent.name in ("en", "fi-easy") else built.name
            for w, cols in ((360, 1), (390, 1), (767, 1), (768, 2), (1023, 2), (1024, 3), (1280, 3), (1920, 3)):
                pg = b.new_page(viewport={"width": w, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900)
                s = pg.evaluate(RSTATE); want = [k == cols for k in (1, 2, 3)]
                check(f"{name} {w} px: {cols} column(s) show, the others have no box", s["shown"] == want and all(bx[1:] == [0, 0] for bx, on in zip(s["box"], want) if not on), s)
                check(f"{name} {w} px: the page does not scroll sideways and the figure ends inside the window", s["scroll"] <= 0 and s["right"] <= w, s)
                check(f"{name} {w} px: no label is wider than its box", not s["wide"], s["wide"])
                check(f"{name} {w} px: at most one zoom button shows", s["zoom"] <= 1 and s["sameHost"], s)
                if cols > 1 and s["textLeft"] is not None:
                    check(f"{name} {w} px: the text over the figure stays in the column", s["textRem"] <= 38.01, s)
                if cols == 3 and s["textLeft"] is not None: check(f"{name} {w} px: three columns start at the column's left edge", s["box"][2][0] == s["textLeft"], s)
                if cols == 2: check(f"{name} {w} px: two columns at their own size (702 px), centred on the page", abs(s["box"][1][1] - 702) <= 2 and abs(2 * s["box"][1][0] + s["box"][1][1] - w) <= 16, s["box"])
                if w >= 1280: check(f"{name} {w} px: three columns at their own size, 1060 units", abs(s["box"][2][1] - 1060) <= 16, s["box"])
                pg.close()
            pg = b.new_page(viewport={"width": 1280, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900); pg.emulate_media(media="print")
            s = pg.evaluate(RSTATE)
            check(f"{name} print (also on a wide page): one column of rows", s["shown"] == [True, False, False], s)
            pg.close()
        b.close()
print(f"{fails} failure(s)"); sys.exit(1 if fails else 0)
