"""Print a course as saddle-stitch booklets (teacher 2026-11-03; in parts 2026-12-04, work queue 16b): the theory and worked
examples of every chapter exactly as the site shows them, no tasks or interactive parts; a QR code at the start of each chapter
leads to its page on the web (simulation, tasks and model solutions).

    python scripts/print_book.py FY1 [--lang fi|en|fi-easy] [--out print] [--max-sheets 15] [--publish]

The school's finisher folds and staples at most 15 A4 sheets (60 pages), so a course is cut into parts (scripts/booklet_parts.py:
whole chapters, module boundaries preferred, the pages of every part a multiple of four). Writes a PDF for each part k:
  <out>/<C>-<lang>-osa<k>.pdf          the part's A5 pages in reading order (for the screen, or the driver's booklet function)
A part is: front cover, inside cover (the course contents, with the parts), the chapters (page numbers run through the course,
chapter 1 is page 1), blank filler pages, back cover.
Reads the built site/ pages (not committed), so build the site first. Needs playwright, segno, pypdf and reportlab."""
import argparse, datetime, html, io, json, pathlib, re, sys

import segno
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
from playwright.sync_api import sync_playwright
from reportlab.pdfgen import canvas

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from _browser import launch  # noqa: E402
import booklet_parts as bp  # noqa: E402
import booklet_whiten as bw  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
BASE_URL = "https://ruukkilab.fi/"
MM = 72 / 25.4
A5 = (148 * MM, 210 * MM)

TEXT = {
    "fi": {"qr": "Simulaatio, tehtävät ja malliratkaisut verkossa", "toc": "Sisällys",
           "course_qr": "Kurssi verkossa", "note": "Teoria ja esimerkit verkkomateriaalista Ruukkilabra",
           "cover_part": "{course}, osa {k}/{n}", "toc_part": "Osa {k}/{n} · luvut {a}–{b}", "toc_part_one": "Osa {k}/{n} · luku {a}", "edition": "Painos {date}"},
    "fi-easy": {"qr": "Simulaatio, tehtävät ja ratkaisut verkossa", "toc": "Sisällys",
                "course_qr": "Kurssi verkossa", "note": "Teoria ja esimerkit verkkomateriaalista Ruukkilabra",
                "cover_part": "{course}, osa {k}/{n}", "toc_part": "Osa {k}/{n} · luvut {a}–{b}", "toc_part_one": "Osa {k}/{n} · luku {a}", "edition": "Painos {date}"},
    "en": {"qr": "Simulation, tasks and model solutions online", "toc": "Contents",
           "course_qr": "The course online", "note": "Theory and worked examples from Ruukkilabra",
           "cover_part": "{course}, part {k}/{n}", "toc_part": "Part {k}/{n} · chapters {a}–{b}", "toc_part_one": "Part {k}/{n} · chapter {a}", "edition": "Edition {date}"},
}

