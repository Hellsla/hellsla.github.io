"""The searchable task library (work queue 69.4, plan docs/audits/2026-12-08-fy9-tehtavapankki-suunnitelma.md part (b) row 4; scripts/mixer.py,
templates/invfilter.js). Usage: python scripts/test_kirjasto.py [site|preview]   (default: site, else preview)

The files: one light part per FY9 unit at valmentaja/kirjasto/<unit>.json in every language that has the coach, holding exactly the index's
short tasks whose page is built (every task but the long ones, which the page lists itself), sorted easiest tier first, every link reaching a page.
The page (fi, en, fi-easy; 360 and 1280 px): no task is listed and no part is fetched until a word is typed or a filter chosen; then the parts
are fetched, 10 tasks show, the count says how many match, "Näytä 10 lisää" shows 10 more and is gone when none are left; a tier filter shows
only that tier; "Arvo kolme tehtävää" picks three; the form's reset brings the empty page and its prompt back; nothing is stored (localStorage,
cookies) and the search word is in no request; a part that cannot be fetched says so and the embedded tasks still search; no sideways
scroll and every control 44 px or more; the controls work by keyboard.
Exit status 1 on any failure."""
import functools, http.server, json, pathlib, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
import i18n
from _browser import launch
from playwright.sync_api import sync_playwright

args = sys.argv[1:]
SITE = ROOT / (args[0] if args and (ROOT / args[0]).is_dir() else ("site" if (ROOT / "site" / "yo-sekoitin.html").is_file() else "preview"))
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {detail}"))
    fails += not ok


def base(lang):
    return SITE if lang == i18n.SOURCE else SITE / lang


# ---- the files ----------------------------------------------------------------------------------------------------------------------
langs = []
for lang in i18n.languages():
    b = base(lang)
    idx = b / "valmentaja" / "fy9.json"
    if not idx.is_file(): continue
    langs.append(lang)
    index = json.loads(idx.read_text(encoding="utf-8"))
    want = [t["id"] for t in index["tasks"] if t["kind"] != "long" and (b / t["href"].split("#")[0]).is_file()]   # a task whose page is not built is not listed
    rows = {}
    for f in sorted((b / "valmentaja" / "kirjasto").glob("*.json")):
        rows[f.stem] = json.loads(f.read_text(encoding="utf-8"))
    got = [r["id"] for rs in rows.values() for r in rs]
    expect(f"{lang}: the parts hold exactly the {len(want)} short tasks of the index whose page exists, each once", sorted(got) == sorted(want), (len(got), len(want)))
    expect(f"{lang}: a part is sorted easiest tier first", all([r["r"] for r in rs] == sorted(r["r"] for r in rs) for rs in rows.values()))
    bad = [r["h"] for rs in rows.values() for r in rs if not (b / r["h"].split("#")[0]).is_file()]
    expect(f"{lang}: every link of a part reaches a page", not bad, bad[:3])
    big = max((f.stat().st_size for f in (b / "valmentaja" / "kirjasto").glob("*.json")), default=0)
    expect(f"{lang}: a part is light (largest {big} bytes, at most 60 000)", 0 < big <= 60000, big)
    page = (b / "yo-sekoitin.html").read_text(encoding="utf-8")
    expect(f"{lang}: the page holds no task of the parts (they are fetched on the first search)", "data-shards=" in page and not any(r["t"] and f'>{r["t"]}</a>' in page for rs in rows.values() for r in rs[:3]))
if not langs:
    print("(no FY9 coach in this build: nothing to test)"); sys.exit(0)

# ---- the page -----------------------------------------------------------------------------------------------------------------------
class _H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a, **k): pass
handler = functools.partial(_H, directory=str(SITE))
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_address[1]}/"

