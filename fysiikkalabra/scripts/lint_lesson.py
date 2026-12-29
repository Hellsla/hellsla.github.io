"""Mechanical checks for a lesson folder, encoding the rules in CLAUDE.md and NOTES.md.

  python scripts/lint_lesson.py <id>            lint one lesson (folder found under content/fi/)
  python scripts/lint_lesson.py content/fi/FY3/fy3-3
  python scripts/lint_lesson.py --all           every lesson of content/fi/ (content/_gold is the reference, not a lesson)

Prints one line per finding, `ERROR file:line message` or `WARN file:line message`, and exits 1 when
there is at least one ERROR. Run it before any reviewer starts: everything it catches used to cost a review
round. When a new rule lands in NOTES.md, add the check here. The gate runs this too (`lint` check).

It also runs the lesson's `answers.py` when present (`python -I answers.py` prints a JSON object
{exercise id: numeric answer}) and compares every value with exercises/exercises.json within its tolerance, and
checks that `lesson-answers.py` (the numbers of the lesson text and inquiry.json, when there are any) runs.
"""
import json, math, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); from reviews import status as review_status
import courses, figimage, i18n, kaavat
import check_solutions as solution_rules
import physics_phrases
from courses import ROOT
UNITS = r"(?:N/kg|m/s²|m/s|km/h|kPa/°C|kPa|MPa|Pa|°C|K|N|kg|g|km|cm|mm|m|s|min|h|kJ|J|kW|W|dm³|l|Hz|%)"
NUM = r"[−-]?\d+(?:,\d+)?"


# The figure palette (NOTES.md §3): one meaning per colour in every lesson's figures.
PALETTE = {"#1f2933", "#6b7480", "#c9c2b2", "#e3dccb", "#ffffff", "#eef5f9", "#2f74b5", "#a9d1f0", "#d9b26a", "#e9c98a", "#f1dfb5",
           "#a97a35", "#8a5f22", "#e8590c", "#ffc078", "#c92a2a", "#f2a69c", "#1971c2", "#d0e6fb", "#8a96a3", "#c4ccd4", "#6c757d",
           "#b8622d", "#a5d8ff", "#4f8fbf", "#2b8a3e", "#b2f2bb", "#f6f1e6",
           "#7048e8"}   # momentum arrows, apart from velocity, force and acceleration (FY4, 2026-10-30)


# the bold first word of a chapter's opening question, in the three languages (teacher 2026-12-23: "Mikä määrää, …")
OPENING = r"\*\*(?:Miksi|Mikä|Miten|Why|What|How)\*\*"


class Lint:
    def __init__(self, folder):
        self.folder = folder; self.out = []; self.errors = 0; self.form_errors = 0
        try: self.state = review_status(folder)["state"]
        except Exception: self.state = "draft"
        try: self.ex_state = review_status(folder, "exercises")["state"]   # the exercise set is reviewed apart (README "Exercises")
        except Exception: self.ex_state = self.state

    def err(self, f, line, msg): self.errors += 1; self.out.append(f"ERROR {f}:{line} {msg}")
    def form(self, f, line, msg):
        """A human lesson-form rule (CLAUDE.md). An error for one lesson (the developer, the reviewers); in --all,
        legacy lessons written before the rule report it without failing CI until they are reworked."""
        self.form_errors += 1; self.err(f, line, msg)
    def warn(self, f, line, msg): self.out.append(f"WARN  {f}:{line} {msg}")
    def page(self, f, line, msg):
        """A lesson-page rule of 2026-10-26 (CLAUDE.md "Lesson page"). An error for a lesson being written or edited
        (its reviews are not current); a lesson reviewed before the rule reports it as a warning until it is next edited."""
        state = self.ex_state if f.startswith("exercises/") or f == "solutions.md" else self.state
        if state == "draft": self.err(f, line, msg)
        else: self.warn(f, line, msg + " (page rule 2026-10-26: fix when the lesson is next edited)")


def find_lesson(arg):
    p = pathlib.Path(arg)
    if p.is_dir(): return p.resolve()               # absolute, so answers.py is run from the right folder
    return courses.find_lesson(arg)


def sig_figs(s):
    """Significant figures of a Finnish number string: "4,0" -> 2, "77" -> 2, "300" -> 3, "0,20" -> 2."""
    s = s.lstrip("−-")
    digits = s.replace(",", "").lstrip("0")
    return len(digits) if digits else 1


def round_sf(x, n):
    if x == 0: return 0.0
    return float(f"{x:.{n}g}")


def fi_float(s): return float(s.replace("−", "-").replace(",", "."))


def strip_math_and_svg(text):
    """Blank out LaTeX and inline SVG so text rules do not fire inside them (keeps line numbers)."""
    def blank(m): return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"```(?:latex|kaavat)\n.*?```", blank, text, flags=re.S)
    text = re.sub(r"\$\$.*?\$\$", blank, text, flags=re.S)
    text = re.sub(r"\$[^$\n]+?\$", blank, text)
    text = re.sub(r"<svg.*?</svg>", blank, text, flags=re.S)
    return text


def math_fragments(text):
    """(line, LaTeX, display) for every formula. A label inside a figure (foreignObject) counts as display: it sits
    alone in its box, so a full-size \\dfrac there does not break a line of text."""
    text = kaavat.as_display(re.sub(r"```latex\n(.*?)```", lambda m: "$$" + m.group(1) + "$$", text, flags=re.S), names=False)
    figs = [(m.start(), m.end()) for m in re.finditer(r"<foreignObject.*?</foreignObject>", text, re.S)]
    for m in re.finditer(r"\$\$(.*?)\$\$|\$([^$\n]+?)\$", text, re.S):
        line = text.count("\n", 0, m.start()) + 1
        yield line, (m.group(1) if m.group(1) is not None else m.group(2)), m.group(1) is not None or any(a <= m.start() < b for a, b in figs)


# a number and its unit on one line: newtons, pascals, lengths, amounts, compound units (m/s, m²) too (teacher 2026-11-01, "jatkossa näin")
PLAIN_QTY = re.compile(r"(?<![\w,.])\d+(?:[ ,.]\d+)*[ \u00a0]?(?:%|(?:[kMGTm]?(?:Wh|W|J|N|Pa|V|A|Hz)|snt|€|kg|g|t|km|cm|mm|m|min|h|s|l|°C|K|ppm|mol)(?:/[a-zA-Z]+)?[²³]?(?!\w))")


def check_plain_quantities(L, name, text):
    """A number with its unit is maths everywhere a student reads (teacher 2026-10-28, "kaikki LaTeXilla"; NOTES 1):
    $80\\,\\text{W}$, $4{,}0\\,\\%$. Only aria-labels (inside SVG) stay plain."""
    plain = strip_math_and_svg(text)
    plain = re.sub(r'aria-label="[^"]*"', "", plain)
    for i, line in enumerate(plain.splitlines(), 1):
        m = PLAIN_QTY.search(line)
        if m: L.page(name, i, f"number with its unit in plain text: \"{m.group(0)}\"; write it as maths (NOTES 1, teacher 2026-10-28)")


