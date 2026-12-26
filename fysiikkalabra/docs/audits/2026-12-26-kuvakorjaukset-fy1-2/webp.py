"""WebP edits of the 2026-12-26 figure corrections (FY1, FY2): only the pixels a finding needs are changed, the rest of
each picture stays as it was. Run from fysiikkalabra/ on the pictures of origin/main: `python <this file> <name> …`."""
import io
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageChops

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


def paper_stack():
    """The reading line leaves the stack's front top edge, and the ruler's zero is the table top: 24 marks."""
    im = original("assets/pics/fy1/fy1-3-paper-stack.webp")
    src = im.copy()
    d = ImageDraw.Draw(im)
    bg = src.getpixel((1199, 500))
    d.rectangle((1182, 355, 1207, 366), fill=bg)                  # the old line from the back corner
    wood = lambda y: src.getpixel((1262, y))
    for y in range(150, 744): d.line((1216, y, 1250, y), fill=wood(y))  # the old marks
    ink = src.getpixel((1213, 500))

    def paint(dr, s):
        for k in range(1, 45):                                    # zero on the table top (y 747), 24 marks to the front edge
            y = 747 - k * (747 - 428) / 24
            x = 1245 if k % 10 == 0 else 1233 if k % 5 == 0 else 1225
            dr.line(s(1214, y, x, y), fill=ink, width=4 * SS)
        for x in range(1068, 1212, 26):                           # dashed, from the front top edge to the ruler
            dr.line(s(x, 428, min(x + 15, 1212), 428), fill=ink, width=4 * SS)
    return draw(im, paint)


def light_gates():
    """The gates seen from the front, each half on its own rod: the body falls between them and nothing crosses its path."""
    im = original("assets/pics/fy1/fy1-6-light-gates.webp")
    src = im.copy()
    bg = src.getpixel((900, 250))
    d = ImageDraw.Draw(im)
    d.rectangle((596, 368, 995, 808), fill=bg)                    # the old gates and cables (the left arms stay)
    d.rectangle((596, 808, 950, 942), fill=bg)                    # (the timer box starts below, at the right)
    corner = src.crop((1219, 800, 1269, 850))                     # the box's top left corner: the right one mirrored
    im.paste(corner.transpose(Image.FLIP_LEFT_RIGHT), (951, 800))
    gate, ink, red = src.getpixel((630, 390)), src.getpixel((700, 377)), (224, 49, 49)

    def cables(dr, s):
        for y0, y1 in ((490, 858), (816, 890)):
            x = 902 if y0 < 600 else 930
            dr.line(s(844, y0, x, y0, x, y1, 962, y1), fill=ink, width=5 * SS, joint="curve")
    im = draw(im, cables)
    im.paste(src.crop((348, 396, 392, 800)).resize((24, 590), Image.LANCZOS), (864, 368))     # the second rod
    im.paste(src.crop((194, 944, 570, 992)).resize((150, 48), Image.LANCZOS), (801, 944))     # and its foot
    arm = src.crop((420, 428, 590, 461)).resize((22, 33), Image.LANCZOS)
    for y in (428, 754):
        im.paste(arm, (846, y))

    def paint(dr, s):
        for dy in (0, 326):
            dr.rectangle(s(596, 376 + dy, 669, 511 + dy), fill=ink)        # left half (emitter)
            dr.rectangle(s(600, 380 + dy, 665, 507 + dy), fill=gate)
            dr.rectangle(s(774, 376 + dy, 848, 511 + dy), fill=ink)        # right half (receiver)
            dr.rectangle(s(778, 380 + dy, 844, 507 + dy), fill=gate)
            for x in range(676, 772, 22):
                dr.line(s(x, 443 + dy, min(x + 13, 772), 443 + dy), fill=red, width=5 * SS)
            dr.ellipse(s(658, 433 + dy, 678, 453 + dy), fill=(255, 212, 59))
            dr.ellipse(s(764, 433 + dy, 784, 453 + dy), fill=(255, 212, 59))
            dr.ellipse(s(769, 438 + dy, 779, 448 + dy), fill=ink)
    return draw(im, paint)


