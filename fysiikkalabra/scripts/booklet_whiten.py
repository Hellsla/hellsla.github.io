"""The cream paper of the site's drawn pictures turned white for the printed booklets (teacher 2026-12-04, B 236: "vihkojen sivut
ovat valkoiset": the pages of a booklet are white, so a drawing's cream background is white there; the site does not change).

    whiten_cream(img)         a PIL image -> (a new RGB image, True) when its background is the warm cream, else (img, False)
    whiten_file(path, width)  the same for a file, scaled to at most `width` px wide, as a JPEG data URL, or None (not cream)

The background is the cream that touches the picture's edge: it is found from the edge inwards (a flood fill within a small
tolerance of the corner colour), so a light part inside the drawing (a pale shirt, a cloud) is never touched, and the border
of the filled area is blended into the white (a pixel next to it gets white in proportion to how cream it is) so no halo of cream
is left round a line. The files in assets/pics are never changed; only the copy that is printed is.
"""
import base64, io, pathlib

import numpy as np
from PIL import Image

TOL = 12            # a pixel is paper when no channel differs more than this from the paper colour
GROW = 30           # the paper spreads through pixels this close (the grout of a tiled wall, a faint shadow), never through a line
SEED_AREA = 0.03    # a patch of paper this big (a share of the picture) is paper even if a drawn frame or a line shuts it off from the edge
FEATHER = 2         # px of the soft edge round the paper


def _is_cream(c):
    """The warm paper (about 246, 240, 230): light, redder than blue, but not white and not grey."""
    r, g, b = (int(v) for v in c)
    return 225 <= b and r <= 252 and 5 <= r - b <= 40 and r >= g >= b and 225 <= g


def _paper_colour(a):
    """The most common colour of the picture when it is the cream and covers at least 8 % of it, else None."""
    q = (a // 4).reshape(-1, 3)
    key = q[:, 0] * 4096 + q[:, 1] * 64 + q[:, 2]
    vals, counts = np.unique(key, return_counts=True)
    top = vals[counts.argmax()]
    if counts.max() < 0.08 * key.size:
        return None
    c = np.median(a.reshape(-1, 3)[key == top], axis=0)
    return c if _is_cream(c) else None


def _neighbours(m):
    n = m.copy()
    n[1:] |= m[:-1]; n[:-1] |= m[1:]; n[:, 1:] |= m[:, :-1]; n[:, :-1] |= m[:, 1:]
    return n


def _grow(seed, allowed):
    """Flood fill: `seed` grown through `allowed` (4-connected) until it stops."""
    cur = seed & allowed
    while True:
        nxt = _neighbours(cur) & allowed
        if (nxt == cur).all():
            return cur
        cur = nxt


def _components(mask):
    """Labels of the 4-connected patches of `mask` (0 = none): a numpy-only flood fill, patch by patch."""
    lab = np.zeros(mask.shape, np.int32)
    left = mask.copy(); k = 0
    while left.any():
        y, x = np.argwhere(left)[0]
        seed = np.zeros(mask.shape, bool); seed[y, x] = True
        patch = _grow(seed, left)
        k += 1; lab[patch] = k; left &= ~patch
        if k > 400:         # a noisy picture of countless specks: no paper to find
            break
    return lab, k


def whiten_cream(img):
    """(a new RGB image with its cream paper white, True), or (img, False) when the picture has no cream paper."""
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    c = _paper_colour(a)
    if c is None:
        return img, False
    diff = np.abs(a - c).max(axis=2)
    core = diff <= TOL
    # the seeds: the paper that touches the edge and the big patches of it (a picture drawn as a framed card has its paper inside the frame)
    lab, k = _components(core)
    seed = np.zeros(core.shape, bool)
    edge = np.zeros(core.shape, bool)
    edge[0] = edge[-1] = True; edge[:, 0] = edge[:, -1] = True
    for i in range(1, k + 1):
        patch = lab == i
        if patch.sum() >= SEED_AREA * core.size or (patch & edge).any():
            seed |= patch
    bg = _grow(seed, diff <= GROW)
    near = bg.copy()
    for _ in range(FEATHER):
        near = _neighbours(near)
    band = near & ~bg
    w = np.clip(1 - (diff - GROW) / 40.0, 0, 1)[..., None]       # soft edge: a pixel by the paper gets white the more the less it differs from it
    out = a.astype(float)
    out[band] = a[band] * (1 - w[band]) + 255 * w[band]
    out[bg] = 255
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8), "RGB"), True


_CACHE = {}


def whiten_file(path, width=900, quality=82):
    """A JPEG data URL of the picture at `path` (scaled to at most `width` px) with its cream paper white, or None when it has none."""
    path = pathlib.Path(path)
    key = (str(path), width)
    if key not in _CACHE:
        try:
            im = Image.open(path)
            im.load()
        except Exception:
            _CACHE[key] = None
            return None
        im = im.convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        out, changed = whiten_cream(im)
        if not changed:
            _CACHE[key] = None
        else:
            buf = io.BytesIO(); out.save(buf, "JPEG", quality=quality)
            _CACHE[key] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return _CACHE[key]
