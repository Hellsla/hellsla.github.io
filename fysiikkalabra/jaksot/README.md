# Jaksot: fysiikan moduulien ulkopuoliset opintojaksot

Jokainen jakso on yksi kansio. Rakenne on kaikissa sama, joten yhden jakson päivittäminen on samaa työtä kuin toisen.

```
jaksot/<id>/
  jakso.json        jakso suomeksi
  kohteet/          yksi tiedosto per kohde (ohje, työpaja, projekti)
  kuvat/            jakson SVG-kuvat (`kuva`-lohko); käännös voi tarjota oman `<kieli>/kuvat/`-tiedoston samalla nimellä
  kalvot/<id>/      opettajan oppituntikalvot, vain EN+FI (työjono 120; `scripts/oppituntikalvot.py`); sivuja ei rakenneta näistä
  en/, fi-easy/     käännös: jakso.json ja kohteet/ samoilla nimillä; puuttuva tiedosto näytetään suomeksi
assets/sims/<id>/<nimi>/   jakson simulaatiot (`simulaatio`-lohko): sim.js, valinnainen model.js ja sim.css; julkaistaan polkuun sims/<id>/<nimi>/
```

`jakso.json` alkaa aina samalla otsakkeella:

```json
"jakso": {"id": "<kansion nimi>", "status": "live" | "planned", "theme": "ahjo" | "kiviruukki" | "ruukkilabra"}
```

## Tavallisimmat päivitykset

| Haluan | Teen |
|---|---|
| korjata tekstiä | muokkaan riviä tiedostossa `jakso.json` (ja käännöksessä, jos sellainen on) |
| lisätä työpajan, ohjeen tai projektin | lisään tiedoston kansioon `kohteet/` |
| lisätä suunnitteilla olevan jakson etusivulle | teen kansion ja `jakso.json`-tiedoston, jossa on otsake (`"status": "planned"`) ja `"front": {"icon", "title", "text"}`; koodia ei tarvita (malli: `esimerkkijakso/`) |
| julkaista uuden jakson ilman omaa koodia | kirjoitan sivut lohkoina kohtaan `"pages"` ja vaihdan tilaksi `"live"` (mallit: `kilparobo/jakso.json` ja `tests/jaksot/koejakso/`) |
| muuttaa Kilparobotiikan tekstiä, korttia, vaihetta tai linkkiä | muokkaan tiedostoa `kilparobo/jakso.json` (ja `kilparobo/en/jakso.json`); koodiin ei kosketa |

Ikonin koodi on `scripts/module_icons.py`:n listalta; uusi ikoni on SVG kansiossa `assets/shared/module-icons/`.

## Sivut lohkoina (jakso ilman omaa koodia)

```json
"title": "Esimerkkijakso",
"front": {"icon": "DRONELABRA", "title": "Esimerkkijakso", "text": "Rakenna, ohjelmoi ja lennätä drooni."},
"pages": [
  {"file": "esimerkkijakso.html", "title": "Esimerkkijakso", "nav": "Aloitus", "lead": "…",
   "blocks": [
     {"type": "teksti", "id": "mika", "title": "Mikä Esimerkkijakso on", "text": ["kappale", "kappale"]},
     {"type": "lista", "id": "alkuun", "title": "Näin pääset alkuun", "ordered": true, "items": ["…", "…"]},
     {"type": "kortit", "id": "tyopajat", "title": "Työpajat", "from": "kohteet"},
     {"type": "linkit", "id": "lisaa", "title": "Lisää", "links": [{"title": "…", "href": "esimerkkijakso-turvallisuus.html"}, {"title": "…", "url": "https://…"}]}
   ]}
]
```

- Ensimmäisen sivun tiedosto on `<id>.html`, muiden `<id>-<nimi>.html`.
- `kortit` näyttää joko annetut kortit (`"cards": [{"title", "text", "href"}]`) tai yhden kortin jokaisesta `kohteet/`-tiedostosta: `{"id", "title", "text", "status": "valmis" | "idea" | "luonnos", "order"}`. Muu kuin valmis kohde näyttää tilansa sanana.
- Sivut käyttävät samoja osia kuin Kilparobotiikan sivut, jakson omassa teemassa.

## Lohkot

Yksinkertaisimmat lohkot ovat `teksti`, `lista`, `kortit` ja `linkit` (yllä). Loput ovat osia, joista Kilparobotiikan
sivut on rakennettu; mikä tahansa jakso voi käyttää niitä. Malli jokaisesta on tiedostossa `kilparobo/jakso.json`.

