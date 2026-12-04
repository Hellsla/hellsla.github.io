# Esitietokartta: suunnitelma (2026-12-04)

Pelkkä suunnitelma, ei toteutusta. Tekijä: suunnittelusessio, haara `claude/esitietokartta-suunnitelma`. Opettajan tehtävänanto
(2026-12-04) on suunnitelman perusta. Mitään tässä ei oteta käyttöön ennen opettajan hyväksyntää koordinaattorin kautta
(repon juuren `CLAUDE.md` sääntö 5). Kaikki uudet näkyvät tekstit ovat ehdotuksia ja ne on koottu kohtaan 9 kolmella kielellä.

## 1. Yhteenveto: viisi tärkeintä kohtaa

1. **Esitietoja on jo, mutta ne ovat vapaata tekstiä.** Jokaisen 113 luvun `inquiry.json`:ssa on lista `prior`
   (*Pohjatiedot*): 275 riviä, 1–4 per luku, enintään viisi siis jo nyt. Rivi päättyy `(luku *Otsikko*)`, ja sivu muuttaa
   sen linkiksi vertaamalla otsikkoa lukujen otsikoihin. Kohde on siis otsikkomerkkijono, ei tunniste; kolme kielioppia
   (fi, en, fi-easy) pitävät omia kopioitaan. Karttaa ei rakenneta uutena listana vaan **korvataan `prior` tietoon
   perustuvalla, tunnisteisella listalla** (ei toista "Pohjatiedot"-lohkoa luvun alkuun).
2. **Tietomuoto: `prior` curriculum.json:n luvun merkintään** `prerequisites`:n viereen. Jokainen esitieto on
   `{"to": "<kohde>", "use": "<yksi rivi: mihin tässä luvussa>"}`. Kohde on joko luku (`fy1-4`), käsitekortti (`card:fy4-nopeus`;
   kortin tunniste on pysyvä ja kortti tietää oman lukunsa), lukion matematiikan aihe (`math:vektorit`, ei sivustolla) tai
   peruskoulun tieto (`basic:…`). Käännökset (en, fi-easy) ovat luvun `meta.json`:ssa samalla avaimella. Sivun lista,
   käänteinen näkymä ja oppimispolku syntyvät tästä; mitään ei kirjoiteta käsin lukuun.
3. **Koneellinen tarkistus** (`scripts/needs.py check`, CI): enintään 5; jokainen kohde on olemassa; ei kehäviittausta;
   samassa moduulissa kohde on aiemmin kuin kuluttaja (luetteloidun lukujärjestyksen mukaan, ei tunnuksen numeron);
   **moduulien väliset viitteet sallitaan, koska opetussuunnitelma ei sido moduulien järjestystä**, mutta ne eivät saa
   muodostaa kehää. Nykyinen aineisto (`prior`-rivit jäsennettynä) läpäisee nämä jo nyt: ei yhtään eteenpäin viittaavaa
   saman moduulin riviä, ja kaikki 40 moduulien välistä viitettä osoittavat pienempinumeroiseen moduuliin, joten ei kehiä.
4. **Ulkoasu puhelimella: lohko korvaa nykyisen *Pohjatiedot*-lohkon eikä lisää uutta.** Mitattu (360 px, fy4-5):
   Pohjatiedot alkaa jo nyt 999 px:n kohdalla ja vie 111 px; se on siis ensimmäisen näytön alapuolella. Ehdotus: suljettu
   `<details>`-rivi yhden rivin korkuisena (noin 48–56 px), sama otsikko ja lukumäärä, ei uutta tekstiä. Kartta ei työnnä luvun
   alkua pois, vaan tekee sen vähän lyhyemmäksi.
5. **Oppimispolku saa kartasta valmiina**: vakaat kohdetunnisteet (kortti, luku, matematiikka), lukujärjestys ilman FY1…FY8-oletusta,
   transitiivinen sulkeuma ja käänteinen indeksi lasketaan, ja `needs.json` julkaistaan selaimelle. Alkutestin kysymykset
   liitetään kohdetunnisteeseen polun omassa tiedostossa, joten karttaa ei tarvitse rakentaa uudelleen (kohta 8).

**Päätettävät asiat (ratkaistu, ks. "Päätökset")** (otsikot; vaihtoehdot ja suositukset kohdassa 10): P1 otsikon nimi, P2 tallennuspaikka,
P3 rivin muoto ja kohteen raekoko, P4 matematiikan ja arkitiedon merkintä, P5 käänteinen näkymä oppilaalle, P6 pilottikurssi,
P7 jaetun tiedoston sääntö täyttö-PR:ille, P8 linkin kohde, P9 sanasto vai kortti, P10 hyväksyntätapa riveille.

## Päätökset (opettaja 2026-12-04, B 234–235)