def displacement():
    """V2 is 60 ml (not 70), the difference 20 ml, and the stone is big enough to raise the water that much."""
    im = original("assets/pics/fy1/fy1-7-displacement.webp")
    src = im.copy()
    d = ImageDraw.Draw(im)
    bg, glass = src.getpixel((1300, 400)), src.getpixel((860, 250))
    d.rectangle((961, 312, 1052, 390), fill=bg)                   # the old top dashed line and cap at 70 ml
    d.rectangle((774, 320, 950, 832), fill=glass)
    for y in range(404, 833):                                     # the water from 60 ml down, in the same gradient
        y0 = round(331 + (y - 404) / (832 - 404) * (832 - 331))
        if 540 <= y0 <= 551: y0 = 539
        d.line((774, y, 950, y), fill=src.getpixel((780, y0)))
    d.rectangle((774, 398, 950, 403), fill=src.getpixel((862, 327)))
    im.paste(src.crop((961, 318, 1052, 335)), (961, 391))         # the dashed line and the bracket's top cap at 60 ml
    im.paste(src.crop((947, 290, 964, 318)), (947, 312))         # the wall where the old dashed line crossed it
    ink, grey = (36, 44, 50), src.getpixel((860, 780))

    def paint(dr, s):
        stone = s(800, 826, 790, 790, 793, 700, 788, 650, 806, 598, 838, 566, 874, 560, 908, 582, 930, 634, 934, 700,
                  938, 768, 926, 814, 896, 828, 848, 824)
        pts = [stone[i:i + 2] for i in range(0, len(stone), 2)]
        ring = []
        for i in range(len(pts)):                                 # a smooth closed outline through the points
            p0, p1, p2, p3 = (pts[(i + k - 1) % len(pts)] for k in range(4))
            for n in range(12):
                t = n / 12
                ring.append(tuple(0.5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                         + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
        dr.polygon(ring, fill=grey)
        dr.line(ring + ring[:3], fill=ink, width=6 * SS, joint="curve")
        for x in range(771, 950, 23):                             # the 40 ml line in front of the glass
            dr.line(s(x, 545, min(x + 12, 950), 545), fill=(108, 113, 122), width=3 * SS)
    return draw(im, paint)


def energian_muuttuminen():
    """The incoming arrow is as wide (32 units) as the two outgoing ones together (8 + 24)."""
    im = original("assets/pics/fy2/fy2-1-energian-muuttuminen.webp")
    colour = im.getpixel((500, 330))

    def paint(dr, s):
        dr.polygon(s(404, 287, 627, 287, 627, 260, 702, 329.5, 627, 399, 627, 372, 404, 372), fill=colour)
    return draw(im, paint)


def _bez(*p):
    """Points along a chain of quadratic curves: start, control, end, control, end, ..."""
    out = []
    for i in range(0, len(p) - 1, 2):
        a, b, c = p[i], p[i + 1], p[i + 2]
        out += [tuple((1 - t) ** 2 * a[j] + 2 * (1 - t) * t * b[j] + t * t * c[j] for j in (0, 1)) for t in (k / 30 for k in range(31))]
    return out


def hero():
    """The two fires are the same size: the picture must not say which of the two gives more energy."""
    im = original("assets/pics/fy2/fy2-5-hero.webp")
    bg, wall, mortar = im.getpixel((1560, 100)), im.getpixel((1560, 285)), im.getpixel((1560, 255))
    # the tiled wall as it is without a fire: 4 px joints, rows 59.7 px high, joints 106.7 px apart, every other row shifted by half
    clean = Image.new("RGB", (im.width * SS, im.height * SS), bg)
    d = ImageDraw.Draw(clean)
    d.rectangle((0, 254 * SS, clean.width, 560 * SS), fill=wall)
    for r in range(5):
        y = 253.8 + 59.7 * r
        d.rectangle((0, y * SS, clean.width, (y + 4) * SS), fill=mortar)
        x0 = 1258.8 if r % 2 == 0 else 1205.6
        for k in range(-4, 13):
            x = x0 - 106.67 * k
            d.rectangle((x * SS, (y + 4) * SS, (x + 3.6) * SS, (y + 59.7) * SS), fill=mortar)
    clean = clean.resize(im.size, Image.LANCZOS)
    mask = Image.new("L", im.size, 0)
    m = ImageDraw.Draw(mask)
    m.polygon((452, 140, 846, 140, 846, 247, 847, 247, 847, 327, 805, 327, 805, 408, 761, 408, 761, 463, 452, 463), fill=255)
    m.rectangle((1225, 255, 1530, 465), fill=255)
    m.rectangle((452, 463, 760, 465), fill=255)                   # the old flame's foot along the rim of the bowl
    m.rectangle((761, 404, 790, 463), fill=255)                   # the glow beside the lowest log's round end
    m.ellipse((761, 408, 819, 490), fill=0)
    im.paste(clean, (0, 0), mask)
    sc = 0.72
    W, H = im.width, im.height
    for cx in (630, 1377):
        base = 466
        glow = Image.new("L", (W, H), 0)
        g = ImageDraw.Draw(glow)
        R, cy = 215 * sc, base - 120 * sc
        for k in range(60):                                       # a soft orange glow round the flame
            r = R * (1 - k / 60)
            g.ellipse((cx - r, cy - r, cx + r, cy + r), fill=int(255 * min(1.0, (k / 60) * 1.75)))
        glow.paste(0, (0, 466, W, H))
        im.paste(Image.new("RGB", (W, H), (251, 126, 44)), (0, 0), glow)
        P = lambda x, y: ((cx + x * sc) * SS, (base + y * sc) * SS)
        outer = _bez(P(-93, 0), P(-133, -147), P(-19, -307), P(-5, -173), P(45, -200), P(133, -93), P(93, 0))
        inner = _bez(P(-48, 0), P(-62, -82), P(0, -168), P(62, -68), P(48, 0))
        big = im.resize((W * SS, H * SS), Image.BICUBIC)
        grad = Image.new("RGB", (1, H * SS))
        top, bot = (base - 300 * sc) * SS, base * SS
        for y in range(H * SS):
            t = min(1.0, max(0.0, (y - top) / (bot - top)))
            grad.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip((255, 196, 116), (249, 108, 12))))
        fm = Image.new("L", big.size, 0)
        ImageDraw.Draw(fm).polygon(outer, fill=255)
        big.paste(grad.resize(big.size), (0, 0), fm)
        d = ImageDraw.Draw(big)
        d.line(outer, fill=(34, 38, 44), width=4 * SS, joint="curve")
        d.polygon(inner, fill=(254, 199, 118))
        x0, x1, y0 = int(cx - 150), int(cx + 150), int(base - 330 * sc)
        part = big.crop((x0 * SS, y0 * SS, x1 * SS, 465 * SS)).resize((x1 - x0, 465 - y0), Image.LANCZOS)
        fm2 = fm.copy()
        ImageDraw.Draw(fm2).line(outer, fill=255, width=6 * SS)
        fm2 = fm2.crop((x0 * SS, y0 * SS, x1 * SS, 465 * SS)).resize((x1 - x0, 465 - y0), Image.LANCZOS)
        im.paste(part, (x0, y0), fm2)
    return im


