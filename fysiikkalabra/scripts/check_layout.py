r"""Layout check of built lesson pages. Usage: python scripts/check_layout.py [page-id ...] [--width 360] [--site] [--dir <folder of built pages>]

Opens each page in preview/ (or site/) at a viewport (360 by default; CI runs 360, 390, 768, 1024, 1280, 1440 and
1920, and 640 for a 1280 px window at 200 % zoom) and checks it in three states, because a page that is fine closed
can break when the student opens things (teacher 2026-10-27, "avautuvat kortit"):

  closed   as the page loads
  hints    the first hint and the solution of every task open, the first box of every group open
  open     every <details> open (hints, solutions, optional tasks, Ennusta, exercise levels, exit ticket answers) and
           every hidden feedback, model answer and worked-example stage shown, as after a student has answered all

In each state it reports:
  overflow   a formula that is clipped: its last glyph beyond the box that shows it (a calculation row or a long inline formula
             that must be scrolled to, "m/s" cut to "m/"; teacher 2026-11-15), in every open state, solutions included;
             a formula KaTeX cannot parse, or an element wider than its box: display formulas (.katex-display), inline formulas that cannot wrap (a
             long \dfrac), inline SVG figures, the page itself, a table wider than its box (no table scrolls sideways, teacher
             2026-11-08: long words break at soft hyphens, scripts/tablefit.py), a calculation row whose left
             side runs into its right side or wraps although the chain has room (2026-10-31)
  svg-text   a figure label that overlaps another label or leaves the figure (NOTES 3)
  svg-image  the picture file of a figure drawn on one (scripts/figimage.py) did not load, or does not fill its figure's width
  column     a column whose content spills into its neighbour
  text       text wider than a reading column (44rem, about 80 characters)
  overlap    two blocks of the same group drawn over each other (task cards, figure units, solution steps, options)
  order      a task card shown above the one before it in the reading order
  gap        a two-column row where one column is far taller than the other, leaving a large empty area beside the
             shorter one (a card that grows beside a short one; a figure beside a much longer text). The simulation
             and the worked example's problem are sticky beside their column and are not counted.
  small      reading text under 17 px (a phone never gets smaller text) or a control under 40 px tall
  figgap     a figure unit beside its text (.fig-row.side): the text or the figure does not start at the unit's top; the column
             beside the figure (text and what runs on after it, .fig-flow) ends over 40 px above it although the next block
             could run there (work queue 114, teacher 2026-12-25), or over 190 px when it cannot (230 px beside a photograph or before a new
             section);
             or the figure ends over 190/230 px above its own text (work queue 8e, 11 U3)
  datafig    a small table beside a figure (.data-fig): stacked although both fit, overlapping, its caption wrapped to a
             narrow column, or an empty strip at the table's right edge (work queue 22, teacher 2026-11-19)
  sidehead   the header or the path over the tasks' side panel (from 1100 px; teacher 2026-12-01): with "Avaa tehtävät teorian
             viereen" open, any header or path control that reaches over the panel, a header link still showing, or
             Edellinen / Seuraava still with their words, or a stage-bar chip under Kuuntele; the normal view must keep its links and words (state "side")
  bigbtn     the "Avaa isoksi" icon of a task card (.ex-big, at the card's top right corner) over the task's text: its box cuts a line
             of the card's text (work queue 0a2, audits FY1 #997/#1004, FY6, FY7 #992; the icon was taller than the head row it sits in
             and covered the end of the first line), in every state and in the tasks' side panel (state "side")
  sarow      the self-assessment levels (.sa-opts, work queue 40.4): the five levels not on one row, or one narrower or lower than 40 px
             (a phone shows them as one coloured row without names; from 640 px each chip carries its name)
  study      the groups of tips on Näin opiskelet (.study-group: "When you are stuck", "If you use AI"; teacher 2026-12-02): a group
             with under 24 px of space above it, a heading at the level of its items or not larger than theirs, a group that is
             not a card of its own (no border), a heading under 40 px tall or hidden, or, in a window under 40rem, an open group
             (the headings come first) (work queue 35)
  prior      Pohjatiedot (details.prior, work queue 48 PR 2; plan 6): more than one such block, a summary under 44 px tall, on a phone (under
             700 px) a block that is open as the page loads or whose closed height is over 64 px (the old block was 111 px at 360 px; the aim is
             about 56) at any width, a block open as the page loads (closed by default everywhere, teacher 2026-12-05), where the illustration
             and the Tällä tunnilla opit card stand side by side a block whose right edge is not the card's, an open row wider than the window
             or a link under 40 px tall
  heading    a stage heading hidden under the sticky navigation after following its link (closed state only)
A page with the exam mode (the minikoe pages, the practice exam) is checked in two more states, "exam" (started, two tasks chosen, the clock
bar at the foot of the window) and "exam-ended-*" (ended: the result, then the three states above).
Each finding names where it is (work queue 5, 2026-11-16): the nearest block with an id (the task "#fy8-1-L2-08", the
stage "#teoria"), the open box, the solution step and the element ("at #fy8-1-L2-08 > details.solution > step
"Substitution" > div.eq-chain"); a page wider than the window names the deepest element past its edge. For CI's
verdict run it in CI's browser image: python scripts/ci_env.py run python scripts/check_layout.py <id> --width 360.
Exit status 1 on any finding."""
import os, re, sys, pathlib
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from _browser import launch
from courses import ROOT
import i18n
args = [a for a in sys.argv[1:] if not a.startswith("--")]
width = int(sys.argv[sys.argv.index("--width") + 1]) if "--width" in sys.argv else 360
args = [a for a in args if a != str(width) and (a != sys.argv[sys.argv.index("--dir") + 1] if "--dir" in sys.argv else True)]
only = set(args)   # none: every page; CI on a pull request passes the pages scripts/ci_scope.py names
OUT = pathlib.Path(sys.argv[sys.argv.index("--dir") + 1]) if "--dir" in sys.argv else ROOT / "site" if "--site" in sys.argv else ROOT / "preview" if (ROOT / "preview" / "index.html").exists() else ROOT / "site"   # --site: the published pages (CI)

CLIPPED = "clipped or scrolling, not fully shown: "
# page <TAB> formula: what the pages already had when the check was added (2026-11-15); never added to by hand. One file per
# course, docs/clipped-formulas/<group>.tsv (work queue 5, 2026-11-16: two courses' pull requests never touch the same
# file); CLIPPED_KNOWN names another folder or a single file (a test).
KNOWN = pathlib.Path(os.environ.get("CLIPPED_KNOWN") or ROOT / "docs" / "clipped-formulas")
KNOWN_HEAD = ("# Formulas that were clipped on a phone (360 or 390 px, solutions open) when check_layout.py learned to see them (teacher 2026-11-15, work queue 5b).\n"
              "# page<TAB>formula. A page may keep them until its text changes; any other clipped formula fails the check. Rows are only ever removed\n"
              "# (fix the formula and delete its row; the file with its last row); written by `check_layout.py --write-known`, never by hand.\n")