Opettaja päätti "Mennään suositusten mukaan" (B 234–235, kirjaus PR #1092; koordinaattorin välittämä viesti). Kaikki päätettävät asiat on ratkaistu:

| # | Päätös |
|---|---|
| P1 | A: säilytetään *Pohjatiedot* (ei uutta otsikkotekstiä; T1 ei tule) |
| P2 | A: curriculum.json, luvun kenttä `prior`; käännökset `meta.json`:eissa |
| P3 | A: kohde + yksi `use`-rivi; kohde pääsääntöisesti kortti |
| P4 | A: matematiikka omana tyyppinä (`math:`), arki- ja yläkouluasiat pudotetaan listalta |
| P5 | A: ei oppilasnäkymää käänteiselle; vain indeksi, raportti ja `needs.json` |
| P6 | A: pilotti FY4 |
| P7 | B: kurssikohtaiset täyttö-PR:t saavat kulkea rinnakkain (vain yhden kurssin `prior`-kenttä ja kyseisen kurssin `meta.json`-tiedostot; oma CI vihreä, ei ristiriitaa) |
| P8 | A: linkki kortin luvun sivulle |
| P9 | A: käsite = kortti (ei sanaston tunnisteita) |
| P10 | A: vanhat rivit sanasta sanaan, uudet ja muutetut hyväksyntätaulukolla |

Tekstit **T2** (matematiikkarivin merkki) ja **T4** (matematiikkarekisterin pilottiaiheet) on hyväksytty sellaisina kuin kohdassa 9 ne on kirjoitettu. T3, T5 ja T1 eivät tule käyttöön (P4 A, P8 A, P1 A). Jokainen uusi `use`-rivi hyväksytään edelleen kurssikohtaisella taulukolla (P10). Alla olevat kohdat 10–13 ovat päätösten perustelu; kohdan 10 suositukset ovat nyt päätöksiä.

## 2. Mitä repossa jo on (luettu tiedostoista, ei oletettu)

| Asia | Tilanne (2026-12-04, `main` 9a015df8) |
|---|---|
| Luvut | 113 lukua, FY1–FY8: 8 + 8 + 16 + 16 + 17 + 16 + 16 + 16 (`curriculum.json`, `lessons`-lista; tunnukset `fy4-12`…`fy4-16` ovat listassa muiden välissä, joten **järjestys on listan järjestys, ei tunnuksen numero**) |
| `prerequisites` luvun merkinnässä | 0 esitietoa: 11 lukua, 1: 84, 2: 16, 3: 2; kaikki samaa kurssia, kaikki olemassa. Karkea luku-tason järjestys, jota `lint_lesson.py`, `review_packet.py` ja `new_course.py` käyttävät |
| `prior` (*Pohjatiedot*) `inquiry.json`:ssa | 275 riviä: 1 rivi 6 luvussa, 2 rivi 56:ssa, 3 rivi 47:ssä, 4 rivi 4:ssä; ≤5 täyttyy jo. 264 riviä päättyy `(luku *Otsikko*)`, 259 ratkeaa luvuksi otsikon perusteella, 5 ei ratkea (esim. otsikko lyhennetty tai kaksi viitettä samalla rivillä), 11 riviä on ilman lukua (matematiikka, arkitieto, yläkoulu) |
| Moduulien väliset `prior`-viitteet | 40 kpl, kaikki pienempinumeroisesta isompaan moduuliin (FY4→FY5 13, FY5→FY7 5, FY2→FY6 3, FY4→FY6 3, FY1→FY2 3, jne.); saman moduulin eteenpäin viittaavia 0 |
| Kolme kieltä | `prior` on erikseen `content/fi`, `en`, `fi-easy`:n `inquiry.json`:ssa; fi-easy-rivi voi olla pidempi kuin fi-rivi (fy4-5: lisälause) |
| Käsitekortit | `kortit/fy1…fy8.json`: 691 korttia, tunnisteet yksilölliset (`fy4-newtonin-toinen-laki`), `luku` kertoo kortin luvun, `id` on pysyvä (oppilaan kertauspakka on avaimella `ruukkilabra:kortit`), englanti `kortit/en/` |
| Sanasto | `glossary.json`: 472 termiä, ei tunnisteita; kentät `term`, `definition`, `lessons`, `see_also`, `locked` |
| Linkitys | `inquiry.py: prior_html` + `chapter_href` (otsikosta sivuun; "kohde on linkki", opettaja 2026-12-01) |
| Mitään valmista kartaa ei ole | `grep` ei löydä esitieto-/kartta-koodia; `needs` on varattu `ahjo.py`:ssä toiseen käyttöön (varusteet), joten **avaimeksi ehdotetaan `prior`** (jatkuvuus: sama nimi kuin `inquiry.json`:ssa ja lang-avain `inquiry.prior`) |
| Ensimmäinen näyttö | fy4-5 360 px:llä (Playwright, 360×640, paikallinen esikatselu): otsikko y=233, kuva+tavoitteet 296–951, Pohjatiedot 999–1110, seuraava lohko 1146. Pohjatiedot ei ole ensimmäisellä näytöllä nytkään |

Seuraus: kolme asiaa on **valmiina**, ja suunnitelma rakentuu niiden päälle: `prerequisites` pysyy karkeana järjestyksenä,
`prior` muutetaan tunnisteiseksi, ja kortit tarjoavat käsitetason kohteet ilman uutta rekisteriä.

## 3. Tietomuoto

### 3.1 Kenttä

curriculum.json, luvun merkintä (uusi valinnainen kenttä `prior`, enintään 5 alkiota, järjestys = tärkeysjärjestys):

```json
"prior": [ { "to": "<kohde>", "use": "<yksi suomenkielinen rivi>" } ]
```

Kohdetyypit (etuliite kertoo tyypin; tunnisteet ovat pysyviä):

| `to` | Merkitys | Näkyy linkkinä | Tarkistus |
|---|---|---|---|
| `fy4-1` | koko luku | kyllä, luvun sivulle | tunniste on `curriculum.json`:ssa |
| `card:fy4-nopeus` | käsitekortti (kortti tuo oman lukunsa) | kyllä, sama luku (P8) | tunniste on `kortit/*.json`:ssa |
| `math:vektorit` | lukion matematiikan aihe, ei sivustolla | ei, merkitään erikseen | tunniste on matematiikkarekisterissä |
| `basic:potenssi` | peruskoulun tieto (valinnainen, P4) | ei | tunniste on rekisterissä |

Matematiikkarekisteri on pieni tiedosto (ehdotus `esitiedot-matematiikka.json` luvun `curriculum.json`:n vieressä):
`{"id": "vektorit", "fi": "…", "en": "…", "fi-easy": "…", "lops": "<kurssi lähteen mukaan>"}`. Kurssikoodit (esim. pitkän ja
lyhyen matematiikan kurssit) tarkistetaan LOPS 2019:n lähteestä toteutuksessa; **tässä suunnitelmassa ei väitetä koodeja**.
Rekisterin nimet ovat uusia näkyviä tekstejä (kohta 9).

Sama luku ei saa esiintyä kahdesti, eikä kortti ja sen oma luku kumpikin samassa luettelossa (ylimääräinen).

### 3.2 Rivi ja kielet

`use` on yksi rivi (ehdotus: enintään 90 merkkiä suomeksi, ei rivinvaihtoa), joka vastaa kysymykseen *mihin tätä tässä luvussa
tarvitaan*. Kohteen nimi (luvun otsikko tai kortin käsite) tulee kohteesta eikä sitä kirjoiteta riville. Sivulla rivi on
"**Nimi** · käyttö". Kaavat ja luvut yksiköineen ovat LaTeXia kuten kaikkialla (`test_notation.py`, `check_latex.py`).

Suomi on lähdekieli, kuten `title` ja `goals`: `courses.py` kopioi luvun merkinnän suomen `meta.json`:iin jo nyt, ja `prior`
kulkee samaa reittiä. `content/en/<kurssi>/<luku>/meta.json` ja `content/fi-easy/…/meta.json` saavat
`"prior": { "<to>": "<rivi kyseisellä kielellä>" }`. `check_i18n.py` vaatii, että avainjoukko on täsmälleen sama kuin
`curriculum.json`:ssa, ja tarkistaa fi-easy-säännöt (NOTES.md §12) riveille. Matematiikka- ja peruskoulukohteiden nimet tulevat
rekisteristä.

### 3.3 Esimerkit kolmelle luvulle eri kursseilta

Rivit ovat **ehdotuksia**; "vanha" tarkoittaa nykyistä `prior`-riviä, josta kohde on johdettu. Uudet rivit hyväksytään
toteutuksen yhteydessä (P10).

**FY1, luku `fy1-6` Putoamiskiihtyvyys** (`prerequisites`: `fy1-5`; sulkeuma sisältää `fy1-4` ja `fy1-2`)

```json
{ "id": "fy1-6", "prerequisites": ["fy1-5"],
  "prior": [
    { "to": "card:fy1-tasainen-liike", "use": "Tasaisessa liikkeessä $s = vt$; putoamisessa nopeus kasvaa tasaisesti." },
    { "to": "card:fy1-kulmakerroin",   "use": "Nopeuden $(t, v)$-kuvaajan kulmakerroin on kiihtyvyys." },
    { "to": "fy1-2",                   "use": "Nopeuksia verrataan, kun $\\text{km/h}$ muunnetaan yksikköön $\\text{m/s}$." }
  ] }
```
Vanha: rivit 1 ja 2 (luvut *Tasainen liike…* ja *Graafinen esitys…*). Rivi 3 on uusi (yksikkömuunnos, 2026-11-28-luonnoksen kolmas
kysymys). Kaikki kolme kohdetta ovat samassa moduulissa ja aiemmin listassa.

**FY4, luku `fy4-5` Voimakuvio ja voimien yhteisvaikutus** (`prerequisites`: `fy4-4`)

```json
{ "id": "fy4-5", "prerequisites": ["fy4-4"],
  "prior": [
    { "to": "card:fy4-newtonin-toinen-laki", "use": "Voimakuvio piirretään, jotta liikeyhtälö $\\Sigma\\overline{F} = m\\overline{a}$ voidaan kirjoittaa." },
    { "to": "math:vektorit",                 "use": "Voimat lasketaan yhteen ja jaetaan komponentteihin vektoreina." },
    { "to": "math:trigonometria-suorakulmainen", "use": "Kulmassa vaikuttavan voiman komponentit saadaan sinillä ja kosinilla." }
  ] }
```
Vanha: rivi 1 (Newtonin toinen laki, luku *Newtonin toinen laki*) ja rivi 2 ("Suorakulmaisen kolmion sini ja kosini", ei linkkiä).
Rivi 2 muuttuu matematiikkamerkinnäksi ja saa käyttörivin; `math:vektorit` on uusi (luvun tavoite sanoo "vektorisuureet").
Kortti `fy4-newtonin-toinen-laki` tuo luvun `fy4-4`, joka on `prerequisites`-sulkeumassa.

**FY6, luku `fy6-3` Resistanssi ja Ohmin laki** (`prerequisites`: `fy6-2`; sulkeuma `fy6-1`, `fy6-2`)

```json
{ "id": "fy6-3", "prerequisites": ["fy6-2"],
  "prior": [
    { "to": "card:fy6-sahkovirta",            "use": "Virta kulkee plusnavasta miinusnapaan, ja se on elektronien liikettä." },
    { "to": "card:fy6-virtamittari",          "use": "Resistanssin mittaus tarvitsee virran ja jännitteen mittaamista oikein kytkettynä." },
    { "to": "card:fy1-suoraan-verrannollisuus", "use": "Ominaiskäyrä on origon kautta kulkeva suora, kun $U \\propto I$." }
  ] }
```
Vanha: rivit 1 ja 2 (luvut *Virtapiiri, sähkövirta ja jännite* ja *Mittaukset virtapiirissä*); rivi 3 on moduulien välinen ja
nykyisin vain tekstinä "(FY1)" jossakin luvussa. Se osoittaa **FY1:een**, ja koska moduulien järjestys on vapaa, opiskelija, joka
ei ole tehnyt FY1:tä, löytää sen yhdellä napautuksella (kohta 8).

**Käännös, esimerkki** (`content/en/FY4/fy4-5/meta.json`):
```json
"prior": { "card:fy4-newtonin-toinen-laki": "A free-body diagram is drawn so that the equation of motion $\\Sigma\\overline{F} = m\\overline{a}$ can be written.",
           "math:vektorit": null, "math:trigonometria-suorakulmainen": null }
```
(Matematiikkakohteissa `use`-rivi käännetään samoin; `null` tässä vain lyhennys esimerkissä: toteutuksessa jokaisella
rivillä on teksti jokaisella kielellä, ja `check_i18n.py` hylkää puuttuvan.)

### 3.4 Mitä `prior` ei ole

`prior` ei korvaa `prerequisites`-kenttää: `prerequisites` on karkea luku-tason ketju, `prior` täsmällinen (kohde + syy).
Yhteensopivuussääntö (kohta 5, tarkistus 8): saman moduulin luku- ja korttikohteen luvun on oltava `prerequisites`-sulkeumassa.
Näin kahta totuutta ei synny, eikä `prerequisites`:ia tarvitse johtaa koneella (sitä käyttävät työkalut säilyvät ennallaan).

## 4. Miten esitiedot kerätään (ehdotus, opettaja hyväksyy)

Ei mallia ajonaikana, ei uutta agenttia (CLAUDE.md "Token economy"): deterministinen ehdottaja + yksi lyhyt tekijäsessio per kurssi.

**4.1 Ehdottaja** `scripts/needs.py propose <KURSSI>` kirjoittaa `docs/esitiedot/<KURSSI>-ehdotus.md` (generoitu, ei
sitoutettu, kuten `docs/coverage/`). Jokaiselle luvulle ehdokkaat, **todisteineen** ja pisteineen:

1. **Nykyinen `prior`**: jokainen rivi, jonka otsikko ratkeaa luvuksi, on ehdokas. Rivin faktasta etsitään kortti samasta luvusta
   (kortin `kasite` tai `kaava` esiintyy rivissä); jos löytyy yksi, ehdotetaan korttia, muuten lukua.
2. **Kaavat**: luvun `## Kaava:` -osion ja `kaavat`-lohkojen suureet (`docs/<moduuli>/kaavanimet.tsv` kertoo kaavan luvun ja nimen).
   Suure, jota luvun omat kortit eivät määrittele mutta jonka aiempi luku määrittelee (kortin `kaava` tai `kasite`), on ehdokas.
3. **Teksti**: lihavoidut termit ja korttien käsitteet (`concept_cards.py`:n taivutusvertailu) luvun `lesson.md`:ssä, esimerkeissä ja
   tehtävissä, joiden kotiluku on toinen, aiempi luku. Pisteet esiintymien määrästä; suurimmat ensin.
4. **Matematiikka**: LaTeX- ja tekstihaku (`\sin|\cos|\tan`, komponentit, `\overline`, `\sqrt`, toisen asteen yhtälön ratkaisu,
   `\ln|\log`, `10^{…}`, graafinen derivointi/tangentti, `\int`) sekä luvun `goals`-rivit "Taidot: …" ja `scope_notes`.
   Tulos on ehdotus rekisterin aiheista.
5. **Tavoitteet**: `goals`-rivit ja `scope_notes` ("FY4 jatkaa FY1:stä…") nimeävät joskus suoraan aiemman osaamisen.

**4.2 Menettely kurssia kohti** (tekijäsessio, ehdotettu komento `/prior <KURSSI>` tai pelkkä ohjetiedosto, ei uutta agenttityyppiä):
(a) lukee ehdotuksen; (b) valitsee luvulle ≤5 kohdetta tärkeysjärjestykseen: se, jonka puute estää luvun alun, ensin; kohde pois,
jos se seuraa toisesta kohteesta (A tarvitsee B:n, B on jo listalla); (c) kirjoittaa `use`-rivin (≤90 merkkiä, LaTeX); (d) käännökset;
(e) kirjoittaa kurssin **hyväksyntätaulukon** (luku, kohde, rivi fi/en/fi-easy, todiste, uusi vai vanha) PR:n kuvaukseen;
(f) ajaa `needs.py check` ja `check_lesson.py` kullekin muuttuneelle luvulle.

**4.3 Hyväksyntä.** Opettaja hyväksyy ehdotetut rivit (uusi suomenkielinen teksti): sanoin työistunnossa, tai erähyväksyntänä B,
jonka koordinaattori kirjaa `docs/hyvaksynnat.md`:hen (CLAUDE.md sääntö 5). Käännökset kuuluvat pysyvään hyväksyntään A1, kun
`check_i18n.py` menee läpi eikä käännös lisää mitään. Pelkkä vanhan rivin sanasta sanaan siirto ei ole uusi teksti.
Kohdevalinnat (mikä kortti/luku) ovat sisältöpäätös ja näkyvät taulukossa; opettaja voi hyväksyä ne samalla.

## 5. Koneellinen tarkistus (`scripts/needs.py check`, `test_needs.py`)

Ajetaan: `lint_lesson.py` (muokattu luku), `check_lesson.py`, `build.py` (rakennus hylkää virheen) ja CI:n yksi `checks`-työ
(jokainen suoritetaan kerran, `ci_parallel.py`; `ci_scope.py`:hen rivi, koska `curriculum.json`:n `prior`-muutos muuttaa sivun).

| # | Tarkistus | Luokka |
|---|---|---|
| 1 | Rakenne: `to` on merkkijono tunnetussa muodossa, `use` ei tyhjä, ≤ 90 merkkiä, ei rivinvaihtoa, LaTeX-sääntö, ei muita kenttiä | virhe |
| 2 | **Enintään viisi** esitietoa luvussa | virhe |
| 3 | **Jokainen kohde on olemassa**: luku `curriculum.json`:ssa, kortti `kortit/*.json`:ssa, matematiikka/peruskoulu rekisterissä | virhe |
| 4 | Ei itseviittausta: kohde ei ole luku itse eikä kortti, jonka `luku` on tämä luku | virhe |
| 5 | **Ei kehäviittausta**: graafissa luku → (`prior`-kohteen luku) ja luku → (`prerequisites`) ei ole sykliä (Tarjan, kaikki moduulit yhdessä) | virhe |
| 6 | **Samassa moduulissa esitieto ei osoita myöhempään lukuun**: kohteen paikka moduulin `lessons`-listassa < kuluttajan paikka | virhe |
| 7 | **Moduulien välinen viite on sallittu** (ei oletusta FY1…FY8-järjestyksestä); se merkitään raportissa (`needs.py cross`), ja siirto isompinumeroisesta pienempään moduuliin tulostuu tiedoksi, ei virheenä | tieto |
| 8 | Yhteensopivuus: saman moduulin kohteen luku on `prerequisites`-sulkeumassa; `prerequisites`-alkio, jota mikään `prior` ei sulkeuman kautta tue, on varoitus | virhe / varoitus |
| 9 | Ylimääräinen: kohde A on jo toisen kohteen B sulkeumassa samassa luettelossa (A:ta ei tarvitse mainita erikseen) | varoitus |
| 10 | Kaksoiskappale: sama kohde kahdesti, tai kortti ja sen luku kumpikin | virhe |
| 11 | Kielet: `prior`-avaimet `meta.json`:ssa en ja fi-easy = `curriculum.json`:n kohteet; ei puuttuvia, ei ylimääräisiä; fi-easy-säännöt | virhe |
| 12 | Linkki: kohdeluku on julkaistu sivu; jos ei (katselmointi vanhentunut), rivi näytetään ilman linkkiä ja CI varoittaa; jos luku on julkaistu eikä linkki synny, virhe | varoitus / virhe |
| 13 | Poistosuoja: luku tai kortti, johon jokin `prior` viittaa, ei saa kadota (`check_site_removals.py`:n tapaan) tai muuttaa tunnistetta; kortin tunniste on jo pysyvä | virhe |
| 14 | Kattavuus (portti, kun kurssin `prior_ready: true`): jokaisella luvulla vähintään yksi kohde tai tyhjä lista, jossa `prior_none: "<syy>"` (esim. kurssin ensimmäinen luku) | virhe |
| 15 | Rekisterin käyttämättömät aiheet | varoitus |

Testit (`test_needs.py`): kultaiset tapaukset jokaiselle virheelle (kehä kahden moduulin välillä, eteenpäin viittaava
saman moduulin rivi, kuudes esitieto, puuttuva kortti, puuttuva käännös), sekä nykyisestä `prior`-aineistosta johdettu graafi
(`needs.py graph --from-prior`) ilman kehiä. Viimeinen toimii **jo ensimmäisessä PR:ssä** koko sivustolle, ennen kuin yhtään riviä
on siirretty.

**Katselmointi ja hash.** `curriculum.json` on asetus eikä vanhenna katselmointia, mutta oppilas lukee `use`-rivin. Siksi: (a) luvun
`prior`-merkintä (fi) otetaan luvun sisältöhashiin (`reviews.py`) ja review-pakettiin (`review_packet.py` tulostaa jo luvun
esitiedot otsikkoineen); (b) uusi luokka `prior-moved` `(none, none, none)`: `prior`-rivi siirretty `inquiry.json`:sta sellaisenaan
(sama teksti, sama kohde, `use` = vanha rivi sanasta sanaan), todennettu `verify`:ssä; (c) muutettu tai uusi rivi on luokka
`wording`/`numbers` (`delta`, `delta`, `delta`) tavalliseen tapaan. En/fi-easy-meta kuuluu jo hashiin.

## 6. Ulkoasu luvun alussa (360 px)

**Lähtökohta.** Rakenne on nyt: otsikko ja Miksi-kysymys → kuva ja *Tällä tunnilla opit* → *Pohjatiedot* (`.intro-more`). Mitattu
fy4-5:llä 360×640: otsikko 233, tavoitteet 703–951, Pohjatiedot 999–1110. Luvun alku (otsikko ja Miksi) on ensimmäisellä
näytöllä; Pohjatiedot ei ole.

**Ehdotus (ei uutta lohkoa):** *Pohjatiedot*-lohko saa uuden lähteen ja uuden esitystavan, paikka pysyy.

- Otsikko: sama kuin nykyään (*Pohjatiedot* / *Prior knowledge* / *Pohjatiedot*, lang-avain `inquiry.prior`), jos opettaja ei hyväksy
  "Tarvitset näitä" -nimeä (P1). Ei yhtään uutta tekstiä vaihtoehdossa A.
- Puhelin (< 700 px): `<details class="prior">`, suljettuna oletuksena. Yhteenvetorivi: otsikko ja lukumäärä ("Pohjatiedot · 3",
  `T.count`-reitillä, ei uutta sanaa), vähintään 44 px korkea. Auki: alla olevat rivit. Suljettu lohko vie noin 56 px (nyt 111 px) ja
  siirtää luvun seuraavaa osaa ylöspäin, ei alaspäin.
- Leveä näyttö: sama `<details>` avataan sivun latautuessa pienellä skriptillä (progressiivinen parannus: ilman skriptiä lohko
  on suljettu, sisältö on silti luettavissa); oma sarakejako ennallaan (`.prior ul`-ruudukko ≥ 1100 px).
- Rivi: yläpuolella kohteen nimi **linkkinä** (kortin käsite tai luvun otsikko), alla `use`-rivi pienemmällä tekstillä (15 px,
  `--ink-2`), kosketusalue ≥ 44 px. Matematiikkarivi: sama muoto ilman linkkiä; erottuu merkillä "Matematiikka" (uusi teksti, kohta 9),
  ei pelkällä värillä. Rivi ei ylitä kahta tekstiriviä 360 px:llä, jos `use` ≤ 90 merkkiä.
- Ei tallennusta, ei seurantaa: avattu/suljettu tila ei jää minnekään.
- Hyväksymiskriteeri (`check_layout.py` + uusi tarkistus): 360 px:llä suljetun lohkon alareuna ≤ nykyisen lohkon alareuna
  (mitattu lähtötaso 1110 px fy4-5:llä, kirjataan perusviivaksi); yhteenveto ≥ 44 px; auki 5 riviä ei ylitä 360 px:n leveyttä
  eikä leikkaa kaavaa; vain yksi tällainen lohko; sama 390, 640, 768, 1024, 1280, 1440, 1920 px:llä.

Ei laajaa visuaalista muutosta, joten se kulkee tavallisena pienenä askeleena (design-audit-sääntö: "small low-risk steps");
`templates/site.css`-muutos on jaettu ja kulkee yksin (CLAUDE.md sääntö 3).

## 7. Käänteinen näkymä ("tätä tarvitaan näissä luvuissa")

Käänteinen indeksi (kohde → luvut, jotka sitä tarvitsevat) lasketaan joka tapauksessa tarkistusta varten; kysymys on, näytetäänkö se.

**Hyöty**
- *Tekijälle ja koordinaattorille*: muutoksen vaikutus (luvun nimen vaihto, kortin poisto, sisällön muutos: kuka nojaa tähän?),
  "keskuskohteet" (jos 8 lukua tarvitsee samaa korttia, sen laatu on kriittinen), orvot (kohde, jota kukaan ei käytä, mutta joka
  on rekisterissä), moduulijärjestyksen vaikutus: mitä FY5 saa FY4:ltä (nykyisin 13 viitettä).
- *Katselmoinnille*: tieteellinen katselmoija näkee, mihin korttiin muut luvut nojaavat (`concepts.py`:n tapaan).
- *Oppimispolulle*: "jos tämä kortti on heikko, nämä luvut kärsivät" (kohta 8).
- *Oppilaalle* (valmis luku): "Mitä tämä avaa?" Hyöty on pieni ja se ohjaa ehkä vääriin kohtiin, koska kartta ei sido järjestystä.

**Hinta oppilaan näkymässä**
- Uusi lohko tai rivi jokaisen luvun loppuun tai alkuun: uusi näkyvä teksti (otsikko), uusi lista 100 luvulle, joka kasvaa, kun muita
  moduuleja valmistuu; luvun alku on jo tiheä. Yleinen linja (CLAUDE.md): tekstiä ei lisätä.
- Ylläpito: lista muuttuu aina, kun toinen luku muuttuu; sivun rakennus riippuu kaikista luvuista, `ci_scope.py` joutuu testaamaan
  kaikki kohdeluvun sivut, kun mikä tahansa luku muuttaa `prior`:ia (laajempi CI-ajo: yksi muutos laajenee N sivuun).
- Sivukoko: noin 0–1 kt luvulle, mutta rakennusaika kasvaa lineaarisesti (ei merkittävä).

**Suositus:** rakenna indeksi ja raportti (`needs.py reverse <tunniste>`, `needs.py report` → `docs/esitiedot/` generoitu,
git-ignored, kuten `docs/coverage/`), ja julkaise sama indeksi `needs.json`:ssa polun käyttöön; **älä lisää oppilaalle näkyvää
käänteistä listaa luvun sivulle** ennen kuin oppimispolku on käytössä ja opettaja pyytää. Jos halutaan myöhemmin, pienin muoto
on käsitekortin sivulla (`kasitteet.html?luku=…`) yksi suljettu rivi, ei lukuun.

## 8. Mitä oppimispolku tarvitsee kartalta (kohta 25: ei uudelleenrakennusta)

Kohdan 25 luonnos (2026-11-28) kysyy luvun alussa kolme uutta kysymystä **aiempien lukujen pohjataidoista** ja ehdottaa
aloituskohdan; kurssisivun osaamiskartta tulee vain luvun lopun tarkistuksista. Kaikki tämä on `prior`-kartan käyttöä. Mitä
kartalta tarvitaan lisäksi, ja mikä jo tulee:

| Tarve | Mistä | Lisättävää |
|---|---|---|
| "Mitä lukua X varten kysytään?" | `prior` (≤5, tärkeysjärjestys) | ei mitään: kysymykset valitaan kohteista (3 enintään) |
| Kysymys on sidottu kohteeseen, ei lukuun | kohteen pysyvä tunniste (`card:…`, luku, `math:…`) | **polun oma `alkutesti/<KURSSI>.json`**: `{ "to": "<kohde>", "q": [kysymystunniste…] }`; kartta ei tunne kysymyksiä |
| Mihin ohjataan, kun kohde on heikko | luku → sivu, kortti → `kasitteet.html?luku=…`, matematiikka → ei ohjausta, vain sanallinen vihje | `href` ja kaksikielinen nimi lasketaan; matematiikkakohteelle ei lupaa ohjausta (ei sivustolla) |
| Kertaa ensin -pakka | kortti-kohteet = suoraan `ruukkilabra:kortit`-pakan tunnisteita | ei mitään; "Kertaa ensin" avaa kohteiden kortit, ei uutta sisältöä |
| Vapaa moduulijärjestys | kohdelistassa luku, ei moduulia; moduulien välinen viite merkitään (`cross`) | polku ei oleta FY1 ensin: jos moduulin viitteen kohde on toisessa moduulissa, ehdotus sanoo luvun nimen (ei "FY1") |
| Tila kartalla | luvun lopun tarkistukset (selaimessa, FY9-valmentajan tilasanoin) | `needs.json` antaa luvun → kohteet, tila lasketaan selaimessa; ei kirjoitusta takaisin |
| Transitiivinen kuva | lasketaan (sulkeuma) | `needs.json`:iin vain suorat; sulkeuma lasketaan selaimessa (≤ 113 solmua) |
| Ei seurantaa | kaikki selaimessa | kartta ei sisällä oppilastietoa; avaimet `ruukkilabra:…` ovat polun, ei kartan |
| Kattavuus kohteittain | `needs.py report` | raportti kertoo kohteet, joille ei ole alkutestikysymystä (polun tehtävälista) |

Tietomuoto on siis **tarpeeksi pieni (kohde + järjestys) ja vakaa (tunnisteet pysyviä)**, jotta kysymykset, tilasanat ja ohjaukset
voidaan lisätä myöhemmin erillisiin tiedostoihin ilman kartan muutosta. Vältetään kenttiä, joita polku saattaa haluta mutta joiden
arvo on epävarma (vaikeusaste, "pakollinen vs. hyödyllinen", minuutit): ne lisätään polun omaan tiedostoon tai v2:n kenttänä
(`"role"` ehdotettu valinnaisena, jos polku sitä oikeasti tarvitsee; järjestys ilmaisee tärkeyden jo nyt).

`needs.json` (`site/needs.json` ja `site/<kieli>/needs.json`): luku → `[{to, kind, href, name, use}]`, koko ≈ 113 luvun × ≤5 riviä,
arviolta 40–70 kt kieltä kohti, ladataan vain polkua käyttävältä sivulta.

**Moduulijärjestys.** Kartta ei oleta FY1…FY8-järjestystä (LOPS/MAOL: moduulien suoritusjärjestys ei ole sidottu, mutta käsiterakenteen
tulee säilyä ehjänä). Se *kirjaa* jo olemassa olevan riippuvuuden (esim. FY5:n 13 viitettä FY4:ään) ja kertoo sen oppilaalle luvun
nimellä. Mikään tarkistus ei vaadi, että FY(n) on ennen FY(m):ää; vain kehä on virhe. Ainoa järjestysvaatimus on saman moduulin
sisällä, koska moduulin luvut ovat opetussuunnitelman mukainen esitysjärjestys (listan järjestys).

## 9. Uudet näkyvät tekstit: kukin erikseen hyväksyttäväksi (fi, en, fi-easy)

Vaihtoehdon A (suositus) mukaan uusia tekstejä on vähän. **Mitään ei oteta käyttöön ilman opettajan sanaa.**

| # | Teksti ja paikka | fi | en | fi-easy | Tarvitaan, jos |
|---|---|---|---|---|---|
| T1 | Lohkon otsikko (vaihtoehto B, P1) | Tarvitset näitä | You need these | Tarvitset nämä | vain jos "Pohjatiedot" ei kelpaa; muuten **ei uutta tekstiä** (`inquiry.prior`) |
| T2 | Matematiikkarivin merkki | Matematiikka | Maths | Matematiikka | aina kun lukuun tulee matemaattinen esitieto |
| T3 | Peruskoulurivin merkki (P4, valinnainen) | Peruskoulu | Lower secondary | Peruskoulu | vain jos arkitieto/yläkoulu merkitään rivinä |
| T4 | Matematiikkarekisterin nimet (ehdotus pilottiin: vektorit; suorakulmaisen kolmion trigonometria; toisen asteen yhtälö; potenssit ja kymmenpotenssit) | Vektorit · Suorakulmaisen kolmion sini ja kosini · Toisen asteen yhtälön ratkaisukaava · Potenssit | Vectors · Sine and cosine in a right triangle · The quadratic formula · Powers | Vektorit · Suorakulmaisen kolmion sini ja kosini · Toisen asteen yhtälö · Potenssit | jokainen rekisterin aihe erikseen; lisäykset myöhemmin kysytään |
| T5 | Linkin `title`/ruudunlukijateksti käsitekortille (P8) | käsite *{nimi}* | concept *{name}* | käsite *{nimi}* | vain jos kortti-linkki on oma tyyppinsä; muuten nykyinen `inquiry.prior_chapter` ("luku") riittää |
| T6 | Lukumäärä yhteenvetorivillä | (numero, ei sanaa) | (number, no word) | (numero, ei sanaa) | ei uutta tekstiä |
| T7 | Jokainen luvun `use`-rivi | kirjoitetaan kurssia täytettäessä; esimerkit 3.3 | käännös samoin | käännös samoin | uusi rivi = uusi teksti, hyväksyntä kohdan 4.3 mukaan (P10); vanhat rivit siirretään sanasta sanaan |

Käänteisen näkymän, polkupaneelin ja muun oppilaalle näkyvän tekstin kohdalla **ei ehdoteta uutta tekstiä** tässä vaiheessa.
Tilasanat ovat FY9-valmentajan nykyiset (kohta 25), ei tämän suunnitelman asia.

## 10. Päätettävät asiat (numeroitu, vaihtoehdot, suositus)

**P1. Lohkon nimi.** A) säilytetään *Pohjatiedot* (ei uutta tekstiä, vakiintunut, `inquiry.prior`); B) *Tarvitset näitä* /
*You need these* / *Tarvitset nämä* (opettajan sanamuoto, uusi teksti T1). **Suositus A**: opettaja tarkoitti toimintoa, ja nykyinen
lohko jo tekee sen; vaihto kolmella kielellä ja kaikissa 113 luvussa on tarpeeton teksti. Jos B, muutos on yksi lang-avain
(`inquiry.prior`) eikä lukukohtainen.

