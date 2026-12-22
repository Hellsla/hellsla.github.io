"""The preview pictures of the presentation catalogue (work queue 87.3; plan docs/audits/2026-12-13-esitykset/ D.2).

  python scripts/esitykset_esikatselut.py [SITE]    SITE defaults to site/ (after build.py)

For every presentation and language the first slide at 1280x720, as a 480 px wide WebP, into SITE/esitykset/esikatselu/<deck>-<lang>.webp; then the
catalogue page is written again (scripts/esitykset.py) so that its cards show them, and with the dates of git (the `site` job of CI checks out the whole
history). Nothing is committed: the pictures are made from the presentations themselves, so they cannot grow old. A browser that cannot start is a failure."""
import functools, glob, http.server, io, os, pathlib, socketserver, sys, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import esitykset

ROOT = esitykset.ROOT


def launch(pw):
    try: return pw.chromium.launch()
    except Exception:                                  # a machine whose browser lives elsewhere (PW_CHROMIUM, or the cloud image's /opt/pw-browsers)
        ex = os.environ.get("PW_CHROMIUM") or next(iter(sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))), None)
        if not ex: raise
        return pw.chromium.launch(executable_path=ex, args=["--no-sandbox"])


def render(site):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    site = pathlib.Path(site); out = site / "esitykset" / "esikatselu"; out.mkdir(parents=True, exist_ok=True)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(site)); handler.log_message = lambda *a: None
    http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler); srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{srv.server_address[1]}/esitykset/"; made = []
    try:
        with sync_playwright() as pw:
            b = launch(pw)
            for n in esitykset.decks(site / "esitykset"):
                for lang in esitykset.LANGS:
                    ctx = b.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce"); p = ctx.new_page()
                    p.goto(f"{base}{n}.html?lang={lang}"); p.wait_for_timeout(500)
                    png = p.screenshot(type="png"); ctx.close()
                    im = Image.open(io.BytesIO(png)).convert("RGB").resize((480, 270), Image.LANCZOS)
                    im.save(out / f"{n}-{lang}.webp", "WEBP", quality=80); made.append(f"{n}-{lang}.webp")
            b.close()
    finally:
        srv.shutdown()
    return made


def main():
    site = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
    if not (site / "esitykset").is_dir(): sys.exit(f"{site}/esitykset does not exist: run scripts/build.py first")
    made = render(site)
    errs = esitykset.build(site / "esitykset")
    if errs: sys.exit("ERROR: esitykset (scripts/esitykset.py):\n" + "\n".join(errs))
    print(f"{len(made)} previews and the catalogue written into {site}/esitykset/")


if __name__ == "__main__":
    main()