# The book keeps the opening (title, question, picture, goals), the theory and the worked examples. Everything a
# student answers or operates on the web is left out: predictions, the investigation, the simulation, tasks, the
# check, the exercises, hints and model solutions, the optional boxes that hold a task, navigation and buttons.
BOOK_CSS = """
@page{size:A5;margin:10mm 11mm 12mm 11mm}
html,body{background:#fff!important}
/* the pages of a booklet are white (teacher 2026-12-04): the site's cream behind a drawing (article svg, fig-hero) is white here */
main svg,svg.fig-hero{background:#fff!important}
/* KaTeX draws a square root (and braces, long arrows) as an SVG laid over its content: white paper there hid the radicand (2026-12-23) */
main .katex svg{background:transparent!important}
main{font-size:9.3pt!important;line-height:1.34!important}main *{font-size:inherit}
/* half a millimetre free at the right: a box as wide as the page lost half of its right border */
main{box-sizing:border-box!important;padding-right:.5mm!important}
main h1{font-size:15pt!important;line-height:1.2!important}main h2{font-size:12pt!important;margin:.9em 0 .35em!important}main h3{font-size:10.5pt!important;margin:.8em 0 .3em!important}
/* compact (teacher 2026-11-07, "50 A4 arkkia on aika paljon"): the same content in less paper; smaller type and margins,
   figures and photos narrower than the column, tighter spacing (FY3 200 -> about 150 pages) */
main p,main ul,main ol{margin-top:.35em!important;margin-bottom:.45em!important}main li{margin:.15em 0!important}
.fig svg,.fig img,.fig-row svg{max-width:92mm!important;display:block;margin-left:auto!important;margin-right:auto!important}
.fig,.fig-row{margin:.4em 0!important;gap:.4em!important}
.fig>p+figure.unit-photo img{max-width:24rem!important;margin:0!important}   /* a photograph in the figure's column (build.py fig_flow) prints as it did */
figure.unit-photo{width:62mm!important;margin:.5em auto!important}.intro-media img,.intro-media svg{max-width:70mm!important;display:block;margin:0 auto}
.intro-row{gap:3mm!important}.intro-aside{padding:2.5mm 3.5mm!important}.intro-head blockquote{margin:0 0 3mm!important}
.katex-display{margin:.35em 0!important}.eq-chain{margin:.3em 0!important}
.example{margin:.5em 0!important}.example-task{padding:2.5mm 3.5mm!important}.worked .step{margin:.35em 0!important;padding-left:3mm!important}
.worked .step p{margin:.15em 0!important}
#ennusta,#tutki,#sim,#tarkista,#exercises,nav,.chapter-nav,details.sim-box,details.fold,details.hint,details.answer,
details.solution,.solution,.pad,.pad-open,button,.stage-no,.skip-link,
.activity:not(.act-theory):not(.act-hook),details.opt:has(.activity:not(.act-theory):not(.act-hook)),
a[href*="kasitetakomo"],a[href*="takomo"],#credits,.unit-credits,.rutiini-linkki{display:none!important}
/* paper has nothing to open: no disclosure triangle or chevron on a box heading */
main summary::before,main summary::after{content:none!important;display:none!important}
main summary::-webkit-details-marker{display:none}
/* Chromium's PDF output sets this font's word spaces too narrow at book size (\"Q = 0.Siis\", \"J:sisäenergia\"; teacher 2026-12-04):
   a little extra space between words gives the normal look (measured 0.10em; 0.16em is already wide) */
main{word-spacing:.1em!important}
/* a "Pysähdy ja mieti" answer is printed upside down in its place (teacher 2026-12-04, B 210), so it is not read at once;
   the label "Vastaus" stays upright. The other answers, solutions and hints are left out of the book altogether. */
.st-flip{transform:rotate(180deg)!important;text-align:right!important}
/* a calculation in rows stays one block with its = signs aligned: without this each side took the block's right alignment (2026-12-23) */
.st-flip .eq-chain{margin-left:auto!important;margin-right:0!important;text-align:left!important}
/* a formula card inside a coloured box (Pysähdy ja mieti, example, goals, misconception, notice, concept card) has no white
   card, border or shadow of its own in print (teacher 2026-12-04: "no reason for the white background"); a table keeps its white */
.stop-think .eq-chain,.example .eq-chain,.worked .eq-chain,.intro-aside .eq-chain,details.opt .eq-chain,.notice .eq-chain,.kc .eq-chain,
.stop-think .katex-display,.example .katex-display,.intro-aside .katex-display,details.opt .katex-display,.notice .katex-display
{background:transparent!important;border:0!important;box-shadow:none!important}
/* a concept-card term is a bold word of the sentence that kortit.js wraps in a button: the word stays, the button look goes */
main button.kc-term-btn,main .kc-term-btn{display:inline!important;border:0!important;background:none!important;padding:0!important;margin:0!important;font:inherit!important;color:inherit!important;text-decoration:none!important;box-shadow:none!important}
/* the photo credits list at the end of a chapter is left out: every photo's caption names its author and licence */
/* a table prints flat: no scroll-cue shadows at its edges (they printed as grey bands), nothing hidden by scrolling */
table{background:#fff!important;overflow:visible!important}
/* the box label is not letter-spaced in print: with the spacing its text came out of the PDF broken apart ("PYSÄ HDY JA MIET I")
   on the CI machine, so it could neither be searched nor checked (test_print_book.py) */
.stop-think-label{letter-spacing:0!important}
/* a box never splits over two pages (a box taller than a page still breaks, there is no other way) */
blockquote,.katex-display,.notice,table,.eq-chain,.example-task,.intro-aside,.kc,.worked .step,.fig,
figure,.book-qr,.stop-think{break-inside:avoid}
.book-box{margin:.7em 0 0;padding:0 3mm 1mm;border:1px solid #d9d2c3;border-radius:2mm}
.book-box>.book-sum{font-weight:600;break-after:avoid;margin:.6em 0!important}.book-box>.box-body{padding:0!important}
/* a heading stays with the text after it */
main h2,main h3,main h4,main summary,.theory-h,.example-label,.example-title,.step-label,.stop-think-label,.stop-think-q{break-after:avoid}
/* a long box may go on over the page at a natural place (teacher 2026-12-31: no large empty space): between the items or rows
   of a list, inside a paragraph with three lines on each side. A formula card, a picture with its caption, a calculation,
   a "Pysähdy ja mieti" box and a step stay whole. */
main p,main li,main blockquote{orphans:3;widows:3}
.book-box li{break-inside:avoid}
.book-box p{orphans:2;widows:2}
/* an item that holds a list of its own may go on over the page: the site's print rule kept the whole of it together */
main li:has(ul,ol){break-inside:auto!important}
/* only a box taller than a page may break (print_book.py marks it): there is no other way (2026-12-31) */
.book-may-break{break-inside:auto!important}
.intro-row{flex-direction:column!important}svg{max-width:100%;height:auto}img{max-width:100%}
.book-qr{display:flex;gap:4mm;align-items:center;margin:0 0 3mm;padding:2.5mm 3mm;border:1px solid #bbb;border-radius:2mm;break-inside:avoid}
.book-qr svg{width:21mm;height:21mm;flex:none}.book-qr p{margin:0;font-size:8.5pt!important;line-height:1.35}
.book-qr .u{font-family:monospace;word-break:normal;overflow-wrap:normal}
/* the QR code and the address stand beside the chapter's opening illustration (teacher 2026-12-09, B 326), not above it */
.book-hero{display:flex;flex-direction:row;gap:3mm;align-items:center;break-inside:avoid;width:100%}
.book-hero>.intro-media{flex:0 0 70mm;min-width:0}
.book-hero>.book-qr{flex:1 1 0;min-width:0;box-sizing:border-box;gap:2mm;margin:0;padding:1.5mm}
/* ONE SIZE SYSTEM (teacher 2026-12-07, B 308; work queue 65.3). Before: a page had 12.4, 13, 14, 16, 17 and 18 px next to each
   other (Pohjatiedot 17 px, the opening hook 17 px, the question 18 px, the goals list 12.4 px). Now five sizes, all in pt:
   title 15 / section 12 / subsection 10.5 / text 9.3 (body, lists, boxes, goals, Pohjatiedot, hook, question, example, table)
   / small 8.2 (captions, tags, the use line of a Pohjatiedot row, the QR note). A box has the text size, the question differs by
   its serif face and its rule, not by size. */
main :is(p,li,td,th,summary,.hook,.lead,.question,.prior,.prior li,.prior-link,.prior-name,.prior-use,.learn,.learn li,.example-task,
  .stop-think,.stop-think p,.worked .step,.worked .step p,blockquote,details.opt,.notice,.kc,.intro-aside,.intro-aside p){font-size:9.3pt!important;line-height:1.34!important}
main :is(.prior-use,.prior-ref,.prior-tag,.prior-n,figcaption,.fig-cap,.caption,.book-qr p){font-size:8.2pt!important;line-height:1.3!important}
main .prior-n{line-height:1.6!important}
main h2.intro-h,.intro-aside h2{font-size:9.3pt!important;line-height:1.3!important}   /* the small caps label of a box: text size, bold, spaced */
main h3,main h4,main .worked .step-label,main .example-label{font-size:10.5pt!important}
main .question,main .hook{font-weight:500}
/* a photograph stands clear of the text above it, and its source line is the size of the caption, not larger (2026-12-31) */
figure.unit-photo{margin:1.2em auto .8em!important}
main figcaption .photo-credit{font-size:inherit!important}
/* a calculation in rows is printed the size of the other display formulas, not smaller (2026-12-31) */
main .eq-chain .katex{font-size:1.21em!important}
/* a formula card is never cut in two; the last step of a worked example is not left alone on a page */
.kaavat,.kaava-rivi{break-inside:avoid}
/* a label at the very edge of a drawing keeps the tails of its letters */
main svg.zoomable{overflow:clip!important;overflow-clip-margin:4px}
/* a Pohjatiedot list never breaks in the middle of a row, and a row is never left alone on the next page */
.prior li,.prior-link,.learn li{break-inside:avoid;orphans:2;widows:2}
.prior>summary{break-after:avoid}
.prior li:last-child{break-before:avoid}
.prior>ul{margin:0!important;padding-bottom:1mm!important}
/* the Pohjatiedot list stays whole on the chapter's opening page */
details.prior{break-inside:avoid}
/* a concept card's bold term stays bold (the site's strong.kc-ready leaves the weight to the button, whose look is taken off) */
main strong.kc-ready,main strong.kc-ready .kc-term-btn{font-weight:700!important}
/* the chapter's opening takes less height: less padding in the Miksi box and in "Tällä tunnilla opit" */
main .intro-head blockquote{padding:1.5mm 3mm!important}
main .intro-aside{padding:1.5mm 3mm!important}main .intro-aside ul{margin:0!important}
/* paper has nothing to press: no control height under a summary or a link, and less room between the blocks (2026-12-31) */
main :is(summary,.prior-link,.prior-name){min-height:0!important}
main .stage{margin:1em 0 0!important}main .stage>h2{margin-top:.4em!important}
main .activity{margin-bottom:.5em!important}
main .stop-think{margin:.6em 0!important;padding:1.5mm 3mm 1mm!important}main .stop-think-a summary{margin:0!important}
main .intro-more{margin:2mm 0 0!important}
main .prior{margin-bottom:.5em!important}main .prior>summary{padding:1mm 2.5mm 0!important}
/* a Pohjatiedot row is one line where it fits: the name, then what it is used for */
main .prior li{padding:.25em 0!important}
/* a list of five rows or more is set tighter, so that it still fits on the opening page */
main .prior:has(li:nth-child(5)) li{padding:.1em 0!important}
main .prior:has(li:nth-child(5)) :is(li,.prior-link,.prior-name,.prior-use){line-height:1.22!important}
main :is(.prior-link,.prior-name,.prior-use,.prior-tag,.prior-ref){display:inline!important;padding:0!important;margin:0 .6em 0 0!important}
/* a Pohjatiedot box one or two lines too long for the opening page is set with closer lines, the text size unchanged; a longer
   one goes on over the page between its rows, at least two on each side (2026-12-31) */
main .prior.book-tight :is(li,summary,.prior-link,.prior-name,.prior-use){line-height:1.13!important}
main .prior.book-tight li{padding:0!important}
main details.prior.book-split{break-inside:auto!important}
.prior.book-split li:nth-child(2){break-before:avoid}
/* only for a page that would be less than half full (2026-12-31): a drawing and the photograph under it may stand on two pages,
   and a solution step may break between its text and its calculation (never inside the calculation) */
.fig.book-split,.worked .step.book-split{break-inside:auto!important}
.fig.book-split>*{break-inside:avoid}
/* an optional example box taller than a page has no frame: the frame of a split box ran empty to the foot of the page */
main details.opt.book-open{border:0!important;background:none!important;box-shadow:none!important;padding-left:0!important;padding-right:0!important}
"""


