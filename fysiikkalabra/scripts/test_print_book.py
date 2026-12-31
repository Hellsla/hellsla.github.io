"""The printed booklet of one chapter (scripts/print_book.py), drawn as pictures and read back. Needs the built site/ (about half a
minute). It holds the faults found on 2026-12-23 (docs/audits/2026-12-23-tarkistus-vihkot/): the content under a square root was
painted white, the chapter's QR code was cut off, pypdf 7 refused to stamp the page numbers and a "Pysähdy ja mieti" box was
split from its answer. The chapter is fy7-8: it has square roots, and without the rule its boxes split over two pages.

    python scripts/test_print_book.py
"""
import io, pathlib, sys, tempfile

import pypdfium2
import zxingcpp
from pypdf import PdfReader, PdfWriter
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import clipped_math
import check_book_order
import print_book as pb  # noqa: E402
from _browser import launch  # noqa: E402

LESSON = "fy7-8"
# the radicand alone in a colour that nothing else on a page has (not the root sign): it shows in the picture only when nothing covers it
MARK = "\n.katex .sqrt .svg-align,.katex .sqrt .svg-align *{color:#ff00ff!important}\n"
# the chapters of a book in which pages came out blank when it was compressed in the wrong order (pypdf 7)
BOOK = ("fy1-1", "fy1-2", "fy1-3", "fy1-4")
TITLES = "fy7-7"      # a chapter where "Yleinen virhekäsitys" stayed alone at the foot of a page
LONE = "fy1-2"        # a calculation split by hand whose first row is "s" alone (teacher 2026-12-09, B 326)
errors = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok or not detail else f": {detail}"))
    if not ok:
        errors.append(name)


def pictures(pdf, dpi=200):
    doc = pypdfium2.PdfDocument(pdf)
    return [doc[i].render(scale=dpi / 72).to_pil().convert("RGB") for i in range(len(doc))]


def codes(img):
    return [c.text for c in zxingcpp.read_barcodes(img)]


CARDS = "fy4-9"       # formula cards and a photograph (2026-12-31)
CHAIN = "fy4-11"      # a last step whose calculation is printed in rows, the left side first
ROOMY = "fy4-4"       # pictures that did not fit left pages largely empty (teacher 2026-12-31)
ORDER = ("fy4-2", "fy4-3")   # a picture row with a formula card was moved past the text around it (2026-12-31)
PRIOR = "fy7-2"       # a Pohjatiedot box too long for the opening page went whole to the next one (2026-12-31)
# pages under half full: a drawing and its photograph as one block (fy7-1), a long solution step (en/fy1-3) (2026-12-31)
HALF = (("fi", "fy7-1"), ("en", "fy1-3"))
BOLD = "fy4-5"        # a concept card's term in a numbered list lost its bold
WEIGHTS = """() => [...document.querySelectorAll('main strong.kc-ready')].map((e) => getComputedStyle(e.querySelector('button') || e).fontWeight)"""
TEXT_SIZES = """() => [...new Set([...document.querySelectorAll('main p')].filter((e) => e.checkVisibility() && !e.closest('figure, figcaption, .book-qr, .intro-head, .prior'))
                 .map((e) => Math.round(parseFloat(getComputedStyle(e).fontSize) * 10) / 10))]"""
SIZES = """() => { const s = (q) => [...document.querySelectorAll(q)].filter((e) => e.checkVisibility()).map((e) => parseFloat(getComputedStyle(e).fontSize));
  return {credit: s('main figcaption .photo-credit'), caption: s('main figcaption'), chain: s('main .eq-chain .katex'), display: s('main .katex-display > .katex'),
          colour: [...document.querySelectorAll('main .eq-chain.lead')].filter((e) => e.checkVisibility()).map((e) => getComputedStyle(e).color === getComputedStyle(document.querySelector('main p')).color)}; }"""


