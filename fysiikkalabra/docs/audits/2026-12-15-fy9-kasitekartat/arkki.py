"""python3 arkki.py <unit id> [...] | --all   the unit's situation pictures alone, three times the size, with the names
and their small print (the captions) under them: kuvat/<unit id>-kuvat.png. For looking at the pictures one by one."""
import os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kasitekartta as K, render
COLS, S = 4, 3


def sheet(uid):
    mod = render.load(uid); boxes = [b for m in mod.MAINS for br in m["branches"] for b in br["boxes"]]
    cw, ch = K.PW * S + 16, K.PH * S + 40 + 19 * max(len(b.get('c', [])) for b in boxes); rows = -(-len(boxes) // COLS)
    f = K.Fig("kk-arkki", rows * ch + 8, "Kuva-arkki.", width=COLS * cw + 8, size=19)
    for i, b in enumerate(boxes):
        x, y = 8 + (i % COLS) * cw, 8 + (i // COLS) * ch; fw, fh = K.frame(b); s = min(K.PW * S / fw, K.PH * S / fh)      # a larger frame is fitted into the same cell
        f.rect(x, y, K.PW * S, K.PH * S, {"concept": K.SAND_LIGHT, "law": K.LAW_FILL}[b["k"]], K.RULE, 1.8, 9)
        f.add(f'<g transform="translate({x + (K.PW * S - fw * s) / 2:.1f},{y + (K.PH * S - fh * s) / 2:.1f}) scale({s:.3f})">'); b["pic"](f); f.add("</g>")
        wn = K.width(K.name_tex(b), 17)                 # a long name is set smaller, so that it stays under its own picture
        f.tex(x + K.PW * S / 2, y + K.PH * S + 16, K.name_tex(b), "middle", K.INK, size=17 if wn <= cw - 6 else round(17 * (cw - 6) / wn, 1))
        for j, c in enumerate(b.get('c', [])): f.tex(x + K.PW * S / 2, y + K.PH * S + 37 + 19 * j, c, "middle", K.COND, size=13)      # the box's small print is the picture's caption
    tmp = tempfile.mkdtemp(prefix="kk-"); html = os.path.join(tmp, "arkki.html")
    open(html, "w").write(render.HEAD.replace("PAD", "10") + f.svg("kasitekartta") + render.TAIL)
    render.node("sheet", html, os.path.join(HERE, "kuvat", f"{uid}-kuvat.png"), str(COLS * cw + 28))
    print(uid, len(boxes), "kuvaa")


if __name__ == "__main__":
    ids = sys.argv[1:]
    if ids == ["--all"]: ids = K.ORDER
    if not ids: sys.exit(__doc__)
    for u in ids: sheet(u)
