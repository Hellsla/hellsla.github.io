"""Writes TEKSTIT.md: every Finnish text of the FY5 routine templates, an example row with its answer per variant, and the pictures.
Usage: python docs/audits/2026-12-22-rutiinit-fy5/tekstit.py [2|3]   (2, 3: that batch into TEKSTIT-ERA<n>.md)"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import rutiini

units = rutiini.Units(rutiini.UNITS_FILE)
BATCH2 = {f"fy5-r-{n}" for n in ("satelliitti", "jaksonaika", "suurin-nopeus", "putoamiskiihtyvyys", "intensiteettitaso")}
BATCH3 = {f"fy5-r-{n}" for n in ("jousivakio", "paikka", "kaarrenopeus", "melualtistus", "jarjistys", "momentti", "interferenssi")}
ERA = int(sys.argv[1]) if sys.argv[1:] else 1


def fill(text, row):
    vals = {**row["p"], "a": row["a"], "sn": str(row["sn"])}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: vals[m.group(1)].replace(".", "{,}"), text)


out = ["# FY5:n rutiiniharjoitukset: hyväksyttävät suomenkieliset tekstit ja kuvat (työjono 103.5)", "",
       "Tekstit on poimittu sanasta sanaan tiedostoista `content/fi/FY5/rutiinit/`. `{{m}}`, `{{a}}` jne. ovat paikkoja, joihin sivu arpoo luvun (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). "
       "Englanninkieliset ja selkosuomen tekstit noudattavat näitä. Kunkin variantin lopussa on yksi esimerkkirivi vastauksineen; luvut ovat pohjan käsin laskettujen testien ensimmäinen rivi.", "",
       {1: "Kaikki yhdeksän pohjaa ovat läpäisseet kolme katselmointia; katso [OPETTAJALLE.md](OPETTAJALLE.md).", 2: "Erän 2 viisi pohjaa ovat läpäisseet kolme katselmointia.", 3: "Erän 3 seitsemän pohjaa ovat läpäisseet kolme katselmointia."}[ERA], "",
       {1: "Erä 2 on tiedostossa [TEKSTIT-ERA2.md](TEKSTIT-ERA2.md).", 2: "Aiheluettelon loput tyypit: 5, 7, 8 sekä tyyppien 4 ja 11 lisävariantit.", 3: "Uudet tyypit [AIHEET-ERA3.md](AIHEET-ERA3.md):n numerot 1, 2, 3, 5, 6, 7 ja 8."}[ERA]]
for path in sorted((ROOT / "rutiinit/FY5").glob("*.json")):
    if (2 if path.stem in BATCH2 else 3 if path.stem in BATCH3 else 1) != ERA:
        continue
    tpl = rutiini.load(path)
    txt = json.loads((ROOT / "content/fi/FY5/rutiinit" / path.name).read_text(encoding="utf-8"))
    out += ["", f"## {txt['nimi']} (`{tpl['id']}`, luku {', '.join(tpl['luvut'])})"]
    for v in tpl["varianttia"]:
        t = txt["variantit"][v["id"]]
        out += ["", f"### {v['id']}", ""]
        out += [f"- Tilanne: {s}" for s in dict.fromkeys(t["tilanne"].values())]
        out += [f"- Kysymys: {t['kysymys']}"]
        if v.get("kuva"):
            out += [f"- Kuvan vaihtoehtoinen teksti: {t['kuva_alt']}", "", f"![{t['kuva_alt']}](../../../assets/{v['kuva']})"]
        out += ["", "Ratkaisu:", ""] + [f"{i}. {s}" for i, s in enumerate(t["ratkaisu"], 1)]
        test = next(x for x in tpl["testit"] if x["variantti"] == v["id"])
        row, why = rutiini.make_instance(units, v, test["syote"], v["kontekstit"][0 if v.get("tyyppi") != "valinta" else len(v["kontekstit"]) - 1]["id"])
        assert row and row["a"] == test["vastaus"], (tpl["id"], v["id"], why)
        given = ", ".join(f"{k} = {x.replace('.', ',')} {v['muuttujat'][k]['yksikko']}" for k, x in row["p"].items())
        if v.get("tyyppi") == "valinta":
            out += ["", "Vaihtoehdot: " + ", ".join(t["vaihtoehdot"].values()) + ".", "", f"**Esimerkki:** {given}. **Vastaus: {t['vaihtoehdot'][row['a']]}.**"]
            continue
        wrong = ", ".join(f"{m['id']} → {m['a'].replace('.', ',')}" for m in row["m"])
        out += ["", f"**Esimerkki:** {given}. **Vastaus: {row['a'].replace('.', ',')} {v['vastaus']['yksikko']}.** Virhearvot: {wrong}."]
    out += ["", "### Palautteet tyypillisiin virheisiin", ""] + [f"- `{k}`: {s}" for k, s in txt["virheet"].items()]
(pathlib.Path(__file__).parent / ("TEKSTIT.md" if ERA == 1 else f"TEKSTIT-ERA{ERA}.md")).write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok", len(out))