def group(key):
    """The file a page's rows live in: its course (fy4-3, en/fy4-3, FY4-sovella, FY4-koe -> FY4), else the first part of
    its id (tvt-kulmakerroin -> tvt)."""
    page = key.split("/")[-1]
    m = re.match(r"(?i)(fy|ke)(\d+)\b", page)
    return f"{m.group(1).upper()}{m.group(2)}" if m else page.split("-")[0]


def read_known(path):
    files = [path] if path.is_file() else sorted(path.glob("*.tsv")) if path.is_dir() else []
    out = set()
    for f in files:
        for l in f.read_text().splitlines():
            if not l or l.startswith("#"): continue
            row = tuple(l.split("\t", 1))
            if path.is_dir() and group(row[0]) != f.stem: sys.exit(f"{f}: the row of {row[0]} belongs in {group(row[0])}.tsv")
            out.add(row)
    return out


known = read_known(KNOWN)
write_known = "--write-known" in sys.argv   # add what this run finds to docs/clipped-formulas/ (once, from a full run at 360 and 390 px)
found_known = set()

JS = """() => {
  if (window.flFitMath) window.flFitMath();   // lesson.js: a too-wide inline formula gets its own scrolling line (kx-wide)
  if (window.flFitTables) window.flFitTables();   // lesson.js: a table still too wide for its box is stacked
  const out = [], V = (e) => e.checkVisibility();
  // where a finding is (work queue 5, QUALITY.md): the nearest block with an id (a task "#fy8-1-L2-08", a stage "#teoria"), the
  // solution step it is in, and the element itself, so a failure names what to fix without a screenshot
  const tag = (e) => e.tagName.toLowerCase() + (e.classList.length ? '.' + [...e.classList].slice(0, 2).join('.') : '');
  const W = (e) => {
    if (!e || !e.closest) return '';
    const parts = [], id = e.parentElement && e.parentElement.closest('[id]:not(main, body, html, #sim-root)');
    if (id) parts.push('#' + id.id);
    const d = e.closest('details'); if (d && d !== id && (!id || id.contains(d))) parts.push(tag(d));
    const st = e.closest('.sol-step'), lab = st && st.querySelector('.sol-label');
    if (lab) parts.push('step "' + lab.textContent.trim().slice(0, 30) + '"');
    const own = e.closest('.eq-chain, .kx-wide, .katex-display, table, svg, figure') || e;
    parts.push(tag(own));
    return parts.join(' > ');
  };
  // the page itself is wider than the window: name the deepest element that reaches past the window's right edge
  const widest = () => {
    let hit = null; const vw0 = document.documentElement.clientWidth;
    for (const e of document.querySelectorAll('body *')) {
      if (!e.checkVisibility() || e.closest('svg') && e.tagName.toLowerCase() !== 'svg') continue;
      const r = e.getBoundingClientRect(); if (r.width && r.right > vw0 + 1) hit = e;   // document order: the last one is the deepest
    }
    return hit ? W(hit) : '';
  };
  const el = document.scrollingElement, vw = document.documentElement.clientWidth;
  // From 1600 px the whole page is drawn larger (site.css, 2026-11-11: the root size grows to 117.65 % at 1920 px, every
  // size of the site is in rem). K is that enlargement, 1 under 1600 px. The limits below that are a length of the
  // drawing itself (a figure label 1 px over the figure's edge or over another label, 240 px empty beside a column) are
  // counted in the page's own scale, so the
  // same layout passes or fails alike at 1280 px and enlarged at 1920 px; every other limit stays in real pixels.
  const K = Math.max(1, parseFloat(getComputedStyle(document.documentElement).fontSize) / 16);
  if (el.scrollWidth > el.clientWidth + 1) out.push({what: 'page', over: el.scrollWidth - el.clientWidth, text: '', at: widest()});
  for (const d of document.querySelectorAll('.katex-display')) {
    if (!d.checkVisibility()) continue;
    if (d.scrollWidth > d.clientWidth + 3) {   // KaTeX's struts (vlist-t2, margin -2px) may stick out 2 px without anything showing
      const ann = d.querySelector('annotation');
      out.push({at: W(d), what: 'formula', over: d.scrollWidth - d.clientWidth, text: ann ? ann.textContent.slice(0, 90) : ''});
    }
  }
  for (const e of document.querySelectorAll('main .katex-error'))   // a formula KaTeX could not parse (as split into rows, too)
    out.push({at: W(e), what: 'formula', over: 0, text: 'KaTeX error: ' + (e.getAttribute('title') || e.textContent).slice(0, 90)});
  for (const k of document.querySelectorAll('main .katex')) {
    if (!k.checkVisibility() || k.closest('.katex-display, .eq-chain, table, svg, #sim-root')) continue;   // a calculation in rows (.eq-chain) scrolls sideways as a whole
    const box = k.closest('p, li, .steps, .stage') || k.parentElement;
    const over = Math.round(k.getBoundingClientRect().right - (k.closest('.kc-card') ? box.getBoundingClientRect().right : Math.min(box.getBoundingClientRect().right, vw)));   // a concept card's own box is the limit
    if (over > 1) { const ann = k.querySelector('annotation'); out.push({at: W(k), what: 'formula', over, text: 'inline, cannot wrap: ' + (ann ? ann.textContent.slice(0, 70) : '')}); }
  }
  // clipped: a formula whose ink runs past the edge of what shows it (teacher 2026-11-15; fy8-1, fy8-2: "m/s" cut to "m/" in a
  // solution's calculation row, which scrolls sideways on its own, and a long inline formula, which scrolls on its own line).
  // A reviewer sees a screenshot, so what has to be scrolled to is cut off. The limit is the nearest box that clips (overflow
  // other than visible: a calculation chain, a scrolling formula line, a concept card) or the window, measured to the last
  // glyph; a formula cannot rely on scrolling. (display formulas have their own check above)
  const ink = (k) => [...k.querySelectorAll('.katex-html *')].filter((e) => !e.children.length && e.textContent.trim()).reduce((m, e) => Math.max(m, e.getBoundingClientRect().right), 0);
  for (const k of document.querySelectorAll('main .katex')) {
    if (vw > 480 || !V(k) || k.parentElement.closest('.katex') || k.closest('.katex-display, svg, #sim-root, thead, .sim-tex-layer, .fig-tex')) continue;   // a phone's width: what a student scrolls to on a laptop is not the finding
    let lim = vw;
    for (let a = k.parentElement; a && a !== document.body; a = a.parentElement) {
      if (getComputedStyle(a).overflowX === 'visible' || !a.clientWidth) continue;
      lim = Math.min(lim, a.getBoundingClientRect().left + a.clientLeft + a.clientWidth);
    }
    const hidden = Math.max(Math.round(ink(k) - lim), getComputedStyle(k).overflowX === 'visible' ? 0 : k.scrollWidth - k.clientWidth);
    if (hidden > 3) { const ann = k.querySelector('annotation'); out.push({at: W(k), what: 'formula', over: hidden, text: 'clipped or scrolling, not fully shown: ' + (ann ? ann.textContent.slice(0, 70) : '')}); }
  }
  for (const s of document.querySelectorAll('article svg:not(.fig-hero)')) {   // a label's patch (figlib bg) is the colour of the card behind the figure (K18, 117.3)
    if (!V(s)) continue;
    const vb = s.viewBox.baseVal;
    if ([...s.querySelectorAll(':scope > rect')].some((r) => r.width.baseVal.value >= vb.width - 1 && r.height.baseVal.value >= vb.height - 1)) continue;   // a figure with drawn paper of its own
    let behind = null;
    for (let a = s; a && !behind; a = a.parentElement) { const c = getComputedStyle(a).backgroundColor; if (c !== 'rgba(0, 0, 0, 0)') behind = c; }
    for (const l of s.querySelectorAll('.fig-tex span[style*="background"]')) {
      const c = getComputedStyle(l).backgroundColor;
      if (behind && c !== behind) { out.push({at: W(s), what: 'patch', over: 0, text: 'label patch ' + c + ' on ' + behind + ': ' + ((l.querySelector('annotation') || {}).textContent || l.textContent).slice(0, 40)}); break; }
    }
  }
  for (const c of document.querySelectorAll('main .eq-chain')) {   // a calculation set as rows (mathlayout.py): its left side must neither spill into the right one
    if (!V(c)) continue;                                          // nor wrap while the chain has room (teacher 2026-10-31, the visual reviewer's fy1-4 and fy3-7 findings)
    const room = c.parentElement.getBoundingClientRect().width - c.getBoundingClientRect().width;
    for (const l of c.querySelectorAll('.eq-l')) {
      const k = l.querySelector('.katex'); if (!k) continue;
      const ann = k.querySelector('annotation'), txt = ann ? ann.textContent.slice(0, 70) : '';
      const kr = k.getBoundingClientRect(), lr = l.getBoundingClientRect();
      if (kr.right > lr.right + 2) out.push({at: W(k), what: 'formula', over: Math.round(kr.right - lr.right), text: 'calculation row: left side runs into the right side: ' + txt});
      const bs = [...k.querySelectorAll('.base')].map((b) => b.getBoundingClientRect());   // KaTeX splits a formula into bases at its operators; a tall base (a fraction) starts higher on the same line,
      const wrapped = bs.some((b) => b.top > bs[0].bottom - 2);                           // so a row has wrapped only when a base starts below the first one's bottom
      if (wrapped && room > 40) out.push({at: W(k), what: 'formula', over: Math.round(room), text: 'calculation row: left side wraps though the chain has room: ' + txt});
    }
  }
  for (const t of document.querySelectorAll('table')) {
    if (t.closest('#sim-root') || !t.checkVisibility()) continue;
    const box = t.parentElement, cs = getComputedStyle(box), room = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const over = Math.max(t.scrollWidth - t.clientWidth, Math.round(t.getBoundingClientRect().width - room));   // it would scroll, or it is wider than its box (no table scrolls, 2026-11-08)
    if (over > 1) out.push({at: W(t), what: 'table', over, text: t.innerText.replace(/\\s+/g, ' ').slice(0, 60)});
    if (!t.classList.contains('tbl-stack')) for (const k of t.querySelectorAll('th .katex, td .katex')) {   // a cell's formula that scrolls in its column: "E_distri" in a
      if (k.scrollWidth > k.clientWidth + 3) { out.push({at: W(k), what: 'table', over: k.scrollWidth - k.clientWidth, text: 'formula in a cell scrolls, not fully shown: ' + ((k.querySelector('annotation') || {}).textContent || '').slice(0, 50)}); break; }   // heading (en/fy3-15, 2026-11-16)
    }
    if (t.classList.contains('tbl-stack')) for (const c of t.querySelectorAll('td, tbody th')) {   // a stacked table (lesson.js): its label must not run into its value
      const l = c.querySelector(':scope > .tbl-lab'), v = c.querySelector(':scope > .tbl-val');   // ("E_district heating (GWh)" over 1190 at 390 px, en/fy3-15, 2026-11-16)
      if (!l || !v || !v.textContent.trim()) continue;
      const vr = v.getBoundingClientRect(), vl = vr.left, lr = Math.max(ink(l), l.getBoundingClientRect().left + l.scrollWidth);
      if (lr > vl + 1 && l.getBoundingClientRect().bottom > vr.top + 2) { out.push({at: W(l), what: 'table', over: Math.round(lr - vl), text: 'stacked table: label runs into its value: ' + l.textContent.trim().slice(0, 50)}); break; }
    }
  }
  for (const c of document.querySelectorAll('main .eq-chain')) {   // regression 2026-11-04: rows of a calculation collapsed to 0 px (kx-wide inside the grid)
    if (!c.checkVisibility()) continue;
    for (const k of c.querySelectorAll('.katex')) if (k.getBoundingClientRect().width < 4) { out.push({at: W(k), what: 'formula', over: 0, text: 'calculation row collapsed: ' + ((k.querySelector('annotation') || {}).textContent || '').slice(0, 60)}); break; }
  }
  for (const s of document.querySelectorAll('main svg')) {
    const r = s.getBoundingClientRect();
    if (!r.width || !V(s) || s.closest('.kx-wide, .eq-chain')) continue;   // a figure drawn in two layouts (scripts/tunnistuskaavio.py: svg.fig-cols1, svg.fig-cols2, or the compact chart's svg.fig-rows1, -rows2, -rows3) shows one of them: the hidden one is display:none, has no box and is skipped here, and the one that shows is measured at this width (test_tunnistuskaavio.py); a root sign inside a wide formula's own scrolling line (lesson.js kx-wide) scrolls with it; a picture in a closed <details> has a box but is not drawn (content-visibility), and the 'open' state measures it once it shows (2026-11-11: the root sign of a display formula in fy1-4's closed sim box, laid out at the closed box's width)
    const card = s.closest('.kc-card'), lim = card ? card.getBoundingClientRect().right : vw;   // a concept card's own box is the limit
    if (r.right > lim + 1) out.push({at: W(s), what: 'svg', over: Math.round(r.right - lim), text: s.getAttribute('aria-label') || ''});
    for (const im of s.querySelectorAll('image')) {      // a figure drawn on a picture file (scripts/figimage.py, work queue 24): the file loaded, and it fills the figure's place
      let b = im.getBoundingClientRect();
      const ci = /^inset\(([\d.]+)%(?: ([\d.]+)%)?/.exec(getComputedStyle(im).clipPath);   // the picture is cut on its own element (site.css, 2026-12-07; an svg-wide clip-path cut figure labels): its drawn part is the box inside that inset, and a picture placed a few units past the figure's edge (the baked-in 3-4 px border, figimage) only loses the part that is cut
      if (ci) { const dy = b.height * ci[1] / 100, dx = b.width * (ci[2] === undefined ? ci[1] : ci[2]) / 100; b = {left: b.left + dx, right: b.right - dx, width: b.width - 2 * dx}; }
      if (!((window.__figimg || {})[im.getAttribute('href')] > 0)) out.push({at: W(s), what: 'svg-image', over: 0, text: 'the picture did not load: ' + im.getAttribute('href')});
      else if (b.left < r.left - 3 || b.right > r.right + 3 || b.width < r.width * 0.3) out.push({at: W(s), what: 'svg-image', over: Math.round(Math.max(r.left - b.left, b.right - r.right)), text: 'the picture is not in its figure: ' + im.getAttribute('href')});
    }
    const T = [...s.querySelectorAll('text'), ...s.querySelectorAll('foreignObject')].map((t) => ({t: t.textContent.trim().slice(0, 40), b: (t.querySelector('.katex, div') || t).getBoundingClientRect(), k: t.querySelector('.katex')?.getBoundingClientRect()})).filter((x) => x.t);
    // the 1 px allowance in the page's own scale (K), like the overlap below; an enlarged drawing is also placed on whole
    // pixels again, which moved a label 0.09 px past K (FY4-sovella, 0.92 px at 1280 px, 1.27 px at 1920 px), so the
    // enlarged page gets a quarter pixel for that. Under 1600 px the allowance is 1 px as before.
    const E = K > 1 ? K + 0.25 : 1;
    // a figure drawn on a picture file has no padding (site.css `article svg:has(> image)`, teacher 2026-12-04: no white edge round the
    // picture): its label is measured by its own formula (.katex), not by the label's box, which can run past the figure's edge as empty
    // slack (fy4-14: a left-aligned "v" in a 39 px box that ends 7 px past the picture) where the old 0.4 rem padding hid it
    const IMG = !!s.querySelector(':scope > image');
    // a picture figure no longer clips (site.css, 2026-12-07: the picture is cut on its own element, a label is drawn whole) and has no frame, so a label
    // that runs up to the old 0.4 rem padding past its edge (fy5-2 "r", fy3-15 "= 100 MW", fy9-tasavirta "4,5 A": the layout run 47726569135) stands whole on the page's own colour
    const EL = IMG && getComputedStyle(s).overflow === 'visible' ? Math.max(E, 0.4 * parseFloat(getComputedStyle(document.documentElement).fontSize)) : E;
    for (const x of T) { const b = IMG && x.k ? x.k : x.b; if (b.left < r.left - EL || b.right > r.right + EL || b.top < r.top - EL || b.bottom > r.bottom + EL)
      out.push({at: W(s), what: 'svg-text', over: Math.round(Math.max(r.left - b.left, b.right - r.right, r.top - b.top, b.bottom - r.bottom)), text: `"${x.t}" leaves the figure`}); }
    for (let i = 0; i < T.length; i++) for (let j = i + 1; j < T.length; j++) { const a = T[i].b, b = T[j].b;
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left), oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > K && oy > K) out.push({at: W(s), what: 'svg-text', over: Math.round(Math.min(ox, oy)), text: `"${T[i].t}" overlaps "${T[j].t}"`}); }
  }
  const rem = parseFloat(getComputedStyle(document.documentElement).fontSize);
  for (const c of document.querySelectorAll('.lab > *, .fig-row > *, .intro-row > *, .example > *'))
    if (V(c) && c.scrollWidth > c.clientWidth + 3 && !c.querySelector(':scope > p > svg.fig-rows2')?.checkVisibility()) out.push({at: W(c), what: 'column', over: c.scrollWidth - c.clientWidth, text: c.className});   // not the compact recognition chart's two columns, which stand centred over the tablet's one column, wider than it (site.css, B 301; the page's own width is checked as ever)
  for (const t of document.querySelectorAll('main p, main li')) {
    if (!V(t) || t.closest('#sim-root, .katex-display, table')) continue;
    if ([...t.querySelectorAll(':scope > svg.fig-cols2, :scope > svg.fig-rows2, :scope > svg.fig-rows3')].some((g) => g.checkVisibility())) continue;   // the paragraph that holds the two-column recognition chart is the figure, not a line of text: 716 px, or the compact chart's two or three columns of rows, 702 and 1060 px: the one figure that may be wider than the reading column (CLAUDE.md "One reading column", B 279 and B 301; scripts/tunnistuskaavio.py). The text over it is checked as any other.
    const w = t.getBoundingClientRect().width;
    if (w > 44 * rem + 1) { out.push({at: W(t), what: 'text', over: Math.round(w - 44 * rem), text: `line length: "${t.textContent.trim().slice(0, 50)}"`}); break; }
  }
  const R = (e) => e.getBoundingClientRect();
  const name = (e) => (e.id ? '#' + e.id : '') + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\\s+/).join('.') : e.tagName.toLowerCase());
  // overlap: blocks of the same group (siblings) never drawn over each other
  const groups = ['.activity', 'details.opt', 'details.level', '.core-card', '.fig-row', '.fig-row > *', '.fig-flow', '.intro-row > *', '.sol-step', 'ul.choices > li', '.stage', '#exit > ol > li', 'details.level > ol > li', '.core-card > ol > li'];
  const seen = new Set();
  for (const g of groups) for (const a of document.querySelectorAll(g)) {
    if (!V(a) || a.closest('.lab-side, .example-task')) continue;
    for (const b of a.parentElement.children) {
      if (b === a || !b.matches(g) || !V(b) || seen.has(b)) continue;
      const p = R(a), q = R(b), ox = Math.min(p.right, q.right) - Math.max(p.left, q.left), oy = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top);
      if (ox > 2 && oy > 2) out.push({at: W(a), what: 'overlap', over: Math.round(Math.min(ox, oy)), text: `${name(a)} and ${name(b)}`});
    }
    seen.add(a);
  }
  // order: the task cards read from top to bottom in the order they are written
  const cards = [...document.querySelectorAll('main .activity, main details.opt')].filter((e) => V(e) && !e.closest('.lab-side, details.opt .activity') && !e.parentElement.closest('.activity'));
  for (let i = 1; i < cards.length; i++) if (R(cards[i]).top < R(cards[i - 1]).top - 1)
    out.push({at: W(cards[i]), what: 'order', over: Math.round(R(cards[i - 1]).top - R(cards[i]).top), text: `${name(cards[i])} shows above ${name(cards[i - 1])}`});
  // gap (a .fig-row.side has its own check below, figgap: its text may stand in two grid rows): a row of two columns where one is far taller than the other (the empty area beside a grown card)
  for (const g of document.querySelectorAll('main *')) {
    const cs = getComputedStyle(g);
    if (cs.display !== 'grid' || !V(g) || g.matches('.lab, .example, ul.choices, .prior ul, .fig-row.side')) continue;
    if (cs.gridTemplateColumns.trim().split(/\\s+/).length < 2) continue;
    const rows = {};
    for (const c of g.children) { if (!V(c) || getComputedStyle(c).position === 'sticky') continue; const k = Math.round(R(c).top); (rows[k] = rows[k] || []).push(R(c).height); }
    for (const hs of Object.values(rows)) if (hs.length > 1) {
      const hi = Math.max(...hs), lo = Math.min(...hs);
      if (hi - lo > 240 * K && lo < 0.55 * hi) out.push({at: W(g), what: 'gap', over: Math.round(hi - lo), text: `${name(g)}: ${Math.round(hi - lo)} px empty beside the shorter column (${hs.map(Math.round).join("/")})`});
    }
  }
  // figgap (work queue 8e, 11 U3): in a figure unit beside its text the text starts at the row's top (it is never centred
  // between empty stretches) and neither column ends far above the other: at most 190 px (the figure's own margin
  // counted) of empty column under the shorter one
  for (const r of document.querySelectorAll('main .fig-row.side')) {
    if (!V(r) || getComputedStyle(r).display !== 'grid') continue;
    const t = r.querySelector(':scope > .fig-text'), f = r.querySelector(':scope > .fig'), mo = r.querySelector(':scope > .fig-more'), rr = R(r);
    const fl = r.querySelector(':scope > .fig-flow'), tb = R(mo || t).bottom, cb = fl && fl.lastElementChild ? R(fl.lastElementChild).bottom : tb, fb = R(f).bottom, tt = R(t).top - rr.top, ft = R(f).top - rr.top;
    if (tt > 2 * K || ft > 2 * K) out.push({at: W(r), what: 'figgap', over: Math.round(Math.max(tt, ft)), text: `${name(r)}: ${Math.round(Math.max(tt, ft))} px empty above ${tt > ft ? 'the text' : 'the figure'} at the top of the unit`});
    // the column beside the figure ends at cb (what follows runs on there, build.py fig_flow); a block that could run there never waits under the figure (at most 40 px)
    const n = r.nextElementSibling, could = n && n.matches('p:not(:has(svg)), ul, ol, h4, aside.stop-think, dl.kaavat, div.johda, div.eq-chain, table, div.tbl-pair, div.fig-row.stack:not(:has(svg.fig-cols2, svg.fig-rows2))');
    const under = fb - cb, over = tb - fb, max = (f.querySelector('figure.unit-photo') ? 230 : 190) * K;
    const section = n && n.matches('h3.theory-h, details.theory-box');   // a new section waits under the figure by design: 230 px there (fy8-12, work queue 114)
    if (under > (could ? 40 * K : section ? 230 * K : max) || over > max) out.push({at: W(r), what: 'figgap', over: Math.round(Math.max(under, over)), text: `${name(r)} "${t.textContent.trim().slice(0, 25)}" (${Math.round(R(t).height)}/${Math.round(R(f).height)}): ${Math.round(Math.max(under, over))} px empty under the ${under > over ? 'text' : 'figure'} beside the ${under > over ? 'figure' : 'text'}`});
  }
  // datafig: a small table and a figure of one task (.data-fig, work queue 22) sit side by side when both fit and stacked when
  // they do not; the table's caption is one row and the table has no empty strip at its right edge
  for (const d of document.querySelectorAll('main .data-fig')) {
    const t = d.querySelector(':scope > table'), f = d.querySelector(':scope > .fig');
    if (!t || !f || !V(t) || !V(f)) continue;
    const dr = R(d), tr = R(t), fr = R(f), room = dr.width - tr.width - 20 * K - 17 * 16 * K;   // the row's width less the table, the gap and the figure's least width
    const side = Math.abs(tr.top - fr.top) < 4;
    if (room >= 0 && !side) out.push({at: W(d), what: 'datafig', over: Math.round(room), text: `${name(d)}: table and figure are stacked although both fit side by side (${Math.round(room)} px to spare)`});
    if (side && fr.left < tr.right - 1) out.push({at: W(d), what: 'datafig', over: Math.round(tr.right - fr.left), text: `${name(d)}: table and figure overlap`});
    const cap = t.querySelector('caption');
    if (cap && R(cap).height > 2.2 * parseFloat(getComputedStyle(cap).lineHeight || 20)) out.push({at: W(t), what: 'datafig', over: Math.round(R(cap).height), text: `${name(t)}: the caption wraps to ${Math.round(R(cap).height)} px`});
    const last = Math.max(...[...t.querySelectorAll('th, td')].map((c) => R(c).right));
    if (tr.right - last > 12 * K) out.push({at: W(t), what: 'datafig', over: Math.round(tr.right - last), text: `${name(t)}: ${Math.round(tr.right - last)} px empty at the table's right edge`});
  }
  // small: reading text keeps its size on a phone, and every control is big enough to hit
  for (const t of document.querySelectorAll('.act-theory > p, .act-theory .fig-text > p, .act-theory li, p.task, fieldset.choice legend, ul.choices label, .hook p, .learn li, details.solution .steps p:not(.sol-label)')) {
    if (!V(t) || t.closest('#sim-root')) continue;
    const fs = parseFloat(getComputedStyle(t).fontSize);
    if (fs < 16.5) { out.push({at: W(t), what: 'small', over: Math.round(17 - fs), text: `${fs} px text: "${t.textContent.trim().slice(0, 40)}"`}); break; }
  }
  for (const c of document.querySelectorAll('main button, main summary, ul.choices label, nav.toc a, form.check input')) {
    if (!V(c) || c.closest('#sim-root') || c.matches('.kc-term-btn')) continue;   // a concept term inside a sentence is an inline target (WCAG 2.5.8 exception)
    if (R(c).height < 39.5) { out.push({at: W(c), what: 'small', over: Math.round(40 - R(c).height), text: `control ${Math.round(R(c).height)} px tall: "${c.textContent.trim().slice(0, 40)}"`}); break; }
  }
  // speed-label: the name of a simulation's playback-speed choice is shown, never clipped to a 1 px box (work queue 10, 2026-11-25:
  // fy4-1 and fy4-3 at 1280 px)
  for (const l of document.querySelectorAll('#sim-root .sim-speed')) {
    const sp = l.querySelector(':scope > span');
    if (sp && V(l) && R(sp).width < 8) out.push({at: W(l), what: 'small', over: Math.round(8 - R(sp).width), text: `${name(l)}: the speed choice's name is ${Math.round(R(sp).width)} px wide`});
  }
  // hint-indent: an open hint of a long task's part (ol.parts) fills the part's text column on a phone; it is not pushed in
  // another 1.2rem (11c PR 2, fy9-liike at 390 px)
  if (window.innerWidth <= 600) for (const d of document.querySelectorAll('ol.parts > li > .hints details[open] > div')) {
    const t = d.closest('li').children[1];
    if (V(d) && t && R(d).left - R(t).left > 2 * K) { out.push({at: W(d), what: 'column', over: Math.round(R(d).left - R(t).left), text: `${name(d)}: the hint box starts ${Math.round(R(d).left - R(t).left)} px in from the part's text`}); break; }
  }
  return out;
}"""