def qr_svg(url):
    buf = io.BytesIO()
    # omitsize: a viewBox instead of a fixed size, so the CSS size scales the code; without it the code was cut off (2026-12-23)
    segno.make(url, error="m").save(buf, kind="svg", scale=4, border=1, xmldecl=False, svgns=True, omitsize=True)
    return buf.getvalue().decode()


def chapters(course, lang):
    cur = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
    sub = SITE if lang == "fi" else SITE / lang
    out = []
    for les in cur[course]["lessons"]:
        f = sub / f"{les['id']}.html"
        if f.exists():
            out.append((les["id"], f))
    if not out:
        sys.exit(f"no built pages for {course} in {sub}")
    return out, sub


def page_url(lang, name):
    return BASE_URL + ("" if lang == "fi" else lang + "/") + name


def _whiten_url(url):
    """Called from the page: a file:// picture with its cream paper white as a JPEG data URL, or None (not a cream drawing)."""
    from urllib.parse import urlparse, unquote
    u = urlparse(url)
    if u.scheme != "file":
        return None
    return bw.whiten_file(pathlib.Path(unquote(u.path)))


# A calculation split by hand into rows has a narrow (phone) and a wide form; the book uses the narrow one. When its first row is the
# quantity alone ("s", with "= ..." under it), the wide form ("s = ...") is printed if it fits the column (teacher 2026-12-09, B 326).
# the sentence that leads into a formula stays on its page, and the "missä ..." / "where ..." that explains it follows it
KEEP_WITH_FORMULA = r"""() => {
  // the neighbour that is printed: a formula may stand alone inside its paragraph, and its phone or wide twin is hidden
  const near = (f, side) => {
    for (let e = f; e && !e.matches('.step,.activity,main,article,section'); e = e.parentElement) {
      let s = e[side];
      while (s && !s.getClientRects().length) s = s[side];
      if (s) return s;
      if (e.parentElement && e.parentElement.matches('p') && e.parentElement.textContent.trim() !== e.textContent.trim()) return null;
    }
    return null;
  };
  // the last step of a worked example is not left alone on a page, when it and the one before fit on one together
  for (const e of document.querySelectorAll('main .worked .step:last-of-type')) {
    const prev = e.previousElementSibling;
    if (prev && prev.matches('.step') && prev.offsetHeight + e.offsetHeight < 0.6 * 188 * 96 / 25.4) e.style.breakBefore = 'avoid';
  }
  for (const f of document.querySelectorAll('main .kaavat,main .katex-display,main .eq-chain')) {
    if (!f.getClientRects().length) continue;
    let before = near(f, 'previousElementSibling');
    while (before && before.matches('.fig-row,.fig-text,.fig-flow')) before = before.lastElementChild;
    let after = near(f, 'nextElementSibling');
    while (after && after.matches('.fig-row,.fig-text,.fig-flow')) after = after.firstElementChild;   // text beside a figure is printed above it
    if (before && before.matches('p')) {
      before.style.breakAfter = 'avoid';
      // Chromium does not carry the wish out of a box beside a figure: the formula's own block asks for it too
      (f.closest('p,.kaavat,.eq-chain') || f).style.breakBefore = 'avoid';
    }
    if (after && after.matches('p') && /^\s*(missä|where|jossa)(?=\s)/i.test(after.textContent)) after.style.breakBefore = 'avoid';
  }
}"""

LONE_FIRST_ROW = r"""() => { const rel = /=|\\approx|<|>|\\le(?![a-z])|\\ge(?![a-z])/;
  for (const n of document.querySelectorAll('main .mj-narrow')) {
    const w = n.previousElementSibling, a = n.querySelector('annotation');
    if (!w || !w.classList.contains('mj-wide') || !a) continue;
    const first = a.textContent.replace(/\\begin\{aligned\}/, '').split('\\\\')[0].replace(/&/g, '').trim();
    // only a quantity alone: no number, sign or operation outside its subscript
    if (!first || first.length > 30 || rel.test(first) || /[0-9+:-]|\\cdot|\\frac/.test(first.replace(/_(\{[^}]*\}|\w)/g, ''))) continue;
    w.style.setProperty('display', 'block', 'important'); n.style.setProperty('display', 'none', 'important');
    const k = w.querySelector('.katex-html');
    if (!k || k.getBoundingClientRect().width > w.parentElement.getBoundingClientRect().width + .5) {
      w.style.removeProperty('display'); n.style.removeProperty('display'); } } }"""

# the address as a reader types it (B 326): without ".html"; the QR code keeps the full address
def shown_url(url):
    return url.replace("https://", "").removesuffix(".html")