def check_text_rules(L, name, text):
    """Rules that apply to every Finnish prose file (lesson.md, solutions.md, sim-spec.md)."""
    plain = strip_math_and_svg(text)
    for i, line in enumerate(plain.splitlines(), 1):
        if re.search(r"\d\.\d", line) and not re.search(r"\b(v\d|\d\.\d\.\d)", line):
            L.err(name, i, "decimal point in Finnish text; use a decimal comma (NOTES 1.4)")
        if re.search(rf"\d{UNITS}(?![a-zA-Z³²/])", line) and re.search(r"\d(N|kg|kPa|Pa|J|W|K)\b", line):
            L.err(name, i, "number glued to its unit; write a space: 40 N (CLAUDE.md conventions)")
        if re.search(r"\b(\d+ (?:N|kg|m|s|J|W|K|°C|Pa|kPa|cm)) (voimalla|matka|matkan|nousu|nousun|lasku|painolla|massalla|paineessa|lämpötilassa)\b", line):
            L.warn(name, i, "inflect the unit (80 N:n voimalla) or use a nominative sentence (NOTES 2, Finnish)")
        if re.search(r"astet?ta?\b[^.\n]{0,40}absoluuttis", line) or re.search(r"\d+ astetta\b[^.\n]{0,20}\bK\b", line):
            L.warn(name, i, "kelvins are not 'asteita'; write 'kelviniä' (fy3-3 lesson rule)")
        if "pitää painoa paikallaan" in line or "painoa paikallaan" in line:
            L.warn(name, i, "'paino' is a force; say 'kappaletta' (NOTES 2, Finnish)")
        if re.search(r"\\\(|\\\[", line):
            L.err(name, i, "\\( \\) and \\[ \\] are not rendered; use $ and $$ (NOTES 1)")


def check_list_start(L, name, text):
    """A list straight under a paragraph line is not a list in Markdown: it renders as one run-on paragraph with
    literal hyphens or numbers (visual audit 2026-10-31, fy1-8). A blank line must come before the first item."""
    lines, fence = text.split("\n"), False
    for i in range(1, len(lines)):
        if lines[i].startswith("```"): fence = not fence
        if fence: continue
        prev = lines[i - 1]
        if re.match(r"(- |\* |\d+\. )", lines[i]) and prev.strip() and not re.match(r"\s*(- |\* |\d+\. |#|<|\||```)", prev) and not prev.startswith((" ", "\t")):
            L.warn(name, i + 1, "a list straight under a paragraph renders as one run-on paragraph; put a blank line before the first item (visual audit 2026-10-31)")


def check_math(L, name, text):
    for line, frag, display in math_fragments(text):
        if re.search(r"(?<![{,])\d,\d", frag):
            L.err(name, line, "decimal comma inside math must be {,} (NOTES 1.4): " + frag[:60])
        if "\\text{l}" in frag:
            L.err(name, line, "\\text{l} looks like the digit 1 in KaTeX; write the litre as \\textsf{l} (NOTES 1)")
        if re.search(r"\\text\{[^}]*·", frag):
            L.err(name, line, "· inside \\text{} breaks KaTeX; write \\text{mol}\\cdot\\text{K} (NOTES 1): " + frag[:60])
        if re.search(r"\\(si|SI|unit)\b|\\newcommand", frag):
            L.err(name, line, "siunitx and \\newcommand do not work in KaTeX (NOTES 1.10)")
        if re.search(r"\\times\b|×|\\div\b|÷", frag):
            L.page(name, line, "multiplication is \\cdot and a written division a colon : (teacher 2026-10-28, NOTES 1): " + frag[:60])
        if re.search(r"[\t\x08\x0c\r]", frag):
            L.err(name, line, "a control character in maths: a backslash was eaten by an escape (\\t, \\f, \\b in Python or JSON); write \\frac, \\text, \\beta (2026-10-30, fy4-13): " + repr(frag[:40]))
        if re.search(r"\\vec\{|\\mathbf\{[A-Za-z]\}", frag):
            L.page(name, line, "a vector is written with an overline, \\overline{F} (teacher 2026-10-29, project rule 14): " + frag[:60])
        if re.search(r"(?<!\\)\*", frag):
            L.warn(name, line, "use \\cdot for multiplication, not * (NOTES 1.5)")
        if not display and "\\dfrac" in frag and name != "solutions.md":   # a solution line is a calculation of its own, a full-size fraction reads best there
            L.warn(name, line, "inline \\dfrac breaks the line; use \\tfrac or display math (NOTES 1)")
        if re.search(r"\d\s(?:N|kg|m|s|J|W|K|Pa)\b", frag) and "\\text" not in frag and "\\mathrm" not in frag:
            L.warn(name, line, "units in math go in \\text{} after \\, (NOTES 1.3): " + frag[:60])
    # an odd number of single dollars on a line means an inline formula is unbalanced or spans lines
    for i, line in enumerate(text.splitlines(), 1):
        if line.count("$") % 2 == 1 and "$$" not in line:
            L.err(name, i, "unbalanced $ on this line (inline math must stay on one line, NOTES 1.2)")