**P2. Tallennuspaikka.** A) `curriculum.json`, luvun merkinnän uusi kenttä `prior` (`prerequisites`:n vieressä), käännökset
`meta.json`:eissa; B) oma tiedosto kurssia kohti (`esitiedot/<KURSSI>.json`, kuten `kortit/`), `courses.py` liittää luvun merkintään
luettaessa; C) `inquiry.json` (rivin viereen lisätään `to`). **Suositus A**: opettajan rajaus ("yksi paikka, curriculum.json kuvaa
luvut"), kolme kielioppia pysyvät yhden kentän takana, ja `prior`/`prerequisites` ovat vierekkäin. B on käytännössä yhtä hyvä ja
helpottaisi rinnakkaisuutta (kurssin oma tiedosto), mutta jakaa luvun tiedot kahteen tiedostoon; C jättää tiedon 113 tiedostoon,
joista kartta pitäisi koota. (Kaikissa tapauksissa lukija on yksi: `courses.curriculum()`.)

**P3. Rivin muoto ja kohteen raekoko.** A) kohde + yksi `use`-rivi; kohde on pääsääntöisesti **kortti** (täsmällinen käsite), luku vain
kun kortti puuttuu tai koko luku tarvitaan; B) vain luku + rivi (kuten nykyään); C) kortti pakollinen. **Suositus A**: opettaja
vaati "ei FY1 vaan tietty luku tai käsite"; kortti on tarkempi ja sen tunniste on jo pysyvä. Pituusraja 90 merkkiä on ehdotus (kaksi
riviä 360 px:llä).

