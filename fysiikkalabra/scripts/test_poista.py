#!/usr/bin/env python3
"""Poista kaikki oppimistietoni (work queue 88.8, B 416; templates/poista.js on Tietosuoja).
Usage: python scripts/test_poista.py [site] [--static]     (default site/; --static: the inventory only, no browser)

1. Inventory: every localStorage, sessionStorage, IndexedDB and Cache Storage access in the code is read, and its key must
   fall under a rule of templates/poista.js (remove, or keep with a reason). A new key, or a new expression this test cannot
   resolve, fails here until it is classified.
2. Browser: one profile holds a sample of every key and database; the button asks twice, offers the files first, deletes the
   learning data and nothing else, by mouse and by keyboard, at 360 px, in three languages.
Exit status 1 on any failure."""
import functools, http.server, json, pathlib, re, sys, tempfile, threading
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT

ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
SITE = ROOT / (ARGS[0] if ARGS else "site")
fails = 0


def expect(name, ok, detail=""):
    global fails
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"\n     {str(detail)[:900]}"))
    fails += not ok


# ---------------------------------------------------------------- 1. inventory
SRC = (ROOT / "templates" / "poista.js").read_text()
RULES = json.loads(re.search(r"/\*RULES\*/(.*?)/\*END RULES\*/", SRC, re.S).group(1))


def classed(area, key):
    """'keep', 'remove' or None for a key (or database, or cache name) of one storage area; keep wins."""
    for kind in ("keep", "remove"):
        if any(re.search(r[0] if isinstance(r, list) else r, key) for r in RULES[kind].get(area, [])):
            return kind
    return None


# Expressions that are not a literal or a constant of the same file: what they can hold. A new one must be added here.
DYNAMIC = {
    ("templates/ohjaus.js", "k"): ["ruukkilabra:harjoittelu", "ruukkilabra:itsearvio:fy4-1"],   # read(k): both calls
    ("templates/inquiry.js", "key(id)"): ["fl:fy1-1.html:q1"],
    ("templates/inquiry.js", "skey"): ["ruukkilabra:fy1-1:koe1"],
    ("templates/inquiry.js", "saKey(ch)"): ["ruukkilabra:itsearvio:fy1-1"],
    ("templates/selfassess.js", "key(id)"): ["fl:fy1-1.html:q1"],
    ("templates/jatka.js", "k"): ["ruukkilabra:fy1-1", "ruukkilabra:viimeisin"],
    ("templates/jatka.js", "LAST"): ["ruukkilabra:viimeisin", "ruukkilabra:viimeisin-ke"],
    ("templates/lesson.js", "LAST_KEY"): ["ruukkilabra:viimeisin", "ruukkilabra:viimeisin-ke"],
    ("templates/jatka.js", "'ruukkilabra:' + PRE + file.replace(/\\.html$/, '')"): ["ruukkilabra:fy1-1"],
    ("templates/kaikki.js", "k"): ["fl:x", "ruukkilabra:x"],
    ("templates/lesson.js", "k"): ["ruukkilabra:tarkistettu", "ruukkilabra:ratkaistu", "ruukkilabra:tuotu"],
    ("templates/lesson.js", "KEY"): ["ruukkilabra:fy1-1"],
    ("templates/lesson.js", "key"): ["ruukkilabra:vastaukset:fy1-1", "ruukkilabra:vastaukset:en/fy1-1"],   # ansRead(key = ANS_KEY), this page's and the other languages' (88.3)
    ("templates/omaarvio.js", "'ruukkilabra:itsearvio:' + ch"): ["ruukkilabra:itsearvio:fy1-1"],
    ("templates/padstore.js", "k"): ["fl:x", "ruukkilabra:x"],
    ("templates/palautus.js", "STORE_KEY"): ["ruukkilabra:palautus:fy1-1"],
    ("templates/palautus.js", "WKEY"): ["ruukkilabra:palautus:FY3"],
    ("templates/rutiini.js", "D.key"): ["ruukkilabra:fy1-rutiinit"],
    ("templates/siirto.js", "key"): ["ruukkilabra:palautuspiste"],
    ("templates/siirto.js", "k"): ["ruukkilabra:x"],
    ("templates/valmentaja.js", "V.KEY"): ["ruukkilabra:fy9-valmentaja"],
    ("assets/units/fy14/units.js", "'fx:' + page + ':' + id"): ["fx:fy14-1:x"],
    ("palautus/paikallinen/local-backend.js", "listKey()"): ["ruukkilabra:arviointi:ryhmat"],
    ("palautus/paikallinen/local-backend.js", "chosenKey()"): ["ruukkilabra:arviointi:valittu"],
    ("palautus/paikallinen/local-backend.js", "key()"): ["ruukkilabra:arviointi:ryhma:FY3.1"],
    ("palautus/paikallinen/local-backend.js", "key(g)"): ["ruukkilabra:arviointi:ryhma:FY3.1"],
    ("palautus/paikallinen/local-backend.js", "STORE + c + ':ryhmat'"): ["ruukkilabra:arviointi:FY3:ryhmat"],
    ("palautus/paikallinen/local-backend.js", "STORE + c + ':ryhma:' + g"): ["ruukkilabra:arviointi:FY3:ryhma:a"],
    ("palautus/paikallinen/local-backend.js", "STORE + 'ryhma:' + g"): ["ruukkilabra:arviointi:ryhma:a"],
    ("tyokalut/luokka/aika.js", "k"): ["luokka:v1:rytmitys"],
    ("tyokalut/luokkanaytto.html", "k"): ["kiviruukki.tbMore", "kiviruukki.tbEq"],
    ("tyokalut/luokkanaytto.html", "KEY"): ["kiviruukki.lesson", "kiviruukki.wheel"],
    ("tyokalut/luokkanaytto.html", "ROSTER_KEY"): ["kiviruukki.roster"],
    ("tyokalut/luokkanaytto.html", "markKey(id)"): ["kiviruukki.rev.tunti"],   # the classroom screen's board revision marks (#1917): the teacher's data
    ("tyokalut/luokkanaytto.html", "markKey(board.id)"): ["kiviruukki.rev.tunti"],
    ("tyokalut/luokkanaytto.html", "DB"): ["kiviruukki-classroom"],
    ("templates/padstore.js", "DB"): ["ruukkilabra-ratkaisut"],
    ("templates/sw.js", "name"): ["fl-sw-1-pages"],
    ("templates/sw.js", "PAGES"): ["fl-sw-1-pages"],
    ("templates/sw.js", "STATIC"): ["fl-sw-1-static"],
}
CALL = re.compile(r"\b(localStorage|sessionStorage|indexedDB|caches)\s*\.\s*(getItem|setItem|removeItem|open|delete|deleteDatabase)\s*\(")
ODD = re.compile(r"\b(?:local|session)Storage\s*(?:\[|\.\s*(?!getItem\b|setItem\b|removeItem\b|length\b|key\b)[A-Za-z_])")
AREA = {"localStorage": "local", "sessionStorage": "session", "indexedDB": "db", "caches": "cache"}


