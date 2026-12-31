#!/usr/bin/env python3
"""Which formulas of a page are cut off? A glyph's ink can reach past its box (the tail of an italic p, the arrow of I), so
the boxes of the DOM do not tell: every formula is pictured as it is and with nothing around it clipping, and compared."""
import io

from PIL import Image, ImageChops

MARK = r"""() => { let n = 0; const out = [];
  for (const el of document.querySelectorAll('main .katex')) {
    if (!el.checkVisibility() || el.closest('.st-flip') || el.getBoundingClientRect().height < 2) continue;
    el.setAttribute('data-clip', n); const r = el.querySelector('.katex-html').getBoundingClientRect();
    out.push({n: n++, x: r.left + scrollX, y: r.top + scrollY, w: r.width, h: r.height, text: (el.querySelector('annotation') || el).textContent.slice(0, 60)});
  }
  return out; }"""

# nothing from the formula up to <main> clips; KaTeX's own inner clips (a root's tail) stay
OPEN = """(n) => { let e = document.querySelector(`[data-clip="${n}"]`);
  for (; e && e.tagName !== 'MAIN'; e = e.parentElement)
    if (getComputedStyle(e).overflow !== 'visible') { e.dataset.was = e.getAttribute('style') || ''; e.style.setProperty('overflow', 'visible', 'important'); } }"""
CLOSE = "() => { for (const e of document.querySelectorAll('[data-was]')) { e.setAttribute('style', e.dataset.was); delete e.dataset.was; } }"
CLIPPED = """(n) => { let e = document.querySelector(`[data-clip="${n}"]`);
  for (; e && e.tagName !== 'MAIN'; e = e.parentElement) if (getComputedStyle(e).overflow !== 'visible') return true;
  return false; }"""


def clipped(page):
    """The LaTeX of every formula of the page that loses ink to a clipping box."""
    bad = []
    for f in page.evaluate(MARK):
        if not page.evaluate(CLIPPED, f["n"]):
            continue
        box = {"x": max(f["x"] - 8, 0), "y": max(f["y"] - 8, 0), "width": f["w"] + 16, "height": f["h"] + 16}
        shot = lambda: Image.open(io.BytesIO(page.screenshot(clip=box, full_page=True, animations="disabled"))).convert("L")
        before = shot()
        page.evaluate(OPEN, f["n"])
        after = shot()
        page.evaluate(CLOSE)
        lost = sum(ImageChops.difference(before, after).point(lambda v: 255 if v > 96 else 0).histogram()[255:])
        if lost > 3:
            bad.append(f["text"])
    return bad