# ------------------------------------------------------------------ step 3: the small findings
def eclipse():
    """The prominence is on the Sun, behind the Moon: only the part past the edge of the disc shows."""
    im = original("assets/pics/fy1/fy1-1-eclipse.webp")
    cx, cy, R = 878.75, 334.5, 116
    mirror = im.transpose(Image.FLIP_LEFT_RIGHT)                  # the corona is the same on the other side
    mask = Image.new("L", im.size, 0)
    ImageDraw.Draw(mask).ellipse((945, 241, 969, 265), fill=255)
    im.paste(mirror.transform(im.size, Image.AFFINE, (1, 0, im.width - 1 - 2 * cx, 0, 1, 0)), (0, 0), mask)
    big = im.resize((im.width * SS, im.height * SS), Image.BICUBIC)
    dot = Image.new("L", big.size, 0)
    d = ImageDraw.Draw(dot)
    px, py = cx + 85, cy - 85
    d.ellipse([v * SS for v in (px - 9.5, py - 9.5, px + 9.5, py + 9.5)], fill=255)
    d.ellipse([v * SS for v in (cx - R, cy - R, cx + R, cy + R)], fill=0)
    big.paste((255, 143, 107), (0, 0), dot)
    moon = Image.new("L", big.size, 0)                            # the disc's edge, redrawn where the old dot was
    d = ImageDraw.Draw(moon)
    d.ellipse([v * SS for v in (cx - R, cy - R, cx + R, cy + R)], fill=255)
    patch = Image.new("L", big.size, 0)
    ImageDraw.Draw(patch).ellipse([v * SS for v in (944, 240, 970, 266)], fill=255)
    patch.paste(0, (0, 0), Image.eval(moon, lambda v: 255 - v))
    big.paste(original("assets/pics/fy1/fy1-1-eclipse.webp").getpixel((878, 334)), (0, 0), patch)
    return big.resize(im.size, Image.LANCZOS)


