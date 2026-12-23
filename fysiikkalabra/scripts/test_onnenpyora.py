"""The lucky wheel (Onnenpyörä) of the classroom screen, tyokalut/luokkanaytto.html (work queue 76.1).
Usage: python scripts/test_onnenpyora.py   (needs no built site; reads tyokalut/luokkanaytto.html from the repository)
With ONNENPYORA_SHOTS=<folder> the test saves screenshots (1280x720 and 390 px wide).

In a browser:
  - randInt is uniform and unbiased: n = 1 and bounds, values from the top of the 32-bit range are rejected (a stubbed
    crypto.getRandomValues feeds known words), a chi-square test over 70 000 seeded draws (deterministic) and over 70 000 real draws with a strict bound (false alarm about 1e-12) for n = 7 and n = 30
  - parseLines: one entry per line, blank lines and spaces dropped, CRLF
  - numbers mode: default 1-30, a range, single numbers switched off, "remove the drawn one" never repeats until Nollaa
  - names mode: a list pasted in; the drawn name is removed from the list and Nollaa puts it back; an empty list cannot spin
  - NO student data kept by default (since work queue 100.2 only when the teacher ticks Muista lista tällä laitteella, see below): after names were typed, drawn and the language switched, no localStorage / sessionStorage value
    and no IndexedDB/cookie holds a name, and no network request was made
  - the page text is Finnish and English (the language button), no name in the examples ("Opiskelija 1", "Student 1")
  - keyboard: the Space key on the Spin button spins (the timer shortcut must not take it), Tab reaches every control
  - real (slowing) animation ends on the winner shown; with prefers-reduced-motion it ends at once
  - a class list pasted from the school's student system (made-up names only) becomes "Etunimi S": surname first, hyphen stays
    in the word, one word as it is, caps normalised, row number / link / class dropped, plain names untouched, confirmation fi/en,
    nothing stored or sent
  - Kysymykset mode (made-up questions): blank lines skipped, the wheel shows question numbers, the question text is the result and
    always fits its box, removal by number, no conversion of pasted names, nothing stored (only the mode) or sent, fi/en
  - Näytä isona: covers the screen, Pyöräytä / Sulje visible, settings hidden, Esc and Sulje close it, Tab stays inside, focus returns
  - sound (Web Audio, stubbed): button toggles and says its state, default on, remembered, no AudioContext before the Spin click,
    none when off or with reduced motion, no files, no network, no errors
  - Nimi + kysymys: one spin draws a name (wheel) and a question (independent crypto draw); both lists pasted, names converted to
    Etunimi S; removal applies to both; Nollaa restores both; no question left: the name alone; the large view shows both; nothing stored
  - scoring (teacher 2026-12-12): after a draw ✓ (meni oikein) / ✗ (meni väärin) count beside the wheel (✓ 3 · ✗ 1), the same button again takes
    a mark back and the other one changes it, a name shows its own small ✓/✗ tally, Nollaa zeroes everything; the score lives in memory only:
    a reload zeroes it, localStorage holds the same settings as before, no name or score in any storage, no network request
  - round (Kierros: kaikki vastaavat; names, questions, name + question): nobody twice before everyone has answered, counter x/n beside the wheel,
    a notice and the full wheel when a new round starts, Nollaa and list edits start over, nothing stored
  - formulas in questions (work queue 76.8): $…$ in a question is LaTeX rendered with the local MathQuill in the result, the large view and
    Nimi + kysymys; Lisää kaava opens a formula field, ✓ writes $latex$ at the caret, Peruuta (✕ or Esc) closes it and changes nothing;
    an old list without $ behaves as before; typed HTML / script in or outside $…$ never runs (text nodes only); \$ is a dollar sign;
    nothing stored or sent; 360 px: the panel fits
  - Tiimit + kysymys (work queue 76.10): 2-8 teams, rounds 1-50, Kiertävä (fixed order) or Satunnainen (every team once in each round, shuffled);
    the chip shows whose turn it is and Kierros n/N; ✓ gives the team on turn a point, ✗ none, the same button again takes it back; the scoreboard
    follows; after the last answer the winner (or a tie) and Aloita alusta (zeroes rounds and points, settings kept); settings locked after the first
    draw; questions start again when all have been asked; large view and 360 px; English; nothing stored (names, rounds, points) and no network
  - symbol buttons: every control of the wheel has an aria-label equal to its title (Finnish and English) and no long visible text
  - Peruuta / Tee uudelleen (work queue 76.9, the classroom screen's board): one history per board (Taulu 1 vs Taulu 2) of pen strokes, shapes,
    erasing, text, Tyhjennä and Ctrl+A clearing; several steps back and forth, a new change ends the redo line, at most 50 steps, Ctrl+Z / Cmd+Z and
    Ctrl+Y / Ctrl+Shift+Z, buttons disabled when there is nothing to undo or redo, aria-labels, fi/en, touch at 360 px; Tallenna / Avaa keep
    the file format (the undone state is what is saved; an old file opens; no history in any file or storage); no network request
  - pen colours (work queue 76.11, B 423): the pen has the same colours as the text (same hex values, names, titles and aria-labels, same order),
    a stroke in Liila / Ruskea / Musta is saved with that colour and undone like any other, old strokes keep their colour
  - drawing mode (work queue 76.12, B 428): the text bar is hidden and one pen bar stays: one Kynä, one Tyhjennä (Tyhjennä piirros), Peruuta and Tee uudelleen
    in the pen bar, Valmis takes everything back (Peruuta and Tee uudelleen back in the text bar, history kept); only visibility changed; at 390 and 360 px the drawing area is large
  - Nimilista (work queue 100.2, teacher 2026-12-21): off by default (nothing stored); Muista lista tällä laitteella keeps the list in localStorage key kiviruukki.roster only, a reload
    brings it back, a drawn name stays in the saved list, Unohda lista deletes it and clears the list, unticking deletes it; import of a .txt / .csv file (header row, quotes, ; and tab,
    first non-number column) in the browser; an empty list says so and cannot spin; fi/en; no network
  - Tuntirunko (work queue 100.1): phases (title, goal, minutes) in a card; starting a phase sets and starts the Ajastin and shows title and goal large above the board text;
    next / previous / Lopeta, the plan is in localStorage only (no phase running after a reload), its own Peruuta muutos / Tee uudelleen (also Ctrl+Z / Ctrl+Y in the card),
    typed HTML shown as text, fi/en, 390 px, no network (this part runs over a local http server: the timer is an iframe)
  - 390 px wide: the card fits the screen, the buttons are at least 40 px high, nothing sticks out
  - board HTML from a file or from storage is cleaned by an allowlist (audit 2026-12-23, V3): hostile payloads run and fetch nothing, formulas
    included; a rich ordinary board comes out of Tallenna exactly as it went in
  - a remembered name list is deleted only after a question (V5); Space presses the focused button and opens a hidden timer before starting it,
    Esc then Tab / Shift+Tab leaves the board text (V6); a window with an old copy of a board warns and does not write over a newer one (V4)
Exit status 1 on any failure."""
import os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from courses import ROOT
from _browser import launch
from playwright.sync_api import sync_playwright

PAGE = (ROOT / "tyokalut" / "luokkanaytto.html").as_uri()
SHOTS = os.environ.get("ONNENPYORA_SHOTS")
SECRET = ["Testinimi Alfa", "Testinimi Beeta", "Testinimi Gamma", "Testinimi Delta"]
fails = []

# the root copy of the classroom screen must be identical to the tool (cmp): a stale copy would publish an old wheel
_a, _b = ROOT.parent / "kiviruukki-classroom-screen.html", ROOT / "tyokalut" / "luokkanaytto.html"
if _a.read_bytes() != _b.read_bytes():
    print("FAIL kiviruukki-classroom-screen.html differs from tyokalut/luokkanaytto.html (copy the tool to the root)"); sys.exit(1)
print("ok   kiviruukki-classroom-screen.html is identical to tyokalut/luokkanaytto.html")


def check(ok, msg):
    print(("ok   " if ok else "FAIL ") + msg)
    if not ok:
        fails.append(msg)


def chi2_ok(counts, draws, z=3.719):
    """Chi-square uniformity test. z = 3.719 is p = 1e-4 (used with a fixed-seed generator, where the result is deterministic);
    with the real generator z = 7.0 (p about 1e-12 per test, Wilson-Hilferty approximation), so a false alarm is far below 1e-9."""
    k = len(counts); e = draws / k
    chi = sum((c - e) ** 2 / e for c in counts)
    # critical value of chi-square with k-1 degrees of freedom, Wilson-Hilferty approximation
    d = k - 1
    crit = d * (1 - 2 / (9 * d) + z * (2 / (9 * d)) ** .5) ** 3
    return chi < crit, chi, crit


def open_page(pw_browser, width=1280, height=720, reduced=False, touch=False):
    ctx = pw_browser.new_context(viewport={"width": width, "height": height}, reduced_motion="reduce" if reduced else "no-preference",
                                 has_touch=touch, is_mobile=touch)
    page = ctx.new_page()
    reqs = []
    page.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(("file:", "data:", "blob:", "about:")) else None)
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(PAGE)
    page.wait_for_selector("#wheel", state="attached")
    return ctx, page, reqs, errs


def open_wheel(page):
    page.click('.widget-toggle[data-widget="wheel"]')
    page.wait_for_selector("#wheel", state="visible")


