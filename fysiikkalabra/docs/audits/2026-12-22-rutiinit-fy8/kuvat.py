"""Makes the static pictures of the FY8 routine templates (work queue 103.8) from the chapters' own figures.
Usage: python docs/audits/2026-12-22-rutiinit-fy8/kuvat.py   (needs preview/vendor/katex, i.e. one build.py run)
Writes assets/pics/fy8/rutiini-*.png (256-colour palette, <= 150 kB). No lesson file is changed; the figure is drawn as the chapter page draws it (figcat.py render)."""
import io, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from _browser import launch
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

SCALE = 1.5   # the SVG is 600 px wide on the page, 900 px in the file
PICS = [("fy8-3/levels-task", "rutiini-tasot"), ("fy8-6/ryhma", "rutiini-led"), ("fy8-13/vaimennus", "rutiini-betoni"),
        ("fy8-14/fdg", "rutiini-fdg"), ("fy8-12/tuntematon", "rutiini-vaimennus"), ("fy8-16/hubble-t", "rutiini-hubble")]


def svg(figure, lang):
    cmd = [sys.executable, "scripts/figcat.py", "render", figure] + (["--lang", lang] if lang else [])
    return subprocess.check_output(cmd, cwd=ROOT, text=True)


def crop(img, margin=12):
    """Trim the white edges, so the labels are as large as possible on a phone."""
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    return img.crop((max(box[0] - margin, 0), max(box[1] - margin, 0), min(box[2] + margin, img.width), min(box[3] + margin, img.height)))


def main():
    with sync_playwright() as pw:
        browser = launch(pw)
        page = browser.new_page(viewport={"width": 640, "height": 800}, device_scale_factor=SCALE)
        jobs = []
        for figure, out in PICS:
            fi, en = svg(figure, None), svg(figure, "en")
            if figure == "fy8-12/tuntematon":   # the axis of the lesson figure names only the unit; the routine picture also names the quantity
                fi, en = (t.replace(r"$\text{%s}\ /\ \text{min}$" % w, r"$I\ (\text{%s}/\text{min})$" % w) for t, w in ((fi, "pulssia"), (en, "pulses")))
            jobs += [(out, fi)] + ([(out + ".en", en)] if en != fi else [])
        for out, drawing in jobs:
            css = (ROOT / "templates/site.css").read_text()
            html = (f"<!doctype html><meta charset='utf-8'><link rel='stylesheet' href='vendor/katex/katex.min.css'>"
                    f"<style>{css}</style><body style='margin:0;background:#fff'><div style='width:600px'>{drawing}</div>"
                    "<script src='vendor/katex/katex.min.js'></script><script src='vendor/katex/contrib/auto-render.min.js'></script>"
                    "<script>renderMathInElement(document.body,{delimiters:[{left:'$',right:'$',display:false}],throwOnError:true})</script>")
            tmp = ROOT / "preview" / "_rutiini_kuva.html"
            tmp.write_text(html, encoding="utf-8")
            page.goto(tmp.as_uri())
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(500)
            shot = page.locator("body > div > svg").screenshot()
            img = crop(Image.open(io.BytesIO(shot)).convert("RGB")).quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
            path = ROOT / "assets/pics/fy8" / f"{out}.png"
            img.save(path, optimize=True)
            print(out, img.size, path.stat().st_size)
        tmp.unlink()
        browser.close()


if __name__ == "__main__":
    main()
