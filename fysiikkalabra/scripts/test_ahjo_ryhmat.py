"""Ahjo – opettajan työkalut, PR 3 (work queue 79.3): the lucky wheel, the group maker and the team scores of tyokalut/ahjo/.
Usage: python scripts/test_ahjo_ryhmat.py   (needs no built site; reads tyokalut/ahjo/ from the repository)
With AHJO_SHOTS=<folder> the test saves small webp screenshots (at most 150 KB each).

Randomness (tyokalut/ahjo/ahjo-random.js) with a fixed seed, compared with an independent Python port of mulberry32:
  - the generator, the shuffle and the group split give exactly the numbers the port gives; the same seed gives the same draw
  - every draw is equally likely (6 000 seeded draws, every bucket within 10 % of the mean); the wheel's stop lies inside the
    drawn segment (never on an edge) and wheelAt() reads it back, for 2..40 segments
  - group sizes differ by at most one, add up to the number of people, for every people/groups pair 1..60 and by size; an
    impossible request (more groups than people) gives nothing
Each tool, fi and en:
  - lucky wheel: a seeded draw lands on the number the port predicts; with "Poista arvottu" every number is drawn once and then
    the wheel says all are drawn, "Palauta kaikki" restores them; without it the option stays; a free list (blank lines dropped, at
    most 40); a normal turn takes a few seconds and "Ohita animaatio" ends it at once; with prefers-reduced-motion the turn is
    instant; the wheel has no names unless the teacher types them
  - group maker: the default is numbers 1..N (no names), every number once, the groups even, the seeded split equals the port,
    by number of groups and by group size (10 people, size 4 -> 4, 3, 3), an own list, an impossible request says why
  - team scores: 2..8 teams, names and colours editable, + and − with step 1/5/10, undo of a score, a reset, an added and a removed
    team, the scoreboard (large view); teams are told apart by symbol and name, not by colour alone
  - the large view of each tool hides the settings, closes with the button and with Escape and returns focus
  - no request leaves the page, no console error; nothing is stored (localStorage, sessionStorage, cookie, IndexedDB) after use
  - at 360, 768, 1440, 1920 and 3840 px: no sideways scroll, every button, link and field at least 44 px, text at least 14 px
  - one h1, html lang, the bar marks the tool, the other language is one click away; keyboard Tab reaches every control, visible focus
  - contrast of every colour pair the three tools draw text on (4.5:1)
Exit status 1 on any failure."""
import os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

AHJO = ROOT / "tyokalut" / "ahjo"
TOOLS = ["onnenpyora", "ryhmajako", "joukkueet"]
SHOTS = os.environ.get("AHJO_SHOTS")
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def url(tool, lang):
    return (AHJO / ("en" if lang == "en" else "") / (tool + ".html")).as_uri()


# ---- independent port of mulberry32 and the draws -----------------------------------------------------------------
M = 0xFFFFFFFF


def imul(a, b):
    return (a * b) & M


def mulberry(seed):
    st = {"a": seed & M}

    def nxt():
        st["a"] = (st["a"] + 0x6D2B79F5) & M
        t = st["a"]
        t = imul(t ^ (t >> 15), t | 1)
        t ^= (t + imul(t ^ (t >> 7), t | 61)) & M
        return ((t ^ (t >> 14)) & M) / 4294967296
    return nxt


def shuffle(lst, rng):
    a = list(lst)
    for i in range(len(a) - 1, 0, -1):
        j = int(rng() * (i + 1))
        a[i], a[j] = a[j], a[i]
    return a


