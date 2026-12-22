"""Makes the static pictures of the FY5 routine templates (work queue 103.5) from the lessons' own figure code.
Usage: python docs/audits/2026-12-22-rutiinit-fy5/kuvat.py   (needs preview/vendor/katex, i.e. one build.py run)
Writes assets/pics/fy5/rutiini-*.png (256 colours). No lesson file is changed. The answers or the method that the lesson figures
print are left out: the graph has no T and A arrows, the string shows one mode without its condition."""
import importlib.util, io, math, pathlib, sys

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


def graph():
    m = module("fy5-7")
    return m.sine_graph("rutiini-fy57", "Kuvaaja", 4.0, 0.80, 2.0, 0.2, 0.4, 6.0, 1.0, 2.0, height=360, tend=1.98)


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


EN = {"nyppyla-huippu": {"nyppylän huippu": "top of a hump"}, "nyppyla-notko": {"notkon pohja": "bottom of a dip"},
      "lankku": {"lankku": "plank"}, "kaiku": {"geeli": "gel", "rasva": "fat", "lihas": "muscle", "luu": "bone", "pulssi": "pulse", "kaiut": "echoes"}}
# name: (svg, crop box as shares of the drawing (left, top, right, bottom))
PICS = {"lankku": (lambda: figure("fy5-2", "lankku"), (0, 0, 1, 1)),
        "nyppyla-huippu": (lambda: figure("fy5-4", "nyppyla"), (0, 0, 0.495, 0.37)),
        "nyppyla-notko": (lambda: figure("fy5-4", "nyppyla"), (0.505, 0, 1, 0.37)),
        "kuvaaja": (graph, (0, 0, 1, 1)),
        "valokuva": (lambda: figure("fy5-10", "valokuva"), (0, 0, 1, 1)),
        "kieli2": (lambda: string_mode(2), (0, 0, 1, 1)),
        "kieli3": (lambda: string_mode(3), (0, 0, 1, 1)),
        "kartio": (lambda: figure("fy5-15", "kartio"), (0, 0, 1, 1)),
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
            for lang in ("fi", "en") if name in EN else ("fi",):
                s = svg()
                if lang == "en":
                    for fi, en in EN[name].items():
                        old = "\\text{" + fi + "}"
                        assert old in s, (name, fi)
                        s = s.replace(old, "\\text{" + en + "}")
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
                path = out_dir / f"rutiini-{name}{'.en' if lang == 'en' else ''}.png"
                img.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(path, optimize=True)
                print(path.name, img.size, path.stat().st_size)
        tmp.unlink()
        browser.close()


if __name__ == "__main__":
    main()
