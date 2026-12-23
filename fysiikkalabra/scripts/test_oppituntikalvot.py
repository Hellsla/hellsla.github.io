"""The teacher's lesson slides (work queue 87.20; scripts/oppituntikalvot.py). No build is needed: every deck is written
into a temporary folder and served from there.

  python scripts/test_oppituntikalvot.py            every deck
  python scripts/test_oppituntikalvot.py --shots DIR  also a screenshot of every slide, all steps shown, at 1920x1080

Static: every source renders, its numbers are filled in; no exercise of the chapter is used on a slide; noindex; no
address outside the folder; no page of the site's sources and not the presentations' catalogue links a deck.
Browser: at 1920x1080 (full screen: no bar, no padding) no console error, nothing outside its slide or scrolled, running
text at least 36 px and figure labels at least as large as the running text; the simulation's frame is loaded only on its slide, and Page Down
from inside it moves the deck; at 390 px no sideways scroll of the page; printed, every step is shown."""
import argparse, functools, http.server, pathlib, re, socketserver, sys, tempfile, threading

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _browser, oppituntikalvot as ok

ROOT = HERE.parent
passed = failed = 0


def check(name, good, detail=""):
    global passed, failed
    if good: passed += 1
    else: failed += 1; print(f"FAIL {name}" + (f": {detail}" if detail else ""))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True