OPEN = {
  "closed": "() => true",
  "hints": """() => { for (const g of document.querySelectorAll('.hints, .numeric, .activity, details.level > ol > li, .core-card > ol > li')) {
      const h = g.querySelector('details.hint'); if (h) h.open = true; const s = g.querySelector(':scope details.solution, :scope > details.solution'); if (s) s.open = true; }
    document.querySelectorAll('details.fold, details.level').forEach((d) => { d.open = true; }); if (window.flOpenTasks) window.flOpenTasks(); if (window.flFitMath) window.flFitMath(); return true; }""",
  "open": """() => { document.querySelectorAll('details').forEach((d) => { d.open = true; }); if (window.flOpenTasks) window.flOpenTasks();
    document.querySelectorAll('main [hidden]').forEach((e) => { if (!e.closest('#sim-root')) e.hidden = false; }); if (window.flFitMath) window.flFitMath(); return true; }""",
}

# a stage heading after its link is followed: below the sticky navigation and near the top of the window
HEADINGS = """async () => { const V = (e) => e.checkVisibility(), out = [], nav = document.querySelector('nav.toc');
  for (const a of document.querySelectorAll('nav.toc a[href^="#"]')) {
    const t = document.querySelector(a.getAttribute('href')); if (!t || !V(t)) continue;
    t.scrollIntoView(); await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    const h = (t.matches('h2, h3') ? t : t.querySelector('h2, h3')) || t, r = h.getBoundingClientRect(), n = nav.getBoundingClientRect();
    const covered = getComputedStyle(nav).position === 'sticky' && n.left < r.right && n.right > r.left && n.bottom > r.top + 2 && n.top < r.bottom;
    if (covered || r.top < -1 || r.top > innerHeight / 2) out.push({what: 'heading', over: Math.round(covered ? n.bottom - r.top : r.top), text: `${a.textContent.trim()}: heading ${covered ? 'under the navigation' : 'not brought into view'}`});
  }
  window.scrollTo(0, 0); return out; }"""

