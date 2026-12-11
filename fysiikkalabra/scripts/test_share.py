"""Share preview (teacher 2026-12-02, WhatsApp showed only "ruukkilab.fi"): every published page has an absolute og:image
(https://ruukkilab.fi/brand/ruukkilabra-jakokuva-<fi|en>.png) that exists in site/, is a 1200x630 PNG under 300 kB, with
og:image:width/height/alt and twitter:card summary_large_image; every language's front page has og:url and canonical as the
folder (https://ruukkilab.fi/, .../en/), not .../index.html.
Usage: python scripts/test_share.py [site]. Exit status 1 on any failure."""
import re, sys, json, fnmatch, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from PIL import Image

SITE = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")
BASE = "https://ruukkilab.fi/"
bad = []
COURSE = [c["share"] for c in json.loads((ROOT / "local-courses.json").read_text()).values() if isinstance(c, dict) and c.get("share")]   # a course's own share image (work queue 75.S1)
meta = lambda h, k: (re.search(rf'<meta (?:property|name)="{re.escape(k)}" content="([^"]*)"', h) or [None, None])[1]
pages = [p for p in SITE.rglob("*.html") if "vendor" not in p.relative_to(SITE).parts]
for p in pages:
    h, rel = p.read_text(), p.relative_to(SITE)
    if not meta(h, "og:title"): continue                      # a page with no preview of its own (none expected)
    img = meta(h, "og:image")
    own = next((c for c in COURSE if len(rel.parts) == 1 and any(fnmatch.fnmatch(rel.name, g) for g in c["pages"])), None)
    if own:
        if img != BASE + "brand/" + own["image"] or not (SITE / "brand" / own["image"]).is_file(): bad.append(f"{rel}: og:image should be the course image {own['image']}, is {img!r}")
        if meta(h, "og:image:alt") != own["alt"] or meta(h, "og:locale") != own["locale"] or not meta(h, "og:description") or not meta(h, "og:url"): bad.append(f"{rel}: course og:image:alt/og:locale/description/url")
        if f'rel="canonical" href="{meta(h, "og:url")}"' not in h: bad.append(f"{rel}: canonical differs from og:url")
        if (meta(h, "og:image:width"), meta(h, "og:image:height")) != ("1200", "630") or meta(h, "twitter:card") != "summary_large_image": bad.append(f"{rel}: size/twitter:card")
        continue
    if not img or not re.fullmatch(re.escape(BASE) + r"brand/ruukkilabra-jakokuva-(fi|en)\.png", img): bad.append(f"{rel}: og:image {img!r}"); continue
    f = SITE / img[len(BASE):]
    if not f.is_file(): bad.append(f"{rel}: {img} is not in site/"); continue
    if (meta(h, "og:image:width"), meta(h, "og:image:height")) != ("1200", "630"): bad.append(f"{rel}: og:image:width/height")
    if not meta(h, "og:image:alt"): bad.append(f"{rel}: og:image:alt")
    if meta(h, "twitter:card") != "summary_large_image": bad.append(f"{rel}: twitter:card")
    if rel.name == "index.html" and len(rel.parts) <= 2:
        want = BASE + "".join(x + "/" for x in rel.parts[:-1])
        if meta(h, "og:url") != want or f'rel="canonical" href="{want}"' not in h: bad.append(f"{rel}: og:url/canonical should be {want}")
    expect_lang = "en" if rel.parts[0] == "en" else "fi"
    if not img.endswith(f"-{expect_lang}.png"): bad.append(f"{rel}: wrong language image {img}")
for lang in ("fi", "en"):
    f = SITE / f"brand/ruukkilabra-jakokuva-{lang}.png"
    if not f.is_file(): bad.append(f"{f.name} missing"); continue
    if Image.open(f).size != (1200, 630) or Image.open(f).format != "PNG": bad.append(f"{f.name}: not a 1200x630 PNG")
    if f.stat().st_size >= 300_000: bad.append(f"{f.name}: {f.stat().st_size} bytes, over 300 kB")
for c in COURSE:
    f = SITE / "brand" / c["image"]
    if not f.is_file(): bad.append(f"{c['image']} missing"); continue
    if Image.open(f).size != (1200, 630) or Image.open(f).format != "PNG": bad.append(f"{c['image']}: not a 1200x630 PNG")
    if f.stat().st_size >= 300_000: bad.append(f"{c['image']}: over 300 kB")
    if not any(fnmatch.fnmatch(p.name, g) for p in SITE.glob("*.html") for g in c["pages"]): bad.append(f"{c['image']}: no page uses it")
for fn in ("index.html", "en/index.html", "fi-easy/index.html"):
    if not (SITE / fn).is_file(): bad.append(f"{fn} missing")
print(f"{len(pages)} pages checked")
if bad: print("FAIL:\n" + "\n".join(bad[:40])); sys.exit(1)
print("OK: every page has its share image")