# Less empty paper (teacher 2026-12-31, "Vihkoissa ei saa olla noin paljon tyhjää"): a page ends early when the picture that
# should come next does not fit. Each picture is tried after the paragraph that follows it and at 85 % of its width (the picture
# only, never the text beside it); a change stays only when the chapter has fewer pages or less empty space.
FILL_AIM = 0.92
LOW_PAGE = 0.5          # a page before the chapter's last that is less full than this gets the stronger means too
LABEL_FLOOR = 0.85 * 9.26    # pt: the smallest text a drawing has in print after the ordinary 15 % (its smallest label is 9.26 pt)
FIT_MARK = r"""() => {
  let n = 0;
  const seen = (e) => e.getClientRects().length > 0;
  // what may move: a picture with its caption and nothing else; a row that also holds text or a formula never moves
  const pure = (e) => { const c = e.cloneNode(true); c.querySelectorAll('svg, figcaption, button').forEach((x) => x.remove());
    return !c.textContent.trim() && !c.querySelector('p, ul, ol, li, table, h2, h3, h4, .kaavat, .katex'); };
  for (const e of document.querySelectorAll('main .fig, main figure.unit-photo'))
    if (seen(e) && !e.parentElement.closest('.fig, figure') && pure(e)) e.dataset.move = n++;
  // what may shrink: the outermost drawing or photograph itself, not the small pictures inside it or a formula's
  for (const e of document.querySelectorAll('main .fig svg, main .fig img, main .fig-row svg, main figure.unit-photo img'))
    if (seen(e) && !e.parentElement.closest('svg, .katex') && e.getBoundingClientRect().width > 100) e.dataset.shrink = n++;
  return [...document.querySelectorAll('[data-move],[data-shrink]')].flatMap((e) =>
    [['move', e.dataset.move], ['shrink', e.dataset.shrink]].filter((x) => x[1] !== undefined).map(([how, i]) => [+i, how]));
}"""
FIT_MARK_LOW = r"""() => {
  const steps = [...document.querySelectorAll('[data-shrink]')].map((e) => [+e.dataset.shrink, 'shrink20']);
  [...document.querySelectorAll('main .fig')].filter((e) => e.querySelector(':scope > figure.unit-photo') && e.children.length > 1)
    .forEach((e, i) => { e.dataset.pair = i; steps.push([i, 'pair20'], [i, 'pair']); });
  [...document.querySelectorAll('main .worked .step')].forEach((e, i) => { e.dataset.step = i; steps.push([i, 'step']); });
  return steps;
}"""
FIT_DO = r"""([i, how, floor]) => {
  if (how === 'shrink20' || how === 'pair20') {
    // up to 20 % narrower than the picture was, but its smallest label stays at least `floor` pt
    const list = how === 'shrink20' ? [document.querySelector('[data-shrink="' + i + '"]')]
      : [...document.querySelectorAll('[data-pair="' + i + '"] [data-shrink]')];
    let done = false;
    for (const e of list) {
      const now = e.getBoundingClientRect().width;
      const full = e.style.width ? now / 0.85 : now;
      let label = 1e9;
      const vb = e.viewBox && e.viewBox.baseVal;
      if (vb && vb.width) for (const t of e.querySelectorAll('text, foreignObject .katex, foreignObject > div')) {
        if (!t.textContent.trim() || (t.matches('foreignObject > div') && t.querySelector('.katex'))) continue;
        label = Math.min(label, parseFloat(getComputedStyle(t).fontSize) * full / vb.width * 0.75); }
      const want = full * Math.max(0.8, label < 1e9 ? floor / label : 0.8);
      if (want >= now - 1) continue;
      e.dataset.was = e.style.width; e.style.setProperty('width', want + 'px', 'important'); e.style.setProperty('height', 'auto', 'important'); done = true;
    }
    return done; }
  const e = document.querySelector('[data-' + how + '="' + i + '"]');
  if (how === 'pair') { e.classList.add('book-split'); return true; }
  if (how === 'step') {
    // the break may fall between the step's text and its calculation: the wishes that held them together are lifted here
    e.classList.add('book-split');
    const all = [e, ...e.querySelectorAll('*')];
    for (let s = e.nextElementSibling; s; s = s.nextElementSibling) all.push(s);
    for (const x of all) for (const k of ['breakBefore', 'breakAfter'])
      if (x.style && x.style[k]) { x.dataset[k] = x.style[k]; x.style[k] = ''; }
    // a short lead such as "Substitution." is not left at the foot of a page without its calculation
    for (const c of e.querySelectorAll('.eq-chain, .katex-display, .kaavat')) {
      const lead = c.previousElementSibling;
      if (lead && lead.matches('p') && !lead.matches('.step-label') && lead.textContent.trim().length < 60) {
        lead.style.breakAfter = 'avoid'; lead.dataset.lead = '1'; } }
    return true; }
  if (how === 'shrink') { e.style.setProperty('width', 0.85 * e.getBoundingClientRect().width + 'px', 'important'); e.style.setProperty('height', 'auto', 'important'); return true; }
  // past the one paragraph of running text that follows, and nothing else (2026-12-31: the order of the text never changes): not a
  // heading, list, formula or box, not "missä ..." or a lead-in to a formula, and not when the words point at the picture's place
  const next = e.nextElementSibling, near = (x) => x ? x.textContent : '';
  if (!next || !next.matches('p') || next.querySelector('.katex-display, .eq-chain') || /^\s*(missä|jossa|where)(?=\s)/i.test(near(next)) || /:\s*$/.test(near(next))
      || /(alla|yllä|edellä)\s*(olev|näky)|viereis|seuraava(ssa|n)? kuva|\b(below|above)\b/i.test(near(next) + near(e.previousElementSibling))) return false;
  next.after(e); return true; }"""
FIT_UNDO = r"""([i, how]) => {
  if (how === 'shrink20' || how === 'pair20') {
    for (const e of document.querySelectorAll('[data-was]')) {
      if (e.dataset.was) e.style.setProperty('width', e.dataset.was, 'important'); else { e.style.removeProperty('width'); e.style.removeProperty('height'); }
      delete e.dataset.was; }
    return; }
  const e = document.querySelector('[data-' + how + '="' + i + '"]');
  if (how === 'pair') { e.classList.remove('book-split'); return; }
  if (how === 'step') {
    e.classList.remove('book-split');
    for (const x of e.querySelectorAll('[data-lead]')) { x.style.breakAfter = ''; delete x.dataset.lead; }
    const all = [e, ...e.querySelectorAll('*')];
    for (let s = e.nextElementSibling; s; s = s.nextElementSibling) all.push(s);
    for (const x of all) for (const k of ['breakBefore', 'breakAfter'])
      if (x.dataset && x.dataset[k]) { x.style[k] = x.dataset[k]; delete x.dataset[k]; }
    return; }
  if (how === 'shrink') { e.style.removeProperty('width'); e.style.removeProperty('height'); } else e.previousElementSibling.before(e); }"""


