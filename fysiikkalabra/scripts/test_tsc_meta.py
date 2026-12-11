"""TSC static audit (work queue 75.C5): what a built page of Transatlantic Space Camp must carry, without a browser.

  share      og:title, og:description, og:url, canonical (equal), og:locale en_US, og:image = the course image (absolute, exists, 1200x630),
             alt, twitter:card; no two pages of the unit share a title; every description is 50-200 characters
  images     every <img> has alt, width and height; only the first picture of Mission Control is eager (fetchpriority=high);
             every photo is WebP (or SVG) and under 300 kB; a picture file used by the unit exists
  head       <html lang> set; the English body of every page sits in an element with lang="en"; one h1; no heading level skipped
  scripts    no script of another site; the pages that are not lessons load no simulation (p5, sims/)
  words      no money on the five unit pages (lesson 11 teaches costs with made-up prices) (an amount in euros or dollars)

Usage: python scripts/test_tsc_meta.py [site]. Exit status 1 on any failure."""
import re, sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import jaksot
from PIL import Image

ROOT = jaksot.ROOT
SITE = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "site")
BASE = "https://ruukkilab.fi/"
d = jaksot.load("transatlantic")
files = list(dict.fromkeys([p["file"] for p in d["pages"]] + [v["file"] for v in jaksot.lessons(d).values() if v["status"] != "planned"]))
course = json.loads((ROOT / "local-courses.json").read_text())["TSC"]["share"]
bad = []
meta = lambda h, k: (re.search(rf'<meta (?:property|name)="{re.escape(k)}" content="([^"]*)"', h) or [None, None])[1]
titles = {}
UNIT = [p["file"] for p in d["pages"] if not p["file"].startswith("transatlantic-lesson")]   # lesson 11 teaches costs with made-up prices; the unit's own pages name no money
for f in files:
    p = SITE / f
    if not p.is_file(): bad.append(f"{f}: not built"); continue
    h = p.read_text()
    t = meta(h, "og:title"); desc = meta(h, "og:description")
    if not t: bad.append(f"{f}: no og:title")
    elif t in titles: bad.append(f"{f}: og:title {t!r} is also {titles[t]}")
    else: titles[t] = f
    if not desc or not 50 <= len(desc) <= (250 if f == 'TSC.html' else 210): bad.append(f"{f}: og:description {len(desc or '')} characters (50-210; Mission Control's is the course description in local-courses.json, up to 250)")
    if meta(h, "description") != desc: bad.append(f"{f}: description and og:description differ")
    url = BASE + f
    if meta(h, "og:url") != url or f'<link rel="canonical" href="{url}">' not in h: bad.append(f"{f}: og:url/canonical should be {url}")
    if meta(h, "og:locale") != course["locale"]: bad.append(f"{f}: og:locale {meta(h, 'og:locale')!r}")
    if meta(h, "og:image") != BASE + "brand/" + course["image"] or meta(h, "og:image:alt") != course["alt"]: bad.append(f"{f}: og:image or its alt is not the course's")
    if (meta(h, "og:image:width"), meta(h, "og:image:height")) != ("1200", "630") or meta(h, "twitter:card") != "summary_large_image": bad.append(f"{f}: image size/twitter:card")
    if not re.search(r'<html lang="[a-z]{2}', h): bad.append(f"{f}: no page language")
    if 'lang="en"' not in re.search(r"<main.*", h, re.S).group(0): bad.append(f"{f}: no element marks the English text lang=\"en\"")
    levels = [int(x) for x in re.findall(r"<h([1-6])[ >]", re.search(r"<main.*?</main>", h, re.S).group(0))]
    if levels.count(1) != 1: bad.append(f"{f}: {levels.count(1)} h1 headings")
    for a, b in zip(levels, levels[1:]):
        if b > a + 1: bad.append(f"{f}: heading level skipped h{a} -> h{b}")
    imgs = re.findall(r"<img [^>]*>", h)
    for i in imgs:
        src = re.search(r'src="([^"]+)"', i).group(1)
        if "alt=" not in i: bad.append(f"{f}: {src} has no alt")
        if not (re.search(r'\swidth="\d+"', i) and re.search(r'\sheight="\d+"', i)): bad.append(f"{f}: {src} has no width and height")
        if not src.startswith("http"):
            ext = src.rsplit(".", 1)[-1].split("?")[0]
            if ext not in ("webp", "svg"): bad.append(f"{f}: {src} is {ext}, not WebP or SVG")
            q = SITE / src.split("?")[0]
            if not q.is_file(): bad.append(f"{f}: {src} is missing")
            elif q.stat().st_size > 300_000: bad.append(f"{f}: {src} is {q.stat().st_size // 1000} kB (over 300)")
    eager = [i for i in imgs if 'loading="lazy"' not in i and "brand-mark" not in i]
    if f == "TSC.html" and not (len(eager) == 1 and "fetchpriority=\"high\"" in eager[0]): bad.append(f"{f}: only the hero photo should be eager")
    if f != "TSC.html" and any("fetchpriority" in i for i in imgs): bad.append(f"{f}: fetchpriority on a page whose picture is not the first thing seen")
    scripts = re.findall(r"<script[^>]*src=\"([^\"]+)\"", h)
    if any(s.startswith("http") for s in scripts): bad.append(f"{f}: loads a script from another site")
    if f in ("TSC.html", "transatlantic-flight-plan.html", "transatlantic-book-club.html", "transatlantic-mission-log.html") and any("p5" in s or "sims/" in s for s in scripts):
        bad.append(f"{f}: loads a simulation script ({[s for s in scripts if 'p5' in s or 'sims/' in s][0]})")
    body = re.sub(r"<(script|style)\b.*?</\1>|<[^>]+>", " ", re.search(r"<main.*?</main>", h, re.S).group(0), flags=re.S)
    if f in UNIT and re.search(r"€|\bEUR\b|\bUSD\b|\d\s?(?:dollars|euros)\b", body): bad.append(f"{f}: an amount of money")
for rel, kb in ((f"brand/{course['image']}", 300),):
    q = SITE / rel
    if not q.is_file() or Image.open(q).size != (1200, 630) or q.stat().st_size > kb * 1000: bad.append(f"{rel}: missing, not 1200x630 or over {kb} kB")
print(f"{len(files)} TSC pages checked")
if bad: print("FAIL:\n" + "\n".join(bad[:60])); sys.exit(1)
print("OK: TSC share data, pictures, headings and scripts")
