"""Test of the booklets' covers and picture paper (teacher 2026-12-04, B 236):

  python scripts/test_booklet_whiten.py

1. The front and back covers are the site's background colour #f7f3ec (not white, not the picture cream #f6f1e6).
2. booklet_whiten.whiten_cream: a drawing on the cream paper gets white paper, also when the drawing is a framed card (the paper
   is shut off from the edge by the frame); a light part inside the drawing (a pale shirt that is not the paper's colour, a
   cream-coloured patch the drawing's lines enclose and the paper does not reach) stays as it is; the drawn lines are not moved;
   a picture that is not on cream paper (white, a photo-like noise, a dark scene) is returned unchanged and reported so.
3. The file in assets/pics is never changed (whiten_file reads it, returns a data URL, and the file's bytes are the same)."""
import hashlib, pathlib, re, sys, tempfile

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import booklet_whiten as bw

ROOT = pathlib.Path(__file__).resolve().parent.parent
CREAM = (246, 240, 230)
fail = []


def check(ok, msg):
    if not ok:
        fail.append(msg)


# 1. covers
src = (ROOT / "scripts/print_book.py").read_text(encoding="utf-8")
m = re.search(r"\.cover\{[^}]*?background:(#[0-9a-fA-F]{3,6})", src, re.S)
check(m and m.group(1).lower() == "#f7f3ec", f"the .cover background is {m.group(1) if m else None}, not #f7f3ec")


def drawing(frame=False):
    a = np.zeros((200, 300, 3), np.uint8); a[:] = CREAM
    a[60:140, 100:200] = (30, 60, 140)                  # a dark shape (the drawing)
    a[70:130, 110:190] = (250, 250, 250)                # a light part inside it (a pale shirt): enclosed, not the paper's colour
    a[90:100, 120:180] = CREAM                          # a patch of the paper's colour the lines enclose
    if frame:
        a[0:3] = a[-3:] = (200, 170, 130); a[:, 0:3] = a[:, -3:] = (200, 170, 130)   # a drawn frame shuts the paper off from the edge
        a[:3, :3] = 255                                  # and the corner outside it is white
    return a


def paper_white(img):
    return img[20, 50].tolist() == [255, 255, 255] and img[150, 250].tolist() == [255, 255, 255]


for frame in (False, True):
    src_img = drawing(frame)
    out, changed = bw.whiten_cream(Image.fromarray(src_img))
    o = np.asarray(out)
    tag = "framed " if frame else ""
    check(changed, f"a {tag}drawing on cream paper is reported as changed")
    check(paper_white(o), f"the {tag}paper is white")
    check(o[62:68, 102:198].tolist() == src_img[62:68, 102:198].tolist(), f"the {tag}dark shape is not touched")
    check(o[100, 150].tolist() == [250, 250, 250] and o[120, 150].tolist() == [250, 250, 250], f"the {tag}light part inside the drawing is not touched")
    check(o[94, 150].tolist() == list(CREAM), f"the {tag}enclosed cream patch inside the drawing is not touched")
    if frame:
        check(o[1, 150].tolist() == [200, 170, 130], "the drawn frame stays")

# not on cream paper
rng = np.random.default_rng(1)
for name, arr in (("white", np.full((120, 160, 3), 255, np.uint8)),
                  ("noise", rng.integers(0, 256, (120, 160, 3), dtype=np.uint8)),
                  ("dark", np.full((120, 160, 3), (20, 30, 45), np.uint8)),
                  ("grey", np.full((120, 160, 3), (200, 200, 200), np.uint8))):
    im = Image.fromarray(arr)
    out, changed = bw.whiten_cream(im)
    check(not changed and out is im, f"a {name} picture is not on cream paper and is left alone")

# 3. the file
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "t.png"
    Image.fromarray(drawing()).save(p)
    before = hashlib.sha256(p.read_bytes()).hexdigest()
    url = bw.whiten_file(p)
    check(url and url.startswith("data:image/jpeg;base64,"), "whiten_file gives a JPEG data URL for a cream drawing")
    check(hashlib.sha256(p.read_bytes()).hexdigest() == before, "the picture file is not changed")
    q = pathlib.Path(d) / "w.png"
    Image.fromarray(np.full((50, 50, 3), 255, np.uint8)).save(q)
    check(bw.whiten_file(q) is None, "whiten_file gives None for a picture without cream paper")

if fail:
    print("FAIL"); [print(" -", f) for f in fail]; sys.exit(1)
print("OK   booklet covers and picture paper")