def page_fills(pdf):
    """How far down each A5 page of a printed chapter the content reaches, 0..1 of the text area (10 mm from the top, 188 mm high):
    the lowest text, formula or drawing. A box's pale frame does not count, so empty paper inside a box is empty."""
    import pypdfium2   # requirements-ci.txt
    out = []
    for pg in pypdfium2.PdfDocument(pdf):
        img = pg.render(scale=1).to_pil().convert("L")
        k = img.height / 210
        box = img.crop((0, round(10 * k), img.width, round(199 * k))).point(lambda v: 255 if v < 170 else 0).getbbox()
        out.append(min(1.0, box[3] / (188 * k)) if box else 0.0)
    return out


def emptiness(fills):
    """(pages, the empty space of the pages before the last one below the aim): smaller is better."""
    return len(fills), sum((FILL_AIM - v) ** 2 for v in fills[:-1] if v < FILL_AIM)


def a5_pdf(page):
    """The page as A5 pages. The site's "afterprint" closes what "beforeprint" opened (lesson.js): it is opened again, so that
    the next render and the checks see the same page."""
    pdf = page.pdf(format="A5", print_background=True, prefer_css_page_size=True)
    page.evaluate("() => window.dispatchEvent(new Event('beforeprint'))")
    return pdf


def low_pages(fills):
    """The pages before the last one that are less than LOW_PAGE full."""
    return sum(v < LOW_PAGE for v in fills[:-1])


# the Pohjatiedot rows that are printed on the chapter's first page, of all of them
def prior_on_first(pdf, names):
    import pypdfium2
    squash = lambda s: re.sub(r"[^a-zåäö]", "", s.lower())
    first = squash(pypdfium2.PdfDocument(pdf)[0].get_textpage().get_text_range())
    return sum(squash(n) in first for n in names)


def fit_prior(page, pdf):
    """The Pohjatiedot box on the opening page: closer lines when that is enough, else it goes on over the page between rows."""
    names = page.evaluate("() => [...document.querySelectorAll('main details.prior li')].map((e) => (e.firstElementChild || e).textContent.trim())")
    if not names or prior_on_first(pdf, names) == len(names):
        return pdf
    mark = lambda name, on: page.evaluate("([c, on]) => document.querySelector('main details.prior').classList.toggle(c, on)", [name, on])
    mark("book-tight", True)
    new = a5_pdf(page)
    if prior_on_first(new, names) == len(names):
        return new
    mark("book-tight", False)
    if len(names) < 4:
        return pdf
    mark("book-split", True)
    new = a5_pdf(page)
    if prior_on_first(new, names) >= 2 and len(page_fills(new)) <= len(page_fills(pdf)):
        return new
    mark("book-split", False)
    return pdf


def fit_pages(page, pdf):
    best = emptiness(page_fills(pdf))
    if best[1]:
        for step in page.evaluate(FIT_MARK):
            if not page.evaluate(FIT_DO, step):
                continue
            new = a5_pdf(page)
            score = emptiness(page_fills(new))
            if score < best:
                pdf, best = new, score
                if not best[1]:
                    break
            else:
                page.evaluate(FIT_UNDO, step)
    low = low_pages(page_fills(pdf))
    if low:                      # the stronger means, only while a page is less than half full
        for step in page.evaluate(FIT_MARK_LOW):
            if not page.evaluate(FIT_DO, [*step, LABEL_FLOOR]):
                continue
            new = a5_pdf(page)
            fills = page_fills(new)
            if low_pages(fills) < low and len(fills) <= len(page_fills(pdf)):
                pdf, low = new, low_pages(fills)
                if not low:
                    break
            else:
                page.evaluate(FIT_UNDO, step)
    return pdf


def render_chapter(page, f, url, label, probe=None):
    """(the chapter title as HTML, its A5 pages as a PDF). probe: called with the page just before it is printed (the checks)."""
    page.goto(f.as_uri(), wait_until="networkidle")
    page.evaluate("() => window.dispatchEvent(new Event('beforeprint'))")
    # the title as HTML: a formula in it stays KaTeX (rule 1); the MathML copy is dropped so it is not printed twice
    title = page.evaluate("() => { const h = document.querySelector('main h1'); if (!h) return document.title; "
                          "const c = h.cloneNode(true); c.querySelectorAll('.katex-mathml').forEach((m) => m.remove()); "
                          "return c.innerHTML.trim(); }")
    # the whole content of a "Pysähdy ja mieti" answer (paragraphs, formulas, lists) is one block turned 180 degrees (teacher
    # 2026-12-04, B 210); the summary "Vastaus" stays upright
    page.evaluate("""() => { for (const d of document.querySelectorAll('.stop-think-a')) {
      const w = document.createElement('div'); w.className = 'st-flip';
      for (const c of [...d.childNodes]) if (!(c.nodeType === 1 && c.tagName === 'SUMMARY')) w.appendChild(c);
      d.appendChild(w); } }""")
    # the Tiivistelmä and Yleinen virhekäsitys boxes become plain boxes: Chromium does not keep a <summary> with what follows
    # it, so a title stayed alone at the foot of a page (2026-12-23)
    page.evaluate("""() => { for (const d of document.querySelectorAll('main details.theory-box')) {
      const box = document.createElement('div'); box.className = 'theory-box book-box';
      for (const c of [...d.childNodes]) {
        if (c.nodeType === 1 && c.tagName === 'SUMMARY') { const t = document.createElement('p'); t.className = 'book-sum'; t.append(...c.childNodes); box.appendChild(t); }
        else box.appendChild(c); }
      d.replaceWith(box); } }""")
    page.add_style_tag(content=BOOK_CSS)
    box = (f'<div class="book-qr">{qr_svg(url)}<p>{html.escape(label)}:<br>'
           f'<span class="u">{html.escape(shown_url(url)).replace("/", "/<wbr>")}</span></p></div>')   # a line breaks only after a slash
    # measure in the printed column width: a kept-whole box taller than ~45 % of the page body may break instead
    page.emulate_media(media="print")
    page.set_viewport_size({"width": round(126 * 96 / 25.4), "height": 900})
    page.evaluate("""() => { const page = 188 * 96 / 25.4;
      // a box shorter than a page is never split (teacher 2026-12-09, B 326)
      for (const el of document.querySelectorAll('main *'))
        if (getComputedStyle(el).breakInside === 'avoid' && el.getBoundingClientRect().height > 0.97 * page)
          el.classList.add('book-may-break');
      for (const d of document.querySelectorAll('main details.opt'))
        if (d.querySelector('.worked') && d.getBoundingClientRect().height > 0.97 * page) d.classList.add('book-open'); }""")
    page.evaluate(KEEP_WITH_FORMULA)
    # photos as JPEG at print resolution (about 190 dpi over the column): Chromium otherwise embeds them as lossless PNG
    # at full size and a course book grows to 20-30 MB
    page.evaluate("""async () => {
      for (const img of document.querySelectorAll('main img')) {
        if (/\\.svg($|[?#])/i.test(img.currentSrc || img.src)) continue;
        img.loading = 'eager';   // a lazy photo below the fold has not loaded yet
        const white = await window.bookWhiten(img.currentSrc || img.src);   // a drawing on the site's cream paper: white paper in the book (booklet_whiten.py)
        if (white) { img.removeAttribute('srcset'); img.src = white; await img.decode().catch(() => {}); continue; }
        if (!img.complete || !img.naturalWidth) await img.decode().catch(() => {});
        const scale = Math.min(1, 900 / img.naturalWidth);
        if (!img.naturalWidth) continue;
        const c = document.createElement('canvas');
        c.width = Math.round(img.naturalWidth * scale); c.height = Math.round(img.naturalHeight * scale);
        const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(img, 0, 0, c.width, c.height);
        img.removeAttribute('srcset'); img.src = c.toDataURL('image/jpeg', 0.82);
        await img.decode().catch(() => {});
      }
      // a raster picture inside an inline SVG figure (<image href>) is the same: 1600 px lossless otherwise
      for (const el of document.querySelectorAll('main svg image')) {
        const src = el.getAttribute('href') || el.getAttributeNS('http://www.w3.org/1999/xlink', 'href') || '';
        if (!src || /\\.svg($|[?#])/i.test(src) || src.startsWith('data:image/svg')) continue;
        const white = await window.bookWhiten(new URL(src, document.baseURI).href);
        if (white) { el.removeAttribute('xlink:href'); el.setAttribute('href', white); continue; }
        const im = new Image(); im.src = new URL(src, document.baseURI).href;
        if (!await im.decode().then(() => true, () => false) || !im.naturalWidth) continue;
        const scale = Math.min(1, 900 / im.naturalWidth);
        const c = document.createElement('canvas');
        c.width = Math.round(im.naturalWidth * scale); c.height = Math.round(im.naturalHeight * scale);
        const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, 0, 0, c.width, c.height);
        el.removeAttribute('xlink:href'); el.setAttribute('href', c.toDataURL('image/jpeg', 0.82));
      } }""")
    # a figure's own cream paper (figlib PAPER, the rectangle that fills an opening illustration) is white too
    page.evaluate("""() => { for (const svg of document.querySelectorAll('main svg')) {
      const vb = (svg.getAttribute('viewBox') || '').split(/[\\s,]+/).map(Number);
      for (const r of svg.querySelectorAll(':scope > rect, :scope > g > rect'))
        if (/^#f6f1e6$/i.test(r.getAttribute('fill') || '') && vb.length === 4 && +r.getAttribute('width') >= 0.9 * vb[2]) r.setAttribute('fill', '#fff'); } }""")
    page.evaluate("""(b) => { const h = document.querySelector('main h1');
      const media = h.closest('.intro')?.querySelector('.intro-media');
      if (!media) { (h.closest('.intro-head')?.querySelector('blockquote') || h).insertAdjacentHTML('afterend', b); return; }
      const hero = document.createElement('div'); hero.className = 'book-hero'; media.before(hero);
      hero.appendChild(media); hero.insertAdjacentHTML('beforeend', b); }""", box)
    page.evaluate(LONE_FIRST_ROW)
    pdf = fit_pages(page, fit_prior(page, a5_pdf(page)))
    if probe:
        probe(page)
    return title, pdf


