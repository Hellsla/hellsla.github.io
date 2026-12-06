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
With a browser (the built page of the pilot, site/ or preview/; skipped with a note when there is none):
  - from 1024 px the two-column layout shows and may be wider than the reading column, under it the one-column layout;
    the other is display:none (read aloud once, and check_layout.py skips it: no box); the text over the figure stays
    in the column; the page never scrolls sideways; one zoom button shows; in print one column.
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
converted = sorted(p.parent.name for p in (ROOT / "lessons/units").glob("*/figures.py") if "import tunnistuskaavio" in p.read_text())
check("the pilot is converted", "fy9-lampo" in converted, converted)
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
for uid in converted:
    for lang in units.holders(uid):
        check(f"{uid} {lang}: the reviews hold (teacher-approved figures, B 282)", units.status(uid, lang)["state"] == "reviewed", units.status(uid, lang))

# ---- the built page ----
built = next((p for p in (ROOT / "site" / "fy9-lampo.html", ROOT / "preview" / "fy9-lampo.html") if p.is_file()), None)
if not built:
    print("note: no built fy9-lampo page (python scripts/build.py fy9-lampo): the browser part was not run")
else:
    from playwright.sync_api import sync_playwright
    from _browser import launch
    STATE = """() => { const q = (c) => document.querySelector('main svg.' + c), box = (e) => { const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.width), Math.round(r.height)]; };
      const a = q('fig-cols1'), b = q('fig-cols2'), row = a.closest('.fig-row'); let d = a; while (d) { if (d.tagName === 'DETAILS') d.open = true; d = d.parentElement; }
      const text = row.querySelector('.fig-text').getBoundingClientRect(), rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
      return {one: a.checkVisibility(), two: b.checkVisibility(), a: box(a), b: box(b), sameHost: a.parentElement === b.parentElement, textLeft: Math.round(text.left), textRem: text.width / rem,
              scroll: document.documentElement.scrollWidth - innerWidth, right: Math.round(Math.max(a.getBoundingClientRect().right, b.getBoundingClientRect().right)),
              zoom: [...row.querySelectorAll('.zoom-btn')].filter((z) => z.checkVisibility()).length, zooms: row.querySelectorAll('.zoom-btn').length}; }"""
    with sync_playwright() as p:
        b = launch(p)
        for w, wide in ((360, False), (390, False), (768, False), (1023, False), (1024, True), (1280, True), (1920, True)):
            pg = b.new_page(viewport={"width": w, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900)
            s = pg.evaluate(STATE)
            check(f"{w} px: {'two columns' if wide else 'one column'} shows, the other has no box", s["one"] != wide and s["two"] == wide and (s["a"] if wide else s["b"])[1:] == [0, 0], s)
            check(f"{w} px: the page does not scroll sideways and the figure ends inside the window", s["scroll"] <= 0 and s["right"] <= w, s)
            check(f"{w} px: one zoom button shows of the two", s["zoom"] == 1 and s["zooms"] == 2 and s["sameHost"], s)
            if wide:
                check(f"{w} px: the figure is 716 px, starts at the column's left edge, and the text stays in the column", s["b"][1] == 716 and s["b"][0] == s["textLeft"] and s["textRem"] <= 38.01, s)
            elif w >= 390:
                check(f"{w} px: the figure is 358 px wide", s["a"][1] == 358, s)
            pg.close()
        pg = b.new_page(viewport={"width": 1280, "height": 900}); pg.goto(built.as_uri()); pg.wait_for_timeout(900); pg.emulate_media(media="print")
        s = pg.evaluate(STATE)
        check("print (also on a wide page): one column", s["one"] and not s["two"], s)
        pg.close(); b.close()
print(f"{fails} failure(s)"); sys.exit(1 if fails else 0)
