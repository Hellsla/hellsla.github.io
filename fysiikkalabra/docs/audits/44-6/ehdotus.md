# Työjono 44.2 / §5: kurssipiirakka, ehdotus opettajan hyväksyttäväksi

Opettajan päätös (B 190): piirakka julkaistaan epävarmuusmerkinnän kanssa. Paikka, kuva ja tekstit (myös merkinnän sanamuoto) hyväksytään tässä PR:ssä. **Tämä PR on ehdotus: kuvaa ja tekstejä ei yhdistetä ennen opettajan hyväksyntää koordinaattorin kautta.**

## Paikka

`fy9-koe`-yksikkö, luku *Koe ja ajankäyttö*, uusi alaotsikko heti kohdan *Tehtävien valinta* jälkeen (kohta, jossa neuvotaan tutustumaan tehtäviin ennen valintaa). Perustelu: toimeksiannon §5 kuuluu §4:n ylioppilaskoeosioon, ja kartoituksen P0-2 vie kokeen rakenteen samaan yksikköön. Kuvan ja tekstin viereen ei tule uusia kortteja eikä painikkeita.

- **Ei jaettu tiedosto:** muuttuvat vain FY9:n omat tiedostot (`content/{fi,en,fi-easy}/units/fy9-koe/unit.md`, `figures.json` (en, fi-easy) ja `lessons/units/fy9-koe/figures.py`). `templates/`, `scripts/`, `site.css`, `lang/`, `curriculum.json` ja `local-courses.json` eivät muutu.
- **Riippuu PR:stä #1052 (44.1)**, joka muuttaa samaa `unit.md`:tä; tämä PR on sen päälle (PR:n base on #1052:n haara). Samaa kurssia ajetaan peräkkäin: yhdistä #1052 ensin.
- **Katselmoinnit vanhenevat:** `fy9-koe`:n sisältö muuttuu, joten sen kolme katselmointia on tehtävä uudelleen (delta) ennen kuin yksikkö pysyy sivustolla. Niitä ei ole tässä PR:ssä tehty (työ pysähtyy opettajan hyväksyntään).

## Kuva

`pie` (`lessons/units/fy9-koe/figures.py`): piirakka kahdeksasta moduulista, myötäpäivään FY1…FY8 kellon 12:sta 40° kierrettynä. Moduulitunnus ja kokonaisprosentti suoraan kuvassa johdeviivan päässä (väri ei ole ainoa tieto), ei erillistä selitetaulukkoa, tausta läpinäkyvä (SVG:llä ei ole taustasuorakulmiota; sivun kortti on sivuston oma), kuvan värit ovat sivuston kuvapaletista, tekstit LaTeX:lla. Kuvat: `fi-jalkeen-390.png`, `fi-jalkeen-1280.png` (ja `en-` ja `fi-easy-`). Ennen-tila: sama kohta ilman tätä lohkoa (*Tehtävien valinta* → *Ajankäyttö*); ulkoasun muutosta ei ole muualla. `check_layout.py` hyväksyi sivun 390 px:ssä kaikilla kolmella kielellä.

## Luvut (52 tehtävän otos, oma luokittelu)

Lähde: `docs/audits/2026-12-02-yo-fysiikka-luokittelu-tarkistus.md`, kohta 6. FY1 1 · FY2 2 · FY3 9 · FY4 9 · FY5 10 · FY6 8 · FY7 3 · FY8 10 tehtävää → **2 · 4 · 17 · 17 · 19 · 15 · 6 · 19 %** (kokonaisprosentit; summa 99 pyöristyksen takia).

**Huomio opettajalle:** toimeksiannon §5 lukujakauma (FY1 4 · FY2 9 · FY3 24 · FY4 25 · FY5 27 · FY6 22 · FY7 24 · FY8 25 / 160 eli 3 · 6 · 15 · 16 · 17 · 14 · 15 · 16 %) on eri aineisto kuin 52 tehtävän otos; otoksessa FY7 on 6 % (odotus 15 %). Koordinaattorin ohjeen mukaan kuva käyttää otosta. Jos opettaja haluaa kuvaan oman 160 tehtävän jakaumansa, vaihto on yksi rivi (`PIE` `figures.py`:ssä), mutta silloin merkinnän sanat "otos" ja "tulkinnanvaraisia" ovat toiset. Opettaja päättää kumpi.

## Tekstit (fi; en ja fi-easy pysyvän hyväksynnän A1 mukaan, jos fi hyväksytään)

**Alaotsikko:** *Mihin moduuleihin tehtävät jakautuvat*

**Johdanto:** Kuvassa on valinnaisten tehtävien (tehtävät 2–11) jakautuminen moduuleihin 52 tehtävän otoksessa. Otos on poimittu kaikista 16 kokeesta (kevät 2019 – syksy 2026). Jokainen tehtävä on luokiteltu yhteen pääosaan, vaikka moni tehtävä yhdistää useita moduuleja.

**Epävarmuusmerkintä:** **Alustava pedagoginen luokittelu, ei YTL:n virallinen tilasto.** Otos on pieni, ja osuudet on pyöristetty kokonaisprosenteiksi, joten ne ovat suuntaa antavia. Noin neljäsosa luokituksista oli tulkinnanvaraisia, ja noin puolet tehtävistä yhdistää kahta tai useampaa moduulia. FY1:n pieni osuus ei tarkoita, että mittaus- ja mallintamistaitoja ei tarvita: ne ovat mukana muiden moduulien tehtävissä, esimerkiksi kuvaajissa ja kokeiden suunnittelussa. Älä käytä jakaumaa tulevan kokeen sisällön ennustamiseen.

Luvut merkinnässä: tulkinnanvaraisia 12 / 52 (23 %), monimoduulisia 26 / 52 (50 %) (raportin kohdat 1 ja 7).

**Kuvan kuvaus (aria-label, fi):** Piirakkadiagrammi: fysiikan ylioppilaskokeen valinnaisten tehtävien (tehtävät 2–11) jakautuminen moduuleihin 52 tehtävän otoksessa, pyöristetyt osuudet. FY1 2 prosenttia, FY2 4, FY3 17, FY4 17, FY5 19, FY6 15, FY7 6 ja FY8 19 prosenttia. Alustava pedagoginen luokittelu, ei virallinen tilasto.

English and Selkeä suomi versions are in `content/en/units/fy9-koe/unit.md` and `content/fi-easy/units/fy9-koe/unit.md` (same place, same figure; the aria-labels in the `figures.json` files).

## Ei kopioitu, ei seurantaa

Ei tehtävätekstejä eikä tehtäväkohtaisia tietoja kuvassa tai sivulla; kuva on yhteenveto, ei linkkejä kokeisiin. Ei seurantaa eikä tallennusta.