# which picture files of figures drawn on one load (read by the "svg-image" check; a reload of the page, as the exam mode does, loses it: run it again)
FIGIMG = """Promise.all([...document.querySelectorAll('main svg image')].map((i) => new Promise((ok) => { const m = new Image(); m.onload = () => ok([i.getAttribute('href'), m.naturalWidth]); m.onerror = () => ok([i.getAttribute('href'), 0]); m.src = new URL(i.getAttribute('href'), document.baseURI).href; }))).then((r) => { window.__figimg = Object.fromEntries(r); return true; })"""

# the header and the path beside the tasks' panel (state "side"), and the normal view's own header (state "normal"); a control is a
# visible link, button or summary of the header and of the path (the language control included)
SIDE = """() => { const out = [], V = (e) => e.checkVisibility(), root = document.documentElement, side = root.classList.contains('tasks-split');
  const ex = document.getElementById('exercises'), r = (e) => e.getBoundingClientRect();
  const ctl = [...document.querySelectorAll('header.top a, header.top summary, nav.crumbs a, nav.crumbs summary')].filter(V);
  const name = (e) => (e.textContent || e.getAttribute('aria-label') || e.className || e.tagName).trim().replace(/\\s+/g, ' ').slice(0, 40);
  const links = [...document.querySelectorAll('header.top nav>a')], lbls = [...document.querySelectorAll('.crumbs .ch-arrows .lbl')];
  if (side) {
    const p = r(ex);
    for (const e of ctl) { const b = r(e); if (b.right > p.left + 1 && b.left < p.right && b.bottom > p.top && b.top < p.bottom) out.push({what: 'sidehead', over: Math.round(b.right - p.left), text: `${name(e)} reaches over the tasks' side panel` }); }
    for (const a of links) if (V(a)) out.push({what: 'sidehead', over: 0, text: `header link "${name(a)}" still shows beside the side panel` });
    for (const l of lbls) if (V(l)) out.push({what: 'sidehead', over: 0, text: `"${name(l)}" shows its word beside the side panel, arrows only` });
    for (const a of document.querySelectorAll('.crumbs .ch-arrows a')) if (!a.getAttribute('aria-label')) out.push({what: 'sidehead', over: 0, text: 'an arrow of the path has no aria-label' });
    const bar = document.querySelector('nav.toc'), tools = bar && bar.querySelector('.toc-tools');
    if (bar) {
      if (bar.scrollWidth > bar.clientWidth + 1) out.push({what: 'sidehead', over: bar.scrollWidth - bar.clientWidth, text: 'the stage bar scrolls sideways beside the side panel: a stage can sit under Kuuntele' });
      if (tools && V(tools)) { const t = r(tools); for (const a of bar.querySelectorAll(':scope>a')) if (V(a)) { const b = r(a); if (b.right > t.left + 1 && b.left < t.right && b.bottom > t.top && b.top < t.bottom) out.push({what: 'sidehead', over: Math.round(b.right - t.left), text: `stage "${name(a)}" is under Kuuntele` }); } }
    }
    const h = document.querySelector('header.top'); if (h && h.scrollWidth > h.clientWidth + 1) out.push({what: 'sidehead', over: h.scrollWidth - h.clientWidth, text: 'the header is wider than its column beside the side panel' });
  } else {
    if (innerWidth >= 1152 && links.length && !links.some(V)) out.push({what: 'sidehead', over: 0, text: 'the header links are gone from the normal view' });
    if (innerWidth >= 700 && lbls.length && !lbls.some(V)) out.push({what: 'sidehead', over: 0, text: 'Edellinen / Seuraava lost their words in the normal view' });
  }
  return out; }"""

