"""Writes TEKSTIT.md: every Finnish text of the FY5 routine templates, an example row with its answer per variant, and the pictures.
Usage: python docs/audits/2026-12-22-rutiinit-fy5/tekstit.py"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
import rutiini

units = rutiini.Units(rutiini.UNITS_FILE)


def fill(text, row):
    vals = {**row["p"], "a": row["a"], "sn": str(row["sn"])}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: vals[m.group(1)].replace(".", "{,}"), text)


out = ["# FY5:n rutiiniharjoitukset: hyväksyttävät suomenkieliset tekstit ja kuvat (työjono 103.5)", "",
       "Tekstit on poimittu sanasta sanaan tiedostoista `content/fi/FY5/rutiinit/`. `{{m}}`, `{{a}}` jne. ovat paikkoja, joihin sivu arpoo luvun (`{{a}}` on vastaus, `{{sn}}` merkitsevien numeroiden määrä). "
       "Englanninkieliset ja selkosuomen tekstit noudattavat näitä. Kunkin variantin lopussa on yksi esimerkkirivi vastauksineen; luvut ovat pohjan käsin laskettujen testien ensimmäinen rivi.", "",
       "Ensimmäinen katselmointikierros on tehty ja sen estävät löydökset korjattu; katso [OPETTAJALLE.md](OPETTAJALLE.md).", "",
       "Tyypit 5 (satelliitti), 7 (jaksonaika) ja 8 (suurin nopeus) sekä tyyppien 4 ja 11 lisävariantit puuttuvat: ne odottavat generaattorin muutoksia."]
for path in sorted((ROOT / "rutiinit/FY5").glob("*.json")):
    tpl = rutiini.load(path)
    txt = json.loads((ROOT / "content/fi/FY5/rutiinit" / path.name).read_text(encoding="utf-8"))
    out += ["", f"## {txt['nimi']} (`{tpl['id']}`, luku {', '.join(tpl['luvut'])})"]
    for v in tpl["varianttia"]:
        t = txt["variantit"][v["id"]]
        out += ["", f"### {v['id']}", ""]
        out += [f"- Tilanne: {s}" for s in t["tilanne"].values()]
        out += [f"- Kysymys: {t['kysymys']}"]
        if v.get("kuva"):
            out += [f"- Kuvan vaihtoehtoinen teksti: {t['kuva_alt']}", "", f"![{t['kuva_alt']}](../../../assets/{v['kuva']})"]
        out += ["", "Ratkaisu:", ""] + [f"{i}. {s}" for i, s in enumerate(t["ratkaisu"], 1)]
        test = next(x for x in tpl["testit"] if x["variantti"] == v["id"])
        row, why = rutiini.make_instance(units, v, test["syote"], v["kontekstit"][0]["id"])
        assert row and row["a"] == test["vastaus"], (tpl["id"], v["id"], why)
        given = ", ".join(f"{k} = {x.replace('.', ',')} {v['muuttujat'][k]['yksikko']}" for k, x in row["p"].items())
        wrong = ", ".join(f"{m['id']} → {m['a'].replace('.', ',')}" for m in row["m"])
        out += ["", f"**Esimerkki:** {given}. **Vastaus: {row['a'].replace('.', ',')} {v['vastaus']['yksikko']}.** Virhearvot: {wrong}."]
    out += ["", "### Palautteet tyypillisiin virheisiin", ""] + [f"- `{k}`: {s}" for k, s in txt["virheet"].items()]
(pathlib.Path(__file__).parent / "TEKSTIT.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok", len(out))
