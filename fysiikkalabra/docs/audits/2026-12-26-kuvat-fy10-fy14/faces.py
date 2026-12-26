"""One-off: gives the people of six raster opening pictures the detailed style (work queue 117.10): a new head with a
face and shaped hair on the old head, the same skin tone on the neck and hands, finger lines, a collar, soles and laces
(lessons/FY10/people.py). Nothing else in a picture changes. Needs Pillow and Node's Playwright.
    python3 faces.py <folder with the old <name>.webp files> <folder for the new ones>"""
import base64, io, json, pathlib, subprocess, sys, tempfile
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "lessons" / "FY10"))
import people

OLD_SKIN = (251, 223, 174)
people.SKIN["pale"] = ("#fbdfae", "#eccb98")
O = people.OUT

# head: (x, y, r of the old head, facing, hair, style, skin, mouth); neck: (x, y of its foot); collar; hands: (x, y);
# shoes: (x, y, tilt)
# erase: (x, y, r, lowest y, background x) removes an old head that is bigger than the new one
def P(head, neck=None, hands=(), shoes=(), collar=True, erase=None):
    return dict(head=head, neck=neck, hands=hands, shoes=shoes, collar=collar, erase=erase)
PICS = {
 "fy14-fotoni-hero": [
    P((579, 385, 49, 1, "brown", "pony", "pale", "smile"), (596, 462), [(626, 533)], collar=False, erase=(594, 384, 66, 440, 525)),
    P((1135, 381, 58, -1, "black", "curly", "brown", "smile"), (1157, 448), [(1029, 513), (1131, 513)])],
 "fy14-fr-bonjour-hero": [
    P((855, 417, 41, 1, "brown", "short", "pale", "open"), (853, 470), [(850, 515), (946, 475)], [(828, 745, 0), (884, 745, 0)]),
    P((1122, 417, 41, -1, "blond", "bob", "pale", "smile"), (1124, 470), [(1029, 475), (1177, 602)], [(1099, 744, 0), (1154, 744, 0)])],
 "fy14-fr-cafe-hero": [
    P((525, 499, 39, 1, "black", "crop", "tan", "smile"), (517, 547), [(541, 575), (596, 613)], [(557, 770, 0)]),
    P((839, 503, 39, -1, "auburn", "pony", "pale", "open"), (842, 553), [(807, 576), (795, 614)], [(817, 770, 0)]),
    P((1103, 420, 35, -1, "black", "short", "pale", "smile"), None, [(1157, 606)], [(1024, 766, 0), (1149, 752, -35)],
      collar=False, erase=(1092, 418, 46, 455, 1146))],
 "fy14-fr-cadarache-hero": [
    P((281, 446, 39, 1, "blond", "pony", "pale", "smile"), (283, 492), [(285, 537), (332, 616)], [(256, 752, 0), (314, 752, 0)]),
    P((567, 448, 39, 1, "black", "curly", "brown", "open"), (566, 493), [(517, 617), (684, 506)], [(537, 752, 0), (607, 751, 0)])],
 "fy14-fr-nombres-hero": [
    P((709, 378, 40, 1, "grey", "bob", "pale", "smile"), (707, 430), [(811, 456)]),
    P((1270, 416, 43, -1, "brown", "curly", "tan", "open"), (1270, 468), [(1187, 523), (1342, 599)], [(1221, 771, 0), (1307, 771, 0)])],
}


def recolour(im, x, y, r, skin):
    """The old skin around (x, y), out to its dark outline, becomes the new tone.
    A flood fill, so sand of nearly the same colour outside the outline stays; the light
    antialias pixels along the outline are tinted by the same ratio."""
    new = tuple(int(people.SKIN[skin][0][i:i + 2], 16) for i in (1, 3, 5))
    near = lambda i, j: (i - x) ** 2 + (j - y) ** 2 <= r * r
    def light(q):  # old skin, or old skin blended towards the outline
        k = sum(q) / sum(OLD_SKIN)
        return k > 0.45 and all(abs(c - k * o) < 26 for c, o in zip(q, OLD_SKIN))
    seen, todo = set(), [(x + i, y + j) for i in range(-8, 9) for j in range(-8, 9)
                         if light(im.getpixel((x + i, y + j)))]
    while todo:
        i, j = todo.pop()
        if (i, j) in seen or not near(i, j):
            continue
        q = im.getpixel((i, j))
        if not light(q):
            continue
        seen.add((i, j))
        todo += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    for _ in range(2):  # compression specks: pixels with skin on most sides
        seen |= {(i, j) for i in range(x - r, x + r + 1) for j in range(y - r, y + r + 1)
                 if (i, j) not in seen and near(i, j) and sum(im.getpixel((i, j))) > 300
                 and sum((i + a, j + b) in seen for a in (-1, 0, 1) for b in (-1, 0, 1)) >= 4}
    for i, j in seen:
        k = min(1.0, sum(im.getpixel((i, j))) / sum(OLD_SKIN))
        im.putpixel((i, j), tuple(round(k * c) for c in new))