def first_arg(text, i):
    depth, quote, j = 0, "", i
    while j < len(text):
        ch = text[j]
        if quote:
            if ch == "\\":
                j += 1
            elif ch == quote:
                quote = ""
        elif ch in "'\"`/" and (ch != "/" or text[i:j].rstrip().endswith(("(", ","))):
            quote = ch
        elif ch in "([{":
            depth += 1
        elif ch in ")]}":
            if not depth:
                break
            depth -= 1
        elif ch == "," and not depth:
            break
        j += 1
    return text[i:j].strip()


def resolve(rel, text, expr):
    """The sample keys of an argument expression, or None when it cannot be told."""
    if (rel, expr) in DYNAMIC:
        return DYNAMIC[(rel, expr)]
    if re.match(r"palautus/arviointi-[\w-]+\.html$", rel):     # the grading page palautus_tasks.py puts together from paikallinen/
        for part in ("local-backend.js", "kieli-en.js"):
            if (f"palautus/paikallinen/{part}", expr) in DYNAMIC:
                return DYNAMIC[(f"palautus/paikallinen/{part}", expr)]
    m = re.match(r"^(['\"`])((?:\\.|(?!\1).)*)\1", expr)
    if m:
        return [m.group(2).split("${")[0]]
    if re.fullmatch(r"[A-Za-z_]\w*", expr):
        vals = re.findall(rf"\b{expr}\s*=\s*(['\"])((?:\\.|(?!\1).)*)\1", text)
        if vals:
            return [v for _, v in vals]
    return None


files = sorted(f for d in ("templates", "assets", "palautus", "tyokalut", "jaksot", "content", "lessons", "kortit", "kertaus", "news", "tips")
               if (ROOT / d).is_dir() for f in (ROOT / d).rglob("*")
               if f.suffix in (".js", ".html", ".md") and "vendor" not in f.parts and "lib" not in f.parts and not f.name.startswith("test_") and f != ROOT / "templates/poista.js")
