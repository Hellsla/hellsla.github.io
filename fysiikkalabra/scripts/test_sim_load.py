"""Later loading of the simulation (work queue 117.6, UX-14; templates/sim-load.js). Usage: python scripts/test_sim_load.py
The page's sim section asks for p5.min.js, sim-embed.js and the sketch only when the simulation is near the screen, when the
address says ?demo, or once the page has finished loading; the enlarge button, window.flSimLoaded and the offline warm-up
still work. The files are served from memory: templates/ plus a tiny sketch; a slow picture holds the load event back."""
import pathlib, sys, threading, time, http.server
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import simload

TPL = simload.ROOT / "templates"
failures = []


def expect(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(detail)[:600]}"))
    if not cond: failures.append(name)


SKETCH = "new p5((p) => { p.setup = () => { p.createCanvas(600, 400); window.simState = { ok: 1 }; }; }, 'sim-root');"
SIM_FILES = ["vendor/p5.min.js", "sim-embed.js", "sketch.js"]
TAG = simload.tag(SIM_FILES)
STRINGS = '<script type="application/json" id="fl-strings">{"js":{}}</script>'


def page(gap):
    return (f'<!doctype html><meta charset="utf-8"><body>{STRINGS}<div style="height:{gap}px"></div><section id="sim"><div id="sim-root"></div>{TAG}</section>'
            '<div style="height:3000px"></div><img src="slow.png" alt=""></body>')


release = threading.Event(); asked = []


class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        path = self.path.split("?")[0].lstrip("/"); asked.append(path)
        if path == "slow.png": release.wait(20); body, kind = b"", "image/png"
        elif path == "far.html": body, kind = page(20000).encode(), "text/html"
        elif path == "near.html": body, kind = page(100).encode(), "text/html"
        elif path == "sketch.js": body, kind = SKETCH.encode(), "text/javascript"
        elif (TPL / path).is_file(): body, kind = (TPL / path).read_bytes(), "text/javascript"
        else: return self.send_error(404)
        self.send_response(200); self.send_header("Content-Type", kind); self.send_header("Cache-Control", "no-store"); self.send_header("Content-Length", str(len(body))); self.end_headers()
        try: self.wfile.write(body)
        except OSError: pass


expect("the page gets the code without the file's header comment (no other script's name in the page)", "/*" not in TAG and "inquiry.js" not in TAG, TAG[:200])
moved = simload.rebase(simload.tag(SIM_FILES), "../")
expect("a page of another language (site/<lang>/) asks for the files one folder up", 'data-sim="../vendor/p5.min.js ../sim-embed.js ../sketch.js"' in moved, moved[:120])
expect("a Finnish page is left as it is", simload.rebase(simload.tag(SIM_FILES), "") == simload.tag(SIM_FILES))
from playwright.sync_api import sync_playwright
from _browser import launch
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}/"
SIM = ["vendor/p5.min.js", "sim-embed.js", "sketch.js"]
got = lambda: [a for a in asked if a in SIM]
with sync_playwright() as pw:
    b = launch(pw)

    def open_(path):
        release.clear(); asked.clear()
        p = b.new_page(viewport={"width": 390, "height": 844}); errors = []; p.on("pageerror", lambda e: errors.append(str(e)))
        p.goto(URL + path, wait_until="domcontentloaded"); p.wait_for_timeout(700)
        return p, errors

    p, errors = open_("far.html")
    expect("far down the page, nothing of the simulation is asked for before the page has loaded", got() == [], got())
    release.set(); p.wait_for_function("window.simState", timeout=10000)
    expect("once the page has loaded the files come", sorted(got()) == sorted(SIM), got())
    expect("flSimLoaded resolves", p.evaluate("Promise.race([window.flSimLoaded.then(() => true), new Promise(r => setTimeout(() => r(false), 3000))])"))
    expect("the enlarge button is there although DOMContentLoaded is long gone", p.locator("#sim > .sim-expand").count() == 1)
    expect("no errors", not errors, errors); p.close()

    p, errors = open_("far.html")
    p.evaluate("document.getElementById('sim').scrollIntoView()"); p.wait_for_timeout(1500)
    expect("scrolling near loads it even while the page is still loading", sorted(got()) == sorted(SIM), got())
    release.set(); p.wait_for_function("window.simState", timeout=10000); expect("no errors", not errors, errors); p.close()

    p, errors = open_("near.html")
    expect("a simulation near the top loads at once", sorted(got()) == sorted(SIM), got())
    release.set(); p.wait_for_function("window.simState", timeout=10000)
    expect("its enlarge button is added once", p.locator("#sim > .sim-expand").count() == 1); p.close()

    p, errors = open_("far.html?demo=1")
    expect("?demo loads at once", sorted(got()) == sorted(SIM), got())
    release.set(); p.wait_for_function("window.simState", timeout=10000)
    expect("?demo opens the enlarged card", p.evaluate("document.getElementById('sim').classList.contains('sim-expanded')")); p.close()
    release.set(); b.close()
srv.shutdown()
print(f"\n{'FAILED: ' + ', '.join(failures) if failures else 'all later-loading tests passed'}")
sys.exit(1 if failures else 0)
