"""WebP edits of the 2026-12-26 figure corrections (FY1, FY2): only the pixels a finding needs are changed, the rest of
each picture stays as it was. Run from fysiikkalabra/ on the pictures of origin/main: `python <this file> <name> …`."""
import io, subprocess, sys
from PIL import Image, ImageDraw

SS = 4                                   # lines are drawn four times larger and scaled down (antialiasing)
INK = (30, 39, 50)


def original(path):
    blob = subprocess.run(["git", "show", f"origin/main:fysiikkalabra/{path}"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(blob)).convert("RGB")


def draw(im, paint):
    """paint(draw, s) draws in the picture's own pixels; s() scales a coordinate list."""
    big = im.resize((im.width * SS, im.height * SS), Image.BICUBIC)
    mask = Image.new("RGBA", big.size, (0, 0, 0, 0))
    paint(ImageDraw.Draw(mask), lambda *v: [a * SS for a in v])
    over = mask.resize(im.size, Image.LANCZOS)
    out = im.convert("RGBA"); out.alpha_composite(over)
    return out.convert("RGB")


def curve(d, s, a, b, sag, colour=INK, w=6):
    (x1, y1), (x2, y2) = a, b
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2 + 2 * sag
    r = w * SS / 2
    for i in range(1201):                       # a round pen stamped along the quadratic curve: an even edge
        t = i / 1200
        x, y = s((1 - t) ** 2 * x1 + 2 * (1 - t) * t * cx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * cy + t * t * y2)
        d.ellipse([x - r, y - r, x + r, y + r], fill=colour)


def grid():
    im = original("assets/pics/fy2/fy2-7-grid.webp")
    src = im.copy()
    bg = src.getpixel((800, 100))
    d = ImageDraw.Draw(im)
    # 1. the old wires, the station's bus bar and the house wire are cleared
    for box in ((299, 346, 450, 465), (451, 346, 985, 382), (551, 382, 700, 386), (850, 382, 932, 440), (932, 395, 1103, 446),
                (1327, 418, 1372, 470)):
        d.rectangle(box, fill=bg)
    d.polygon([(1372, 428), (1414, 428), (1372, 468)], fill=bg)   # the old wire above the roof
    for y in range(328, 463):                                     # the dashed leader of "muuntaja", without the old wire
        row = y - 62 if 392 <= y < 432 else y                     # three dash periods higher, where the wire crossed it
        im.paste(src.crop((353, row, 362, row + 1)), (353, y))

    def paint(d, s):
        for x0, x1 in ((437, 593), (709, 879)):                   # the cross arms
            d.rectangle(s(x0, 340.5, x1, 352), fill=INK)
        for a, b in (((497.6, 337), (488.9, 384)), ((530.4, 337), (539.6, 384)), ((783.4, 337), (774.2, 384)), ((816.8, 337), (825.6, 384))):
            d.line(s(*a, *b), fill=INK, width=7 * SS)             # the pylon legs where the old wires ran
        for x in (445.5, 581, 732.5, 869):                        # the insulators under the cross arms
            d.rectangle(s(x - 3.5, 348, x + 3.5, 366), fill=INK)
        # one circuit: plant -> transformer -> hanging from the insulators -> substation transformer -> 20 kV line
        d.line(s(296, 508, 326, 508), fill=INK, width=7 * SS)
        curve(d, s, (417, 470), (445.5, 366), 3)
        curve(d, s, (445.5, 366), (581, 366), 14)                 # jumper under the cross arm
        curve(d, s, (581, 366), (732.5, 366), 17)                 # the span between the pylons
        curve(d, s, (732.5, 366), (869, 366), 14)                 # jumper
        curve(d, s, (869, 366), (1024, 416), 14)
        for x in (1024, 1104):                                    # two bushings: 110–400 kV in, 20 kV out
            d.line(s(x, 449, x, 414), fill=INK, width=7 * SS)
            d.rectangle(s(x - 9, 409, x + 9, 416), fill=INK)
        # the pole transformer and its short 400 V line to the house
        d.line(s(1310, 414, 1310, 436), fill=INK, width=5 * SS)
        curve(d, s, (1350, 474), (1393, 494), 4, w=5)
    im = draw(im, paint)
    # the substation's two doors make way for the same transformer as at the plant
    inside = im.crop((998, 462, 1004, 555)).resize((117, 93), Image.BICUBIC)
    im.paste(inside, (1004, 462))
    box = src.crop((322, 465, 421, 562))
    edge = box.crop((0, 0, 14, box.height)).transpose(Image.FLIP_LEFT_RIGHT)
    box.paste(edge, (box.width - 14, 0))                          # the right edge without the old wire's stub
    im.paste(box, (1009, 465))
    # the pole transformer: the same box, smaller, on the second pole
    im.paste(box.resize((64, 63), Image.LANCZOS), (1290, 434))
    return im


PICS = {"grid": ("assets/pics/fy2/fy2-7-grid.webp", grid)}

if __name__ == "__main__":
    for name in sys.argv[1:]:
        path, fn = PICS[name]
        fn().save(path, "WEBP", quality=92, method=6)
        print("wrote", path)
