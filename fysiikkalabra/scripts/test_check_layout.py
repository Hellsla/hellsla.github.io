"""Test of the clipped-formula check in scripts/check_layout.py (work queue 5b, teacher 2026-11-15).

A calculation row or an inline formula that has to be scrolled to is cut off in a screenshot, and the visual reviewer
rejected three rounds of fy8-1 and fy8-2 solutions for it ("m/s" cut to "m/") while check_layout.py said OK. This builds
fixture pages from a real built page and the formulas of those findings (fy8-2 L2-09 and L3-06, #593; fy8-1 L2-08, #590),
opened as a solution at 360 px, and checks that
  - each clipped formula fails, in a calculation row and as an inline formula;
  - the same calculations broken into rows, and short formulas, pass (no false alarm);
  - the check is not tied to a language (the same formula with a decimal comma and a decimal point);
  - a failure names where the formula is: the task's id, the solution step and the element (work queue 5).
Usage: python scripts/test_check_layout.py"""
import os, pathlib, re, shutil, subprocess, sys, tempfile
HERE = pathlib.Path(__file__).resolve().parent
SITE = HERE.parent / "site"
failures = []


def expect(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
    if not ok: failures.append(name)


def chain(*rows):
    """A calculation set as rows, as mathlayout.chain_html writes it: (left side, right side) per row."""
    return '<div class="eq-chain">' + "".join(f'<div class="eq-row"><span class="eq-l">{l}</span><span class="eq-r">{r}</span></div>' for l, r in rows) + "</div>"


def solution(*blocks):
    return ('<details class="level"><summary>Taso 2</summary><ol><li id="fx-task-07"><div class="numeric"><details class="solution"><summary>Näytä ratkaisu</summary><div class="steps"><div class="sol-step"><p class="sol-label">Substitution</p>'
            + "".join(blocks) + "</div></div></details></div></li></ol></details>")


FIXTURES = {
    # fy8-2 L2-09 (#593): the row ends "... 10^8 m/s" and was cut to "m/"
    "fx-bad-row": solution(chain(("$hc$", r"$= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s} \cdot 2{,}998 \cdot 10^{8}\,\text{m/s} \cdot 1{,}000 \cdot 10^{0}$"))),
    # fy8-2 L3-06: the denominator "405 nm · 1,602·10^-19 J/eV" ran out of the box
    "fx-bad-denominator": solution(chain((r"$E_\text{viol}$", r"$= \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{405 \cdot 10^{-9}\,\text{m} \cdot 1{,}602 \cdot 10^{-19}\,\tfrac{\text{J}}{\text{eV}} \cdot 1{,}000}$"))),
    # fy8-2 L2-09 Järkevyys: an inline formula that cannot wrap, scrolled on its own line, "eV" cut
    "fx-bad-inline": solution(r"<p>Likiarvo $1240\,\text{eV}\,\text{nm} : 436\,\text{nm} \approx 2{,}84\,\text{eV} \approx 2{,}8\,\text{eV} \approx 2{,}8 \cdot 1{,}6 \cdot 10^{-19}\,\text{J}$ antaa saman tuloksen kuin laskettu arvo.</p>"),
    # fy8-1 L2-08 (#590, en, round 1): the unit Hz at the end of the chain cut off
    "fx-bad-hz": solution(chain((r"$E_\text{k,max}$", r"$= 0.4136\,\tfrac{\text{eV}}{10^{14}\,\text{Hz}} \cdot (12 - 5.56) \cdot 10^{14}\,\text{Hz} = 2.66\,\text{eV}$"))),
    # the same calculations broken into rows, and short formulas: nothing to report
    "fx-good-rows": solution(chain(("$hc$", r"$= 6{,}626 \cdot 10^{-34}\,\text{J}\,\text{s}$"), ("", r"$\cdot 2{,}998 \cdot 10^{8}\,\text{m/s}$"), ("", r"$= 1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}$")),
                             chain((r"$E_\text{viol}$", r"$= \dfrac{hc}{\lambda}$"), ("", r"$= \dfrac{1{,}9865 \cdot 10^{-25}\,\text{J}\,\text{m}}{405 \cdot 10^{-9}\,\text{m}}$"), ("", r"$= 4{,}905 \cdot 10^{-19}\,\text{J}$"))),
    # a figure drawn on a picture file (scripts/figimage.py, work queue 24): the file loads, or it does not
    "fx-img-ok": '<svg viewBox="0 0 600 360" role="img" aria-label="Kuva."><image href="pics/fy2/fy2-4-lamp.webp" x="0" y="0" width="600" height="360" preserveAspectRatio="none"/></svg>',
    "fx-img-lost": '<svg viewBox="0 0 600 360" role="img" aria-label="Kuva."><image href="pics/fy2/ei-ole.webp" x="0" y="0" width="600" height="360" preserveAspectRatio="none"/></svg>',
    "fx-good-short": solution(r"<p>Likiarvo $E = hc/\lambda \approx 2{,}84\,\text{eV} \approx 2{,}8\,\text{eV}$ antaa saman tuloksen.</p>", chain(("$E$", r"$= 2{,}84\,\text{eV}$"))),
}


def main():
    base = (SITE / "fy8-2.html")
    if not base.is_file(): sys.exit("site/fy8-2.html is needed as the base page of the fixtures")
    page = base.read_text()
    tmp = pathlib.Path(tempfile.mkdtemp())
    try:
        for f in SITE.iterdir():
            if f.suffix != ".html" and not f.name.startswith("."): (tmp / f.name).symlink_to(f)   # styles, scripts, fonts, KaTeX
        for name, html in FIXTURES.items():
            (tmp / f"{name}.html").write_text(re.sub(r"(<main[^>]*>).*(</main>)", lambda m: f'{m.group(1)}<article class="inquiry"><section class="stage"><div class="activity act-theory">{html}</div></section></article>{m.group(2)}', page, count=1, flags=re.S))
        for width in (360, 390):
            for name in FIXTURES:
                r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), name, "--width", str(width), "--dir", str(tmp)], capture_output=True, text=True)
                out = r.stdout + r.stderr
                if name.startswith("fx-bad"):
                    expect(f"{name} at {width} px: a clipped formula fails the layout check", r.returncode == 1 and "clipped" in out, out)
                    expect(f"{name} at {width} px: the failure names the task, the step and the element", "at #fx-task-07 > details.solution" in out and 'step "Substitution"' in out, out)
                elif name == "fx-img-lost":
                    expect(f"{name} at {width} px: a picture that does not load fails the layout check", r.returncode == 1 and "svg-image" in out, out)
                elif name == "fx-img-ok":
                    expect(f"{name} at {width} px: a picture that loads gives no alarm", r.returncode == 0 and "svg-image" not in out, out)
                else:
                    expect(f"{name} at {width} px: formulas that fit give no alarm", r.returncode == 0 and "clipped" not in out, out)
        # the known rows live in one file per course (docs/clipped-formulas/<group>.tsv, work queue 5): a row in its own
        # file lets its formula pass, the same row in another course's file is refused
        r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fx-bad-hz", "--width", "360", "--dir", str(tmp)], capture_output=True, text=True)
        rows = [l.split("clipped or scrolling, not fully shown: ", 1)[1] for l in r.stdout.splitlines() if "clipped or scrolling" in l]
        known = tmp / "known"; known.mkdir()
        (known / "fx.tsv").write_text("# test\n" + "".join(f"fx-bad-hz\t{t}\n" for t in rows))
        r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fx-bad-hz", "--width", "360", "--dir", str(tmp)], capture_output=True, text=True, env={**os.environ, "CLIPPED_KNOWN": str(known)})
        expect("a known clipped formula in its course's file passes", bool(rows) and r.returncode == 0 and "docs/clipped-formulas/fx.tsv" in r.stdout, r.stdout + r.stderr)
        (known / "fx.tsv").rename(known / "FY4.tsv")
        r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fx-bad-hz", "--width", "360", "--dir", str(tmp)], capture_output=True, text=True, env={**os.environ, "CLIPPED_KNOWN": str(known)})
        expect("a known row in another course's file is refused", r.returncode != 0 and "belongs in fx.tsv" in r.stdout + r.stderr, r.stdout + r.stderr)
        # the header beside the tasks' side panel (teacher 2026-12-01): a real page with its header rules for the panel
        # (the block "the header and the path beside the panel" in templates/site.css) cut out fails the check at 1600 px,
        # the page as built passes
        css = (SITE / "site.css").read_text()
        cut = re.sub(r"  html\.tasks-split header\.top nav>a\{display:none\}.*?html\.tasks-split \.crumbs \.ch-arrows \.lbl\{display:none\}\n", "", css, flags=re.S)
        cut = re.sub(r"@media \(min-width:1100px\)\{\n  html\.tasks-split nav\.toc\.has-now\{.*?\n\}\n", "", cut, flags=re.S)   # the stage bar's compact form beside the panel too
        side = tmp / "side"; side.mkdir()
        for f in SITE.iterdir():
            if f.suffix != ".html" and f.name != "site.css" and not f.name.startswith("."): (side / f.name).symlink_to(f)
        (side / "fy8-2.html").write_text(page)
        for label, text in (("without the header rules", cut), ("as built", css)):
            (side / "site.css").write_text(text)
            r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fy8-2", "--width", "1600", "--dir", str(side)], capture_output=True, text=True)
            if label == "as built": expect("the side panel's header passes the layout check at 1600 px", r.returncode == 0 and "sidehead" not in r.stdout, r.stdout + r.stderr)
            else: expect("a header over the side panel fails the layout check at 1600 px", cut != css and r.returncode == 1 and "sidehead" in r.stdout, r.stdout + r.stderr)
        # the "Avaa isoksi" icon of a task card (work queue 0a2, audits FY1, FY6, FY7): with the old rule (the number row only as tall
        # as its text, the 40 px icon hanging below it) the icon covers the first line of the task text and "bigbtn" fails the page,
        # at a phone width, at 1280 px and in the tasks' side panel; the css as built passes
        old = css.replace(".ex-head:has(>.ex-big){position:relative;padding-right:3rem;min-height:40px}", ".ex-head:has(>.ex-big){position:relative;padding-right:3rem}")
        expect("the old icon rule is found in site.css", old != css)
        for width in (390, 1280):
            for label, text in (("old css", old), ("as built", css)):
                (side / "site.css").write_text(text)
                r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fy8-2", "--width", str(width), "--dir", str(side)], capture_output=True, text=True)
                if label == "as built": expect(f"the Avaa isoksi icon passes the layout check at {width} px", "bigbtn" not in r.stdout, r.stdout + r.stderr)
                else: expect(f"the Avaa isoksi icon over the task text fails the layout check at {width} px", r.returncode == 1 and "bigbtn" in r.stdout, r.stdout + r.stderr)
        # the self-assessment levels are one row on a phone (work queue 40.4): in two columns (the old grid) "sarow" fails the page at 390 px
        old = css.replace("grid-template-columns:repeat(5,minmax(0,1fr));gap:4px", "grid-template-columns:repeat(2,minmax(0,1fr));gap:4px")
        expect("the old self-assessment grid is found in site.css", old != css)
        for label, text in (("old css", old), ("as built", css)):
            (side / "site.css").write_text(text)
            r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "fy8-2", "--width", "390", "--dir", str(side)], capture_output=True, text=True)
            if label == "as built": expect("the self-assessment row passes the layout check at 390 px", "sarow" not in r.stdout, r.stdout + r.stderr)
            else: expect("the self-assessment levels in two rows fail the layout check at 390 px", r.returncode == 1 and "sarow" in r.stdout, r.stdout + r.stderr)
        # Näin opiskelet (teacher 2026-12-02, work queue 35): the groups of tips "When you are stuck" and "If you use AI" are cards with
        # space above, a heading a level above and larger than their items, closed on a phone. As built the page passes in fi and en
        # at 390 and 1280 px; with the group rules cut from site.css, or without the script that closes the groups on a phone, "study" fails
        grp = re.sub(r"\.study-group\{.*?\.study-group \.study-tips>li:nth-last-child\(-n\+1\)\{[^}]*\}\n", "", css, flags=re.S)
        expect("the group rules are found in site.css", grp != css and ".study-group{" in css and ".study-group{" not in grp)
        study = tmp / "study"; study.mkdir()
        for f in SITE.iterdir():
            if f.suffix != ".html" and f.name not in ("site.css", "en", "fi-easy") and not f.name.startswith("."): (study / f.name).symlink_to(f)
        (study / "en").mkdir()   # the English page links ../site.css
        for lang in ("", "en/"):
            src = SITE / (lang + "nain-opiskelet.html")
            if not src.is_file(): sys.exit(f"{src} is needed for the study page tests")
            html = src.read_text()
            nojs = re.sub(r"<script>\(function\(\)\{if\(!window\.matchMedia.*?</script>", "", html, flags=re.S)
            expect("the script that closes the groups is found in the study page", nojs != html and "<details class=\"study-group\"" in html)
            for width in (390, 1280):
                for label, css_, page_ in (("as built", css, html), ("without the group rules", grp, html), ("without the closing script", css, nojs)):
                    (study / "site.css").write_text(css_); (study / (lang + "nain-opiskelet.html")).write_text(page_)
                    r = subprocess.run([sys.executable, str(HERE / "check_layout.py"), "nain-opiskelet", "--width", str(width), "--dir", str(study / lang.rstrip("/"))], capture_output=True, text=True)
                    out = r.stdout + r.stderr
                    where = f"{lang or 'fi/'}nain-opiskelet at {width} px {label}"
                    if label == "as built": expect(f"the study page passes the layout check: {where}", r.returncode == 0 and not re.search(r"^\s+study\s", out, re.M), out)
                    elif label == "without the closing script" and width == 1280: expect(f"open groups on a wide window are fine: {where}", "open on a phone" not in out, out)
                    else: expect(f"the study page fails the layout check: {where}", r.returncode == 1 and re.search(r"^\s+study\s", out, re.M), out)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{len(failures)} FAILED: " + ", ".join(failures) if failures else "\nall check_layout tests passed")
    sys.exit(1 if failures else 0)


main()
