"""python3 render.py <unit id> [...]   draws kuvat/<unit id>-levea.png and -puhelin.png from <unit id>.py and checks them.
python3 render.py --all             every unit file in this folder. Exit code 1 when a check finds something.

The phone layout is drawn and checked at 360 and at 390 pixels (the picture is the 360 one), in a column with the 16 px
margins a page has; the smallest text sizes on the screen are printed and compared with the limits in LIMITS."""
import glob, importlib.util, json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K
TEMPLATES = os.path.abspath(os.path.join(HERE, "..", "..", "..", "templates"))
HEAD = f"""<!doctype html><html lang="fi"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{TEMPLATES}/vendor/katex/katex.min.css">
<link rel="stylesheet" href="file://{TEMPLATES}/site.css">
<script src="file://{TEMPLATES}/vendor/katex/katex.min.js"></script>
<style>body{{background:#f7f3ec;margin:0;padding:0}}article{{margin:0;padding:PADpx;max-width:none}}svg{{display:block}}</style></head><body><article>"""
TAIL = """</article><script>
document.querySelectorAll('.fig-tex, .m').forEach(d=>{const walk=n=>{if(n.nodeType===3){const m=n.textContent.match(/^\\$(.*)\\$$/s);if(m){const s=document.createElement('span');katex.render(m[1],s,{throwOnError:false});n.replaceWith(s)}}else[...n.childNodes].forEach(walk)};walk(d)});
</script></body></html>"""
LIMITS = {"teksti": 15.5, "ehto": 13, "kuva": 13}       # screen pixels: names and formulas, the small rows, the labels of a picture


def node(*args):
    r = subprocess.run(["node", os.path.join(HERE, "render.js"), *args], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr or r.stdout)
    return r.stdout


def load(uid):
    spec = importlib.util.spec_from_file_location(uid.replace("-", "_"), os.path.join(HERE, uid + ".py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod


def prepare(uid, tmp=None):
    """The unit's module, with the widths and heights of its texts measured in the browser."""
    mod = load(uid); tmp = tmp or tempfile.mkdtemp(prefix="kk-"); K.PROBLEMS.clear(); K.WIDTHS.clear(); K.HEIGHTS.clear()
    items = K.texts(mod.MAINS)
    spans = "".join(f'<div><span class="m fig-tex" style="font-size:{s}px;display:inline-block">${t}$</span></div>' for t, s in items)
    open(os.path.join(tmp, "measure.html"), "w").write(HEAD.replace("PAD", "10") + spans + TAIL)
    for key, (w, h) in zip(items, json.loads(node("measure", os.path.join(tmp, "measure.html")))): K.WIDTHS[key] = w; K.HEIGHTS[key] = h
    return mod


def render(uid):
    tmp = tempfile.mkdtemp(prefix="kk-"); mod = prepare(uid, tmp)
    aria = getattr(mod, "ARIA", "Käsitekartta (luonnos).")
    found, sizes = [], []
    for name, fn, vw, pad, png in (("levea", K.wide, 1100, 10, f"{uid}-levea.png"), ("puhelin", K.narrow, 360, 16, f"{uid}-puhelin.png"), ("puhelin 390", K.narrow, 390, 16, None)):
        html = os.path.join(tmp, name.replace(" ", "") + ".html"); open(html, "w").write(HEAD.replace("PAD", str(pad)) + fn("kk-" + name.replace(" ", ""), aria, mod.MAINS) + TAIL)
        r = json.loads(node("shot", html, os.path.join(HERE, "kuvat", png) if png else os.path.join(tmp, "x.png"), str(vw)))
        found += [f"{name}: {p}" for p in r["problems"]] + [f"{name}: pienin {k} {v} px (raja {LIMITS[k]})" for k, v in r["px"].items() if v < LIMITS[k]]
        sizes.append(f"{name} {r['px']['teksti']}/{r['px']['ehto']}/{r['px']['kuva']}")
    rows = sum(len(m["branches"]) for m in mod.MAINS); boxes = sum(len(b["boxes"]) for m in mod.MAINS for b in m["branches"])
    if not 2 <= len(mod.MAINS) <= 3: found.append(f"pääkäsitteitä {len(mod.MAINS)} (2–3)")
    if rows > 11: found.append(f"haaroja {rows} (enintään 11)")
    if boxes > 16: found.append(f"laatikoita {boxes} (enintään 16)")
    for m in mod.MAINS:
        for br in m["branches"]:
            if not 1 <= len(br["boxes"]) <= 3: found.append(f"haarassa '{br['boxes'][0]['n']}' {len(br['boxes'])} laatikkoa (1–3)")
            for b in br["boxes"]:
                if len(b.get("c", [])) > 2: found.append(f"laatikossa '{b['n']}' yli 2 ehtoriviä")
                if len(K.flist(b.get("f"))) > 3: found.append(f"laatikossa '{b['n']}' yli 3 kaavariviä")
    found = sorted(set(K.PROBLEMS), key=K.PROBLEMS.index) + found
    print(f"{uid}: {len(mod.MAINS)} pääkäsitettä, {rows} haaraa, {boxes} laatikkoa; px teksti/ehto/kuva: {'; '.join(sizes)}; " + ("ei huomautuksia" if not found else f"{len(found)} huomautusta"))
    for p in found: print("  -", p)
    return not found


if __name__ == "__main__":
    ids = sys.argv[1:]
    if ids == ["--all"]: ids = [u for u in K.ORDER if os.path.exists(os.path.join(HERE, u + ".py"))]
    if not ids: sys.exit(__doc__)
    sys.exit(0 if all([render(u) for u in ids]) else 1)