# the "Avaa isoksi" icon of a task card never covers the task's text (see "bigbtn" above): a visible .ex-big whose box cuts a rendered line of text of its own card
BIGBTN = """() => { const out = [];
  for (const b of document.querySelectorAll('.ex-big')) {
    if (!b.checkVisibility()) continue;
    const br = b.getBoundingClientRect(), card = b.closest('li, .practice-task, .task-card') || b.parentElement, w = document.createTreeWalker(card, NodeFilter.SHOW_TEXT);
    let n, hit = 0, txt = '';
    while ((n = w.nextNode())) {
      if (!n.textContent.trim() || n.parentElement.closest('svg, button, script, style, [hidden], .visually-hidden') || !n.parentElement.checkVisibility()) continue;
      const r = document.createRange(); r.selectNodeContents(n);
      for (const x of r.getClientRects()) {
        const ox = Math.min(x.right, br.right) - Math.max(x.left, br.left), oy = Math.min(x.bottom, br.bottom) - Math.max(x.top, br.top);
        if (x.width > 1 && ox > 2 && oy > 2 && Math.min(ox, oy) > hit) { hit = Math.round(Math.min(ox, oy)); txt = n.textContent.trim().slice(0, 40); }
      }
    }
    if (hit) { const id = card.closest('[id]'); out.push({what: 'bigbtn', over: hit, at: (id ? '#' + id.id : card.tagName.toLowerCase()), text: 'the Avaa isoksi icon covers the text "' + txt + '"'}); }
  }
  return out; }"""