seen, bad, odd = 0, [], []
for f in files:
    rel, text = f.relative_to(ROOT).as_posix(), f.read_text(errors="ignore")
    for m in CALL.finditer(text):
        area, method = AREA[m.group(1)], m.group(2)
        if area == "cache" and rel == "templates/sw-kill.js":
            continue                                    # the emergency switch: deletes the worker's own caches
        if area == "cache" and method == "delete" and rel == "templates/sw.js":
            continue
        expr = first_arg(text, m.end())
        keys = resolve(rel, text, expr)
        seen += 1
        if keys is None:
            bad.append((rel, expr, "not resolved: add it to DYNAMIC and to a rule of poista.js"))
        else:
            bad += [(rel, expr, f"no rule of poista.js for {area} {k!r}") for k in keys if classed(area, k) is None]
    odd += [(rel, m.group(0)) for m in ODD.finditer(text)]
expect("every storage access is under a rule of poista.js", seen > 80 and not bad, bad or seen)
expect("no other way of writing to the storage (dot or bracket assignment, clear)", not odd, odd)
expect("MathJax's own menu settings (vendor) are under a rule", classed("local", "MathJax-Menu-Settings") == "keep")
expect("no simulation or lesson uses p5's storeItem", not [f for f in files if re.search(r"\b(storeItem|getItem)\s*\(\s*['\"]", f.read_text(errors="ignore")) and "storeItem" in f.read_text(errors="ignore")])
expect("the sample keys: learning data removed, the teacher's data and preferences kept",
       all(classed("local", k) == "remove" for k in ("fl:fy1-1.html:q1", "fx:fy14-1:x", "ruukkilabra:fy9-valmentaja", "ruukkilabra:palautuspiste", "ruukkilabra:tehty"))
       and all(classed("local", k) == "keep" for k in ("ruukkilabra:arviointi:ryhma:FY3.1", "ruukkilabra:arviointi:kieli", "kiviruukki.roster", "luokka:v1:rytmitys", "fl-ra-voice", "rl-lang"))
       and classed("db", "ruukkilabra-ratkaisut") == "remove" and classed("db", "ruukkilabra-arviointi") == "keep" and classed("db", "kiviruukki-classroom") == "keep"
       and classed("local", "jotain-muuta") is None)

if "--static" in sys.argv:
    print("\nFAILED" if fails else "\nall ok"); sys.exit(bool(fails))

# ---------------------------------------------------------------- 2. browser
from _browser import launch
from playwright.sync_api import sync_playwright


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header("Cache-Control", "no-store"); super().end_headers()


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{srv.server_port}/"

REMOVE = ["fl:fy1-1.html:q1", "fl:ahjo-x.html:q1", "fx:fy14-1:x", "ruukkilabra:fy1-1", "ruukkilabra:en/fy1-1", "ruukkilabra:viimeisin", "ruukkilabra:vastaukset:fy1-1",
          "ruukkilabra:itsearvio:fy1-1", "ruukkilabra:fy1-1:koe1", "ruukkilabra:kortit", "ruukkilabra:kortit-suunta", "ruukkilabra:tehty", "ruukkilabra:ratkaistu",
          "ruukkilabra:tarkistettu", "ruukkilabra:tuotu", "ruukkilabra:palautuspiste", "ruukkilabra:palautus:FY3", "ruukkilabra:fy1-rutiinit",
          "ruukkilabra:fy9-valmentaja", "ruukkilabra:fy9-tavoite", "ruukkilabra:fy9-polku", "ruukkilabra:fy9-koetila",
          "ruukkilabra:ke1-3", "ruukkilabra:en/ke1-3", "ruukkilabra:viimeisin-ke", "ruukkilabra:vastaukset:ke1-3", "ruukkilabra:itsearvio:ke1-3", "ruukkilabra:palautus:KE1", "fl:ke1-3.html:q1", "ruukkilabra:ke1-rutiinit"]
KEEP = ["ruukkilabra:arviointi:ryhma:FY3.1", "ruukkilabra:arviointi:ryhmat", "ruukkilabra:arviointi:valittu", "ruukkilabra:arviointi:kieli", "kiviruukki.roster", "kiviruukki.note", "luokka:v1:rytmitys",
        "fl-ra-voice", "fl-ra-rate", "rl-lang", "MathJax-Menu-Settings", "joku-muu-avain"]