**P4. Matematiikka ja arkitieto.** A) matematiikka merkitään omana tyyppinään (`math:`), ei linkkiä, merkki "Matematiikka" (T2);
arki- ja yläkouluasiat (nyt 11 riviä: mm. Celsius-asteikko, "painava ja kevyt") **pudotetaan listalta** (eivät ole opittavia esitietoja,
joita ei löydy sivustolta) paitsi jos ne ovat peruskoulun fysiikkaa, jota luku todella olettaa; B) myös `basic:` omana merkkinään
(T3); C) ei erottelua. **Suositus A** jos opettaja hyväksyy arkitiedon pudotuksen, muuten B. Rekisteri: pilotissa 4 aihetta (T4),
laajennus aihe kerrallaan.

**P5. Käänteinen näkymä oppilaalle.** A) ei oppilasnäkymää, vain indeksi/raportti/`needs.json`; B) rivi käsitekortin sivulla;
C) lohko jokaisen luvun loppuun. **Suositus A** (kohta 7). Palataan, kun polku on käytössä.

**P6. Pilottikurssi.** A) **FY4**: 16 lukua, kaikki tapaukset (moduulien välinen sisään ja ulos, matematiikka, listassa
epäjärjestyksessä olevat tunnukset `fy4-12`…`16`, 13 viitettä FY5:stä), ja kortit kattavat 16 lukua; B) FY1: 8 lukua, yhteensopiva
kohdan 25 pilotin kanssa, mutta ei moduulien välisiä esitietoja, joten tärkein tarkistus (kehä, vapaa järjestys) jää koetta vaille;
C) FY6. **Suositus A**; FY1 täytetään heti perään (8 lukua, nopea), jolloin kohdan 25 pilotti saa kartan. Koko graafin tarkistus
`--from-prior`-tilassa kattaa kaikki kurssit PR 1:stä lähtien, joten pilotti ei ole ainoa todiste.

