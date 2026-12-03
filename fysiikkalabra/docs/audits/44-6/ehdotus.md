# Työjono 44.2 / §5: kurssipiirakka, ehdotus opettajan hyväksyttäväksi

Opettajan päätös (B 190): piirakka julkaistaan epävarmuusmerkinnän kanssa. Paikka, kuva ja tekstit (myös merkinnän sanamuoto) hyväksytään tässä PR:ssä. **Tämä PR on ehdotus: kuvaa ja tekstejä ei yhdistetä ennen opettajan hyväksyntää koordinaattorin kautta.**

## Paikka

`fy9-koe`-yksikkö, luku *Koe ja ajankäyttö*, uusi alaotsikko heti kohdan *Tehtävien valinta* jälkeen (kohta, jossa neuvotaan tutustumaan tehtäviin ennen valintaa). Perustelu: toimeksiannon §5 kuuluu §4:n ylioppilaskoeosioon, ja kartoituksen P0-2 vie kokeen rakenteen samaan yksikköön. Kuvan ja tekstin viereen ei tule uusia kortteja eikä painikkeita.

- **Ei jaettu tiedosto:** muuttuvat vain FY9:n omat tiedostot (`content/{fi,en,fi-easy}/units/fy9-koe/unit.md`, `figures.json` (en, fi-easy) ja `lessons/units/fy9-koe/figures.py`). `templates/`, `scripts/`, `site.css`, `lang/`, `curriculum.json` ja `local-courses.json` eivät muutu.
- **Riippuu PR:stä #1052 (44.1)**, joka muuttaa samaa `unit.md`:tä; tämä PR on sen päälle (PR:n base on #1052:n haara). Samaa kurssia ajetaan peräkkäin: yhdistä #1052 ensin.
- **Katselmoinnit vanhenevat:** `fy9-koe`:n sisältö muuttuu, joten sen kolme katselmointia on tehtävä uudelleen (delta) ennen kuin yksikkö pysyy sivustolla. Niitä ei ole tässä PR:ssä tehty (työ pysähtyy opettajan hyväksyntään).

## Kuva

`pie` (`lessons/units/fy9-koe/figures.py`): piirakka kahdeksasta moduulista, myötäpäivään FY1…FY8 kellon 12:sta 40° kierrettynä. Moduulitunnus ja kokonaisprosentti suoraan kuvassa johdeviivan päässä (väri ei ole ainoa tieto), ei erillistä selitetaulukkoa, tausta läpinäkyvä (SVG:llä ei ole taustasuorakulmiota; sivun kortti on sivuston oma), kuvan värit ovat sivuston kuvapaletista, tekstit LaTeX:lla. Kuvat: `fi-jalkeen-390.png`, `fi-jalkeen-1280.png` (ja `en-` ja `fi-easy-`). Ennen-tila: sama kohta ilman tätä lohkoa (*Tehtävien valinta* → *Ajankäyttö*); ulkoasun muutosta ei ole muualla. `check_layout.py` hyväksyi sivun 390 px:ssä kaikilla kolmella kielellä.

## Luvut (160 tehtävää, opettajan jakauma; opettajan valinta b, 2026-12-03)

Lähde: toimeksiannon §5 (`docs/fy9/kehittaminen-toimeksianto-2026-12-02.md`): FY1 4 · FY2 9 · FY3 24 · FY4 25 · FY5 27 · FY6 22 · FY7 24 · FY8 25 tehtävää, yhteensä 160 → **3 · 6 · 15 · 16 · 17 · 14 · 15 · 16 %** (kokonaisprosentit, tavallinen pyöristys; summa 102 pyöristyksen takia). Kuva ei käytä 52 tehtävän otokseni luokitusta (`docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md`), jossa FY7 oli vain 6 %. Tämä jakauma on opettajan oma, eikä sitä ole tehtävä tehtävältä tarkistettu (raportti: 52 tehtävän otoksessa oma luokitukseni poikkesi FY7:n osalta).

## Tekstit (fi; en ja fi-easy pysyvän hyväksynnän A1 mukaan, jos fi hyväksytään)

**Alaotsikko:** *Mihin moduuleihin tehtävät jakautuvat*

**Johdanto:** Kuvassa on valinnaisten tehtävien (tehtävät 2–11) jakautuminen moduuleihin 16 kokeessa (kevät 2019 – syksy 2026), yhteensä 160 tehtävää. Jokainen tehtävä on luokiteltu yhteen pääosaan, vaikka moni tehtävä yhdistää useita moduuleja.

**Epävarmuusmerkintä (opettajan pyynnöstä lyhennetty 2026-12-03):** **Alustava luokittelu, ei YTL:n virallinen tilasto.** Osuudet ovat suuntaa antavia.

(en: *A preliminary classification, not an official YTL statistic. The shares are only a guide.* fi-easy: *Tämä on alustava luokittelu, ei YTL:n virallinen tilasto. Luvut näyttävät vain suunnan.*)

**Kuvan kuvaus (aria-label, fi):** Piirakkadiagrammi: fysiikan ylioppilaskokeen valinnaisten tehtävien (tehtävät 2–11) jakautuminen moduuleihin 16 kokeessa, yhteensä 160 tehtävää, pyöristetyt osuudet. FY1 3 prosenttia, FY2 6, FY3 15, FY4 16, FY5 17, FY6 14, FY7 15 ja FY8 16 prosenttia. Alustava luokittelu, ei virallinen tilasto.

English and Selkeä suomi versions are in `content/en/units/fy9-koe/unit.md` and `content/fi-easy/units/fy9-koe/unit.md` (same place, same figure; the aria-labels in the `figures.json` files).

## Ei kopioitu, ei seurantaa

Ei tehtävätekstejä eikä tehtäväkohtaisia tietoja kuvassa tai sivulla; kuva on yhteenveto, ei linkkejä kokeisiin. Ei seurantaa eikä tallennusta.
