# Yhteiset osat (työjono 111.5, B 1034): näytteet ja tekstit opettajan hyväksyttäviksi

Kohdat A ja B hyväksyttiin 2026-12-25 (B 1035) ja kohta C (demotila) samoin (B 1036). Kuvat: `kuvat/`.

## A) Simulaatiokirjasto: haku ja suodattimet

- Sama komponentti kuin tutkimuspankissa (`templates/invfilter.js`, `.bank-filter`): hakukenttä, Moduuli, Aihealue, Näytä kaikki, lukumäärä.
- Aihealue = moduulin nykyiset teemat (`curriculum.json` `themes`, ryhmitelty moduuleittain). Muita suodattimia ei lisätty.
- Haku lukee luvun, moduulin ja teeman nimet, luvun tavoitteet ja sanaston (kielen mukaan) sekä `haku-synonyymit.tsv`:n synonyymit.
- FY1–FY8-pikalinkeistä näkyvät vain moduulit, joilla on osumia (B 1035).
- Ilman JavaScriptiä lomake on piilossa ja kaikki 97 ruutua näkyvät. Esikatselukuvat ja `#tutki`-linkit ennallaan.
- Kuvat: `kirjasto-390/1280.png`, `kirjasto-haku-390/1280.png`, `kirjasto-tyhja-390.png`.

## B) Tutkimusaineiston CSV-vienti

- Jokaisen kokeen taulukossa on Kopioi taulukko -painikkeen vieressä nykyinen lataa-kuvake (nimi "Lataa CSV"). Kurssitiedostoja ei muutettu.
- Ensimmäinen rivi kertoo, että aineisto on simulaation tuottama. Sitten otsikot (suure ja yksikkö, kuten taulukossa) ja rivit.
- fi ja selkosuomi: sarake-erotin `;`, desimaalipilkku. en: `,` ja desimaalipiste. UTF-8 ja BOM. Tiedoston nimi `ruukkilabra-<luku>-koe<n>-simuloitu.csv`.
- Kokeet, joissa on `export`-avain (52.1, Graphical Analysis -muoto), säilyvät ennallaan. Sisällössä niitä ei vielä ole.
- Kuva: `vienti-390.png`, `vienti-1280.png`.
- Kapea näyttö: CSV-kuvake on viides painike. Jo ennestään viiden painikkeen kokeissa käytössä ollut tiiviimpi väli koskee nyt kaikkia kokeita, joten painikkeet pysyvät yhdellä rivillä. Kuva: `painikkeet-390-nyt-uusi.png`.

## C) Opettajan demonstraatiotila

- Suurennetussa näkymässä painikkeet **Demotila** ja (demotilassa) **Piilota lukemat** sekä näppäinohje (ei näy kosketusnäytöllä, `pointer: coarse`). Kun lukemat on piilotettu, painikkeessa lukee **Näytä lukemat**.
- Demotila: suuremmat lukemat, tekstit ja säätimet. Piilota lukemat piilottaa lukemaruudun ja kuvan ne nimiöt, joissa on arvo (esim. `v = 3 m/s`, `10 N`). Asteikkojen numerot ja suureiden tunnukset jäävät.
- Näppäimet: välilyönti = simulaation ensimmäinen painike (Käynnistä/Tauko; ilman painiketta tauko), R = alkutila, H = lukemat, Esc = sulje.
- Suora linkki: `<luku>.html?demo=1#tutki`. Mitään ei tallenneta.
- Kuvat: `demo-390/1280/1920.png`, `demo-piilossa-390/1280/1920.png`.
- Rajaukset: kuvaaja ja animaatio näkyvät myös lukemat piilotettuina (ne paljastavat osan tuloksesta). Simulaatiossa, joka piirtää arvon tavallisena tekstinä (ei LaTeX), se jää näkyviin. Koko näyttö aukeaa painikkeesta; suora linkki avaa kiinteän kerroksen, koska selain sallii koko näytön vain painalluksesta.
- Korjattu samalla: ilman Fullscreen-APIa (esim. iPad, suora linkki) leveällä ruudulla kokeen teksti ja vaihepalkki piirtyivät suurennetun simulaation päälle (`site.css`, `.lab-side` ei ole suurennettuna sticky).

## Kaikki uudet näkyvät tekstit

| Avain | fi | en | selkosuomi |
|---|---|---|---|
| `simulaatiot.filter_label` (ruudunlukijalle) | Suodata simulaatioita | Filter simulations | Valitse simulaatioita |
| `simulaatiot.filter_search` | Hae aiheella tai käsitteellä | Search by topic or concept | Hae aiheella tai käsitteellä |
| `simulaatiot.filter_module` | Moduuli | Module | Moduuli |
| `simulaatiot.filter_none` | Yksikään simulaatio ei vastaa valintoja. Muuta valintoja tai näytä kaikki. | No simulation matches your choices. Change them or show all. | Yhtään simulaatiota ei löytynyt. Muuta valintoja tai näytä kaikki. |
| `simulaatiot.filter_count` | Näytetään {shown}/{total} simulaatiota. | Showing {shown}/{total} simulations. | Näytetään {shown}/{total} simulaatiota. |
| `js.csv_note` (CSV-tiedoston 1. rivi) | Aineisto on simulaation tuottama (Ruukkilabra, {{page}}, koe {{n}}). Se ei ole mittausaineistoa. | Data produced by a simulation (Ruukkilabra, {{page}}, experiment {{n}}). Not measured data. | Tiedot ovat simulaatiosta (Ruukkilabra, {{page}}, koe {{n}}). Ne eivät ole oikeita mittauksia. |
| `js.sim_demo` | Demotila | Demo mode | Demotila |
| `js.sim_demo_hide` | Piilota lukemat | Hide readings | Piilota lukemat |
| `js.sim_demo_show` | Näytä lukemat | Show readings | Näytä lukemat |
| `js.sim_demo_keys` | Välilyönti: käynnistä tai tauko · R: alkutila · H: lukemat · Esc: sulje | Space: start or pause · R: start state · H: readings · Esc: close | Välilyönti: käynnistä tai pysäytä · R: alkuun · H: lukemat · Esc: sulje |

Näkyviin tulevat lisäksi sivustolla jo olevat tekstit: "Kaikki", "Näytä kaikki" ja "Aihealue" (tutkimuspankki) sekä "Lataa CSV" (painikkeen nimi ja työkaluvihje).

## D) Testit

`scripts/test_sim_yhteiset.py` (CI). Yhteinen "sama tila" -testi vertaa simulaation tilaa (`simState`), mittaustaulukkoa ja CSV-tiedostoa. Kuvaajan ja lukemien yhtenevyyttä ei voi todentaa yhteisellä koodilla: kuvaaja on piirretty canvasille kunkin simulaation omassa `sim.js`:ssä, joten se kuuluu kurssikohtaisiin testeihin (111.6).