**P7. Jaettu tiedosto täyttö-PR:ille.** Kenttä on `curriculum.json`:ssa, joka on jaettujen tiedostojen listalla (sääntö 3: yksin,
yhdistetään ensin), joten kahdeksan täyttö-PR:ää olisi jonossa. A) noudatetaan sääntöä: täytöt yksi kerrallaan; B) opettaja sallii
poikkeuksen samaan tapaan kuin 2026-12-03: PR, joka muuttaa vain yhden kurssin lukujen `prior`-kenttää ja kyseisen kurssin
`meta.json`-tiedostoja, voi kulkea rinnakkain ja yhdistyä jäljessä, kun oma CI on vihreä; C) siirrytään P2:n vaihtoehtoon B.
**Suositus B** (koordinaattorin harkinnalla; sama sisältöpäätös kuin 2026-12-03 "Merge speed: a"), muuten A.

**P8. Linkin kohde kortille.** A) kortin luvun sivu (`<luku>.html`), kuten nykyisin luvuille; B) `kasitteet.html?luku=<luku>`
(Käsitetakomon kyseisen luvun kortit); C) kortti-ikkuna. **Suositus A** v1:ssä: yksi napautus lukuun, jossa käsite on määritelty
ja harjoitettu; B/C vaativat `kortit.js`:n tutkimista ja mahdollisesti uutta tekstiä (T5). Kortin tunnistetta käytetään silti
tarkistukseen, nimeen ja polkuun.

