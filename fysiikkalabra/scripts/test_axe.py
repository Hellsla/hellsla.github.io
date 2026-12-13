"""Accessibility check with axe-core (work queue 76.5-G, step 6): the FY9 coach page in its views, the course page and one task bank page are run through axe
(WCAG 2.0/2.1 A and AA and the best-practice rules) in a phone-width window. Any violation fails, except the known ones listed in KNOWN with their reason.
Usage: python scripts/test_axe.py [site|preview]   (default: site, else preview)
axe-core comes with the package axe-playwright-python (requirements-ci.txt); the check makes no request outside the page's own server."""
import functools, http.server, json, pathlib, re, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright
from axe_playwright_python.sync_playwright import Axe

args = sys.argv[1:]
SITE = ROOT / (args[0] if args and (ROOT / args[0]).is_dir() else ("site" if (ROOT / "site" / "FY9-valmentaja.html").is_file() else "preview"))
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "best-practice"]
# (rule, page, reason): violations that are known and are not this check's to fix
KNOWN = [
    ("label-content-name-mismatch", None, "the site header's logo link (.brand): its label differs from its visible text; the shared header, outside the coach (reported in 76.5-G)"),
    ("label", "pankki", "a bank task's answer option that holds only a formula: KaTeX's MathML may give a screen reader the name axe cannot see; not changed before a person has tried it with a screen reader (76.5-G, item 5)"),
]
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"
html = (SITE / "FY9-valmentaja.html").read_text(encoding="utf-8")
index = json.loads(re.search(r'<script type="application/json" id="fy9-index">(.*?)</script>', html, re.S).group(1))
auto = [t for t in index["tasks"] if t["check"] == "auto" and t["kind"] in ("choice", "numeric")]
LOG = json.dumps({"v": 1, "log": [[f"2026-12-1{k % 4}T10:0{k % 9}Z", t["id"], "a", "ok" if k % 3 else "no", 1, 0, None, "p"] for k, t in enumerate(auto[::9])]})
PLAN = json.dumps({"v": 1, "start": "2026-12-14", "days": 14, "exam": None, "per": 5, "min": 40, "at": "2026-12-14T08:00Z"})
bank = next((p.name for p in sorted(SITE.glob("fy9-*-pankki.html"))), None)
PAGES = [("harjoittele", "FY9-valmentaja.html#harjoittele", None), ("osaaminen", "FY9-valmentaja.html#osaaminen", "know"), ("lukusuunnitelma", "FY9-valmentaja.html#lukusuunnitelma", None),
         ("asetukset", "FY9-valmentaja.html#asetukset", None), ("kurssisivu", "FY9.html", None)] + ([("pankki", bank, None)] if bank else [])
with sync_playwright() as pw:
    b = launch(pw)
    for name, url, setup in PAGES:
        for seeded in (False, True):
            c = b.new_context(viewport={"width": 390, "height": 844}, timezone_id="Europe/Helsinki")
            if seeded: c.add_init_script(f"try {{ localStorage.setItem('ruukkilabra:fy9-valmentaja', {json.dumps(LOG)}); localStorage.setItem('ruukkilabra:fy9-polku', {json.dumps(PLAN)}); }} catch (e) {{}}")
            p = c.new_page(); p.goto(BASE + url); p.wait_for_timeout(500)
            if setup == "know": p.evaluate("() => { for (const e of document.querySelectorAll('#coach-p-know details.coach-view')) if (!e.hidden) e.open = true; }")
            found = Axe().run(p, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
            bad = [v for v in found if not any(v["id"] == r and (pg is None or pg == name) for r, pg, _ in KNOWN)]
            expect(f"{name}{' (with data)' if seeded else ''}: no axe violations ({len(found) - len(bad)} known ones left out)", not bad,
                   "; ".join(f'{v["id"]} ({v["impact"]}, {len(v["nodes"])}): {v["nodes"][0]["target"][:1]}' for v in bad))
            c.close()
    b.close()
for r, pg, why in KNOWN: print(f"note  known: {r} on {pg or 'every page'}: {why}")
print("FAILED" if fails else "all ok")
sys.exit(1 if fails else 0)