def main():
    f = pb.SITE / f"{LESSON}.html"
    if not f.is_file():
        sys.exit(f"{f} is not built: python scripts/build.py")
    url = pb.page_url("fi", f.name)
    pb.BOOK_CSS += MARK
    with sync_playwright() as pw:
        b = launch(pw, args=["--allow-file-access-from-files"])
        page = b.new_page()
        page.expose_function("bookWhiten", pb._whiten_url)
        _, pdf = pb.render_chapter(page, f, url, pb.TEXT["fi"]["qr"])
        back_file = pb.SITE / ".test-print-book-back.html"
        back_file.write_text(pb.back_html("fi"), encoding="utf-8")
        try:
            page.goto(back_file.as_uri(), wait_until="networkidle")
            back = page.pdf(format="A5", prefer_css_page_size=True)
        finally:
            back_file.unlink()
        g = pb.SITE / f"{TITLES}.html"
        titles_pdf = pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"])[1]
        g = pb.SITE / "en" / f"{LONE}.html"
        lone_pdf = pb.render_chapter(page, g, pb.page_url("en", g.name), pb.TEXT["en"]["qr"])[1]
        g = pb.SITE / f"{CARDS}.html"
        cut, sizes = [], {}
        cards_pdf = pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"],
                                      probe=lambda p: (sizes.update(p.evaluate(SIZES)), cut.extend(clipped_math.clipped(p))))[1]
        g = pb.SITE / f"{ROOMY}.html"
        text_sizes, weights = [], []
        fills = pb.page_fills(pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"],
                                                probe=lambda p: text_sizes.extend(p.evaluate(TEXT_SIZES)))[1])
        order_wrong = []
        for cid in ORDER:
            order_wrong += check_book_order.chapter(page, pb.SITE / f"{cid}.html", "fi")[1]
        page.emulate_media(media=None)
        g = pb.SITE / f"{PRIOR}.html"
        rows = []
        prior_pdf = pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"], probe=lambda p: rows.extend(p.evaluate(
            "() => [...document.querySelectorAll('main .prior li')].map((e) => (e.firstElementChild || e).textContent.trim())")))[1]
        prior_rows = (pb.prior_on_first(prior_pdf, rows), len(rows))
        half = {}
        for lang, cid in HALF:
            g = pb.SITE / ("" if lang == "fi" else lang) / f"{cid}.html"
            v = pb.page_fills(pb.render_chapter(page, g, pb.page_url(lang, g.name), pb.TEXT[lang]["qr"])[1])
            half[f"{lang}/{cid}"] = [round(x, 2) for x in v[:-1] if x < pb.LOW_PAGE]
        g = pb.SITE / f"{BOLD}.html"
        pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"], probe=lambda p: weights.extend(p.evaluate(WEIGHTS)))
        g = pb.SITE / f"{CHAIN}.html"
        rows_sizes = {}
        pb.render_chapter(page, g, pb.page_url("fi", g.name), pb.TEXT["fi"]["qr"], probe=lambda p: rows_sizes.update(p.evaluate(SIZES)))
        chapters = []
        for cid in BOOK:
            g = pb.SITE / "en" / f"{cid}.html"
            chapters.append(pb.chapter_pages(pb.render_chapter(page, g, pb.page_url("en", g.name), pb.TEXT["en"]["qr"])[1]))
        b.close()

    whole, texts, number = PdfWriter(), {}, 1
    for pages in chapters:
        texts.update({len(whole.pages) + j: pg.extract_text() for j, pg in enumerate(pages)})
        pb.add_chapter(whole, pages, number)
        number += len(pages)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            pb.write_book(whole, pathlib.Path(tmp) / "book.pdf", texts)
            check("a book of several chapters keeps the content of every page", True)
        except SystemExit as e:
            check("a book of several chapters keeps the content of every page", False, str(e))

    pages = pb.chapter_pages(pdf)
    book = PdfWriter()
    try:
        pb.add_chapter(book, pages, 1)
        stamped = True
    except Exception as e:      # pypdf 7: a page outside the writer cannot be changed
        stamped = str(e)
        check("page numbers are stamped with this pypdf", False, stamped)
    if stamped is True:
        for pg in PdfReader(io.BytesIO(back)).pages:
            book.add_page(pg)
        out = io.BytesIO()
        book.write(out)
        texts = [p.extract_text() for p in PdfReader(out).pages]
        check("page numbers are stamped with this pypdf", texts[0].strip().endswith("1") and str(len(pages)) in texts[len(pages) - 1])
        shots = pictures(out.getvalue())
        check("the chapter's QR code reads from the printed page", url in codes(shots[0]), f"read {codes(shots[0])}")
        found = [c for c in zxingcpp.read_barcodes(shots[0]) if c.text == url]
        check("the QR code stands beside the opening illustration, on the right", bool(found) and found[0].position.top_left.x > shots[0].width / 2)
        first = "".join(texts[0].split())
        check("the printed address has no .html", "ruukkilab.fi/fy7-8" in first and "fy7-8.html" not in first, first[:200])
        check("the back cover's QR code reads from the printed page", pb.SITE_HOME in codes(shots[-1]), f"read {codes(shots[-1])}")
        marked = [i + 1 for i, img in enumerate(shots) if sum(n for n, (r, g, bl) in img.getcolors(1 << 24) if r > 180 and g < 90 and bl > 180) > 40]
        check("what is under a square root shows", bool(marked), "no pixel of a radicand on any page")
        split = []
        for i, t in enumerate(texts[:len(pages)]):
            q = t.upper().count("PYSÄHDY JA MIETI")
            a = sum(1 for line in t.split("\n") if line.strip().lstrip("▾▼ ") == "Vastaus")
            if q != a:
                split.append((i + 1, q, a))
        check("every \"Pysähdy ja mieti\" box is on one page with its answer", any("PYSÄHDY JA MIETI" in t.upper() for t in texts) and not split,
              f"(page, boxes, answers): {split}")
        check("the last page of the chapter has text", bool(texts[len(pages) - 1].strip().rstrip("0123456789").strip()))
        check("no web-only link line is printed", not any("Harjoittele lisää" in t for t in texts))
    rows = [l.replace(" ", "") for p in PdfReader(io.BytesIO(lone_pdf)).pages for l in p.extract_text().split("\n")]
    check("a calculation never starts with the quantity alone on its row", any(r.startswith("s=30.1AU") for r in rows) and "=30.1AU" not in rows,
          f"rows: {[r for r in rows if '30.1AU' in r][:6]}")
    check("no formula is cut off by its box", not cut, f"cut: {cut}")
    cards = ["".join(pg.extract_text().split()) for pg in PdfReader(io.BytesIO(cards_pdf)).pages]
    check("a formula card is on one page with the sentence that leads into it and the one that explains it",
          any("impulssiperiaate:" in t and "Impulssi-liikemääräperiaate" in t and "onliikemääränmuutos" in t for t in cards),
          f"pages with the title: {[i + 1 for i, t in enumerate(cards) if 'Impulssi-liikemääräperiaate' in t]}")
    check("a photo's source line is the size of its caption", sizes["credit"] and max(sizes["credit"]) <= max(sizes["caption"]), str(sizes))
    check("a calculation in rows is the size and colour of the other formulas",
          rows_sizes["chain"] and rows_sizes["display"] and min(rows_sizes["chain"]) >= min(rows_sizes["display"]) - .1
          and rows_sizes["colour"] and all(rows_sizes["colour"]), str(rows_sizes))
    bare = []      # a box title as the lowest line of a page: its box went to the next one
    for i, pg in enumerate(pypdfium2.PdfDocument(titles_pdf)):
        text = pg.get_textpage()
        bottoms = sorted(text.get_rect(k)[1] for k in range(text.count_rects()))      # PDF coordinates: the lowest first
        for y in bottoms:
            line = text.get_text_bounded(left=0, bottom=y - 1, right=pg.get_width(), top=y + 8).strip()
            if line and not line.isdigit():
                if line in ("Yleinen virhekäsitys", "Tiivistelmä"):
                    bare.append(i + 1)
                break
    check("no page but the last is left largely empty", len(fills) > 2 and min(fills[:-1]) >= 0.65, str([round(v, 2) for v in fills]))
    check("the running text is in the order of the web page", not order_wrong, str(order_wrong[:4]))
    check("the Pohjatiedot box starts on the opening page, at least two rows of it", prior_rows[0] >= 2, f"(on page 1, all): {prior_rows}")
    check("no page before a chapter's last is under half full", not any(half.values()), str(half))
    check("a concept card's bold term is printed bold", weights and set(weights) == {"700"}, str(weights))
    check("making pictures smaller does not make the text smaller", len(text_sizes) == 1, str(text_sizes))
    check("no box title is left alone at the foot of a page", not bare, f"pages {bare}")
    print(f"test_print_book: {len(errors)} failed" if errors else "test_print_book: ok")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