def overlay(p):
    x, y, r, face, hair, style, skin, mouth = p["head"]
    lk = people.look(skin=skin, hair=hair, style=style)
    k = r / 37.0
    g = ""
    if p["neck"] and p["collar"]:
        nx, ny = p["neck"]
        g += (people._p(f"M{nx-13},{ny-5} L{nx-1},{ny+6} L{nx-11},{ny+15} L{nx-21},{ny+1} Z", "#ffffff", 3)
              + people._p(f"M{nx+13},{ny-5} L{nx+1},{ny+6} L{nx+11},{ny+15} L{nx+21},{ny+1} Z", "#ffffff", 3))
    g += f'<g transform="translate({x},{y + 2}) scale({face * k:.3f},{k:.3f})">{people.head_profile(lk, 3.6 / k, mouth)}</g>'
    for hx, hy in p["hands"]:
        g += people._line(f"M{hx-7},{hy-11} Q{hx+4},{hy-6} {hx-2},{hy+2} M{hx+4},{hy-1} L{hx+13},{hy-1} M{hx+2},{hy+6} L{hx+11},{hy+7}", 2.6)
    for sx, sy, tilt in p["shoes"]:
        g += (f'<g transform="translate({sx},{sy}) rotate({tilt})">'
              + people._p("M-24,3 Q0,7 24,3 Q27,11 18,12 L-17,12 Q-27,11 -24,3 Z", people.SOLE, 3)
              + people._line("M-7,-7 L5,-7 M-5,-2 L7,-2", 2, people.SOLE) + "</g>")
    return g


def erase(im, x, y, r, low, bg):
    """The old head inside a circle becomes the background of the same row (taken at column bg)."""
    for j in range(y - r, low + 1):
        c = im.getpixel((bg, j))
        for i in range(x - r, x + r + 1):
            if (i - x) ** 2 + (j - y) ** 2 <= r * r:
                im.putpixel((i, j), c)


def muotokerroin(im):
    """The whole head is new (a profile turned to the left, like the other figures); the neck keeps the old skin."""
    skin = "#%02x%02x%02x" % im.getpixel((1326, 255))
    people.SKIN["peach"] = (skin, skin)
    bg = im.getpixel((1270, 260))
    for j in range(205, 303):
        for i in range(1294, 1402):
            im.putpixel((i, j), bg)
    lk = people.look(skin="peach", hair="black", style="short")
    k = 1.12
    return (people._p("M1335,284 L1366,278 L1370,308 L1338,312 Z", skin, 3.5)
            + f'<g transform="translate(1346,258) scale({-k},{k})">{people.head_profile(lk, 3.6 / k, "smile")}</g>')


def main(old, out):
    old, out = pathlib.Path(old), pathlib.Path(out)
    jobs = []
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)
        for name in [*PICS, "fy10-muotokerroin-hero"]:
            im = Image.open(old / f"{name}.webp").convert("RGB")
            for p in PICS.get(name, []):
                if p["erase"]: erase(im, *p["erase"])
                if name == "fy14-fotoni-hero" and p["erase"]:  # the old chin line, below the circle
                    for j in range(424, 452):
                        for i in range(608, 654):
                            im.putpixel((i, j), im.getpixel((525, j)))
                skin = p["head"][6]
                if skin != "pale":
                    for hx, hy in p["hands"]: recolour(im, hx, hy, 24, skin)
                    if p["neck"]: recolour(im, p["neck"][0], p["neck"][1] - 10, 12, skin)
            body = muotokerroin(im) if name not in PICS else "".join(overlay(p) for p in PICS[name])
            buf = io.BytesIO(); im.save(buf, "PNG"); W, H = im.size
            (d / f"{name}.svg").write_text(
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                f'<image href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}" width="{W}" height="{H}"/>{body}</svg>')
            jobs.append((name, W, H))
        (d / "s.js").write_text("const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();"
            f"for(const [n,w,h] of {json.dumps(jobs)}){{const p=await b.newPage({{viewport:{{width:w,height:h}}}});"
            f"await p.setContent('<body style=\"margin:0\">'+fs.readFileSync('{d}/'+n+'.svg','utf8'));await p.screenshot({{path:'{d}/'+n+'.png'}});await p.close();}}await b.close();}})();")
        subprocess.run(["node", str(d / "s.js")], check=True)
        for name, _, _ in jobs:
            Image.open(d / f"{name}.png").convert("RGB").save(out / f"{name}.webp", "WEBP", quality=90, method=6)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
