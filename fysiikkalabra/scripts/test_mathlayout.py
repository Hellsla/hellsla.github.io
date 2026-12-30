"""A sentence mark after display maths belongs to the formula's last row (work queue 5e): `$$a = b$$.` never leaves
the full stop alone at the start of the next line. Usage: python scripts/test_mathlayout.py"""
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mathlayout as ml


def stash(text):
    """What build.render_md swaps each formula of text for (the same substitution), with the rest of the text kept."""
    def f(m):
        return ml.display_html(m.group(1), m.group(2) or "") if m.group(0).startswith("$$") else m.group(0)
    return re.sub(ml.DISPLAY_OR_INLINE, f, text, flags=re.S)


def check(got, want, name):
    ok = got == want
    print("OK  " if ok else "FAIL", name, "" if ok else f"\n  got  {got!r}\n  want {want!r}")
    return ok


results = [
    check(stash("$$a = b$$."), "$$a = b\\text{.}$$", "full stop moves into the formula"),
    check(stash("$$a=b$$, joten c"), "$$a=b\\text{,}$$ joten c", "comma moves in, the text continues"),
    check(stash("$$a = b$$.\n\nSeuraava"), "$$a = b\\text{.}$$\n\nSeuraava", "end of paragraph"),
    check(stash("$$a = b$$ ja c."), "$$a = b$$ ja c.", "no mark right after: unchanged"),
    check(stash("$$x$$.5"), "$$x$$.5", "a mark inside a number is not moved"),
    check(stash("Inline $a = b$. ja $c$, ok"), "Inline $a = b$. ja $c$, ok", "inline maths is unchanged"),
    check(stash("$$\\begin{aligned}a &= b \\\\ &= c\\end{aligned}$$."),
          "$$\\begin{aligned}a &= b \\\\ &= c\\text{.}\\end{aligned}$$", "aligned: the last row gets the mark"),
    check(stash("$$\\begin{aligned}a &= b \\\\ &\\quad = c\\end{aligned}$$;"),
          '<span class="mj-wide">$$\\begin{aligned}a &= b = c\\text{;} \\end{aligned}$$</span>'
          '<span class="mj-narrow">$$\\begin{aligned}a &= b \\\\ &\\quad = c\\text{;}\\end{aligned}$$</span>',
          "a hand-split chain: the mark in both the wide and the narrow form"),
    check(ml.join_wide("\\begin{aligned}\n&380 - 252 \\\\\n&- 88 \\\\\n&\\approx 40\n\\end{aligned}"),
          "\\begin{aligned}\n&380 - 252 - 88 \\approx 40 \n\\end{aligned}",
          "wide screen: a side broken at + or - joins, then its relation (work queue 5g)"),
    check(ml.join_wide("\\begin{aligned}\nN &= a \\cdot b \\\\\n&: c \\\\\n&= d\n\\end{aligned}"),
          "\\begin{aligned}\nN &= a \\cdot b : c \\\\\n&= d\n\\end{aligned}",
          "wide screen: a relation row never joins a continuation row (5g; fy2-6 read ': 5000 kWh = 14 016 000 000 kWh')"),
    check(ml.with_punct("\\begin{aligned}a &= b \\\\ &= c &\\end{aligned}", "."),
          "\\begin{aligned}a &= b \\\\ &= c\\text{.} &\\end{aligned}",
          "work queue 5h: a trailing & stays last, the mark goes after the last expression"),
    check(ml.with_punct("\\begin{aligned}a &= b \\\\ &= c \\\\ \\end{aligned}", ","),
          "\\begin{aligned}a &= b \\\\ &= c\\text{,} \\\\ \\end{aligned}",
          "5h: a trailing row break stays last"),
    check(ml.join_wide("\\begin{aligned}\nN &= a \\\\\n&/ b \\\\\n&= d\n\\end{aligned}"),
          "\\begin{aligned}\nN &= a / b \\\\\n&= d\n\\end{aligned}",
          "5h: a row starting with / continues the row before, the relation row stays apart"),
    check(ml.join_wide("\\begin{aligned}\n&a \\\\\n&\\div b \\\\\n&\\approx d\n\\end{aligned}"),
          "\\begin{aligned}\n&a \\div b \\approx d \n\\end{aligned}",
          "5h: \\div continues a side, then its relation joins"),
    check(ml.join_wide("\\begin{aligned}\nN &= a \\\\\n&< b \\\\\n&\\approx d\n\\end{aligned}"), None,
          "5h: relation rows (< and \\approx) never join the row before"),
    check("eq-chain" in ml.list_chains("1. **Laske.** Joten $\\Delta k = (4{,}21 - 3{,}89)\\,\\text{s}^2/\\text{m} : 2 = 0{,}16\\,\\text{s}^2/\\text{m}$. Valmis.\n2. Toinen."), True,
          "work queue 4: a long chain in a list item becomes the rows of a calculation inside the item"),
    check(ml.list_chains("1. Lyhyt $x = 1$.\n2. Toinen."), "1. Lyhyt $x = 1$.\n2. Toinen.",
          "work queue 4: a list item with no long chain is untouched"),
    check((lambda t: ("eq-chain" in t, "    <div" in t, "- Lyhyt $x = 1$." in t, t.endswith("Loppu.")))(ml.list_chains("1. **Vertaa.** Ensin.\n\n    - Lyhyt $x = 1$.\n\n    Joten $g = 4\\pi^2 : 4{,}05\\,\\text{s}^2/\\text{m} \\approx 9{,}75\\,\\text{m/s}^2$. Loppu.")), (True, True, True, True),
          "a paragraph continuing a list item after a blank line gets the rows of a calculation too; a nested list in it is left alone (tvt-kulmakerroin step 6)"),
    check(ml.list_chains("Leipäteksti $\\Delta k = (4{,}21 - 3{,}89)\\,\\text{s}^2/\\text{m} : 2 = 0{,}16\\,\\text{s}^2/\\text{m}$."),
          "Leipäteksti $\\Delta k = (4{,}21 - 3{,}89)\\,\\text{s}^2/\\text{m} : 2 = 0{,}16\\,\\text{s}^2/\\text{m}$.",
          "work queue 4: a chain outside a list is left as written"),
    check("eq-chain" in ml.display_chains(r"Laski: ”$(20\,\text{km/h} + 60\,\text{km/h}) : 2 = 40\,\text{km/h}$.” Mikä on väärin?", quoted=True)
          and "eq-chain" not in ml.display_chains(r"Laski: ”$(20\,\text{km/h} + 60\,\text{km/h}) : 2 = 40\,\text{km/h}$.” Mikä on väärin?"), True,
          "a quoted calculation in a choice prompt is rows only with quoted=True (2026-11-28, fy9-minikoe-m30-aihe-3)"),
    check(ml.chain_rows(r"\Sigma F = 0 \;\Leftrightarrow\; v = \text{vakio}"),
          [("\\Sigma F", "= 0"), ("\\Leftrightarrow v", "= \\text{vakio}")], "117.3: an implication arrow starts a new statement, its right side stays with it"),
    check(ml.chain_rows(r"P = \dfrac{E}{t} \Rightarrow t = \dfrac{E}{P}"),
          [("P", "= \\dfrac{E}{t}"), ("\\Rightarrow t", "= \\dfrac{E}{P}")], "117.3: ⇒ keeps the solved quantity with its expression"),
    check(ml.chain_rows(r"v = 0 \Rightarrow F_1 > F_2 \Rightarrow \text{ei}"),
          [("v", "= 0"), ("\\Rightarrow F_1", "> F_2"), ("", "\\Rightarrow \\text{ei}")], "117.3: a statement with no relation stands in the relation column"),
    check(ml.chain_rows(r"\left(a \Rightarrow b\right) = c"), [("\\left(a \\Rightarrow b\\right)", "= c")], "117.3: an arrow inside brackets splits nothing"),
]
sys.exit(0 if all(results) else 1)
