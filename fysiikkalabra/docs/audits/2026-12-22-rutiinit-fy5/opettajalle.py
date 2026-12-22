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
       "**Katselmoinnit.** Ensimmäinen kierros: fysiikka 4/9, pedagogiikka 3/9, ulkoasu 1/9 PASS. Estävät löydökset on korjattu, mutta korjauksia ei ole katselmoitu uudelleen. "
       "Vain `fy5-r-ratanopeus` on katselmoitu (3/3 PASS) ja voi näkyä sivulla; muut kahdeksan jäävät pois sivulta, kunnes toinen kierros on tehty."]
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
out += ["", "## Avoimet kysymykset", "",
        "1. **Toinen katselmointikierros.** Ensimmäinen kierros käytti noin 370 000 tokenia, ja kohdan kova raja on 400 000. Suositus: anna lupa toiselle kierrokselle kahdeksalle korjatulle pohjalle (arvio noin 300 000 tokenia).",
        "2. **Kuvien sanat.** Sivu näyttää saman kuvan kaikilla kielillä, joten lankun, nyppylän, notkon ja ultraäänikuvan sanat on jätetty pois. Suositus: hyväksy sanattomat kuvat.",
        "3. **Aika-akseli millisekunteina.** Värähtelykuvaajan akseli on millisekunteina, jotta siinä ei ole desimaalipilkkua englanninkielisellä sivulla. Ratkaisu muuntaa ajan sekunneiksi. Suositus: hyväksy.",
        "4. **Intensiteetin kartiokuva** näyttää käänteisen neliölain (A, 4A, 9A) jo ennen yritystä, eikä tehtävä tarvitse sitä. Suositus: poista kuva ennen toista kierrosta.",
        "5. **Puuttuvat tyypit 5, 7 ja 8** sekä desibeli- ja planeettavariantit voidaan tehdä generaattorin luonnoksen (#1826) päälle. Suositus: omana työnään, kun #1826 on yhdistetty."]
(HERE / "OPETTAJALLE.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok")
