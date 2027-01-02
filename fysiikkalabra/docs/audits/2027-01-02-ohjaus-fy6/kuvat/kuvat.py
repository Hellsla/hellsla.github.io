"""Draft figures of four tasks in ../ehdotukset.md. Run from fysiikkalabra/ after `python scripts/build.py FY6`:
python docs/audits/2027-01-02-ohjaus-fy6/kuvat/kuvat.py
Writes one .svg and one .png (the figure as it shows on a 390 px screen) per task. Symbols and colours are those of
lessons/FY6/fy6-1 and fy6-10 figures.py. The source of a figure is its function here."""
import importlib.util, math, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from figlib import Fig, INK, WHITE, MUTED, GOOD, HOT_LIGHT, COLD, ALUMINIUM, n


def lesson(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "lessons/FY6" / name / "figures.py")
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    return mod


C, E = lesson("fy6-1"), lesson("fy6-10")     # circuit symbols, field-line pieces


def kytkentakaavio():
    f = Fig("l111", 250, "Kytkentäkaavio, yksi suorakulmainen silmukka. Vasemmalla sivulla on paristo, yläsivulla kytkin, "
            "oikealla sivulla suorakulmion muotoinen komponentti ja alasivulla ympyrä, jonka sisällä on risti.", width=360)
    L, R, T, B = 60, 300, 60, 200
    C.wire(f, [(L, T), (R, T), (R, B), (L, B), (L, T)])
    C.cell(f, L, 130)
    C.switch(f, 150, 210, T)
    C.resistor(f, R, 130, vertical=True)
    C.lamp(f, 180, B)
    return f.svg()


def radial(f, cx, cy, count, r0, r1, rm, inward):
    for k in range(count):
        a = 2 * math.pi * k / count
        f.line(cx + r0 * math.cos(a), cy + r0 * math.sin(a), cx + r1 * math.cos(a), cy + r1 * math.sin(a), GOOD, 2)
        E.head_on(f, cx + rm * math.cos(a), cy + rm * math.sin(a), a + math.pi if inward else a, col=GOOD)


def pistevaraus_merkiton():
    f = Fig("l1010", 300, "Pistevaraus, jonka merkkiä ei ole piirretty, ja kahdeksan säteittäistä kenttäviivaa. "
            "Viivojen nuolet osoittavat varausta kohti.", width=360)
    radial(f, 180, 150, 8, 22, 135, 78, True)
    E.sphere(f, "l1010-q", 180, 150, 22, ALUMINIUM)     # grey: the chapter's red and blue would give the sign away
    return f.svg()


def piste_p():
    f = Fig("l1011", 300, "Positiivinen pistevaraus ja kuusi säteittäistä kenttäviivaa, nuolet varauksesta poispäin. "
            "Piste P on kahden vierekkäisen viivan välissä, lähempänä toista viivaa.", width=360)
    cx, cy = 165, 150
    radial(f, cx, cy, 6, 22, 135, 68, False)
    E.sphere(f, "l1011-q", cx, cy, 22, HOT_LIGHT)
    f.line(cx - 10, cy, cx + 10, cy, INK, 3); f.line(cx, cy - 10, cx, cy + 10, INK, 3)
    a, r = math.radians(-20), 108
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    f.circle(px, py, 5, INK)
    f.tex(px + 11, py - 5, r"P", "start")
    return f.svg()


W2, H2, A, Bx, Y = 420, 320, 140, 280, 160


def trace(deg, q0=20):
    """The field line that leaves +Q at (A, Y) in the direction deg (0 = towards −Q), until −Q or the frame."""
    x, y = A + q0 * math.cos(math.radians(deg)), Y - q0 * math.sin(math.radians(deg))
    pts = [(x, y)]
    for _ in range(4000):
        ex = ey = 0.0
        for cx, q in ((A, 1), (Bx, -1)):
            dx, dy = x - cx, y - Y; r3 = math.hypot(dx, dy) ** 3
            ex += q * dx / r3; ey += q * dy / r3
        m = math.hypot(ex, ey)
        x += 2 * ex / m; y += 2 * ey / m
        if math.hypot(x - Bx, y - Y) <= q0 or not (8 <= x <= W2 - 8 and 8 <= y <= H2 - 8): break
        pts.append((x, y))
    return pts


def line_with_head(f, pts, at):
    f.path("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts), stroke=GOOD, w=2)
    i = max(1, min(len(pts) - 2, int(len(pts) * at)))
    (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
    E.head_on(f, pts[i][0], pts[i][1], math.atan2(y1 - y0, x1 - x0), s=9, col=GOOD)


def dipoli():
    f = Fig("l1012", H2, "Kaksi yhtä suurta pistevarausta, +Q vasemmalla ja −Q oikealla, ja niiden kenttäviivat "
            "positiivisesta varauksesta negatiiviseen. Varausten puolivälissä suoralla viivalla on merkitty piste.", width=W2)
    mirror = lambda pts: [(W2 - x, y) for x, y in reversed(pts)]
    line_with_head(f, [(A + 20 + k, Y) for k in range(0, 101, 2)], 0.24)
    for d in (45, 85):
        for s in (1, -1): line_with_head(f, trace(s * d), 0.5)
    for d in (135, 180):                                   # the outer lines leave the picture; −Q's are their mirror
        for s in ((1, -1) if d != 180 else (1,)):
            pts = trace(s * d)
            line_with_head(f, pts, 0.55)
            line_with_head(f, mirror(pts), 0.45)
    for x, sign, fill in ((A, 1, HOT_LIGHT), (Bx, -1, COLD)):
        E.sphere(f, f"l1012-q{sign + 1}", x, Y, 20, fill)
        f.line(x - 9, Y, x + 9, Y, INK if sign > 0 else WHITE, 3)
        if sign > 0: f.line(x, Y - 9, x, Y + 9, INK, 3)
    f.circle((A + Bx) / 2, Y, 5.5, INK)
    f.tex(A, 300, r"+Q", "middle"); f.tex(Bx, 300, r"-Q", "middle")
    return f.svg()


FIGURES = {"fy6-1-L1-11": kytkentakaavio, "fy6-10-L1-10": pistevaraus_merkiton, "fy6-10-L1-11": piste_p,
           "fy6-10-L2-12": dipoli}


def main():
    from playwright.sync_api import sync_playwright
    page_file = ROOT / "preview" / "_kuva.html"
    with sync_playwright() as p:
        exe = pathlib.Path("/opt/pw-browsers/chromium")     # a cloud session's own Chromium
        browser = p.chromium.launch(executable_path=str(exe) if exe.exists() else None)
        page = browser.new_page(viewport={"width": 390, "height": 700}, device_scale_factor=2)
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        for name, fn in FIGURES.items():
            svg = fn()
            (HERE / f"{name}.svg").write_text(svg + "\n")
            page_file.write_text(
                '<!doctype html><html lang="fi"><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '<link rel="stylesheet" href="vendor/katex/katex.min.css"><link rel="stylesheet" href="site.css">'
                '<script src="vendor/katex/katex.min.js"></script><script src="vendor/katex/contrib/auto-render.min.js"></script>'
                f'<body style="margin:0;background:#fff"><article style="padding:12px;margin:0">{svg}</article>'
                '<script>renderMathInElement(document.body,{delimiters:[{left:"$",right:"$",display:false}]})</script>')
            page.goto(page_file.as_uri()); page.evaluate("document.fonts.ready")
            page.locator("article").screenshot(path=str(HERE / f"{name}.png"))
        browser.close()
    page_file.unlink()
    assert not errors, errors


if __name__ == "__main__":
    main()
