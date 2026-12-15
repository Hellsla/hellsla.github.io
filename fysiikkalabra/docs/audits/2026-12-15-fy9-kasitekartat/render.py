"""python3 render.py <unit id> [...]   draws kuvat/<unit id>-levea.png and -puhelin.png from <unit id>.py and checks them.
python3 render.py --all             every unit file in this folder. Exit code 1 when a check finds something."""
import glob, importlib.util, json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K
TEMPLATES = os.path.abspath(os.path.join(HERE, "..", "..", "..", "templates"))
HEAD = f"""<!doctype html><html lang="fi"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{TEMPLATES}/vendor/katex/katex.min.css">
<link rel="stylesheet" href="file://{TEMPLATES}/site.css">
<script src="file://{TEMPLATES}/vendor/katex/katex.min.js"></script>
<style>body{{background:#f7f3ec;margin:0;padding:0}}article{{margin:0;padding:10px;max-width:none}}svg{{display:block}}</style></head><body><article>"""
TAIL = """</article><script>
document.querySelectorAll('.fig-tex, .m').forEach(d=>{const walk=n=>{if(n.nodeType===3){const m=n.textContent.match(/^\\$(.*)\\$$/s);if(m){const s=document.createElement('span');katex.render(m[1],s,{throwOnError:false});n.replaceWith(s)}}else[...n.childNodes].forEach(walk)};walk(d)});
</script></body></html>"""


def node(*args):
    r = subprocess.run(["node", os.path.join(HERE, "render.js"), *args], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr or r.stdout)
    return r.stdout


def load(uid):
    spec = importlib.util.spec_from_file_location(uid.replace("-", "_"), os.path.join(HERE, uid + ".py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod


def render(uid):
    mod = load(uid); tmp = tempfile.mkdtemp(prefix="kk-"); K.PROBLEMS.clear(); K.WIDTHS.clear()
    items = K.texts(mod.MAINS)
    spans = "".join(f'<div><span class="m fig-tex" style="font-size:{s}px;display:inline-block">${t}$</span></div>' for t, s in items)
    open(os.path.join(tmp, "measure.html"), "w").write(HEAD + spans + TAIL)
    ws = json.loads(node("measure", os.path.join(tmp, "measure.html")))
    K.WIDTHS.update({k: w for k, w in zip(items, ws)})
    aria = getattr(mod, "ARIA", "Käsitekartta (luonnos).")
    found = []
    for name, fn, vw in (("levea", K.wide, 1080), ("puhelin", K.narrow, 360)):
        html = os.path.join(tmp, name + ".html"); open(html, "w").write(HEAD + fn("kk-" + name, aria, mod.MAINS) + TAIL)
        found += [f"{name}: {p}" for p in json.loads(node("shot", html, os.path.join(HERE, "kuvat", f"{uid}-{name}.png"), str(vw)))]
    rows = sum(len(m["branches"]) for m in mod.MAINS); boxes = sum(len(b["boxes"]) for m in mod.MAINS for b in m["branches"])
    if not 2 <= len(mod.MAINS) <= 3: found.append(f"pääkäsitteitä {len(mod.MAINS)} (2–3)")
    if rows > 9: found.append(f"haaroja {rows} (enintään 9)")
    for m in mod.MAINS:
        for br in m["branches"]:
            if not 1 <= len(br["boxes"]) <= 2: found.append(f"haarassa '{br['boxes'][0]['n']}' {len(br['boxes'])} laatikkoa (1–2)")
            if len(br["label"]) > 3: found.append(f"kytkentäsanoissa yli 3 riviä: {br['label']}")
    found = K.PROBLEMS + found
    print(f"{uid}: {len(mod.MAINS)} pääkäsitettä, {rows} haaraa, {boxes} laatikkoa; " + ("ei huomautuksia" if not found else f"{len(found)} huomautusta"))
    for p in found: print("  -", p)
    return not found


if __name__ == "__main__":
    ids = sys.argv[1:]
    if ids == ["--all"]: ids = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "fy9-*.py")))
    if not ids: sys.exit(__doc__)
    sys.exit(0 if all([render(u) for u in ids]) else 1)