FONTS = SITE / "vendor/fonts"
BRAND = SITE / "brand"
# the cover illustration of each part (teacher 2026-12-06, B 293 and B 295; work queue 65): one drawn SVG per part, the same on the Finnish and the English
# cover, viewBox 0 0 220 180, no text. Only the illustrations the teacher has approved are in this folder; a part without one gets no illustration
# (never another part's picture). The new ones wait in docs/audits/ until the teacher approves them (B-row), then move here.
ILLU_DIR = ROOT / "assets/shared/vihkokuvitus"
SITE_HOME = "https://ruukkilab.fi/"
# the covers in the site's colours (teacher 2026-11-07): the site's background colour #f7f3ec, `--bg` (teacher 2026-12-04, B 236 "Haluan värilliset kannet"; it replaces
# B 216's white cover) with the
# Ruukkilabra wordmark (its subtitle is part of the logo), the course in forest green over a thin green and copper
# rule, the school's logo in black; the back cover has the site's address with a QR code. Covers have no margins.
FRONT_CSS = """
@font-face{font-family:"Fraunces";font-weight:100 900;src:url(%(fraunces)s) format("woff2")}
@font-face{font-family:"Plus Jakarta Sans";font-weight:200 800;src:url(%(jakarta)s) format("woff2")}
@page{size:A5;margin:16mm 15mm}@page cover{margin:0}
html,body{margin:0}body{font-family:"Plus Jakarta Sans",Arial,sans-serif;color:#14171e;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.cover{page:cover;box-sizing:border-box;width:148mm;height:209.5mm;display:flex;flex-direction:column;background:#f7f3ec;
  padding:22mm 16mm 16mm;overflow:hidden}
.logo{display:block;width:92mm;height:auto}
.rule{height:1.6mm;margin:15.45mm 0 9mm;background:linear-gradient(to right,#1a4b2e 0 72%%,#d76a10 72%% 100%%);width:40mm}
.code{font:700 40pt/1 "Fraunces",Georgia,serif;color:#1a4b2e}
h1{font:600 20pt/1.22 "Fraunces",Georgia,serif;margin:4mm 0 0;max-width:112mm;color:#14532d}
.lang-mark{font:700 11pt/1.3 "Plus Jakarta Sans",sans-serif;color:#d76a10;margin:2mm 0 0}
.illu{display:block;width:58.2mm;height:47.6mm;margin:-1mm 0 0 auto}
.foot{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:6mm}
.school{width:54mm;height:auto}
.edition{font-size:8pt;color:#474c5b;white-space:nowrap}
.back{break-before:page;justify-content:space-between;align-items:center;text-align:center}
.back .symbol{width:30mm;height:auto;margin-top:10mm}
.back .note{font-size:9pt;color:#474c5b;margin:6mm 0 0;max-width:90mm;line-height:1.45}
.qr{display:flex;flex-direction:column;align-items:center;gap:3mm;font:700 14pt "Plus Jakarta Sans",sans-serif;color:#1a4b2e}
.qr svg{width:30mm;height:30mm}
.code span{font-size:22pt;font-weight:600}
.chs{margin:8mm 0 0;padding:0;list-style:none;font-size:10pt;line-height:1.35}
.chs li{display:flex;gap:2mm;margin:0 0 1.6mm}.chs b{flex:none;width:7mm;color:#14532d}
li.part{display:block;margin:4mm 0 2mm;font:700 9pt "Plus Jakarta Sans",sans-serif;letter-spacing:.04em;text-transform:uppercase;color:#d76a10}
li.part:first-child{margin-top:0}li.here .t,li.here .n,li.here .p{font-weight:700}
h2{font:700 15pt "Fraunces",Georgia,serif;color:#14532d;margin:0 0 6mm;break-before:page}
ol{list-style:none;padding:0;margin:0;font-size:10pt}
li{display:flex;gap:2mm;margin:0 0 2.2mm;line-height:1.3}li .n{flex:none;width:7mm;color:#14532d;font-weight:700}
li .t{flex:1}li .p{flex:none;width:8mm;text-align:right}""" % {
    "fraunces": (FONTS / "fraunces-latin-wght-normal.woff2").as_uri(),
    "jakarta": (FONTS / "plus-jakarta-sans-latin-wght-normal.woff2").as_uri()}


