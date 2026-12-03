"""Test that a figure beside its text never squeezes the text (fy3-6 and fy7-14 at 1280 px, 2026-11-18).

build.py fig_rows sets a figure and the paragraph it explains as one unit, and from 62.5 rem site.css puts the two side
by side (.fig-row.side: a 38 rem text column and a 26 rem figure column). Inside the Teoria box (details.theory-box, one
reading column, about 616 px inside) the grid shared that width, the text got half of it (288 px) and its formula spilled
over; the main push-to-main smoke test does not open those pages, so main went red unseen.

Every built page that has a `.fig-row.side`, at 1280 and 1920 px with every box open:
  - a side-by-side unit's text column is at least 30 rem wide (the width fig_side assumes), wherever the unit stands;
  - a unit inside a details box stands under its text, not beside it, and is marked .stack, not .side (the class
    is what test_inquiry compares the rendering with; build.py fig_rows);
  - no text column of a figure unit has content wider than itself;
  - the text of a side-by-side unit starts at the unit's top (never centred), the paragraphs it took in (.fig-more) stand
    under its text in the same column, and the figure is in the right column (work queue 8e, 11 U3, 2026-11-25);
  - two small tables (.tbl-pair) on a wide screen stand side by side and neither is wider than its half.
Usage: python scripts/test_fig_row.py [--shard i/n] [page-id ...]
--shard i/n takes every n-th page of the sorted list, starting from the i-th (CI's jobs: each page in exactly one)."""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from _browser import launch
from playwright.sync_api import sync_playwright

SITE = HERE.parent / "site"
args = sys.argv[1:]
shard = "0/1"
if "--shard" in args:
    k = args.index("--shard"); shard = args[k + 1]; del args[k:k + 2]
si, sn = (int(x) for x in shard.split("/"))
if not 0 <= si < sn: sys.exit(f"--shard {shard}: not i/n with 0 <= i < n")
only = set(args)
pages = [p for p in sorted(SITE.glob("*.html")) + sorted(SITE.glob("*/*.html"))
         if "-" in p.stem and (not only or p.stem in only) and ("fig-row side" in p.read_text(encoding="utf-8") or "tbl-pair" in p.read_text(encoding="utf-8"))][si::sn]

JS = """() => {
  const out = [];
  for (const r of document.querySelectorAll('.fig-row')) {
    if (!r.checkVisibility()) continue;
    const t = r.querySelector(':scope > .fig-text'), side = r.classList.contains('side');
    const box = r.closest('details');
    if (t.scrollWidth > t.clientWidth + 1) out.push(`text column ${t.clientWidth} px has content ${t.scrollWidth} px wide: "${t.textContent.trim().slice(0, 50)}"`);
    if (side && getComputedStyle(r).display === 'grid' && t.clientWidth < 30 * 16) out.push(`side-by-side text column only ${t.clientWidth} px: "${t.textContent.trim().slice(0, 50)}"`);
    if (side && getComputedStyle(r).display === 'grid') {
      const f = r.querySelector(':scope > .fig'), m = r.querySelector(':scope > .fig-more'), rt = r.getBoundingClientRect();
      if (t.getBoundingClientRect().top - rt.top > 2) out.push(`the text does not start at the top of its unit: "${t.textContent.trim().slice(0, 50)}"`);
      if (f.getBoundingClientRect().left < t.getBoundingClientRect().right) out.push(`the figure is not in the right column: "${t.textContent.trim().slice(0, 50)}"`);
      if (m && (m.getBoundingClientRect().top < t.getBoundingClientRect().bottom - 1 || m.getBoundingClientRect().left !== t.getBoundingClientRect().left)) out.push(`the paragraphs beside a tall figure are not under the text: "${t.textContent.trim().slice(0, 50)}"`);
    }
    if (box && side) out.push(`a unit inside a closed-box (details) is marked .side though it is stacked: "${t.textContent.trim().slice(0, 50)}"`);
    if (box && getComputedStyle(r).display === 'grid') out.push(`a unit inside a closed-box (details) is beside its text: "${t.textContent.trim().slice(0, 50)}"`);
  }
  for (const p of document.querySelectorAll('.tbl-pair')) {
    if (!p.checkVisibility() || p.closest('details')) continue;
    const [a, b] = p.children, ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
    if (p.getBoundingClientRect().width > 36 * 16 && Math.abs(ra.top - rb.top) > 2) out.push('two small tables are stacked although there is room for both: "' + a.textContent.trim().slice(0, 40) + '"');
    if (a.scrollWidth > a.clientWidth + 1 || b.scrollWidth > b.clientWidth + 1) out.push('a table of a pair scrolls sideways: "' + a.textContent.trim().slice(0, 40) + '"');
  }
  return out; }"""

bad = 0
with sync_playwright() as pw:
    b = launch(pw)
    page = b.new_page(viewport={"width": 1280, "height": 800})
    for f in pages:
        for width in (1280, 1920):
            page.set_viewport_size({"width": width, "height": 800})
            page.goto(f.as_uri(), wait_until="domcontentloaded")
            page.evaluate("document.fonts.ready.then(() => true)")
            page.wait_for_timeout(150)
            found = page.evaluate(JS)
            page.evaluate("document.querySelectorAll('details').forEach((d) => { d.open = true; })")
            page.wait_for_timeout(150)
            found += [x for x in page.evaluate(JS) if x not in found]
            tag = f"{f.relative_to(SITE).with_suffix('')} at {width} px"
            if found:
                bad += 1
                print(f"FAIL {tag}", flush=True)
                for x in found: print("  " + x, flush=True)
    b.close()
print(f"{'FAIL' if bad else 'ok  '} figure units on {len(pages)} pages (shard {shard}) at 1280 and 1920 px" + (f", {bad} failing" if bad else ""))
sys.exit(1 if bad else 0)
