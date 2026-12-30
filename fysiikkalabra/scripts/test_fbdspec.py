"""Tests of scripts/fbdspec.py: specs draw with their physics checked, wrong specs are refused, a text-only
"Voimakuvio" step is found, and the build's markdown keeps the drawn diagram inside its step."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import fbdspec, i18n
import markdown


def render_md(text):                                   # build.py's render_md around markdown (importing build.py builds the site)
    text, figs = fbdspec.render(text)
    return fbdspec.restore(markdown.markdown(text, extensions=["fenced_code", "tables", "nl2br"]), figs)

fails = 0
def ok(cond, what):
    global fails
    print(("ok   " if cond else "FAIL ") + what); fails += not cond

def refused(spec, why):
    try: fbdspec.draw(spec, "t"); ok(False, f"refused: {why}")
    except ValueError: ok(True, f"refused: {why}")

GOOD = {
    "a hanging lamp": "G 14,7\nT 14,7 ylös\na 0\n",
    "a book pressed against a wall": "pinta 0\nG 4,9\nF 20 0 työntö\nN 20 @oikea\nF_mu 4,9 ylös @oikea\na 0\n",
    "a sledge pulled at 30°, components": "pinta 0\nG 392\nN 332\nT 120 30\nF_mu 104 vasen\na 0\nakselit 0\nkomponentit T\n",
    "a block sliding down a 30° slope": "pinta 30\nG 98\nN 84,9\nF_mu 20 ylös\na alas\nakselit 30\nkomponentit G\n",
    "a curling stone slowing down": "pinta 0\nG 186\nN 186\nF_mu 1,9 vasen\na vasen\n",
    "a balloon against the ceiling, and a mass on a rope": "pinta 0\nF_noste 0,10 ylös\nG 0,039\nN 0,061 @ylä\na 0\n---\nG 0,10\nT 0,10 ylös\na 0\n",
    "a slope rising to the left": "pinta -20\nG 50\nN 47\nF_mu 17,1 ylös\na 0\n",
}
for name, spec in GOOD.items():
    try: svg = fbdspec.draw(spec, "t"); ok(svg.startswith("<svg") and "aria-label=" in svg and "#c92a2a" in svg, f"draws: {name}")
    except ValueError as e: ok(False, f"draws: {name}: {e}")

refused("G 10\nN 10\na 0\n", "a normal force without a contact surface")
refused("pinta 0\nG 10\nN 8\na 0\n", "forces that do not cancel when a = 0")
refused("pinta 0\nG 10\nN 10\nF_mu 3 vasen\na oikea\n", "a net force against the acceleration")
refused("pinta 0\nG 10\nN 10\nF_mu 3 ylös\na vasen\n", "friction up a level surface")
refused("pinta 0\nG 10\nG 10\n", "two forces with one symbol")

i18n.set_lang("fi")
svg = fbdspec.draw(GOOD["a block sliding down a 30° slope"], "t")
ok("30 asteen kaltevalla" in svg and "kitka" in svg and "kiihtyvyys" in svg, "the text alternative names the slope, the forces and a (fi)")
i18n.set_lang("en"); svg = fbdspec.draw(GOOD["a block sliding down a 30° slope"], "t"); i18n.set_lang("fi")
ok("30-degree slope" in svg and "friction" in svg, "the text alternative is in the page language (en)")
ok("pitemmiksi" in fbdspec.draw("pinta 30\nG 98\nN 84,9\nF_mu 5 ylös\na alas\n", "t"), "a tiny force drawn longer than to scale is said so")
# 117.3 (fy4-4 check-2): the acceleration arrow leaves the place just past a force's arrowhead free, so that force's label
# stands by its own head and never past the acceleration arrow, where it reads as the acceleration's
svg = fbdspec.draw("pinta 0\nG 176,58\nN 176,58\nF 30 oikea työntö\nF_mu 12 vasen\na oikea", "t")
heads = [(float(a), float(b)) for a, b in re.findall(r'<path d="M([\d.]+),([\d.]+) L[^"]*Z" fill="#c92a2a"', svg)]
n_x, n_y = min(heads, key=lambda h: h[1])                                         # N points up: the highest head
box = next(map(float, m.groups()) for m in re.finditer(r'<foreignObject x="([\d.]+)" y="([\d.]+)" width="(\d+)" height="(\d+)"[^>]*>(?:(?!</foreignObject>).)*?\{N\}', svg, re.S))
x, y, w, h = box
ok(n_y - (y + h) < 16 and abs(x + w / 2 - n_x) < 30, f"N's label stands just past its own head, not beyond the acceleration arrow (head {n_x, n_y}, label {x, y, w, h})")
L = fbdspec.LENGTHS; svg = fbdspec.draw(GOOD["a curling stone slowing down"], "t")
ok("eri mittakaavassa" in svg and "pitemmiksi" not in svg and abs(L["F_mu"] - fbdspec.SPLIT * L["G"]) < 1e-6,
   "a level surface with a weak horizontal axis gets its own scale by itself")

def alt(spec, lang="fi"):
    i18n.set_lang(lang); s = re.search(r'aria-label="([^"]*)"', fbdspec.draw(spec, "t"))[1]; i18n.set_lang("fi"); return s

# the text alternative (external review, FY4 list 2026-12-25)
for lang in ("fi", "en", "fi-easy"):
    a = alt("G 153,0\nF_noste 19,62 ylös työntö @ala\na alas\n", lang)
    ok("mittakaavassa" not in a and "to scale:" not in a and "oikeassa suhteessa" not in a, f"no claim of scale in the lead ({lang})")
    ok("F noste" in a and "Fnoste" not in a, f"a word subscript is read apart from its symbol ({lang})")
    a = alt("pinta 0\nG 392\nN 332\nT 120 30\nF_mu 104 vasen\na 0\nakselit 0\nkomponentit T\n", lang)
    ok(";." not in a and not a.endswith(";") and ";;" not in a and a.endswith("."), f"no stray semicolon ({lang}): {a}")
a = alt("G 10\nT 20 30\nF_v 17,32 180\n")
ok("vastusvoima" in a and "ilmanvastus" not in a and "köyden" not in a, "resistance and tension name no medium and no rope")
ok("oikealle yläviistoon, 30 astetta vaakatasosta" in a, "a slanted direction says which way: " + a)
ok("vasemmalle alaviistoon, 45 astetta" in alt("G 10\nF 10 225\n"), "down and to the left")
a = alt("pinta 0\nG 392\nN 332\nT 120 30\nF_mu 104 vasen\na 0\nakselit 0\nkomponentit T\n")
ok("akselit" in a and "komponentteihin" in a and "katkoviivat" in a, "axes and dashed components are said: " + a)

L = fbdspec.LENGTHS
fbdspec.draw("pinta 30\nG 81,6\nN 70,7\nF_mu 25,8 ylös\na alas\nakselit 30\nkomponentit G\n", "t")
ok(L["F_mu"] < L["G_x"] and abs(L["N"] - L["G_y"]) < 0.1, "one scale for forces and components: friction shorter than G_x, N equal to G_y")
fbdspec.draw("pinta 0\nG 900\nN 900\nF 620 oikea\nF_i 380 vasen\nF_r 240 vasen\na 0\n", "t")
ok(abs(L["F"] - L["F_i"] - L["F_r"]) < 1e-6, "a sum of forces is drawn as a sum")
svg = fbdspec.draw("pinta 0\nerikseen\nG 12000\nN 12000\nF 620 oikea\nF_i 380 vasen\nF_r 240 vasen\na 0\n", "t")
ok(abs(L["F"] - L["F_i"] - L["F_r"]) < 1e-6 and fbdspec.SPLIT - 1e-6 <= L["F"] / L["G"] <= 1 + 1e-6 and "eri mittakaavassa" in svg,
   "`erikseen`: the horizontal forces on their own scale (SPLIT of the vertical, more when the smallest needs a shaft), still a sum, and the text alternative says so")
fbdspec.draw("pinta 0\nerikseen\nG 12000\nN 12000\nF 620 oikea\nF_i 600 vasen\nF_r 20 vasen\na 0\n", "t")
ok(L["F_r"] / L["F"] > 0.15 - 1e-6, "`erikseen`: the smallest horizontal force is not drawn as a bare head")
svg = fbdspec.draw("pinta 0\nG 784,8\nN 784,8\nF 24 oikea kitka\nF_v 18 vasen\nF_r 6,0 vasen\na 0\n", "t")
ok("kitka" in svg and abs(L["F"] - L["F_v"] - L["F_r"]) < 1e-6, "`kitka` makes another symbol a friction force (from the surface), the sum still drawn")
fbdspec.draw("pinta 0\nG_1 9,81\nN 9,81\nT_1 2,803 oikea\na oikea\n---\nG_2 3,924\nT_2 2,803 ylös\na alas\n", "t")
ok(abs(L["T_1"] - L["T_2"]) < 1e-6, "one rope's tension is drawn equal on both bodies (the scales are the figure's, not each body's)")
svg = fbdspec.draw("G 4620\nF_n 4350 ylös\nF_v 270 ylös\na 0\nv alas\n", "t")
ok(abs(L["F_n"] + L["F_v"] - L["G"]) < 1e-6 and L["F_v"] > L["G"] * 0.1, "a force lifted to be seen is taken off the largest one beside it: the balance still shows")
svg = fbdspec.draw("pinta 0\nerikseen\nG 12000\nN 12000\nF 620 oikea\nF_i 380 vasen\nF_r 240 vasen\na 0\n", "t")
ok(svg.count("eri mittakaavassa") >= 2, "a figure with its own horizontal scale says so on the figure too")
fo = '<foreignObject x="{}" y="{}" width="30" height="29"><div>${}$</div></foreignObject>'
ok(fbdspec.overlaps(fo.format(0, 0, "N") + fo.format(20, 10, "T_y")) == [("N", "T_y")] and not fbdspec.overlaps(fo.format(0, 0, "N") + fo.format(40, 0, "T_y")),
   "overlapping labels are found (fbdspec.py check fails on them)")
svg = fbdspec.draw("pinta 0\nG 147,15\nN 117,15\nT 60 30\nF_mu 51,96 vasen\na 0\nakselit 0\nkomponentit T\n", "t")
ok(not fbdspec.overlaps(svg), "a short component beside N gets its label clear of N's (fy4-5 L2-01)")
fbdspec.draw("pinta -4\nG 706,32\nN 704,60\nF_mu 21,19 ylös\na alas\nakselit -4\nkomponentit G\n", "t")
ok(L["G_x"] > L["F_mu"] + 0.09 * L["G"], "two small forces both lifted to the floor keep their order: G_x down a 4° slope stays longer than friction (FY4 Sovella)")
SLEDS = ("pinta 0\n{0}G 1177,2\nN 1177,2\nT_1 296,2 oikea\nT_2 118,48 vasen\nF_mu 117,72 vasen\na oikea\n---\n"
         "pinta 0\n{0}G 784,8\nN 784,8\nT_2 118,48 oikea\nF_mu 78,48 vasen\na oikea\n")                       # FY9 fy9-voimat Sovella 2 a: two sledges pulled in a row
svg = fbdspec.draw(SLEDS.format("erikseen\n"), "t")
tips = [float(m) for m in re.findall(r'<path d="M([\d.]+),[\d.]+ L[^"]*" fill="#c92a2a"', svg)]
bodies = [L[k] for k in ("G", "N")]                    # LENGTHS keeps the last body's G and N: sledge B
ok(abs(L["T_1"] / L["G"] - fbdspec.TWO_SPLIT[1] / fbdspec.TWO_SPLIT[0] * 1177.2 / 784.8) < 1e-6 and bodies[0] == bodies[1], "`erikseen` on two bodies: the largest force of each axis gets its own length (TWO_SPLIT)")
ok(abs(L["T_2"] / L["T_1"] - 118.48 / 296.2) < 1e-6 and L["F_mu"] < L["T_2"], "`erikseen` on two bodies: no horizontal force is lengthened, so the net force points the way of a")
ok("eri mittakaavassa" in svg and "pitemmiksi" not in svg and not fbdspec.overlaps(svg), "`erikseen` on two bodies: said in the text alternative, and no labels overlap")
ok([x for x in tips if x < 300] and not [x for x in tips if 300 <= x < 380], "`erikseen` on two bodies: the first body's rope force ends before the second body's drawing begins")
fbdspec.draw(SLEDS.format(""), "t")
ok(abs(L["T_1"] / L["G"] - 296.2 / 784.8) < 1e-6, "two bodies without `erikseen` keep their one scale")
refused("pinta 20\nerikseen\nG 10\nN 9,4\nF_mu 3,4 ylös\na 0\n", "`erikseen` on a slope")
ok(fbdspec.missing("**Voimakuvio:** Paino alas ja tukivoima ylös.\n**Kaava:** $N = mg$") != [], "a text-only Voimakuvio step is found")
ok(fbdspec.missing("**Voimakuvio:** Kappale suorakulmiona.\n```voimakuvio\nG 1\nT 1 ylös\na 0\n```\n**Kaava:** $T = mg$") == [], "a step with its diagram passes")

md = "**Voimakuvio:** Lamppu suorakulmiona.\n```voimakuvio\nG 14,7\nT 14,7 ylös\na 0\n```\n**Kaava:** $T - mg = 0$"
html = render_md(md)
ok('<div class="fig fbd"><svg' in html and "FBDTOKEN" not in html and "```" not in html, "the build draws the spec in place of its block")
ok(html.index("Voimakuvio") < html.index("<svg") < html.index("Kaava"), "the diagram stays inside its step")
a, b = fbdspec.render(md)[1].values(), fbdspec.render(md.replace("Lamppu", "Lamp"))[1].values()
ok(list(a) == list(b), "the same spec draws the same figure whatever the text around it (every language)")

print("ok every force-diagram spec test passed" if not fails else f"{fails} failed")
sys.exit(1 if fails else 0)
