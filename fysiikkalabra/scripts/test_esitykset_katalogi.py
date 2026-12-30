"""The catalogue of the presentations (work queue 87.3; scripts/esitykset.py, scripts/esitykset_esikatselut.py). The cards must say what the presentations say:

  - the numbers of slides and reveal steps, the languages, the titles and the texts of a card are read from the presentation, so they equal
    scripts/esitykset_tila/<deck>.json and the attributes of <html>; the template index.html holds no card and no count of its own
  - every presentation has every field (title, card text, question, audience, minutes, group) and a group that exists; a planted fault is found
  - a presentation added to a copy of the folder appears on the page with no edit of the template
  - the date of the last change comes from git (a file that git does not know has none; the modification time is never used)
  - a preview picture is shown when its file is there, and no <img> is written without it
  - the previews are made from the first slide in a browser (480x270 WebP, both languages) and the page is written again with them
Run: python scripts/test_esitykset_katalogi.py   (the browser part needs Playwright; CI runs it in the job checks-17)"""
import json, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); import esitykset

fails = []; n = 0
def check(name, ok, detail=""):
    global n; n += 1
    if not ok: fails.append(f"{name}: {detail}" if detail else name)

def copy_folder():
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="esitykset-katalogi-")); shutil.copytree(esitykset.EX, tmp / "esitykset"); return tmp

# --- the catalogue is the presentations
cat = esitykset.collect(dates=False); by = {d["id"]: d for d in cat}
tila = {p.stem: json.loads(p.read_text()) for p in (HERE / "esitykset_tila").glob("*.json")}
files = sorted(p.stem for p in esitykset.EX.glob("*.html") if p.name != "index.html")
check("every presentation is in the catalogue", sorted(by) == files, f"{sorted(by)} / {files}")
for d in cat:
    t = tila.get(d["id"], {})
    if d["kind"] == "slides":
        check(f"counts:{d['id']}", (d["slides"], d["steps"]) == (t.get("slides"), t.get("steps")), f"{d['slides']} slides, {d['steps']} steps; the baseline has {t.get('slides')}, {t.get('steps')}")
    check(f"langs:{d['id']}", d["langs"] == ["fi", "en"], str(d["langs"]))
check("kehitystyon-organisointi counts its scenes", by["kehitystyon-organisointi"]["kind"] == "scenes" and by["kehitystyon-organisointi"]["slides"] == 11)
errs = esitykset.validate(cat); check("the presentations pass validate()", not errs, "; ".join(errs[:3]))

# --- the page
tpl = (esitykset.EX / "index.html").read_text(encoding="utf-8")
check("the template has the marker once", tpl.count(esitykset.MARK) == 1)
check("the template has no card and no hand-written count", "<li>" not in tpl and "<li " not in tpl and not re.search(r"\d+\s*(?:diaa|slides)", tpl))
page, _ = esitykset.render_index(dates=False)
for d in cat:
    check(f"card:{d['id']}", page.count(f'href="{d["file"]}"') == 1 and f'id="{d["id"]}"' in page)
    check(f"card text:{d['id']}", all(d["title"][l].replace("&", "&amp;") in page and d["kysymys"][l] in page for l in ("fi", "en")))
    unit = ("scenes", "kohtausta") if d["kind"] == "scenes" else ("slides", "diaa")
    check(f"card count:{d['id']}", f'{d["slides"]} {unit[1]}</l-t>' in page.split(f'<li class="card" id="{d["id"]}"')[1].split('<li class="card"')[0])
for d in cat:
    card = page.split(f'<li class="card" id="{d["id"]}"')[1].split('<li class="card"')[0]
    check(f"Lue button:{d['id']}", (f'href="{d["file"]}?tila=lue"' in card) == d["read"], "the Lue button is on the card of a presentation of kalvot.js and on no other")
check("the Lue button is on every card of kalvot.js", sum(d["read"] for d in cat) >= 5)
check("a group is written only when it has a presentation", all(page.count(f'id="g{g}"') == (1 if any(d["group"] == g for d in cat) else 0) for g in esitykset.GROUPS))
check("no <img> without a preview", "<img" not in page)
check("the page is one-language-per-<l-t>", len(re.findall(r'<l-t lang="fi"', page)) == len(re.findall(r'<l-t lang="en"', page)))

# --- planted faults
tmp = copy_folder(); f = tmp / "esitykset" / "flare.html"
s = f.read_text(); s = re.sub(r' data-en-kysymys="[^"]*"', "", s, count=1); s = s.replace('data-ryhma="1"', 'data-ryhma="9"', 1); f.write_text(s)
e = " ".join(esitykset.validate(esitykset.collect(tmp / "esitykset", dates=False)))
check("a missing field and an unknown group are found", "data-en-kysymys" in e and "data-ryhma" in e, e)
shutil.rmtree(tmp)

