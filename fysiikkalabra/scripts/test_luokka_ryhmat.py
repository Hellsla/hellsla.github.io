"""Luokkahuonetyökalut, PR 3 (work queue 79.3): the lucky wheel, the group maker and the team scores of tyokalut/luokka/.
Usage: python scripts/test_luokka_ryhmat.py   (needs no built site; reads tyokalut/luokka/ from the repository)
With LUOKKA_SHOTS=<folder> the test saves small webp screenshots (at most 150 KB each).

Randomness (tyokalut/luokka/luokka-random.js) with a fixed seed, compared with an independent Python port of mulberry32:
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
  - table map (group maker, "Pöydät"): tables on a free area with 2, 3 or 4 seats each (for all and per table), names and colours, a seeded
    seating equal to the port, as even as the seats allow, a table can be locked and keeps its people, dragging with the mouse, the arrow keys on a
    table's Siirrä button and the four arrow buttons all move a table, an own list is shortened to "Etunimi S" and stays in memory, PNG and SVG of the
    whole map are made locally (a real PNG of 1920 px, an SVG with the table names) without any request, nothing is stored
  - lucky wheel numbers stay upright (screen rotation 0) while the wheel turns and when it stops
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

LUOKKA = ROOT / "tyokalut" / "luokka"
TOOLS = ["onnenpyora", "ryhmajako", "joukkueet"]
SHOTS = os.environ.get("LUOKKA_SHOTS")
fails = []


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def url(tool, lang):
    return (LUOKKA / ("en" if lang == "en" else "") / (tool + ".html")).as_uri()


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
wheel_src = (LUOKKA / "onnenpyora.js").read_text()
team_src = (LUOKKA / "luokka-ryhmat.js").read_text()
fills = re.findall(r"\['(#[0-9a-fA-F]{6})', '(#[0-9a-fA-F]{6})'\]", wheel_src.split("const FILLS")[1].split("\n")[0])
cols = re.findall(r"\['[^']+', '[^']+', '(#[0-9a-fA-F]{6})', '(#[0-9a-fA-F]{6})'\]", team_src)
check(len(fills) == 6 and len(cols) == 8, f"read {len(fills)} wheel fills and {len(cols)} team colours from the sources")
for bg, fg in fills + cols:
    check(contrast(fg, bg) >= 4.5, f"contrast text {fg} on {bg}: {contrast(fg, bg):.1f}:1 (need 4.5)")
for bg in [c[0] for c in cols]:
    check(contrast(bg, "#ffffff") >= 1.0, f"team colour {bg} is only a help: each team also has a symbol and a name")
for t in TOOLS:
    for lang in ("fi", "en"):
        check((LUOKKA / ("en" if lang == "en" else "") / (t + ".html")).is_file(), f"{t} {lang} page exists")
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
    pg.evaluate("window.scrollTo(0, 0)")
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
    check(pg.evaluate("typeof LuokkaRandom") == "object", "LuokkaRandom is loaded")
    got = pg.evaluate("(() => { const r = LuokkaRandom.mulberry32(12345); return Array.from({length: 6}, () => r()); })()")
    want = (lambda r: [r() for _ in range(6)])(mulberry(12345))
    check(all(abs(a - b) < 1e-12 for a, b in zip(got, want)), "mulberry32 matches the independent port")
    for seed in (1, 42, 2026):
        got = pg.evaluate("(s) => { LuokkaRandom.use(s); return LuokkaRandom.shuffle([1,2,3,4,5,6,7,8,9,10,11,12]); }", seed)
        check(got == shuffle(range(1, 13), mulberry(seed)), f"seed {seed}: the shuffle equals the port's {got}")
        a = pg.evaluate("(s) => { LuokkaRandom.use(s); return [LuokkaRandom.int(100), LuokkaRandom.int(100), LuokkaRandom.int(100)]; }", seed)
        b = pg.evaluate("(s) => { LuokkaRandom.use(s); return [LuokkaRandom.int(100), LuokkaRandom.int(100), LuokkaRandom.int(100)]; }", seed)
        check(a == b, f"seed {seed}: the same seed gives the same draw {a}")
    counts = pg.evaluate("(() => { LuokkaRandom.use(99); const c = [0,0,0,0,0,0]; for (let i = 0; i < 6000; i++) c[LuokkaRandom.int(6)]++; return c; })()")
    check(all(900 <= c <= 1100 for c in counts), f"6 000 seeded draws: every outcome about equally often {counts}")
    sh = pg.evaluate("(() => { LuokkaRandom.use(5); const first = [0,0,0,0]; for (let i = 0; i < 4000; i++) first[LuokkaRandom.shuffle([0,1,2,3])[0]]++; return first; })()")
    check(all(800 <= c <= 1200 for c in sh), f"the shuffle puts each item first about equally often {sh}")
    ok = pg.evaluate("""(() => { LuokkaRandom.use(11); let bad = 0, edge = 0;
        for (let n = 2; n <= 40; n++) for (let i = 0; i < 60; i++) {
          const cur = LuokkaRandom.float() * 720 - 360, s = LuokkaRandom.wheelStop(n, cur, 4);
          if (LuokkaRandom.wheelAt(n, s.angle) !== s.index) bad++;
          const seg = 360 / n, within = ((((-s.angle) % 360) + 360) % 360) - s.index * seg;
          if (within < 0.1 * seg || within > 0.9 * seg) edge++;
          if (s.angle < cur + 4 * 360 - 1) bad++;
        } return [bad, edge]; })()""")
    check(ok == [0, 0], f"wheel stop: wheelAt reads the drawn segment back, never on an edge, at least 4 turns {ok}")
    bad = pg.evaluate("""(() => { let bad = [];
        for (let n = 1; n <= 60; n++) for (let g = 1; g <= n; g++) { const s = LuokkaRandom.sizes(n, {groups: g});
          if (!s || s.length !== g || s.reduce((a, b) => a + b, 0) !== n || Math.max(...s) - Math.min(...s) > 1 || s.some((x) => x < 1)) bad.push([n, g]); }
        for (let n = 2; n <= 60; n++) for (let k = 1; k <= n; k++) { const s = LuokkaRandom.sizes(n, {size: k});
          if (!s || s.reduce((a, b) => a + b, 0) !== n || Math.max(...s) - Math.min(...s) > 1 || Math.max(...s) > k) bad.push(['size', n, k]); }
        return bad; })()""")
    check(not bad, f"group sizes: every people/groups and people/size pair 1..60 is even (differ by at most one) {bad[:3]}")
    check(pg.evaluate("[LuokkaRandom.sizes(10, {groups: 3}), LuokkaRandom.sizes(10, {size: 4}), LuokkaRandom.sizes(3, {groups: 5}), LuokkaRandom.sizes(0, {groups: 1})]") == [[4, 3, 3], [4, 3, 3], None, None],
          "10 people: 3 groups and size 4 both give 4, 3, 3; more groups than people gives nothing")
    bad = pg.evaluate("""(() => { LuokkaRandom.use(17); let bad = 0;
        for (let k = 0; k < 400; k++) { const caps = Array.from({length: 1 + LuokkaRandom.int(9)}, () => 2 + LuokkaRandom.int(3)), tot = caps.reduce((a, b) => a + b, 0), m = LuokkaRandom.int(tot + 1);
          const sz = LuokkaRandom.spread(m, caps);
          if (!sz || sz.reduce((a, b) => a + b, 0) !== m || sz.some((x, i) => x > caps[i])) { bad++; continue; }
          for (let i = 0; i < sz.length; i++) for (let j = 0; j < sz.length; j++) if (sz[i] < caps[i] && sz[i] < sz[j] - 1) bad++; }
        return [bad, LuokkaRandom.spread(13, [4, 4, 4]), LuokkaRandom.spread(12, [4, 4, 4])]; })()""")
    check(bad[0] == 0 and bad[1] is None and bad[2] == [4, 4, 4], f"spread: 400 seeded cases fill seats as evenly as they allow, never over a table's seats; too many people gives nothing {bad}")
    pg.evaluate("LuokkaRandom.use(null)")
    d = pg.evaluate("Array.from({length: 8}, () => LuokkaRandom.int(1000000))")
    check(len(set(d)) > 4, "without a seed the numbers vary (crypto.getRandomValues)")
    ctx.close()

    # =========================================================================== lucky wheel
    for lang in ("fi", "en"):
        W = {"fi": dict(spin="Pyöräytä", skip="Ohita animaatio", restore="Palauta kaikki", all="Kaikki arvottu", big="Suuri näyttö", close="Sulje"),
             "en": dict(spin="Spin", skip="Skip animation", restore="Restore all", all="All drawn", big="Large view", close="Close")}[lang]
        ctx, pg = new(br, "onnenpyora", lang, motion="reduce")
        check(pg.evaluate("document.documentElement.lang") == lang and pg.locator("h1").count() == 1, f"wheel {lang}: html lang and one h1")
        check(pg.locator(".luokka-tools a[aria-current=page]").count() == 1, f"wheel {lang}: the bar marks the tool")
        check(pg.locator("#lines").input_value() == "", f"wheel {lang}: no names or text are prefilled")
        n0 = pg.locator("#wheel path").count()
        check(n0 == 6, f"wheel {lang}: the default wheel has the numbers 1-6 ({n0} segments)")
        # a seeded draw lands on the number the port predicts (reduced motion: instant)
        pg.evaluate("LuokkaRandom.use(7)")
        r = mulberry(7); r(); expect = int(r() * 6) + 1
        pg.get_by_role("button", name=W["spin"]).click()
        check(txt(pg, "#result") == str(expect), f"wheel {lang}: seed 7 draws {expect} (got {txt(pg, '#result')})")
        check(pg.evaluate("LuokkaWheel.state().spinning") is False, f"wheel {lang}: with reduced motion the turn is instant")
        check(pg.locator("#wheel path:not(.hit)").count() == 6 and pg.locator("#wheel path.hit").count() == 1, f"wheel {lang}: the drawn number stays marked under the pointer until the next turn")
        # all numbers once, then all drawn; restore
        pg.get_by_role("button", name=W["spin"]).click()
        check(pg.locator("#wheel path:not(.hit)").count() == 5, f"wheel {lang}: the drawn number leaves the wheel at the next turn (5 segments)")
        for _ in range(4):
            pg.get_by_role("button", name=W["spin"]).click()
        drawn = pg.evaluate("LuokkaWheel.state().drawn")
        check(sorted(drawn, key=int) == ["1", "2", "3", "4", "5", "6"], f"wheel {lang}: six turns draw every number once {drawn}")
        check(pg.get_by_role("button", name=W["spin"]).is_disabled() and W["all"] in txt(pg, "#msg"), f"wheel {lang}: when all are drawn the wheel says so")
        pg.get_by_role("button", name=W["restore"]).click()
        check(pg.locator("#wheel path").count() == 6 and not pg.get_by_role("button", name=W["spin"]).is_disabled() and pg.evaluate("LuokkaWheel.state().drawn") == [], f"wheel {lang}: restore all brings back the six numbers")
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
    pg.evaluate("LuokkaRandom.use(3)")
    r = mulberry(3); r(); expect = int(r() * 6) + 1
    pg.get_by_role("button", name="Pyöräytä").click()
    check(pg.evaluate("LuokkaWheel.state().spinning") is True and pg.locator("#skip").is_visible() and pg.get_by_role("button", name="Pyöräytä").is_disabled(), "wheel: a normal turn animates, the skip button shows, Spin waits")
    pg.wait_for_timeout(500)
    check(txt(pg, "#result") == "–", "wheel: no result is shown while the wheel is still turning")
    UP = """(() => { const t = [...document.querySelectorAll('#wheel text.up')]; return t.length ? Math.max(...t.map((e) => { const m = e.getScreenCTM(); let a = Math.atan2(m.b, m.a) * 180 / Math.PI; return Math.abs(((a + 540) % 360) - 180) > 0 ? Math.min(Math.abs(a), 360 - Math.abs(a)) : 0; })) : -1; })()"""
    u = pg.evaluate(UP)
    check(0 <= u < 1, f"wheel: the numbers stay upright while the wheel turns (screen rotation {u:.2f} degrees)")
    pg.locator("#skip").click()
    u = pg.evaluate(UP)
    check(0 <= u < 1, f"wheel: and upright when it has stopped ({u:.2f} degrees)")
    check(pg.evaluate("LuokkaWheel.state().spinning") is False and txt(pg, "#result") == str(expect), f"wheel: skip ends the turn at once on the drawn number {expect}")
    pg.evaluate("LuokkaRandom.use(4)")
    pg.get_by_role("button", name="Pyöräytä").click()
    t = pg.evaluate("new Promise(res => { const t0 = performance.now(); const f = () => LuokkaWheel.state().spinning ? requestAnimationFrame(f) : res(performance.now() - t0); f(); })")
    check(2500 <= t <= 4500, f"wheel: a turn takes a calm 3 seconds ({t / 1000:.1f} s) and ends by itself")
    r = mulberry(4); r(); expect2 = int(r() * 5) + 1
    check(txt(pg, "#result") in {"1", "2", "3", "4", "5", "6"} and pg.evaluate("LuokkaWheel.state().drawn").__len__() == 2, "wheel: the second result is shown")
    # keyboard: Enter on the focused Spin button spins
    pg.evaluate("LuokkaRandom.use(8)"); pg.get_by_role("button", name="Pyöräytä").focus(); pg.keyboard.press("Enter")
    check(pg.evaluate("LuokkaWheel.state().spinning") is True, "wheel: the keyboard starts a turn")
    pg.keyboard.press("Enter")
    check(pg.evaluate("LuokkaWheel.state().spinning") is False, "wheel: Enter again skips the animation")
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
        g = pg.evaluate("LuokkaGroups.groups()")
        flat = sorted(int(x) for grp in g for x in grp)
        check(len(g) == 6 and flat == list(range(1, 25)) and all(len(x) == 4 for x in g), f"groups {lang}: default 24 students in 6 groups of 4, numbers 1-24 once each (no names)")
        check(pg.locator("#lines").input_value() == "" and pg.locator("#p-list").is_hidden(), f"groups {lang}: the default is numbers; the name list is hidden and empty")
        pg.evaluate("LuokkaRandom.use(21)"); pg.get_by_role("button", name=G["split"]).click()
        want = shuffle([str(i) for i in range(1, 25)], mulberry(21))
        got = [x for grp in pg.evaluate("LuokkaGroups.groups()") for x in grp]
        check(got == want, f"groups {lang}: the seeded split equals the port")
        pg.fill("#n", "10"); pg.get_by_role("button", name=G["size"]).click(); pg.fill("#v", "4"); pg.get_by_role("button", name=G["split"]).click()
        g = pg.evaluate("LuokkaGroups.groups()")
        check([len(x) for x in g] == [4, 3, 3], f"groups {lang}: 10 people, size 4 -> {[len(x) for x in g]}")
        pg.fill("#n", "7"); pg.fill("#v", "7"); pg.get_by_role("button", name=G["split"]).click()
        pg.locator("#b-groups").click(); pg.fill("#v", "9"); pg.get_by_role("button", name=G["split"]).click()
        check(txt(pg, "#msg") == G["bad"], f"groups {lang}: more groups than people says why ({txt(pg, '#msg')!r})")
        pg.locator("#w-list").click(); pg.fill("#lines", "Aino\nBo\nCem\nDora\nEeva"); pg.fill("#v", "2"); pg.get_by_role("button", name=G["split"]).click()
        g = pg.evaluate("LuokkaGroups.groups()")
        check(sorted(x for grp in g for x in grp) == ["Aino", "Bo", "Cem", "Dora", "Eeva"] and sorted(len(x) for x in g) == [2, 3], f"groups {lang}: an own list is split evenly (3 + 2)")
        pg.get_by_role("button", name=G["big"]).click()
        check(pg.locator("#tool.big").count() == 1 and not pg.locator(".panel").first.is_visible(), f"groups {lang}: the large view hides the settings")
        pg.get_by_role("button", name={"fi": "Sulje", "en": "Close"}[lang]).click()
        check(pg.locator("#tool.big").count() == 0, f"groups {lang}: the Close button leaves the large view")
        st = pg.evaluate(STORE); check(st == EMPTY, f"groups {lang}: nothing stored, not even the names {st}")
        check(all(u.startswith(("file:", "data:")) for u in pg.reqs) and not pg.errs, f"groups {lang}: no request leaves the page, no console error {pg.errs[:2]}")
        ctx.close()


    # =========================================================================== table map
    for lang in ("fi", "en"):
        P = {"fi": dict(tables="Pöydät", place="Jaa pöytiin", again="Jaa uudelleen", png="Lataa PNG", svg="Lataa SVG", lock="Lukitse pöytä", big="Suuri näyttö", close="Sulje", few="Paikkoja 12, jaettavia 14", right="Oikealle", seat2="2"),
             "en": dict(tables="Tables", place="Seat at tables", again="Seat again", png="Download PNG", svg="Download SVG", lock="Lock the table", big="Large view", close="Close", few="Seats 12, people 14", right="Right", seat2="2")}[lang]
        ctx, pg = new(br, "ryhmajako", lang)
        T = lambda: pg.evaluate("LuokkaTables.state()")
        pg.locator("#v-tables").click()
        s = T()
        flat = sorted(int(x) for t in s["tables"] for x in t["people"])
        check(s["view"] == "tables" and len(s["tables"]) == 6 and flat == list(range(1, 25)) and all(len(t["people"]) == 4 for t in s["tables"]), f"tables {lang}: 24 numbered students on 6 tables of 4 seats, each number once (no names)")
        check(pg.locator(".tn").count() == 6 and len(set(pg.evaluate("[...document.querySelectorAll('.tn')].map(e => e.value)"))) == 6, f"tables {lang}: every table has a name of its own")
        # seeded seating equals the port
        pg.evaluate("LuokkaRandom.use(5)"); pg.get_by_role("button", name=P["again"]).click()
        rng = mulberry(5); order = shuffle(range(6), rng); mixed = shuffle([str(i) for i in range(1, 25)], rng)
        got = [t["people"] for t in T()["tables"]]
        check(got == [mixed[4 * i:4 * i + 4] for i in range(6)], f"tables {lang}: the seeded seating equals the port")
        # even when the seats are not all needed; too many people says why
        pg.fill("#n", "10"); pg.get_by_role("button", name=P["again"]).click()
        sz = sorted(len(t["people"]) for t in T()["tables"])
        check(sz == [1, 1, 2, 2, 2, 2], f"tables {lang}: 10 students on 6 tables are spread evenly {sz}")
        pg.locator("#allseats button[data-n='2']").click(); pg.fill("#n", "14"); pg.get_by_role("button", name=P["again"]).click()
        check(txt(pg, "#msg") == P["few"] and all(t["seats"] == 2 for t in T()["tables"]), f"tables {lang}: seats for all tables 2; more people than seats says why ({txt(pg, '#msg')!r})")
        pg.locator("#allseats button[data-n='3']").click(); pg.get_by_role("button", name=P["again"]).click()
        check(txt(pg, "#msg") == "" and sum(len(t["people"]) for t in T()["tables"]) == 14 and max(len(t["people"]) for t in T()["tables"]) <= 3, f"tables {lang}: 3 seats for all, 14 students fit")
        # per table seats, name, colour
        pg.locator(".tbl:nth-child(2) .thandle").click()
        pg.locator("#myseats button[data-n='2']").click(); pg.locator("#mycol .sw[data-c='5']").click()
        t2 = T()["tables"][1]
        check(t2["seats"] == 2 and t2["colour"] == 5 and len(t2["people"]) <= 2 and pg.locator(".tbl:nth-child(2) .tseats li").count() == 2, f"tables {lang}: seats 2 and a colour for one table only")
        pg.fill(".tbl:nth-child(1) .tn", "Elektroni")
        check(T()["tables"][0]["name"] == "Elektroni" and "Elektroni" in pg.locator(".tbl:nth-child(1) .thandle").get_attribute("aria-label"), f"tables {lang}: a free-text name reaches the table and the Move button's name")
        # moving: mouse drag
        pg.evaluate("window.scrollTo(0, 0)")     # the shared bar is sticky and several rows tall: start from the top so it covers nothing
        h = pg.locator(".tbl:nth-child(3) .thandle"); b = h.bounding_box(); a = pg.evaluate("(() => { const r = document.getElementById('maparea').getBoundingClientRect(); return [r.width, r.height]; })()")
        before = T()["tables"][2]
        pg.mouse.move(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2); pg.mouse.down(); pg.mouse.move(b["x"] + b["width"] / 2 - 60, b["y"] + b["height"] / 2 + 40, steps=6); pg.mouse.up()
        after = T()["tables"][2]
        check(abs((after["x"] - before["x"]) - (-60 / a[0] * 100)) < 1.5 and abs((after["y"] - before["y"]) - (40 / a[1] * 100)) < 1.5, f"tables {lang}: dragging the Move button moves the table ({before['x']:.1f},{before['y']:.1f}) -> ({after['x']:.1f},{after['y']:.1f})")
        # keyboard on the handle, and the four arrow buttons
        pg.locator(".tbl:nth-child(4) .thandle").focus(); b4 = T()["tables"][3]
        pg.keyboard.press("ArrowRight"); k1 = T()["tables"][3]; pg.keyboard.press("Shift+ArrowUp"); k2 = T()["tables"][3]
        check(abs(k1["x"] - b4["x"] - 2) < 0.01 and abs(k2["y"] - b4["y"] + 10) < 0.01 and T()["sel"] == 3, f"tables {lang}: arrow keys on Move: 2 % right, Shift+Up 10 % up")
        pg.get_by_role("button", name=P["right"]).click()
        k3 = T()["tables"][3]; check(abs(k3["x"] - k2["x"] - 3) < 0.01, f"tables {lang}: the arrow button of the selected table moves it 3 % (no dragging needed)")
        for _ in range(60):
            pg.keyboard.press("Shift+ArrowLeft")
        k4 = T()["tables"][3]; pg.keyboard.press("Shift+ArrowLeft"); k5 = T()["tables"][3]
        check(0 < k4["x"] < 35 and k5["x"] == k4["x"], f"tables {lang}: a table stops at the edge of the area, whole card inside ({k4['x']:.1f} %)")
        # lock keeps the people
        pg.locator(".tbl:nth-child(1) .thandle").click()
        pg.get_by_role("button", name=P["lock"]).click()
        keep = T()["tables"][0]["people"]; pg.evaluate("LuokkaRandom.use(77)"); pg.get_by_role("button", name=P["again"]).click()
        al = T()["tables"]; flat = [x for t in al for x in t["people"]]
        check(al[0]["locked"] and al[0]["people"] == keep and len(flat) == 14 and len(set(flat)) == 14 and pg.locator(".tbl:nth-child(1) .tlock").count() == 1, f"tables {lang}: a locked table keeps its people, nobody is seated twice")
        # an own list: shortened to first name + initial, only in memory
        pg.locator("#w-list").click(); pg.fill("#lines", "Tiia Aalto\nOtso Ketola\nMeri Laine\nNoora")
        pg.get_by_role("button", name=P["again"]).click()
        ppl = sorted(x for t in T()["tables"] for x in t["people"])
        check(ppl == ["Meri L", "Noora", "Otso K", "Tiia A"], f"tables {lang}: an own list is shortened to first name + initial {ppl}")
        # pictures
        with pg.expect_download() as d1:
            pg.get_by_role("button", name=P["png"]).click()
        png = pathlib.Path(d1.value.path()).read_bytes()
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(png))
        check(png[:8] == b"\x89PNG\r\n\x1a\n" and im.size[0] == 1920 and im.size[1] > 300 and len(set(im.convert("RGB").resize((96, 54)).tobytes())) > 6, f"tables {lang}: the PNG is a real picture, 1920 px wide ({im.size}), made on this page")
        with pg.expect_download() as d2:
            pg.get_by_role("button", name=P["svg"]).click()
        svg = pathlib.Path(d2.value.path()).read_text()
        check(svg.startswith("<svg") and "Elektroni" in svg and "Noora" in svg and "http" not in svg.replace("http://www.w3.org/2000/svg", ""), f"tables {lang}: the SVG holds the table and student names and no link or outside file")
        check(d1.value.suggested_filename == "luokka-poytakartta.png" and d2.value.suggested_filename == "luokka-poytakartta.svg", f"tables {lang}: file names luokka-poytakartta.png / .svg")
        # large view
        pg.get_by_role("button", name=P["big"]).click()
        check(pg.locator("#tool.big").count() == 1 and pg.locator(".tbl").first.is_visible() and not pg.locator(".panel").first.is_visible(), f"tables {lang}: the large view shows the map and hides the settings")
        pg.keyboard.press("Escape"); check(pg.locator("#tool.big").count() == 0, f"tables {lang}: Escape closes it")
        st_ = pg.evaluate(STORE); check(st_ == EMPTY, f"tables {lang}: nothing stored, not even the names {st_}")
        check(all(u.startswith(("file:", "data:", "blob:")) for u in pg.reqs) and not pg.errs, f"tables {lang}: no request leaves the page (the pictures are made here), no console error {pg.errs[:2]}")
        ctx.close()

    # =========================================================================== team scores
    for lang in ("fi", "en"):
        S = {"fi": dict(undo="Kumoa", reset="Nollaa pisteet", step5="5", add="Lisää joukkue", dele="Poista viimeinen joukkue", big="Koko näyttö", close="Sulje", rank="Sija 1"),
             "en": dict(undo="Undo", reset="Reset scores", step5="5", add="Add a team", dele="Remove the last team", big="Full screen", close="Close", rank="Rank 1")}[lang]
        ctx, pg = new(br, "joukkueet", lang)
        st = lambda: pg.evaluate("LuokkaTeams.state()")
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
            pg.locator(f'.luokka-lang a[lang="{other}"]').click(); pg.wait_for_load_state("load")
            check(pg.url == url(tool, other), f"{tool} {lang}: the language link opens the same tool in {other}")
            pg.locator(f'.luokka-lang a[lang="{lang}"]').click(); pg.wait_for_load_state("load")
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
                    pg.evaluate("LuokkaRandom.use(7)")
                if tool == "ryhmajako":
                    pg.locator("#v-tables").click()
                m = pg.evaluate("""() => { const vis = (e) => { const r = e.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
                    const small = [...document.querySelectorAll('main button, main input:not([type=checkbox]), main textarea, main a, .luokka-bar a')].filter(vis)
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
        # reduced motion: nothing of Luokkahuonetyökalut moves
        ctx, pg = new(br, tool, "fi", motion="reduce")
        n = pg.evaluate("[...document.querySelectorAll('*')].filter((e) => { const cs = getComputedStyle(e); return (cs.transitionDuration !== '0s' && cs.transitionProperty !== 'none') || (cs.animationName !== 'none'); }).length")
        check(n == 0, f"{tool}: prefers-reduced-motion leaves no transition or animation ({n})")
        ctx.close()

    # =========================================================================== screenshots
    if SHOTS:
        ctx, pg = new(br, "onnenpyora", "fi", 1440, 900, "reduce"); pg.evaluate("LuokkaRandom.use(7)")
        pg.get_by_role("button", name="Pyöräytä").click(); pg.get_by_role("button", name="Pyöräytä").click(); shot(pg, "onnenpyora-fi-1440"); ctx.close()
        ctx, pg = new(br, "onnenpyora", "fi", 360, 740, "reduce"); pg.locator("#m-list").click(); pg.fill("#lines", "Energia\nVoima\nTyö\nTeho\nLämpö"); pg.evaluate("LuokkaRandom.use(2)"); pg.get_by_role("button", name="Pyöräytä").click(); shot(pg, "onnenpyora-fi-360", True); ctx.close()
        ctx, pg = new(br, "onnenpyora", "en", 1920, 1080, "reduce"); pg.evaluate("LuokkaRandom.use(9)"); pg.get_by_role("button", name="Spin").click(); pg.get_by_role("button", name="Large view").click(); shot(pg, "onnenpyora-en-iso-1920"); ctx.close()
        ctx, pg = new(br, "ryhmajako", "fi", 1440, 900); pg.evaluate("LuokkaRandom.use(5)"); pg.get_by_role("button", name="Jaa uudelleen").click(); shot(pg, "ryhmajako-fi-1440"); ctx.close()
        ctx, pg = new(br, "ryhmajako", "fi", 360, 740); shot(pg, "ryhmajako-fi-360", True); ctx.close()
        ctx, pg = new(br, "ryhmajako", "en", 3840, 2160); pg.evaluate("LuokkaRandom.use(5)"); pg.get_by_role("button", name="Split again").click(); pg.get_by_role("button", name="Large view").click(); shot(pg, "ryhmajako-en-iso-4k"); ctx.close()
        NAMES = "Aada Lehto\nBruno Salo\nCecilia Mäki\nDaniel Koski\nEmilia Nurmi\nFelix Rantala\nGunnar Heino\nHilda Savolainen\nIivo Tuomi\nJenna Ahola\nKalle Virta\nLiisa Peltola\nMikael Rinne\nNiina Kallio\nOskar Lampi\nPihla Salmi\nRasmus Jokela\nSofia Hirvonen"
        def tables_page(w, h, lang="fi"):
            ctx, pg = new(br, "ryhmajako", lang, w, h)
            pg.locator("#w-list").click(); pg.fill("#lines", NAMES); pg.locator("#v-tables").click()
            for i, nm in enumerate(["Elektroni", "Lumo", "Proton", "Kvarkki", "Fotoni", "Neutroni"][:len(pg.evaluate("LuokkaTables.state().tables"))]):
                pg.fill(f".tbl:nth-child({i + 1}) .tn", nm)
            pg.locator(".tbl:nth-child(2) .thandle").click(); pg.locator("#mycol .sw[data-c='5']").click()
            pg.locator(".tbl:nth-child(3) .thandle").click(); pg.locator("#mycol .sw[data-c='3']").click()
            pg.locator(".tbl:nth-child(1) .thandle").click(); pg.locator("#mycol .sw[data-c='6']").click(); pg.get_by_role("button", name="Lukitse pöytä" if lang == "fi" else "Lock the table").click()
            pg.evaluate("LuokkaRandom.use(12)"); pg.get_by_role("button", name="Jaa uudelleen" if lang == "fi" else "Seat again").click()
            return ctx, pg
        ctx, pg = tables_page(1440, 900); shot(pg, "poydat-fi-1440"); ctx.close()
        ctx, pg = tables_page(360, 740); shot(pg, "poydat-fi-360", True); ctx.close()
        ctx, pg = tables_page(1920, 1080, "en"); pg.get_by_role("button", name="Large view").click(); shot(pg, "poydat-en-iso-1920"); ctx.close()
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


    # =========================================================================== regressions of the 2026-12-23 review (B 754)
    held = "() => { const e = new Event('beforeunload', {cancelable: true}); dispatchEvent(e); return e.defaultPrevented; }"
    # K1: the segment under the pointer is the drawn one, after every turn, with "Poista arvottu" on
    under = """() => { const g = document.querySelector('#wheel #rot'), a = parseFloat(g.getAttribute('transform').slice(7)) * Math.PI / 180;
      const p = document.querySelector('#wheel').createSVGPoint(); p.x = -50 * Math.sin(a); p.y = -50 * Math.cos(a);
      const hit = [...g.querySelectorAll(':scope > path:not(.hit)')].find((s) => s.isPointInFill(p));
      const t = hit ? hit.nextElementSibling : g.querySelector(':scope > text'); return t && t.tagName === 'text' ? t.textContent : null; }"""
    ctx, pg = new(br, "onnenpyora", "fi", 1440, 900, motion="reduce")[:2]
    check(not pg.evaluate(held), "wheel: a fresh page can be left without a question")
    wrong, turns = [], 0
    for n, seed in ((2, 1), (6, 2), (13, 3), (30, 4), (40, 5)):
        pg.fill("#n", str(n)); pg.evaluate(f"LuokkaRandom.use({seed})")
        if n > 24:
            check(pg.locator("#wheel text").count() == n, f"wheel: all {n} numbers are written on the wheel")
        for _ in range(n):
            pg.click("#spin"); turns += 1
            got, at = pg.locator("#result").inner_text().strip(), pg.evaluate(under)
            if got != at: wrong.append((n, got, at))
    check(not wrong, f"wheel: the segment under the pointer is the result in all {turns} turns ({wrong[:3]})")
    check(pg.evaluate(held), "wheel: the browser asks before drawn numbers are thrown away")
    ctx.close()
    # V1: two names that shorten to the same label never lose a person from the table map
    ctx, pg = new(br, "ryhmajako", "fi", 1920, 1080)[:2]
    check(not pg.evaluate(held), "groups: a fresh page can be left without a question")
    pg.click("#w-list"); pg.fill("#lines", "Aino Testinen\nAino Tuomainen\nOnni\nOnni\nMaximiliana Koekangas\nAleksandra Lehtinen\nVilhelmiina Lahtinen\nEino Mallikas")
    pg.click("#v-tables")
    seated = lambda: [p for t in pg.evaluate("LuokkaTables.state().tables") for p in t["people"]]
    check(len(set(seated())) == 8 and len(seated()) == 8, f"tables: 8 people, 8 different labels ({seated()})")
    ok = True
    for i in range(2):
        pg.locator(f".tbl:nth-child({i + 1}) .thandle").click(); pg.click("#lock")
        for _ in range(6):
            pg.click("#place"); ok = ok and len(set(seated())) == 8 and len(seated()) == 8
        pg.click("#lock")
    check(ok, "tables: nobody is lost when a table is locked and the others are seated again")
    check(pg.evaluate(held), "groups: the browser asks before an own list is thrown away")
    # V11: names are shown whole, also in the large view
    pg.click("#bigOpen")
    cut = pg.evaluate("[...document.querySelectorAll('.tseats li')].filter((l) => l.scrollWidth > l.clientWidth + 1 || l.scrollHeight > l.clientHeight + 1).map((l) => l.textContent)")
    check(not cut, f"tables large view: no name is cut ({cut})")
    ctx.close()
    # V2: fewer seats or tables says at once how many are left without one
    ctx, pg = new(br, "ryhmajako", "fi", 1440, 900)[:2]
    pg.click("#v-tables")
    pg.locator("#allseats [data-n='3']").click()
    check(pg.locator("#msg").inner_text().strip() == "Ilman paikkaa: 6", f"tables: 3 seats at 6 tables, 24 people: {pg.locator('#msg').inner_text()!r}")
    pg.click("#tdel")
    check(pg.locator("#msg").inner_text().strip() == "Ilman paikkaa: 9", f"tables: a table removed: {pg.locator('#msg').inner_text()!r}")
    pg.click("#v-lists"); pg.click("#v-tables")
    check(pg.locator("#msg").inner_text().strip() == "Ilman paikkaa: 9", "tables: the message is still there after a visit to the groups")
    pg.click("#tadd"); pg.click("#tadd"); pg.click("#tadd"); pg.click("#place")
    check(pg.locator("#msg").inner_text().strip() == "", "tables: the message goes when everyone is seated")
    ctx.close()
    # V8: team scores ask before they are thrown away
    ctx, pg = new(br, "joukkueet", "fi", 1440, 900)[:2]
    check(not pg.evaluate(held), "teams: a fresh page can be left without a question")
    pg.locator(".team:nth-child(1) [data-p]").click()
    check(pg.evaluate(held), "teams: the browser asks before points are thrown away")
    ctx.close()

    # B 767: Uudelleen and Kumoa in the large views
    ctx, pg = new(br, "onnenpyora", "fi", 1280, 720, motion="reduce")[:2]
    state = lambda: pg.evaluate("window.LuokkaWheel.state()")
    check(not pg.locator("#bigUndo").is_visible(), "large view: the small view has no Kumoa button")
    pg.click("#bigOpen")
    check(pg.locator("#bigAgain").is_visible() and pg.locator("#bigUndo").is_disabled(), "wheel: the large view has Uudelleen, and Kumoa with nothing to undo")
    for _ in range(6): pg.click("#spin")
    check(len(state()["out"]) == 6 and pg.locator("#spin").is_disabled(), "wheel: everything drawn")
    pg.click("#bigUndo")
    check(len(state()["out"]) == 5 and pg.locator("#spin").is_enabled(), "wheel: Kumoa takes back the last draw")
    pg.click("#spin"); pg.click("#bigAgain")
    check(state()["out"] == [] and state()["drawn"] == [], "wheel: Uudelleen starts again with everything on the wheel")
    pg.click("#bigUndo")
    check(len(state()["out"]) == 6, "wheel: Kumoa also takes back Uudelleen")
    ctx.close()
    ctx, pg = new(br, "ryhmajako", "fi", 1280, 720)[:2]
    pg.click("#bigOpen")
    first = pg.evaluate("window.LuokkaGroups.groups()")
    pg.click("#bigAgain")
    second = pg.evaluate("window.LuokkaGroups.groups()")
    check(first != second, "groups: Uudelleen in the large view splits again")
    pg.click("#bigUndo")
    check(pg.evaluate("window.LuokkaGroups.groups()") == first, "groups: Kumoa brings the earlier split back")
    pg.click("#v-tables"); pg.click("#bigAgain")
    seats = lambda: pg.evaluate("window.LuokkaTables.state().tables.map(t => t.people)")
    one = seats(); pg.click("#bigAgain")
    check(sum(map(len, one)) == 24 and seats() != one, "tables: Uudelleen in the large view seats again")
    pg.click("#bigUndo")
    check(seats() == one, "tables: Kumoa brings the earlier seating back")
    ctx.close()
    br.close()

print()
if fails:
    print(f"FAILED: {len(fails)}")
    sys.exit(1)
print("all ok")