# Pohjatiedot: one closed <details> with a 44 px summary on a phone (about 56 px in all), closed by default at every width, its right edge the card's (see "prior" above)
PRIOR = """() => { const out = [], ds = [...document.querySelectorAll('details.prior')], vw = document.documentElement.clientWidth;
  if (ds.length > 1) out.push({what: 'prior', over: ds.length - 1, at: 'details.prior', text: 'more than one Pohjatiedot block'});
  for (const d of ds) {
    const s = d.querySelector(':scope > summary'), sh = s ? s.getBoundingClientRect().height : 0, phone = vw < 700, r = d.getBoundingClientRect();
    if (sh < 44) out.push({what: 'prior', over: Math.round(44 - sh), at: 'details.prior > summary', text: `the summary is ${Math.round(sh)} px tall, under 44`});
    if (d.open) out.push({what: 'prior', over: 0, at: 'details.prior', text: 'open as the page loads'});
    else if (r.height > 64) out.push({what: 'prior', over: Math.round(r.height - 64), at: 'details.prior', text: `closed it is ${Math.round(r.height)} px tall, over 64`});
    const aside = document.querySelector('.intro-aside'), media = document.querySelector('.intro-media');
    if (aside && aside.checkVisibility() && (!media || aside.getBoundingClientRect().left > media.getBoundingClientRect().right - 1) && !phone) {   // side by side: one right edge
      const dr = Math.round(r.right - aside.getBoundingClientRect().right);
      if (Math.abs(dr) > 2) out.push({what: 'prior', over: Math.abs(dr), at: 'details.prior', text: `its right edge is ${dr} px from the right edge of the Tällä tunnilla opit card`});
    }
    if (d.open) for (const e of d.querySelectorAll('li, a.prior-link')) {
      const b = e.getBoundingClientRect();
      if (b.right > vw + 1 || e.scrollWidth > e.clientWidth + 1) out.push({what: 'prior', over: Math.round(b.right - vw), at: 'details.prior li', text: 'a row is wider than the window'});
      if (e.matches('a.prior-link') && b.height < 40) out.push({what: 'prior', over: Math.round(40 - b.height), at: 'details.prior a', text: `a link is ${Math.round(b.height)} px tall, under 40`});
    }
  }
  return out; }"""