def tap_bucket():
    """The stream of water reaches the surface inside the bucket."""
    im = original("assets/pics/fy1/fy1-2-tap-bucket.webp")
    src = im.copy()

    def paint(dr, s):
        dr.polygon(s(846, 550, 878, 550, 874, 646, 850, 646), fill=src.getpixel((868, 500)) + (225,))
        dr.line(s(856, 556, 858, 640), fill=(255, 255, 255, 170), width=4 * SS)
    out = draw(im, paint)
    keep = src.convert("L").point(lambda v: 255 if v < 110 else 0)   # the rim's outline stays in front
    out.paste(src, (0, 0), keep)
    return out


def spring_masses():
    """The spare weights stand on the table."""
    im = original("assets/pics/fy1/fy1-4-spring-masses.webp")
    part = im.crop((972, 660, 1364, 782))
    im.paste(im.crop((972, 500, 1364, 622)), (972, 660))          # plain wall of the same size
    im.paste(part, (972, 660 + 33))
    return im


def cylinders_read():
    """The metal body is as big as the 10 ml the readings give."""
    im = original("assets/pics/fy1/fy1-7-cylinders-read.webp")
    body = im.crop((975, 819, 1074, 918))
    im.paste(body.resize((144, 144), Image.LANCZOS), (953, 774))
    return im


def sinker():
    """No float that could not carry the weight: the line comes straight from above and holds it."""
    im = original("assets/pics/fy1/fy1-7-sinker.webp")
    src = im.copy()
    x0, x1 = 455, 1000                                            # clean columns on both sides of the float and line

    def edge(x):                                                  # the hill's top, to a fraction of a pixel
        sky, green = src.getpixel((x, 230)), src.getpixel((x, 300))
        k = max(range(3), key=lambda i: abs(sky[i] - green[i]))
        return 230 + sum(min(max((src.getpixel((x, y))[k] - green[k]) / (sky[k] - green[k]), 0), 1) for y in range(230, 300))
    e0, e1 = edge(x0), edge(x1)
    m0, m1 = (edge(x0) - edge(x0 - 30)) / 30 * (x1 - x0), (edge(x1 + 30) - edge(x1)) / 30 * (x1 - x0)
    mix = lambda a, b, t: tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    for x in range(x0 + 1, x1):
        t = (x - x0) / (x1 - x0)
        top = ((2 * t ** 3 - 3 * t * t + 1) * e0 + (t ** 3 - 2 * t * t + t) * m0
               + (3 * t * t - 2 * t ** 3) * e1 + (t ** 3 - t * t) * m1)
        green = mix(src.getpixel((x0, 300)), src.getpixel((x1, 300)), t)
        for y in range(0, 420 if x >= 740 else 308):              # (the left ripple starts lower down)
            flat = mix(src.getpixel((x0, y)), src.getpixel((x1, y)), t)
            if 230 <= y < 300:
                sky = mix(src.getpixel((x0, 230)), src.getpixel((x1, 230)), t)
                flat = mix(sky, green, min(max(y + 1 - top, 0), 1))
            im.putpixel((x, y), flat)
    colour = src.getpixel((800, 700))
    return draw(im, lambda d, s: d.line(s(800, 0, 800, 576), fill=colour, width=4 * SS))


