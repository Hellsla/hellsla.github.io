"""Makes the static pictures of the FY5 routine templates (work queue 103.5) from the lessons' own figure code.
Usage: python docs/audits/2026-12-22-rutiinit-fy5/kuvat.py   (needs preview/vendor/katex, i.e. one build.py run)
Writes assets/pics/fy5/rutiini-*.png (256 colours). No lesson file is changed. The answers or the method that the lesson figures
print are left out: the graph has no T and A arrows, the string shows one mode without its condition."""
import importlib.util, io, math, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from _browser import launch
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright


def module(lesson):
    spec = importlib.util.spec_from_file_location(f"fig_{lesson.replace('-', '_')}", ROOT / "lessons/FY5" / lesson / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def figure(lesson, name):
    return module(lesson).FIGURES[name]()


def graph(A, T):
    m = module("fy5-7")
    return m.sine_graph("rutiini-fy57", "Kuvaaja", A, T * 1000, 2000, 200, 400, 6.0, 1.0, 2.0, height=360, tend=1980).replace("t\\ (\\text{s})", "t\\ (\\text{ms})")


def snapshot(lam):
    """Like fy5-10's task snapshot (crests at 0,5 m and every λ after it, A = 4 cm), with the wavelength as a parameter; no λ marked."""
    m = module("fy5-10")
    f = m.Fig(f"rutiini-snap{int(lam * 10)}", 320, "Kuvaaja")
    ax = m.Axes(f, (80, 270), (500, 64), x=(0, 4), y=(-6, 6), xticks=[0.5 * k for k in range(1, 9)], yticks=[-6, -4, -2, 0, 2, 4, 6],
                xlabel=r"x\ (\text{m})", ylabel=r"y\ (\text{cm})", x_at=0, xfmt=lambda v: "", origin_label=False,
                yfmt=lambda v: m.fi(v) if v in (-4, 0, 4) else "")
    for t in (1, 2, 3, 4):
        f.tex(ax.X(t), 292, m.fi(t), "middle", m.MUTED)
    ax.curve(lambda x: 4 * math.cos(2 * math.pi * (x - 0.5) / lam), 0, 4, m.INK, 3)
    return f.svg()


def string_mode(nn):
    m = module("fy5-13")
    f = m.Fig(f"rutiini-mode{nn}", 150, "Kieli")
    x0, x1, yc = 112, 412, 50
    m.clamp(f, x0, yc, "left"); m.clamp(f, x1, yc, "right")
    m.lens(f, x0, x1, yc, 30, lambda u: math.sin(nn * math.pi * u))
    for k in range(nn + 1): f.circle(x0 + (x1 - x0) * k / nn, yc, 5.5, m.INK, m.WHITE, 1.5)
    y = 120
    f.line(x0, y - 14, x0, y + 8, m.MUTED, 1.5); f.line(x1, y - 14, x1, y + 8, m.MUTED, 1.5)
    f.arrow(262, y, x0 + 1, y, m.INK, 2, 12); f.arrow(262, y, x1 - 1, y, m.INK, 2, 12)
    f.tex(262, y + 20, "L", "middle", bg=True)
    return f.svg()


def satellite_pic():
    """Earth, a circular orbit and a satellite, with R and h marked; no formula (fy5-6 helpers)."""
    m = module("fy5-6")
    f = m.Fig("rutiini-satelliitti", 360, "Kuvaaja")
    cx, cy, R, ro = 200, 182, 80, 150
    f.add(f'<circle cx="{cx}" cy="{cy}" r="{ro}" fill="none" stroke="{m.MUTED}" stroke-width="2" stroke-dasharray="7 6"/>')
    m.earth_disc(f, "rutiini-e", cx, cy, R)
    f.circle(cx, cy, 3.5, m.INK)
    f.arrow(cx, cy, cx + R - 1, cy, m.INK, 2, 10)
    f.tex(cx + R / 2, cy - 14, "R", "middle")
    m.satellite(f, cx + ro, cy)
    a = math.radians(-45)
    x0, y0 = cx + R * math.cos(a), cy + R * math.sin(a)
    x1, y1 = cx + ro * math.cos(a), cy + ro * math.sin(a)
    f.arrow((x0 + x1) / 2, (y0 + y1) / 2, x0 + 1, y0 - 1, m.INK, 2, 10)
    f.arrow((x0 + x1) / 2, (y0 + y1) / 2, x1 - 1, y1 + 1, m.INK, 2, 10)
    f.tex((x0 + x1) / 2 + 18, (y0 + y1) / 2 + 12, "h", "middle")
    return f.svg()


def spring_pic():
    """A block on a frictionless track at the end of a spring (fy5-9's row drawing), labels m and k only."""
    m = module("fy5-9")
    f = m.Fig("rutiini-jousi", 130, "Kuvaaja")
    f.defs_add(f'<linearGradient id="fy59-wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m.SAND_DARK}"/><stop offset="1" stop-color="{m.SAND}"/></linearGradient>')
    m.spring_row(f, 90, 360, 360, 1)
    f.tex(190, 46, "k", "middle")
    f.tex(360, 30, "m", "middle")
    return f.svg()


def pendulum_pic():
    """A pendulum: support, string of length l, bob; no forces."""
    m = module("fy5-9")
    f = m.Fig("rutiini-heiluri", 220, "Kuvaaja")
    px, py, L, al = 260, 36, 140, math.radians(22)
    f.rect(px - 60, py - 14, 120, 14, m.IRON, m.INK, 2)
    f.line(px, py, px, py + L + 30, m.MUTED, 1.5, "6 5")
    bx, by = px + L * math.sin(al), py + L * math.cos(al)
    f.line(px, py, bx, by, m.INK, 2.5)
    f.circle(bx, by, 18, m.SAND_DARK, m.INK, 2.5)
    f.tex((px + bx) / 2 + 22, (py + by) / 2, "l", "middle")
    return f.svg()


def spring_hang_pic():
    """A spring hanging from a support: unloaded, and with a mass; the extension is marked Δl."""
    m = module("fy5-9")
    f = m.Fig("rutiini-jousivakio", 300, "Kuvaaja")
    f.rect(140, 20, 240, 14, m.IRON, m.INK, 2)

    def spring(x, y0, y1):
        pts = [(x, y0), (x, y0 + 8)]
        for i in range(12):
            pts.append((x + (-12 if i % 2 == 0 else 12), y0 + 8 + (y1 - y0 - 16) * (i + 0.5) / 12))
        pts += [(x, y1 - 8), (x, y1)]
        f.path("M" + " L".join(f"{m.n(a)},{m.n(b)}" for a, b in pts), stroke=m.MUTED, w=2.5)

    spring(190, 34, 160)
    spring(330, 34, 220)
    f.rect(304, 220, 52, 44, m.SAND_DARK, m.INK, 2.5, 4)
    f.tex(330, 288, "m", "middle")
    f.line(176, 160, 420, 160, m.MUTED, 1.5, "6 5")
    f.line(344, 220, 420, 220, m.MUTED, 1.5, "6 5")
    f.arrow(400, 190, 400, 163, m.INK, 2, 10)
    f.arrow(400, 190, 400, 217, m.INK, 2, 10)
    f.tex(432, 190, r"\Delta l", "middle")
    return f.svg()


def curve_pic():
    """A horizontal road curve seen from above: a car on the arc, the radius r to the centre."""
    m = module("fy5-9")
    f = m.Fig("rutiini-kaarre", 250, "Kuvaaja")
    cx, cy, r = 300, 235, 170
    a0, a1 = math.radians(200), math.radians(340)
    d = f"M{m.n(cx + r * math.cos(a0))},{m.n(cy + r * math.sin(a0))} A{r},{r} 0 0 1 {m.n(cx + r * math.cos(a1))},{m.n(cy + r * math.sin(a1))}"
    f.path(d, stroke=m.ALUMINIUM, w=56)
    a = math.radians(270)
    x, y = cx + r * math.cos(a), cy + r * math.sin(a)
    f.rect(x - 30, y - 16, 60, 32, m.COLD_LIGHT, m.COLD, 2.5, 8)
    f.rect(x + 8, y - 12, 12, 24, m.WHITE, m.COLD, 1.5, 3)
    f.circle(cx, cy, 4, m.INK)
    b = math.radians(305)
    f.line(cx, cy, cx + r * math.cos(b), cy + r * math.sin(b), m.INK, 2, "6 5")
    f.tex(cx + 66, cy - 66, "r", "middle")
    return f.svg()


def interference_pic():
    """Two sources and a point P, with the distances s1 and s2."""
    m = module("fy5-9")
    f = m.Fig("rutiini-interferenssi", 260, "Kuvaaja")
    s1, s2, P = (130, 210), (270, 210), (450, 50)
    for x, y in (s1, s2):
        f.circle(x, y, 14, m.COLD_LIGHT, m.COLD, 2.5)
    f.line(s1[0], s1[1], *P, m.INK, 2)
    f.line(s2[0], s2[1], *P, m.INK, 2)
    f.circle(*P, 5, m.INK)
    f.tex(130, 246, r"S_1", "middle")
    f.tex(270, 246, r"S_2", "middle")
    f.tex(478, 44, "P", "middle")
    f.tex(258, 108, r"s_1", "middle")
    f.tex(386, 148, r"s_2", "middle")
    return f.svg()


def quake_pic():
    """Ground surface: the epicentre (star), a seismometer station, the distance d and the waves."""
    m = module("fy5-9")
    f = m.Fig("rutiini-jarjistys", 200, "Kuvaaja")
    f.rect(60, 120, 480, 50, m.SAND, m.SAND_DARK, 2)
    x = 110
    pts = []
    for i in range(10):
        r = 26 if i % 2 == 0 else 11
        a = math.radians(-90 + i * 36)
        pts.append((x + r * math.cos(a), 120 + r * math.sin(a)))
    f.path("M" + " L".join(f"{m.n(a)},{m.n(b)}" for a, b in pts) + " Z", fill=m.HEAT, stroke=m.INK, w=2)
    for r in (46, 70):
        f.path(f"M{m.n(x - r)},120 A{r},{r} 0 0 1 {m.n(x + r)},120", stroke=m.MUTED, w=2)
    f.rect(470, 90, 40, 30, m.ALUMINIUM, m.INK, 2, 4)
    f.line(x, 186, 490, 186, m.INK, 2)
    f.line(x, 176, x, 196, m.INK, 2)
    f.line(490, 176, 490, 196, m.INK, 2)
    f.tex(300, 148, "d", "middle")
    return f.svg()


def lever_pic():
    """A bar turning round a pivot, a force at its end at the angle alpha to the bar."""
    m = module("fy5-9")
    f = m.Fig("rutiini-momentti", 260, "Kuvaaja")
    px, py, x = 140, 180, 430
    f.rect(px, py - 9, x - px, 18, m.ALUMINIUM, m.INK, 2, 6)
    f.circle(px, py, 10, m.IRON, m.INK, 2)
    a = math.radians(55)
    tx, ty = x + 110 * math.cos(a), py - 110 * math.sin(a)
    f.arrow(x, py, tx, ty, m.HOT, 4, 16)
    f.line(x, py, x + 90, py, m.MUTED, 1.5, "6 5")
    f.path(f"M{x + 40},{py} A40,40 0 0 0 {m.n(x + 40 * math.cos(a))},{m.n(py - 40 * math.sin(a))}", stroke=m.INK, w=1.5)
    f.tex(x + 58, py - 22, r"\alpha", "middle")
    f.tex(tx + 18, ty + 4, r"\overline{F}", "middle")
    f.line(px, 226, x, 226, m.INK, 2)
    f.line(px, 216, px, 236, m.INK, 2)
    f.line(x, 216, x, 236, m.INK, 2)
    f.tex((px + x) / 2, 208, "d", "middle")
    return f.svg()


# the words in these lesson figures are left out: the pictures are shared by all languages (the generator has one `kuva` per variant)
NO_WORDS = {"nyppyla-huippu": ["nyppylän huippu"], "nyppyla-notko": ["notkon pohja"], "lankku": ["lankku"],
            "kaiku": ["geeli", "rasva", "lihas", "luu", "pulssi", "kaiut"]}
# name: (svg, crop box as shares of the drawing (left, top, right, bottom))
PICS = {"jousivakio": (spring_hang_pic, (0, 0, 1, 1)), "kaarre": (curve_pic, (0, 0, 1, 1)), "interferenssi": (interference_pic, (0, 0, 1, 1)),
        "jarjistys": (quake_pic, (0, 0, 1, 1)), "momentti": (lever_pic, (0, 0, 1, 1)), "satelliitti": (satellite_pic, (0, 0, 1, 1)), "jousi": (spring_pic, (0, 0, 0.74, 1)), "heiluri": (pendulum_pic, (0, 0, 1, 1)),
        "lankku": (lambda: figure("fy5-2", "lankku"), (0, 0, 1, 1)),
        "nyppyla-huippu": (lambda: figure("fy5-4", "nyppyla"), (0, 0, 0.495, 0.37)),
        "nyppyla-notko": (lambda: figure("fy5-4", "nyppyla"), (0.505, 0, 1, 0.37)),
        "kuvaaja": (lambda: graph(4.0, 0.80), (0, 0, 1, 1)),
        "kuvaaja-b": (lambda: graph(3.0, 1.2), (0, 0, 1, 1)),
        "kuvaaja-c": (lambda: graph(5.0, 1.6), (0, 0, 1, 1)),
        "valokuva": (lambda: snapshot(1.5), (0, 0, 1, 1)),
        "valokuva-b": (lambda: snapshot(2.0), (0, 0, 1, 1)),
        "valokuva-c": (lambda: snapshot(2.5), (0, 0, 1, 1)),
        "kieli2": (lambda: string_mode(2), (0, 0, 1, 1)),
        "kieli3": (lambda: string_mode(3), (0, 0, 1, 1)),
        "kieli4": (lambda: string_mode(4), (0, 0, 1, 1)),
        "kaiku": (lambda: figure("fy5-17", "kaiku"), (0, 0, 1, 1))}


def crop(img, margin=12):
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    return img.crop((max(box[0] - margin, 0), max(box[1] - margin, 0), min(box[2] + margin, img.width), min(box[3] + margin, img.height)))


def main():
    out_dir = ROOT / "assets/pics/fy5"
    css = (ROOT / "templates/site.css").read_text()
    with sync_playwright() as pw:
        browser = launch(pw)
        page = browser.new_page(viewport={"width": 640, "height": 800}, device_scale_factor=1.5)
        tmp = ROOT / "preview" / "_rutiini_kuva.html"
        for name, (svg, box) in PICS.items():
            s = svg()
            for word in NO_WORDS.get(name, []):
                old = "\\text{" + word + "}"
                assert old in s, (name, word)
                s = s.replace(old, "{}")
            if name == "kaiku":                               # the leader line of the removed word "geeli"
                s, n = re.subn(r'<line x1="312(?:\.0+)?" [^>]*/>', "", s)
                assert n == 1
            tmp.write_text("<!doctype html><meta charset='utf-8'><link rel='stylesheet' href='vendor/katex/katex.min.css'>"
                           f"<style>{css}</style><body style='margin:0;background:#fff'><div style='width:600px'>{s}</div>"
                           "<script src='vendor/katex/katex.min.js'></script><script src='vendor/katex/contrib/auto-render.min.js'></script>"
                           "<script>renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:true})</script>",
                           encoding="utf-8")
            page.goto(tmp.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(400)
            img = Image.open(io.BytesIO(page.locator("body > div > svg").screenshot())).convert("RGB")
            w, h = img.size
            img = crop(img.crop((int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h))))
            path = out_dir / f"rutiini-{name}.png"
            img.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
            print(path.name, img.size, path.stat().st_size)
        tmp.unlink()
        browser.close()


if __name__ == "__main__":
    main()
