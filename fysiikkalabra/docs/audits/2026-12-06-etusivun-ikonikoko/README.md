# Etusivun kurssilaatan ikonikoko (työjono 66.1c, opettaja 2026-12-06)

Kysymys: "onko nuo etusivun ikonit vähän pieniä?" Nykytila 32 px. Kuvat ovat fi-etusivun koko kurssiosa
(`main.home`), 1280 ja 360 px, vain kokeilun CSS-ylikirjoituksella; mikään tiedosto ei ole muuttunut.

| Vaihtoehto | Ikoni | Koodin fontti | Väli ikonin ja koodin välillä | Laatan korkeus 1280 px | Laatan korkeus 360 px |
|---|---|---|---|---|---|
| Nykytila | 32 px | 0,8125 rem (--fs-small) | .6 rem | 146–188 px | 119–138 px |
| A | 40 px | 1,0625 rem | .75 rem | 154–196 px | 127–146 px |
| B | 48 px | 1,125 rem | .85 rem | 162–204 px | 135–154 px |

Kaikissa: ei vaakavieritystä 360 ja 1280 px:llä, laatat vähintään nykyisen korkuiset, koko laatta pysyy
kosketuskohteena, ei uusia tekstejä, ikonitiedostot ennallaan. Toteutus (templates/site.css, test_home.py) vasta
opettajan valinnan jälkeen.

Tiedostot: `fi-1280-32px-nykytila.png`, `fi-1280-40px.png`, `fi-1280-48px.png`, samoin `fi-360-…`.

## Valinta ja toteutus (opettaja 2026-12-06, koordinaattorin kautta)
Valittu B (48 px, koodi 1,125 rem, väli .85 rem). Lisäksi: ison laatan painike (Aloita / Jatka) vihreäksi
(`--accent`, hover `--accent-deep`; valkoinen teksti) ruosteen sijaan. Muuttui: `templates/site.css` (`.tile`
column-gap, `.tile .mod-icon`, `.tile .mod-name .mod-code`, `.tile-start .button`), `scripts/test_home.py` (ikonin
leveys 48). Ennallaan: edistymispalkit (`.tile-bar`, ison laatan vaihepalkki, kuparinen täyttö; eivät ole painikkeita),
Tyhjennä-painike. Kuvat `ennen-…` ja `jalkeen-…`: ei aloitettu, kesken (FY1 luku 1 valmis, luku 2 kesken), kaikki
valmiit; fi 1280 ja 360 px.

## Palkit vihreiksi (opettaja 2026-12-06, B 302)
`.tile-bar` (ison laatan vaihepalkki ja kurssilaatan palkki) täyttö `--accent` (sama vihreä kuin painike) kuparin
sijaan; valmis-tila ja ruksi ennallaan; kaikki valmiit -tila ennallaan. `jalkeen-…`-kuvat päivitetty (fi 1280 ja
360; en ja fi-easy 360). Kuvien "Olet tässä:" -rivin "x" on kuvausta varten asetetun tekaistun tallennuksen otsikko.