def section(text, name):
    """Body of `## name` up to the next `## ` heading, and its first line number."""
    m = re.search(rf"^## {name}[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    return (m.group(1), text.count("\n", 0, m.start()) + 1) if m else ("", 1)


def first_row_has_numbers(frag):
    """True when the first row of a display calculation already has substituted values, i.e. numbers with units
    (rule: symbols first). Constants such as \\frac{1}{2} or 273,15 in a symbolic formula, and sub- and superscripts
    (T_1, m^3, P_\\text{seinä}), do not count."""
    body = re.sub(r"\\begin\{aligned\}|\\end\{aligned\}", "", frag).strip()
    first = re.split(r"\\\\", body)[0]
    if "=" not in first: return False
    first = re.sub(r"[_^]\\(?:text|mathrm|textsf)\{[^}]*\}|[_^]\{[^}]*\}|[_^]\w", "", first)
    has_digit = re.search(r"\d", first)
    has_unit = re.search(r"\\(?:text|textsf|mathrm)\{|\\%|\{\}\^\\circ", first)
    return bool(has_digit and has_unit)


def house_tints(colours):
    """The colours of a house-style figure (scripts/figstyle.py) that are a palette colour darkened towards black or
    lightened towards white (its outlines and shading): not new colours."""
    rgb = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    out = set()
    for c in colours:
        x = rgb(c)
        for p in PALETTE:
            q = rgb(p)
            for end in ((0, 0, 0), (255, 255, 255)):
                ts = [(xi - qi) / (ei - qi) for xi, qi, ei in zip(x, q, end) if ei != qi]
                if ts and all(-0.02 <= t <= 1 for t in ts) and max(ts) - min(ts) < 0.04: out.add(c)
    return out


def check_figures(L, text):
    """Figures as textbook illustrations (CLAUDE.md "Lesson page" 9, NOTES.md §3): text at least 24 px in the 600-unit
    figure, colours from the figure palette, not a monochrome currentColor sketch."""
    for m in re.finditer(r"<svg\b.*?</svg>", text, flags=re.S):
        svg, line = m.group(0), text.count("\n", 0, m.start()) + 1
        sizes = [float(x) for x in re.findall(r"font-size[:=]\s*\"?(\d+(?:\.\d+)?)", svg)]
        if sizes and min(sizes) < 24: L.page("lesson.md", line, f"figure text at {min(sizes):g} px; use 24 px or more so it reads at 13 px on a 360 px phone (NOTES 3)")
        for t in re.finditer(r"<text\b[^>]*>(.*?)</text>", svg, flags=re.S):
            L.page("lesson.md", line + svg.count("\n", 0, t.start()), f"figure label in <text>: every label in a figure is LaTeX in a fig-tex foreignObject, words as \\text{{}} (teacher's rule 2026-10-26, NOTES 3): {re.sub(r'<[^>]+>', '', t.group(1)).strip()[:40]}")
        if re.search(r"<image\s", re.sub(r"\"[^\"]*\"|<(title|desc)\b.*?</\1>|<!--.*?-->", "", svg, flags=re.S)): continue                  # a picture as the figure's base (scripts/figimage.py, work queue 24): drawn in colour, not a monochrome sketch; its labels were checked above. Anywhere in the SVG: a long alt text before the tag must not hide it (work queue 32)
        colours = {c.lower() for c in re.findall(r"#[0-9a-fA-F]{6}\b", svg)}
        if not colours: L.page("lesson.md", line, "monochrome figure (currentColor only): draw it as a textbook illustration with the figure palette, materials you can recognise and colour that carries meaning (NOTES 3)")
        elif colours - PALETTE - (house_tints(colours) if 'data-style="house"' in svg[:400] else set()):
            L.warn("lesson.md", line, f"colours outside the figure palette: {', '.join(sorted(colours - PALETTE - (house_tints(colours) if 'data-style=\"house\"' in svg[:400] else set())))} (NOTES 3)")


def check_lesson_form(L, text):
    """Human decisions on lesson form (CLAUDE.md, NOTES.md section 4)."""
    for name in ("Ydinajatus", "Kaava"):
        body, line = section(text, name)
        if body and "<svg" not in body:
            L.form("lesson.md", line, f"no figure in ## {name}: every lesson has an inline SVG in Ydinajatus and in Kaava (CLAUDE.md, human rule 1)")
    for m in re.finditer(r"(?:^|\n\n)([^\n<`#|>-][^\n]+)", text):
        words = len(m.group(1).split())
        if words > 130:
            L.warn("lesson.md", text.count("\n", 0, m.start(1)) + 1, f"paragraph of {words} words; keep paragraphs under about 120 words and add a figure or a list (human rule 1)")
    for m in re.finditer(r"^## (Ydinajatus|Yleinen virhekäsitys)[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.S | re.M):
        prose = re.sub(r"<svg\b.*?</svg>|\$\$.*?\$\$|```.*?```", "", m.group(2), flags=re.S)
        words, paras = len(prose.split()), len([p for p in re.split(r"\n\s*\n", prose) if p.strip() and not p.lstrip().startswith(("<", "|", "#"))])
        if words > 320 and "\n### " not in m.group(2):
            L.warn("lesson.md", text.count("\n", 0, m.start()) + 1, f"## {m.group(1)}: {words} words in {paras} paragraphs without a ### subheading; give each main idea a short subheading that names it (NOTES 8, teacher 2026-10-27)")
    body, line = section(text, "Esimerkki")
    if body:
        stages = body.count("<!-- vaihe -->"); most = 8 if "equations" in solution_rules.fbd_plan(L.folder.name) else 7   # + Voimakuvio
        if not 3 <= stages <= most:
            L.form("lesson.md", line, f"worked example has {stages} stages; write the {most} stages of check_solutions.py separated by `<!-- vaihe -->` lines (human rule 4)")
        start = text.find(body)
        for i, st in enumerate(body.split("<!-- vaihe -->")[1:]):
            check_step_paragraphs(L, "lesson.md", text, start + body.find(st), st, asked=i == 0)
        for m in re.finditer(r"```latex\n(.*?)```|\$\$(.*?)\$\$", body, flags=re.S):
            frag = m.group(1) or m.group(2)
            if first_row_has_numbers(frag):
                L.form("lesson.md", text.count("\n", 0, start + m.start()) + 1,
                      "worked example substitutes before solving: the first row of a calculation must be the formula solved for the unknown in symbols, numbers with units come on the next row (human rule 2): " + frag.strip()[:60])



STEP_WORDS = 60
ASKED = re.compile(r"(?<=[.!?:;]\s)(?:Kysytään|Kysytty|You are asked|We are asked|Asked)\b")


def check_step_paragraphs(L, name, text, start, body, asked=False):
    """One thing per paragraph in a worked-example stage or a solution step (work queue 8c, teacher 2026-11-13; NOTES.md
    §3 "Paragraphs in stages and steps"): a warning for a paragraph of more than about 60 words, formulas counted as one
    word, and (`asked`: the stage Tunnetut ja kysytty) for the asked quantity in the middle of a paragraph instead of last on
    its own line."""
    pos = start
    for para in re.split(r"\n[ \t]*\n", body):
        at = text.find(para, pos); pos = at + len(para) if at >= 0 else pos
        line = text.count("\n", 0, max(at, start)) + 1
        p = para.strip()
        if not p or p.startswith(("```", "<", "|", "#", "- ", "$$")): continue
        prose = re.sub(r"```.*?```|\$\$.*?\$\$", " ", p, flags=re.S)
        words = len(re.sub(r"\$[^$]*\$", " X ", prose).split())
        if words > STEP_WORDS:
            L.warn(name, line, f"a paragraph of {words} words in a stage or solution step; one thing per paragraph (about {STEP_WORDS} words at most): the given values as a list or a paragraph of their own, each remark its own paragraph, the asked quantity last on its own line (NOTES 3, work queue 8c)")
        if asked and ASKED.search(re.sub(r"\$[^$]*\$", "X", prose)):
            L.warn(name, line, "the asked quantity is in the middle of a paragraph; put it last on a line of its own (NOTES 3, work queue 8c)")


def check_lesson_md(L, folder):
    f = folder / "lesson.md"
    if not f.exists(): L.err("lesson.md", 1, "missing"); return
    text = f.read_text()
    if not re.search(rf"^> {OPENING}", text, re.M):
        L.warn("lesson.md", 3, "no motivating question (`> **Miksi** ...` or `> **Mikä** ...`) like the gold lesson")
    if not re.search(rf'^> {OPENING}[^\n]*\n\n<svg\b[^>]*data-fig="hero"', text, re.M):   # every chapter opens with one (teacher 2026-10-29)
        L.err("lesson.md", 3, "no opening illustration right under the opening question: draw it with H.hero(...) (scripts/herolib.py) in figures.py and place `<svg data-fig=\"hero\"></svg>` under the question (NOTES 3 \"Opening illustration\")")
    for h in ("Ydinajatus", "Kaava", "Esimerkki", "Yleinen virhekäsitys", "Tiivistelmä"):
        if not re.search(rf"^## {h}", text, re.M): L.warn("lesson.md", 1, f"no '## {h}' section (gold structure)")
    if "$$" not in text and "```latex" not in text and "```kaavat" not in text:
        L.warn("lesson.md", 1, "no display formula; every formula appears once in display LaTeX (CLAUDE.md)")
    check_text_rules(L, "lesson.md", text)
    check_list_start(L, "lesson.md", text)
    check_plain_quantities(L, "lesson.md", text)
    for jf in ("inquiry.json", "exit-ticket.json", "exercises/exercises.json"):
        f = courses.lesson_file(folder, jf) if "/" not in jf else folder / jf
        if f.exists(): check_plain_quantities(L, jf, f.read_text())
    f = courses.lesson_file(folder, "inquiry.json")
    if f.exists():   # the page template says which exercises are core (lang lesson.exercise_path); a chapter's own text must not contradict it (teacher 2026-10-31)
        src = f.read_text()
        for m in re.finditer(r"Taso 1 riittää|[Tt]asot 2 ja 3 (?:ovat vapaaehtoisia|ovat syventäviä|syventävät)|Level 1 is enough", src):
            L.err("inquiry.json", src.count("\n", 0, m.start()) + 1, f"\"{m.group(0)}\": the template already says which exercises are core (two of level 1 and two of level 2); do not set a level policy in the chapter")
    check_math(L, "lesson.md", text)
    check_lesson_form(L, text)
    check_figures(L, text)
    m = re.search(r"^## Kaava\s*$", text, re.M)
    if m: L.page("lesson.md", text.count("\n", 0, m.start()) + 1, "name the formula section after its law, `## Kaava: Lämpömäärä` (the page shows the name; inquiry.json keeps \"Kaava\")")
    for m in re.finditer(r"lähtölip|herätä kiinnostus", text, re.I):
        L.err("lesson.md", text.count("\n", 0, m.start()) + 1, f"\"{m.group(0)}\": the page says Exit ticket and Pohdinta (2026-10-26)")
    for m in re.finditer(r"\|[^\n]*\|", text):
        cells = [c.strip() for c in m.group(0).strip("|").split("|")]
        if any(len(c) > 22 for c in cells) and m.group(0).count("|") > 2 and "---" not in m.group(0):
            L.warn("lesson.md", text.count("\n", 0, m.start()) + 1, "long table cell; wide tables scroll on a phone, keep header cells short (NOTES 1)")
            break


def numbers_with_units(text):
    """Finnish numbers that carry a unit in a task text, e.g. '4,0 kg', '77 K', '−173 °C'."""
    plain = [m.group(1) for m in re.finditer(rf"({NUM})\s?{UNITS}(?![a-zA-Zäö])", text)]
    # coefficients written as "9,0 · 10⁻⁶ 1/K": the mantissa carries the significant figures
    coeff = [m.group(1) for m in re.finditer(rf"({NUM})\s?·\s?10[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+\s?(?:1/K|{UNITS})", text)]
    return plain + coeff


def exercise_choice_errors(e):
    """A multiple-choice exercise (teacher 2026-11-04): 3–5 options, exactly one correct, every option with feedback
    that names the reasoning (a wrong one: the misconception behind it); its `answer` is the correct option's text, so
    the Vastaus box and the written-task rules (solutions.md Kysytty · Periaate · Mallivastaus) apply. Since 2026-11-05
    (teacher, YO skills) also: options drawn as figures, a two-stage task (`reasons`: the reason for the answer),
    true-or-false `statements` and an `order` task; docs/exercise-types.md."""
    kinds = [k for k in ("choices", "statements", "order") if k in e]
    if len(kinds) > 1: return [f"one answer form per task: {' or '.join(kinds)}"]
    out = ["unit: empty in a multiple-choice task"] if e.get("unit") else []
    if "statements" in e: return out + statement_errors(e)
    if "order" in e: return out + order_errors(e)
    out += option_errors(e.get("choices"), "choices")
    right = [c for c in e.get("choices") or [] if isinstance(c, dict) and c.get("correct") is True]
    if len(right) == 1 and e.get("answer") != right[0].get("text"): out.append("answer: the correct option's text, word for word")
    return out + reason_errors(e)


def reason_errors(e):
    """The second stage of a two-stage task, after a multiple choice or a number: the reason for the answer."""
    out = option_errors(e["reasons"], "reasons") if "reasons" in e else []   # teacher 2026-11-05
    if "reason_prompt" in e and "reasons" not in e: out.append("reason_prompt: only with reasons")
    return out


def option_errors(ch, key):
    """3–5 options, each with a text and its own feedback, exactly one correct; an option may be a figure by its id
    (a graph or a force diagram to choose, teacher 2026-11-05)."""
    if not isinstance(ch, list) or not 3 <= len(ch) <= 5: return [f"{key}: 3–5 options"]
    out = []
    for i, c in enumerate(ch):
        if not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"].strip()): out.append(f"{key}[{i}].text: a text is required")
        elif not (isinstance(c.get("feedback"), str) and c["feedback"].strip()): out.append(f"{key}[{i}].feedback: every option needs its own feedback")
        if isinstance(c, dict) and set(c) - {"text", "feedback", "correct", "figure"}: out.append(f"{key}[{i}]: keys are text, feedback, correct, figure")
    if len([c for c in ch if isinstance(c, dict) and c.get("correct") is True]) != 1: out.append(f"{key}: exactly one option has \"correct\": true")
    return out


def written_answer(e):
    return [] if isinstance(e.get("answer"), str) and e["answer"].strip() else ["answer: the right answers in words (the Vastaus box)"]


def statement_errors(e):
    """True-or-false statements (teacher 2026-11-05): 3–6 statements about one phenomenon, each with "true" (a boolean)
    and feedback that gives the reason; at least one true and one false, so marking all alike never passes."""
    st = e["statements"]
    if not isinstance(st, list) or not 3 <= len(st) <= 6: return ["statements: 3–6 statements"]
    out = []
    for i, c in enumerate(st):
        if not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"].strip()): out.append(f"statements[{i}].text: a text is required"); continue
        if not isinstance(c.get("true"), bool): out.append(f"statements[{i}].true: true or false")
        if not (isinstance(c.get("feedback"), str) and c["feedback"].strip()): out.append(f"statements[{i}].feedback: every statement needs its reason")
        if set(c) - {"text", "true", "feedback"}: out.append(f"statements[{i}]: keys are text, true, feedback")
    truths = {c.get("true") for c in st if isinstance(c, dict)}
    if truths != {True, False}: out.append("statements: at least one true and one false")
    return out + written_answer(e)


def order_errors(e):
    """Putting items in order (teacher 2026-11-05): 3–6 items written in the correct order (the page shuffles them),
    each a text and optionally a figure; the prompt names the quantity and the direction ("pienimmästä suurimpaan")."""
    od = e["order"]
    if not isinstance(od, list) or not 3 <= len(od) <= 6: return ["order: 3–6 items"]
    out = []
    for i, c in enumerate(od):
        if not (isinstance(c, dict) and isinstance(c.get("text"), str) and c["text"].strip()): out.append(f"order[{i}].text: a text is required")
        elif set(c) - {"text", "figure"}: out.append(f"order[{i}]: keys are text, figure")
    if not (isinstance(e.get("prompt"), str) and e["prompt"].strip()): out.append("prompt: names the quantity and the direction of the order")
    return out + written_answer(e)


DATA_NUM = re.compile(r"[−-]?\d+(?:\.\d+)?")


def data_errors(d):
    """An exercise's data table ("data", teacher 2026-11-04): {"caption", "columns", "rows"}; a numeric cell is a
    string with a decimal point ("2.50", trailing zeros kept: they are the significant figures) that build.py shows
    with the page language's decimal sign, so every language has the same data."""
    if not isinstance(d, dict) or set(d) - {"caption", "columns", "rows"}: return ["{\"caption\", \"columns\", \"rows\"}"]
    cols, rows = d.get("columns"), d.get("rows")
    if not (isinstance(cols, list) and len(cols) >= 2 and all(isinstance(h, str) and h.strip() for h in cols)): return ["columns: at least two heads, as texts"]
    if not (isinstance(rows, list) and len(rows) >= 2): return ["rows: at least two rows"]
    out = []
    for i, r in enumerate(rows):
        if not (isinstance(r, list) and len(r) == len(cols)): out.append(f"rows[{i}]: {len(cols)} cells, one per column"); continue
        for j, x in enumerate(r):
            if not isinstance(x, str): out.append(f"rows[{i}][{j}]: a string (\"2.50\"), so trailing zeros are kept")
            elif re.fullmatch(r"[−-]?\d+,\d+", x): out.append(f"rows[{i}][{j}]: write {x} with a decimal point; the page shows the comma")
    for h in cols:
        if re.search(r"\d\.\d", re.sub(r"\$[^$]*\$", "", h)): out.append(f"columns: decimal point in {h!r}")
    return out


def check_exercises(L, folder):
    f = courses.lesson_file(folder, "exercises.json")
    if not f.exists(): L.err("exercises.json", 1, "missing"); return {}
    try: ex = json.loads(f.read_text())
    except json.JSONDecodeError as e: L.err("exercises.json", e.lineno, f"invalid JSON: {e.msg}"); return {}
    raw = f.read_text()
    lid = folder.name
    c = courses.course(courses.course_of(lid))
    want = c["exercise_levels"]   # the least per level: 5/4/3 unless the course config says otherwise (teacher 2026-11-04: at least, not exactly)
    answers = {}
    if set(ex) - set(want): L.err("exercises.json", 1, f"unknown keys {sorted(set(ex) - set(want))}: the exercise set has level1, level2, level3")
    total = sum(len(ex.get(lvl, [])) for lvl in want)
    if total < c["exercise_total"]: L.err("exercises.json", 1, f"{total} tasks in all, the course asks for at least {c['exercise_total']} (curriculum.json exercise_total)")
    if total > courses.MAX_EXERCISES: L.err("exercises.json", 1, f"{total} tasks, more than {courses.MAX_EXERCISES}: split the chapter's practice or cut weak tasks")
    for lvl, n in want.items():
        items = ex.get(lvl, [])
        if len(items) < n: L.err("exercises.json", 1, f"{lvl} has {len(items)} tasks, at least {n} expected (CLAUDE.md exercise levels, curriculum.json exercise_levels)")
        ids = [e.get("id") for e in items]
        for d in sorted({i for i in ids if ids.count(i) > 1}): L.err("exercises.json", 1, f"id {d} twice")
        for e in items:
            eid = e.get("id", "?")
            line = raw.count("\n", 0, raw.find(f'"{eid}"')) + 1 if eid in raw else 1
            for k in ("id", "level", "text", "answer", "unit", "tolerance"):
                if k not in e: L.err("exercises.json", line, f"{eid}: missing {k}")
            if not str(eid).startswith(f"{lid}-L{lvl[-1]}-"): L.err("exercises.json", line, f"id {eid} does not match {lid}-L{lvl[-1]}-NN")
            if e.get("level") != int(lvl[-1]): L.err("exercises.json", line, f"{eid}: level field is {e.get('level')}, in {lvl}")
            if "fbd" in e and e["fbd"] not in ("identify", "select", "error", "draw", "equations"):
                L.err("exercises.json", line, f"{eid}: fbd is one of identify, select, error, draw, equations (docs/force-diagrams.md)")
            if e.get("fbd") == "draw" and not e.get("model_figure"): L.err("exercises.json", line, f"{eid}: a drawing task shows its model diagram in the solution (\"model_figure\": \"<id>\")")
            for k in e.get("kind", []) if isinstance(e.get("kind", []), list) else [None]:
                if k not in courses.EXERCISE_KINDS: L.err("exercises.json", line, f"{eid}: kind is a list of {', '.join(courses.EXERCISE_KINDS)}")
            if "choices" in e or "statements" in e or "order" in e:
                for msg in exercise_choice_errors(e): L.err("exercises.json", line, f"{eid}: {msg}")
            elif "reasons" in e or "reason_prompt" in e:
                for msg in reason_errors(e): L.err("exercises.json", line, f"{eid}: {msg}")
            import inquiry
            if inquiry.unit_error(e.get("unit")): L.err("exercises.json", line, f"{eid}: unit: {inquiry.unit_error(e['unit'])}")
            if "data" in e:
                for msg in data_errors(e["data"]): L.err("exercises.json", line, f"{eid}: data: {msg}")
            tol = e.get("tolerance")
            if not isinstance(tol, (int, float)) or tol <= 0: L.err("exercises.json", line, f"{eid}: tolerance must be a positive number")
            text = e.get("text", "")
            if re.search(r"\d\.\d", re.sub(r"\$[^$]*\$", "", text)): L.err("exercises.json", line, f"{eid}: decimal point in task text; use a comma")
            ans = e.get("answer")
            if isinstance(ans, str) and re.fullmatch(r"[−-]?\d+,\d+", ans.strip()):
                L.err("exercises.json", line, f"{eid}: numeric answer written as a string with a comma; JSON uses a number with a decimal point")
            if isinstance(ans, (int, float)) and isinstance(tol, (int, float)) and tol > 0:
                answers[eid] = (ans, tol)
                data = [d for d in numbers_with_units(text) if fi_float(d) != 0]   # 0 °C is a reference point, not a datum
                if data:
                    sf = min(sig_figs(d) for d in data)
                    if sf <= 1:
                        L.warn("exercises.json", line, f"{eid}: a datum has 1 significant figure ({[d for d in data if sig_figs(d) <= 1]}); write 4,0 instead of 4 so the answer can have 2 sf")
                    else:
                        r = round_sf(ans, sf)
                        if ans != 0 and abs(r - ans) > tol * abs(ans):
                            need = abs(r - ans) / abs(ans)
                            L.err("exercises.json", line,
                                  f"{eid}: data has {sf} significant figures, a student rounding to {sf} sf answers {r:g}, which is {need:.1%} from {ans:g} (tolerance {tol:g}); raise tolerance to at least {need + 0.005:.2f} or ask for a whole number (NOTES 2, numbers)")
                        if sig_figs(str(ans).replace(".", ",").rstrip("0").rstrip(",") or "0") > sf + 1 and not float(ans).is_integer():
                            L.warn("exercises.json", line, f"{eid}: answer {ans:g} has more significant figures than the data ({sf} sf)")
    return answers


def latex_plain(s):
    """A LaTeX answer as the plain number it shows: $-3{,}50\\,\\text{kJ}$ -> −3,50 kJ."""
    s = s.replace("$", "").replace("{,}", ",").replace("\\,", " ").replace("\\ ", " ").replace("\\approx", "")
    return re.sub(r"(?<=\*\*)(:?\s*)-", r"\1−", s)


def check_solutions(L, folder, answers):
    f = courses.lesson_file(folder, "solutions.md")
    if not f.exists(): L.err("solutions.md", 1, "missing"); return
    text = f.read_text()
    check_text_rules(L, "solutions.md", text)
    check_plain_quantities(L, "solutions.md", text)
    check_math(L, "solutions.md", text)
    blocks = re.split(r"^## ", text, flags=re.M)[1:]
    seen = {}
    units = answer_units(folder)
    for b in blocks:
        head, _, body = b.partition("\n")
        eid = head.strip()
        start = text.find(f"## {eid}")
        line = text.count("\n", 0, start) + 1
        seen[eid] = body
        for st in re.finditer(r"^\*\*[^*\n]+:\*\*.*?(?=^\*\*[^*\n]+:\*\*|\Z)", body, flags=re.S | re.M):
            check_step_paragraphs(L, "solutions.md", text, start + len(head) + 1 + st.start(), st.group(0))
        for lab in ("Kaava", "Sijoitus"):
            k = re.search(rf"\*\*{lab}:?\*\*:?(.*?)(?=\n\*\*|\Z)", body, re.S)   # the step runs to the next label: a display $$ block on the next line counts
            if k and "$" not in k.group(1):
                L.page("solutions.md", line, f"{eid}: the {lab} step is plain text; write the calculation in LaTeX, $p = \\dfrac{{F}}{{A}}$ (teacher's rule 2026-10-26, NOTES 1)")
        body = tex_plain(body)
        k = re.search(r"\*\*Kaava:?\*\*:?([^\n]*)", body)
        if k and "=" not in k.group(1):
            L.form("solutions.md", line, f"{eid}: the Kaava step must end with the formula solved for the unknown in symbols (human rule 2)")
        elif k and re.search(r"=[^=]*\d[,.]?\d*\s?(?:" + UNITS[3:-1] + r")\b", k.group(1).split(",")[-1]) and "Sijoitus" in body:
            L.warn("solutions.md", line, f"{eid}: numbers with units in the Kaava step; keep Kaava symbolic and put the numbers in Sijoitus (human rule 2)")
        words = len(body.split())
        if words > 260: L.warn("solutions.md", line, f"{eid}: {words} words; a complete solution is about 100–220 words, put long reasoning in Periaate and Järkevyys, not in Sijoitus")
        bad_unit = answer_unit_mismatch(units.get(eid), seen[eid])
        if bad_unit: L.err("solutions.md", line, f"{eid}: exercises.json unit '{units[eid]}' but the Vastaus gives {bad_unit} (2026-11-03, fy5-2)")
        m = re.search(r"\*\*Vastaus:?\*\*:?\s*([−-]?\d[\d\s]*(?:,\d+)?)(?:\s*(?:\\cdot|·|\\times|×)\s*10\^\{?([−-]?\d+)\}?)?", latex_plain(body))
        if m and eid in answers:
            ans, tol = answers[eid]
            try: got = fi_float(m.group(1).replace(" ", ""))
            except ValueError: continue
            sci = False
            if m.group(2):                                  # "−2,6 · 10²": the answer rounded to the mantissa's significant figures (audit 2026-11-03)
                full = got * 10 ** int(m.group(2).replace("−", "-")); digits = len(re.sub(r"\D", "", m.group(1)).lstrip("0")) or 1
                sci = ans != 0 and math.isclose(full, float(f"{ans:.{digits}g}"), rel_tol=1e-9)   # else the answer box takes the mantissa (fy3-10)
            if not sci and abs(got - ans) > max(tol, 0.005) * max(1, abs(ans)):
                L.err("solutions.md", line, f"{eid}: Vastaus {m.group(1).strip()} does not match exercises.json answer {ans:g}")


SI_UNITS = set("m s kg g N J W Pa K A V Hz Nm kN kJ kW kPa MJ MW GW GJ km cm mm h min t".split())


def answer_units(folder):
    """{exercise id: unit} of exercises.json."""
    f = courses.lesson_file(folder, "exercises.json")
    if not f.exists(): return {}
    try: return {e["id"]: str(e.get("unit", "")).strip() for items in json.loads(f.read_text()).values() for e in items}
    except (ValueError, KeyError, TypeError, AttributeError): return {}


def answer_unit_mismatch(unit, body):
    """The unit the solution's answer is written in, when it is a plain SI unit and not the exercise's own unit
    (a task rewritten to ask for a force kept "unit": "m": fy5-2 L1-01, 2026-11-03); None when they agree or cannot be told."""
    if unit not in SI_UNITS: return None
    m = re.search(r"\*\*(?:Vastaus|Answer):?\*\*:?\s*(.*?)(?=\n\*\*|\Z)", body, re.S)
    first = m and re.match(r"[^$]*\$([^$]*)\$", m.group(1))
    k = first and re.search(r"\d(?:[\d\s]|\{,\}|\.)*\\,\\text\{([A-Za-z]+)\}", first.group(1))
    return k.group(1) if k and k.group(1) in SI_UNITS and k.group(1) != unit else None


def tex_plain(text):
    """A solution in LaTeX read as the plain text the older checks expect: '$930\\,\\text{kPa}$' -> '930 kPa'."""
    def one(m):
        t = m.group(1) if m.group(1) is not None else m.group(2)
        t = re.sub(r"\\(?:text|mathrm|textsf)\{([^{}]*)\}", r"\1", t)
        t = t.replace("{,}", ",").replace("\\,", " ").replace("\\;", " ").replace("\\ ", " ").replace("\\cdot", "·").replace("\\approx", "≈")
        t = re.sub(r"\\[a-zA-Z]+", " ", t)
        return re.sub(r"[{}]", "", t)
    return re.sub(r"\$\$(.*?)\$\$|\$([^$\n]+?)\$", one, text, flags=re.S)


CHAPTER_REF = re.compile(r"\b[Ff][Yy]\d-\d+\b(?![-\w])|\b[Oo]ppitunni(?:lla|n|sta|ssa|lta)\s+[Ff][Yy]\d|\b[Ee]dellise(?:llä|n|ssä|ltä)\s+oppitun\w*|\bedellinen oppitunti\b")


def check_chapter_refs(L, name, text):
    """A student sees chapter names, never lesson ids (teacher's rule 2026-10-26): 'luvussa Paine ja hydrostaattinen
    paine', not 'oppitunnilla fy3-4' or '(fy3-4)' or 'edellisellä oppitunnilla'. Exercise ids ("id": "fy3-4-L1-01")
    and solution headings are not shown as text and are skipped, and so is a figure id ("figure": "fy3-4/pressure-depth",
    or embedded in a solution step as `<svg data-fig="fy5-2/lauta-voimat"></svg>`, figcat.embed)."""
    for i, ln in enumerate(text.splitlines(), 1):
        if re.match(r"\s*(\"id\"|\"(?:model_)?figure\"|## fy)", ln): continue
        ln = re.sub(r'<svg data-fig=\\?"[^"\\]*\\?"></svg>', "", ln)
        for m in CHAPTER_REF.finditer(ln):
            L.page(name, i, f"\"{m.group(0)}\": name the chapter, not the lesson id or 'the previous lesson' (teacher's rule 2026-10-26)")


def check_exit_ticket(L, folder):
    f = folder / "exit-ticket.json"
    if not f.exists(): L.err("exit-ticket.json", 1, "missing"); return
    try: q = json.loads(f.read_text())
    except json.JSONDecodeError as e: L.err("exit-ticket.json", e.lineno, f"invalid JSON: {e.msg}"); return
    if not 1 <= len(q) <= 3: L.err("exit-ticket.json", 1, f"{len(q)} questions, expected 1–3 that the checks and exercises do not already ask (NOTES §11)")
    for i, item in enumerate(q, 1):
        if not item.get("q") or not item.get("a"): L.err("exit-ticket.json", 1, f"question {i} needs q and a")
        if re.search(r"\d\.\d", re.sub(r"\$[^$]*\$", "", item.get("q", "") + item.get("a", ""))): L.err("exit-ticket.json", 1, f"question {i}: decimal point; use a comma")


def check_meta(L, folder):
    f = folder / "meta.json"
    meta = json.loads(f.read_text())
    lid = folder.name
    for k in ("id", "course", "title", "goals", "prerequisites", "glossary", "sim"):
        if k not in meta: L.err("meta.json", 1, f"missing {k}")
    if meta.get("id") != lid: L.err("meta.json", 1, f"id {meta.get('id')!r} does not match folder {lid!r}")
    code = courses.course_of(lid)
    if meta.get("course") != folder.parent.name or folder.parent.name != code:
        L.err("meta.json", 1, f"course {meta.get('course')!r}, folder content/{courses.lang_of(folder)}/{folder.parent.name}/ and id prefix ({code}) must agree")
    glossary = {e["term"] for e in json.loads((ROOT / "glossary.json").read_text())}
    for term in meta.get("glossary", []):
        if term not in glossary: L.err("meta.json", 1, f"glossary term {term!r} missing from glossary.json (add it, do not invent synonyms)")
    cur = {**courses.curriculum(), **courses.chemistry()}
    ids = {l["id"] for k, v in cur.items() if not k.startswith("_") for l in v.get("lessons", [])}
    if lid not in ids: L.warn("meta.json", 1, f"{lid} is not a slot in curriculum.json")
    for p in meta.get("prerequisites", []):
        if p not in ids: L.err("meta.json", 1, f"prerequisite {p!r} is not in curriculum.json")
    return meta


def check_sim(L, folder, meta):
    c = courses.course(courses.course_of(folder.name)); d = courses.sim_dir(folder, meta)
    if d is None: return
    kind, where, _ = d
    if kind == "lesson" and not c.get("lesson_folder_sims"):
        L.err("sim.js", 1, f"a {c['code']} simulation lives in its own folder, {(c['paths']['sims'] / folder.name).relative_to(ROOT)}/ (sim.js, sim.css, images), not in the lesson folder")
    sim = where / "sim.js"
    if not sim.exists(): L.err("sim.js", 1, f"meta.sim is {meta.get('sim')!r} but {sim.relative_to(ROOT)} is missing"); return
    js = i18n.resolved_sim(sim)                         # its labels and readouts from lang/fi.json in place
    if "window.simState" not in js: L.err("sim.js", 1, "sim must expose window.simState every frame (tester asserts on it)")
    if not re.search(r"createCanvas\(\s*600\s*,\s*400", js): L.warn("sim.js", 1, "canvas is not 600×400 (the embed scales that size)")
    if ".class('readout')" not in js and 'class("readout")' not in js and "readout" not in js:
        L.warn("sim.js", 1, "no DOM readout (.readout); numbers in the canvas are hard to read on a phone (NOTES 2)")
    if re.search(r"\bfetch\(|XMLHttpRequest|https?://", js): L.err("sim.js", 1, "no network requests from a simulation")
    if not courses.lesson_file(folder, "sim-spec.md").exists(): L.err("sim-spec.md", 1, "a lesson with sim.js needs sim-spec.md")
    t = ROOT / "tests" / "sims" / f"{folder.name}.json"
    if not t.exists(): L.err("tests/sims", 1, f"no tests/sims/{folder.name}.json; the developer writes it with the simulation")
    else:
        try: n = len(json.loads(t.read_text()))
        except json.JSONDecodeError as e: L.err(f"tests/sims/{folder.name}.json", e.lineno, "invalid JSON"); return
        if n < 3: L.err(f"tests/sims/{folder.name}.json", 1, f"only {n} assertions, at least 3 covering the spec")
    check_text_rules(L, "sim-spec.md", courses.lesson_file(folder, "sim-spec.md").read_text()) if courses.lesson_file(folder, "sim-spec.md").exists() else None
    sim_rule = L.page if sim_edited(folder) else L.warn   # an old sim's notes are folded by sim-embed.js until the sim itself is edited
    for m in re.finditer(r"\bp\.text\(\s*(['\"`])((?:(?!\1)[^\\]|\\.)*)\1", js):   # a literal canvas label: LaTeX (teacher 2026-10-26)
        if "$" not in m.group(2) and m.group(2).strip():
            sim_rule("sim.js", js.count("\n", 0, m.start()) + 1, f"canvas label '{m.group(2)[:30]}' is plain text; draw it as LaTeX, p.text('$\\text{{…}}$', x, y) (NOTES 1, sim-embed.js)")
    for m in re.finditer(r"\.html\(\s*(['\"`])((?:(?!\1)[^\\]|\\.)*)\1", js):   # a readout with a formula outside maths
        plain = re.sub(r"\$[^$]*\$", "", re.sub(r"\$\{[^}]*\}", "1", m.group(2)))   # template values first, then the maths
        if re.search(r"(?<![<!-])=(?![^<]*>)|\b\d+(?:,\d+)?\s?(?:N|J|W|K|kg|g|m|s|Pa|kPa|ml|°C|%)(?![\w])", plain):
            sim_rule("sim.js", js.count("\n", 0, m.start()) + 1, f"readout '{m.group(2)[:40]}' has a formula or a value with a unit outside $…$ (NOTES 1)")
    if "'Lisätietoja'" in js or '"Lisätietoja"' in js:
        sim_rule("sim.js", 1, "a Lisätietoja box in the sim: explanations go in the lesson's inquiry.json sim activity as howto, model and calc (Käyttöohje, Mallin oletukset, Laskennan selitys)")
    for m in re.finditer(r"createP\(((?:[^()]|\([^()]*\))*)\)", js):
        words = len(" ".join(re.findall(r"(['\"`])((?:(?!\1).)*)\1", m.group(1)) and [x[1] for x in re.findall(r"(['\"`])((?:(?!\1).)*)\1", m.group(1))]).split())
        if words > 15: sim_rule("sim.js", js.count("\n", 0, m.start()) + 1, f"a {words}-word paragraph in the sim: the sim shows the picture, the controls and the values; one legend line of at most 15 words, the rest in inquiry.json howto/model/calc")


def sim_edited(folder):
    """True when the lesson's simulation is new or its code changed since the science reviewer's last PASS."""
    try:
        from reviews import scope
        sc = scope(folder)["science"]
    except Exception: return True
    return sc["base"] is None and sc["why"] != "0 changed wording line(s): the version it passed" or "simulation" in sc["categories"]


def check_answers_py(L, folder, answers):
    f = courses.lesson_file(folder, "answers.py")
    if not f.exists():
        L.warn("answers.py", 1, "no answers.py; the exercise author saves the Python that computed the answers so the gate can re-run it")
        return
    r = subprocess.run([sys.executable, "-I", str(f)], capture_output=True, text=True, cwd=f.parent, timeout=60)
    if r.returncode != 0: L.err("answers.py", 1, "failed: " + (r.stderr.strip().splitlines() or ["?"])[-1]); return
    try: got = json.loads(r.stdout.strip().splitlines()[-1])
    except (json.JSONDecodeError, IndexError): L.err("answers.py", 1, "must print a JSON object {exercise id: number} as its last line"); return
    for eid, (ans, tol) in answers.items():
        if eid not in got: L.err("answers.py", 1, f"no value for {eid}"); continue
        v = got[eid]
        if not isinstance(v, (int, float)): L.err("answers.py", 1, f"{eid}: value {v!r} is not a number"); continue
        if abs(v - ans) > tol * max(1e-9, abs(ans)):
            L.err("answers.py", 1, f"{eid}: computes {v:g} but exercises.json says {ans:g} (tolerance {tol:g})")
    f = courses.lesson_file(folder, "lesson-answers.py")   # the lesson's and the inquiry's own numbers, when it has any
    if f.exists():
        r = subprocess.run([sys.executable, "-I", str(f)], capture_output=True, text=True, cwd=f.parent, timeout=60)
        try: ok = r.returncode == 0 and isinstance(json.loads(r.stdout.strip().splitlines()[-1]), dict)
        except (json.JSONDecodeError, IndexError): ok = False
        if not ok: L.err("lesson-answers.py", 1, "must run and print a JSON object {id: number} as its last line: " + ((r.stderr.strip().splitlines() or ["?"])[-1]))
        elif set(json.loads(r.stdout.strip().splitlines()[-1])) & set(answers):
            L.err("lesson-answers.py", 1, "an exercise id: the exercises' answers belong in answers.py, the exercise set's own file (README \"Exercises\")")


def check_pictures(L, folder):
    """Pictures the text refers to exist under assets/ and belong to the lesson's course or to the shared folder."""
    slug = courses.course(courses.course_of(folder.name))["slug"]
    for ref in courses.pic_refs(folder):
        if not courses.pic_source(ref).is_file(): L.err("lesson", 1, f"picture {ref} not found: put it in assets/{ref}")
        elif not (ref.startswith(f"pics/{slug}/") or ref.startswith("shared/pics/") or figimage.is_base(ref)):   # the base of another module's figure (fy2-4/grid in FY9) is its owner's picture
            L.err("lesson", 1, f"picture {ref} belongs to another course; use assets/pics/{slug}/ or, when it is genuinely shared, assets/shared/pics/")


def lint(folder):
    L = Lint(folder)
    meta = check_meta(L, folder)
    check_pictures(L, folder)
    check_lesson_md(L, folder)
    answers = check_exercises(L, folder)
    check_solutions(L, folder, answers)
    for name, line, msg in solution_rules.problems(folder): L.err(name, line, msg + " (complete solutions, teacher 2026-10-27, scripts/check_solutions.py)")
    check_exit_ticket(L, folder)
    check_sim(L, folder, meta)
    check_answers_py(L, folder, answers)
    check_inquiry(L, folder)
    for f in ("lesson.md", "solutions.md", "inquiry.json", "exercises.json", "exit-ticket.json"):
        if courses.lesson_file(folder, f).exists(): check_chapter_refs(L, f, courses.lesson_file(folder, f).read_text())
    check_figure_refs(L, folder)
    for f, line, rid, msg, s in physics_phrases.problems(folder):   # review warnings, docs/physics-guardrails.md
        L.warn(f, line, f"physics [{rid}]: {msg} (docs/physics-guardrails.md): «{s[:90]}»")
    return L


def check_figure_refs(L, folder):
    """"figure": "<id>" in a task names a figure that some figures.py draws (scripts/figcat.py, NOTES §11)."""
    import figcat
    for f in ("inquiry.json", "exercises.json", "exit-ticket.json"):
        p = courses.lesson_file(folder, f)
        if not p.exists(): continue
        text = p.read_text()
        for fid, msg in figcat.check_refs(text):
            L.err(f, text.count("\n", 0, max(text.find(f'"{fid}"'), 0)) + 1, msg)


def check_inquiry(L, folder):
    """inquiry.json (docs/inquiry.md): every error names the field; build.py refuses the lesson on any."""
    if not (folder / "inquiry.json").exists(): return
    import inquiry
    try: data = inquiry.load(folder)
    except ValueError as e: L.err("inquiry.json", 1, f"not valid JSON: {e}"); return
    for msg in inquiry.validate(folder, data, (folder / "lesson.md").read_text() if (folder / "lesson.md").exists() else ""):
        L.err("inquiry.json", 1, msg.split("inquiry.json: ", 1)[-1])
    import objectives
    for msg in objectives.check(data.get("learn") if isinstance(data, dict) else None, courses.lang_of(folder))[1]:
        L.warn("inquiry.json", 1, msg)
    for a in data.get("activities", []) if isinstance(data, dict) else []:
        if isinstance(a, dict) and a.get("type") == "sim" and len((a.get("text") or "").split()) > inquiry.LEAD_WORDS:
            L.page("inquiry.json", 1, f"the sim activity's text is {len(a['text'].split())} words; keep a lead of at most {inquiry.LEAD_WORDS} words and move the rest to howto, model and calc (Käyttöohje, Mallin oletukset, Laskennan selitys)")
    blob = json.dumps(data, ensure_ascii=False)
    for m in re.finditer(r"lähtölip|herätä kiinnostus", blob, re.I):
        L.err("inquiry.json", 1, f"\"{m.group(0)}\": the page says Exit ticket and Pohdinta (2026-10-26)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    folders = courses.lessons() if args[0] == "--all" else [find_lesson(args[0])]
    bad = 0
    for folder in folders:
        L = lint(folder)
        rel = folder.relative_to(ROOT) if folder.is_relative_to(ROOT) else folder
        state = review_status(folder)["state"]
        note = " (draft: errors do not fail --all, the developer fixes them before review)" if args[0] == "--all" and state == "draft" and L.errors else ""
        print(f"== {rel}: {L.errors} error(s), {len(L.out) - L.errors} warning(s){note}")
        for line in L.out: print("  " + line)
        if args[0] == "--all" and state == "legacy" and L.form_errors:
            print(f"  ({L.form_errors} lesson-form finding(s) in a legacy lesson: they do not fail --all until it is reworked)")
            bad += L.errors - L.form_errors
        elif not (args[0] == "--all" and state == "draft"): bad += L.errors
    sys.exit(1 if bad else 0)