# the five self-assessment levels are one row at every width, each a 40 px target (see "sarow" above); 39.9, because Chromium rounds to 1/64 px
# and gives 39.984 for a 40 px row far down a very long page (fi-easy/fy9-magnetismi-valo at 1920 px; teacher 2026-12-23)
SAROW = """() => { const out = [];
  for (const g of document.querySelectorAll('.sa-opts')) {
    if (!g.checkVisibility()) continue;
    const os = [...g.querySelectorAll('.sa-opt')].map((o) => o.getBoundingClientRect()), id = g.closest('[id]');
    const at = id ? '#' + id.id : 'fieldset';
    if (os.length && os.some((r) => Math.abs(r.top - os[0].top) > 2)) out.push({what: 'sarow', over: 0, at, text: 'the self-assessment levels are not on one row'});
    else if (os.some((r) => r.width < 39.9 || r.height < 39.9)) out.push({what: 'sarow', over: 0, at, text: 'a self-assessment level is under 40 px wide or high'});
  }
  return out; }"""

# Näin opiskelet: the groups of tips are set apart, a heading level above their items and larger, each a card, closed on a phone (see "study" above)
STUDY = """() => { const out = [], gs = [...document.querySelectorAll('details.study-group')];
  for (const g of gs) {
    const s = g.querySelector(':scope>summary'), h = s && s.querySelector('h1,h2,h3,h4,h5,h6'), it = g.querySelector('li h1,li h2,li h3,li h4,li h5,li h6'), at = '#' + g.id;
    if (!h || !it) { out.push({what: 'study', over: 0, at, text: 'a group of tips without a heading in its summary or without items'}); continue; }
    const hl = +h.tagName[1], il = +it.tagName[1], hs = parseFloat(getComputedStyle(h).fontSize), is = parseFloat(getComputedStyle(it).fontSize);
    if (hl >= il) out.push({what: 'study', over: 0, at, text: `the group heading (${h.tagName.toLowerCase()}) is not a level above its items (${it.tagName.toLowerCase()})`});
    if (hs < is * 1.15) out.push({what: 'study', over: Math.round(is - hs), at, text: `the group heading (${hs} px) is not larger than its items' headings (${is} px)`});
    if (!parseFloat(getComputedStyle(g).borderTopWidth) || !parseFloat(getComputedStyle(g).borderTopLeftRadius)) out.push({what: 'study', over: 0, at, text: 'the group is not a card of its own (no border)'});
    const prev = g.previousElementSibling, gap = prev ? g.getBoundingClientRect().top - prev.getBoundingClientRect().bottom : 99;
    if (gap < 24) out.push({what: 'study', over: Math.round(24 - gap), at, text: `only ${Math.round(gap)} px of space above the group`});
    if (!h.checkVisibility() || s.getBoundingClientRect().height < 40) out.push({what: 'study', over: 0, at, text: 'the group heading is hidden or under 40 px tall'});
    if (matchMedia('(max-width:40rem)').matches && g.open) out.push({what: 'study', over: 0, at, text: 'the group is open on a phone: the headings should come first'});
  }
  return out; }"""

