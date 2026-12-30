"""Static preview pictures of the simulations (work queue 86.6; teacher B 409). One small WebP per chapter that has a
simulation (meta.json "sim"), taken from the real simulation in its starting state, so the gallery (86.7) can show the
simulations without loading a hundred of them.

  python scripts/sim_esikatselu.py [id ...] [--if-stale] [--dir preview|site]   take the pictures (browser)
  python scripts/sim_esikatselu.py check                                        no browser: every picture exists, is small,
                                                                                3:2, and was taken from today's simulation code
  python scripts/sim_esikatselu.py list                                         the chapters that need a picture

The pictures are committed (assets/shared/sim-esikatselu/<id>.webp, published as site/sim-esikatselu/<id>.webp), so the
build needs no browser. manifest.json records for each picture a hash of the simulation's own files (courses.sim_files,
the chapter's sim.js or its simulation folder); `check` fails when the hash differs, so a change to a simulation cannot
land with an old picture (`--if-stale` takes only those again). A change to templates/sim-embed.js alone does not make
them stale (it would touch all of them); take them all again with `python scripts/sim_esikatselu.py` when it changes the
look. Capture: the built Finnish page (preview/ or site/, the same pages test_sims.py loads), 1280 px wide, the
simulation's picture box (canvas and the labels drawn over it) after the picture has stopped changing (two equal frames,
at most SETTLE_MS), in its starting state except for the chapters of SCENES; an animated simulation is taken at whatever frame it reaches then, so only a changed hash makes a
picture be taken again. The picture shows the Finnish labels of the page; the alt text is built from the chapter's title."""
import hashlib, io, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import courses

DIR = courses.ROOT / "assets/shared/sim-esikatselu"
PUBLISHED = "sim-esikatselu"        # site/sim-esikatselu/<id>.webp
MANIFEST = DIR / "manifest.json"
WIDTH, HEIGHT = 480, 320            # 3:2, the simulation's canvas is 600 x 400
MAX_BYTES = 20_000                  # the plan's limit per picture (86.6)
QUALITY = 72
SETTLE_MS = 4000
HIDE = ".sim-expand { visibility: hidden !important }"   # the full-screen button over the picture's corner; only while taking it
VERSION = 2                         # bump when the capture settings change: every picture is then stale
# Simulations whose starting state shows nothing of the phenomenon: (which of the simulation's own buttons to press,
# how long to run the page's clock afterwards, ms). The clock is Playwright's, stopped, so the frame is the same every
# time; the random numbers of these simulations are seeded. A changed row makes that picture stale.
SCENES = {
    "fy5-10": (0, 3000),            # Käynnistä, 3 s: the wave has travelled along the rope
    "fy8-4": (1, 100),              # Lisää 1000: the interference pattern on the screen
    "fy8-12": (0, 5000),            # Mittaa, 5 s of the 10 s count: radiation on its way to the tube
}


def natural(k):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", k)]


def chapters():
    """[(id, title, folder)] of the chapters that have a simulation, in course order. The title is plain text (no LaTeX):
    the pictures' alt text is built from it."""
    out = []
    for f in courses.lessons():
        m = courses.meta_of(f)
        if m.get("sim") or courses.lesson_file(f, "sim.js").exists(): out.append((f.name, courses.plain_tex(m.get("title", "")), f))
    return sorted(out, key=lambda t: natural(t[0]))


def source_hash(cid, folder):
    """Hash of what the picture shows: the simulation's own files (and this script's capture version)."""
    h = hashlib.sha256(f"{VERSION} {cid}".encode())
    if cid in SCENES: h.update(f" {SCENES[cid]}".encode())
    for name, p in courses.sim_files(folder):
        h.update(name.encode() + b"\0" + p.read_bytes())
    return h.hexdigest()[:16]


def load_manifest():
    return json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {}


def problems(width=WIDTH, height=HEIGHT):
    """[message] of what is wrong with the pictures; no browser. Missing, too large, not 3:2, stale or without a title."""
    from PIL import Image
    errs, man = [], load_manifest()
    chs = chapters()
    ids = {c for c, _, _ in chs}
    for cid, title, folder in chs:
        p, e = DIR / f"{cid}.webp", man.get(cid)
        if not p.exists(): errs.append(f"{cid}: no preview picture ({p.name}); run python scripts/sim_esikatselu.py {cid}"); continue
        if p.stat().st_size > MAX_BYTES: errs.append(f"{cid}: {p.stat().st_size} bytes, over the limit of {MAX_BYTES}")
        im = Image.open(p)
        if im.format != "WEBP": errs.append(f"{cid}: not a WebP file")
        if im.size != (width, height): errs.append(f"{cid}: {im.size[0]}x{im.size[1]}, expected {width}x{height} (3:2)")
        if not title.strip(): errs.append(f"{cid}: the chapter has no title for the alt text")
        if e is None: errs.append(f"{cid}: not in manifest.json")
        elif e.get("hash") != source_hash(cid, folder): errs.append(f"{cid}: the simulation changed after the picture was taken; run python scripts/sim_esikatselu.py {cid}")
    for extra in sorted(set(man) - ids): errs.append(f"{extra}: in manifest.json but the chapter has no simulation")
    for p in sorted(DIR.glob("*.webp")):
        if p.stem not in ids: errs.append(f"{p.name}: a picture of a chapter without a simulation")
    return errs