# the teacher's data as the grading page and Ruukkitaulu write it (made-up names)
TEACHER = {"ruukkilabra:arviointi:ryhmat": '["FY3.1"]', "ruukkilabra:arviointi:valittu": "FY3.1",
           "ruukkilabra:arviointi:ryhma:FY3.1": '{"format":"ruukkilabra-arviointi","version":1,"course":"FY3","group":"FY3.1","forms":[],"sheets":[{"name":"RL Pisteet","data":[["Testi Oppilas",5]]}]}',
           "kiviruukki.roster": '{"v":1,"names":["Testi Oppilas","Toinen Testi"]}'}
SUBMISSIONS = {"files": {"a.json": "palautus"}, "entries": [["Testi Oppilas", "a.json"]]}
SEED = r"""async ([remove, keep, teacher, submissions]) => {
  localStorage.clear(); sessionStorage.clear();
  [...remove, ...keep].forEach((k) => localStorage.setItem(k, JSON.stringify({ v: 1, k })));
  localStorage.setItem('ruukkilabra:kortit-suunta', 'kaanteinen');     // one word, as kortit.js writes it
  for (const [k, v] of Object.entries(teacher)) localStorage.setItem(k, v);
  sessionStorage.setItem('ruukkilabra:siirto-viesti-vanha', 'x'); sessionStorage.setItem('muu', 'y');
  for (const [db, store] of [['ruukkilabra-ratkaisut', 'solutions'], ['ruukkilabra-arviointi', 'palautukset'], ['kiviruukki-classroom', 'boards']]) {
    await new Promise((ok, no) => {
      const r = indexedDB.open(db, 1);
      r.onupgradeneeded = () => { r.result.createObjectStore(store, db === 'ruukkilabra-ratkaisut' ? { keyPath: 'id' } : undefined); };
      r.onerror = () => no(r.error);
      r.onsuccess = () => { const tx = r.result.transaction(store, 'readwrite'), s = tx.objectStore(store);
        if (db === 'ruukkilabra-ratkaisut') s.put({ id: 'fy1-1-L1-01', html: '<p>x</p>', updated: '2026-12-01T10:00:00.000Z', lesson: 'fy1-1' });
        else if (db === 'ruukkilabra-arviointi') s.put(submissions, 'FY3.1');
        else s.put({ x: 1 }, 'k');
        tx.oncomplete = () => { r.result.close(); ok(); }; tx.onerror = () => no(tx.error); };
    });
  }
  const c = await caches.open('fl-sw-1-pages'); await c.put('/x', new Response('x'));
  const t = await caches.open('fl-tts-supertonic3-v1'); await t.put('/y', new Response('y'));
}"""
STATE = r"""async () => {
  const count = (db, store) => new Promise((ok) => {
    const r = indexedDB.open(db);
    r.onsuccess = () => { if (!r.result.objectStoreNames.contains(store)) { r.result.close(); ok(0); return; }
      const q = r.result.transaction(store).objectStore(store).count(); q.onsuccess = () => { r.result.close(); ok(q.result); }; };
  });
  return { local: Object.keys(localStorage).sort(), session: Object.keys(sessionStorage).sort(),
    sols: await count('ruukkilabra-ratkaisut', 'solutions'), teacher: await count('ruukkilabra-arviointi', 'palautukset'), board: await count('kiviruukki-classroom', 'boards'),
    caches: (await caches.keys()).filter((k) => /^fl-/.test(k)).sort() };
}"""
# every record of the grading page's database, and the teacher's keys, as text
TEACHER_STATE = r"""async (keys) => {
  const rows = await new Promise((ok, no) => {
    const r = indexedDB.open('ruukkilabra-arviointi');
    r.onerror = () => no(r.error);
    r.onsuccess = () => { const db = r.result; if (!db.objectStoreNames.contains('palautukset')) { db.close(); ok(null); return; }
      const st = db.transaction('palautukset').objectStore('palautukset'), k = st.getAllKeys(), v = st.getAll();
      v.onsuccess = () => { db.close(); ok(k.result.map((x, i) => [x, v.result[i]])); }; };
  });
  return { local: Object.fromEntries(keys.map((k) => [k, localStorage.getItem(k)])), db: rows };
}"""
ROOTSEL = "#poista-tiedot"
for lang, pre in (("fi", ""), ("en", "en/"), ("fi-easy", "fi-easy/")):
    t = (SITE / pre / "tietosuoja.html").read_text()
    L = json.loads((ROOT / "lang" / f"{lang}.json").read_text())
    expect(f"{lang}: Tietosuoja has the host and poista.js", 'id="poista-tiedot"' in t and re.search(r'src="(\.\./)?poista\.js', t) is not None)
    for page in ("tietosuoja.html", "index.html", "fy1-1.html"):
        ft = (SITE / pre / page).read_text().split('<footer class="bottom">')[-1].split("</footer>")[0]
        expect(f"{lang}: {page} footer has the privacy line", L["site"]["privacy_footer"] in ft, ft)

