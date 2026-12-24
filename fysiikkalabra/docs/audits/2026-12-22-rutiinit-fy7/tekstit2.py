"""Kokoaa TEKSTIT.md:n pohjista ja teksteistä (ajo fysiikkalabra/-kansiossa: python3 docs/audits/2026-12-22-rutiinit-fy7/tekstit2.py)."""
import json, pathlib
AUDIT = pathlib.Path(__file__).resolve().parent
REPO = AUDIT.parents[2]
ORDER = ["hiukkasvoima", "kiertoaika", "magneettivuo", "rajakulma", "kalvo", "brewster", "malus"]
LANGS = (("fi", "Suomi"), ("en", "English"), ("fi-easy", "Selkosuomi"))

def fill(s, values):
    for k, v in values.items():
        s = s.replace("{{%s}}" % k, v.replace(".", "{,}"))
    return s

out = ["# FY7:n rutiiniharjoitukset: tekstit, esimerkkivastaukset ja kuvat (työjono 103.7, erä 2)", "",
       "Tiedosto on koottu pohjista (`python3 docs/audits/2026-12-22-rutiinit-fy7/tekstit2.py`). Luvut `{{x}}` arvotaan. Erän 2 seitsemän pohjaa (`rutiinit/FY7/`); esimerkit ja kuvat: [OPETTAJALLE-2.md](OPETTAJALLE-2.md).", ""]
numbers = {x: n for n, x in enumerate(ORDER, 13)}
for short in ORDER:
    tid = "fy7-r-" + short
    root = REPO if (REPO / "rutiinit/FY7" / f"{tid}.json").exists() else AUDIT / "luonnokset"
    tpl = json.loads((root / "rutiinit/FY7" / f"{tid}.json").read_text())
    txt = {l: json.loads((root / "content" / l / "FY7/rutiinit" / f"{tid}.json").read_text()) for l, _ in LANGS}
    out += [f"## {numbers[short]}. {txt['fi']['nimi']} ({', '.join(tpl['luvut'])}, `{tid}`)", ""]
    for var in tpl["varianttia"]:
        vid = var["id"]
        test = next(t for t in tpl["testit"] if t["variantti"] == vid)
        out += [f"### {vid}", ""]
        pic = var.get("kuva")
        if pic:
            out += [f"![{vid}]({'../../../assets/' + pic})", ""]
        fi = txt["fi"]["variantit"][vid]
        ctx, situation = next(iter(fi["tilanne"].items()))
        if var["tyyppi"] == "valinta":
            out += [f"**Esimerkki:** {situation} {fi['kysymys']}", "", f"**Oikea vastaus:** {fi['vaihtoehdot'][test['vastaus']]}", ""]
        else:
            vals = test["syote"]
            out += [f"**Esimerkki:** {fill(situation, vals)} {fill(fi['kysymys'], vals)}", "",
                    f"**Vastaus:** {test['vastaus'].replace('.', ',')} (yksikkö: {var['vastaus']['yksikko']})", ""]
        for l, name in LANGS:
            e = txt[l]["variantit"][vid]
            out += [f"**{name}** ({txt[l]['nimi']})", ""]
            out += [f"- Tilanne ({c}): {s}" for c, s in e["tilanne"].items()]
            out += [f"- Kysymys: {e['kysymys']}"]
            out += [f"- Vaihtoehto {o}: {s}" for o, s in e.get("vaihtoehdot", {}).items()]
            out += [f"- Ratkaisu {n}: {s}" for n, s in enumerate(e["ratkaisu"], 1)]
            out += [f"- Virhepalaute {x['id']} (`{x['kaava']}`): {txt[l]['virheet'][x['id']]}" for x in var.get("virheet", [])]
            if e.get("kuva_alt"):
                out += [f"- Kuvan vaihtoteksti: {e['kuva_alt']}"]
            out += [""]
(AUDIT / "TEKSTIT-2.md").write_text("\n".join(out), encoding="utf-8")
print("TEKSTIT-2.md", len(out), "riviä")