| Lohko | Mitä se näyttää |
|---|---|
| `pikavalikko` | numeroidut pikalinkit sivun alussa |
| `nyt` | mitä juuri nyt tehdään; tyhjä teksti sanoo, ettei uutta ole |
| `kokemukset` | aiemmat tapahtumat, opiskelijoiden kokemukset ja tulevat tapahtumat |
| `sarakkeet` | muutama rinnakkainen lista otsikoineen |
| `johdanto` | kappale ja huomiolaatikko linkkeineen, ilman otsikkoa |
| `polku` | vaiheet: tavoite, aiheet, harjoitus, mentorin vinkki, näyttö ja linkit |
| `ohjelinkit` | lista ulkoisia ohjeita selityksineen |
| `kausi` | kauden vaiheet kysymyksineen ja tuotoksineen |
| `paivakirja` | kysymykset ja kopioitava tai ladattava tekstipohja |
| `periaate` | yksi korostettu lause |
| `rinnakkain` | kaksi lohkoa vierekkäin |
| `kappale` | yksi kappale |
| `taidot` | taitokortit: mistä taidon tunnistaa ja mikä on näyttö |
| `varoitukset` | luonnosmerkintä ja pysäytysohje |
| `roolit` | mentorin ja opettajan vastuut erikseen |
| `turva-aiheet` | turvallisuusaiheet ikoneineen |
| `loppulinkit` | loppulause ja viralliset linkit |
| `kuva` | kuva jakson kansiosta `kuvat/`: SVG (sivuun sellaisenaan, ei skriptiä eikä ulkoisia osoitteita; merkinnät LaTeXina) tai jpg, png, webp (paikallinen tiedosto, `width` ja `height` pikseleinä, enintään 1,5 MB, ei linkitystä muualta); pakolliset `alt` ja `caption`, valinnaiset `credit` `{text, url?, short?}` (lähde, tekijä, lisenssi: kuvatekstin alla yksi lyhyt rivi "Image: <short>", jonka `short` annetaan tai poimitaan tekstin kohdasta "Image credit: X." / "Photo credit: X." / "Credit: X.", ja koko teksti linkkeineen suljetussa `<details>`-osassa "Source and licence" (jakson `ui` `credit_label`, `credit_more`); credit ilman lyhyttä muotoa näkyy kokonaan kuten ennen) ja `wide` (koko sivun leveys, sivun avauskuvalle) |
| `taulukko` | taulukko: `head`, `rows` (rivin ensimmäinen solu on sen otsikko) |
| `vertailu` | vertailutaulukko: `head` (vertailtavat), `rows` `{label, cells}`, solu voi olla `{t, rel}` (palkki 0…1); `ahjo.js` lisää jokaiselle sarakkeelle painikkeen (ilman skriptiä kaikki sarakkeet näkyvät) |
| `simulaatio` | simulaatio kuten oppituntisivulla: canvas, simulaation oma nopeusvalinta (hidas · normaali · nopea), vain merkinnät ja arvot canvasilla ja kolme suljettua laatikkoa. Kentät: `id`, `title`, `lead` (enintään 30 sanaa, laatikoiden alla), `sim` (kansion nimi kansiossa `assets/sims/<jakson id>/`; puuttuva kansio on rakennusvirhe), `howto`, `model`, `calc` (kappaleiden listat laatikoihin Käyttöohje, Mallin oletukset ja Laskennan selitys; otsikot ovat oppituntisivun samat, ei uutta käyttöliittymätekstiä). Simulaation omat tekstit ovat `lang/<kieli>.json`-tiedostossa kohdassa `sims.<nimi>`; staattinen simulaatio lisätään listaan `STATIC` (`templates/sim-embed.js`, nimi `<jakson id>/<nimi>`). Yksi simulaatio sivulla, ei `rinnakkain`-lohkon sisällä |
| `avattava` | suljettu laatikko (natiivi `<details>`, ei skriptiä, näppäimistöllä avattava, tulostuu auki): `summary` (painikkeen teksti kirjoittajan sanoin, esim. malliratkaisulle "Näytä ratkaisu"), `blocks`: `teksti`, `lista`, `taulukko` (vaatii `caption`) tai `kappale` (näyttökaava on kappale `"$$…$$"`) ilman otsikkoa; ei sisäkkäistä `avattava`- tai `simulaatio`-lohkoa; valinnainen `id` |