bad = 0
with sync_playwright() as pw:
    b = launch(pw)
    for page_file in sorted(OUT.glob("*.html")) + [f for lang in i18n.languages()[1:] + ["ke"] + [f"{l}/ke" for l in i18n.languages()[1:]] for f in sorted((OUT / lang).glob("*.html"))]:   # site/<lang>/ too
        lid = page_file.stem
        if only and lid not in only: continue
        if lid == "index" or "-" not in lid: continue
        page = b.new_page(viewport={"width": width, "height": 800})
        page.goto(page_file.as_uri())
        page.evaluate("document.fonts.ready.then(() => true)")   # measure with the page's own fonts, not a fallback
        page.evaluate("Promise.all([...document.images].map((i) => { i.loading = 'eager'; return i.complete ? 0 : new Promise((ok) => { i.onload = i.onerror = ok; }); }))")   # a lazy photograph is measured at its real size, not as an empty box
        page.evaluate(FIGIMG)   # which picture files of figures drawn on one (scripts/figimage.py) load: the "svg-image" check
        page.wait_for_timeout(400)
        found = [dict(f, state="closed") for f in page.evaluate(HEADINGS)]
        found += [dict(f, state="closed") for f in page.evaluate(PRIOR)]   # (as the page loads; the open rows are looked at by the "open" state's generic checks)
        found += [dict(f, state="closed") for f in page.evaluate(STUDY)]   # (closed = as the page loads: a phone's groups start closed)
        for state, js in OPEN.items():
            page.evaluate(js); page.wait_for_timeout(150 if state != "closed" else 0)
            if state != "closed": page.evaluate("document.querySelectorAll('.katex-display').length")   # (opened maths is already rendered by auto-render)
            found += [dict(f, state=state) for f in page.evaluate(JS)]
            found += [dict(f, state=state) for f in page.evaluate(BIGBTN)]
            found += [dict(f, state=state) for f in page.evaluate(SAROW)]
        if page.locator("#koetila .kt-go").count():   # an exam-mode page (templates/koetila.js, work queue 11b PR 6): the same checks while the exam runs and once it has ended
            page.on("dialog", lambda d: d.accept())
            page.click("#koetila .kt-go"); page.wait_for_selector(".kt-bar", timeout=8000); page.wait_for_timeout(700)
            page.evaluate("document.fonts.ready.then(() => true)"); page.evaluate(FIGIMG)
            for pick in page.locator(".kt-pick").all()[:2]:   # a task chosen shows its whole body beside an unchosen one
                if pick.is_enabled(): pick.click()
            page.wait_for_timeout(200)
            found += [dict(f, state="exam") for f in page.evaluate(JS)]
            page.click(".kt-end"); page.wait_for_selector(".kt-result", timeout=10000); page.wait_for_timeout(3500); page.evaluate(FIGIMG)
            for state, js in OPEN.items():
                page.evaluate(js); page.wait_for_timeout(700 if state != "closed" else 0)   # (a picture inside a box that has just opened loads lazily)
                found += [dict(f, state="exam-ended-" + state) for f in page.evaluate(JS)]
        if width >= 1100 and page.locator(".split-toggle").count():   # the tasks' side panel (from 1100 px): the header beside it (teacher 2026-12-01)
            page.reload(); page.evaluate("document.fonts.ready.then(() => true)"); page.wait_for_timeout(400)
            found += [dict(f, state="normal") for f in page.evaluate(SIDE)]
            page.evaluate("document.querySelector('.split-toggle').click()"); page.wait_for_timeout(900)
            page.evaluate("window.scrollTo(0, 0)"); page.wait_for_timeout(300)
            found += [dict(f, state="side") for f in page.evaluate(SIDE)]
            found += [dict(f, state="side") for f in page.evaluate(BIGBTN)]
        page.close()
        uniq = []
        key = page_file.relative_to(OUT).with_suffix("").as_posix()
        for f in found:                               # the same problem in several states is reported once, with its first state
            if not any(u["what"] == f["what"] and u["text"] == f["text"] for u in uniq): uniq.append(f)
        was = [f for f in uniq if f["text"].startswith(CLIPPED) and (key, f["text"][len(CLIPPED):]) in known]   # a clipped formula the page already had
        for f in uniq:
            if f["text"].startswith(CLIPPED) and write_known: found_known.add((key, f["text"][len(CLIPPED):]))
        if write_known: was = [f for f in uniq if f["text"].startswith(CLIPPED)]
        if os.environ.get("CHECK_LAYOUT_NO_CLIPPED"): was = [f for f in uniq if f["text"].startswith(CLIPPED)]   # a test of something else (test_courses.py) with a copied lesson
        uniq = [f for f in uniq if f not in was]
        hard = uniq   # a table too wide for its box fails too: no table scrolls sideways (teacher 2026-11-08)
        tag = f"{OUT.name}/{page_file.relative_to(OUT).with_suffix('').as_posix()} at {width} px"
        if hard:
            bad += 1
            print(f"FAIL {tag}")
            for f in uniq:
                print(f"  {f['what']:8} {f['over']:4} px  [{f['state']}]  {f['text']}" + (f"\n{'':26}at {f['at']}" if f.get('at') else ""))
        else:
            print(f"OK   {tag}" + (f" ({len(was)} known clipped formulas, docs/clipped-formulas/{group(key)}.tsv)" if was else ""))
    b.close()
if write_known:
    by = {}
    for p, t in known | found_known: by.setdefault(group(p), []).append((p, t))
    KNOWN.mkdir(parents=True, exist_ok=True)
    for g, rows in by.items(): (KNOWN / f"{g}.tsv").write_text(KNOWN_HEAD + "".join(f"{p}\t{t}\n" for p, t in sorted(rows)))
sys.exit(1 if bad and not write_known else 0)
