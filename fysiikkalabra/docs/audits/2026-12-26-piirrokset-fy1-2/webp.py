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
    strip = (int(x1) - 190, table_top, int(x1) + 10, int(b1) + 7)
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


def book_corners(out):
    """The red book, now the top one, gets its own top edge with rounded corners, as the blue one below it has."""
    px = out.load()
    W, H = out.size
    red = lambda c: c[0] > 150 and c[1] < 80 and c[2] < 80
    top = min(y for y in range(int(H * .55), int(H * .8)) if sum(red(px[x, y]) for x in range(int(W * .3))) > 100)
    xs = [x for x in range(int(W * .4)) if red(px[x, top + 16])]
    x0, x1 = xs[0] - 4, xs[-1] + 5
    fill = px[(x0 + x1) // 2, top + 4]
    y0 = top - 5
    bg = out.getpixel((800, 100))

    def book(d, s):
        d.rectangle(s(x0 - 2, y0 - 1, x1 + 2, y0 + 16), fill=bg)
        d.rounded_rectangle(s(x0, y0, x1, y0 + 34), radius=11 * SS, fill=fill, outline=INK, width=5 * SS)
    drawn = over(out, book)
    band = mask_of(out.size, lambda d, s: d.rectangle(s(x0 - 2, y0 - 1, x1 + 2, y0 + 16), fill=255))
    board = Image.new("L", out.size, 0)                          # the board's wood and edge stay in front of the book
    bx, mx = board.load(), band.load()
    for y in range(y0 - 1, y0 + 17):
        for x in range(x0 - 2, x1 + 3):
            r, g, b = px[x, y][:3]
            wood = r > 140 and g > 90 and r - g < 90 and r - b > 40
            edge = x > x1 - 70 and any(px[x, q][0] > 140 and px[x, q][1] > 90 and px[x, q][0] - px[x, q][2] > 40 for q in range(y - 7, y))
            if wood or edge: bx[x, y] = 255
    result = out.copy()
    result.paste(drawn, mask=band)
    result.paste(out, mask=board)
    return result


def ramp_ball():
    def extra(d, s):
        for cx, cy, r in ((405.5, 536, 42), (614, 565, 42), (870, 603, 43)):
            d.ellipse(s(cx - r, cy - r, cx + r, cy + r), fill=255)
    out = _ramp("assets/pics/fy1/fy1-8-ramp-ball.webp", ((172, 544), (1485, 727), (1485, 778), (172, 596)),
                503, 648, 766, extra, 649, 762, 133)
    out = book_corners(out)
    save(out, "assets/pics/fy1/fy1-8-ramp-ball.webp")


def two_balls():
    def extra(d, s):
        d.ellipse(s(239, 495, 326, 582), fill=255)                        # the light ball
        d.rectangle(s(321, 419, 354, 596), fill=255)                      # the ruler
        d.polygon(s(366, 555, 974, 681, 970, 694, 362, 568), fill=255)    # the dashed line
        d.rectangle(s(1017, 610, 1087, 745), fill=255)                    # the flag
    out = _ramp("assets/pics/fy1/fy1-8-two-balls-ramp.webp", ((155, 553), (1122, 754), (1122, 795), (155, 594)),
                490, 664, 780, extra, 664, 776, 120)
    out = book_corners(out)
    was = original("assets/pics/fy1/fy1-8-two-balls-ramp.webp").load()
    px = out.load()
    whole = original("assets/pics/fy1/fy1-8-two-balls-ramp.webp")    # the stop block and the table right of the board's end
    out.paste(whole.crop((1122, 690, 1145, 830)), (1122, 690))
    out.paste(out.crop((698, 784, 725, 812)), (1118, 784))           # the table under it, where the old end hung down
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


PEOPLE = "c2a3c6241"                  # fysiikkalabra/lessons/FY10/people.py on claude/kuvat-fy10-fy14, the teacher's chosen style (B 1106)


def people():
    code = subprocess.run(["git", "show", f"{PEOPLE}:fysiikkalabra/lessons/FY10/people.py"], capture_output=True, check=True).stdout
    mod = type(sys)("people"); exec(compile(code, "people.py", "exec"), mod.__dict__)
    return mod


def svg_layer(size, body):
    """An SVG fragment in the picture's pixels, drawn by the browser on a transparent layer."""
    from playwright.sync_api import sync_playwright
    w, h = size
    with sync_playwright() as p:
        kw = {"executable_path": "/opt/pw-browsers/chromium"} if pathlib.Path("/opt/pw-browsers/chromium").exists() else {}
        b = p.chromium.launch(**kw); pg = b.new_page(viewport={"width": w, "height": h})
        pg.set_content(f'<body style="margin:0"><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>')
        png = pg.screenshot(omit_background=True); b.close()
    return Image.open(io.BytesIO(png)).convert("RGBA")


def two_friends():
    """The second friend runs (the task: he leaves 40 s later "juosten"); today's picture has him walking."""
    path = "assets/pics/fy1/fy1-5-two-friends.webp"
    im = original(path); src = im.load()
    z = lambda *v: [(380 + v[i] / 3, 300 + v[i + 1] / 3) for i in range(0, len(v), 2)]       # measured on a 3x crop

    def walker(d, s):
        poly = lambda pts: d.polygon([tuple(s(*q)) for q in pts], fill=255)
        for box in ((470, 195, 745, 470), (140, 1530, 850, 1610)):
            (a, b_), (c, e) = z(*box[:2])[0], z(*box[2:])[0]; d.ellipse(s(a, b_, c, e), fill=255)
        (a, b_), (c, e) = z(285, 522)[0], z(470, 958)[0]; d.rounded_rectangle(s(a, b_, c, e), radius=18 * SS, fill=255)
        poly(z(430, 435, 645, 440, 695, 640, 830, 795, 878, 860, 862, 900, 780, 895, 665, 775, 645, 990, 355, 990, 300, 915, 300, 820, 420, 640))
        poly(z(352, 970, 640, 970, 708, 1440, 845, 1520, 848, 1588, 580, 1588, 585, 1470, 540, 1200, 495, 1075, 420, 1255,
               295, 1440, 385, 1530, 378, 1595, 128, 1500, 128, 1440, 190, 1385, 320, 1140))
    mask = mask_of(im.size, walker).filter(ImageFilter.MaxFilter(15)).load()
    out = im.copy(); px = out.load()
    cx, cy, cr = 723.5, 496.5, 103.0                                                           # the big tree behind
    for y in range(300, 860):
        for x in range(370, 720):
            if not mask[x, y]: continue
            if y >= 736:
                t = (x - 230) / 460                                                             # level rows, lighter to the left
                px[x, y] = tuple(round(src[230, y][i] * (1 - t) + src[690, y][i] * t) for i in range(3))
            elif x < 614:
                if 440 <= x <= 572 and 342 <= y <= 470: px[x, y] = src[x - 389, y]              # the window, from its twin
                elif x >= 438 and y >= 683: px[x, y] = src[x - 395, y]                          # the bush, from its twin
                else: px[x, y] = tuple(max(0, min(255, src[215, y][i] + src[x, 320][i] - src[215, 320][i])) for i in range(3))   # the wall
            elif x <= 620: px[x, y] = src[x, 320]
            elif math.hypot(x - cx, y - cy) <= cr + 1.5 and y > cy:
                m = src[x, round(2 * cy - y)]; a, b_ = src[705, y], src[705, round(2 * cy - y)]
                px[x, y] = tuple(min(255, round(m[i] * a[i] / max(1, b_[i]))) for i in range(3))
            elif y < 652: px[x, y] = src[1000, y]

    def joints(d, s):                                                                          # the pavement's joints
        for a, b_ in (((335, 740), (298, 885)), ((540, 740), (513, 885))):
            d.line(s(*a, *b_), fill=(150, 157, 166, 255), width=3 * SS)
    whole = over(out, joints)
    out.paste(whole, mask=mask_of(im.size, walker).filter(ImageFilter.MaxFilter(15)))

    def rim(d, s):                                                                             # the tree's edge, even again
        d.arc(s(cx - cr - 1.5, cy - cr - 1.5, cx + cr + 1.5, cy + cr + 1.5), 100, 182, fill=(22, 82, 38, 255), width=4 * SS)
    whole = over(out, rim)
    out.paste(whole, mask=mask_of(im.size, walker).filter(ImageFilter.MaxFilter(15)))

    for y0, y1 in ((440, 525), (590, 737)):                     # right of the house's corner the old walker never was
        out.paste(im.crop((618, y0, 640, y1)), (618, y0))

    def low(d, s):                                              # one even rim where the old and the new edge met
        d.arc(s(cx - cr - 1.5, cy - cr - 1.5, cx + cr + 1.5, cy + cr + 1.5), 101, 128, fill=(22, 82, 38, 255), width=4 * SS)
    out = over(out, low)

    pp = people(); pp.SHOE = "#24364f"
    lk = pp.look(skin="tan", hair="black", style="short", shirt="orange", trousers="dark", collar=False)
    h, fx, fy = 462, 530, 826
    pack = (f'<g transform="translate({fx},{fy}) scale({h / 500:.4f})"><g transform="rotate(12,0,-255)">'
            f'<path d="M-30,-392 Q-80,-390 -86,-348 L-86,-292 Q-84,-268 -60,-268 L-22,-270 Z" fill="#1971c2" stroke="{pp.OUT}" '
            f'stroke-width="4" stroke-linejoin="round"/><path d="M-84,-312 H-40" stroke="{pp.OUT}" stroke-width="3"/></g></g>')
    runner = pp.side(fx, fy, h, lk, lean=12, outline=3.4, mouth="smile",
                     arm=((-4, -370), (-70, -322), (-44, -258), 62),                            # near arm swung back, bent
                     back_arm=((2, -368), (56, -302), (104, -346), -42),                        # far arm swung forward
                     legs=[((-6, -250), (-62, -158), (-138, -126)),                             # back leg: the foot kicked up
                           ((6, -250), (66, -150), (70, -24))])                                 # front leg: about to land

    def shadow(d, s):
        d.ellipse(s(fx - 70, fy - 9, fx + 110, fy + 7), fill=(60, 66, 74, 55))
    out = over(out, shadow)
    joint = ('<linearGradient id="j" gradientUnits="userSpaceOnUse" x1="0" y1="788" x2="0" y2="864">'
             '<stop offset="0" stop-color="#89919b"/><stop offset="0.45" stop-color="#848b95"/>'
             '<stop offset="1" stop-color="#666e79"/></linearGradient>'                  # one unbroken pavement joint
             '<path d="M532.6,788 L515.2,864" stroke="url(#j)" stroke-width="2.6" fill="none"/>')
    out = out.convert("RGBA"); out.alpha_composite(svg_layer(im.size, joint)); out = out.convert("RGB")

    layer = svg_layer(im.size, pack + runner)
    res = out.convert("RGBA"); res.alpha_composite(layer)
    save(res.convert("RGB"), path)


def hero_fy16():
    """The hammer and the feather leave the astronaut's two hands at the same height: the hanging arm is stretched out
    like the other one and the feather falls under it. The same moments are shown as before, at the same heights."""
    path = "assets/pics/fy1/fy1-6-hero.webp"
    im = original(path); src = im.load()
    out = im.copy(); px = out.load()
    axis = 601                                                                  # the middle of the astronaut
    ghosts = im.crop((878, 290, 944, 632))                                     # the three feathers, as painted
    sky = Image.new("RGB", ghosts.size); q = sky.load()
    for y in range(sky.height):                                                # the sky and ground behind them, level by level
        l, r = src[874, 290 + y], src[950, 290 + y]
        if 312 <= y <= 326: l, r = src[874, 290 + 328], src[950, 290 + 328]
        for x in range(sky.width):
            t = (878 + x - 874) / 76
            q[x, y] = tuple(round(l[i] * (1 - t) + r[i] * t) for i in range(3))
    keep = ImageChops.difference(ghosts, sky).convert("L").point(lambda v: 255 if v > 9 else 0)
    k = keep.load()
    for y in range(312, 326):                                                  # not the dashed line
        for x in range(keep.width):
            if not 36 <= x <= 45: k[x, y] = 0
    for y in range(195, keep.height):                                          # the third feather stands on the ground
        for x in range(keep.width):
            if not 6 <= x <= 58: k[x, y] = 0
    for y in range(224, 252):                                                  # no trace of the horizon's edge beside it
        for x in range(keep.width):
            if not 7 <= x <= (46 if 232 <= y <= 244 else 56): k[x, y] = 0
    keep = keep.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
    out.paste(sky, (878, 290))
    ImageDraw.Draw(out).rectangle((874, 600, 980, 615), fill=src[985, 608])
    ImageDraw.Draw(out).rectangle((876, 616, 946, 632), fill=src[985, 624])
    out.paste(ghosts.crop((0, 0, keep.width, 195)), (362, 290), keep.crop((0, 0, keep.width, 195)))
    for y in range(612, 636):                                   # no footprint directly under the feather
        for x in range(372, 429): px[x, y] = src[x + 96, y]
    # the old arms and backpack go: the sky behind them, level by level
    for y in range(225, 432):
        for x in range(478, 718): px[x, y] = src[462, y]
    for y in range(225, 290):
        for x in range(718, 846): px[x, y] = src[862, y]
    hexa = lambda c: "#%02x%02x%02x" % c[:3]
    suit, shade, packfill = hexa(src[590, 390]), hexa(src[660, 390]), hexa(src[500, 408])
    line = 'stroke="#1e2732" stroke-width="4.2" stroke-linejoin="round"'
    pack = (f'<rect x="490" y="243" width="223" height="177" rx="15" fill="{packfill}" {line}/>'
            '<path d="M507,258 V406 M696,258 V406" stroke="#9aa8b6" stroke-width="5" stroke-linecap="round"/>')
    torso = (f'<rect x="527" y="238" width="149" height="197" rx="12" fill="{suit}"/>'
             f'<rect x="634" y="240" width="41" height="194" fill="{shade}"/>'
             f'<rect x="527" y="238" width="149" height="197" rx="12" fill="none" {line}/>')
    def arm(inner, wrist):                                       # round at the shoulder, straight into the cuff
        d = 1 if wrist > inner else -1
        r, sweep = 19.5, 1 if d > 0 else 0
        path = f"M{inner + d * r},249 H{wrist} V288 H{inner + d * r} A{r},{r} 0 0 {sweep} {inner + d * r},249 Z"
        x0, x1 = sorted((inner + d * 14, wrist - d * 8))
        return (f'<path d="{path}" fill="{suit}"/><rect x="{x0}" y="275" width="{x1 - x0}" height="10" rx="5" fill="{shade}"/>'
                f'<path d="{path}" fill="none" {line}/>')
    def glove(x0, mirror):                                       # palm down, fingers out and a little down, thumb in front
        thick = 'stroke="#1e2732" stroke-width="3.4" stroke-linejoin="round"'
        fingers = "".join(f'<rect x="15" y="{y}" width="{w}" height="8.6" rx="4.3" fill="#c3d0dc" {thick}/>'
                          for y, w in ((-16, 20), (-7.4, 25), (1.2, 24)))
        fingers = f'<g transform="rotate(13,15,-4)">{fingers}<rect x="15" y="9.8" width="18" height="8" rx="4" fill="#c3d0dc" {thick}/></g>'
        palm = f'<path d="M1,-19 H12 Q23,-18 23,-6 V7 Q23,17 12,17 H1 Z" fill="#c3d0dc" {thick}/>'
        thumb = f'<path d="M7,7 Q14,6 22,11 Q28,16 24,19.5 Q20,22 14,18 L6,15 Z" fill="#c3d0dc" {thick}/>'
        cuff = f'<rect x="-7" y="-22" width="13" height="44" rx="4" fill="#9aa8b6" {thick}/>'
        return f'<g transform="translate({x0},267.5) scale({mirror},1)">{fingers}{palm}{thumb}{cuff}</g>'
    res = out.convert("RGBA")
    res.alpha_composite(svg_layer(im.size, pack + torso + arm(563, 405) + arm(640, 798)
                        + '<rect x="508" y="253" width="21" height="31" rx="3" fill="#d2232a" stroke="#1e2732" stroke-width="3"/>'
                        + glove(800, 1) + glove(2 * axis + 1 - 800, -1)
                        + '<path d="M335,609 H458 M868,608 H872" stroke="#f4f6f9" stroke-width="3.5" stroke-dasharray="12 7"/>'))
    barbs = "".join(f"M{386 + (y - 491) * .17:.1f},{y} l{-15},{-9} M{386 + (y - 491) * .17:.1f},{y} l{15},{-12} "
                    for y in (516, 529, 542, 555, 568))
    # the lowest feather: its step from the one above (top to top) is the hammer's 131 px; every quill is 5 px
    body = ('<path d="M386,491 C366,509 367,536 374,553 C381,570 393,581 403,588 C413,575 418,556 415,537 '
            'C411,515 400,500 386,491 Z" fill="#ffffff" stroke="#1e2732" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="{barbs}" stroke="#aab4be" stroke-width="1.4" fill="none"/>'
            '<path d="M386,493 Q397,540 403,588" stroke="#1e2732" stroke-width="2.8" stroke-linecap="round" fill="none"/>')
    feather = (f'<g transform="translate(0,510) scale(1,0.97) translate(0,-491)">{body}</g>'
               '<path d="M403,604 L403.6,608" stroke="#1e2732" stroke-width="2.8" stroke-linecap="round" fill="none"/>')
    res = res.convert("RGBA")
    res.alpha_composite(svg_layer(im.size, feather))
    res = res.convert("RGB")
    rp = res.load()
    for y in range(479, 486):                                    # the middle feather's quill, as short as the others
        for x in range(394, 410): rp[x, y] = res.getpixel((350, y))
    for box in ((716, 289, 746, 298), (673, 236, 678, 242)):      # specks of sky beside the body
        for y in range(box[1], box[3]):
            for x in range(box[0], box[2]): rp[x, y] = src[862, y][:3]
    panel = (562, 294, 635, 343)                                # the chest panel and the helmet, as painted
    res.paste(im.crop(panel), panel[:2])
    res.paste(im, mask=mask_of(im.size, lambda d, s: d.ellipse(s(537, 121.5, 672, 256.5), fill=255)))
    save(res, path)


def hero_fy26():
    """Every power line starts and ends at something: the nuclear plant's line leaves the foot of the building, and the
    lower conductor gets its source and its destination. The first pylon stands on land."""
    path = "assets/pics/fy2/fy2-6-hero.webp"
    im = original(path); src = im.load()
    out = im.copy(); px = out.load()
    shore = [(354, 508), (316, 546), (290, 610), (268, 700), (250, 805)]
    land = mask_of(im.size, lambda d, s: d.polygon([tuple(s(*q)) for q in shore + [(352, 805), (352, 700), (420, 512)]], fill=255)).load()
    for y in range(503, 805):                                        # each row in the colour of the land beside it
        near = [src[x, q][:3] for q in range(max(503, y - 3), min(805, y + 4)) for x in range(352, 470)
                if land[x, q] <= 127 and src[x, q][1] > 190 and src[x, q][1] - src[x, q][2] > 28]
        if not near: continue
        c = tuple(sorted(v[i] for v in near)[len(near) // 2] for i in range(3)) + src[0, 0][3:]
        for x in range(245, 425):
            r, g, b = src[x, y][:3]
            if land[x, y] > 127 and r + g + b > 180: px[x, y] = c
    def coast(d, s): d.line([tuple(s(*q)) for q in shore], fill=(120, 185, 232, 255), width=3 * SS, joint="curve")
    out = over(out, coast)
    px = out.load()
    for y in range(428, 494):                                        # the line that began in the middle of the wall
        cx = 265 + (y - 437) * 0.24
        for x in range(int(cx) - 9, int(cx) + 10):
            if x < 308: px[x, y] = src[x, 426]
    for y in range(491, 495):                                        # its last stub above the building's foot
        for x in range(272, 288): px[x, y] = px[x, 488]
    wire = (14, 28, 40, 255)

    def lines(d, s):
        for a, c, b in (((250, 497), (262, 548), (281, 598)),        # the nuclear plant's second conductor
                        ((1452, 578), (1488, 570), (1496, 512))):    # the lower conductor on into the town
            pts = [tuple(s((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * c[0] + t * t * b[0],
                           (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * c[1] + t * t * b[1])) for t in (i / 40 for i in range(41))]
            d.line(pts, fill=wire, width=round(4.4 * SS), joint="curve")
        for a, b in (((298, 567.5), (392, 569)), ((280, 598), (392, 599))):       # through the first pylon
            d.line(s(*a, *b), fill=wire, width=round(4.4 * SS))
    out = over(out, lines)

    def pylon(d, s):                                                 # the first pylon again, over the new shore
        steel = (80, 90, 102, 255)
        def seg(a, b, w=4.2): d.line(s(*a, *b), fill=steel, width=round(w * SS))
        for x0, y0, x1, y1 in ((299, 552.5, 366, 567), (279, 582.5, 387.5, 596.5)):
            d.rectangle(s(x0, y0, x1, y1), outline=steel, width=round(4 * SS))
        left = lambda y: 327.5 - (y - 552) * 30.5 / 154
        right = lambda y: 340.5 + (y - 552) * 30.5 / 154
        seg((left(552), 552), (297, 706), 4.6); seg((right(552), 552), (371, 706), 4.6)
        for a, b in ((567, 597), (597, 640), (640, 670), (670, 706)):
            seg((left(a), a), (right(b), b), 3); seg((right(a), a), (left(b), b), 3)
    out = over(out, pylon)
    save(out, path)


if __name__ == "__main__":
    for name in sys.argv[1:] or ["ramp_ball", "two_balls", "hero_fy12", "hero_fy13", "two_friends", "hero_fy16", "hero_fy26"]:
        globals()[name]()