def ramp_ball():
    """The stopwatch is running (3 s of 60), as the ball is already half way down."""
    im = original("assets/pics/fy1/fy1-8-ramp-ball.webp")
    d = ImageDraw.Draw(im)
    face = im.getpixel((1286, 260))
    red = im.getpixel((1305, 250))
    d.rectangle((1299, 206, 1311, 278), fill=face)
    a = math.radians(18)

    def paint(dr, s):
        dr.line(s(1305, 286, 1305 + 66 * math.sin(a), 286 - 66 * math.cos(a)), fill=red, width=6 * SS)
        dr.ellipse(s(1297, 278, 1313, 294), fill=(30, 40, 52))
    return draw(im, paint)


def ketju():
    """The surroundings are the end of the chain: no heat arrow from them to them. The energy arrows stop before the oats and the wheel."""
    im = original("assets/pics/fy2/fy2-2-ketju.webp")
    bg, colour = im.getpixel((1480, 700)), im.getpixel((390, 281))
    d = ImageDraw.Draw(im)
    d.rectangle((1320, 610, 1420, 800), fill=bg)
    arrow = lambda x0, x1: (x0, 263, x1 - 58, 263, x1 - 58, 242, x1, 281.5, x1 - 58, 321, x1 - 58, 300, x0, 300)
    starts = (355, 741, 1127)
    for x0 in starts:
        old = arrow(x0, x0 + 124)
        d.polygon(old, fill=bg)
        d.line(old + old[:2], fill=bg, width=5)
    d.rectangle((450, 250, 479, 327), fill=bg)
    box = (457, 249, 484, 318)                                     # the left ear the arrow lay over: the same as the one above it
    im.paste(ImageChops.darker(im.crop(box), im.crop((457, 186, 484, 255))), box[:2])
    d.arc((838, 241, 982, 385), 95, 265, fill=bg, width=20)        # the rear wheel's left half, drawn again in one piece
    def paint(dr, s):
        dr.arc(s(842.5, 245.5, 977.5, 380), 93, 267, fill=(16, 30, 42), width=9 * SS)     # the rear wheel behind the old tip
        for x0 in starts:
            dr.polygon(s(*arrow(x0, x0 + 97)), fill=colour)
    return draw(im, paint)


def heating_pipes():
    """The horizontal district heating pipes join the vertical ones at the house."""
    im = original("assets/pics/fy2/fy2-7-hero.webp")
    red, blue = im.getpixel((600, 640)), im.getpixel((600, 733))

    def paint(dr, s):
        for x0, x1, y, h, colour in ((1290, 1349, 630, 21, red), (1358, 1418, 724, 20, blue)):
            dr.rectangle(s(x0, y - 2.5, x1 + 2.5, y + h + 2.5), fill=(20, 36, 40))
            dr.rectangle(s(x0, y, x1, y + h), fill=colour)
    return draw(im, paint)


PICS = {"eclipse": ("assets/pics/fy1/fy1-1-eclipse.webp", eclipse),
        "tap-bucket": ("assets/pics/fy1/fy1-2-tap-bucket.webp", tap_bucket),
        "spring-masses": ("assets/pics/fy1/fy1-4-spring-masses.webp", spring_masses),
        "cylinders-read": ("assets/pics/fy1/fy1-7-cylinders-read.webp", cylinders_read),
        "sinker": ("assets/pics/fy1/fy1-7-sinker.webp", sinker),
        "ramp-ball": ("assets/pics/fy1/fy1-8-ramp-ball.webp", ramp_ball),
        "ketju": ("assets/pics/fy2/fy2-2-ketju.webp", ketju),
        "heating-pipes": ("assets/pics/fy2/fy2-7-hero.webp", heating_pipes),
        "hero": ("assets/pics/fy2/fy2-5-hero.webp", hero),
        "energian": ("assets/pics/fy2/fy2-1-energian-muuttuminen.webp", energian_muuttuminen),
        "displacement": ("assets/pics/fy1/fy1-7-displacement.webp", displacement),
        "grid": ("assets/pics/fy2/fy2-7-grid.webp", grid),
        "paper-stack": ("assets/pics/fy1/fy1-3-paper-stack.webp", paper_stack),
        "light-gates": ("assets/pics/fy1/fy1-6-light-gates.webp", light_gates)}

if __name__ == "__main__":
    for name in sys.argv[1:]:
        path, fn = PICS[name]
        fn().save(path, "WEBP", quality=92, method=6)
        print("wrote", path)
