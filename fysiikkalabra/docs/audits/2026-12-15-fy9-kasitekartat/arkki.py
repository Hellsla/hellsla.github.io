"""python3 arkki.py <unit id> [...] | --all   the unit's situation pictures alone, three times the size, with the names
of their boxes: kuvat/<unit id>-kuvat.png. For looking at the pictures themselves; the maps come from render.py."""
import glob, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
S, COLS = 3, 4


def sheet(uid):
    mod = render.load(uid); boxes = [b for m in mod.MAINS for br in m["branches"] for b in br["boxes"]]
    cw, ch = K.PW * S + 16, K.PH * S + 40; rows = -(-len(boxes) // COLS)
    f = K.Fig("kk-arkki", rows * ch + 8, "Kuva-arkki.", width=COLS * cw + 8, size=19)
    for i, b in enumerate(boxes):
        x, y = 8 + (i % COLS) * cw, 8 + (i // COLS) * ch
        f.add(f'<g transform="translate({x},{y}) scale({S})">'); f.rect(0, 0, K.PW, K.PH, {"concept": K.SAND_LIGHT, "law": K.LAW_FILL}[b["k"]], K.RULE, 0.6, 3); b["pic"](f); f.add("</g>")
        wn = K.width(K.name_tex(b), 17)                 # a long name is set smaller, so that it stays under its own picture
        f.tex(x + K.PW * S / 2, y + K.PH * S + 16, K.name_tex(b), "middle", K.INK, size=17 if wn <= cw - 6 else round(17 * (cw - 6) / wn, 1))
    tmp = tempfile.mkdtemp(prefix="kk-"); html = os.path.join(tmp, "arkki.html")
    open(html, "w").write(render.HEAD + f.svg("kasitekartta") + render.TAIL)
    render.node("shot", html, os.path.join(HERE, "kuvat", f"{uid}-kuvat.png"), str(COLS * cw + 28))
    print(uid, len(boxes), "kuvaa")


if __name__ == "__main__":
    ids = sys.argv[1:]
    if ids == ["--all"]: ids = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(HERE, "fy9-*.py")))
    if not ids: sys.exit(__doc__)
    for u in ids: sheet(u)
