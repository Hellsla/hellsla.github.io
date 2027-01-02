"""Every pair of parit.json on the built page: the wrong value gives exactly the intended hint, the right answer gives
no hint, and no hint contains the answer. Run in fysiikkalabra/ after `python scripts/build.py ke1-7` and `... ke1-8`."""
import functools, http.server, json, pathlib, sys, threading
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lisaa_vihjeet import ROOT, LANG, texts, pairs


def main():
    t, by, bad, n = texts(), pairs(), [], 0
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "preview")))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        page = p.chromium.launch(executable_path="/opt/pw-browsers/chromium" if pathlib.Path("/opt/pw-browsers/chromium").exists() else None).new_page()
        for lang, k in LANG.items():
            for lesson in ("ke1-7", "ke1-8"):
                pre = "" if lang == "fi" else lang + "/"
                page.goto(f"http://127.0.0.1:{server.server_port}/{pre}ke/{lesson}.html")
                for task, ps in by.items():
                    if not task.startswith(lesson): continue
                    form = f'[id="{task}"] form.check'
                    def enter(v):
                        return page.eval_on_selector(form, """(f, v) => { f.querySelector('input').value = v; f.requestSubmit(); const o = f.querySelector('output');
                            const m = JSON.parse(f.dataset.mistakes || '[]'), i = f.flLast && f.flLast.mistake;
                            return {state: o.dataset.state, hint: typeof i === 'number' ? m[i].feedback : null, all: m.map(x => x.feedback), answer: f.dataset.answer, text: o.textContent} }""", v)
                    dec = (lambda v: str(v)) if lang == "en" else (lambda v: str(v).replace(".", ","))
                    for pr in ps:
                        n += 1
                        page.reload() if False else None
                        r = enter(dec(pr["value"]))
                        if r["hint"] != t[pr["hint"]][k]: bad.append((lang, task, pr["mistake"], "wrong hint", r["state"], r["text"][:80]))
                    r = enter(dec(float(r["answer"])))
                    if r["state"] != "ok" or any(h.split("$")[0].strip() and h.split("$")[0].strip() in r["text"] for h in r["all"]): bad.append((lang, task, "answer", r["state"], r["text"][:80]))
                    a = float(r["answer"])
                    forms = {f"{a:g}", f"{a:g}".replace(".", ",")}
                    for h in r["all"]:
                        if any(x in h and len(x) > 1 for x in forms): bad.append((lang, task, "hint contains the answer", h))
        server.shutdown()
    for b in bad: print("FAIL", b)
    print(f"{n} pairs checked, {len(bad)} failures")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