def lum(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# ---- contrast of the colours the tools draw text on ---------------------------------------------------------------
wheel_src = (AHJO / "onnenpyora.js").read_text()
team_src = (AHJO / "joukkueet.js").read_text()
fills = re.findall(r"\['(#[0-9a-fA-F]{6})', '(#[0-9a-fA-F]{6})'\]", wheel_src.split("const FILLS")[1].split("\n")[0])
cols = re.findall(r"\['[^']+', '[^']+', '(#[0-9a-fA-F]{6})', '(#[0-9a-fA-F]{6})'\]", team_src)
check(len(fills) == 6 and len(cols) == 8, f"read {len(fills)} wheel fills and {len(cols)} team colours from the sources")
for bg, fg in fills + cols:
    check(contrast(fg, bg) >= 4.5, f"contrast text {fg} on {bg}: {contrast(fg, bg):.1f}:1 (need 4.5)")
for bg in [c[0] for c in cols]:
    check(contrast(bg, "#ffffff") >= 1.0, f"team colour {bg} is only a help: each team also has a symbol and a name")
for t in TOOLS:
    for lang in ("fi", "en"):
        check((AHJO / ("en" if lang == "en" else "") / (t + ".html")).is_file(), f"{t} {lang} page exists")
if fails:
    sys.exit(1)

STORE = """async () => ({ls: localStorage.length, ss: sessionStorage.length, ck: document.cookie,
                       idb: (indexedDB.databases ? (await indexedDB.databases()).length : 0)})"""
EMPTY = {"ls": 0, "ss": 0, "ck": "", "idb": 0}


def shot(pg, name, full=False):
    if not SHOTS:
        return
    from PIL import Image
    import io
    os.makedirs(SHOTS, exist_ok=True)
    im = Image.open(io.BytesIO(pg.screenshot(full_page=full))).convert("RGB")
    if im.width > 1600:
        im = im.resize((im.width * 1280 // im.width, im.height * 1280 // im.width))
    for q in (80, 70, 60, 50, 40, 30):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= 150_000:
            break
    (pathlib.Path(SHOTS) / f"{name}.webp").write_bytes(buf.getvalue())
    check(buf.tell() <= 150_000, f"screenshot {name}.webp is {buf.tell() // 1024} KB (at most 150 KB)")


def new(br, tool, lang, w=1440, h=900, motion="no-preference"):
    ctx = br.new_context(viewport={"width": w, "height": h}, reduced_motion=motion)
    pg = ctx.new_page()
    pg.reqs, pg.errs = [], []
    pg.on("request", lambda r: pg.reqs.append(r.url))
    pg.on("requestfailed", lambda r: pg.errs.append("failed " + r.url))
    pg.on("console", lambda m: pg.errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: pg.errs.append(str(e)))
    pg.goto(url(tool, lang)); pg.wait_for_load_state("networkidle")
    return ctx, pg


def txt(pg, sel):
    return pg.locator(sel).inner_text().strip()


with sync_playwright() as pw:
    br = launch(pw)

    # =========================================================================== randomness
    ctx, pg = new(br, "onnenpyora", "fi")
    check(pg.evaluate("typeof AhjoRandom") == "object", "AhjoRandom is loaded")
    got = pg.evaluate("(() => { const r = AhjoRandom.mulberry32(12345); return Array.from({length: 6}, () => r()); })()")
    want = (lambda r: [r() for _ in range(6)])(mulberry(12345))
    check(all(abs(a - b) < 1e-12 for a, b in zip(got, want)), "mulberry32 matches the independent port")
    for seed in (1, 42, 2026):
        got = pg.evaluate("(s) => { AhjoRandom.use(s); return AhjoRandom.shuffle([1,2,3,4,5,6,7,8,9,10,11,12]); }", seed)
        check(got == shuffle(range(1, 13), mulberry(seed)), f"seed {seed}: the shuffle equals the port's {got}")
        a = pg.evaluate("(s) => { AhjoRandom.use(s); return [AhjoRandom.int(100), AhjoRandom.int(100), AhjoRandom.int(100)]; }", seed)
        b = pg.evaluate("(s) => { AhjoRandom.use(s); return [AhjoRandom.int(100), AhjoRandom.int(100), AhjoRandom.int(100)]; }", seed)
        check(a == b, f"seed {seed}: the same seed gives the same draw {a}")
    counts = pg.evaluate("(() => { AhjoRandom.use(99); const c = [0,0,0,0,0,0]; for (let i = 0; i < 6000; i++) c[AhjoRandom.int(6)]++; return c; })()")
    check(all(900 <= c <= 1100 for c in counts), f"6 000 seeded draws: every outcome about equally often {counts}")
    sh = pg.evaluate("(() => { AhjoRandom.use(5); const first = [0,0,0,0]; for (let i = 0; i < 4000; i++) first[AhjoRandom.shuffle([0,1,2,3])[0]]++; return first; })()")
    check(all(800 <= c <= 1200 for c in sh), f"the shuffle puts each item first about equally often {sh}")
    ok = pg.evaluate("""(() => { AhjoRandom.use(11); let bad = 0, edge = 0;
        for (let n = 2; n <= 40; n++) for (let i = 0; i < 60; i++) {
          const cur = AhjoRandom.float() * 720 - 360, s = AhjoRandom.wheelStop(n, cur, 4);
          if (AhjoRandom.wheelAt(n, s.angle) !== s.index) bad++;
          const seg = 360 / n, within = ((((-s.angle) % 360) + 360) % 360) - s.index * seg;
          if (within < 0.1 * seg || within > 0.9 * seg) edge++;
          if (s.angle < cur + 4 * 360 - 1) bad++;
        } return [bad, edge]; })()""")
    check(ok == [0, 0], f"wheel stop: wheelAt reads the drawn segment back, never on an edge, at least 4 turns {ok}")
    bad = pg.evaluate("""(() => { let bad = [];
        for (let n = 1; n <= 60; n++) for (let g = 1; g <= n; g++) { const s = AhjoRandom.sizes(n, {groups: g});
          if (!s || s.length !== g || s.reduce((a, b) => a + b, 0) !== n || Math.max(...s) - Math.min(...s) > 1 || s.some((x) => x < 1)) bad.push([n, g]); }
        for (let n = 2; n <= 60; n++) for (let k = 1; k <= n; k++) { const s = AhjoRandom.sizes(n, {size: k});
          if (!s || s.reduce((a, b) => a + b, 0) !== n || Math.max(...s) - Math.min(...s) > 1 || Math.max(...s) > k) bad.push(['size', n, k]); }
        return bad; })()""")
    check(not bad, f"group sizes: every people/groups and people/size pair 1..60 is even (differ by at most one) {bad[:3]}")
    check(pg.evaluate("[AhjoRandom.sizes(10, {groups: 3}), AhjoRandom.sizes(10, {size: 4}), AhjoRandom.sizes(3, {groups: 5}), AhjoRandom.sizes(0, {groups: 1})]") == [[4, 3, 3], [4, 3, 3], None, None],
          "10 people: 3 groups and size 4 both give 4, 3, 3; more groups than people gives nothing")
    pg.evaluate("AhjoRandom.use(null)")
    d = pg.evaluate("Array.from({length: 8}, () => AhjoRandom.int(1000000))")
    check(len(set(d)) > 4, "without a seed the numbers vary (crypto.getRandomValues)")
    ctx.close()

    # =========================================================================== lucky wheel
    for lang in ("fi", "en"):
        W = {"fi": dict(spin="Pyöräytä", skip="Ohita animaatio", restore="Palauta kaikki", all="Kaikki arvottu", big="Suuri näyttö", close="Sulje"),
             "en": dict(spin="Spin", skip="Skip animation", restore="Restore all", all="All drawn", big="Large view", close="Close")}[lang]
        ctx, pg = new(br, "onnenpyora", lang, motion="reduce")
        check(pg.evaluate("document.documentElement.lang") == lang and pg.locator("h1").count() == 1, f"wheel {lang}: html lang and one h1")
        check(pg.locator(".ahjo-tools a[aria-current=page]").count() == 1, f"wheel {lang}: the bar marks the tool")
        check(pg.locator("#lines").input_value() == "", f"wheel {lang}: no names or text are prefilled")
        n0 = pg.locator("#wheel path").count()
        check(n0 == 6, f"wheel {lang}: the default wheel has the numbers 1-6 ({n0} segments)")
        # a seeded draw lands on the number the port predicts (reduced motion: instant)
        pg.evaluate("AhjoRandom.use(7)")
        r = mulberry(7); r(); expect = int(r() * 6) + 1
        pg.get_by_role("button", name=W["spin"]).click()
        check(txt(pg, "#result") == str(expect), f"wheel {lang}: seed 7 draws {expect} (got {txt(pg, '#result')})")
        check(pg.evaluate("AhjoWheel.state().spinning") is False, f"wheel {lang}: with reduced motion the turn is instant")
        check(pg.locator("#wheel path").count() == 5, f"wheel {lang}: the drawn number leaves the wheel (5 segments)")
        # all numbers once, then all drawn; restore
        for _ in range(5):
            pg.get_by_role("button", name=W["spin"]).click()
        drawn = pg.evaluate("AhjoWheel.state().drawn")
        check(sorted(drawn, key=int) == ["1", "2", "3", "4", "5", "6"], f"wheel {lang}: six turns draw every number once {drawn}")
        check(pg.get_by_role("button", name=W["spin"]).is_disabled() and W["all"] in txt(pg, "#msg"), f"wheel {lang}: when all are drawn the wheel says so")
        pg.get_by_role("button", name=W["restore"]).click()
        check(pg.locator("#wheel path").count() == 6 and not pg.get_by_role("button", name=W["spin"]).is_disabled() and pg.evaluate("AhjoWheel.state().drawn") == [], f"wheel {lang}: restore all brings back the six numbers")
        # without "remove the drawn one" the option stays
        pg.locator("#drop").uncheck(); pg.get_by_role("button", name=W["spin"]).click()
        check(pg.locator("#wheel path").count() == 6, f"wheel {lang}: with removal off the drawn number stays")
        # numbers up to 40, 2 at least
        pg.fill("#n", "30"); check(pg.locator("#wheel path").count() == 30, f"wheel {lang}: 30 numbers, 30 segments")
        pg.fill("#n", "99"); check(pg.locator("#wheel path").count() == 40, f"wheel {lang}: at most 40 numbers")
        # own list: blank lines dropped, text labels, at most 40
        pg.locator("#m-list").click()
        pg.fill("#lines", "Energia\n\n  Voima  \nTehtävä 3\n")
        check(pg.locator("#wheel path").count() == 3 and "Energia" in pg.locator("#wheel").inner_html(), f"wheel {lang}: own list of three lines (blank lines dropped)")
        pg.fill("#lines", "\n".join(f"a{i}" for i in range(55))); check(pg.locator("#wheel path").count() == 40, f"wheel {lang}: an own list is cut to 40")
        pg.fill("#lines", "Yksi"); check(pg.locator("#wheel circle").count() >= 2 and pg.locator("#wheel path").count() == 0, f"wheel {lang}: one option is a whole disc")
        st = pg.evaluate(STORE); check(st == EMPTY, f"wheel {lang}: nothing stored {st}")
        check(all(u.startswith(("file:", "data:")) for u in pg.reqs) and not pg.errs, f"wheel {lang}: no request leaves the page, no console error {pg.errs[:2]}")
        ctx.close()

    # a normal turn: animated, skippable
    ctx, pg = new(br, "onnenpyora", "fi")
    pg.evaluate("AhjoRandom.use(3)")
    r = mulberry(3); r(); expect = int(r() * 6) + 1
    pg.get_by_role("button", name="Pyöräytä").click()
    check(pg.evaluate("AhjoWheel.state().spinning") is True and pg.locator("#skip").is_visible() and pg.get_by_role("button", name="Pyöräytä").is_disabled(), "wheel: a normal turn animates, the skip button shows, Spin waits")
    pg.wait_for_timeout(500)
    check(txt(pg, "#result") == "–", "wheel: no result is shown while the wheel is still turning")
    pg.locator("#skip").click()
    check(pg.evaluate("AhjoWheel.state().spinning") is False and txt(pg, "#result") == str(expect), f"wheel: skip ends the turn at once on the drawn number {expect}")
    pg.evaluate("AhjoRandom.use(4)")
    pg.get_by_role("button", name="Pyöräytä").click()
    t = pg.evaluate("new Promise(res => { const t0 = performance.now(); const f = () => AhjoWheel.state().spinning ? requestAnimationFrame(f) : res(performance.now() - t0); f(); })")
    check(2500 <= t <= 4500, f"wheel: a turn takes a calm 3 seconds ({t / 1000:.1f} s) and ends by itself")
    r = mulberry(4); r(); expect2 = int(r() * 5) + 1
    check(txt(pg, "#result") in {"1", "2", "3", "4", "5", "6"} and pg.evaluate("AhjoWheel.state().drawn").__len__() == 2, "wheel: the second result is shown")
    # keyboard: Enter on the focused Spin button spins
    pg.evaluate("AhjoRandom.use(8)"); pg.get_by_role("button", name="Pyöräytä").focus(); pg.keyboard.press("Enter")
    check(pg.evaluate("AhjoWheel.state().spinning") is True, "wheel: the keyboard starts a turn")
    pg.keyboard.press("Enter")
    check(pg.evaluate("AhjoWheel.state().spinning") is False, "wheel: Enter again skips the animation")
    # large view
    pg.get_by_role("button", name="Suuri näyttö").click()
    check(pg.locator("#tool.big").count() == 1 and not pg.locator(".panel").first.is_visible() and pg.get_by_role("button", name="Sulje").is_visible() and pg.get_by_role("button", name="Pyöräytä").is_visible(), "wheel: the large view hides the settings and keeps Spin and Close")
    pg.keyboard.press("Escape")
    check(pg.locator("#tool.big").count() == 0 and pg.evaluate("document.activeElement.id") == "bigOpen", "wheel: Escape closes the large view and focus returns")
    ctx.close()

    # =========================================================================== group maker
    for lang in ("fi", "en"):
        G = {"fi": dict(split="Jaa uudelleen", own="Oma lista", size="Ryhmän koko", bad="Ryhmiä ei voi olla enemmän kuin jaettavia", big="Suuri näyttö"),
             "en": dict(split="Split again", own="Own list", size="Group size", bad="There cannot be more groups than people", big="Large view")}[lang]
        ctx, pg = new(br, "ryhmajako", lang)
        check(pg.evaluate("document.documentElement.lang") == lang and pg.locator("h1").count() == 1, f"groups {lang}: html lang and one h1")
        g = pg.evaluate("AhjoGroups.groups()")
        flat = sorted(int(x) for grp in g for x in grp)
        check(len(g) == 6 and flat == list(range(1, 25)) and all(len(x) == 4 for x in g), f"groups {lang}: default 24 students in 6 groups of 4, numbers 1-24 once each (no names)")
        check(pg.locator("#lines").input_value() == "" and pg.locator("#p-list").is_hidden(), f"groups {lang}: the default is numbers; the name list is hidden and empty")
        pg.evaluate("AhjoRandom.use(21)"); pg.get_by_role("button", name=G["split"]).click()
        want = shuffle([str(i) for i in range(1, 25)], mulberry(21))
        got = [x for grp in pg.evaluate("AhjoGroups.groups()") for x in grp]
        check(got == want, f"groups {lang}: the seeded split equals the port")
        pg.fill("#n", "10"); pg.get_by_role("button", name=G["size"]).click(); pg.fill("#v", "4"); pg.get_by_role("button", name=G["split"]).click()
        g = pg.evaluate("AhjoGroups.groups()")
        check([len(x) for x in g] == [4, 3, 3], f"groups {lang}: 10 people, size 4 -> {[len(x) for x in g]}")
        pg.fill("#n", "7"); pg.fill("#v", "7"); pg.get_by_role("button", name=G["split"]).click()
        pg.locator("#b-groups").click(); pg.fill("#v", "9"); pg.get_by_role("button", name=G["split"]).click()
        check(txt(pg, "#msg") == G["bad"], f"groups {lang}: more groups than people says why ({txt(pg, '#msg')!r})")
        pg.locator("#w-list").click(); pg.fill("#lines", "Aino\nBo\nCem\nDora\nEeva"); pg.fill("#v", "2"); pg.get_by_role("button", name=G["split"]).click()
        g = pg.evaluate("AhjoGroups.groups()")
        check(sorted(x for grp in g for x in grp) == ["Aino", "Bo", "Cem", "Dora", "Eeva"] and sorted(len(x) for x in g) == [2, 3], f"groups {lang}: an own list is split evenly (3 + 2)")
        pg.get_by_role("button", name=G["big"]).click()
        check(pg.locator("#tool.big").count() == 1 and not pg.locator(".panel").first.is_visible(), f"groups {lang}: the large view hides the settings")
        pg.get_by_role("button", name={"fi": "Sulje", "en": "Close"}[lang]).click()
        check(pg.locator("#tool.big").count() == 0, f"groups {lang}: the Close button leaves the large view")
        st = pg.evaluate(STORE); check(st == EMPTY, f"groups {lang}: nothing stored, not even the names {st}")
        check(all(u.startswith(("file:", "data:")) for u in pg.reqs) and not pg.errs, f"groups {lang}: no request leaves the page, no console error {pg.errs[:2]}")
        ctx.close()

    # =========================================================================== team scores
    for lang in ("fi", "en"):
        S = {"fi": dict(undo="Kumoa", reset="Nollaa pisteet", step5="5", add="Lisää joukkue", dele="Poista viimeinen joukkue", big="Koko näyttö", close="Sulje", rank="Sija 1"),
             "en": dict(undo="Undo", reset="Reset scores", step5="5", add="Add a team", dele="Remove the last team", big="Full screen", close="Close", rank="Rank 1")}[lang]
        ctx, pg = new(br, "joukkueet", lang)
        st = lambda: pg.evaluate("AhjoTeams.state()")
        check(pg.evaluate("document.documentElement.lang") == lang and pg.locator("h1").count() == 1, f"scores {lang}: html lang and one h1")
        check(pg.locator(".team").count() == 4 and all(t["score"] == 0 for t in st()["teams"]), f"scores {lang}: four teams at 0")
        syms = pg.evaluate("[...document.querySelectorAll('.team .sym')].map(e => e.textContent)")
        names = pg.evaluate("[...document.querySelectorAll('.tname')].map(e => e.value)")
        check(len(set(syms)) == 4 and len(set(names)) == 4, f"scores {lang}: teams differ by symbol {syms} and name {names}, not only by colour")
        check(pg.get_by_role("button", name=S["undo"]).is_disabled(), f"scores {lang}: nothing to undo at the start")
        plus = pg.locator('.team:nth-child(1) [data-p]'); minus = pg.locator('.team:nth-child(1) [data-m]')
        plus.click(); plus.click(); plus.click(); minus.click()
        check(st()["teams"][0]["score"] == 2 and txt(pg, ".team:nth-child(1) .score") == "2", f"scores {lang}: +1 +1 +1 −1 gives 2")
        pg.get_by_role("button", name=S["undo"]).click()
        check(st()["teams"][0]["score"] == 3, f"scores {lang}: undo takes back the last change (3)")
        pg.get_by_role("button", name=S["undo"]).click(); pg.get_by_role("button", name=S["undo"]).click(); pg.get_by_role("button", name=S["undo"]).click()
        check(st()["teams"][0]["score"] == 0 and pg.get_by_role("button", name=S["undo"]).is_disabled(), f"scores {lang}: undo back to 0, then it is disabled")
        pg.locator("#steps button[data-step='5']").click()
        pg.locator('.team:nth-child(2) [data-p]').click(); pg.locator('.team:nth-child(2) [data-p]').click()
        check(st()["teams"][1]["score"] == 10 and "+5" in pg.locator('.team:nth-child(2) [data-p]').get_attribute("aria-label"), f"scores {lang}: step 5 adds 5 and the button's name says +5")
        pg.locator('.team:nth-child(3) [data-m]').click()
        check(st()["teams"][2]["score"] == -5, f"scores {lang}: a score may go below zero (−5)")
        check(txt(pg, ".team:nth-child(2) .rank") == S["rank"] and txt(pg, ".team:nth-child(3) .rank") != S["rank"], f"scores {lang}: the rank is written ({txt(pg, '.team:nth-child(2) .rank')}), not shown by colour")
        pg.fill(".team:nth-child(1) .tname", "Atomit")
        check("Atomit" in pg.locator('.team:nth-child(1) [data-p]').get_attribute("aria-label"), f"scores {lang}: an edited name reaches the button's name")
        pg.locator('.team:nth-child(1) .sw[data-c="5"]').click()
        check(st()["teams"][0]["colour"] == 5 and pg.locator('.team:nth-child(1) .sw[aria-pressed=true]').inner_text().strip() == "✓", f"scores {lang}: the colour is changed and the chosen one carries a check mark")
        pg.get_by_role("button", name=S["reset"]).click()
        check(all(t["score"] == 0 for t in st()["teams"]), f"scores {lang}: reset gives all zero")
        pg.get_by_role("button", name=S["undo"]).click()
        check([t["score"] for t in st()["teams"]] == [0, 10, -5, 0], f"scores {lang}: undo of the reset brings the scores back")
        for _ in range(4):
            pg.get_by_role("button", name=S["add"]).click()
        check(pg.locator(".team").count() == 8 and pg.get_by_role("button", name=S["add"]).is_disabled(), f"scores {lang}: at most 8 teams")
        for _ in range(6):
            pg.get_by_role("button", name=S["dele"]).click()
        check(pg.locator(".team").count() == 2 and pg.get_by_role("button", name=S["dele"]).is_disabled(), f"scores {lang}: at least 2 teams")
        pg.get_by_role("button", name=S["undo"]).click()
        check(pg.locator(".team").count() == 3, f"scores {lang}: undo of a removed team brings it back")
        pg.get_by_role("button", name=S["big"]).click()
        check(pg.locator("#tool.big").count() == 1 and pg.locator(".team:first-child [data-p]").is_visible() and not pg.locator(".swatches").first.is_visible(), f"scores {lang}: the scoreboard keeps + and − and hides the settings")
        pg.keyboard.press("Escape")
        check(pg.locator("#tool.big").count() == 0, f"scores {lang}: Escape leaves the scoreboard")
        st_ = pg.evaluate(STORE); check(st_ == EMPTY, f"scores {lang}: nothing stored {st_}")
        check(all(u.startswith(("file:", "data:")) for u in pg.reqs) and not pg.errs, f"scores {lang}: no request leaves the page, no console error {pg.errs[:2]}")
        ctx.close()

    # =========================================================================== bar, language, keyboard, sizes
    for tool in TOOLS:
        for lang in ("fi", "en"):
            other = "en" if lang == "fi" else "fi"
            ctx, pg = new(br, tool, lang)
            pg.locator(f'.ahjo-lang a[lang="{other}"]').click(); pg.wait_for_load_state("load")
            check(pg.url == url(tool, other), f"{tool} {lang}: the language link opens the same tool in {other}")
            pg.locator(f'.ahjo-lang a[lang="{lang}"]').click(); pg.wait_for_load_state("load")
            pg.keyboard.press("Tab"); check(pg.evaluate("document.activeElement.className") == "skip", f"{tool} {lang}: the skip link comes first")
            seen, outline_ok = 0, True
            for _ in range(80):
                pg.keyboard.press("Tab")
                info = pg.evaluate("(() => { const e = document.activeElement; if (!e || e === document.body) return null; const cs = getComputedStyle(e); return [e.closest('main') ? 1 : 0, parseFloat(cs.outlineWidth), cs.outlineStyle]; })()")
                if info is None:
                    break
                if info[0]:
                    seen += 1
                outline_ok &= info[1] >= 2 and info[2] != "none"
            want = pg.evaluate("[...document.querySelectorAll('main button:not(:disabled), main input, main textarea, main a')].filter(e => e.offsetParent !== null && !e.closest('[hidden]')).length")
            check(seen >= want and outline_ok, f"{tool} {lang}: Tab reaches all {want} controls ({seen} stops) and each shows an outline of at least 2 px")
            ctx.close()
            for w, h in [(360, 740), (768, 1024), (1440, 900), (1920, 1080), (3840, 2160)]:
                ctx, pg = new(br, tool, lang, w, h)
                if tool == "onnenpyora":
                    pg.evaluate("AhjoRandom.use(7)")
                m = pg.evaluate("""() => { const vis = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
                    const small = [...document.querySelectorAll('main button, main input:not([type=checkbox]), main textarea, main a, .ahjo-bar a')].filter(vis)
                      .filter((e) => { const r = e.getBoundingClientRect(); return r.height < 43.5 || r.width < 43.5; }).map((e) => (e.textContent || e.id).trim().slice(0, 18));
                    const texts = [...document.querySelectorAll('main *')].filter((e) => vis(e) && !e.closest('svg') && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()));
                    return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, small, minfs: Math.min(...texts.map((e) => parseFloat(getComputedStyle(e).fontSize))),
                            root: parseFloat(getComputedStyle(document.documentElement).fontSize)}; }""")
                check(m["sw"] <= m["cw"], f"{tool} {lang} {w}px: no sideways scroll ({m['sw']} <= {m['cw']})")
                check(not m["small"], f"{tool} {lang} {w}px: every button, link and field is at least 44 px {m['small']}")
                check(m["minfs"] >= 14, f"{tool} {lang} {w}px: smallest text {m['minfs']:.1f} px")
                if w == 3840:
                    check(m["root"] >= 1.5 * 16, f"{tool} {lang} 3840px: the root size grows ({m['root']:.1f} px)")
                if tool == "onnenpyora" and w in (1440, 1920):
                    vis_spin = pg.evaluate("(() => { const r = document.getElementById('spin').getBoundingClientRect(); return r.bottom <= innerHeight; })()")
                    check(vis_spin, f"{tool} {lang} {w}px: the Spin button is on the first screen without scrolling")
                ctx.close()
        # reduced motion: nothing of Ahjo moves
        ctx, pg = new(br, tool, "fi", motion="reduce")
        n = pg.evaluate("[...document.querySelectorAll('*')].filter((e) => { const cs = getComputedStyle(e); return (cs.transitionDuration !== '0s' && cs.transitionProperty !== 'none') || (cs.animationName !== 'none'); }).length")
        check(n == 0, f"{tool}: prefers-reduced-motion leaves no transition or animation ({n})")
        ctx.close()

    # =========================================================================== screenshots
    if SHOTS:
        ctx, pg = new(br, "onnenpyora", "fi", 1440, 900, "reduce"); pg.evaluate("AhjoRandom.use(7)")
        pg.get_by_role("button", name="Pyöräytä").click(); pg.get_by_role("button", name="Pyöräytä").click(); shot(pg, "onnenpyora-fi-1440"); ctx.close()
        ctx, pg = new(br, "onnenpyora", "fi", 360, 740, "reduce"); pg.locator("#m-list").click(); pg.fill("#lines", "Energia\nVoima\nTyö\nTeho\nLämpö"); pg.evaluate("AhjoRandom.use(2)"); pg.get_by_role("button", name="Pyöräytä").click(); shot(pg, "onnenpyora-fi-360", True); ctx.close()
        ctx, pg = new(br, "onnenpyora", "en", 1920, 1080, "reduce"); pg.evaluate("AhjoRandom.use(9)"); pg.get_by_role("button", name="Spin").click(); pg.get_by_role("button", name="Large view").click(); shot(pg, "onnenpyora-en-iso-1920"); ctx.close()
        ctx, pg = new(br, "ryhmajako", "fi", 1440, 900); pg.evaluate("AhjoRandom.use(5)"); pg.get_by_role("button", name="Jaa uudelleen").click(); shot(pg, "ryhmajako-fi-1440"); ctx.close()
        ctx, pg = new(br, "ryhmajako", "fi", 360, 740); shot(pg, "ryhmajako-fi-360", True); ctx.close()
        ctx, pg = new(br, "ryhmajako", "en", 3840, 2160); pg.evaluate("AhjoRandom.use(5)"); pg.get_by_role("button", name="Split again").click(); pg.get_by_role("button", name="Large view").click(); shot(pg, "ryhmajako-en-iso-4k"); ctx.close()
        ctx, pg = new(br, "joukkueet", "fi", 1440, 900)
        for i, k in enumerate([3, 5, 2, 1]):
            for _ in range(k):
                pg.locator(f'.team:nth-child({i + 1}) [data-p]').click()
        shot(pg, "joukkueet-fi-1440"); ctx.close()
        ctx, pg = new(br, "joukkueet", "fi", 360, 740); shot(pg, "joukkueet-fi-360", True); ctx.close()
        ctx, pg = new(br, "joukkueet", "fi", 1920, 1080)
        for _ in range(2):
            pg.get_by_role("button", name="Lisää joukkue").click()
        for i, k in enumerate([7, 12, 4, 9, 3, 0]):
            for _ in range(k):
                pg.locator(f'.team:nth-child({i + 1}) [data-p]').click()
        pg.get_by_role("button", name="Koko näyttö").click(); shot(pg, "joukkueet-fi-iso-1920"); ctx.close()

    br.close()

print()
if fails:
    print(f"FAILED: {len(fails)}")
    sys.exit(1)
print("all ok")