**P9. Käsite: kortti vai sanasto.** A) kortti (`card:`; 691 korttia, pysyvät tunnisteet, kortti kertoo luvun); B) lisätään
`glossary.json`:n 472 termille pysyvä `id` ja sallitaan `term:` (jaettu tiedosto, yksin, skripti tekee); C) molemmat.
**Suositus A**. Sanasto lisätään vain, jos opettaja haluaa sanaston määritelmät näkyviin riveille; sanastolla ei nyt ole tunnisteita,
ja termin uudelleennimeäminen rikkoisi viitteet.

**P10. Rivien hyväksyntä.** A) vanhat rivit siirretään sanasta sanaan (ei hyväksyntää, luokka `prior-moved`); uudet ja
muutetut rivit kurssikohtaisena hyväksyntätaulukkona opettajalle (erähyväksyntä B tai sanoin työistunnossa); B) opettaja lukee
jokaisen rivin ennen yhdistämistä (hitain); C) vain nykyiset rivit, ei `use`-rivejä (ei täytä opettajan vaatimusta "mihin tarvitaan").
**Suositus A**.

## 11. Pilotti: FY4

- **Miksi**: kaikki tapaustyypit yhdessä kurssissa; moduulien väliset viitteet molempiin suuntiin (FY4:n luvut nojaavat FY1:een, FY5, FY6, FY7 ja FY8
  nojaavat FY4:ään); matematiikka (trigonometria, vektorit, toisen asteen yhtälö, tangentti); listan järjestys poikkeaa
  tunnuksista; 88 korttia 16 luvussa.
