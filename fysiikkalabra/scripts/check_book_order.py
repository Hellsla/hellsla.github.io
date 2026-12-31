#!/usr/bin/env python3
"""The running text of a booklet chapter is in the order of its web page (2026-12-31): paragraphs, list items, headings and
formula cards never change places; only a picture with its caption may move (print_book.fit_pages).

Usage: python scripts/check_book_order.py FY4 [fi|en ...]    (needs a built site/)"""
import re, sys

import pypdfium2
from playwright.sync_api import sync_playwright

import print_book as pb
from _browser import launch

# the start of each block of text in the web page's order, from a run of plain words (no formula, picture, caption or answer)
KEYS = r"""() => { const out = [], skip = '.katex, svg, figure, figcaption, summary, button.lue, .stop-think-a';
  // a sentence the page says twice cannot tell where it is: only text that is there once is compared
  const all = document.querySelector('main').textContent.replace(/[^\p{L}]/gu, '').toLowerCase();
  for (const e of document.querySelectorAll('main h1, main h2, main h3, main h4, main p, main li, main .kaava-nimi, main dt')) {
    const walk = document.createTreeWalker(e, NodeFilter.SHOW_TEXT);
    if (!e.checkVisibility()) continue;
    for (let n = walk.nextNode(); n; n = walk.nextNode()) {
      const t = n.data.replace(/[^\p{L}]/gu, '');
      if (t.length >= 18 && !n.parentElement.closest(skip)) { const k = t.slice(0, 30).toLowerCase(); if (all.split(k).length === 2) out.push(k); break; } } }
  return out; }"""


def letters(pdf):
    """The letters of the book in the order the eye reads them: page by page, line by line from the top. Not the order they are
    drawn in (Chromium draws some headings after the text under them)."""
    return "".join(letters_page(page) for page in pypdfium2.PdfDocument(pdf))


def letters_page(page):
    text = page.get_textpage()
    chars = []
    for i in range(text.count_chars()):
        c = text.get_text_range(i, 1)
        if c.isalpha():
            left, bottom, _, _ = text.get_charbox(i, loose=True)
            chars.append((bottom, left, c))
    line, lines = None, []
    for bottom, left, c in sorted(chars, key=lambda x: -x[0]):
        if line is None or line - bottom > 4:   # points: the next line of 9 pt text is about 12 lower
            line = bottom
            lines.append([])
        lines[-1].append((left, c))
    return "".join(c for ln in lines for _, c in sorted(ln)).lower()


def out_of_order(keys, text):
    """The keys that are printed, but only before a block that precedes them on the web page."""
    pos, bad = 0, []
    for k in keys:
        at = text.find(k, pos)
        if at >= 0:
            pos = at
        elif k in text:
            bad.append(k)
    return bad


def chapter(page, f, lang):
    """(keys, out-of-order keys) of one chapter, as print_book prints it."""
    _, pdf = pb.render_chapter(page, f, pb.page_url(lang, f.name), pb.TEXT[lang]["qr"])
    page.goto(f.as_uri(), wait_until="load")
    page.add_style_tag(content=pb.BOOK_CSS)   # only what the booklet prints is compared
    page.emulate_media(media="print")
    page.evaluate("() => document.querySelectorAll('details').forEach((d) => { d.open = true; })")
    page.evaluate("() => document.querySelectorAll('.worked .step').forEach((e) => { e.hidden = false; })")
    keys = page.evaluate(KEYS)
    return keys, out_of_order(keys, letters(pdf))


def main():
    course, langs, bad = sys.argv[1].upper(), sys.argv[2:] or ["fi", "en"], 0
    with sync_playwright() as pw:
        b = launch(pw, args=["--allow-file-access-from-files"])
        page = b.new_page()
        page.expose_function("bookWhiten", pb._whiten_url)
        for lang in langs:
            for cid, f in pb.chapters(course, lang)[0]:
                keys, wrong = chapter(page, f, lang)
                print(f"{'FAIL' if wrong else 'ok  '} {lang}/{cid}: {len(keys)} blocks" + (f", out of order: {wrong[:4]}" if wrong else ""), flush=True)
                bad += bool(wrong)
        b.close()
    print(f"check_book_order: {bad} chapters out of order")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
