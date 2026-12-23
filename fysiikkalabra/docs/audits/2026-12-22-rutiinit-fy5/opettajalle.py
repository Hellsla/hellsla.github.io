"""Writes OPETTAJALLE.md (one ready example per template) and the 390 px captures in kaappaukset/.
Usage: python docs/audits/2026-12-22-rutiinit-fy5/opettajalle.py   (needs preview/FY5-rutiinit.html built with every template, publish gate off)"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "scripts"))
import rutiini
from _browser import launch
from playwright.sync_api import sync_playwright

ORDER = "tukivoimat ratanopeus nyppyla gravitaatio varahtelykuvaaja aaltokuvaaja seisova-aalto intensiteetti kaiku".split()
units = rutiini.Units(rutiini.UNITS_FILE)


def fill(text, row):
    vals = {**row["p"], "a": row["a"], "sn": str(row["sn"])}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: vals[m.group(1)].replace(".", "{,}"), text)


with sync_playwright() as pw:
    browser = launch(pw)
    page = browser.new_page(viewport={"width": 390, "height": 844})
    page.goto((ROOT / "preview/FY5-rutiinit.html").as_uri())
    page.wait_for_timeout(1500)
    (HERE / "kaappaukset").mkdir(exist_ok=True)
    for card in page.locator(".rutiini-kortti").all():
        tid = card.get_attribute("data-id")
        card.locator("details").evaluate_all("x => x.forEach(d => d.open = true)")
        page.wait_for_timeout(400)
        card.screenshot(path=str(HERE / "kaappaukset" / f"{tid}-fi-390.png"))
    browser.close()

out = ["# FY5:n rutiinipohjat: opettajan hyväksyttävät (työjono 103.5)", "",
       "Yksi valmis esimerkkitehtävä jokaisesta pohjasta (ensimmäisen variantin ensimmäinen arvorivi). Kaikki tekstit sanatarkasti: [TEKSTIT.md](TEKSTIT.md). PR #1784; kuvia ja tekstejä ei ole vielä hyväksytty. "
       "Kaappauksessa sivu on arponut oman tehtävänsä, joten sen luvut voivat poiketa esimerkistä.", "",
       "**Katselmoinnit.** Fysiikka, pedagogiikka ja ulkoasu: 9/9 PASS. Ensimmäisen kierroksen estävät löydökset korjattiin, ja toinen kierros hyväksyi kahdeksan korjattua pohjaa."]
for i, name in enumerate(ORDER, 1):
    tid = f"fy5-r-{name}"
    tpl = rutiini.load(ROOT / "rutiinit/FY5" / f"{tid}.json")
    txt = json.loads((ROOT / "content/fi/FY5/rutiinit" / f"{tid}.json").read_text(encoding="utf-8"))
    v = tpl["varianttia"][0]
    t = txt["variantit"][v["id"]]
    test = next(x for x in tpl["testit"] if x["variantti"] == v["id"])
    ctx = v["kontekstit"][0]["id"]
    row, why = rutiini.make_instance(units, v, test["syote"], ctx)
    assert row and row["a"] == test["vastaus"], (tid, why)
    unit = re.search(r"\$[^$]*\{\{a\}\}[^$]*\$", " ".join(t["ratkaisu"])).group(0)
    out += ["", f"## {i}. {txt['nimi']}", ""]
    if v.get("kuva"):
        out += [f"![{t['kuva_alt']}](../../../assets/{v['kuva']})", ""]
    out += [fill(t["tilanne"].get(ctx) or t["tilanne"]["*"], row) + " " + fill(t["kysymys"], row), "", f"**Vastaus:** {fill(unit, row)}", "",
            f"Ratkaisu sivulla: [kaappaus 390 px](kaappaukset/{tid}-fi-390.png)"]
    if len(tpl["varianttia"]) > 1:
        out += ["", f"Variantteja: {len(tpl['varianttia'])}."]
out += ["", "## Päätetty (B 644)", "",
        "Sanattomat kuvat ja millisekunnit aika-akselilla hyväksytään, intensiteetin kartiokuva on poistettu ja tyypit 5, 7 ja 8 tehdään omana työnään #1826:n jälkeen.",
        "", "## Avoin kysymys", "",
        "Kuvaajakuvien vaihtoehtoinen teksti ei kerro lukemia, joten tehtävää ei voi ratkaista näkemättä kuvaa. Suositus: lisää lukemat vaihtoehtoiseen tekstiin omana pienenä muutoksena (vaatii värähtely- ja aaltokuvaajapohjan uuden katselmoinnin)."]
(HERE / "OPETTAJALLE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok")
