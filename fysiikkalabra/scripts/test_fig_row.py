"""Test that a figure beside its text never squeezes the text (fy3-6 and fy7-14 at 1280 px, 2026-11-18).

build.py fig_rows sets a figure and the paragraph it explains as one unit, and from 62.5 rem site.css puts the two side
by side (.fig-row.side: a 38 rem text column and a 26 rem figure column). Inside the Teoria box (details.theory-box, one
reading column, about 616 px inside) the grid shared that width, the text got half of it (288 px) and its formula spilled
over; the main push-to-main smoke test does not open those pages, so main went red unseen.

Since work queue 114 (teacher 2026-12-25, "pääseekö näistä ylimääräisistä rivivaihdoista eroon") the text runs on
beside a figure that is taller than it: build.py fig_flow moves the blocks that follow the unit into .fig-flow.

Every built page that has a `.fig-row.side`, at 1100, 1280, 1440 and 1920 px, with every box closed and then open:
  - nothing of the text column lies on the figure, and nothing that follows the unit does;
  - when a block that can run beside a figure (PULLABLE) still follows a unit, the unit's column reaches the figure's
    bottom (at most 40 px short of it): no empty stretch waits for the figure to end;
  - the flow starts at most 40 px under the text, at the text's left edge, and holds no new section (h2, h3.theory-h,
    a boxed section);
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
  const R = (e) => e.getBoundingClientRect(), name = (e) => '"' + e.textContent.trim().slice(0, 50) + '"';
  // the blocks that may stand beside a taller figure (build.py fig_flow PULL_BLOCK)
  const PULLABLE = 'p:not(:has(svg)), ul, ol, h4, aside.stop-think, dl.kaavat, div.johda, div.eq-chain, table, div.tbl-pair, figure.unit-photo:not(.wide), div.fig-row.stack:not(:has(svg.fig-cols2, svg.fig-rows2))';
  for (const r of document.querySelectorAll('.fig-row.side')) {
    if (!r.checkVisibility() || getComputedStyle(r).display !== 'grid') continue;
    const t = r.querySelector(':scope > .fig-text'), f = r.querySelector(':scope > .fig'), fr = R(f);
    const cols = [...r.querySelectorAll(':scope > .fig-text, :scope > .fig-more, :scope > .fig-flow')];
    const flow = r.querySelector(':scope > .fig-flow');
    const end = Math.max(...cols.map((c) => R(c.lastElementChild || c).bottom));
    const hits = (e) => { const b = R(e); return b.width && b.height && b.right > fr.left + 1 && b.left < fr.right - 1 && b.bottom > fr.top + 1 && b.top < fr.bottom - 1; };
    for (const c of cols) for (const e of c.querySelectorAll('*')) {
      if (e.closest('.katex, svg, mjx-container') && !e.matches('svg, .katex-display')) continue;
      if (e.checkVisibility() && hits(e)) { out.push('a block of the text column lies on the figure: ' + name(e)); break; }
    }
    let n = r.nextElementSibling;
    for (let x = n; x; x = x.nextElementSibling) if (x.checkVisibility() && hits(x)) { out.push('the block after the unit lies on its figure: ' + name(x)); break; }
    if (n && n.matches(PULLABLE) && fr.bottom - end > 40) out.push(`${Math.round(fr.bottom - end)} px empty under the text beside the figure although "${n.textContent.trim().slice(0, 30)}" could run there: ${name(t)}`);
    if (flow && flow.firstElementChild) {
      const head = cols.filter((c) => c !== flow), first = flow.firstElementChild;
      const gap = R(first).top - R(head[head.length - 1].lastElementChild || head[head.length - 1]).bottom;
      if (gap > 40 || gap < -1) out.push(`the flow starts ${Math.round(gap)} px under the text: ${name(t)}`);
      if (Math.abs(R(first).left - R(t).left) > 1 && !first.matches('figure, h4')) out.push('the flow is not at the left edge of the text: ' + name(first));
      if (flow.querySelector(':scope > h2, :scope > h3.theory-h, :scope > details.theory-box')) out.push('a new section runs beside a figure of another section: ' + name(t));
    }
  }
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
        for width in (1100, 1280, 1440, 1920):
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
print(f"{'FAIL' if bad else 'ok  '} figure units on {len(pages)} pages (shard {shard}) at 1100, 1280, 1440 and 1920 px" + (f", {bad} failing" if bad else ""))
sys.exit(1 if bad else 0)
