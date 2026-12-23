"""templates/haku.js searches exactly as scripts/haku.py, the reference (work queue 86.2).

  python scripts/test_haku_js.py

The index made from the sources in the three languages is searched in Chromium (`flHaku.search`) and in Python (`haku.search`)
with the golden cases, every fifth row's title, its first word, a cut and a mistyped form of it, the symbols and the synonyms:
the same rows in the same order. The stems of every word of every index are the same too."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import haku

fails = 0
def check(name, ok, detail=""):
    global fails
    if not ok: print(f"FAIL {name}: {detail}"); fails += 1


try:
    from playwright.sync_api import sync_playwright
    from _browser import launch
except ImportError:
    print("(no playwright: skipped)"); sys.exit(0)


def queries(idx):
    gold = [c["q"] for c in json.loads((ROOT / "scripts" / "haku_golden.json").read_text(encoding="utf-8"))["cases"] if c["lang"] == idx["lang"]]
    out = list(gold) + ["", "  ", "ja", "p", "F", "f", "ρ", "rho", "beta", "beta radiation", "the", "fy3", "fy9", "qqqqqq", "paine lämpö", "paien", "kiihtyvys", "9", "m/s", "E=mc", "ÄÄNI", "Ω"]
    for r in idx["r"][::5]:
        t = haku.plain(r["n"]).strip()
        ws = haku.words(t)
        out += [t] + ws[:1] + ([ws[0][:4], ws[0][:-1] + "x", ws[0][1] + ws[0][0] + ws[0][2:]] if ws and len(ws[0]) >= 6 else [])
    return out


with sync_playwright() as pw:
    b = launch(pw)
    pg = b.new_page()
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.set_content("<!doctype html><html lang=fi><body></body></html>")
    pg.add_script_tag(path=str(ROOT / "templates" / "haku.js"))
    for lang in ("fi", "en", "fi-easy"):
        idx = haku.source_index(lang)
        words = sorted({w for r in idx["r"] for w in haku.words(r["n"])} | {w for r in idx["r"] for k in ("a", "b") for w in r.get(k, "").split()})
        got = pg.evaluate("([ws, l]) => ws.map(w => flHaku.stem(w, l))", [words, lang])
        diff = [(w, g, haku.stem(w, lang)) for w, g in zip(words, got) if g != haku.stem(w, lang)]
        check(f"{lang} stems ({len(words)} words)", not diff, diff[:8])
        qs = queries(idx)
        js = pg.evaluate("([idx, qs]) => qs.map(q => flHaku.search(idx, q, 20).map(x => [x[0].toFixed(3), x[1].h, x[1].n, x[1].t]))", [idx, qs])
        bad = []
        for q, g in zip(qs, js):
            py = [[f"{s:.3f}", r["h"], r["n"], r["t"]] for s, r in haku.search(idx, q, 20)]
            if py != g: bad.append((q, py[:3], g[:3]))
        check(f"{lang} {len(qs)} queries give the same rows in the same order", not bad, f"{len(bad)} differ, e.g. {bad[:3]}")
        print(f"{lang}: {len(words)} words, {len(qs)} queries")
    check("no script errors", not errors, errors)
    b.close()
print("FAILED" if fails else "ok: haku.js")
sys.exit(1 if fails else 0)