- **Laajuus**: 16 lukua × ≤5 riviä ≈ 40–55 riviä, joista suurin osa siirretään vanhoista (nykyisin 16 lukua × 2–3 riviä).
- **Hyväksymisportti**: opettaja katsoo hyväksyntätaulukon (rivit kolmella kielellä, kohteet, todisteet) ja kolme esimerkkisivua
  360 px:llä (fy4-2, fy4-5 ja yksi luku, jossa on matematiikkarivi); sen jälkeen muut kurssit ovat mekaanisia.
- **Mittarit**: (1) `needs.py check` virheetön; (2) 360 px:n perusviiva ei huonone; (3) `needs.json`:n koko; (4) täytön kustannus
  (istunnon käyttö ja katselmointikierrokset luvuittain) kirjataan, ja muiden kurssien arvio tarkistetaan sillä.

## 12. Toteutus pull requesteina

Jokainen oma PR, luonnoksena, yksi kerrallaan (PR 1–2 jaettuja, yksin, yhdistetään ensin; PR 3 alkaa PR 1–2:n jälkeen):

1. **PR 1 – tarkistus ja lukija (jaettu, ei sisältömuutosta, ei oppilasnäkymää).** `courses.py`/`needs.py` lukee `prior`:n (uusi kenttä, valinnainen),
   `needs.py check|graph|cross|reverse|report|propose|migrate`, `--from-prior` (jäsentää nykyiset 275 riviä), `test_needs.py`,
   matematiikkarekisterin skeema ja pilottiaiheet (T4 odottaa hyväksyntää: tiedostossa vain ne, jotka on hyväksytty), CI-työ ja `ci_scope.py`-rivi,
   `reviews.py` (hash + `prior-moved`), `check_i18n.py` (`meta.json` `prior`). Heti tulos: koko sivuston graafi ja kehätarkistus nykyisestä aineistosta.