def _doc(lang, body):
    return (f'<!doctype html><html lang="{lang[:2]}"><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{(SITE / "vendor/katex/katex.min.css").as_uri()}"><style>{FRONT_CSS}</style>'
            f'<body>{body}</body></html>')


def _part_label(t, key, k, n, a, b):
    """'Osa 2/4 · luvut 5-9' (one chapter: 'luku 5')."""
    return t["toc_part_one" if a == b else key].format(k=k, n=n, a=a, b=b)


def cover_illustration(course, part, illu_dir=None):
    """The SVG file of the part's cover illustration, or None when the part has no approved one."""
    f = pathlib.Path(illu_dir or ILLU_DIR) / f"{course}-osa{part}.svg"
    return f if f.exists() else None


def _lang_mark(t):
    """The cover line that says which language version the book is (TEXT[lang]["lang_mark"]); no language has one yet: the words
    need the teacher's approval."""
    return f'<p class="lang-mark">{html.escape(t["lang_mark"])}</p>' if t.get("lang_mark") else ""


def edition_line(lang, date):
    """The cover's edition line (B 762, teacher 2026-12-23): the booklet's publication day."""
    text = (f"{date.day} {('January February March April May June July August September October November December').split()[date.month - 1]} "
            f"{date.year}" if lang == "en" else f"{date.day}.{date.month}.{date.year}" )
    return TEXT[lang]["edition"].format(date=text)


def front_html(course, lang, course_title, titles, starts, bounds, part, illu_dir=None, date=None):
    """The front cover and the inside cover of part `part` (1-based). titles: the chapters' titles as HTML; starts: the page number
    of each chapter (chapter 1 is page 1); bounds: the parts as (first chapter, end chapter) pairs; date: the publication day (today)."""
    t = TEXT[lang]
    n = len(bounds)
    a, b = bounds[part - 1]
    logo = BRAND / ("ruukkilabra-logo-en.svg" if lang == "en" else "ruukkilabra-logo-fi.svg")
    chs = "".join(f'<li><b>{i + 1}</b><span>{titles[i]}</span></li>' for i in range(a, b))
    rows = ""
    for k, (pa, pb) in enumerate(bounds, 1):
        rows += f'<li class="part">{html.escape(_part_label(t, "toc_part", k, n, pa + 1, pb))}</li>'
        rows += "".join(f'<li class="{"here" if k == part else ""}"><span class="n">{i + 1}</span><span class="t">{titles[i]}</span>'
                        f'<span class="p">{starts[i]}</span></li>' for i in range(pa, pb))
    ill = cover_illustration(course, part, illu_dir)
    ill_html = f'<img class="illu" src="{ill.as_uri()}" alt="">' if ill else ""
    return _doc(lang, f'<div class="cover"><img class="logo" src="{logo.as_uri()}" alt="Ruukkilabra">'
                      f'<div class="rule"></div><div class="code">{course}<span>{html.escape(t["cover_part"].format(course="", k=part, n=n))}</span></div>'
                      f'<h1>{html.escape(course_title)}</h1>{_lang_mark(t)}<ul class="chs">{chs}</ul>{ill_html}'
                      f'<div class="foot"><img class="school" src="{(BRAND / "kiviruukin-lukio-rivi-musta.svg").as_uri()}" '
                      f'alt="Kiviruukin lukio"><span class="edition">{html.escape(edition_line(lang, date or datetime.date.today()))}</span></div></div>'
                      f'<h2>{t["toc"]}</h2><ol>{rows}</ol>')


def back_html(lang):
    t = TEXT[lang]
    return _doc(lang, f'<div class="cover back"><div><img class="symbol" src="{(BRAND / "ruukkilabra-symboli.svg").as_uri()}" '
                      f'alt=""><p class="note">{t["note"]}</p></div>'
                      f'<div class="qr">{qr_svg(SITE_HOME)}ruukkilab.fi</div>'
                      f'<img class="school" src="{(BRAND / "kiviruukin-lukio-rivi-musta.svg").as_uri()}" alt="Kiviruukin lukio">'
                      f'</div>')


def stamp(pg, number):
    """Stamps the page number at the foot of an A5 page."""
    buf = io.BytesIO()
    w, h = float(pg.mediabox.width), float(pg.mediabox.height)
    c = canvas.Canvas(buf, pagesize=(w, h))
    c.setFont("Helvetica", 8)
    c.setFillGray(.35)
    c.drawCentredString(w / 2, 7 * MM, str(number))
    c.save()
    pg.merge_page(PdfReader(buf).pages[0])
    return pg


def _drawn_bytes(page):
    """The size of what a page draws: its content stream and the forms it places (Chromium draws through form XObjects)."""
    n = len(page.get_contents().get_data()) if page.get_contents() is not None else 0
    for x in page["/Resources"].get("/XObject", {}).values():
        x = x.get_object()
        n += len(x.get_data()) if x["/Subtype"] == "/Form" else 10**9      # an image is content
    return n


def chapter_pages(pdf):
    """The pages of a printed chapter. A last page that holds only the bottom edge of a box (no text, no picture) is dropped."""
    pages = list(PdfReader(io.BytesIO(pdf)).pages)
    while len(pages) > 1 and not pages[-1].extract_text().strip() and _drawn_bytes(pages[-1]) < 5000:
        pages.pop()
    return pages


