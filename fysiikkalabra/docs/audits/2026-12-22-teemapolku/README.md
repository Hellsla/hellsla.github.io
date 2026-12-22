# 88.6 Teemapolun pilotti "Mitä pinta-ala kertoo?": luonnos opettajalle

Suunnitelma: `docs/briefs/itsenainen-opiskelu-2026-12-13-suunnitelma.md` kohta 88.6 (B 416). Tämä on **luonnos**: sivustoa,
`templates/`- tai `scripts/`-tiedostoja ei ole muutettu. Uuden sivun lisääminen vaatii opettajan päätöksen.

## Tiedostot

- `tekstit.md`: kaikki uudet tekstit sanatarkasti (fi, en, fi-easy).
- `malli.html`: suomenkielisen sivun HTML-malli (yksi tiedosto; ei skriptejä, joten tarkistus ei toimi siinä, mallivastaus avautuu).
- `sivu-<kieli>-<390|1280>.png`: koko sivu. `siirtokysymys-auki-*.png`: mallivastaus auki.
- `fy9-rivi-*.png`: paikka FY9-kurssisivulla.

- `review-pedagogiikka.md`: pedagogiikkakatselmointi, PASS teksteille. Sen jälkeen mallivastauksen b-kohta jaettiin kolmeen
  ketjuun (ΔV₁, ΔV₂, summa), koska yksi rivi leikkautui 390 px:llä; luvut ovat samat, katselmoija ei ole nähnyt tätä jakoa.
  Toteutuksessa `check_layout.py` avaa mallivastauksen 360 px:llä kaikilla kielillä.
- 1280 px:n kapea vasen palsta on sama asettelu kuin nykyisillä minikoesivuilla.

## Tehtävät tarkistettu (2026-12-22)

| Tehtävä | Vastaus | Kuvaaja | Sopii |
|---|---|---|---|
| fy3-2-L1-04 | 190 J | voima–matka, porras | kyllä |
| fy4-2-L1-07 | 22,5 m | nopeus–aika, suora (puolisuunnikas) | kyllä |
| fy6-6-L2-09 | 780 kJ | teho–aika, porras; yksikkömuunnos min → s | kyllä |
| fy6-9-L1-05 | 4,0 Ah | virta–aika, porras | kyllä |

Tehtävien tekstit, vastaukset, ratkaisut ja kuvat ovat samat kuin suunnitelmaa tehtäessä, kaikissa kolmessa kielessä.
Negatiivista pinta-alaa ei ole yhdessäkään neljästä, joten se on siirtokysymyksessä.

## Sivun rakenne

1. Murupolku `Ruukkilabra › FY9 › Mitä pinta-ala kertoo?`.
2. Otsikkoalue: ylärivi "FY9 · Teemapolku", h1, johdanto (55 sanaa suomeksi, 83 englanniksi).
3. Neljä korttia suunnitelman järjestyksessä (FY3, FY4, FY6, FY6). Jokaisessa numero ja akselien suureet otsikkona, linkki
   lukuun ja luvun oma tehtävä: kuva, vastauskenttä, Vastaus, Ratkaisu, ratkaisun kirjoitus. Luvun tehtävänumero ja
   Ydintehtävä-merkit jätetään pois.
4. Siirtokysymys (uusi): vesisäiliön tilavuusvirta, kohdat a–d, oma vastaus, sitten mallivastaus ja arviointi. Painike on
   lukossa, kunnes kenttään on kirjoitettu (nykyinen toiminta).

Siirtokysymyksessä on neljää tehtävää vastaava uusi tilanne, negatiivinen pinta-ala, kokonaismäärä vastaan muutos (sama ero kuin
matkalla ja siirtymällä) ja vastaesimerkki (paikan kuvaaja). Yhdistävä ajatus on vasta mallivastauksessa, ei johdannossa.

## Paikka sivustolla

- Osoite: `fy9-polku-pinta-ala.html` (myös `en/`, `fi-easy/`).
- Linkki vain FY9-kurssisivulta: oma laatikko "Teemapolut" lukukorttien jälkeen, ennen Omaa etenemistä (`fy9-rivi-*.png`).
- Ei linkkiä FY3-, FY4- eikä FY6-luvuista, koska FY6:n tehtävät olisivat etuajassa (suunnitelman riski).

## Toteutuksessa huomattavaa (löytyi mallia tehdessä)

- **Suunnitelman `koetila.card_of` ei käy.** Se leikkaa vain `div.activity`-kortit; nämä neljä ovat lukusivun `<li>`-kortteja.
  `scripts/polku.py` tarvitsee oman leikkauksen ja testin (tunnisteet yksilöllisiä, neljä korttia löytyy joka kielellä).
- Kortit pitää sijoittaa `#exercises`-alueelle, jotta `lesson.js` liittää ratkaisun kirjoituksen ja Tarkista-toiminnon.
- **Tallennus:** "tehty" (`ruukkilabra:tarkistettu`) ja kirjoitettu ratkaisu ovat tehtävätunnisteen mukaan, joten ne ovat samat kuin
  luvussa. Kirjoitettu lukuarvo tallentuu sivukohtaisesti (`ruukkilabra:vastaukset:<sivu>`), joten se ei näy luvussa.
  Suunnitelman kriteeri "tallenne samalla tunnisteella" täyttyy näin; lukuarvon jakaminen vaatisi muutoksen `lesson.js`:ään.
- Siirtokysymyksen kuva on mallissa käsin piirretty SVG. Toteutuksessa se tehdään figures-putkella ja katselmoidaan.
- Uudet tiedostot: `kertaus/polut.json`, `scripts/polku.py`; muutokset `build.py`, `ci_scope.py`, `lang/`. Jaettu muutos, joten
  se ajetaan yksin (juuren `CLAUDE.md` kohta 3).
- **88.2** (virhekohtainen palaute FY9-tehtäviin), jonka varaan suunnitelma laskee, ei ole mainissa. Sivu toimii ilman sitä.

## Päätökset opettajalle

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Lisätäänkö uusi sivu näillä teksteillä (kolme kieltä)? | Kyllä. |
| 2 | Paikka: oma "Teemapolut"-laatikko FY9-sivulla vai kuudes linkki aloituslohkoon? | Oma laatikko: aloituslohkossa on jo viisi linkkiä. |
| 3 | Saako siirtokysymykseen uuden kuvan? | Kyllä: pinta-alakysymys ilman kuvaajaa harjoittelisi vain laskemista. |
| 4 | Odotetaanko 88.2:ta? | Ei: virhepalaute tulee kortteihin myöhemmin, jos se tehdään lukusivuille. |

Toista polkua (*Kulmakerroin fysiikassa*) ei aloiteta ennen kuin opettaja on nähnyt tämän.