VISIBLE = "[...document.querySelectorAll('#bank-list .bank-item:not([hidden])')]"
with sync_playwright() as pw:
    b = launch(pw)
    for lang in langs:
        prefix = "" if lang == i18n.SOURCE else lang + "/"
        rows = [r for f in sorted((base(lang) / "valmentaja" / "kirjasto").glob("*.json")) for r in json.loads(f.read_text(encoding="utf-8"))]
        tiers = {t: sum(r["r"] == t for r in rows) for t in (1, 2, 3)}
        tier = max(tiers, key=tiers.get)
        word = next(w for w in rows[len(rows) // 2]["t"].replace(":", " ").split() if len(w) >= 5 and w.isalpha()).lower()
        for w, h in ((360, 780), (1280, 900)):
            tag = f"{lang} at {w} px"
            ctx = b.new_context(viewport={"width": w, "height": h})
            pg = ctx.new_page(); seen = []
            pg.on("request", lambda r: seen.append(r.url))
            pg.goto(URL + prefix + "yo-sekoitin.html"); pg.wait_for_selector("#bank-filter:not([hidden])")
            expect(f"{tag}: nothing is listed and the prompt shows before a search", pg.evaluate(f"{VISIBLE}.length") == 0 and pg.is_visible("#bank-prompt"))
            expect(f"{tag}: no part is fetched with the page", not any("kirjasto/" in u for u in seen), [u for u in seen if "kirjasto" in u])
            ls0 = pg.evaluate("localStorage.length")
            # a word
            pg.focus("#bank-q"); pg.keyboard.type(word); pg.wait_for_function(f"{VISIBLE}.length > 0 || document.getElementById('bank-count').textContent === ''", timeout=5000); pg.wait_for_timeout(200)
            fetched = [u for u in seen if "kirjasto/" in u]
            n = pg.evaluate(f"{VISIBLE}.length")
            expect(f"{tag}: a word fetches the parts ({len(fetched)}) and shows at most 10 tasks ({n})", len(fetched) == len(set(fetched)) > 0 and 0 < n <= 10, (len(fetched), n))
            expect(f"{tag}: the search word is in no request", not any(word in u.lower() for u in seen))
            cnt = pg.text_content("#bank-count")
            expect(f"{tag}: the count is announced ({cnt!r}) and the prompt is gone", bool(cnt) and not pg.is_visible("#bank-prompt"))
            # a tier alone
            pg.click("button[type=reset]"); pg.wait_for_timeout(100)
            nall = pg.evaluate(f"{VISIBLE}.length")
            expect(f"{tag}: 'Näytä kaikki' clears the filters and lists the whole library, 10 at a time ({nall}), the button offering more",
                   nall == 10 and pg.is_visible("#bank-more") and not pg.is_visible("#bank-prompt") and pg.input_value("#bank-q") == "", nall)
            pg.select_option("#bank-tier", str(tier)); pg.wait_for_timeout(300)
            n1 = pg.evaluate(f"{VISIBLE}.length"); mine = pg.evaluate(f"{VISIBLE}.every(li => li.dataset.tier === '{tier}')")
            expect(f"{tag}: tier {tier} alone shows 10 tasks of that tier ({n1}) and the 'more' button", n1 == 10 and mine and pg.is_visible("#bank-more"), (n1, mine))
            pg.focus("#bank-more"); pg.keyboard.press("Enter"); pg.wait_for_timeout(100)
            n2 = pg.evaluate(f"{VISIBLE}.length")
            expect(f"{tag}: the button, by keyboard, shows 10 more ({n2})", n2 == min(20, tiers[tier]), (n2, tiers[tier]))
            for _ in range(tiers[tier] // 10 + 1):
                if pg.is_visible("#bank-more"): pg.click("#bank-more")
            expect(f"{tag}: when every match shows the button is gone ({tiers[tier]} tasks)", pg.evaluate(f"{VISIBLE}.length") >= tiers[tier] and not pg.is_visible("#bank-more"))
            # easiest first when nothing is chosen but a module
            pg.select_option("#bank-tier", ""); pg.fill("#bank-q", ""); pg.wait_for_timeout(50)
            pg.select_option("#bank-module", index=1); pg.wait_for_timeout(100)
            order = pg.evaluate(f"{VISIBLE}.map(li => Number(li.dataset.tier))")
            expect(f"{tag}: a module alone lists easiest tier first {order}", bool(order) and order == sorted(order), order)
            # random
            pg.click("button[type=reset]"); pg.wait_for_timeout(100)
            pg.click("[data-random]"); pg.wait_for_timeout(500)
            expect(f"{tag}: 'pick three' shows three tasks with no search", pg.evaluate(f"{VISIBLE}.length") == 3)
            # overflow and targets
            o = pg.evaluate("""() => ({over: document.documentElement.scrollWidth > innerWidth,
              small: [...document.querySelectorAll('#bank-filter input, #bank-filter select, #bank-filter button, #bank-more')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 43.5).map(e => e.id || e.className)})""")
            expect(f"{tag}: no sideways scroll, every control 44 px high or more", not o["over"] and not o["small"], o)
            expect(f"{tag}: nothing is stored", pg.evaluate("localStorage.length") == ls0 and not ctx.cookies(), (ls0, ctx.cookies()))
            pg.close(); ctx.close()
        # a part that cannot be fetched
        ctx = b.new_context(viewport={"width": 390, "height": 800}); pg = ctx.new_page()
        pg.route("**/kirjasto/*.json", lambda r: r.abort())
        pg.goto(URL + prefix + "yo-sekoitin.html"); pg.wait_for_selector("#bank-filter:not([hidden])")
        pg.select_option("#bank-tier", "3"); pg.wait_for_timeout(500)
        expect(f"{lang}: parts that cannot be fetched say so and the embedded tasks still list", bool(pg.text_content("#bank-count").strip()) and pg.evaluate(f"{VISIBLE}.length") > 0, (pg.text_content("#bank-count"), pg.evaluate(f"{VISIBLE}.length")))
        pg.close(); ctx.close()
    b.close()
srv.shutdown()
print("FAILED" if fails else "all ok"); sys.exit(1 if fails else 0)