with sync_playwright() as pw:
    br = launch(pw)

    # ---- randomness --------------------------------------------------------
    ctx, page, reqs, errs = open_page(br)
    # a stubbed crypto.getRandomValues: values come from a queue, then from the real generator
    r = page.evaluate("""() => {
      const real = crypto.getRandomValues.bind(crypto);
      const q = []; let calls = 0;
      crypto.getRandomValues = a => { calls++; if (q.length){ a[0] = q.shift(); return a; } return real(a); };
      const R = window.kiviruukkiWheel.randInt, out = {};
      out.n1 = R(1);
      // n = 7: limit = 2^32 - (2^32 % 7) = 4294967295 - 3 + ... ; the top values must be rejected
      const lim = 4294967296 - (4294967296 % 7);
      q.push(4294967295, lim, lim - 1);        // two rejected, then lim-1 accepted
      calls = 0; out.top = R(7); out.topCalls = calls; out.expectTop = (lim - 1) % 7;
      q.push(0); out.zero = R(7);
      q.push(6); out.six = R(7);
      q.push(4294967295); out.pow2 = R(4);     // a power of two never rejects
      let threw = 0; for (const bad of [0, -1, 1.5, NaN, 4294967297]) { try { R(bad); } catch(e) { threw++; } }
      out.threw = threw;
      crypto.getRandomValues = real;
      // a fixed-seed generator (mulberry32) behind getRandomValues: the same 70 000 words every run, so the chi-square result is deterministic
      let seed = 20261211;
      const mb = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0); };
      const draw = (n, N) => { const c = new Array(n).fill(0); for (let i = 0; i < N; i++) c[R(n)]++; return c; };
      crypto.getRandomValues = a => { a[0] = mb(); return a; };
      out.s7 = draw(7, 70000); out.s30 = draw(30, 70000);
      crypto.getRandomValues = real;
      out.c7 = draw(7, 70000); out.c30 = draw(30, 70000);
      return out;
    }""")
    check(r["n1"] == 0, "randInt(1) is 0")
    check(r["topCalls"] == 3 and r["top"] == r["expectTop"], f"values at the top of the 32-bit range are rejected (calls {r['topCalls']}, got {r['top']})")
    check(r["zero"] == 0 and r["six"] == 6, "randInt(7): the bounds 0 and 6 are reachable")
    check(r["pow2"] == 3, "randInt(4) takes the low bits of 2^32-1: 3")
    check(r["threw"] == 5, "randInt rejects 0, negative, fractional, NaN and over 2^32")
    for key, n in (("s7", 7), ("s30", 30)):   # fixed seed: deterministic, p = 1e-4 bound
        ok, chi, crit = chi2_ok(r[key], 70000)
        check(ok and min(r[key]) > 0, f"70 000 seeded draws for n = {n} are uniform (chi-square {chi:.1f} < {crit:.1f})")
    for key, n in (("c7", 7), ("c30", 30)):   # the real generator: strict bound, false alarm about 1e-12
        ok, chi, crit = chi2_ok(r[key], 70000, z=7.0)
        check(ok and min(r[key]) > 0, f"70 000 real draws for n = {n} are uniform (chi-square {chi:.1f} < {crit:.1f})")

    pl = page.evaluate("""() => window.kiviruukkiWheel.parseLines('  Opiskelija 1 \\r\\n\\r\\n\\t\\nOpiskelija   2\\n   \\nOpiskelija 3').map(x => [x.label, x.line])""")
    check(pl == [["Opiskelija 1", 0], ["Opiskelija 2", 3], ["Opiskelija 3", 5]], f"parseLines: blank lines and spaces dropped, line numbers kept ({pl})")
    check(not errs, "no page errors on load: " + "; ".join(errs))
    ctx.close()

    # ---- numbers mode, reduced motion so a draw ends at once ----------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page)
    check(page.get_attribute("#wheelTabNums", "aria-pressed") == "true", "numbers mode is the default")
    check(page.input_value("#wheelMax") == "30" and page.locator("#wheelNums button").count() == 30, "default range 1-30 with 30 number buttons")
    check(page.locator("#wheelSvg .wheel-seg").count() == 30, "30 slices on the wheel")
    seen = []
    for _ in range(30):
        page.click("#wheelSpin")
        seen.append(page.inner_text("#wheelResult"))
    check(all(s.isdigit() and 1 <= int(s) <= 30 for s in seen), "every result is a number 1-30")
    check(len(set(seen)) > 10, f"results vary ({len(set(seen))} different in 30 draws)")
    # excluded numbers never come up
    page.fill("#wheelMax", "6"); page.press("#wheelMax", "Tab")
    for n in (2, 3):
        page.click(f'#wheelNums button[data-n="{n}"]')
    check(page.locator("#wheelSvg .wheel-seg").count() == 4, "range 1-6 minus 2 and 3 leaves 4 slices")
    got = set()
    for _ in range(80):
        page.click("#wheelSpin"); got.add(page.inner_text("#wheelResult"))
    check(got == {"1", "4", "5", "6"}, f"only the chosen numbers are drawn ({sorted(got)})")
    # remove the drawn one: no repeat until reset
    page.check("#wheelRemove")
    page.click("#wheelReset")
    order = []
    for _ in range(4):
        page.click("#wheelSpin"); order.append(page.inner_text("#wheelResult"))
        page.wait_for_function("document.querySelectorAll('#wheelSvg .wheel-seg').length <= 4 - %d" % len(order), timeout=4000)
    check(sorted(order) == ["1", "4", "5", "6"], f"with removal each number comes exactly once ({order})")
    check(page.is_disabled("#wheelSpin"), "nothing left: the spin button is disabled")
    check("arvottu" in page.inner_text("#wheelNote"), "the note says everything has been drawn")
    check("Arvotut" in page.inner_text("#wheelHist"), "the drawn numbers are listed")
    page.click("#wheelReset")
    check(not page.is_disabled("#wheelSpin") and page.locator("#wheelSvg .wheel-seg").count() == 4, "Nollaa brings the numbers back")
    st = page.evaluate("localStorage.getItem('kiviruukki.wheel')")
    check(st is not None and '"max":6' in st and '"off":[2,3]' in st and '"remove":true' in st, f"number settings are remembered ({st})")
    page.reload()
    open_wheel(page)
    check(page.input_value("#wheelMax") == "6" and page.locator("#wheelSvg .wheel-seg").count() == 4, "after a reload the number settings are back")
    ctx.close()

    # ---- names mode: nothing stored, nothing sent ---------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page)
    reqs.clear()   # the page's own web-font request is older than the wheel; what matters is what happens after names are typed
    page.click("#wheelTabNames")
    check(page.is_disabled("#wheelSpin"), "empty name list: spin is disabled")
    check("tyhjä" in page.inner_text("#wheelNote"), "empty list says so")
    ph = page.get_attribute("#wheelNames", "placeholder")
    check("Opiskelija 1" in ph and not any(n.split()[0] in ph for n in SECRET), "the example shows 'Opiskelija 1…' and no real names")
    page.fill("#wheelNames", "\n".join(SECRET))
    check(page.locator("#wheelSvg .wheel-seg").count() == 4, "four names, four slices")
    page.click("#wheelSpin")
    first = page.inner_text("#wheelResult")
    check(first in SECRET, f"the result is one of the names ({first})")
    page.check("#wheelRemove")
    drawn = []
    for _ in range(4):
        page.click("#wheelSpin"); drawn.append(page.inner_text("#wheelResult"))
        page.wait_for_function("document.querySelectorAll('#wheelSvg .wheel-seg').length < %d" % (5 - len(drawn)) , timeout=4000) if len(drawn) < 4 else page.wait_for_function("document.querySelector('#wheelNote').textContent !== ''", timeout=4000)
    check(sorted(drawn) == sorted(SECRET), f"names drawn once each with removal ({drawn})")
    check(page.input_value("#wheelNames").strip() == "", "the drawn names left the list")
    page.click("#wheelReset")
    check(sorted(page.input_value("#wheelNames").split("\n")) == sorted(SECRET), "Nollaa puts the removed names back")
    # a lone entry and duplicates
    page.fill("#wheelNames", "Opiskelija 1")
    page.click("#wheelSpin"); check(page.inner_text("#wheelResult") == "Opiskelija 1", "one entry: it wins")
    page.click("#wheelClearNames")
    check(page.input_value("#wheelNames") == "" and page.is_disabled("#wheelSpin"), "Tyhjennä lista empties the list")
    page.fill("#wheelNames", "\n".join(SECRET))
    page.click("#wheelSpin")
    # switch language: the name in the result is data and stays as it is
    res = page.inner_text("#wheelResult")
    page.click("#langBtn")
    check(page.inner_text("#wheelResult") == res, "the language switch leaves the drawn name alone")
    check(page.get_attribute("#wheelSpin", "aria-label") == "Spin" and page.get_attribute("#wheelTabNames", "aria-label") == "Names", "English labels: Spin, Names")
    check("Student 1" in page.get_attribute("#wheelNames", "placeholder"), "English example 'Student 1'")
    check("Lucky wheel" in page.get_attribute("#wheelSvg", "aria-label"), "the wheel's label is translated")
    page.click("#langBtn")
    check(page.get_attribute("#wheelSpin", "aria-label") == "Pyöräytä" and page.get_attribute("#wheelSpin", "title") == "Pyöräytä", "Finnish again")
    # what the browser holds
    held = page.evaluate("""async () => {
      const out = {ls: JSON.stringify({...localStorage}), ss: JSON.stringify({...sessionStorage}), ck: document.cookie, idb: ''};
      if (indexedDB.databases) { for (const d of await indexedDB.databases()) {
        await new Promise(res => { const rq = indexedDB.open(d.name); rq.onsuccess = () => { const db = rq.result;
          const names = [...db.objectStoreNames]; if (!names.length) { db.close(); return res(); }
          const tx = db.transaction(names); let left = names.length;
          names.forEach(n => { const g = tx.objectStore(n).getAll(); g.onsuccess = () => { out.idb += JSON.stringify(g.result); if (!--left) { db.close(); res(); } }; g.onerror = () => { if (!--left) { db.close(); res(); } }; });
        }; rq.onerror = () => res(); }); } }
      return out; }""")
    for k, v in held.items():
        check(not any(n in v for n in SECRET) and "Testinimi" not in v, f"no name in {k}")
    check(reqs == [], "no network request was made: " + ", ".join(reqs[:3]))
    check(not errs, "no page errors in names mode: " + "; ".join(errs))
    ctx.close()


    # ---- a class list pasted from the school's student system (made-up names only) ----
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page)
    page.click("#wheelTabNames")
    reqs.clear()
    ROSTER = "\n".join([
        "1\t[Esimerkki Opiskelija](https://example.invalid/students/1)\t[26-1X](https://example.invalid/classes/1)\t",
        "2\t[Al-Esimerkki Testi Henkilö](https://example.invalid/students/2)\t[26-1X](https://example.invalid/classes/1)\t",
        "",
        "3\t[VERSAALI ANNA-MARIA](https://example.invalid/students/3)\t[26-1X](https://example.invalid/classes/1)\t",
        "4\t[Yksinimi](https://example.invalid/students/4)\t[26-1X](https://example.invalid/classes/1)\t",
        "5\tTesti Henkilö\t26-1X",
        "[Ääkkönen Ötökkä](https://example.invalid/students/5)",
        "Pelkkä Nimi"])
    got = page.evaluate("t => window.kiviruukkiWheel.parseRoster(t)", ROSTER)
    check(got == ["Opiskelija E", "Testi A", "Anna-Maria V", "Yksinimi", "Henkilö T", "Ötökkä Ä", "Pelkkä Nimi"], f"parseRoster: Etunimi + sukunimen alkukirjain, hyphen, caps, one word, tab form, plain line ({got})")
    check(not any(("http" in g or "26-1X" in g or g[0].isdigit()) for g in got), "no URL, class or row number in the names")
    page.evaluate("""t => { const dt = new DataTransfer(); dt.setData('text', t);
      document.getElementById('wheelNames').dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""", ROSTER)
    lines = page.input_value("#wheelNames").split("\n")
    check(lines == got, f"the paste fills the field with the short names ({lines})")
    check(page.locator("#wheelSvg .wheel-seg[data-i]").count() == 7, "the wheel has one slice per pasted name")
    note = page.inner_text("#wheelPasteNote")
    check(note == "7 nimeä lisätty, muodossa Etunimi S", f"confirmation in Finnish ({note!r})")
    page.click("#langBtn")
    check(page.inner_text("#wheelPasteNote") == "7 names added, as First name S", "confirmation in English")
    check("paste a class list" in page.inner_text("#wheelNamesPane"), "hint in English")
    page.click("#langBtn")
    check("luokkalistan" in page.inner_text("#wheelNamesPane"), "hint in Finnish")
    # a plain name (or a plain list) pastes unchanged
    page.click("#wheelClearNames")
    check(page.inner_text("#wheelPasteNote") == "", "the confirmation is gone after Tyhjennä lista")
    page.evaluate("""() => { const dt = new DataTransfer(); dt.setData('text', 'Esimerkki Opiskelija');
      const ta = document.getElementById('wheelNames'); const ev = new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true});
      window.__plainPrevented = !ta.dispatchEvent(ev); }""")
    check(page.evaluate("window.__plainPrevented") is False, "a plain pasted name is left to the browser (not converted)")
    # pasting into the middle of a list keeps the lines apart
    page.fill("#wheelNames", "Eka Rivi\nToka Rivi")
    page.evaluate("""t => { const ta = document.getElementById('wheelNames'); ta.focus(); ta.setSelectionRange(8, 8);
      const dt = new DataTransfer(); dt.setData('text', t);
      ta.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""", "1\t[Testi Henkilö](https://example.invalid/s/9)\t[26-1X](https://example.invalid/c/1)\t")
    check(page.input_value("#wheelNames").split("\n") == ["Eka Rivi", "Henkilö T", "Toka Rivi"], "pasted at the end of a line: its own line, the others stay")
    # typing clears the confirmation
    page.type("#wheelNames", "x")
    check(page.inner_text("#wheelPasteNote") == "", "typing clears the confirmation")
    # nothing kept, nothing sent
    held = page.evaluate("() => JSON.stringify([{...localStorage}, {...sessionStorage}, document.cookie])")
    check(not any(w in held for w in ("Esimerkki", "Opiskelija", "Henkilö", "Versaali", "VERSAALI", "example.invalid", "26-1X")), "no pasted name, link or class in localStorage, sessionStorage or cookies")
    check(reqs == [], "no network request after the paste")
    check(not errs, "no page errors in the paste test: " + "; ".join(errs))
    if SHOTS:
        page.click("#wheelClearNames")
        page.evaluate("""t => { const dt = new DataTransfer(); dt.setData('text', t);
          document.getElementById('wheelNames').dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""", ROSTER)
        os.makedirs(SHOTS, exist_ok=True)
        page.screenshot(path=os.path.join(SHOTS, "onnenpyora-1280-luokkalista.png"))
    ctx.close()


    # ---- questions mode and the large view (made-up questions only) ---------------------------------------
    QS = ["Kysymys 1: lyhyt kysymys?", "", "Kysymys 2: " + "Pitkä kysymys joka kulkee usealle riville ja jonka pitää näkyä kokonaan ilman leikkautumista. " * 3 + "Loppu?", "Kysymys 3?", "   ", "Kysymys 4: 1\t[Testi Henkilö](https://example.invalid/s/1)\t[26-1X](https://example.invalid/c/1)"]
    for (w, h, tag) in ((1280, 720, "leveä"), (390, 800, "puhelin")):
        ctx, page, reqs, errs = open_page(br, width=w, height=h, reduced=True, touch=(w < 500))
        open_wheel(page)
        reqs.clear()
        page.click("#wheelTabQ")
        check(page.get_attribute("#wheelTabQ", "aria-pressed") == "true" and not page.is_visible("#wheelNames"), f"{tag}: the Kysymykset tab shows its own list")
        check(page.is_disabled("#wheelSpin"), f"{tag}: no questions: spin is disabled")
        ph = page.get_attribute("#wheelQuestions", "placeholder")
        check(ph.startswith("Kysymys 1"), f"{tag}: the example is 'Kysymys 1…' ({ph[:20]!r})")
        page.evaluate("""t => { const ta = document.getElementById('wheelQuestions'); const dt = new DataTransfer(); dt.setData('text', t);
          window.__qPrevented = !ta.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""", QS[5])
        check(page.evaluate("window.__qPrevented") is False, f"{tag}: a roster-like paste is NOT converted in the questions mode")
        page.fill("#wheelQuestions", "\n".join(QS))
        check(page.locator("#wheelSvg .wheel-seg[data-i]").count() == 4, f"{tag}: blank lines skipped: 4 slices for 4 questions")
        labels = page.evaluate("[...document.querySelectorAll('#wheelSvg .wheel-label')].map(e => e.textContent)")
        check(labels == ["1", "2", "3", "4"], f"{tag}: the wheel shows the question numbers ({labels})")
        seen = set()
        for _ in range(60):
            page.click("#wheelSpin"); r = page.inner_text("#wheelResult"); seen.add(r.split(".")[0])
            # the whole question text is inside the box (no clipping), at every draw
            # nothing is cut off silently: the text fits, or the box scrolls (a very long question at the font floor of 24 px)
            fits = page.evaluate("""(() => { const r = document.getElementById('wheelResult'); const cs = getComputedStyle(r);
              return r.scrollWidth <= r.clientWidth + 1 && (r.scrollHeight <= r.clientHeight + 1 || (cs.overflowY === 'auto' && parseFloat(cs.fontSize) >= 24)); })()""")
            if not fits: break
        check(fits, f"{tag}: every drawn question, the long one included, fits its box")
        check(seen == {"1", "2", "3", "4"}, f"{tag}: every question comes up ({sorted(seen)})")
        # the long one in full
        for _ in range(200):
            page.click("#wheelSpin")
            if page.inner_text("#wheelResult").startswith("2."): break
        txt = page.inner_text("#wheelResult")
        check(txt.endswith("Loppu?") and txt.startswith("2. Kysymys 2:"), f"{tag}: the long question is shown in full ({len(txt)} characters)")
        fs = page.evaluate("parseFloat(getComputedStyle(document.getElementById('wheelResult')).fontSize)")
        check(fs >= 24, f"{tag}: the long question stays readable ({fs:.0f} px)")
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True); page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-kysymykset.png"))
        # remove the drawn one: each exactly once, the numbers on the wheel stay those of the list
        page.check("#wheelRemove"); page.click("#wheelReset")
        order = []
        for k in range(4):
            page.click("#wheelSpin"); order.append(page.inner_text("#wheelResult").split(".")[0])
            page.wait_for_function("document.querySelectorAll('#wheelSvg .wheel-seg[data-i]').length === %d" % (3 - k) if k < 3 else "document.getElementById('wheelNote').textContent !== ''", timeout=4000)
            if k == 0:
                left = page.evaluate("[...document.querySelectorAll('#wheelSvg .wheel-label')].map(e => e.textContent)")
                check(order[0] not in left and len(left) == 3, f"{tag}: the drawn number leaves the wheel, the others keep their numbers ({left})")
        check(sorted(order) == ["1", "2", "3", "4"], f"{tag}: with removal each question comes exactly once ({order})")
        check(page.is_disabled("#wheelSpin"), f"{tag}: all drawn: spin disabled")
        check("Arvotut" in page.inner_text("#wheelHist"), f"{tag}: the drawn question numbers are listed")
        page.click("#wheelReset")
        check(page.locator("#wheelSvg .wheel-seg[data-i]").count() == 4, f"{tag}: Nollaa brings the questions back")
        # nothing kept, nothing sent
        held = page.evaluate("() => JSON.stringify([{...localStorage}, {...sessionStorage}, document.cookie])")
        check("Kysymys" not in held and "Pitkä" not in held and "example.invalid" not in held, f"{tag}: no question text in localStorage, sessionStorage or cookies")
        check('"mode":"questions"' in page.evaluate("localStorage.getItem('kiviruukki.wheel')"), f"{tag}: only the mode is remembered")
        check(reqs == [], f"{tag}: no network request in the questions mode")
        # English
        page.click("#langBtn")
        check(page.get_attribute("#wheelTabQ", "aria-label") == "Questions" and page.get_attribute("#wheelBig", "aria-label") == "Show large", f"{tag}: English: Questions, Show large")
        check(page.get_attribute("#wheelQuestions", "placeholder").startswith("Question 1"), f"{tag}: English example 'Question 1'")
        page.click("#langBtn")

        # ---- the large view ----
        page.click("#wheelBig")
        check(page.evaluate("document.getElementById('wheel').classList.contains('wheel-big')"), f"{tag}: Näytä isona opens the large view")
        box = page.evaluate("(() => { const r = document.getElementById('wheel').getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; })()")
        check(abs(box[0]) < 1 and abs(box[1]) < 1 and abs(box[2] - w) < 2 and abs(box[3] - h) < 2, f"{tag}: the large view covers the whole screen {box}")
        check(page.is_visible("#wheelBigClose") and page.is_visible("#wheelSpin") and not page.is_visible("#wheelNames"), f"{tag}: Sulje and Pyöräytä are visible, the settings are hidden")
        check(page.evaluate("document.activeElement.id") == "wheelSpin", f"{tag}: focus goes to Pyöräytä")
        page.click("#wheelSpin")
        inside = page.evaluate("""() => ['wheelSpin', 'wheelReset', 'wheelBigClose', 'wheelResult'].map(id => { const r = document.getElementById(id).getBoundingClientRect();
            return [id, r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1]; }).filter(x => !x[1]).map(x => x[0])""")
        check(inside == [], f"{tag}: the buttons and the result are inside the screen ({inside})")
        d = page.evaluate("document.getElementById('wheelSvg').getBoundingClientRect().height")
        check(d >= (480 if w >= 1000 else 240), f"{tag}: the wheel is big ({d:.0f} px)")
        fits = page.evaluate("(() => { const r = document.getElementById('wheelResult'); const cs = getComputedStyle(r); return r.scrollHeight <= r.clientHeight + 1 || (cs.overflowY === 'auto' && parseFloat(cs.fontSize) >= 16); })()")
        check(fits, f"{tag}: the drawn question fits in the large view")
        if SHOTS: page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-isona.png"))
        # the keyboard stays inside the view
        seq = []
        for _ in range(4):
            page.keyboard.press("Tab"); seq.append(page.evaluate("document.activeElement.id"))
        check(set(seq) <= {"wheelSpin", "wheelOk", "wheelNo", "wheelReset", "wheelSound", "wheelBigClose"} and len(set(seq)) == 4, f"{tag}: Tab stays among the large view's buttons ({seq})")
        page.keyboard.press("Escape")
        check(not page.evaluate("document.getElementById('wheel').classList.contains('wheel-big')"), f"{tag}: Esc closes the large view")
        check(page.evaluate("document.activeElement.id") == "wheelBig", f"{tag}: focus returns to Näytä isona")
        # exitFullscreen is asynchronous and its fullscreenchange closes a large view that is open by then: wait for it to settle
        page.wait_for_function("!document.fullscreenElement")
        page.click("#wheelBig"); page.click("#wheelBigClose")
        check(not page.evaluate("document.getElementById('wheel').classList.contains('wheel-big')") and page.is_visible("#wheelQuestions"), f"{tag}: Sulje closes it, the settings are back")
        check(not errs, f"{tag}: no page errors: " + "; ".join(errs))
        ctx.close()


    # ---- sound: Web Audio, a stubbed AudioContext records what would be played ---------------------------
    STUB = """(() => { const log = window.__snd = {contexts: 0, started: 0, maxGain: 0, resumed: 0, files: 0};
      const note = v => { if (typeof v === 'number' && v > log.maxGain) log.maxGain = v; };
      class Param { constructor(){ this._v = 1; } get value(){ return this._v; } set value(v){ this._v = v; note(v); }
        setValueAtTime(v){ note(v); } exponentialRampToValueAtTime(v){ note(v); } linearRampToValueAtTime(v){ note(v); } setTargetAtTime(v){ note(v); } }
      class Node { connect(n){ return n; } disconnect(){} }
      class Gain extends Node { constructor(){ super(); this.gain = new Param(); } }
      class Osc extends Node { constructor(){ super(); this.frequency = new Param(); this.type = 'sine'; } start(){ log.started++; } stop(){} }
      window.AudioContext = class { constructor(){ log.contexts++; this.currentTime = 0; this.state = 'running'; this.destination = new Node(); }
        createGain(){ return new Gain(); } createOscillator(){ return new Osc(); } resume(){ log.resumed++; return Promise.resolve(); } };
      window.webkitAudioContext = window.AudioContext; })()"""
    for (reduced, soundOn, expect_sound, tag) in ((False, True, True, "sound on"), (False, False, False, "sound off"), (True, True, False, "reduced motion")):
        ctx = br.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce" if reduced else "no-preference")
        ctx.add_init_script(STUB)
        page = ctx.new_page(); reqs = []; errs = []
        page.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(("file:", "data:", "blob:", "about:")) else None)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(PAGE); open_wheel(page); reqs.clear()
        check(page.get_attribute("#wheelSound", "data-on") == "true" and "päällä" in page.get_attribute("#wheelSound", "aria-label"), f"{tag}: the sound is on by default and says so")
        check(page.evaluate("window.__snd.contexts") == 0, f"{tag}: no AudioContext before the Spin click")
        if not soundOn:
            page.click("#wheelSound")
            check(page.get_attribute("#wheelSound", "data-on") == "false" and "pois" in page.get_attribute("#wheelSound", "aria-label"), f"{tag}: the button switches the sound off and says so")
            check(page.get_attribute("#wheelMute", "display") == "inline", f"{tag}: the icon shows the muted state")
            check('"sound":false' in page.evaluate("localStorage.getItem('kiviruukki.wheel')"), f"{tag}: the choice is remembered (the setting only)")
        page.fill("#wheelMax", "10"); page.press("#wheelMax", "Tab")
        page.click("#wheelSpin")
        if reduced:
            page.wait_for_timeout(300)
        else:
            page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=9000)
        snd = page.evaluate("window.__snd")
        if expect_sound:
            check(snd["contexts"] == 1 and snd["started"] >= 12, f"{tag}: clicks and the stop tone are played ({snd['started']} sounds, {snd['contexts']} context)")
        else:
            check(snd["started"] == 0, f"{tag}: no sound is made ({snd['started']})")
        check(reqs == [], f"{tag}: no network request (no sound files)")
        check(not errs, f"{tag}: no page errors: " + "; ".join(errs))
        if tag == "sound on" and SHOTS:
            page.screenshot(path=os.path.join(SHOTS, "onnenpyora-1280-aani.png"))
            page.click("#wheelSound")
            page.screenshot(path=os.path.join(SHOTS, "onnenpyora-1280-aani-pois.png"))
            page.click("#langBtn")
            check(page.get_attribute("#wheelSound", "aria-label") == "Sound off" and page.get_attribute("#wheelSound", "title") == "Sound off", "English: Sound off")
            page.click("#wheelBig")
            check(page.is_visible("#wheelSound"), "the sound button is also in the large view")
            page.screenshot(path=os.path.join(SHOTS, "onnenpyora-1280-isona-aani.png"))
        ctx.close()


    # switching the sound off in the middle of a spin silences it at once (a teacher expects an instant mute)
    ctx = br.new_context(viewport={"width": 1280, "height": 720}); ctx.add_init_script(STUB)
    page = ctx.new_page(); page.goto(PAGE); open_wheel(page)
    page.fill("#wheelMax", "20"); page.press("#wheelMax", "Tab")
    page.click("#wheelSpin"); page.wait_for_timeout(1200)
    page.click("#wheelSound")
    n0 = page.evaluate("window.__snd.started")
    page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=9000)
    check(n0 >= 3 and page.evaluate("window.__snd.started") == n0, f"muting during a spin stops the sound at once ({n0} sounds before, {page.evaluate('window.__snd.started')} after)")
    ctx.close()


    # a phone on its side (800x390): the large view shows the wheel, the result and every button, Sulje covers nothing
    for q in ("Kysymys 2: Selitä omin sanoin, miksi kappale jatkaa liikettään ilman ulkoista voimaa?", "Kysymys 2: " + "Hyvin pitkä kysymys jonka pitää olla luettavissa. " * 10):
        ctx, page, reqs, errs = open_page(br, width=800, height=390, reduced=True, touch=True)
        open_wheel(page); page.click("#wheelTabQ"); page.fill("#wheelQuestions", "Kysymys 1: lyhyt?\n" + q)
        for _ in range(80):
            page.click("#wheelSpin")
            if page.inner_text("#wheelResult").startswith("2."): break
        page.click("#wheelBig")
        r = page.evaluate("""() => { const g = id => document.getElementById(id).getBoundingClientRect();
          const ids = ['wheelSpin', 'wheelReset', 'wheelSound', 'wheelBigClose', 'wheelResult', 'wheelSvg'];
          const out = ids.filter(i => g(i).bottom > innerHeight + 1 || g(i).top < -1 || g(i).right > innerWidth + 1);
          const c = g('wheelBigClose'), res = g('wheelResult'), sv = g('wheelSvg');
          const hit = (a, b) => a.left < b.right && a.right > b.left && a.top < b.bottom && a.bottom > b.top;
          return {out, closeOnResult: hit(c, res), closeOnWheel: hit(c, sv)}; }""")
        check(r["out"] == [] and not r["closeOnResult"] and not r["closeOnWheel"], f"800x390: everything inside the screen, Sulje covers nothing ({r})")
        ctx.close()


    # an already numbered question list is not numbered twice ("1. …", "2) …"); a number that belongs to the question stays
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); page.click("#wheelTabQ")
    page.fill("#wheelQuestions", "1. Kysymys A?\n2) Kysymys B?\n3.Kysymys C?\n42 on vastaus: Kysymys D?\n5.")
    seen = {}
    for _ in range(120):
        page.click("#wheelSpin"); r = page.inner_text("#wheelResult"); seen[r.split(".")[0]] = r
        if len(seen) == 5: break
    check(seen.get("1") == "1. Kysymys A?" and seen.get("2") == "2. Kysymys B?", f"numbered lines are not numbered twice ({seen.get('1')!r}, {seen.get('2')!r})")
    check(seen.get("3") == "3. 3.Kysymys C?" and seen.get("4") == "4. 42 on vastaus: Kysymys D?" and seen.get("5") == "5. 5.", f"only 'number + dot/paren + space' is removed ({seen.get('3')!r}, {seen.get('4')!r}, {seen.get('5')!r})")
    ctx.close()


    # ---- Nimi + kysymys: one spin draws a name and a question (made-up names and questions only) -----------
    for (w, h, tag) in ((1280, 720, "leveä"), (390, 800, "puhelin")):
        ctx, page, reqs, errs = open_page(br, width=w, height=h, reduced=True, touch=(w < 500))
        open_wheel(page); reqs.clear()
        page.click("#wheelTabB")
        check(page.get_attribute("#wheelTabB", "aria-pressed") == "true" and page.is_visible("#wheelNames") and page.is_visible("#wheelQuestions"), f"{tag}: Nimi + kysymys shows both lists")
        tabs = page.evaluate("[...document.querySelectorAll('#wheel .wheel-tabs button')].map(b => { const r = b.getBoundingClientRect(); const c = document.getElementById('wheel').getBoundingClientRect(); return [r.height >= 40, r.left >= c.left - 1 && r.right <= c.right + 1]; })")
        check(len(tabs) == 5 and all(a and b for a, b in tabs), f"{tag}: the five tabs fit inside the card, each at least 40 px high")
        check(page.is_disabled("#wheelSpin"), f"{tag}: no names: spin is disabled")
        page.evaluate("""t => { const ta = document.getElementById('wheelNames'); const dt = new DataTransfer(); dt.setData('text', t);
          ta.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true})); }""",
          "1\t[Esimerkki Opiskelija](https://example.invalid/s/1)\t[26-1X](https://example.invalid/c/1)\t\n2\t[Testi Henkilö](https://example.invalid/s/2)\t[26-1X](https://example.invalid/c/1)\t\n3\t[Malli Kolmas](https://example.invalid/s/3)\t[26-1X](https://example.invalid/c/1)\t")
        check(page.input_value("#wheelNames").split("\n") == ["Opiskelija E", "Henkilö T", "Kolmas M"], f"{tag}: the class list is converted to Etunimi S in this mode too")
        page.fill("#wheelQuestions", "Kysymys 1?\nKysymys 2?\nKysymys 3?")
        check(page.locator("#wheelSvg .wheel-seg[data-i]").count() == 3 and page.evaluate("[...document.querySelectorAll('#wheelSvg .wheel-label')].map(e => e.textContent.slice(0, 5))") != ["1", "2", "3"], f"{tag}: the wheel carries the names")
        names, qs = set(), set()
        for _ in range(80):
            page.click("#wheelSpin")
            nm = page.inner_text("#wheelResult .wr-name"); q = page.inner_text("#wheelResult .wr-q")
            names.add(nm); qs.add(q)
        check(names == {"Opiskelija E", "Henkilö T", "Kolmas M"} and qs == {"Kysymys 1?", "Kysymys 2?", "Kysymys 3?"}, f"{tag}: every name and every question comes up ({sorted(names)}, {sorted(qs)})")
        fits = page.evaluate("(() => { const r = document.getElementById('wheelResult'); return r.scrollHeight <= r.clientHeight + 1 && r.scrollWidth <= r.clientWidth + 1; })()")
        check(fits, f"{tag}: the name and the question fit in the result")
        # remove: every name and every question once; the 4th spin (no names left) is impossible, so use 3 + 3
        page.check("#wheelRemove"); page.click("#wheelReset")
        pairs = []
        for k in range(3):
            page.click("#wheelSpin"); pairs.append((page.inner_text("#wheelResult .wr-name"), page.inner_text("#wheelResult .wr-q")))
            page.wait_for_function("document.getElementById('wheelNames').value.split('\\n').filter(Boolean).length === %d" % (2 - k), timeout=4000)
        check(sorted(p[0] for p in pairs) == ["Henkilö T", "Kolmas M", "Opiskelija E"] and sorted(p[1] for p in pairs) == ["Kysymys 1?", "Kysymys 2?", "Kysymys 3?"], f"{tag}: with removal each name and each question comes exactly once ({pairs})")
        check(page.is_disabled("#wheelSpin") and "arvottu" in page.inner_text("#wheelNote"), f"{tag}: all drawn: spin disabled, the note says so")
        page.click("#wheelReset")
        check(sorted(page.input_value("#wheelNames").split("\n")) == ["Henkilö T", "Kolmas M", "Opiskelija E"] and not page.is_disabled("#wheelSpin"), f"{tag}: Nollaa brings both lists back")
        # more names than questions: the spin that has no question left shows the name alone
        page.fill("#wheelNames", "Opiskelija A\nOpiskelija B"); page.fill("#wheelQuestions", "Kysymys 1?")
        page.click("#wheelSpin")
        page.click("#wheelSpin")
        check(page.locator("#wheelResult .wr-q").count() == 0 and page.inner_text("#wheelResult").startswith("Opiskelija "), f"{tag}: no question left: the name alone")
        page.fill("#wheelNames", "\n".join(f"Opiskelija {i}" for i in range(1, 7))); page.fill("#wheelQuestions", "Kysymys 1: Selitä omin sanoin, miksi kappale jatkaa liikettään ilman ulkoista voimaa?\nKysymys 2: Mikä on kiihtyvyyden yksikkö?")
        page.uncheck("#wheelRemove"); page.click("#wheelSpin")
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True); page.evaluate("document.querySelector('.wheel-body').scrollTop = 0")
            page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-nimi-kysymys.png"))
        # the large view
        page.click("#wheelBig")
        inside = page.evaluate("""() => ['wheelResult', 'wheelSpin', 'wheelBigClose'].map(id => { const r = document.getElementById(id).getBoundingClientRect();
            return [id, r.left >= -1 && r.top >= -1 && r.right <= innerWidth + 1 && r.bottom <= innerHeight + 1]; }).filter(x => !x[1]).map(x => x[0])""")
        check(inside == [] and page.locator("#wheelResult .wr-name").count() == 1 and page.locator("#wheelResult .wr-q").count() == 1, f"{tag}: the large view shows the name and the question inside the screen ({inside})")
        page.click("#wheelSpin"); page.wait_for_timeout(100)
        check(page.locator("#wheelResult .wr-name").count() == 1 and page.locator("#wheelResult .wr-q").count() == 1, f"{tag}: spinning in the large view draws both")
        if SHOTS: page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-nimi-kysymys-isona.png"))
        page.keyboard.press("Escape")
        page.click("#langBtn")
        check(page.get_attribute("#wheelTabB", "aria-label") == "Name + question", f"{tag}: English tab label")
        held = page.evaluate("() => JSON.stringify([{...localStorage}, {...sessionStorage}, document.cookie])")
        check(not any(x in held for x in ("Opiskelija", "Henkilö", "Kolmas", "Kysymys", "example.invalid")), f"{tag}: no name or question in localStorage, sessionStorage or cookies")
        check(reqs == [], f"{tag}: no network request")
        check(not errs, f"{tag}: no page errors: " + "; ".join(errs))
        ctx.close()

    # ---- real animation, keyboard -------------------------------------------
    ctx, page, reqs, errs = open_page(br)
    open_wheel(page)
    page.fill("#wheelMax", "12"); page.press("#wheelMax", "Tab")
    page.focus("#wheelSpin")
    page.keyboard.press("Space")
    page.wait_for_function("document.getElementById('wheelSpin').disabled", timeout=1000)
    check(page.inner_text("#wheelResult") == "?", "while spinning the result is hidden")
    check(page.evaluate("[...document.querySelectorAll('#wheelTabNames,#wheelReset,#wheelMax')].every(e => e.disabled)"), "controls are locked while spinning")
    r1 = page.evaluate("document.getElementById('wheelRot').getAttribute('transform')")
    page.wait_for_timeout(1500)
    r2 = page.evaluate("document.getElementById('wheelRot').getAttribute('transform')")
    check(r1 != r2, "the wheel turns")
    page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=9000)
    win = page.inner_text("#wheelResult")
    # the slice under the pointer (top) is the winner
    under = page.evaluate("""() => {
      const g = document.getElementById('wheelRot'); const rot = parseFloat(g.getAttribute('transform').slice(7));
      const n = g.querySelectorAll('.wheel-seg[data-i]').length; const seg = 360 / n;
      const phi = ((-rot) % 360 + 360) % 360;               // wheel angle now at the top
      const i = Math.floor(phi / seg);
      const labels = [...g.querySelectorAll('.wheel-label')].map(t => t.textContent);
      return {i, label: labels[i], win: g.querySelector('.wheel-seg.win') ? 1 : -1}; }""")
    check(under["label"] == win and under["win"] == 1, f"the wheel stopped on the winner ({win}, slice {under['i']})")
    # Tab order reaches the controls
    page.focus("#wheelTabNums")
    ids = []
    for _ in range(45):
        page.keyboard.press("Tab"); ids.append(page.evaluate("document.activeElement.id || document.activeElement.dataset.n || document.activeElement.tagName"))
    check("wheelMax" in ids and "wheelRemove" in ids, f"Tab reaches the controls ({ids})")
    ctx.close()

    # ---- screenshots and phone width ----------------------------------------
    for (w, h, name) in ((1280, 720, "leveä"), (390, 800, "puhelin")):
        ctx, page, reqs, errs = open_page(br, width=w, height=h, reduced=True, touch=(w < 500))
        open_wheel(page)
        page.click("#wheelTabNames")
        page.fill("#wheelNames", "\n".join(f"Opiskelija {i}" for i in range(1, 9)))
        page.click("#wheelSpin")
        box = page.evaluate("(() => { const r = document.getElementById('wheel').getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; })()")
        check(w >= 700 or box[2] - box[0] >= w - 30, f"{name}: on a phone the card is the whole width")
        check(box[0] >= -1 and box[2] <= w + 1 and box[3] <= h + 1, f"{name} {w} px: the card is inside the screen {box}")
        check(page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"{name} {w} px: no sideways scrolling of the page")
        small = page.evaluate("""() => [...document.querySelectorAll('#wheel button:not(.card-close), #wheel input:not([type=checkbox]), #wheel textarea, #wheel .wheel-check')].filter(e => e.offsetParent && e.getBoundingClientRect().height < 40).map(e => e.id || e.textContent)""")
        check(small == [], f"{name} {w} px: controls at least 40 px high ({small})")
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
            page.evaluate("document.querySelector('.wheel-body').scrollTop = 0")
            page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-nimet.png"))
            page.click("#wheelTabNums")
            page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-numerot.png"))
        ctx.close()

    # ---- scoring: ✓ / ✗ after a draw, in memory only ------------------------------------------------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); reqs.clear()      # the page's own font stylesheet is not the wheel's
    page.click("#wheelTabNames")
    page.fill("#wheelNames", "Testinimi Alfa")                      # one made-up name: every draw is the same name
    ls0 = page.evaluate("localStorage.getItem('kiviruukki.wheel')")
    check(page.is_disabled("#wheelOk") and page.is_disabled("#wheelNo"), "scoring: ✓ and ✗ are disabled before a draw")
    page.click("#wheelSpin")
    check(not page.is_disabled("#wheelOk") and not page.is_disabled("#wheelNo"), "scoring: ✓ and ✗ are enabled after a draw")
    page.click("#wheelOk")
    check(page.inner_text("#wheelOkN") == "1" and page.inner_text("#wheelNoN") == "0" and page.get_attribute("#wheelOk", "aria-pressed") == "true", "scoring: ✓ counts one and is pressed")
    check(page.inner_text("#wheelResult .wheel-tally") == "✓1 ✗0", "scoring: the name shows a small tally beside it")
    page.click("#wheelOk")
    check(page.inner_text("#wheelOkN") == "0" and page.get_attribute("#wheelOk", "aria-pressed") == "false" and page.locator("#wheelResult .wheel-tally").count() == 0, "scoring: ✓ again takes the mark back")
    page.click("#wheelNo"); page.click("#wheelOk")
    check(page.inner_text("#wheelOkN") == "1" and page.inner_text("#wheelNoN") == "0", "scoring: ✓ after ✗ changes the mark, never counts twice")
    page.click("#wheelSpin"); check(page.get_attribute("#wheelOk", "aria-pressed") == "false", "scoring: a new draw starts unmarked")
    page.click("#wheelNo")
    page.click("#wheelSpin"); page.click("#wheelOk")
    check((page.inner_text("#wheelOkN"), page.inner_text("#wheelNoN")) == ("2", "1"), "scoring: the totals beside the wheel read ✓ 2 · ✗ 1")
    check(page.inner_text("#wheelResult .wheel-tally") == "✓2 ✗1", "scoring: the same name collects its own tally (✓2 ✗1)")
    check("2" in page.inner_text("#wheelScoreSr") and "1" in page.inner_text("#wheelScoreSr") and "Oikein" in page.inner_text("#wheelScoreSr"), "scoring: a status line tells the totals to a screen reader")
    after = page.evaluate("localStorage.getItem('kiviruukki.wheel')")
    held = page.evaluate("JSON.stringify({ls: {...localStorage}, ss: {...sessionStorage}, ck: document.cookie})")
    check(after == ls0 and "Testinimi" not in held and "score" not in held.lower() and "✓" not in held, f"scoring: nothing of the score or a name is stored ({after})")
    check(reqs == [], f"scoring: no network request ({reqs})")
    page.click("#langBtn")
    check(page.get_attribute("#wheelOk", "aria-label") == "Correct" and page.get_attribute("#wheelNo", "title") == "Wrong" and "Correct 2, wrong 1" in page.inner_text("#wheelScoreSr"), "scoring: English labels and status")
    page.click("#langBtn")
    page.click("#wheelReset")
    check((page.inner_text("#wheelOkN"), page.inner_text("#wheelNoN")) == ("0", "0") and page.is_disabled("#wheelOk"), "scoring: Nollaa zeroes the score")
    page.click("#wheelSpin"); page.click("#wheelOk"); page.click("#wheelTabNums")
    check(page.inner_text("#wheelOkN") == "1" and page.is_disabled("#wheelOk"), "scoring: the total stays when the mode changes, nothing to mark until the next draw")
    page.click("#wheelSpin"); page.click("#wheelNo")
    check(page.locator("#wheelResult .wheel-tally").count() == 0 and (page.inner_text("#wheelOkN"), page.inner_text("#wheelNoN")) == ("1", "1"), "scoring: numbers count in the total, with no per-number tally")
    # buttons while the wheel turns (real animation) are locked
    ctx.close()
    ctx, page, reqs, errs = open_page(br)
    open_wheel(page)
    page.click("#wheelSpin")
    check(page.is_disabled("#wheelOk") and page.is_disabled("#wheelNo"), "scoring: ✓ and ✗ are locked while the wheel turns")
    page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=9000)
    check(not page.is_disabled("#wheelOk"), "scoring: ✓ and ✗ unlock when it stops")
    ctx.close()
    # a reload zeroes the score
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); page.click("#wheelSpin"); page.click("#wheelOk"); page.reload(); page.wait_for_selector("#wheel", state="attached"); open_wheel(page)
    check((page.inner_text("#wheelOkN"), page.inner_text("#wheelNoN")) == ("0", "0"), "scoring: a reload zeroes the score")
    check(not errs, "scoring: no page errors: " + "; ".join(errs))
    ctx.close()

    # ---- Kierros: kaikki vastaavat (round: nobody twice before everyone has had a turn; memory only) --------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); reqs.clear()
    check(page.is_hidden("#wheelRound"), "round: the button is not shown in the numbers mode")
    page.click("#wheelTabNames")
    ls0 = page.evaluate("localStorage.getItem('kiviruukki.wheel')")   # after the mode was chosen: the round must add nothing
    NAMES6 = ["Testinimi Alfa", "Testinimi Beeta", "Testinimi Gamma", "Testinimi Delta", "Testinimi Epsilon", "Testinimi Zeta"]
    page.fill("#wheelNames", "\n".join(NAMES6))
    check(page.get_attribute("#wheelRound", "aria-label") == "Kierros: kaikki vastaavat" and page.get_attribute("#wheelRound", "title") == "Kierros: kaikki vastaavat" and page.get_attribute("#wheelRound", "aria-pressed") == "false", "round: symbol button with aria-label and title, off by default")
    page.click("#wheelRound")
    check(page.get_attribute("#wheelRound", "aria-pressed") == "true" and page.is_disabled("#wheelRemove"), "round: on; 'remove the drawn one' is left to the round")
    check(page.inner_text("#wheelNote") == "⟳ 0/6", f"round: the counter reads 0/6 ({page.inner_text('#wheelNote')})")
    from collections import Counter
    got = []
    for k in range(12):
        page.click("#wheelSpin"); got.append(page.inner_text("#wheelResult"))
        page.wait_for_timeout(1500)           # the drawn one leaves the wheel after a moment
        if k == 2: check(page.inner_text("#wheelNote") == "⟳ 3/6" and page.locator("#wheelSvg .wheel-seg[data-i]").count() == 3, f"round: after three draws the counter is 3/6 and 3 slices are left ({page.inner_text('#wheelNote')})")
        if k == 5: check("Uusi kierros" in page.inner_text("#wheelNote") and page.locator("#wheelSvg .wheel-seg[data-i]").count() == 6, "round: when all six have answered a new round starts, with a notice and the full wheel")
    check(sorted(got[:6]) == sorted(NAMES6) and sorted(got[6:]) == sorted(NAMES6), f"round: every name once per round, twice in two rounds ({Counter(got)})")
    check(page.evaluate("localStorage.getItem('kiviruukki.wheel')") == ls0 and "Testinimi" not in page.evaluate("JSON.stringify({...localStorage})"), "round: nothing stored")
    page.click("#wheelSpin"); page.click("#wheelReset")
    check(page.inner_text("#wheelNote") == "⟳ 0/6", "round: Nollaa starts the round over")
    page.fill("#wheelNames", "\n".join(NAMES6[:4]))
    check(page.inner_text("#wheelNote") == "⟳ 0/4", "round: editing the list starts a new round")
    page.click("#langBtn"); check(page.get_attribute("#wheelRound", "aria-label") == "Round: everyone answers", "round: English label"); page.click("#langBtn")
    # questions: no repeat before all are used
    page.click("#wheelTabQ"); page.fill("#wheelQuestions", "\n".join(f"Kysymys numero {i}" for i in range(1, 6)))
    qs = []
    for k in range(5):
        page.click("#wheelSpin"); qs.append(page.inner_text("#wheelResult").split(".")[0]); page.wait_for_timeout(1500 if k == 4 else 0)
    check(sorted(qs) == ["1", "2", "3", "4", "5"], f"round: no question repeats before all five are used ({qs})")
    # name + question: names once per round, questions without repeat as well
    page.click("#wheelTabB"); page.fill("#wheelNames", "\n".join(NAMES6[:3]))
    pairs = []
    for k in range(3):
        page.click("#wheelSpin"); pairs.append((page.inner_text("#wheelResult .wr-name"), page.inner_text("#wheelResult .wr-q"))); page.wait_for_timeout(1500 if k == 2 else 0)
    check(len({a for a, _ in pairs}) == 3 and len({b for _, b in pairs}) == 3, f"round: name + question: three names and three different questions ({pairs})")
    check(not errs, "round: no page errors: " + "; ".join(errs))
    ctx.close()

    # (the roster controls, .wheel-roster (100.2), have their words as text on purpose: remembering names must be plain to read; checked in the Nimilista block)
    # (the team settings, #wheelTeamsPane, have the labelled fields and the order words the teacher approved as text, B 405; their names are checked in the teams block)
    # ---- symbol buttons: aria-label = title, little visible text, fi and en ---------------------------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page)
    page.click("#wheelTabB")                                     # shows both list panes
    for lang in ("fi", "en"):
        bad = page.evaluate("""() => [...document.querySelectorAll('#wheel button:not(.card-close):not(#wheelNums button):not(#wheelTeamsPane button):not(.wheel-roster button), #wheel .wheel-check:not(.wheel-roster .wheel-check), #wheel .wheel-row:not(#wheelTeamsPane .wheel-row)')].map(e => {
          const c = e.matches('label') ? e.querySelector('input') : e;
          const al = (c.getAttribute('aria-label') || '').trim(), ti = (e.getAttribute('title') || '').trim();
          const vis = [...e.querySelectorAll(':scope > span:not(.wheel-cnt), :scope > svg')].length;
          const txt = [...e.childNodes].filter(n => n.nodeType === 3).map(n => n.data.trim()).join('');
          return (al && ti && al === ti && !txt) ? null : (e.id || e.className) + ': ' + JSON.stringify([al, ti, txt]); }).filter(Boolean)""")
        check(bad == [], f"symbol buttons ({lang}): every control has an aria-label equal to its title and no text of its own ({bad})")
        page.click("#langBtn")
    ctx.close()
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page)
    page.click("#wheelSpin"); page.click("#wheelBig")
    check(page.is_visible("#wheelOk") and page.is_visible("#wheelNo"), "scoring: ✓ and ✗ are in the large view")
    page.click("#wheelOk"); check(page.inner_text("#wheelOkN") == "1", "scoring: ✓ works in the large view")
    ctx.close()
    # ---- formulas in questions (76.8) -------------------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); page.click("#wheelTabQ")
    old_list = "Mikä on nopeus?\nKuinka paljon maksaa 5 $ ja 6 €?\n3. Selitä kitka"
    page.fill("#wheelQuestions", old_list)
    check(page.is_visible("#wheelAddF"), "formulas: the Lisää kaava button is in the question pane")
    check(not page.is_visible("#wheelFormula"), "formulas: the formula panel is closed at first")
    page.click("#wheelAddF")
    check(page.is_visible("#wheelFormula") and page.get_attribute("#wheelAddF", "aria-expanded") == "true", "formulas: the button opens the panel (aria-expanded)")
    # Peruuta changes nothing
    page.keyboard.type("x^2")
    page.click("#wheelFCancel")
    check(page.input_value("#wheelQuestions") == old_list and not page.is_visible("#wheelFormula"), "formulas: Peruuta closes the panel and the list is unchanged")
    check(page.evaluate("document.activeElement.id") == "wheelAddF", "formulas: after Peruuta focus returns to the Lisää kaava button")
    page.click("#wheelAddF"); page.keyboard.type("v^2"); page.keyboard.press("Escape")
    check(page.input_value("#wheelQuestions") == old_list and not page.is_visible("#wheelFormula"), "formulas: Esc cancels too, the list is unchanged")
    page.click("#wheelAddF")
    check(page.evaluate("document.querySelector('#wheelFField textarea') === document.activeElement"), "formulas: the formula field has the keyboard focus")
    check(page.get_attribute("#wheelFField textarea", "aria-label") == "Kaavan syöttökenttä", "formulas: the formula field has an aria-label")
    # reopening starts from an empty field
    check(page.evaluate("document.querySelector('#wheelFField .mq-root-block').textContent.replace(/\\u200b/g,'').trim()") == "", "formulas: the field is empty after Peruuta")
    # build a formula with keys: fraction, power, sqrt, Greek
    page.click('#wheelFKeys button[title="Murtoluku"]'); page.keyboard.type("1"); page.keyboard.press("ArrowDown"); page.keyboard.type("2")
    page.keyboard.press("ArrowRight"); page.keyboard.type("mv"); page.click('#wheelFKeys button[title="Potenssi"]'); page.keyboard.type("2")
    page.click("#wheelFOk")
    v = page.input_value("#wheelQuestions")
    check("$\\frac{1}{2}mv^2$" in v and v.startswith(old_list), "formulas: Lisää writes $latex$ at the caret of the list (" + repr(v[-30:]) + ")")
    check(not page.is_visible("#wheelFormula") and page.evaluate("document.activeElement.id") == "wheelQuestions", "formulas: the panel closes and the list has the focus after Lisää")
    # insertion at the caret in the middle of a line, on a list with a stored selection
    page.fill("#wheelQuestions", "Laske ja\nseuraava")
    page.evaluate("(() => { const t = document.getElementById('wheelQuestions'); t.focus(); t.setSelectionRange(8, 8); })()")
    page.click("#wheelAddF"); page.keyboard.type("F=ma"); page.keyboard.press("Enter")
    check(page.input_value("#wheelQuestions") == "Laske ja$F=ma$\nseuraava", "formulas: Enter in the field inserts at the caret of the list")
    # rendering in the result: the formula is MathQuill, the other text stays
    page.fill("#wheelQuestions", "Laske $\\frac{1}{2}mv^2$ kun $m=2{,}0\\,\\text{kg}$")
    page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
    page.wait_for_selector("#wheelResult .wr-math .mq-root-block")
    res = page.evaluate("""() => { const r = document.getElementById('wheelResult');
      return {n: r.querySelectorAll('.wr-math').length, root: r.querySelectorAll('.wr-math .mq-root-block').length,
              txt: [...r.childNodes].filter(n => n.nodeType === 3).map(n => n.data).join('|'), labels: [...r.querySelectorAll('.wr-math')].map(x => x.getAttribute('aria-label')), frac: !!r.querySelector('.mq-fraction'), sup: !!r.querySelector('.mq-supsub')}; }""")
    check(res["n"] == 2 and res["root"] == 2 and res["frac"] and res["sup"] and res["txt"].startswith("1. Laske ") and "kun" in res["txt"], f"formulas: the result shows two rendered formulas and the plain text ({res['txt']!r})")
    check(page.evaluate("document.getElementById('wheelResult').textContent.includes('2,0')") and not page.evaluate("/2,0,\\s*kg/.test(document.getElementById('wheelResult').textContent.replace(/\\u200b/g, ''))"), "formulas: a thin space \\, in a unit is a space, not a comma")
    check(res["labels"][0] == "\\frac{1}{2}mv^2", "formulas: a rendered formula has its LaTeX as the accessible name (role=img)")
    check(page.evaluate("document.getElementById('wheelResult').scrollWidth <= document.getElementById('wheelResult').clientWidth + 1"), "formulas: the result does not overflow its box")
    # large view and Nimi + kysymys
    page.click("#wheelBig")
    check(page.evaluate("!!document.querySelector('#wheelResult .mq-fraction') && document.querySelector('#wheel').classList.contains('wheel-big')"), "formulas: the formula is rendered in the large view")
    page.keyboard.press("Escape")
    page.click("#wheelTabB"); page.fill("#wheelNames", "Testinimi Alfa"); page.fill("#wheelQuestions", "Mikä on $\\sqrt{2}$?")
    page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
    check(page.evaluate("!!document.querySelector('#wheelResult .wr-q .wr-math .mq-sqrt-prefix, #wheelResult .wr-q .wr-math .mq-sqrt-stem')"), "formulas: Nimi + kysymys renders the formula of the question")
    # safety: HTML and script never run
    page.click("#wheelTabQ")
    evil = ['<img src=x onerror="window.__pwn=1">', '$<img src=x onerror="window.__pwn=2">$', '$\\href{javascript:window.__pwn=3}{x}$', '<script>window.__pwn=4</script>', '$\\text{<b onmouseover=window.__pwn=5>}$']
    for k, e in enumerate(evil):
        page.fill("#wheelQuestions", e); page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
        page.wait_for_timeout(50)
        nel = page.evaluate("document.getElementById('wheelResult').querySelectorAll('img,script,b,a,iframe,[onerror],[onmouseover]').length")
        check(nel == 0 and page.evaluate("window.__pwn === undefined"), f"formulas: input {k + 1} ({e[:28]}…) makes no element and runs nothing")
    page.fill("#wheelQuestions", "$f'(x)$ ja $v'$"); page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
    check(page.evaluate("document.getElementById('wheelResult').textContent.includes('f\\u2032') && document.getElementById('wheelResult').textContent.includes('v\\u2032')"), "formulas: a prime (f', v') is kept, not dropped")
    page.fill("#wheelQuestions", "Hinta on 5 \\$ ja 6 \\$ ja $x$")
    page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
    check(page.evaluate("document.getElementById('wheelResult').textContent.replace(/\\s+/g, ' ').includes('Hinta on 5 $ ja 6 $ ja')"), "formulas: \\$ is a plain dollar sign")
    # an old list (no formula, one stray dollar sign) is unchanged
    page.fill("#wheelQuestions", old_list); page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
    check(page.evaluate("document.querySelectorAll('#wheelResult .wr-math').length") == 0 and "$" in page.evaluate("document.getElementById('wheelResult').textContent + (document.getElementById('wheelQuestions').value)"), "formulas: an old list with a single $ shows as plain text")
    # storage and network
    st = page.evaluate("JSON.stringify([localStorage, sessionStorage])")
    check("frac" not in st and "Laske" not in st and "mv^2" not in st, "formulas: no formula or question in storage")
    # (the timer card's own frame, a separate page, is not the wheel; the formula code makes no request in the page itself)
    check(not errs and not page.evaluate("performance.getEntriesByType('resource').filter(e => !/^(file|data|blob):/.test(e.name) && e.initiatorType !== 'iframe').map(e => e.name)"), f"formulas: no network request from the page, no page error ({errs[:2]})")
    ctx.close()
    # 360 px: the panel fits
    ctx, page, reqs, errs = open_page(br, width=360, height=780, touch=True)
    open_wheel(page); page.click("#wheelTabQ"); page.click("#wheelAddF")
    page.evaluate("document.getElementById('wheelFormula').scrollIntoView()")
    g = page.evaluate("""() => { const p = document.getElementById('wheelFormula').getBoundingClientRect(), w = document.documentElement;
      return {right: p.right, vw: innerWidth, over: w.scrollWidth - w.clientWidth, small: [...document.querySelectorAll('#wheelFormula button')].filter(b => b.getBoundingClientRect().height < 40 || b.getBoundingClientRect().width < 40).map(b => b.title)}; }""")
    check(g["right"] <= g["vw"] + 1 and g["over"] <= 1 and not g["small"], f"formulas: at 360 px the panel fits and every control is at least 40 px ({g})")
    if SHOTS:
        page.keyboard.type("\\frac{1}{2}mv^2"); page.screenshot(path=os.path.join(SHOTS, "onnenpyora-360-kaavasyotto.png"))
    ctx.close()
    # ---- old saved data (teacher's requirement: saved boards and settings load as before) -----------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    DBN, STOREN = 'kiviruukki-classroom', 'boards'
    OLD_NOTE = '<p>Hinta 5 $ ja 6 $ yhteensä</p><p>Maksu $5–$10 tai 3$ ja 4$</p><p><span class="math" contenteditable="false" data-latex="x^2+1">x</span> ja \\$ päällä</p>'
    page.evaluate("""([n, DBN, STOREN]) => { localStorage.setItem('kiviruukki.wheel', JSON.stringify({mode: 'numbers', max: 12, off: [3, 5], remove: true, sound: false}));
      return new Promise(res => { const r = indexedDB.open(DBN, 1); r.onupgradeneeded = () => r.result.createObjectStore(STOREN, {keyPath: 'id'});
        r.onsuccess = () => { const t = r.result.transaction(STOREN, 'readwrite'); t.objectStore(STOREN).put({id: 'bold1', name: 'Vanha taulu', html: n, strokes: [], created: 1}); t.oncomplete = () => res(); }; }); }""", [OLD_NOTE, DBN, STOREN])
    page.reload(); page.wait_for_selector("#wheel", state="attached"); page.wait_for_selector(".board-tab")
    page.click(".board-tab button:text('Vanha taulu')")
    page.wait_for_function("document.querySelector('#editor .math .mq-root-block')", timeout=10000)
    check(page.evaluate("document.getElementById('editor').querySelectorAll('p').length") == 3 and "Hinta 5 $ ja 6 $ yhteensä" in page.inner_text("#editor") and "Maksu $5–$10 tai 3$ ja 4$" in page.inner_text("#editor"),
          "old saved board: a saved board with dollar signs opens as it was")
    check(page.evaluate("document.querySelector('#editor .math').dataset.latex") == "x^2+1", "old saved board: an existing equation (data-latex) is still there")
    open_wheel(page)
    st = page.evaluate("({mode: window.kiviruukkiWheel && document.getElementById('wheelTabNums').getAttribute('aria-pressed'), max: document.getElementById('wheelMax').value, off: [...document.querySelectorAll('#wheelNums button[aria-pressed=false]')].map(b => b.textContent), remove: document.getElementById('wheelRemove').checked, snd: document.getElementById('wheelSound').dataset.on})")
    check(st["mode"] == "true" and st["max"] == "12" and st["off"] == ["3", "5"] and st["remove"] is True and st["snd"] == "false", f"old saved settings (mode, max, off numbers, remove, sound) load unchanged ({st})")
    # the saved settings are written back in the same shape (no new field)
    page.click("#wheelTabQ")
    keys = page.evaluate("Object.keys(JSON.parse(localStorage.getItem('kiviruukki.wheel')))")
    check(sorted(keys) == ["max", "mode", "off", "remove", "sound"], f"the wheel settings keep their shape (no new stored field: {keys})")
    # old question texts with dollar signs show as plain text, formulas only with the TeX rule
    for q, expect_math in (("Hinta on 5 $ ja 6 $ yhteensä", 0), ("Maksu $5–$10 tai 3$ ja 4$", 0), ("Se maksaa 5$ ja $ 6", 0), ("Tuplana $$ ei kaava", 0), ("Laske $x^2$ nyt", 1), ("$a$ ja $b$", 2)):
        page.fill("#wheelQuestions", q); page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled", timeout=15000)
        n = page.evaluate("document.querySelectorAll('#wheelResult .wr-math').length")
        plain = page.evaluate("document.getElementById('wheelResult').textContent.replace(/^1\\.\\s*/, '')")
        check(n == expect_math and (expect_math or plain.strip() == q), f"old text with dollar signs {q!r}: {n} formula(s), text {'unchanged' if not expect_math else 'with formulas'}")
    ctx.close()
    # ---- Tiimit + kysymys (76.10) -----------------------------------------
    ctx, page, reqs, errs = open_page(br, width=1280, height=1000, reduced=True)
    open_wheel(page); page.click("#wheelTabT")
    chip = lambda: page.inner_text("#wheelTeamBar").replace("\n", " ")
    board = lambda: page.inner_text("#wheelBoard").replace("\n", " ")
    def draw(mark=None):
        page.click("#wheelSpin"); page.wait_for_function("!document.getElementById('wheelSpin').disabled || document.querySelector('.wheel-end')", timeout=15000)
        if mark: page.click("#wheelOk" if mark == "ok" else "#wheelNo")
    check(page.get_attribute("#wheelTabT", "aria-pressed") == "true" and page.is_visible("#wheelTeamsPane") and page.is_visible("#wheelQPane"), "teams: the tab shows the team settings and the question list")
    check(page.input_value("#wheelTeamN") == "4" and page.input_value("#wheelTeamRounds") == "10" and page.get_attribute("#wheelOrdCyc", "aria-pressed") == "true", "teams: defaults 4 teams, 10 rounds, Kiertävä")
    check(chip() == "Vuorossa: Tiimi 1 Kierros 1/10", f"teams: before the first draw the chip names the first team and the round ({chip()!r})")
    page.fill("#wheelQuestions", "Kysymys A\nKysymys B\nKysymys C\nKysymys D")
    page.fill("#wheelTeamN", "3"); page.dispatch_event("#wheelTeamN", "change"); page.fill("#wheelTeamRounds", "2"); page.dispatch_event("#wheelTeamRounds", "change")
    page.fill('#wheelTeamNames input[data-i="0"]', "Testinimi Alfa"); page.fill('#wheelTeamNames input[data-i="1"]', "Testinimi Beeta")
    check(page.locator("#wheelBoard .wheel-brow").count() == 3 and "Testinimi Alfa" in board() and "Tiimi 3" in board(), f"teams: three scoreboard rows, own names and defaults ({board()!r})")
    seq = []
    for k, m in enumerate(["ok", "ok", "no", "no", "ok", "ok"]):
        draw(m)
        seq.append(chip() if k < 5 else page.inner_text("#wheelTeamBar").replace("\n", " "))
        if k == 0:
            check(page.is_disabled("#wheelTeamN") and page.is_disabled("#wheelTeamRounds") and page.is_disabled("#wheelOrdRnd"), "teams: number, rounds and order are locked after the first draw")
            check(not page.is_disabled('#wheelTeamNames input[data-i="0"]'), "teams: a team name can still be edited")
            check(board().replace(" ", "").startswith("TestinimiAlfa1"), f"teams: ✓ gives the team on turn one point ({board()!r})")
    check(seq[:5] == ["Vuorossa: Testinimi Alfa Kierros 1/2", "Vuorossa: Testinimi Beeta Kierros 1/2", "Vuorossa: Tiimi 3 Kierros 1/2", "Vuorossa: Testinimi Alfa Kierros 2/2", "Vuorossa: Testinimi Beeta Kierros 2/2"] and seq[5] == "Kierros 2/2",
          f"teams: fixed order, three teams, two rounds, the chip and round follow ({seq})")
    b = board().replace(" ", "")
    check("TestinimiAlfa1" in b and "TestinimiBeeta2" in b and "Tiimi31" in b and "Voittaja:TestinimiBeeta(2p)" in b, f"teams: points Alfa 1, Beeta 2, Tiimi 3 one and the winner ({board()!r})")
    check(page.is_disabled("#wheelSpin") and page.is_visible(".wheel-end button"), "teams: the game is over: Pyöräytä locked, Aloita alusta shown")
    page.click("#wheelOk")   # take the last mark back: the winner goes away and the game is open again
    check(not page.is_visible(".wheel-end") and not page.is_disabled("#wheelSpin"), "teams: taking the last mark back reopens the last turn")
    page.click("#wheelOk")
    page.click(".wheel-end button")
    check(chip() == "Vuorossa: Testinimi Alfa Kierros 1/2" and all(x == "0" for x in page.eval_on_selector_all(".wheel-bpts", "e => e.map(x => x.textContent)")), f"teams: Aloita alusta zeroes rounds and points ({chip()!r})")
    check(not page.is_disabled("#wheelTeamN") and page.input_value("#wheelTeamN") == "3" and page.input_value('#wheelTeamNames input[data-i="0"]') == "Testinimi Alfa", "teams: after Aloita alusta the settings are open and kept")
    # tie, mark change and take-back
    draw("ok"); check(page.inner_text("#wheelOkN") == "1", "teams: ✓ counted")
    page.click("#wheelNo"); check("1" not in board().replace("Testinimi Alfa", "").replace("Testinimi Beeta", "").replace("Tiimi 3", "") , f"teams: ✗ after ✓ changes the mark and the point goes ({board()!r})")
    page.click("#wheelNo"); draw("ok")
    for _ in range(3): draw("ok" if _ % 2 else "no")
    draw("no")
    tie = page.inner_text(".wheel-end span") if page.is_visible(".wheel-end") else ""
    check(tie.startswith("Tasapeli:") or tie.startswith("Voittaja:"), f"teams: the end line is a winner or a tie ({tie!r})")
    # a tie for sure: 2 teams, 1 round, one ✓ each
    page.click("#wheelReset"); page.click("#wheelOrdCyc")
    page.fill("#wheelTeamN", "2"); page.dispatch_event("#wheelTeamN", "change"); page.fill("#wheelTeamRounds", "1"); page.dispatch_event("#wheelTeamRounds", "change")
    draw("ok"); draw("ok")
    check(page.inner_text(".wheel-end span").startswith("Tasapeli: Testinimi Alfa, Testinimi Beeta (1 p)"), f"teams: a tie is named as a tie ({page.inner_text('.wheel-end span')!r})")
    # questions start again: 2 questions, 6 draws
    page.fill("#wheelQuestions", "Eka\nToka"); page.click("#wheelReset")
    page.fill("#wheelTeamN", "3"); page.dispatch_event("#wheelTeamN", "change"); page.fill("#wheelTeamRounds", "2"); page.dispatch_event("#wheelTeamRounds", "change")
    n = 0
    for k in range(6):
        if page.is_disabled("#wheelSpin"): break
        draw("ok"); n += 1
    check(n == 6 and page.is_visible(".wheel-end"), f"teams: with two questions six draws work (the list starts again) ({n})")
    # random order: every team once in every round
    page.click("#wheelReset"); page.click("#wheelOrdRnd")
    page.fill("#wheelTeamN", "4"); page.dispatch_event("#wheelTeamN", "change"); page.fill("#wheelTeamRounds", "3"); page.dispatch_event("#wheelTeamRounds", "change")
    rounds = {}
    for k in range(12):
        draw("ok" if k % 3 else None)
        c = chip(); m = __import__("re").search(r"Vuorossa: (.+?) Kierros (\d+)/3", c)
        if m: rounds.setdefault(m.group(2), []).append(m.group(1))
        elif k == 11: rounds.setdefault("3", []).append(page.eval_on_selector(".wheel-bname:has(+ .wheel-bbar)", "e => e.textContent") and "")
    ok = all(sorted(v)[:3] == sorted(set(v))[:3] for v in rounds.values()) and all(len(set(rounds[r])) == len(rounds[r]) for r in ("1", "2"))
    check(ok and len(rounds["1"]) == 4 and len(rounds["2"]) == 4, f"teams: random order: in rounds 1 and 2 every team answers exactly once ({rounds})")
    # nothing stored, nothing sent
    st = page.evaluate("JSON.stringify([localStorage, sessionStorage])")
    check("Testinimi" not in st and "Eka" not in st, "teams: no team name or question in storage")
    keys = page.evaluate("Object.keys(JSON.parse(localStorage.getItem('kiviruukki.wheel') || '{}'))")
    check(sorted(keys) == ["max", "mode", "off", "remove", "sound"], f"teams: the stored wheel settings keep their shape ({keys})")
    check(not errs and not page.evaluate("performance.getEntriesByType('resource').filter(e => !/^(file|data|blob):/.test(e.name) && e.initiatorType !== 'iframe').map(e => e.name)"), f"teams: no network request from the page, no page error ({errs[:2]})")
    # a reload: nothing of the game is left (mode may be remembered, the teams are not)
    page.reload(); page.wait_for_selector("#wheel", state="attached"); open_wheel(page)
    check(page.input_value("#wheelTeamN") == "4" and page.get_attribute("#wheelTabT", "aria-pressed") != "x", "teams: a reload starts clean (default settings)")
    ctx.close()
    # large view and English
    ctx, page, reqs, errs = open_page(br, width=1280, height=720, reduced=True)
    open_wheel(page); page.click("#wheelTabT"); page.fill("#wheelQuestions", "Eka\nToka\nKolmas")
    page.click("#wheelSpin"); page.click("#wheelOk"); page.click("#wheelBig")
    g = page.evaluate("""() => { const r = e => document.querySelector(e).getBoundingClientRect(); const b = r('#wheelBoard'), c = r('#wheelTeamBar'), w = r('#wheel');
      return {board: b.height > 0 && b.bottom <= w.bottom + 1 && b.right <= w.right + 1, bar: c.height > 0 && c.top >= w.top - 1}; }""")
    check(g["board"] and g["bar"] and page.is_visible("#wheelBoard") and page.is_visible("#wheelTeamBar"), f"teams: the large view shows the chip and the scoreboard inside the screen ({g})")
    page.keyboard.press("Escape")
    page.dispatch_event("#langBtn", "click")   # the open wheel card can cover the button at CI's layout
    check(page.inner_text("#wheelTeamBar").replace("\n", " ").startswith("Turn: ") and "Round 1/10" in page.inner_text("#wheelTeamBar") and page.get_attribute("#wheelTabT", "aria-label") == "Teams + question", f"teams: English texts ({page.inner_text('#wheelTeamBar')!r})")
    ctx.close()
    # 360 px
    ctx, page, reqs, errs = open_page(br, width=360, height=780, touch=True, reduced=True)
    open_wheel(page); page.click("#wheelTabT"); page.fill("#wheelQuestions", "Eka\nToka")
    page.click("#wheelSpin"); page.click("#wheelOk")
    g = page.evaluate("""() => { const w = document.documentElement; const small = [...document.querySelectorAll('#wheelTeamsPane button, #wheelTeamsPane input, #wheelTabT, #wheelSpin, #wheelOk, #wheelNo, .wheel-end button')].filter(b => b.offsetParent && (b.getBoundingClientRect().height < 40 || b.getBoundingClientRect().width < 40)).map(b => b.id || b.title);
      const wb = document.querySelector('.wheel-body'); return {over: w.scrollWidth - w.clientWidth, inner: wb.scrollWidth - wb.clientWidth, small}; }""")
    check(g["over"] <= 1 and g["inner"] <= 1 and not g["small"], f"teams: at 360 px nothing sticks out and every control is at least 40 px ({g})")
    if SHOTS:
        page.screenshot(path=os.path.join(SHOTS, "onnenpyora-360-tiimit.png"))
    ctx.close()
    # ---- text colour palette (teacher 2026-12-13): Studeo's violet and brown added at the end, existing colours and order kept ----
    ctx, page, reqs, errs = open_page(br, width=360, height=780, touch=True)
    sw = page.evaluate("""() => [...document.querySelectorAll('#fmtBar .fmt-swatch')].map(b => {
      const r = b.getBoundingClientRect();
      return {c: b.dataset.color, t: b.title, a: b.getAttribute('aria-label'), r: r.right, l: r.left};})""")
    check([x["c"] for x in sw] == ["#012169", "#f35f9f", "#e11d48", "#16a34a", "#2563eb", "#f59e0b", "#111111", "#a030e0", "#b34a00"],
          f"palette: the old seven colours in their order, then violet and brown ({[x['c'] for x in sw]})")
    check([x["t"] for x in sw][-2:] == ["Liila", "Ruskea"] and all(x["t"] == x["a"] and x["t"] for x in sw),
          "palette: every colour button has an aria-label equal to its title")

    def _lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4 for v in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    for x in sw[-2:]:
        check(1.05 / (_lum(x["c"]) + .05) >= 4.5, f"palette: {x['t']} {x['c']} has contrast >= 4.5:1 on white")
    check(page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "palette: nothing sticks out at 360 px")
    ctx.close()
    # screenshots (names, with a tally) at 360 and 1280 px
    if SHOTS:
        for (w, h) in ((1280, 720), (360, 780)):
            ctx, page, reqs, errs = open_page(br, width=w, height=h, reduced=True, touch=(w < 500))
            open_wheel(page); page.click("#wheelTabNames")
            page.fill("#wheelNames", "\n".join(["Testinimi Alfa", "Testinimi Beeta", "Testinimi Gamma", "Testinimi Delta", "Testinimi Epsilon"]))
            for k in range(6):
                page.click("#wheelSpin"); page.click("#wheelOk" if k % 3 else "#wheelNo")
            page.evaluate("document.querySelector('.wheel-body').scrollTop = 0")
            page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-pisteet.png"))
            page.click("#wheelBig"); page.wait_for_timeout(200)
            page.screenshot(path=os.path.join(SHOTS, f"onnenpyora-{w}-pisteet-isona.png"))
            ctx.close()

    # ---- Peruuta / Tee uudelleen: one history per board (work queue 76.9) ----------------------------------------------
    INK = "(() => { const c = document.getElementById('drawCanvas'); const d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return n; })()"
    ST = lambda page: page.evaluate("document.getElementById('editor').innerText.replace(/\\s+/g, ' ').trim()")
    UNDO_OFF = lambda page: page.is_disabled("#undoBtn")
    REDO_OFF = lambda page: page.is_disabled("#redoBtn")

    def board_page(width=1280, height=720, touch=False):
        ctx, page, reqs, errs = open_page(br, width=width, height=height, reduced=True, touch=touch)
        page.wait_for_selector(".board-tab.on")
        return ctx, page, reqs, errs

    def stroke(page, y, x0=200, x1=500):
        box = page.locator("#drawCanvas").bounding_box()
        page.mouse.move(box["x"] + x0, box["y"] + y); page.mouse.down()
        page.mouse.move(box["x"] + (x0 + x1) / 2, box["y"] + y + 20, steps=4); page.mouse.move(box["x"] + x1, box["y"] + y, steps=4)
        page.mouse.up()

    def type_step(page, txt):
        page.click("#editor"); page.keyboard.press("End"); page.keyboard.type(txt); page.wait_for_timeout(450)

    ctx, page, reqs, errs = board_page()
    check(UNDO_OFF(page) and REDO_OFF(page), "undo: both buttons are disabled on a new board")
    check(page.get_attribute("#undoBtn", "aria-label") == "Peruuta viimeisin muutos" and page.get_attribute("#redoBtn", "aria-label") == "Tee uudelleen peruttu muutos"
          and page.inner_text("#undoBtn") == "Peruuta" and page.inner_text("#redoBtn") == "Tee uudelleen",
          "undo: buttons are named Peruuta and Tee uudelleen, with aria-labels that contain the visible name")
    page.click("#penBtn")
    ink = [0]
    for k, y in enumerate((90, 160, 230)):
        stroke(page, y); ink.append(page.evaluate(INK))
    check(ink[0] < ink[1] < ink[2] < ink[3] and not UNDO_OFF(page) and REDO_OFF(page), f"undo: three pen strokes draw ink {ink}, Peruuta is enabled, Tee uudelleen is not")
    page.click("#undoBtn"); a = page.evaluate(INK)
    page.click("#undoBtn"); b = page.evaluate(INK)
    check((a, b) == (ink[2], ink[1]), f"undo: two clicks on Peruuta remove the last two strokes one at a time ({a}, {b})")
    check(not REDO_OFF(page), "undo: Tee uudelleen is enabled after Peruuta")
    page.click("#redoBtn"); check(page.evaluate(INK) == ink[2], "undo: Tee uudelleen brings the stroke back")
    stroke(page, 300); new = page.evaluate(INK)
    check(REDO_OFF(page) and new > ink[2], "undo: a new stroke ends the redo line")
    page.keyboard.press("Control+z"); check(page.evaluate(INK) == ink[2], "undo: Ctrl+Z in pen mode removes the last stroke")
    page.keyboard.press("Control+Shift+z"); check(page.evaluate(INK) == new, "undo: Ctrl+Shift+Z redoes it")
    page.keyboard.press("Control+z"); page.keyboard.press("Control+y"); check(page.evaluate(INK) == new, "undo: Ctrl+Y redoes it")
    # shapes and the eraser are steps too
    page.click('#penBar [data-tool="rect"]'); stroke(page, 370, 100, 300); withrect = page.evaluate(INK)
    page.click("#undoBtn"); check(page.evaluate(INK) < withrect, "undo: a drawn shape is one step")
    page.click("#redoBtn")
    page.click("#eraserBtn"); stroke(page, 300); erased = page.evaluate(INK)
    check(erased < withrect, "undo: the eraser removed something")
    page.click("#undoBtn"); check(page.evaluate(INK) == withrect, "undo: Peruuta brings back what the eraser removed")
    reqs = [u for u in reqs if "fonts.g" not in u]   # the page's own web-font link, there before this change
    check(not errs and not reqs, f"undo: no script error and no network request ({errs}, {reqs})")
    # everything undone
    while not UNDO_OFF(page): page.click("#undoBtn")
    check(page.evaluate(INK) == 0, "undo: all the way back the board is empty and Peruuta is disabled")
    ctx.close()

    # text, mixed with a drawing; Tyhjennä and Ctrl+A clearing are one step each
    ctx, page, reqs, errs = board_page()
    type_step(page, "Alfa"); type_step(page, " Beeta"); type_step(page, " Gamma")
    page.keyboard.press("Control+z"); check(ST(page) == "Alfa Beeta", f"undo: Ctrl+Z in the text undoes the last typed piece ({ST(page)!r})")
    page.click("#undoBtn"); check(ST(page) == "Alfa", "undo: Peruuta undoes the next piece")
    page.keyboard.press("Control+y"); check(ST(page) == "Alfa Beeta", "undo: Ctrl+Y redoes text")
    page.click("#penBtn"); stroke(page, 300); page.click("#penDoneBtn"); inked = page.evaluate(INK)
    page.click("#clearText"); page.click("#uiOk"); page.wait_for_timeout(100)
    check(ST(page) == "" and page.evaluate(INK) == 0, "undo: Tyhjennä clears text and drawing")
    page.click("#undoBtn")
    check(ST(page) == "Alfa Beeta" and page.evaluate(INK) == inked, "undo: one Peruuta brings back both the text and the drawing after Tyhjennä")
    page.click("#editor"); page.keyboard.press("Control+a"); page.keyboard.press("Delete"); page.wait_for_timeout(100)
    check(ST(page) == "" and page.evaluate(INK) == 0, "undo: Ctrl+A and Delete clear the board")
    page.keyboard.press("Control+z")
    check(ST(page) == "Alfa Beeta" and page.evaluate(INK) == inked, "undo: Ctrl+Z brings back everything after Ctrl+A Delete")
    # a bold word and an equation are steps; the equation comes back as an equation
    page.evaluate("""() => { const e = document.getElementById('editor'); e.focus(); const r = document.createRange(); r.selectNodeContents(e); getSelection().removeAllRanges(); getSelection().addRange(r); }""")
    page.click('#fmtBar [data-cmd="bold"]'); page.wait_for_timeout(450)
    check(page.evaluate("!!document.querySelector('#editor b, #editor strong')"), "undo: bold applied")
    page.click("#undoBtn"); check(not page.evaluate("!!document.querySelector('#editor b, #editor strong')"), "undo: Peruuta takes the bold back")
    page.click("#editor"); page.keyboard.press("End"); page.keyboard.press("Control+e"); page.wait_for_timeout(200)
    page.keyboard.type("x^2"); page.keyboard.press("Control+e"); page.wait_for_timeout(450)
    check(page.evaluate("document.querySelectorAll('#editor .math').length") == 1, "undo: an equation was added")
    page.click("#undoBtn"); check(page.evaluate("document.querySelectorAll('#editor .math').length") == 0, "undo: Peruuta removes the equation")
    page.click("#redoBtn"); check(page.evaluate("document.querySelectorAll('#editor .math').length") == 1 and page.evaluate("document.querySelector('#editor .math').dataset.latex") == "x^2",
                                  "undo: Tee uudelleen brings it back with its LaTeX")
    ctx.close()

    # at most 50 steps
    ctx, page, reqs, errs = board_page()
    for k in range(60):
        page.evaluate("(k) => { const e = document.getElementById('editor'); e.append(document.createTextNode('x' + k + ' ')); e.dispatchEvent(new Event('input', {bubbles: true})); }", k)
        page.wait_for_timeout(330)
    n = 0
    while not UNDO_OFF(page) and n < 80:
        page.click("#undoBtn"); n += 1
    check(n == 50, f"undo: the history holds exactly 50 steps ({n})")
    ctx.close()

    # boards: each board has its own history; the one you left keeps it
    ctx, page, reqs, errs = board_page()
    type_step(page, "Yksi"); type_step(page, " kaksi")
    page.click(".board-add"); page.fill("#uiInput", "Taulu 2"); page.click("#uiOk"); page.wait_for_timeout(400)
    check(UNDO_OFF(page) and ST(page) == "", "undo (boards): a new board starts with nothing to undo")
    type_step(page, "Toinen"); type_step(page, " taulu")
    page.click(".board-tab:first-child > button"); page.wait_for_timeout(400)
    check(ST(page) == "Yksi kaksi" and not UNDO_OFF(page), "undo (boards): back on the first board its own history is still there")
    page.click("#undoBtn"); check(ST(page) == "Yksi", "undo (boards): Peruuta on Taulu 1 touches only Taulu 1")
    page.click(".board-tab:nth-child(2) > button"); page.wait_for_timeout(400)
    check(ST(page) == "Toinen taulu", "undo (boards): Taulu 2 was not changed by it")
    page.click("#undoBtn"); check(ST(page) == "Toinen", "undo (boards): Peruuta on Taulu 2 undoes its own last step")
    page.click(".board-tab:first-child > button"); page.wait_for_timeout(400)
    check(ST(page) == "Yksi" and not REDO_OFF(page), "undo (boards): Taulu 1 keeps its redo step")
    page.click("#redoBtn"); check(ST(page) == "Yksi kaksi", "undo (boards): Tee uudelleen restores Taulu 1's text")
    # Tallenna / Avaa: the file has the old format, holds the undone state, no history; an old file opens; nothing else is stored
    page.click("#undoBtn"); page.wait_for_timeout(100)
    with page.expect_download() as dl:
        page.locator(".board-io").nth(0).click()
    import json as _json
    data = _json.loads(pathlib.Path(dl.value.path()).read_text(encoding="utf-8"))
    check(set(data) == {"app", "version", "exported", "boards"} and data["version"] == 1 and all(set(b) == {"id", "name", "html", "strokes", "created", "updated"} for b in data["boards"]),
          "undo (save): the board file keeps its format (no history in it)")
    first = next(b for b in data["boards"] if "Yksi" in b["html"])
    check("kaksi" not in first["html"], "undo (save): the file holds the undone state of Taulu 1")
    store = page.evaluate("JSON.stringify([Object.entries(localStorage), Object.entries(sessionStorage)])")
    check("Yksi" not in store and "hist" not in store.lower(), "undo: no board text or history in localStorage or sessionStorage")
    old = {"app": "kiviruukki-classroom", "version": 1, "exported": "2026-12-01T00:00:00Z",
           "boards": [{"id": "vanha1", "name": "Vanha taulu", "html": "<div>Vanha teksti</div>", "strokes": [{"c": "#012169", "w": 6, "p": [[20, 20], [120, 60], [220, 20]]}], "created": 1, "updated": 1}]}
    pathlib.Path("/tmp/_vanha_taulu.json").write_text(_json.dumps(old), encoding="utf-8")
    page.set_input_files("input[type=file][accept*=json]", "/tmp/_vanha_taulu.json"); page.wait_for_selector("#uiOk"); page.click("#uiOk"); page.wait_for_timeout(500)
    check(ST(page) == "Vanha teksti" and page.evaluate(INK) > 0 and UNDO_OFF(page), "undo (open): an old board file opens with its text and drawing and nothing to undo")
    stroke_ok = True
    page.click("#penBtn"); stroke(page, 200); inked2 = page.evaluate(INK); page.click("#undoBtn")
    check(page.evaluate(INK) < inked2 and ST(page) == "Vanha teksti", "undo (open): a stroke on an opened board can be undone")
    ctx.close()

    # a phone: 360 px, touch; the buttons fit the screen, no sideways scrolling, and a tap works
    ctx, page, reqs, errs = board_page(360, 740, touch=True)
    box = page.locator("#undoBtn").bounding_box(); box2 = page.locator("#redoBtn").bounding_box()
    check(box and box2 and box["x"] >= 0 and box2["x"] + box2["width"] <= 360 and box["height"] >= 40 and box2["height"] >= 40,
          f"undo (360 px): both buttons are inside the screen ({box}, {box2})")
    check(page.evaluate("document.documentElement.scrollWidth <= window.innerWidth"), "undo (360 px): no sideways scrolling")
    page.click("#penBtn")
    # in pen mode on a phone the text bar and the pen bar take most of the screen: the drawing area must still be at least 100 px high and
    # lie inside the screen, and the strokes are drawn inside it (a stroke below its bottom edge draws nothing)
    cb = page.locator("#drawCanvas").bounding_box(); area = page.evaluate("(() => { const r = document.getElementById('noteBody').getBoundingClientRect(); return Math.min(r.bottom, innerHeight) - Math.max(r.top, 0); })()")
    check(area >= 100, f"undo (360 px): the drawing area in pen mode is at least 100 px high ({area:.0f} px)")
    y1, y2 = 30, min(area - 30, 90)
    stroke(page, y1, 40, 300); i1 = page.evaluate(INK); stroke(page, y2, 40, 300)
    check(page.evaluate(INK) > i1, "undo (360 px): the second stroke was drawn inside the drawing area")
    page.tap("#undoBtn"); check(page.evaluate(INK) == i1, "undo (touch, 360 px): a tap on Peruuta removes the last stroke")
    page.tap("#redoBtn"); check(page.evaluate(INK) > i1, "undo (touch, 360 px): a tap on Tee uudelleen brings it back")
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True); page.screenshot(path=os.path.join(SHOTS, "peruuta-360-jalkeen.png"))
    ctx.close()

    # English
    ctx, page, reqs, errs = board_page()
    page.click("#langBtn")
    check(page.inner_text("#undoBtn") == "Undo" and page.inner_text("#redoBtn") == "Redo" and page.get_attribute("#undoBtn", "aria-label") == "Undo the last change"
          and page.get_attribute("#redoBtn", "title") == "Redo the undone change (Ctrl+Y)", "undo (en): the buttons and their labels are in English")
    ctx.close()

    # ---- pen colours = text colours (work queue 76.11, B 423) ------------------------------------------------------------
    ctx, page, reqs, errs = board_page()
    txt = page.evaluate("[...document.querySelectorAll('#fmtBar .fmt-swatch')].map(b => [b.dataset.color, b.title, b.getAttribute('aria-label')])")
    pen = page.evaluate("[...document.querySelectorAll('#penBar .swatch')].map(b => [b.dataset.color, b.title, b.getAttribute('aria-label')])")
    check(txt == pen and len(pen) == 9 and ["#a030e0", "Liila", "Liila"] in pen and ["#b34a00", "Ruskea", "Ruskea"] in pen,
          f"pen colours: the pen has exactly the text colours, Liila and Ruskea included ({pen})")
    page.click("#penBtn")
    for hexc in ("#a030e0", "#b34a00", "#111111"):
        page.click(f'#penBar .swatch[data-color="{hexc}"]'); n0 = page.evaluate(INK)
        stroke(page, 90 + 70 * ["#a030e0", "#b34a00", "#111111"].index(hexc))
        check(page.evaluate(INK) > n0 and page.evaluate("document.querySelector('#penBar .swatch.on').dataset.color") == hexc, f"pen colours: {hexc} can be chosen and draws")
    px = page.evaluate("""() => { const c = document.getElementById('drawCanvas'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data, seen = new Set();
      for (let i = 0; i < d.length; i += 4) if (d[i + 3] === 255) seen.add('#' + [d[i], d[i + 1], d[i + 2]].map(v => v.toString(16).padStart(2, '0')).join('')); return [...seen]; }""")
    check({"#a030e0", "#b34a00", "#111111"} <= set(px), f"pen colours: the three new colours are on the canvas ({px[:6]})")
    page.click("#undoBtn"); page.click("#undoBtn"); page.click("#undoBtn")
    check(page.evaluate(INK) == 0, "pen colours: strokes in the new colours are undone like any other")
    ctx.close()

    # ---- drawing mode: one pen bar (work queue 76.12, B 428) -------------------------------------------------------------
    VIS = "(sel) => [...document.querySelectorAll(sel)].filter(e => { const r = e.getBoundingClientRect(); const cs = getComputedStyle(e); return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden'; })"
    for (w, h, touch) in ((1280, 720, False), (390, 780, True), (360, 740, True)):
        ctx, page, reqs, errs = board_page(w, h, touch=touch)
        type_step(page, "Teksti")
        page.click("#penBtn"); stroke(page, 30, 40, 250); stroke(page, 60, 40, 250)
        vis = lambda sel: page.evaluate(f"({VIS})({sel!r}).map(e => (e.id || e.className) + ':' + e.textContent.trim())")
        check(vis("#fmtBar, #addMathBtn, #toolbarBtn, #addImageBtn, #penBtn, #textSmaller, #textLarger, #clearText") == [], f"drawing mode ({w}): the text bar is hidden ({vis('#fmtBar, #penBtn, #clearText')})")
        kyna = [t for t in vis("button") if "Kynä" in t]
        tyh = [t for t in vis("button") if t.split(":", 1)[1].startswith("Tyhjennä")]
        check(len(kyna) == 1 and len(tyh) == 1, f"drawing mode ({w}): one Kynä and one Tyhjennä button are visible ({kyna}, {tyh})")
        inbar = page.evaluate(f"({VIS})('#penBar #undoBtn, #penBar #redoBtn, #penBar #eraserBtn, #penBar #penDoneBtn, #penBar .swatch, #penBar .size, #penBar .tool').length")
        check(inbar == 5 + 9 + 3 + 4 and page.evaluate("!!document.querySelector('#penBar #undoGrp')"), f"drawing mode ({w}): the pen bar holds the tools, 9 colours, 3 sizes, Pyyhekumi, Peruuta, Tee uudelleen and Valmis ({inbar})")
        area = page.evaluate("(() => { const r = document.getElementById('noteBody').getBoundingClientRect(); return Math.min(r.bottom, innerHeight) - Math.max(r.top, 0); })()")
        check(area >= (400 if w == 1280 else 250 if w == 390 else 200), f"drawing mode ({w}): the drawing area is large ({area:.0f} px)")
        ink2 = page.evaluate(INK)
        page.click("#undoBtn"); check(page.evaluate(INK) < ink2 and not page.is_disabled("#redoBtn"), f"drawing mode ({w}): Peruuta in the pen bar removes the last stroke")
        page.click("#redoBtn"); check(page.evaluate(INK) == ink2, f"drawing mode ({w}): Tee uudelleen in the pen bar brings it back")
        page.click("#penDoneBtn")
        back = page.evaluate("!!document.querySelector('.widget-tools #undoGrp') && !document.querySelector('#penBar #undoGrp')")
        check(back and len(vis("#fmtBar, #penBtn, #clearText, #undoBtn, #redoBtn")) == 5 and vis("#penBar") == [], f"drawing mode ({w}): Valmis brings the text bar back with Peruuta and Tee uudelleen")
        page.click("#undoBtn"); check(page.evaluate(INK) < ink2, f"drawing mode ({w}): the history survived leaving the drawing mode")
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True)
        ctx.close()

    # ---- work queue 94 (B 446): last board, folded toolbar rows, LaTeX beside the formula --------------------
    for w in (1280, 390):
        ctx, page, reqs, errs = open_page(br, width=w, height=720 if w == 1280 else 800, reduced=True)
        page.wait_for_selector(".board-tab")
        page.click("#editor"); page.keyboard.type("Ensimmäinen"); page.wait_for_timeout(500)
        page.click(".board-add"); page.fill("#uiInput", "Toinen"); page.click("#uiOk"); page.wait_for_timeout(300)
        page.click("#editor"); page.keyboard.type("Sisältö B"); page.wait_for_timeout(600)
        page.reload(); page.wait_for_selector(".board-tab"); page.wait_for_timeout(500)
        check("Sisältö B" in page.inner_text("#editor") and page.locator(".board-tab.on button").first.inner_text() == "Toinen",
              f"94 ({w}): a reload opens the board that was open last")
        page.click(".board-tab button:text('Taulu 1')"); page.wait_for_timeout(300)
        page.reload(); page.wait_for_selector(".board-tab"); page.wait_for_timeout(500)
        check("Ensimmäinen" in page.inner_text("#editor"), f"94 ({w}): the last board is the one switched to")
        page.evaluate("localStorage.setItem('kiviruukki.board', 'poistettu')"); page.reload(); page.wait_for_selector(".board-tab")
        check(page.locator(".board-tab.on").count() == 1, f"94 ({w}): an unknown remembered board falls back to a board that opens")
        # folded by default; remembered
        page.click("#toolbarBtn")
        check(not page.evaluate("document.getElementById('mathToolbar').classList.contains('more')"), f"94 ({w}): Lisää merkkejä is folded by default")
        page.click("#addMathBtn"); page.wait_for_selector(".math-editor")
        vis = lambda sel: page.evaluate(f"[...document.querySelectorAll({sel!r})].filter(e => e.offsetParent !== null).length")
        check(vis(".tb-extra button") == 0 and vis(".tb-eq button:not(.tb-label)") == 0 and vis(".tb-eq .tb-label") == 1,
              f"94 ({w}): the extra symbols and the KAAVA buttons are folded, only their label shows")
        page.click(".tb-eq .tb-label"); check(vis(".tb-eq button:not(.tb-label)") > 5, f"94 ({w}): the KAAVA label opens the formula buttons")
        page.click(".tb-more"); check(vis(".tb-extra button") > 5, f"94 ({w}): Lisää merkkejä opens the extra symbols")
        page.keyboard.press("Escape"); page.reload(); page.wait_for_selector(".board-tab")
        page.click("#addMathBtn"); page.wait_for_selector(".math-editor")
        check(vis(".tb-extra button") > 5 and vis(".tb-eq button:not(.tb-label)") > 5, f"94 ({w}): both open states are remembered")
        page.click(".tb-more"); page.click(".tb-eq .tb-label")
        # LaTeX to the right of the formula (wide) / fits (phone)
        page.keyboard.type("x^2")
        g = page.evaluate("""(() => { const f = document.querySelector('.math-editor .mq-editable-field').getBoundingClientRect(), t = document.querySelector('.math-editor textarea.latex-src').getBoundingClientRect(), e = document.querySelector('.math-editor').getBoundingClientRect();
          return {right: t.left >= f.right - 1 && Math.abs((t.top + t.bottom) / 2 - (f.top + f.bottom) / 2) < 60, fits: e.right <= innerWidth + 1 && e.left >= -1}; })()""")
        if w == 1280:
            check(g["right"], f"94 ({w}): the LaTeX code is to the right of the formula")
        check(g["fits"] and page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), f"94 ({w}): the equation editor fits the width")
        check(page.input_value(".math-editor textarea.latex-src") == "x^2", f"94 ({w}): the LaTeX box still follows the formula")
        check(not errs, f"94 ({w}): no page errors ({errs})")
        if SHOTS:
            os.makedirs(SHOTS, exist_ok=True); page.screenshot(path=os.path.join(SHOTS, f"ruukkitaulu-94-{w}.png"))
        ctx.close()

    # ---- Nimilista (work queue 100.2): optional remembering of the class list on this device ---------------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); page.click("#wheelTabNames")
    page.fill("#wheelNames", "Testinimi Alfa\nTestinimi Beeta\nTestinimi Gamma")
    check(not page.is_checked("#wheelRemember") and page.evaluate("localStorage.getItem('kiviruukki.roster')") is None
          and "Testinimi" not in page.evaluate("JSON.stringify({...localStorage})"), "100.2: by default nothing is stored (the box is off)")
    page.check("#wheelRemember")
    st = page.evaluate("localStorage.getItem('kiviruukki.roster')")
    check(st and "Testinimi Beeta" in st, "100.2: ticking Muista lista tällä laitteella stores the list in kiviruukki.roster")
    check("Testinimi" not in (page.evaluate("localStorage.getItem('kiviruukki.wheel')") or ""), "100.2: the wheel's own settings key holds no name")
    page.reload(); page.wait_for_selector("#wheel", state="attached"); open_wheel(page); page.click("#wheelTabNames")
    check(page.input_value("#wheelNames").split("\n") == ["Testinimi Alfa", "Testinimi Beeta", "Testinimi Gamma"] and page.is_checked("#wheelRemember"),
          "100.2: a reload brings the list back and the box stays ticked")
    page.check("#wheelRemove") if page.locator("#wheelRemove").count() and not page.is_checked("#wheelRemove") else None
    page.click("#wheelSpin"); page.wait_for_timeout(1500)
    left = len([x for x in page.input_value("#wheelNames").split("\n") if x.strip()])
    st = page.evaluate("localStorage.getItem('kiviruukki.roster')")
    check(st and st.count("Testinimi") == 3, f"100.2: a drawn name that is out for now stays in the saved list (names left on screen: {left})")
    # import
    page.click("#wheelForget")
    if page.is_visible("#uiDialog"): page.click("#uiOk")     # the question before a saved list is deleted (tested below)
    check(page.input_value("#wheelNames") == "" and page.evaluate("localStorage.getItem('kiviruukki.roster')") is None and not page.is_checked("#wheelRemember"),
          "100.2: Unohda lista deletes the saved list, unticks the box and clears the list")
    check("Lista on tyhjä" in page.inner_text("#wheelNote") and page.is_disabled("#wheelSpin"), "100.2: an empty list says so and cannot spin")
    csv = "Nimi;Luokka\n1;\"Testinimi Delta\";26-1X\n\nTestinimi Epsilon;26-1X\n".encode("utf-8")
    page.set_input_files("#wheelImportFile", files=[{"name": "luokka.csv", "mimeType": "text/csv", "buffer": csv}]); page.wait_for_timeout(300)
    check(page.input_value("#wheelNames").split("\n") == ["Testinimi Delta", "Testinimi Epsilon"] and "2 nimeä tuotu" in page.inner_text("#wheelRosterNote"),
          "100.2: a CSV file is imported (header row dropped, row number skipped, quotes removed)")
    check(page.evaluate("localStorage.getItem('kiviruukki.roster')") is None, "100.2: an import alone stores nothing")
    page.set_input_files("#wheelImportFile", files=[{"name": "x.txt", "mimeType": "text/plain", "buffer": b"\n  \n"}]); page.wait_for_timeout(300)
    check("ei löytynyt" in page.inner_text("#wheelRosterNote"), "100.2: a file with no names says so")
    page.check("#wheelRemember"); page.uncheck("#wheelRemember")
    check(page.evaluate("localStorage.getItem('kiviruukki.roster')") is None, "100.2: unticking the box deletes the saved list")
    page.click("#langBtn"); page.wait_for_timeout(200)
    check(page.inner_text(".wheel-roster .wheel-check") == "Remember the list on this device" and page.inner_text("#wheelForget") == "Forget the list" and page.inner_text("#wheelImport") == "Import from a file",
          "100.2: the controls are in English")
    check(not reqs and not errs, f"100.2: no network request and no page errors ({reqs} {errs})")
    ctx.close()
    ctx, page, reqs, errs = open_page(br, width=360, height=740, touch=True)
    open_wheel(page); page.click("#wheelTabNames")
    ok = page.evaluate("""(() => { const r = document.querySelector('.wheel-roster').getBoundingClientRect(), w = document.getElementById('wheel').getBoundingClientRect();
      return r.left >= w.left - 1 && r.right <= w.right + 1 && document.documentElement.scrollWidth <= innerWidth + 1; })()""")
    check(ok, "100.2 (360): the roster controls fit the card")
    ctx.close()
    # ---- Tuntirunko (work queue 100.1): the lesson in phases; the Ajastin starts with a phase, the goal shows large --------------
    # the timer card is an iframe: scripts may press its buttons only on the same origin, so this part runs over http from a local server
    import functools, http.server, threading
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT / "tyokalut")))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    URL = f"http://127.0.0.1:{srv.server_address[1]}/luokkanaytto.html"
    ctx = br.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce")
    page = ctx.new_page(); errs = []; reqs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("request", lambda r: reqs.append(r.url) if not r.url.startswith(("http://127.0.0.1", "data:", "blob:", "about:")) else None)
    page.goto(URL); page.wait_for_selector("#lesson", state="attached")
    page.click('.widget-toggle[data-widget="lesson"]'); page.wait_for_selector("#lesson", state="visible")
    check(page.locator(".lesson-row").count() == 0 and "Ei vaiheita" in page.inner_text("#lessonStatus") and page.is_disabled("#lessonStart"),
          "100.1: an empty plan says so and cannot be started")
    for _ in range(3): page.click("#lessonAdd")
    rows = page.locator(".lesson-row")
    for i, (t_, g_, m_) in enumerate([("Aloitus", "Muistele edellistä", "5"), ("Ohjattu työ", "Laske keskinopeus", "2:30"), ("<img src=x onerror=window.__x=1>", "Perustele", "10")]):
        rows.nth(i).locator(".lr-t").fill(t_); rows.nth(i).locator(".lr-g").fill(g_); rows.nth(i).locator(".lr-m").fill(m_); rows.nth(i).locator(".lr-m").blur()
    check(page.locator(".lr-m").nth(1).input_value() == "2,5", "100.1: 2:30 is read as 2,5 minutes")
    page.fill(".lr-m >> nth=0", "abc"); page.locator(".lr-m").nth(0).blur()
    check(page.locator(".lr-m").nth(0).input_value() == "5", "100.1: a bad minute value is put back")
    check("Yhteensä 17,5 min · 3 vaihetta" in page.inner_text("#lessonStatus"), "100.1: the total time and the phase count show")
    page.click("#lessonStart"); page.wait_for_timeout(1200)
    ban = page.locator("#lessonBanner")
    check(ban.is_visible() and "Aloitus" in ban.inner_text() and "Muistele edellistä" in ban.inner_text() and "1/3" in ban.inner_text(), "100.1: the phase title and goal show in the big banner")
    fs = page.evaluate("parseFloat(getComputedStyle(document.querySelector('.lb-goal')).fontSize)")
    check(fs >= 20, f"100.1: the goal text is large ({fs:.0f} px)")
    tf = page.frame_locator("#timerFrame")
    check(page.is_visible("#widget-timer") and tf.locator("#startBtn").inner_text().strip().endswith("Pysäytä") and tf.locator("#time").inner_text().startswith("4:5"),
          "100.1: starting a phase opens the Ajastin and starts it with the phase's minutes (5)")
    page.click("#lessonNext"); page.wait_for_timeout(1200)
    check("Ohjattu työ" in ban.inner_text() and tf.locator("#time").inner_text().startswith("2:2") and tf.locator("#startBtn").inner_text().strip().endswith("Pysäytä"),
          "100.1: the next phase starts the timer again with its own minutes (2:30)")
    page.click("#lessonPrev"); page.wait_for_timeout(1000)
    check("Aloitus" in ban.inner_text() and page.is_disabled("#lessonPrev"), "100.1: the previous phase comes back; there is none before the first")
    page.click("#lessonNext"); page.click("#lessonNext"); page.wait_for_timeout(800)
    check(page.evaluate("window.__x") is None and "<img" in ban.inner_text(), "100.1: HTML typed in a title is shown as text and never runs")
    page.click("#lessonNext")
    check(ban.is_hidden() and "Tunti päättyi" in page.inner_text("#lessonStatus"), "100.1: after the last phase the lesson ends and the banner goes")
    page.click("#lessonStart"); page.wait_for_timeout(600); page.click("#lessonStop")
    check(ban.is_hidden() and not page.is_hidden("#lessonStart"), "100.1: Lopeta hides the banner")
    # saved on this device only
    stored = page.evaluate("localStorage.getItem('kiviruukki.lesson')")
    check(stored and "Aloitus" in stored and "Muistele" in stored, "100.1: the plan is in localStorage on this device")
    page.reload(); page.wait_for_selector("#lesson", state="attached"); page.click('.widget-toggle[data-widget="lesson"]')
    check(page.locator(".lesson-row").count() == 3 and page.locator(".lr-t").nth(1).input_value() == "Ohjattu työ" and ban.is_hidden(),
          "100.1: a reload brings the plan back, with no phase running")
    # Peruuta / Tee uudelleen for the plan
    check(page.is_disabled("#lessonUndo") and page.is_disabled("#lessonRedo"), "100.1: nothing to undo or redo at the start")
    page.click("#lessonAdd"); check(page.locator(".lesson-row").count() == 4 and not page.is_disabled("#lessonUndo"), "100.1: a new phase can be undone")
    page.click("#lessonUndo"); check(page.locator(".lesson-row").count() == 3 and not page.is_disabled("#lessonRedo"), "100.1: Peruuta muutos removes it, Tee uudelleen is enabled")
    page.click("#lessonRedo"); check(page.locator(".lesson-row").count() == 4, "100.1: Tee uudelleen brings it back")
    page.click("#lessonUndo")
    page.locator(".lr-t").nth(0).fill("Uusi otsikko"); page.locator(".lr-t").nth(0).blur()
    check(page.is_disabled("#lessonRedo"), "100.1: a new change ends the redo line")
    page.locator(".lesson-row").nth(2).locator("button[aria-label^='Poista vaihe']").click()
    check(page.locator(".lesson-row").count() == 2, "100.1: a phase can be deleted")
    page.focus("#lessonUndo"); page.keyboard.press("Control+z")
    check(page.locator(".lesson-row").count() == 3, "100.1: Ctrl+Z inside the card undoes the plan (a deleted phase returns)")
    page.keyboard.press("Control+y"); check(page.locator(".lesson-row").count() == 2, "100.1: Ctrl+Y inside the card redoes it")
    page.locator(".lesson-row").nth(1).locator("button[aria-label^='Siirrä vaihetta ylös']").click()
    check(page.locator(".lr-t").nth(0).input_value() == "Ohjattu työ", "100.1: a phase can be moved up")
    # the board's own undo is not touched, and the page text is not changed by the plan
    page.click("#editor"); page.keyboard.type("Taulun teksti"); page.wait_for_timeout(400)
    page.click("#lessonAdd"); page.click("#lessonUndo")
    check("Taulun teksti" in page.inner_text("#editor"), "100.1: undoing the plan leaves the board text alone")
    # English
    page.click("#langBtn"); page.wait_for_timeout(300)
    check(page.inner_text("#lessonStart") == "Start the lesson" and page.get_attribute("#lessonAdd", "class") is None and "+ Add a phase" in page.inner_text("#lessonAdd")
          and page.get_attribute(".lr-t >> nth=0", "placeholder") == "Title" and page.inner_text("#lessonUndo") == "Undo", "100.1: the card is in English")
    page.click("#lessonStart"); page.wait_for_timeout(900)
    check("PHASE 1/2" in ban.inner_text().upper() and "MIN" in ban.inner_text().upper(), "100.1: the banner label is in English")
    check(page.evaluate("!!document.getElementById('lessonBanner').closest('#workspace, #noteBody, .note-widget')"), "100.1: the banner is part of the board, so full screen carries it")
    page.click("#langBtn")
    # no network, nothing but the plan is stored
    keys = page.evaluate("Object.keys(localStorage)")
    check(not reqs and "kiviruukki.lesson" in keys, f"100.1: no network request beyond the local server ({reqs})")
    check(not errs, f"100.1: no page errors ({errs})")
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True); page.screenshot(path=os.path.join(SHOTS, "ruukkitaulu-100-1-1280.png"))
    ctx.close()
    # 390 px wide: the card and the banner fit
    ctx = br.new_context(viewport={"width": 390, "height": 800}, reduced_motion="reduce", has_touch=True, is_mobile=True)
    page = ctx.new_page(); page.goto(URL); page.wait_for_selector("#lesson", state="attached")
    page.click('.widget-toggle[data-widget="lesson"]')
    for _ in range(2): page.click("#lessonAdd")
    page.locator(".lr-t").nth(0).fill("Aloitus"); page.locator(".lr-g").nth(0).fill("Muistele edellistä tunnin asiaa ja kerro pariluoksesi"); page.locator(".lr-t").nth(0).blur()
    page.click("#lessonStart"); page.wait_for_timeout(600)
    g = page.evaluate("""(() => { const c = document.getElementById('lesson').getBoundingClientRect(), b = document.getElementById('lessonBanner').getBoundingClientRect();
      return {card: c.left >= -1 && c.right <= innerWidth + 1, banner: b.left >= -1 && b.right <= innerWidth + 1 && b.height > 0, noscroll: document.documentElement.scrollWidth <= innerWidth + 1}; })()""")
    check(g["card"] and g["banner"] and g["noscroll"], f"100.1 (390): the lesson card and the banner fit the screen ({g})")
    if SHOTS:
        page.screenshot(path=os.path.join(SHOTS, "ruukkitaulu-100-1-390.png"))
    ctx.close()

    # ---- V3: board HTML from a file or from storage can run nothing (audit 2026-12-23) -----------------------------------
    import json
    BAD = "window.parent.__x=(window.parent.__x||[]).concat('%s')"
    hostile = [
        '<img src=x onerror="%s">' % (BAD % "img"),
        '<svg onload="%s"><circle r="5"/></svg>' % (BAD % "svg"),
        '<script>%s</script><img src="data:image/png;base64,AAAA" onerror="%s">' % (BAD % "script", BAD % "dataimg"),
        '<iframe srcdoc="<script>%s</script>"></iframe><iframe src="https://evil.invalid/frame"></iframe>' % (BAD % "iframe"),
        '<a href="javascript:%s">linkki</a><a href=" JaVaScRiPt:%s">toinen</a>' % (BAD % "a", BAD % "a2"),
        '<div onclick="%s" onmouseover="%s" onfocus="%s" autofocus tabindex="0" id="uiDialog">teksti <b onpointerenter="%s">lihava</b></div>' % ((BAD % "ev",) * 4),
        '<math><mtext><table><mglyph><style><img src=x onerror="%s"></style></mglyph></table></mtext></math>' % (BAD % "mxss1"),
        '<svg></p><style><a id="</style><img src=x onerror=%s>">' % "window.__x=['mxss2']",
        '<noscript><p title="</noscript><img src=x onerror=window.__x=[1]>">x</p></noscript>',
        '<form id="f"><input name="attributes"><input name="childNodes"><img src=x onerror="%s"></form>' % (BAD % "form"),
        '<video><source onerror="%s" src="https://evil.invalid/v"></video><object data="https://evil.invalid/o"></object><embed src="https://evil.invalid/e">' % (BAD % "video"),
        '<img src="https://evil.invalid/pixel.png" srcset="https://evil.invalid/2.png 2x" alt="verkko">',
        '<div style="background-image:url(https://evil.invalid/bg.png); color: red">tausta</div><span style="background:u\\72l(https://evil.invalid/esc.png)">x</span>',
        '<link rel="stylesheet" href="https://evil.invalid/s.css"><meta http-equiv="refresh" content="0;url=https://evil.invalid/m"><style>@import "https://evil.invalid/i.css";</style>',
        '<span class="math" data-latex="\\text{&lt;img src=x onerror=&quot;%s&quot;&gt;}"></span>' % "window.__x=['latex']",
        '<span class="math" data-latex="x^{\\text{&lt;img src=&quot;https://evil.invalid/latex.png&quot;&gt;}}"></span>',
    ]
    payload = "<div>ALKU</div>" + "".join(hostile)
    DANGER = """(() => { const e = document.getElementById('editor');
      const tags = [...e.querySelectorAll('script,iframe,object,embed,link,meta,form,input,video,source,style:not(.math style),.editor > svg')].map(n => n.tagName);
      const attrs = [...e.querySelectorAll('*')].flatMap(n => [...n.attributes].filter(a => /^on/i.test(a.name) || /javascript:|evil\\.invalid/i.test(n.closest('.math') && a.name === 'data-latex' || n.tagName === 'IMG' && a.name === 'src' ? '' : a.value) || ['autofocus', 'id', 'srcset', 'srcdoc'].includes(a.name) && !n.closest('.math')).map(a => n.tagName + ' ' + a.name));
      return tags.concat(attrs); })()"""

    def watched(context):
        page = context.new_page(); out = []; errs = []
        page.on("request", lambda r: out.append(r.url) if not r.url.startswith(("file:", "data:", "blob:", "about:")) else None)
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(PAGE); page.wait_for_selector(".board-tab.on")
        out.clear()      # the page's own web font
        return page, out, errs

    def open_file(page, boards):
        data = {"app": "kiviruukki-classroom", "version": 1, "boards": boards}
        with page.expect_file_chooser() as fc:
            page.click(".board-io >> text=Avaa")
        fc.value.set_files(files=[{"name": "taulu.json", "mimeType": "application/json", "buffer": json.dumps(data).encode("utf-8")}])
        page.wait_for_selector("#uiDialog[open]"); page.click("#uiOk")

    def saved_boards(page):
        with page.expect_download() as dl:
            page.click(".board-io >> text=Tallenna")
        return {b["name"]: b for b in json.loads(pathlib.Path(dl.value.path()).read_text(encoding="utf-8"))["boards"]}

    def clean_after(page, out, errs, how):
        page.wait_for_timeout(800)
        for sel in ("#editor a", "#editor b"):
            if page.locator(sel).count(): page.locator(sel).first.hover(force=True)
        ran = page.evaluate("window.__x || null")
        check(ran is None, f"V3 {how}: no code from the board runs ({ran})")
        check([u for u in out if not u.endswith("/pixel.png")] == [], f"V3 {how}: nothing but a plain web picture is fetched ({out[:4]})")
        check(how == "stored board" or page.locator('#editor img[src="https://evil.invalid/pixel.png"]').count() >= 1, f"V3 {how}: a picture from the web keeps its address")
        left = page.evaluate(DANGER)
        check(left == [] and "ALKU" in page.inner_text("#editor"), f"V3 {how}: no forbidden element or attribute is left, the text is ({left[:6]})")
        check(not errs, f"V3 {how}: no page errors: " + "; ".join(errs[:3]))

    ctx = br.new_context(viewport={"width": 1280, "height": 720}, accept_downloads=True)
    ctx.route("**/*evil.invalid*/**", lambda route: route.abort())
    page, out, errs = watched(ctx)
    open_file(page, [{"id": "bad1", "name": "Vieras", "html": payload, "strokes": []}])
    clean_after(page, out, errs, "imported file")
    kept = saved_boards(page)["Vieras"]["html"]
    check(not re.search(r"<(script|iframe|svg|object|embed|form|style)\b|\son\w+=|javascript:", re.sub(r'data-latex="[^"]*"', "", kept), re.I), "V3: the imported board is stored cleaned")
    page.reload(); page.wait_for_selector(".board-tab.on"); out.clear()
    clean_after(page, out, errs, "the same board after a reload")
    ctx.close()
    # a board that is already in this browser's database (imported before the fix), and the old one-note storage
    ctx = br.new_context(viewport={"width": 1280, "height": 720})
    ctx.route("**/*evil.invalid*/**", lambda route: route.abort())
    page, out, errs = watched(ctx)
    stored = "<div>ALKU</div>" + "".join(h for h in hostile if "pixel.png" not in h)   # a web image already on a board stays
    page.evaluate("""html => new Promise(res => { const rq = indexedDB.open('kiviruukki-classroom'); rq.onsuccess = () => {
        const tx = rq.result.transaction('boards', 'readwrite'); tx.objectStore('boards').put({id: 'old', name: 'Vanha', html, strokes: [], created: 1});
        tx.oncomplete = () => { localStorage.setItem('kiviruukki.board', 'old'); localStorage.removeItem('kiviruukki.rev.old'); res(); }; }; })""", stored)
    page.evaluate("window.onbeforeunload = null")
    page.reload(); page.wait_for_selector(".board-tab.on"); out.clear()
    clean_after(page, out, errs, "stored board")
    ctx.close()
    ctx = br.new_context(viewport={"width": 1280, "height": 720})
    ctx.add_init_script("if (!sessionStorage.getItem('seeded')){ sessionStorage.setItem('seeded', '1'); localStorage.setItem('kiviruukki.note', %s); }" % json.dumps(stored))
    ctx.route("**/*evil.invalid*/**", lambda route: route.abort())
    page = ctx.new_page(); page.goto(PAGE); page.wait_for_selector(".board-tab.on")
    page.click(".board-tab button >> text=Taulu 1")     # the old note becomes the first board; the page opens on a clean one
    page.wait_for_timeout(800)
    check(page.evaluate("window.__x || null") is None and "ALKU" in page.inner_text("#editor"), "V3 old one-note storage: opens without running anything")
    ctx.close()
    # LaTeX pasted into an open equation
    ctx = br.new_context(viewport={"width": 1280, "height": 720})
    page, out, errs = watched(ctx)
    page.click("#editor"); page.click("#addMathBtn"); page.wait_for_selector(".math-editor textarea", state="attached")
    page.evaluate(r"""() => { const ta = document.querySelector('.math-editor textarea:not(.latex-src)'); const dt = new DataTransfer();
      const text = String.raw`\text{<img src=x onerror=window.__x=1>}`; dt.setData('text/plain', text);
      // a script's event inserts nothing: unless the page stopped it, put the text in as the browser would
      if (ta.dispatchEvent(new ClipboardEvent('paste', {clipboardData: dt, bubbles: true, cancelable: true}))) ta.value = text; }""")
    page.wait_for_timeout(500)
    check(page.evaluate("window.__x || null") is None and page.locator(".math-editor img[src=x]").count() == 0, "V3: LaTeX pasted into an equation builds no HTML")
    ctx.close()

    # an ordinary board goes in and comes out exactly the same
    PNG = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhWpOswAAAABJRU5ErkJggg=="
    RICH = ('<span class="img-wrap free" contenteditable="false" style="width: 30%; left: 12.50%; top: 2.250em;"><img alt="Liitetty kuva" src="' + PNG + '">'
            '<span class="img-label boxed" style="left: 50%; top: 40.5%;"><span class="lbl-grip" contenteditable="false" title="Siirrä tekstiä vetämällä"></span>'
            '<span class="lbl-text" contenteditable="true" spellcheck="true">Voima <b>F</b></span></span></span>'
            '<div style="margin-left: 2em;"><b>lihava</b> <i>kursiivi</i> <u>alle</u> <strike>yli</strike> H<sub>2</sub>O m<sup>2</sup></div>'
            '<div><span style="color: rgb(220, 38, 38);">punainen</span> <font color="#2563eb">sininen</font> <span style="font-size: calc(var(--fs) * 1.4);">iso</span>'
            '<span style="background-color: transparent; font-family: Lato, sans-serif; text-align: center;">keski</span></div>'
            '<ul><li>yksi</li><li style="margin-left: 1em;">kaksi</li></ul><ol start="3"><li>kolme</li></ol><h2>Otsikko</h2><blockquote>lainaus</blockquote>'
            '<p>rivi<br><a href="https://ruukkilab.fi/">linkki</a></p>'
            '<div>Kaava <span class="math" contenteditable="false" data-latex="F=ma" title="Muokkaa kaavaa klikkaamalla" style="color: rgb(37, 99, 235);"></span>'
            ' ja <span class="math" contenteditable="false" data-latex="v&lt;c\\ \\text{kun } x&gt;0" title="Muokkaa kaavaa klikkaamalla"></span></div>'
            '<div><span class="img-wrap float-right" contenteditable="false" style="width: 25%;"><img src="' + PNG + '" alt="toinen"></span>loppu &amp; &lt;b&gt; näkyvissä</div>')
    ctx = br.new_context(viewport={"width": 1280, "height": 720}, accept_downloads=True)
    page, out, errs = watched(ctx)
    open_file(page, [{"id": "rich", "name": "Rikas", "html": RICH, "strokes": []}])
    page.wait_for_timeout(500)
    got = saved_boards(page)["Rikas"]["html"]
    at = next((i for i, (a, b) in enumerate(zip(got, RICH)) if a != b), min(len(got), len(RICH)))
    check(got == RICH, "V3: a rich ordinary board is saved exactly as it was opened" + ("" if got == RICH else f" (differs at {at}: {got[at:at + 80]!r})"))
    check(page.locator("#editor .math .mq-root-block").count() == 2 and page.locator("#editor img").count() == 2 and out == [] and not errs, f"V3: its formulas and images show ({out} {errs})")
    open_file(page, [{"id": "rich", "name": "Rikas", "html": RICH, "strokes": []}])
    check(page.locator(".board-tab").count() == 1, "V3: opening the same file again adds no copy")
    ctx.close()

    # ---- V5: a remembered name list is deleted only after a question ----------------------------------------------------
    ctx, page, reqs, errs = open_page(br, reduced=True)
    open_wheel(page); page.click("#wheelTabNames")
    ROSTER = "localStorage.getItem('kiviruukki.roster')"
    page.fill("#wheelNames", "Testinimi Alfa\nTestinimi Beeta"); page.check("#wheelRemember")
    for button in ("#wheelClearNames", "#wheelForget"):
        page.click(button)
        asked = page.is_visible("#uiDialog") and page.inner_text("#uiTitle") == "Poistetaanko tallennettu nimilista?"
        check(asked, f"V5: {button} asks 'Poistetaanko tallennettu nimilista?' first")
        if asked: page.click("#uiCancel")
        check("Testinimi Beeta" in (page.evaluate(ROSTER) or "") and "Testinimi Beeta" in page.input_value("#wheelNames") and page.is_checked("#wheelRemember"), f"V5: {button} then Peruuta keeps the list")
        if not asked: page.fill("#wheelNames", "Testinimi Alfa\nTestinimi Beeta"); page.check("#wheelRemember")
    page.click("#wheelClearNames")
    if page.is_visible("#uiDialog"): page.click("#uiOk")
    check(page.input_value("#wheelNames") == "" and "Testinimi" not in (page.evaluate(ROSTER) or ""), "V5: after Poista the list is gone")
    page.uncheck("#wheelRemember"); page.fill("#wheelNames", "Testinimi Gamma"); page.click("#wheelClearNames")
    check(not page.is_visible("#uiDialog") and page.input_value("#wheelNames") == "", "V5: a list that is not remembered is cleared without a question")
    page.click("#langBtn"); page.fill("#wheelNames", "Testinimi Alfa"); page.check("#wheelRemember"); page.click("#wheelForget")
    check(page.is_visible("#uiDialog") and page.inner_text("#uiTitle") == "Delete the saved name list?", "V5: the question is in English too")
    check(not errs, f"V5: no page errors ({errs})")
    ctx.close()

    # ---- V6: Space on a button, and leaving the text area with the keyboard ------------------------------------------------
    ctx = br.new_context(viewport={"width": 1280, "height": 720}, reduced_motion="reduce")
    page = ctx.new_page(); errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(URL); page.wait_for_selector("#widget-timer", state="attached"); page.wait_for_timeout(600)
    tf = page.frame_locator("#timerFrame")
    running = lambda: tf.locator("#startBtn").inner_text().strip().endswith("Pysäytä")
    page.focus("#langBtn"); page.keyboard.press("Space")
    check(page.get_attribute("#langBtn", "title") == "Suomeksi" and page.is_hidden("#widget-timer"), "V6: Space on a focused button presses that button")
    page.wait_for_timeout(200)
    check(not tf.locator("#startBtn").inner_text().strip().endswith(("Pysäytä", "Pause")), "V6: and starts no timer")
    page.focus("#langBtn"); page.keyboard.press("Space")
    page.evaluate("document.activeElement.blur()"); page.keyboard.press("Space"); page.wait_for_timeout(400)
    check(page.is_visible("#widget-timer") and running(), "V6: Space with no focus opens the hidden Ajastin and starts it")
    page.keyboard.press("Space"); page.wait_for_timeout(200)
    check(page.is_visible("#widget-timer") and not running(), "V6: Space again pauses it")
    INSIDE = "document.getElementById('editor').contains(document.activeElement)"
    page.evaluate("""() => { document.getElementById('editor').innerHTML = '<div>rivi <span class="img-wrap" contenteditable="false"><span class="img-label"><span class="lbl-text" contenteditable="true">nimi</span></span></span></div><div>toinen</div>'; }""")
    for key in ("Tab", "Shift+Tab"):
        page.click("#editor > div:last-child"); page.keyboard.press("Tab")
        check(page.evaluate(INSIDE) and "margin-left" in page.inner_html("#editor"), f"V6: Tab still indents (before Esc, {key})")
        page.keyboard.press("Escape"); page.keyboard.press(key)
        check(not page.evaluate(INSIDE), f"V6: Esc then {key} moves the focus out of the text")
        page.wait_for_timeout(100)
        check(page.locator("#editor [tabindex]").count() == 0, f"V6: nothing is left changed in the text ({key})")
    page.click("#editor > div:last-child"); page.keyboard.press("Escape"); page.keyboard.type("a"); page.keyboard.press("Tab")
    check(page.evaluate(INSIDE), "V6: after typing, Tab indents again")
    check(not errs, f"V6: no page errors ({errs})")
    ctx.close()

    # ---- V4: two windows on the same board ----------------------------------------------------------------------------
    ctx = br.new_context(viewport={"width": 1280, "height": 720})
    a, _, errs_a = watched(ctx)
    a.click("#editor"); a.keyboard.type("yhteinen"); a.wait_for_timeout(600)
    b, _, errs_b = watched(ctx)
    check("yhteinen" in b.inner_text("#editor"), "V4: the second window opens the same board")
    WARN = "document.getElementById('noteFooter').textContent"
    a.click("#editor"); a.keyboard.press("End"); a.keyboard.type(" uudempi"); a.wait_for_timeout(600)
    b.click("#editor"); b.keyboard.press("End"); b.keyboard.type(" vanhempi"); b.wait_for_timeout(600)
    check(b.evaluate(WARN) == "Taulu on muuttunut toisessa ikkunassa. Lataa sivu uudelleen.", f"V4: the window with the old copy warns ({b.evaluate(WARN)!r})")
    STORED = """() => new Promise(res => { const rq = indexedDB.open('kiviruukki-classroom'); rq.onsuccess = () => {
        const g = rq.result.transaction('boards').objectStore('boards').getAll(); g.onsuccess = () => res(g.result.map(x => x.html).join()); }; })"""
    held = b.evaluate(STORED)
    check("uudempi" in held and "vanhempi" not in held, f"V4: the newer text is not written over ({held[:60]!r})")
    b.close(); a.reload(); a.wait_for_selector(".board-tab.on")
    a.click("#editor"); a.keyboard.press("End"); a.keyboard.type(" jatko"); a.wait_for_timeout(100); a.reload(); a.wait_for_selector(".board-tab.on")
    check("jatko" in a.inner_text("#editor") and a.evaluate(WARN) == "", "V4: one window saves as before, also right before a reload, without a warning")
    check(not errs_a and not errs_b, f"V4: no page errors ({errs_a} {errs_b})")
    ctx.close()
    # a deleted board brought back from a file after a reload is saved again, not taken for another window's
    ctx = br.new_context(viewport={"width": 1280, "height": 720})
    page, _, errs = watched(ctx)
    BOARD = [{"id": "back", "name": "Palautettu", "html": "<div>varmuuskopio</div>", "strokes": []}]
    open_file(page, BOARD)
    page.click("[aria-label='Poista taulu'] >> nth=-1"); page.click("#uiOk"); page.wait_for_timeout(300)
    page.reload(); page.wait_for_selector(".board-tab.on")
    open_file(page, BOARD); page.wait_for_timeout(300)
    page.reload(); page.wait_for_selector(".board-tab.on")
    check("Palautettu" in page.inner_text("#boards") and page.evaluate("document.getElementById('noteFooter').textContent") == "" and not errs,
          "V4: a deleted board opened again from a file is saved")
    ctx.close(); srv.shutdown()
    # B 767, S4: the small texts of Ruukkitaulu
    ctx = br.new_context(viewport={"width": 360, "height": 740}); page = ctx.new_page(); page.goto(PAGE); page.wait_for_selector(".board-tab.on")
    link = page.locator("#toolsLink")
    check(page.title() == "Ruukkitaulu", "S4: the tab is called Ruukkitaulu")
    check(link.is_visible() and link.get_attribute("href") == "luokka/index.html", "S4: a link back to the tools")
    tall = lambda: page.evaluate("document.querySelector('.topbar').offsetHeight")
    with_link = tall(); page.evaluate("document.getElementById('toolsLink').hidden = true")
    check(with_link <= tall(), "S4: the link takes no extra row on a phone")
    check(float(page.evaluate("getComputedStyle(document.querySelector('.board-io')).opacity")) == 1, "S4: Tallenna and Avaa are not faded")
    page.click("#langBtn")
    check(page.get_attribute("#timerFrame", "title") == "Timer" and page.get_attribute("#wheelBoard", "aria-label") == "Scoreboard", "S4: the hidden names are English in English")
    page.click("#langBtn"); page.click("button[data-widget='lesson']")
    page.click("#lessonAdd")
    check(page.inner_text("#lessonStatus").rstrip().endswith("vaihetta") or page.inner_text("#lessonStatus").rstrip().endswith("1 vaihe"), "S4: one phase is 'vaihe'")
    for _ in range(14):
        if page.locator("#lessonAdd").is_enabled(): page.click("#lessonAdd")
    check(page.locator(".lesson-row").count() == 12 and page.locator("#lessonAdd").is_disabled() and page.get_attribute("#lessonAdd", "title") == "Enintään 12 vaihetta",
          "S4: with 12 phases the add button is off and says why")
    ctx.close()
    ctx = br.new_context(); page = ctx.new_page(); page.goto((ROOT.parent / "kiviruukki-classroom-screen.html").as_uri()); page.wait_for_selector(".board-tab.on")
    check(page.locator("#toolsLink").is_hidden(), "S4: the copy at the root has no tools link")
    ctx.close()
    br.close()

print("FAILED" if fails else "all ok")
sys.exit(1 if fails else 0)
