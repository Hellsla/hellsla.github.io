"""One-off: draws the two students of fy10-hissi's opening picture again (work queue 117.10). The old figures are painted
over with the background of the same row, the new ones (lessons/FY10/people.py) are drawn on top; the picture otherwise
stays. Input: the old picture file (from git), output: the new one. Needs Pillow and Node's Playwright.
    python3 hissi_hero.py <old.webp> <new.webp>"""
import base64, io, pathlib, subprocess, sys, tempfile
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lessons" / "FY10"))
import people

old, new = sys.argv[1], sys.argv[2]
im = Image.open(old).convert("RGB")


def erase(x0, y0, x1, y1, ref):
    for y in range(y0, y1):
        c = im.getpixel((ref, y))
        for x in range(x0, x1): im.putpixel((x, y), c)


erase(130, 425, 209, 584, 120)      # the student at the foot of the stairs
erase(207, 500, 227, 576, 120)      # the old hand and ruler (the ruler is drawn again below)
erase(712, 298, 788, 459, 700)      # the student in the lift
buf = io.BytesIO(); im.save(buf, "PNG")
W, H = im.size
ruler = ('<rect x="212" y="550" width="13" height="27" fill="#ffe8a3" stroke="#1f2a37" stroke-width="2.5"/>'
         + "".join(f'<path d="M212,{y} h5" stroke="#1f2a37" stroke-width="1.5"/>' for y in range(555, 575, 5)))
body = (ruler + people.front(748, 462, 127, people.look(skin="light", hair="brown", style="bob", shirt="blue"), outline=1.9)
        + people.side(175, 580, 148, people.look(skin="tan", hair="black", style="short", shirt="green"), lean=35, drop=80,
                      arm=((-2, -368), (56, -302), (128, -256), 40),
                      legs=[((-26, -176), (44, -118), (-16, -26)), ((-10, -176), (66, -126), (40, -26))], outline=1.9))
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<image href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" width="{W}" height="{H}"/>{body}</svg>')
with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    (d / "a.svg").write_text(svg)
    (d / "s.js").write_text("const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();"
                            f"const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.setContent('<body style=\"margin:0\">'+fs.readFileSync(process.argv[2],'utf8'));"
                            "await p.screenshot({path:process.argv[3]});await b.close();})();")
    subprocess.run(["node", str(d / "s.js"), str(d / "a.svg"), str(d / "a.png")], check=True)
    Image.open(d / "a.png").convert("RGB").save(new, "WEBP", quality=90, method=6)