def to_webp(png):
    """3:2 WebP of the captured box: scaled to WIDTH x HEIGHT (a box of another shape is fitted, not stretched)."""
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert("RGB")
    w, h = im.size
    k = min(WIDTH / w, HEIGHT / h)
    im = im.resize((max(1, round(w * k)), max(1, round(h * k))), Image.LANCZOS)
    if im.size != (WIDTH, HEIGHT):
        bg = Image.new("RGB", (WIDTH, HEIGHT), im.getpixel((0, 0)))
        bg.paste(im, ((WIDTH - im.size[0]) // 2, (HEIGHT - im.size[1]) // 2)); im = bg
    for q in (QUALITY, 60, 50, 40):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= MAX_BYTES: break
    return buf.getvalue()


def capture(page, url, scene=None):
    """PNG bytes of the simulation's picture box once the picture has stopped changing, and whether it settled.
    With a scene (SCENES) the page's clock is stopped first and run by hand after the button is pressed."""
    if scene: page.clock.install(time=0)
    page.goto(url)
    if scene:                                                # under the page's own clock nothing is sure to draw: run it
        for _ in range(30):
            if page.evaluate("typeof window.simState !== 'undefined'"): break
            page.clock.run_for(500)
    page.wait_for_function("typeof window.simState !== 'undefined'", timeout=15000, polling=100)
    if scene:
        button, ms = scene
        page.locator("#sim-root .sim-canvas").first.scroll_into_view_if_needed()   # a simulation out of view is paused
        page.wait_for_timeout(300)
        page.clock.pause_at(60_000)
        page.locator("#sim-root .controls button").nth(button).dispatch_event("click")
        page.clock.run_for(ms)
    box = page.locator("#sim-root .sim-canvas").first
    box.scroll_into_view_if_needed()
    page.wait_for_timeout(600)
    prev, waited = None, 0
    while True:
        cur = box.screenshot(style=HIDE)
        if cur == prev: return cur, True
        if waited >= SETTLE_MS: return cur, False
        prev = cur; page.wait_for_timeout(250); waited += 250


def generate(ids, only_stale, built_dir):
    from playwright.sync_api import sync_playwright
    from _browser import launch
    DIR.mkdir(parents=True, exist_ok=True)
    man, todo, skipped = load_manifest(), [], []
    for cid, title, folder in chapters():
        if ids and cid not in ids: continue
        h = source_hash(cid, folder)
        if only_stale and (DIR / f"{cid}.webp").exists() and man.get(cid, {}).get("hash") == h: continue
        todo.append((cid, title, h))
    failed = []
    if todo:
        with sync_playwright() as pw:
            b = launch(pw)
            def context():
                return b.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=1, reduced_motion="no-preference")
            ctx = context()
            for cid, title, h in todo:
                f = built_dir / ("ke" if courses.is_chemistry(cid) else "") / f"{cid}.html"     # the chemistry chapters are in site/ke/
                if not f.exists(): failed.append(f"{cid}: no built page {f}; build it first (python scripts/build.py {cid})"); continue
                own = context() if cid in SCENES else None       # the stopped clock belongs to a whole context
                page, errs = (own or ctx).new_page(), []
                page.on("pageerror", lambda e: errs.append(str(e)))
                try:
                    png, settled = capture(page, f.as_uri(), SCENES.get(cid))
                except Exception as e:
                    failed.append(f"{cid}: {type(e).__name__}: {str(e).splitlines()[0][:120]}"); (own or page).close(); continue
                (own or page).close()
                if errs: failed.append(f"{cid}: page error {errs[0][:100]}"); continue
                data = to_webp(png)
                (DIR / f"{cid}.webp").write_bytes(data)
                man[cid] = {"hash": h, "title": title, "bytes": len(data), "settled": settled}
                print(f"{cid}: {len(data)} bytes{'' if settled else ' (animated, not settled)'}")
            b.close()
    chs = {c for c, _, _ in chapters()}
    man = {k: man[k] for k in sorted(man, key=natural) if k in chs}
    MANIFEST.write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for m in failed: print("FAILED", m)
    return 1 if failed else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["check"]:
        errs = problems()
        for e in errs: print(e)
        n = len(chapters())
        print(f"sim_esikatselu: {n} simulations, {len(errs)} problems"); sys.exit(1 if errs else 0)
    if a == ["list"]:
        for cid, title, _ in chapters(): print(cid, title)
        sys.exit(0)
    built = courses.ROOT / (a[a.index("--dir") + 1] if "--dir" in a else ("site" if (courses.ROOT / "site/index.html").exists() else "preview"))
    ids = {x for i, x in enumerate(a) if not x.startswith("--") and (i == 0 or a[i - 1] != "--dir")}
    sys.exit(generate(ids, "--if-stale" in a, built))