Lukuja ja yksiköitä kirjoitetaan LaTeXina `$…$` (KaTeX ladataan sivulle, kun teksti sisältää `$…$`).

Kenttien nimet ovat tiedoston `scripts/jaksot.py` kommentissa lohkokirjaston alussa. Ikonien nimet: `scripts/jaksot.py`
`ICONS`.

## Jakso, joka on myös rekisterin opintojakso

Kilparobotiikan etusivu on samalla opintojakson sivu (`local-courses.json`, koodi `KILPAROBO`). Silloin otsakkeessa on
`"course": "KILPAROBO"`, ensimmäinen sivu on `KILPAROBO.html`, ja sen otsikkolohko, kuvat ja opiskelijoiden kokemukset
tulevat rekisteristä. Etusivun rivi tulee myös sieltä.

## Jaksot, joilla on oma datamuoto

Ahjon ja LUMA-tutorin sisällöllä on oma rakenteensa (oppitunnit, aineistopankki, työpajat, lomakepohjat), joten niiden
`jakso.json` ei ole `pages`-muodossa. Sivut ovat silti lohkoja: `scripts/ahjo.py` ja `scripts/lumatutor.py` koostavat
jokaisen sivun lohkolistaksi datasta, ja `jaksot.draw()` piirtää sen. Kumpikaan moduuli ei kirjoita sivun HTML:ää.
Yhteiset lohkot (`osio`, `skripti`) ja osat (osio, lista, valikko, ulkoinen linkki) ovat tiedostossa `scripts/jaksot.py`;
Ahjon lohkot (`ahjo-…`) tiedostossa `scripts/lohkot_ahjo.py` ja LUMA-tutorin (`lt-…`) tiedostossa
`scripts/lohkot_lumatutor.py`. Näitä lohkoja ei voi kirjoittaa `jakso.json`:n `pages`-kenttään.

Kilparobotiikan sivut tehdään `jakso.json`:n lohkoista; `scripts/kilparobo.py`:ssä on enää jakson omat säännöt (vain
VEXin ja RECF:n viralliset linkit, kahdeksan kausivaihetta, viisi polun vaihetta). Tiedostojen paikat ja kielten
varajärjestyksen tietää vain `scripts/jaksot.py`.

## Tarkistus

```bash
python scripts/jaksot.py
```

listaa jaksot ja tarkistaa otsakkeet, sivut, kohteet ja käännökset. `scripts/build.py` ajaa saman, ja `scripts/test_jaksot.py` testaa rakenteen.

## Oppitunti: vaiheet (71.8b)

Sivu, joka on oppitunti, saa lohkojensa lisäksi `"stages"`: 2–7 vaihetta `{"id", "title", "blocks": [...]}`. Sivulle piirtyy
vaihepalkki (sticky, puhelimella yksi painike "3/6 Investigate") ja jokainen vaihe omana osionaan; vaiheen nimen kirjoittaja
päättää (Start · Learn · Investigate · Challenge · Exercises · Wrap-up tai esim. Valmistele · Tee · Testaa · Esittele).
`"blocks"` pysyy sivun ainoana sisältölistana: jokainen sen lohko on tasan yhdessä vaiheessa (`validate_pages`), mikään ei putoa pois.
Vaiheen alkio on lohkon id tai `[id, id]` (kaksi rinnakkain leveällä), `{"beside": [kuva, lyhyt lohko]}` (kuva ja tavoitekortti
rinnakkain) tai `{"task": [tehtävän lohko, ratkaisun avattava], "extra": [id]}` (tehtävä ja ratkaisu yhdessä kortissa). Lohkolla
voi olla `"open": false` (suljettu laatikko, otsikko ja rivien lukumäärä; tulostus avaa), `"class": "jk-why"` (kysymys erotettuna)
ja järjestetyllä listalla `"list_class": "jk-strip"` (askeleet numeroituina korteina). Sivu ilman `stages`-kenttää piirtyy kuten ennen.
Teema on neljä CSS-muuttujaa (`--jk-main`, `--jk-accent`, `--jk-soft`, `--jk-tint`; `site.css`, loppu); Kiviruukin arvot tulevat `kr-theme`:stä.
Pohjaa ei sidota FY:n tallennettuun etenemiseen (ei Jatka-riviä, itsearviointia eikä Ääneenlukua; B 355). Malli: TSC Lesson 2.
