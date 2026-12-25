"""Theme paths (scripts/polku.py, work queue 88.6).

  python scripts/test_polku.py [site|preview]

Always: the registry and texts (polku.check), and each path's page made from the built chapter pages in every
language: four cards, unique ids, the check and solution of each, the figure and the transfer question. Where the page
is built (its reviews pass, or a preview): in a browser at 360 and 1280 px no overflow, a right answer is accepted and
saved as done under the task's own id, the model answer opens only after the student's own, and the course page links
to it."""
import contextlib, functools, http.server, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import i18n, inquiry, mathlayout, polku
from courses import ROOT

args = sys.argv[1:]
SITE = ROOT / (args[0] if args else "site")
fails = []


def expect(name, ok, got=""):
    if not ok: fails.append(f"{name}: {got}")


def md(t):
    import markdown
    return markdown.markdown(mathlayout.display_chains(t))


for e in polku.check(): expect("check", False, e)
for lang in polku.LANGS:
    i18n.set_lang(lang); T = i18n.T(lang)
    out = SITE if lang == polku.SOURCE else SITE / lang
    for p in polku.paths():
        tag = f"{lang}/{p['id']}"
        pages = {l: (out / f"{l}.html").read_text() for l in {polku.lesson_of(c) for c in p["cards"]} if (out / f"{l}.html").is_file()}
        body = polku.page_body(p, lang, T, md, lambda t: inquiry.inline(md, t), pages)
        expect(f"{tag}: the page is made from the chapter pages", body is not None, sorted(pages))
        if not body: continue
        ids = re.findall(r'\bid="([^"]+)"', body)
        expect(f"{tag}: unique ids", len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1}))
        for n, cid in enumerate(p["cards"], 1):
            li = polku.cut_li(body, cid) or ""
            expect(f"{tag}: card {cid}", all(x in li for x in ('class="check"', "details class=\"solution\"", f'data-num="{n}"', "polku-src")), li[:200])
            expect(f"{tag}: card {cid} has no chapter number or core tag", "ex-core" not in li)
        expect(f"{tag}: the transfer question with its figure", 'data-fig="pinta-ala/tank"' in body and "show-model" in body)
        expect(f"{tag}: five criteria", body.count('type="checkbox"') >= 5)

built = [(lang, p) for lang in polku.LANGS for p in polku.paths()
         if (SITE / ("" if lang == polku.SOURCE else lang) / polku.page_name(p)).is_file()]
if built:
    from playwright.sync_api import sync_playwright
    from _browser import launch

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}/"
    with sync_playwright() as pw:
        browser = launch(pw)
        for lang, p in built:
            pre = "" if lang == polku.SOURCE else f"{lang}/"
            for width in (360, 1280):
                tag = f"{lang} {width}px"
                context = browser.new_context(viewport={"width": width, "height": 800}, service_workers="block")
                page = context.new_page(); errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(base + pre + polku.page_name(p), wait_until="load")
                expect(f"{tag}: no horizontal scroll", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                cid = "fy4-2-L1-07"
                page.fill(f"#{cid} form.check input", "22,5")
                page.click(f"#{cid} form.check button[type=submit]")
                expect(f"{tag}: a right answer is accepted", page.get_attribute(f"#{cid} form.check output", "data-state") == "ok")
                expect(f"{tag}: done is saved under the task's id", page.evaluate(f"!!(JSON.parse(localStorage.getItem('ruukkilabra:tarkistettu')||'{{}}')['{cid}']||{{}}).done"))
                expect(f"{tag}: the model answer waits for the student's own", page.get_attribute("#siirto .show-model", "aria-disabled") == "true")
                page.fill("#siirto textarea", "x")
                page.click("#siirto .show-model")
                expect(f"{tag}: the model answer opens", page.is_visible("#siirto .model"))
                expect(f"{tag}: no horizontal scroll with the model open", page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                expect(f"{tag}: no page errors", not errors, errors)
                context.close()
            course = SITE / pre / f"{p['course']}.html"
            expect(f"{lang}: the course page links to the path", f'href="{polku.page_name(p)}"' in course.read_text())
        browser.close()
    server.shutdown()

print("\n".join(fails) if fails else f"polku: ok ({len(built)} built page(s) in a browser)")
sys.exit(1 if fails else 0)