with sync_playwright() as pw:
    b = launch(pw)

    def open_page(url="tietosuoja.html", **kw):
        ctx = b.new_context(accept_downloads=True, service_workers="block", **kw)
        p = ctx.new_page(); errs = []
        p.on("pageerror", lambda e: errs.append(str(e)))
        p.goto(BASE + url); p.wait_for_selector(f"{ROOTSEL} button", state="attached")
        p.evaluate(SEED, [REMOVE, KEEP, TEACHER, SUBMISSIONS]); p.reload(); p.wait_for_selector(f"{ROOTSEL} button", state="attached")
        return ctx, p, errs

    for lang, pre in (("fi", ""), ("en", "en/"), ("fi-easy", "fi-easy/")):
        L = json.loads((ROOT / "lang" / f"{lang}.json").read_text())["js"]
        ctx, p, errs = open_page(pre + "tietosuoja.html")
        before = p.evaluate(STATE)
        start = p.locator(f"{ROOTSEL} .poista-start")
        expect(f"{lang}: one button, closed panel", start.inner_text() == L["poista_button"] and start.get_attribute("aria-expanded") == "false"
               and not p.locator(f"{ROOTSEL} .poista-panel").is_visible())
        start.click()
        panel = p.locator(f"{ROOTSEL} .poista-panel")
        text = panel.inner_text()
        expect(f"{lang}: the panel says what goes, what stays, offers the files first and nothing is deleted yet",
               panel.is_visible() and all(L[k] in text for k in ("poista_title", "poista_gone", "poista_stay", "poista_file", "poista_tabs", "poista_ok"))
               and L["kaikki_save"] in text and p.evaluate(STATE) == before, text)
        expect(f"{lang}: one file button, the one whose file can be opened again, and the text names the button that opens it",
               panel.locator(".palautus-btn").all_inner_texts() == [L["kaikki_save"]] and L["siirto_save"] not in text and L["kaikki_open"] in L["poista_file"], text)
        expect(f"{lang}: focus moves to the panel's heading", p.evaluate("() => document.activeElement.classList.contains('poista-title')"))
        go = panel.locator(".poista-go")
        look = "(b) => { const c = getComputedStyle(b); return [b.disabled, c.backgroundColor, c.color, c.borderTopStyle, c.cursor, c.opacity]; }"
        locked = go.evaluate(look)
        panel.locator("input[type=checkbox]").check()
        ready = go.evaluate(look)
        panel.locator("input[type=checkbox]").uncheck()
        expect(f"{lang}: the last button is locked until the box is ticked, and looks it",
               locked[0] is True and ready[0] is False and go.is_disabled() and locked[1] != ready[1] and locked[3] == "dashed" and locked[4] == "not-allowed", (locked, ready))

        def contrast(fg, bg):
            def lum(c):
                v = [int(x) / 255 for x in re.findall(r"\d+", c)[:3]]
                v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
                return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
            hi, lo = sorted((lum(fg), lum(bg)), reverse=True)
            return (hi + 0.05) / (lo + 0.05)
        expect(f"{lang}: the locked button's text is still readable (4.5:1), and so is the ready one's",
               contrast(locked[2], locked[1]) >= 4.5 and contrast(ready[2], ready[1]) >= 4.5 and locked[5] == "1", (locked, ready))
        with p.expect_download() as dl:
            panel.get_by_role("button", name=L["kaikki_save"]).click()
        saved = pathlib.Path(tempfile.mkdtemp()) / dl.value.suggested_filename
        dl.value.save_as(saved)
        doc = json.loads(saved.read_text())
        expect(f"{lang}: the whole-work file is saved from the panel, with the solution", doc["format"] == "ruukkilabra-kaikki" and "fy1-1-L1-01" in json.dumps(doc), list(doc))
        p.keyboard.press("Escape")
        expect(f"{lang}: Escape closes and keeps the data", not panel.is_visible() and p.evaluate(STATE) == before
               and p.evaluate("() => document.activeElement.classList.contains('poista-start')"))
        start.click(); panel.locator("input[type=checkbox]").check()
        panel.get_by_role("button", name=L["siirto_cancel"]).click()
        start.click()
        expect(f"{lang}: Peruuta keeps the data and unticks the box", not panel.locator("input[type=checkbox]").is_checked() and go.is_disabled() and p.evaluate(STATE) == before)
        panel.locator("input[type=checkbox]").check()
        kept = p.evaluate(TEACHER_STATE, list(TEACHER))
        with p.expect_navigation():
            go.click()
        p.wait_for_function("(t) => (document.querySelector('#poista-tiedot .pad-status') || {}).textContent === t", arg=L["poista_done"])
        p.wait_for_timeout(800)                                    # nothing writes the data back
        after = p.evaluate(STATE)
        expect(f"{lang}: every learning key is gone, every other key is left", after["local"] == sorted(KEEP), sorted(set(after["local"]) ^ set(KEEP)))
        now = p.evaluate(TEACHER_STATE, list(TEACHER))
        expect(f"{lang}: the grading page's keys and its database (students' submissions) are unchanged",
               now["db"] == [["FY3.1", SUBMISSIONS]] and all(now["local"][k] == v for k, v in TEACHER.items() if k.startswith("ruukkilabra:arviointi:")), now)
        expect(f"{lang}: Ruukkitaulu's name list is unchanged", now["local"]["kiviruukki.roster"] == TEACHER["kiviruukki.roster"], now["local"])
        expect(f"{lang}: they were there before the deletion", kept == now, kept)
        expect(f"{lang}: the session keys too", after["session"] == ["muu"], after["session"])
        expect(f"{lang}: the solution editor's database is empty, the teacher's and Ruukkitaulu's stay, the caches stay",
               after["sols"] == 0 and after["teacher"] == 1 and after["board"] == 1 and after["caches"] == before["caches"] and len(before["caches"]) == 2, after)
        with p.expect_navigation():                                 # kaikki.js reloads once the file is in
            p.set_input_files("#kaikki-tyo input[type=file]", str(saved))
        p.wait_for_function("() => window.flPadStore.get('fy1-1-L1-01').then((h) => h === '<p>x</p>') && !!localStorage.getItem('ruukkilabra:fy1-1')")
        back = p.evaluate(STATE)
        expect(f"{lang}: the file saved from the panel brings the solution and the progress back",
               back["sols"] == 1 and all(k in back["local"] for k in ("ruukkilabra:fy1-1", "ruukkilabra:itsearvio:fy1-1", "ruukkilabra:vastaukset:fy1-1", "ruukkilabra:kortit")), back)
        expect(f"{lang}: no page error", not errs, errs)
        ctx.close()

    # keyboard only, on a phone
    ctx, p, errs = open_page(viewport={"width": 360, "height": 740}, has_touch=True, is_mobile=True)
    p.focus(f"{ROOTSEL} .poista-start"); p.keyboard.press("Enter")
    for _ in range(3):
        p.keyboard.press("Tab")
        if p.evaluate("() => document.activeElement.type === 'checkbox'"):
            break
    p.keyboard.press("Space")
    sizes = p.eval_on_selector_all(f"{ROOTSEL} button:visible, {ROOTSEL} label:visible", "es => es.map((e) => [e.textContent.trim().slice(0, 20), e.getBoundingClientRect().height])")
    expect("360 px: every control at least 40 px high, no sideways scroll", sizes and all(h >= 40 for _, h in sizes)
           and p.evaluate("() => document.documentElement.scrollWidth <= window.innerWidth"), sizes)
    p.keyboard.press("Tab")
    expect("keyboard: the next stop after the box is the delete button", p.evaluate("() => document.activeElement.classList.contains('poista-go')"))
    with p.expect_navigation():
        p.keyboard.press("Enter")
    p.wait_for_selector(f"{ROOTSEL} .poista-start")
    expect("keyboard: deleted", p.evaluate(STATE)["local"] == sorted(KEEP))
    expect("the message is announced (a polite live region)", p.get_attribute(f"{ROOTSEL} .pad-status", "aria-live") == "polite")
    ctx.close()
    b.close()

print("\nFAILED" if fails else "\nall ok")
sys.exit(bool(fails))