def note_page(w, h):
    """A page of 5 mm squares in light grey, without text: the filler pages before the back cover are pages to write on."""
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(w, h))
    c.setStrokeGray(.84)
    c.setLineWidth(.3)
    step = 5 * MM
    nx, ny = int((w - 22 * MM) // step), int((h - 24 * MM) // step)
    x0, y0 = (w - nx * step) / 2, (h - ny * step) / 2
    c.grid([x0 + i * step for i in range(nx + 1)], [y0 + i * step for i in range(ny + 1)])
    c.save()
    return PdfReader(buf).pages[0]


def add_chapter(book, pages, start):
    """Adds a chapter's pages to `book` with their page numbers. The page is stamped after it is in the writer (pypdf 7 refuses
    to change a page that is not)."""
    for j, pg in enumerate(pages):
        stamp(book.add_page(pg), start + j)


def write_book(book, path, chapter_texts):
    """Compresses and writes a part. The order matters with pypdf 7: the page streams first, then the shared objects; the other
    way round some pages came out blank (2026-12-23). chapter_texts: {page index in the book: the chapter page's text before it
    was added}; a page that lost its text stops the build."""
    for pg in book.pages:
        pg.compress_content_streams()
    book.compress_identical_objects()
    with open(path, "wb") as fh:
        book.write(fh)
    out = PdfReader(path).pages
    lost = [i + 1 for i, t in chapter_texts.items() if len(out[i].extract_text().split()) < min(2, len(t.split()))]
    if lost:
        sys.exit(f"{pathlib.Path(path).name}: pages {lost} lost their content when the book was written")


def parts_note(out, course, lang):
    """Where a build into `out` notes its cut, so that the next language of a preview takes it as --publish would."""
    return pathlib.Path(out) / f".parts-{course}-{lang}.json"


def choose_parts(course, lang, sizes, max_sheets, preview=None):
    """The parts of the course as (first chapter, end chapter) pairs. The same parts in every language: when another language of
    the course is published with the same limit and its parts still fit these page counts, they are kept. preview: the --out
    folder of a build that does not publish; a cut noted there counts before the published one."""
    import booklets
    plan = bp.plan_parts(sizes, bp.module_starts(course), max_sheets)
    cuts = {}
    for e in sorted(booklets.load().values(), key=lambda e: e["part"]):
        if e["course"] == course and e.get("max_sheets") == max_sheets:
            cuts.setdefault(e["lang"], []).append((e["first"] - 1, e["last"]))
    if preview:
        for f in sorted(pathlib.Path(preview).glob(f".parts-{course}-*.json")):
            note = json.loads(f.read_text())
            if note["max_sheets"] == max_sheets:
                cuts[f.stem.split(f".parts-{course}-")[1]] = [tuple(x) for x in note["parts"]]
    for other in sorted(set(cuts) - {lang}):
        theirs = cuts[other]
        if theirs[0][0] == 0 and theirs[-1][1] == len(sizes) and all(sum(sizes[a:b]) <= bp.capacity(max_sheets) for a, b in theirs):
            if theirs != plan:
                print(f"{course}-{lang}: parts follow the published {other} book ({len(theirs)} parts)", file=sys.stderr)
            return theirs
        print(f"WARNING {course}-{lang}: the parts of the {other} book do not fit this language; its parts differ from {other}", file=sys.stderr)
    return plan


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("course")
    ap.add_argument("--lang", default="fi", choices=sorted(TEXT))
    ap.add_argument("--out", default=str(ROOT / "print"))
    ap.add_argument("--max-sheets", type=int, default=bp.MAX_SHEETS,
                    help=f"A4 sheets in one part (the finisher's limit; default {bp.MAX_SHEETS} = {4 * bp.MAX_SHEETS} pages)")
    ap.add_argument("--publish", action="store_true", help="also put the parts on the site's Vihkot page (booklets/)")
    a = ap.parse_args()
    course = a.course.upper()
    chs, sub = chapters(course, a.lang)
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    label = TEXT[a.lang]["qr"]
    with sync_playwright() as pw:
        b = launch(pw, args=["--allow-file-access-from-files"])   # site images on a canvas (photos as JPEG, render_chapter)
        page = b.new_page()
        page.expose_function("bookWhiten", _whiten_url)
        rendered = []
        for cid, f in chs:
            title, pdf = render_chapter(page, f, page_url(a.lang, f.name), label)
            rendered.append((title, chapter_pages(pdf)))
            print(f"{cid}: {len(rendered[-1][1])} pages", file=sys.stderr)
        index = sub / f"{course}.html"
        course_title = course
        if index.exists():
            page.goto(index.as_uri())
            course_title = page.evaluate("() => document.querySelector('main h1')?.textContent.trim() || ''") or course
            course_title = re.sub(rf"^{course}\s*[:·–-]?\s*", "", course_title)
        sizes = [len(r) for _, r in rendered]
        titles = [t for t, _ in rendered]
        starts = [1 + sum(sizes[:i]) for i in range(len(sizes))]       # chapter 1 is page 1
        bounds = choose_parts(course, a.lang, sizes, a.max_sheets, preview=None if a.publish else out)
        if not a.publish:
            parts_note(out, course, a.lang).write_text(json.dumps({"max_sheets": a.max_sheets, "parts": bounds}))
        fronts = []
        today = datetime.date.today()                              # the cover's edition day and booklets.json's
        for k in range(1, len(bounds) + 1):
            front_file = out / f".{course}-{a.lang}-front.html"        # a file, so the page may load KaTeX's file:// CSS
            front_file.write_text(front_html(course, a.lang, course_title, titles, starts, bounds, k, date=today), encoding="utf-8")
            page.goto(front_file.as_uri(), wait_until="networkidle")
            front_file.unlink()
            front = PdfReader(io.BytesIO(page.pdf(format="A5", prefer_css_page_size=True)))
            if len(front.pages) != 2:
                sys.exit(f"{course} part {k}: the cover and the contents take {len(front.pages)} pages, not 2 (the contents must fit the inside cover)")
            fronts.append(front)
        back_file = out / f".{course}-{a.lang}-back.html"
        back_file.write_text(back_html(a.lang), encoding="utf-8")
        page.goto(back_file.as_uri(), wait_until="networkidle")
        back_file.unlink()
        back = PdfReader(io.BytesIO(page.pdf(format="A5", prefer_css_page_size=True)))
        b.close()
    if a.publish:
        import booklets
        booklets.forget(course, a.lang)          # an earlier cut of this course and language is replaced as a whole
    for k, (fa, fb) in enumerate(bounds, 1):
        book = PdfWriter()
        for pg in fronts[k - 1].pages:
            book.add_page(pg)
        w, h = float(book.pages[0].mediabox.width), float(book.pages[0].mediabox.height)
        texts = {}
        for i in range(fa, fb):
            texts.update({len(book.pages) + j: pg.extract_text() for j, pg in enumerate(rendered[i][1])})
            add_chapter(book, rendered[i][1], starts[i])
        n, pad = bp.part_pages(sum(sizes[fa:fb]))
        for _ in range(pad):                     # pages to write on, so that the back cover is the last page of the folded booklet
            book.add_page(note_page(w, h))
        book.add_page(back.pages[0])
        assert len(book.pages) == n and n % 4 == 0 and n <= 4 * a.max_sheets, (course, k, len(book.pages), n)
        a5 = out / f"{course}-{a.lang}-osa{k}.pdf"
        write_book(book, a5, texts)
        print(f"{course}-{a.lang} part {k}/{len(bounds)}: chapters {fa + 1}-{fb}, {sum(sizes[fa:fb])} chapter pages, "
              f"{n} A5 pages ({pad} blank), {n // 4} A4 sheets; {a5.name}")
        if a.publish:   # Vihkot (teacher 2026-11-07): the page lists booklets/; build.py copies it to site/vihkot/
            booklets.record(course, a.lang, k, len(bounds), fa + 1, fb, a5, n, a.max_sheets, today.isoformat())
    if a.publish:
        print("published the A5 files to booklets/; rebuild the site (python scripts/build.py)")


if __name__ == "__main__":
    main()
