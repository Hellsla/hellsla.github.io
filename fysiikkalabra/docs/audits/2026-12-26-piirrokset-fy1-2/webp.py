"""The redrawn WebP pictures of work queue 117.9 (FY1, FY2). Run from fysiikkalabra/: `python <this file> [name …]`.
Every picture starts from the one of the branch this work is built on (BASE), so the script can be run again."""
import io, math, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageChops, ImageFilter

BASE = "808f85b820c462257ad8985d0980fbb86d8f4fe6"        # claude/kuvakorjaukset-fy1-2 (pull request 2159)
SS = 4
INK = (30, 39, 50)


def original(path):
    blob = subprocess.run(["git", "show", f"{BASE}:fysiikkalabra/{path}"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(blob)).convert("RGB")


def save(im, path):
    im.save(path, "WEBP", quality=90, method=6)
    print("wrote", path, im.size)


def mask_of(size, paint):
    """An antialiased mask: paint(draw, s) draws white shapes in the picture's pixels, s() scales coordinates."""
    big = Image.new("L", (size[0] * SS, size[1] * SS), 0)
    paint(ImageDraw.Draw(big), lambda *v: [a * SS for a in v])
    return big.resize(size, Image.LANCZOS)


def over(im, paint):
    """Draws an RGBA layer four times larger and lays it on the picture."""
    big = Image.new("RGBA", (im.width * SS, im.height * SS), (0, 0, 0, 0))
    paint(ImageDraw.Draw(big), lambda *v: [a * SS for a in v])
    out = im.convert("RGBA"); out.alpha_composite(big.resize(im.size, Image.LANCZOS))
    return out.convert("RGB")


def _ramp(path, board, support_x, support_y, table_y, extra, book_top, table_top, red_left):
    """The ramp rests on the corner of two books (the third, through which it ran, is gone) and its lower corner on the
    table. Everything that stands on the board moves with it (a vertical shear of at most 15 px over the whole length).
    board: its four corners (top left, top right, bottom right, bottom left); extra(draw, s): what stands on it."""
    im = original(path)
    bg = im.getpixel((800, 100))
    (x0, t0), (x1, t1), (_, b1), (_, b0) = board
    under = lambda x: b0 + (x - x0) * (b1 - b0) / (x1 - x0)

    def shape(d, s):
        d.polygon(s(x0 - 1, t0 - 1, x1 + 1, t1 - 1, x1 + 1, b1 + 1, x0 - 1, b0 + 1), fill=255)
        extra(d, s)
    layer = mask_of(im.size, shape)
    px = im.load()
    for y in range(int(t0) - 12, book_top - 2):               # no green of the removed book along the board
        for x in range(int(x0) - 6, int(support_x) + 30):
            r, g, b = px[x, y]
            if g > r + 18 and g > b + 8: px[x, y] = bg
    out = im.copy()
    # the green book's lower edge stuck out left of the red one
    ImageDraw.Draw(out).rectangle([int(x0) - 75, book_top - 20, red_left - 2, book_top + 2], fill=bg)
    # clear the board, what stands on it and the top book
    ImageDraw.Draw(out).rectangle([x0 - 75, 480, support_x + 20, book_top - 3], fill=bg)
    out.paste(bg, mask=layer.filter(ImageFilter.MaxFilter(13)))
    # the table where the old lower end stood in front of it: its rows are level, so they are copied from further left
    strip = (int(x1) - 190, table_top, int(x1) + 5, int(b1) + 7)
    out.paste(im.crop((strip[0] - 420, strip[1], strip[2] - 420, strip[3])), strip[:2])
    # move: new underside through the book corner and the table
    new = lambda x: support_y + (x - support_x) * (table_y - support_y) / (x1 - support_x)
    d0, d1 = new(x0) - under(x0), new(x1) - under(x1)
    k = (d1 - d0) / (x1 - x0)
    # output (x, y) samples input (x, y - d0 - k (x - x0))
    data = (1, 0, 0, -k, 1, -d0 + k * x0)
    moved = im.transform(im.size, Image.AFFINE, data, Image.BICUBIC)
    mm = layer.transform(im.size, Image.AFFINE, data, Image.BICUBIC)
    out.paste(moved, mask=mm)
    move = lambda x, y: (x, y + d0 + k * (x - x0))

    def edges(d, s):                                          # the board's two long edges, drawn anew: even lines
        for a, b in (((x0, b0 - 1.5), (x1, b1 - 1.5)),):
            d.line(s(*move(*a), *move(*b)), fill=INK, width=5 * SS)
        d.line(s(*move(x0, t0 + 1.5), *move(x1, t1 + 1.5)), fill=INK, width=4 * SS)
    top = out.copy()
    out = over(out, edges)
    keep = mask_of(im.size, lambda d, s: extra(d, s)).transform(im.size, Image.AFFINE, data, Image.BICUBIC)
    out.paste(top, mask=keep)                                  # what stands on the board stays in front of its top edge
    return out


def ramp_ball():
    def extra(d, s):
        for cx, cy, r in ((405.5, 536, 42), (614, 565, 42), (870, 603, 43)):
            d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=255)
    out = _ramp("assets/pics/fy1/fy1-8-ramp-ball.webp", ((172, 544), (1485, 727), (1485, 778), (172, 596)),
                503, 648, 766, extra, 649, 762, 133)
    save(out, "assets/pics/fy1/fy1-8-ramp-ball.webp")