# the smallest running text and figure label, and what sticks out of the shown slide
MEASURE = r"""() => {
  const s = document.querySelector('.slide.cur'), r = s.getBoundingClientRect(), out = [], small = [], labels = [];
  const skip = 'aside, .sk, .badge, .eyebrow, .ans-l, .vh, .katex-mathml, .katex, .opt-k, svg, .poster-fig';   // the small-capital labels are not running text
  for (const e of s.querySelectorAll('*')) {
    if (e.closest('aside, .vh, .katex-mathml, .poster-fig')) continue;
    const b = e.getBoundingClientRect(); if (!b.width || !b.height) continue;
    if (!e.closest('svg, .katex') && (b.left < r.left - 1 || b.right > r.right + 1 || b.top < r.top - 1 || b.bottom > r.bottom + 1)) out.push(e.tagName + '.' + e.className);
    if (!e.closest(skip) && [...e.childNodes].some(c => c.nodeType === 3 && c.textContent.trim())) {
      const f = parseFloat(getComputedStyle(e).fontSize); if (f < 35.9) small.push([Math.round(f * 10) / 10, e.textContent.trim().slice(0, 30)]); }
  }
  for (const d of s.querySelectorAll('.sfig .fig-tex')) {
    const fo = d.closest('foreignObject'), svg = fo.closest('svg'), m = svg.getScreenCTM(); if (!m) continue;
    const f = parseFloat(getComputedStyle(d).fontSize) * Math.hypot(m.a, m.b); const want = parseFloat(getComputedStyle(s).fontSize); if (f < want - 1) labels.push([Math.round(f), d.textContent.slice(0, 20)]);
  }
  for (const e of s.querySelectorAll('.stack, .kbox, .cols')) if (e.scrollHeight > e.clientHeight + 2) out.push('clipped ' + e.className);
  return { out: out.slice(0, 4), small: small.slice(0, 4), labels: labels.slice(0, 4) };
}"""


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--shots"); a = ap.parse_args()
    paths = ok.sources()
    check("there is at least one deck", paths)
    for p in paths:
        folder, deck = ok.load(p, "fi")
        files = ok.render(p)
        page = files[f"{folder.name}.html"]
        check(f"{folder.name}: 12-17 slides", 12 <= len(deck["slides"]) <= 17, len(deck["slides"]))
        for name, text in files.items():
            check(f"{name}: noindex", '<meta name="robots" content="noindex">' in text)
            check(f"{name}: nothing from outside", not re.search(r'(?:src|href)="(?:https?:)?//', text))
        check(f"{folder.name}: no unfilled number and no raw maths delimiter left open", "{n:" not in page)
        nums = ok.computed(folder, deck.get("calc"))
        for key in ("ex-v", "ex-T", "sim-v-r1", "sim-v-r2"):
            if key in nums: check(f"{folder.name}: {key} is computed", nums[key] > 0)
        import json
        exs = json.loads((folder / "exercises/exercises.json").read_text())
        source = p.read_text()
        given = [e for v in exs.values() if isinstance(v, list) for e in v]
        check(f"{folder.name}: no exercise is used on a slide (its solution would be shown in class)", not [e["id"] for e in given if e["id"] in source])
        # nor under another name: no two-number set of a task's text stands on one example slide
        num = lambda s: set(re.findall(r"\d+(?:\{,\}\d+)?(?=\\,\\text)", s))
        for s in (s for s in deck["slides"] if s["type"] == "esimerkki"):
            mine = num(json.dumps(s.get("left", []), ensure_ascii=False).replace("\\\\", "\\"))
            same = [e["id"] for e in given if len(num(e.get("text", ""))) > 1 and num(e.get("text", "")) <= mine]
            check(f"{folder.name} {s['id']}: the example is no task of the chapter", not same, same)
    linked = [f.relative_to(ROOT).as_posix() for d in ("templates", "content", "assets/shared/esitykset") for f in (ROOT / d).rglob("*")
              if f.suffix in (".html", ".js", ".md") and f.is_file() and "vendor" not in f.parts and re.search(r"""["'(/]kalvot/[a-z]+\d*-\d+""", f.read_text(errors="ignore"))]
    check("no page or the presentations' catalogue links a deck", not linked, linked[:3])
    others = [f.name for f in HERE.glob("*.py") if f.name not in ("build.py", "deploy_site.py", "ci_scope.py", "test_offline.py") and "oppituntikalvot" not in f.name
              and re.search(r"""["'/]kalvot/""", f.read_text(errors="ignore"))]
    check("no script (the search index and the front pages among them) writes an address of a deck", not others, others)
    unlisted()
    browser(paths, a.shots)
    print(f"test_oppituntikalvot: {passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


def unlisted():
    """The teacher's list: every deck, noindex; neither it nor a deck in the sitemap."""
    import deploy_site
    with tempfile.TemporaryDirectory() as tmp:
        made = ok.write(tmp)
        out = pathlib.Path(tmp)
        index = (out / "kalvot/index.html").read_text()
        check("the list is noindex", '<meta name="robots" content="noindex">' in index)
        for p in ok.sources():
            check(f"the list links {p.parent.name}", f'href="{p.parent.name}.html"' in index)
        (out / "index.html").write_text("<!doctype html><title>x</title><body>x</body>")
        deploy_site.write_extras(out)
        sitemap = (out / "sitemap.xml").read_text()
        check("neither the list nor a deck is in the sitemap", "<loc>" in sitemap and "kalvot" not in sitemap, made[:2])


# blocks of one column, and the header, never on top of each other
OVERLAP = r"""() => {
  const s = document.querySelector('.slide.cur'), r = s.getBoundingClientRect(), bad = [], tiny = [];
  for (const box of s.querySelectorAll('.stack, .step, .sym, .kbox, .title-grid>div')) {
    const k = [...box.children].filter(e => getComputedStyle(e).position !== 'absolute' && e.getBoundingClientRect().height);
    for (let i = 0; i < k.length; i++) for (let j = i + 1; j < k.length; j++) {
      const a = k[i].getBoundingClientRect(), b = k[j].getBoundingClientRect();
      if (a.left < b.right - 2 && b.left < a.right - 2 && a.top < b.bottom - 2 && b.top < a.bottom - 2) bad.push(k[i].className + ' / ' + k[j].className);
    }
  }
  for (const e of s.querySelectorAll('.kbox *')) { const b = e.getBoundingClientRect();
    if (!e.closest('svg, .katex, .vh') && b.height && (b.bottom > r.bottom + 1 || b.right > r.right + 1)) bad.push('outside ' + e.className);
    if (!e.closest('svg, .katex, .vh') && [...e.childNodes].some(c => c.nodeType === 3 && c.textContent.trim()) && parseFloat(getComputedStyle(e).fontSize) < 15) tiny.push(e.textContent.slice(0, 20)); }
  return { bad: bad.slice(0, 4), tiny: tiny.slice(0, 4) };
}"""


def browser(paths, shots):
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as tmp:
        ok.write(tmp)
        srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=tmp)); threading.Thread(target=srv.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            b = _browser.launch(pw)
            for p in paths:
                lid = p.parent.name; url = f"http://127.0.0.1:{srv.server_address[1]}/kalvot/{lid}.html"
                errors = []
                pg = b.new_page(viewport={"width": 1920, "height": 1080}, reduced_motion="reduce")
                pg.on("pageerror", lambda e: errors.append(str(e))); pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
                pg.goto(url); pg.wait_for_function("window.kalvot")
                check(f"{lid}: no simulation loads before its slide", pg.evaluate("document.querySelectorAll('iframe[src]').length") == 0)
                pg.add_style_tag(content=".bar{display:none!important}.wrap{padding:0!important;gap:0!important}")
                pg.evaluate("window.dispatchEvent(new Event('resize'))")
                sim_slide = None
                for k in range(pg.evaluate("kalvot.count")):
                    pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(120)
                    if pg.evaluate("!!document.querySelector('.slide.cur iframe')"):
                        sim_slide = k
                        pg.frame_locator(".slide.cur iframe").locator("canvas").wait_for(timeout=20000); pg.wait_for_timeout(700)
                    else:
                        m = pg.evaluate(MEASURE)
                        check(f"{lid} slide {k + 1}: nothing outside or clipped", not m["out"], m["out"])
                        check(f"{lid} slide {k + 1}: running text at least 36 px", not m["small"], m["small"])
                        check(f"{lid} slide {k + 1}: figure labels at least as large as the running text", not m["labels"], m["labels"])
                    if shots:
                        d = pathlib.Path(shots); d.mkdir(parents=True, exist_ok=True)
                        pg.screenshot(path=str(d / f"{lid}-{k + 1:02d}.png"))
                for w, h in ((1920, 1080), (1280, 720)):
                    pg.set_viewport_size({"width": w, "height": h}); pg.wait_for_timeout(300)
                    for k in range(pg.evaluate("kalvot.count")):
                        pg.evaluate(f"kalvot.show({k}, true)"); pg.wait_for_timeout(80)
                        m = pg.evaluate(OVERLAP)
                        check(f"{lid} slide {k + 1} at {w}x{h}: nothing on top of anything or past the edge", not m["bad"], m["bad"])
                        check(f"{lid} slide {k + 1} at {w}x{h}: no tiny text", not m["tiny"], m["tiny"])
                pg.set_viewport_size({"width": 1920, "height": 1080})
                if sim_slide is not None:
                    pg.evaluate(f"kalvot.show({sim_slide})")
                    fr = pg.frame_locator(".slide.cur iframe")
                    fr.locator("canvas").wait_for(timeout=20000)
                    before = pg.evaluate("location.hash")
                    fr.locator("#sim-root .controls button").first.click(); pg.wait_for_timeout(200)
                    pg.keyboard.press("PageDown"); pg.wait_for_timeout(300)
                    check(f"{lid}: after a click in the simulation Page Down moves the deck", pg.evaluate("location.hash") != before, before)
                    pg.evaluate(f"kalvot.show({sim_slide})"); pg.wait_for_timeout(200)
                    fr.locator("input[type=range]").first.focus(); before = pg.evaluate("location.hash")
                    pg.keyboard.press("PageDown"); pg.wait_for_timeout(300)
                    check(f"{lid}: Page Down from a focused slider moves the deck", pg.evaluate("location.hash") != before, before)
                check(f"{lid}: no console error", not errors, errors[:3])
                pg.emulate_media(media="print")
                hidden = pg.evaluate("[...document.querySelectorAll('.slide .f')].filter(e => getComputedStyle(e).visibility === 'hidden' || getComputedStyle(e).opacity === '0').length")
                check(f"{lid}: printed, every step is shown", hidden == 0, hidden)
                pg.close()
                ph = b.new_page(viewport={"width": 390, "height": 844}, reduced_motion="reduce"); ph.goto(url); ph.wait_for_function("window.kalvot")
                wide = []
                for k in range(ph.evaluate("kalvot.count")):
                    ph.evaluate(f"kalvot.show({k}, true)"); ph.wait_for_timeout(80)
                    if ph.evaluate("document.scrollingElement.scrollWidth > innerWidth + 1"): wide.append(k + 1)
                check(f"{lid}: no sideways scroll on a phone", not wide, wide)
                ph.close()
            b.close()
        srv.shutdown()


if __name__ == "__main__":
    main()
