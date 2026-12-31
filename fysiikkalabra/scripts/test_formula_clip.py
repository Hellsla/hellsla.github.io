#!/usr/bin/env python3
"""A formula's glyphs are never cut by the box that holds it (`.katex-display`, `.kc-formula`), except at the right edge of
a box that scrolls sideways. Measured by the pixels: the box is pictured as it is and with `overflow: visible`; anything
that appears above, below or left of it was cut off.

  python scripts/test_formula_clip.py [site]          the pages in PAGES (CI)
  python scripts/test_formula_clip.py [site] --all    every page of the site (each distinct formula once per width); a box with 6 px of
                                                      padding above, below and left is skipped there: glyphs reach 1.5 px out at most
  ... --all --shard 2/4                               a quarter of the pages, to run several at once
"""
import functools, http.server, io, pathlib, sys, threading
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

PAGES = ["fy4-9.html", "kaavat.html", "fy1-6.html"]
BOXES = ".katex-display, .kc-formula"
M = 14   # how far outside the box ink is looked for, px
OPEN = """() => { document.querySelectorAll('details').forEach((d) => { d.open = true; }); if (window.flOpenTasks) window.flOpenTasks();
  document.querySelectorAll('main [hidden]').forEach((e) => { if (!e.closest('#sim-root')) e.hidden = false; }); if (window.flFitMath) window.flFitMath();
  const s = document.createElement('style'); s.textContent = '*{animation:none!important;transition:none!important;caret-color:transparent!important}.toc,.topbar,header{position:static!important}'; document.head.append(s); }"""
# every font and picture in, then two frames: a font or a lazy picture that arrives between two pictures of a box moves or
# redraws it and reads as a cut glyph (a false alarm on a loaded machine)
SETTLE = """async () => { await Promise.all([...document.fonts].map((f) => f.load().catch(() => {})));
  await Promise.all([...document.images].map((i) => { i.loading = 'eager'; return i.decode().catch(() => {}); }));
  await document.fonts.ready; await new Promise((ok) => requestAnimationFrame(() => requestAnimationFrame(ok))); }"""
LIST = """([sel, roomy]) => [...document.querySelectorAll(sel)].map((e, i) => { const s = getComputedStyle(e), r = e.getBoundingClientRect(), a = e.querySelector('annotation');
  if (roomy && Math.min(parseFloat(s.paddingTop), parseFloat(s.paddingBottom), parseFloat(s.paddingLeft)) >= 6) return null;
  if (s.overflowY === 'visible' || !r.width || !r.height || !e.checkVisibility() || e.closest('#sim-root')) return null;
  return [i, [a ? a.textContent : e.textContent, s.fontSize, s.padding, e.parentElement.className, e.className].join('|'), a ? a.textContent.slice(0, 60) : '']; }).filter(Boolean)"""


def measure(page, i):
    """(top, bottom, left) px of ink cut off the i-th box, (0, 0, 0) when whole."""
    box = page.locator(BOXES).nth(i)
    box.evaluate("(e) => e.scrollIntoView({block: 'center'})")
    where = lambda: box.evaluate("(e) => { const r = e.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom, e.scrollWidth > e.clientWidth + 1, innerWidth, innerHeight]; }")
    for attempt in range(20):   # until the box holds still: the same place and the same picture before and after
        page.evaluate(SETTLE)
        l, t, r, bt, scrolls, vw, vh = here = where()
        clip = {"x": max(0, l - M), "y": max(0, t - M), "width": min(vw, r + (0 if scrolls else M)) - max(0, l - M), "height": min(vh, bt + M) - max(0, t - M)}
        if clip["width"] <= 1 or clip["height"] <= 1: return (0, 0, 0)
        shot = lambda: Image.open(io.BytesIO(page.screenshot(clip=clip))).convert("RGB")
        a = shot()
        box.evaluate("(e) => e.style.setProperty('overflow', 'visible', 'important')")
        v = shot()
        box.evaluate("(e) => e.style.removeProperty('overflow')")
        if where() == here and not ImageChops.difference(a, shot()).getbbox(): break
        page.wait_for_timeout(250)
    else:
        raise RuntimeError(f"{page.url}: the {i}. formula box never holds still")
    d = ImageChops.difference(a, v).convert("L").point(lambda p: 255 if p > 40 else 0).getbbox()
    if not d: return (0, 0, 0)
    x0, y0, x1, y1 = d[0] / 2 + clip["x"], d[1] / 2 + clip["y"], d[2] / 2 + clip["x"], d[3] / 2 + clip["y"]
    return (max(0.5, t - y0) if y0 < t + 1 else 0, max(0.5, y1 - bt) if y1 > bt - 1 else 0, max(0.5, l - x0) if x0 < l + 1 else 0) if (y0 < t + 1 or y1 > bt - 1 or x0 < l + 1) else (0, 0, 0)


def main():
    argv, shard, of = sys.argv[1:], 1, 1
    if "--shard" in argv:
        k = argv.index("--shard"); shard, of = map(int, argv[k + 1].split("/")); argv = argv[:k] + argv[k + 2:]
    args = [a for a in argv if a != "--all"]
    site = pathlib.Path(args[0] if args else "site").resolve()
    pages = sorted(str(p.relative_to(site)) for p in site.rglob("*.html")) if "--all" in sys.argv else [d + p for d in ("", "en/", "fi-easy/") for p in PAGES]
    pages = pages[shard - 1::of]
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(site)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base, bad, count = f"http://127.0.0.1:{srv.server_port}/", [], 0
    with sync_playwright() as pw:
        exe = pathlib.Path("/opt/pw-browsers/chromium")
        browser = pw.chromium.launch(**({"executable_path": str(exe)} if exe.is_file() else {}))
        for width in (390, 1280):
            page, seen = browser.new_page(viewport={"width": width, "height": 900}, device_scale_factor=2, service_workers="block"), set()
            for n, name in enumerate(pages):
                if n % 50 == 0: print(f"  {width} px: page {n}/{len(pages)}, {count} measured, {len(bad)} cut", flush=True)
                if not (site / name).is_file() or "katex" not in (site / name).read_text(encoding="utf-8"): continue
                page.goto(base + name); page.wait_for_load_state("load")
                page.evaluate(OPEN); page.evaluate(SETTLE); page.wait_for_timeout(150)
                for i, key, tex in page.evaluate(LIST, [BOXES, "--all" in sys.argv]):
                    if key in seen: continue
                    seen.add(key)
                    cut = measure(page, i); count += 1
                    if any(cut): bad.append((width, name, cut, tex)); print(f"  cut {width} px {name} {cut}: {tex}", flush=True)
            page.close()
        browser.close()
    for width, name, cut, tex in bad[:60]:
        print(f"FAIL {width} px {name}: cut top {cut[0]}, bottom {cut[1]}, left {cut[2]} px: {tex}")
    print(f"test_formula_clip: {count} formulas measured, {len(bad)} cut; most top {max((b[2][0] for b in bad), default=0)}, bottom {max((b[2][1] for b in bad), default=0)}, left {max((b[2][2] for b in bad), default=0)} px")
    return 1 if bad or not count else 0


if __name__ == "__main__":
    sys.exit(main())
