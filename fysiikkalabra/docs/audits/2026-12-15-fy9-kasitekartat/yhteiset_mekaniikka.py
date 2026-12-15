"""Pictures and geometry that the maps of mechanics share (fy9-voimat, fy9-sailymislait, fy9-ympyraliike, and the
sliding crate of fy9-energia): the same thing is drawn by the same function in every unit, and every direction on a
slope comes from the slope's own angle."""
from kasitekartta import *

FAINT = "#aab1ba"           # an earlier or a later position of a body (a dashed outline, no fill)


def ground(f, y, x0=6, x1=86, rough=False, gap=None):
    """The floor line y from x0 to x1. gap = (xa, xb) leaves the dark line out there: a friction arrow lies on the
    contact surface in its place (teacher 2026-12-15, 07.06). rough: short strokes under the line."""
    for a, b in ([(x0, x1)] if not gap else [(x0, min(gap)), (max(gap), x1)]):
        if b - a > 0.5: f.line(a, y, b, y, INK, 2, cap="round")
    if rough:
        for x in range(x0 + 5, x1 - 2, 8):
            top = y + (2.6 if gap and min(gap) - 1 <= x <= max(gap) + 1 else 1)
            f.line(x - (top - y - 1) * 0.8, top, x - 4, y + 6, MUTED, 1.2, cap="round")


def on_floor(yf): return yf - 1.8           # the bottom to give crate() or cart() so that the body just touches the floor line yf


def kitka(f, fric, tex, pull=0, v=False, yf=46, x0=34, w=24, h=17, rough=True, vy=8.2):
    """A crate on a floor with the friction force on it (07.06, 07.07; the three friction pictures of fy9-voimat and
    the sliding crate of fy9-energia): the friction force lies on the contact surface from its middle, fric long to
    the left, and the dark floor line is left out behind it. pull: a pulling force to the right from the crate's side;
    v: the velocity over the middle of the crate, vy above its top. Returns the middle of the crate's bottom."""
    cx = x0 + w / 2; top = on_floor(yf) - h
    ground(f, yf, rough=rough, gap=(cx - fric - 1.5, cx)); crate(f, x0, on_floor(yf), w, h)
    force(f, cx, yf, cx - fric, yf); t(f, cx - fric / 2 - 16, yf - 12, tex, FORCE)
    if pull: force(f, x0 + w, yf - 10.3, x0 + w + pull, yf - 10.3); t(f, x0 + w + pull / 2 + 1, yf - 21, r"\overline{F}", FORCE)
    if v: vel(f, cx - 12, top - vy, cx + 12, top - vy); t(f, cx, top - vy - 9.5, r"\overline{v}", VELOCITY)
    return cx


def ghost_rect(f, x, y, w, h, rx=2, deg=0, col=FAINT):
    """An earlier or a later position of a crate: a dashed outline (x, y is its top left corner; deg turns it about its centre)."""
    f.add(f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{rx}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="3 2.5"'
          + (f' transform="rotate({n(deg)} {n(x + w / 2)} {n(y + h / 2)})"' if deg else "") + "/>")


def ghost_ball(f, x, y, r=6, col=FAINT):
    f.add(f'<circle cx="{n(x)}" cy="{n(y)}" r="{r:g}" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="3 2.5"/>')


def right_angle(f, x, y, ux, uy, vx, vy, s=4, col=INK):
    """The mark of a right angle in the corner (x, y) between the unit directions u and v."""
    f.path(f"M{n(x + ux * s)},{n(y + uy * s)} L{n(x + (ux + vx) * s)},{n(y + (uy + vy) * s)} L{n(x + vx * s)},{n(y + vy * s)}", "none", col, 1.1)


def helper(f, x1, y1, x2, y2, col=MUTED):
    """A helper line: thinner than everything else and dashed."""
    f.line(x1, y1, x2, y2, col, 1, "2 2.2")


def centre(f, x, y):
    """The centre of a circular path: the same dot in every picture."""
    f.circle(x, y, 1.7, INK)


class Slope:
    """A wedge standing on y = yb from x0 to x1, its upper end on the left, at deg degrees. Every picture on a slope takes
    its directions from here: u points down the slope, nrm out of the surface, at(s, d) is the point s along the
    surface from the top and d above it."""

    def __init__(self, x0, x1, yb, deg):
        self.x0, self.x1, self.yb, self.deg = x0, x1, yb, deg; a = math.radians(deg)
        self.h = (x1 - x0) * math.tan(a); self.L = (x1 - x0) / math.cos(a)
        self.u = (math.cos(a), math.sin(a)); self.nrm = (math.sin(a), -math.cos(a))

    def at(self, s, d=0):
        return (self.x0 + s * self.u[0] + d * self.nrm[0], self.yb - self.h + s * self.u[1] + d * self.nrm[1])

    def draw(self, f, rough=False, gap=None):
        """The wedge. gap = (s1, s2) leaves the surface line out between those two places (a friction arrow lies there);
        rough: short strokes under the surface, only where they stay inside the wedge."""
        x0, x1, yb, top = self.x0, self.x1, self.yb, self.yb - self.h
        f.path(f"M{n(x0)},{n(yb)} H{n(x1)} L{n(x0)},{n(top)} Z", GREY)
        f.path(f"M{n(x0)},{n(top)} V{n(yb)} H{n(x1)}", "none", INK, 1.8, 'stroke-linecap="round"')
        for a, b in ([(0, self.L)] if not gap else [(0, min(gap)), (max(gap), self.L)]):
            if b - a > 0.5: f.line(*self.at(a), *self.at(b), INK, 1.8, cap="round")
        if rough:
            s = 7
            while s < self.L - 4:
                (xa, ya), (xb, yb2) = self.at(s, -3), self.at(s - 1.2, -6.8)      # clear of the surface line: a friction arrow may lie on it
                if yb2 < yb - 2.5: f.line(xa, ya, xb, yb2, MUTED, 1.2, cap="round")
                s += 8

    def crate(self, f, s, w=20, h=14, fill=SAND_LIGHT, ghost=False):
        """A crate whose bottom lies on the surface, the middle of its bottom at s. Returns its centre."""
        cx, cy = self.at(s, h / 2 + 0.8)
        if ghost: ghost_rect(f, cx - w / 2, cy - h / 2, w, h, 2, self.deg)
        else:
            group(f, cx, cy, self.deg); f.rect(-w / 2, -h / 2, w, h, fill, GRAIN, 1.6, 2); end(f)
        return cx, cy

    def angle(self, f, r=15, tex=r"\alpha", size=13):
        """The arc of the slope's angle at its lower end, and its name inside the wedge beside the arc."""
        a = math.radians(self.deg); x1, yb = self.x1, self.yb
        f.path(f"M{n(x1 - r)},{n(yb)} A{r},{r} 0 0 1 {n(x1 - r * math.cos(a))},{n(yb - r * math.sin(a))}", "none", INK, 1.1)
        t(f, x1 - (r + 8) * math.cos(a / 2), yb - (r + 8) * math.sin(a / 2) + 0.3, tex, INK, "middle", size)