# --- a new presentation appears with no edit of the template; the build writes the json and the page
tmp = copy_folder(); ex = tmp / "esitykset"; new = ex / "uusi-esitys.html"
src = (ex / "flare.html").read_text().replace('data-fi-title="', 'data-fi-title="Uusi ', 1)
new.write_text(src)
errs = esitykset.build(ex, ex)
check("build() of the copy passes", not errs, "; ".join(errs[:3]))
out = json.loads((ex / "esitykset.json").read_text()); html = (ex / "index.html").read_text()
check("the new presentation is in esitykset.json and on the page", "uusi-esitys" in [d["id"] for d in out] and 'href="uusi-esitys.html"' in html and esitykset.MARK not in html)
check("esitykset.json holds no private field", all(not k.startswith("_") for d in out for k in d))
shutil.rmtree(tmp)

# --- the date from git, never the modification time
g = pathlib.Path(tempfile.mkdtemp(prefix="esitykset-git-"))
def git(*a, env=None): return subprocess.run(["git", *a], cwd=g, capture_output=True, text=True, env=env)
git("init", "-q"); (g / "a.html").write_text("a"); (g / "b.html").write_text("b")
import os
env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
git("add", "a.html"); git("commit", "-q", "-m", "a", env={**env, "GIT_COMMITTER_DATE": "2026-03-04T10:00:00", "GIT_AUTHOR_DATE": "2026-03-04T10:00:00"})
git("add", "b.html"); git("commit", "-q", "-m", "b", env={**env, "GIT_COMMITTER_DATE": "2026-05-06T10:00:00", "GIT_AUTHOR_DATE": "2026-05-06T10:00:00"})
check("the date is the date of the last commit of the file", esitykset.git_date(g / "a.html", g) == "2026-03-04" and esitykset.git_date(g / "b.html", g) == "2026-05-06", f"{esitykset.git_date(g / 'a.html', g)}")
(g / "c.html").write_text("c"); check("a file that git does not know has no date", esitykset.git_date(g / "c.html", g) is None)
check("the date is written as the reader's own format", esitykset.date_text("2026-03-04", "fi") == "4.3.2026" and esitykset.date_text("2026-03-04", "en") == "4 Mar 2026")
shutil.rmtree(g)
d = dict(by["flare"], updated="2026-12-15", preview={"fi": "esikatselu/flare-fi.webp", "en": "esikatselu/flare-en.webp"})
c = esitykset.card(d)
check("a card with a preview", c.count("<img") == 2 and 'src="esikatselu/flare-fi.webp"' in c)
check("a card without a preview has no picture", "<img" not in esitykset.card(by["flare"]))
# work queue 87.21 (teacher 2026-12-25): a short card
check("the card has no text of the card, no date and no row of languages", 'class="d"' not in c and d["kortti"]["fi"] not in c and "15.12.2026" not in c and "FI · EN" not in c)
check("the card's row: minutes, slides, audience", c.count("<li>") == 3 and f'n. {d["minutes"]} min' in c and f'about {d["minutes"]} min' in c and "(arvio)" not in c and "≈" not in c)
check("the buttons say what they open", ">Avaa esitys<" in c and ">Open presentation<" in c and ">Lue tekstinä<" in c and ">Read as text<" in c)
check("a missing language is said on the card", "<li>FI</li>" in esitykset.card(dict(d, langs=["fi"])))

# --- the previews in a browser
try: import playwright, PIL; have = True
except ImportError: have = False
if have:
    import esitykset_esikatselut as pre
    site = pathlib.Path(tempfile.mkdtemp(prefix="esitykset-site-")); shutil.copytree(esitykset.EX, site / "esitykset")
    for name, target in (("vendor", esitykset.ROOT / "templates/vendor"), ("brand", esitykset.ROOT / "assets/shared/brand"), ("pics", esitykset.ROOT / "assets/shared/pics")):
        if target.exists(): os.symlink(target, site / name)
    check("the build step of the copy passes", not esitykset.build(site / "esitykset"))
    made = pre.render(site); errs = esitykset.build(site / "esitykset")
    check("a preview of every presentation in both languages", sorted(made) == sorted(f"{x}-{l}.webp" for x in files for l in ("fi", "en")), str(made))
    from PIL import Image
    sizes = {Image.open(site / "esitykset/esikatselu" / m).size for m in made}
    check("the previews are 480x270", sizes == {(480, 270)}, str(sizes))
    pg = (site / "esitykset/index.html").read_text()
    check("the page shows them", not errs and pg.count("<img") == 2 * len(files), f"{pg.count('<img')} images")
    check("the Finnish and English previews differ for a presentation with text on its first slide", (site / "esitykset/esikatselu/flare-fi.webp").read_bytes() != (site / "esitykset/esikatselu/flare-en.webp").read_bytes())
    shutil.rmtree(site)
else:
    print("the browser part was not run: Playwright or Pillow is missing")

for x in fails: print("FAIL", x)
print(f"{n - len(fails)} passed, {len(fails)} failed")
sys.exit(1 if fails else 0)