2. **PR 2 – sivu ja `needs.json` (jaettu).** `inquiry.py` piirtää lohkon kentästä, kun se on, ja muuten vanhasta `prior`:sta (rinnakkaiselo);
   `templates/site.css` `<details>`-rivi, `check_layout.py`-tarkistus (kohta 6), `needs.json` julkaisu, `test_needs_layout`. Ei uusia tekstejä (jos P1 = A,
   T2 vain kun ensimmäinen matematiikkarivi tulee).
3. **PR 3 – pilotti FY4 (kurssin sisältö).** `needs.py propose FY4` → ehdotus; täyttö; käännökset; hyväksyntätaulukko; `prior` pois FY4:n
   kolmen kielen `inquiry.json`:eista (`prior-moved` vanhoille riveille); uudet rivit katselmoidaan `delta`. Pysähdys opettajan hyväksyntään.
4. **PR 4 – FY1**, sitten **PR 5–10 FY2, FY3, FY5, FY6, FY7, FY8** (P7:n mukaan yksi kerrallaan tai rinnakkain). Kunkin lopussa `prior_ready: true` ja
   kattavuusportti (tarkistus 14).
5. **PR 11 – siivous.** Kun kaikki kurssit on täytetty: vanha `prior`-polku `inquiry.py`:stä pois, `lint_lesson.py` hylkää `prior`:n `inquiry.json`:ssa,
   dokumentointi (`CLAUDE.md` "Readability" -kohdan *Pohjatiedot*-lause viittaa kenttään; `docs/inquiry.md`).
6. **PR 12 – (kohta 25:n osa, ei tämän kohdan)** alkutesti kohteista; tämä kohta päättyy `needs.json`:iin.

Jokaisen PR:n kuvaus liittää opettajalle lyhyen "ennen/jälkeen" -kuvan (360 px) ja hyväksyntätaulukon, kun PR muuttaa tekstiä.

## 13. Valmis työjonokohta (kopioitavaksi `docs/tyojono.md`:ään koordinaattorin toimesta; tämä suunnitelma ei muokkaa sitä)

Paikka: kohdan 25 (yksilöllinen oppimispolku) eteen, koska polku käyttää karttaa. Numero on 48 (koordinaattori 2026-12-04).

```
## 48. Esitietokartta (opettaja 2026-12-04 tehtävänannossa; suunnitelma `docs/audits/2026-12-04-esitietokartta-suunnitelma.md`; kohdan 25 pohja)
Luvun alun *Pohjatiedot*-lista syntyy koneluettavasta kartasta: curriculum.json:n luvun kentässä `prior` enintään 5 esitietoa
`{"to": "<luku | card:<kortti> | math:<aihe> | basic:<aihe>>", "use": "<yksi rivi: mihin tässä luvussa>"}`; käännökset luvun `meta.json`:eissa;
`scripts/needs.py check` (CI): kohde olemassa, ≤5, ei kehää, saman moduulin esitieto ei osoita myöhempään lukuun (listan järjestys),
moduulien välinen viite sallittu (ei oletusta FY1…FY8-järjestyksestä) mutta ei kehää; julkaistaan `needs.json` oppimispolulle.
Ei seurantaa, ei kirjautumista. Uusi käyttöliittymäteksti vain opettajan luvalla (suunnitelman kohta 9: oletuksena ei uutta tekstiä).
**Päätetty: opettaja 2026-12-04 (B 234–235, "Mennään suositusten mukaan"):** P1 A *Pohjatiedot*, P2 A curriculum.json, P3 A kortti+rivi,
P4 A matematiikka omana tyyppinä, P5 A ei oppilasnäkymää, P6 A FY4, P7 B kurssikohtaiset täyttö-PR:t rinnakkain, P8 A luvun sivu, P9 A kortti,
P10 A vanhat sanasta sanaan. Tekstit T2 ja T4 hyväksytty (suunnitelman kohta 9).
PR 1 (jaettu, yksin): `needs.py`, `test_needs.py`, lukija, `reviews.py` (hash + `prior-moved`), `check_i18n.py`, CI, `ci_scope.py`; `--from-prior` tarkistaa koko
nykyisen aineiston. PR 2 (jaettu, yksin): sivu (`inquiry.py`, `site.css`, suljettu `<details>` 360 px:llä), `check_layout.py`-tarkistus, `needs.json`.
PR 3: pilotti FY4 (ehdotus `needs.py propose`, täyttö, käännökset, hyväksyntätaulukko; pysähdys opettajan hyväksyntään). PR 4–10: FY1, FY2, FY3, FY5, FY6, FY7, FY8.
PR 11: vanha `prior` pois. Kohta 25 alkaa, kun PR 3 on yhdistetty.
```

## 14. Riskit ja rajaukset

- **Uusi teksti kasvaa huomaamatta.** Rajoitus: oletuksena T1 ei tule, T6 on numero; muu teksti on rivit (T7), jotka hyväksytään.
- **Katselmointikustannus.** Vanhojen rivien siirto on nolla (`prior-moved`, sanasta sanaan); uudet rivit ovat `delta`-kierros luvuittain
  (`wording`). Pilotti mittaa sen ennen muita kursseja.
- **Kolme kielioppia.** fi-easy-rivi voi poiketa pituudeltaan; raja 90 merkkiä koskee suomea, fi-easy sallitaan pidempänä, jos 360 px:n
  tarkistus ei petä (selvitetään pilotissa).
- **Kaksi totuutta** (`prerequisites` ja `prior`): estetty tarkistuksella 8.
- **Kortit puuttuvat luvusta.** Kortti-kohteita ei ole, jos luvulla ei ole kortteja; silloin kohde on luku (P3 A). Jos korttia ei ole eikä
  se ole tarpeen, ei lisätä korttia vain karttaa varten (kortit ovat opetusväline, eivät tunnisteita).
- **Rajaus.** Ei oppilastietoa, ei palvelinta, ei uutta agenttia, ei mallia ajonaikana; `site/` ei muutu tässä PR:ssä; yksi tiedosto.
