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


if __name__ == "__main__":
    for name in sys.argv[1:] or ["ramp_ball", "two_balls"]:
        globals()[name]()
