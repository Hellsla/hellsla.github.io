"""Makes the static pictures of the FY2 routine templates (work queue 101.1) from the lessons' own figure code.
Usage: python docs/audits/2026-12-22-rutiinit-fy2/kuvat.py   (needs preview/vendor/katex, i.e. one build.py run)
Writes assets/pics/fy2/rutiini-*.png (256-colour palette, <= 150 kB). No lesson file is changed; the energy-flow
picture is a new version of fy2-4/grid from the same geometry without the input value."""
import importlib.util, io, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from _browser import launch
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

SCALE = 1.5   # the SVG is 600 px wide on the page, 900 px in the file


def lesson_figures(lesson):
    spec = importlib.util.spec_from_file_location(f"fig_{lesson.replace('-', '_')}", ROOT / "lessons/FY2" / lesson / "figures.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.FIGURES


def svg(lesson, name):
    out = lesson_figures(lesson)[name]()
    if (lesson, name) == ("fy2-4", "grid"):
        # a language-neutral new version: no input value, and symbols in place of the Finnish words (the picture is shared by every language)
        for old, new in ((r"E_\text{o} = 240\,\text{J}", r"E_\text{o}"), (r"\text{liike-energia}", r"E_\text{a}"),
                         (r"\text{lämpö (häviöt)}", r"E_\text{h}")):
            assert old in out, old
            out = out.replace(old, new)
        for word in (r"sähkömoottori", r"sähkö", r"moottori"):
            out, k = re.subn(r"<foreignObject (?:(?!</foreignObject>).)*?\$\\text\{" + word + r"\}\$(?:</span>)?</div></foreignObject>", "", out, flags=re.S)
            assert k == 1, word
    return out


PICS = [("fy2-3", "graph-ab", "rutiini-teho-kuvaaja"), ("fy2-4", "grid", "rutiini-energiavirta"),
        ("fy2-5", "lampoarvot", "rutiini-lampoarvo"), ("fy2-7", "sankey", "rutiini-siirtohavio"),
        ("fy2-8", "emissions", "rutiini-co2")]


# the English versions (<name>.en.png, shown by the English page) of the pictures that have words: the same drawing with the words changed
EN = {"rutiini-lampoarvo": {"maakaasu": "natural gas", "bensiini": "petrol", "kivihiili": "coal", "puupelletti": "wood pellets", "polttopuu": "firewood", "turve": "peat"},
      "rutiini-siirtohavio": {"sähkö": "electricity", "kaukolämpö": "district heat"},
      "rutiini-co2": {"kivihiili": "coal", "maakaasu": "natural gas", "biomassa": "biomass", "aurinko": "solar", "vesivoima": "hydro", "ydinvoima": "nuclear",
                      "tuuli": "wind", "fossiilinen": "fossil", "muu": "other", "-ekv.": "-eq."}}


def english(text, words):
    for fi, en in words.items():
        old = "\\text{" + fi + "}"
        assert old in text, fi
        text = text.replace(old, "\\text{" + en + "}")
    return text


def crop(img, margin=12):
    """Trim the white edges, so the labels are as large as possible on a phone."""
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    return img.crop((max(box[0] - margin, 0), max(box[1] - margin, 0), min(box[2] + margin, img.width), min(box[3] + margin, img.height)))


def main():
    with sync_playwright() as pw:
        browser = launch(pw)
        page = browser.new_page(viewport={"width": 640, "height": 800}, device_scale_factor=SCALE)
        jobs = [(l, n, o, None) for l, n, o in PICS] + [(l, n, o + ".en", EN[o]) for l, n, o in PICS if o in EN]
        for lesson, name, out, words in jobs:
            css = (ROOT / "templates/site.css").read_text()
            html = (f"<!doctype html><meta charset='utf-8'><link rel='stylesheet' href='vendor/katex/katex.min.css'>"
                    f"<style>{css}</style><body style='margin:0;background:#fff'><div style='width:600px'>{english(svg(lesson, name), words) if words else svg(lesson, name)}</div>"
                    "<script src='vendor/katex/katex.min.js'></script><script src='vendor/katex/contrib/auto-render.min.js'></script>"
                    "<script>renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:true})</script>")
            tmp = ROOT / "preview" / "_rutiini_kuva.html"
            tmp.write_text(html, encoding="utf-8")
            page.goto(tmp.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(500)
            shot = page.locator("body > div > svg").screenshot()
            img = crop(Image.open(io.BytesIO(shot)).convert("RGB")).quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
            path = ROOT / "assets/pics/fy2" / f"{out}.png"
            img.save(path, optimize=True)
            print(out, img.size, path.stat().st_size)
        tmp.unlink()
        browser.close()


if __name__ == "__main__":
    main()