def two_balls():
    def extra(d, s):
        d.ellipse(s(239, 495, 326, 582), fill=255)                        # the light ball
        d.rectangle(s(321, 419, 354, 596), fill=255)                      # the ruler
        d.polygon(s(366, 555, 974, 681, 970, 694, 362, 568), fill=255)    # the dashed line
        d.rectangle(s(1017, 610, 1087, 745), fill=255)                    # the flag
    out = _ramp("assets/pics/fy1/fy1-8-two-balls-ramp.webp", ((155, 553), (1122, 754), (1122, 795), (155, 594)),
                490, 664, 780, extra, 664, 776, 120)
    save(out, "assets/pics/fy1/fy1-8-two-balls-ramp.webp")


def disc(size, cx, cy, r):
    return mask_of(size, lambda d, s: d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=255))


def hero_fy12():
    """Earth leaves the Sun's disc along its own orbit; Saturn moves onto the outermost orbit."""
    path = "assets/pics/fy1/fy1-2-hero.webp"
    im = original(path); src = im.load()
    out = im.copy(); px = out.load()
    sun, rs = (75, 257), 127
    ex, ey, er = 172.3, 186.3, 16.5
    a = -math.radians(17)
    for y in range(int(ey - er - 3), int(ey + er + 4)):
        for x in range(int(ex - er - 3), int(ex + er + 4)):
            if math.hypot(x - ex, y - ey) > er + 2: continue
            dx, dy = x - sun[0], y - sun[1]
            if math.hypot(dx, dy) < rs - 4: px[x, y] = src[x - 42, y]                    # the disc: the same row
            else: px[x, y] = src[round(sun[0] + dx * math.cos(a) - dy * math.sin(a)), round(sun[1] + dx * math.sin(a) + dy * math.cos(a))]
    out.paste(im.crop((int(ex) - 20, int(ey) - 20, int(ex) + 21, int(ey) + 21)), (285 - 20, 211 - 20),
              disc(im.size, ex, ey, 15.6).crop((int(ex) - 20, int(ey) - 20, int(ex) + 21, int(ey) + 21)))
    def outline(d, s):                                         # the disc's edge where Earth covered it, drawn anew
        d.arc(s(sun[0] - 128.0, sun[1] - 128.0, sun[0] + 128.0, sun[1] + 128.0), -44, -25, fill=(84, 30, 0), width=round(3.0 * SS))
    out = over(out, outline)
    # Saturn: the sky under it is a smooth gradient, filled row by row from both sides
    box = (784, 108, 928, 186)
    clean = out.copy(); c = clean.load()
    for y in range(box[1], box[3]):
        l, r = c[box[0] - 1, y], c[box[2], y]
        for x in range(box[0], box[2]):
            t = (x - box[0]) / (box[2] - box[0])
            c[x, y] = tuple(round(l[i] * (1 - t) + r[i] * t) for i in range(3))
    sat = out.crop(box)
    diff = ImageChops.difference(sat, clean.crop(box)).convert("L").point(lambda v: 255 if v > 14 else 0)
    diff = diff.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    out = clean
    out.paste(sat, (box[0] - 188, box[1] + 1), diff)
    save(out, path)


def hero_fy13():
    """The watches are stopped, so the ball has reached the lower end. The afterimages are where it was at equal time
    intervals from rest at the top: s is proportional to t squared, the gaps grow 1 : 3 : 5 : 7."""
    path = "assets/pics/fy1/fy1-3-hero.webp"
    im = original(path); src = im.load()
    out = im.copy(); px = out.load()
    top = lambda x: 268 + 0.1079 * (x - 280)                       # the ramp's upper edge
    r = 27.5
    board = src[900, 180]
    for x in range(544, 834):                                      # the old afterimages and ball: the board behind them
        for y in range(236, min(int(top(x)) - 2, 320)):
            px[x, y] = board
    for x in range(770, 832):                                      # the board's lower frame under the old ball
        for y in range(320, int(top(x)) - 2):
            px[x, y] = src[x + 110, y]
    for x in range(764, 838):                                      # the ramp's edge where the ball touched it: from further on
        for y in range(int(top(x)) - 4, int(top(x)) + 4):
            px[x, y] = src[x + 93, y + 10]                          # the edge falls 10 px in 93
    ball = (800 - 30, 296 - 30, 800 + 31, 296 + 31)
    sprite, keep = im.crop(ball), disc(im.size, 800.5, 296.3, r).crop(ball)
    xa, xb = 308, 1316 - r                                         # at rest at the top ... against the stop block
    at = lambda k: xa + (xb - xa) * (k / 4) ** 2
    def ghosts(d, s):
        for k, alpha in enumerate((55, 75, 100, 130)):
            x = at(k); y = top(x) - r - 1
            d.ellipse(s(x - r, y - r, x + r, y + r), fill=(128, 140, 152, alpha))
    out = over(out, ghosts)
    out.paste(sprite, (round(xb) - 30, round(top(xb) - r - 1) - 30), keep)
    save(out, path)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["ramp_ball", "two_balls", "hero_fy12", "hero_fy13"]:
        globals()[name]()
