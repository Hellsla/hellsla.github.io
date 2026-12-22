# 71.8a: paikallisten kurssien yhteinen oppituntipohja (suunnitelma)

Työjono 71.8a, B 351 ja B 352 (`docs/hyvaksynnat.md`). **Vain suunnitelma ja mockupit: mikään tiedosto kansioissa
`scripts/`, `templates/`, `lang/` tai `jaksot/` ei ole muuttunut.** Toteutus on 71.8b, vasta opettajan hyväksynnän jälkeen,
yksin (jaettu osuus). Mitattu 2026-12-10 `build.py --all` -esikatselusta (`preview/`), Chromium 390 ja 1280 px.

Opettajan sanat (B 351, B 352): "lessonit voisi olla enemmän samassa muodossa kuin ruukkilab muut kurssit - nyt tuntuu
että skrollattavaa ja listaa on turhan paljon ja kokonaisuus vaikea hahmottaa. TSC" ja "ok sama pohja mitä käytät TSC
pitäis sopia Ahjo 1, Ahjo 2, Dronelab ja LUMA-tutor ja Kilparobotiikka".

Tiedostot: `nykytila/` (kuvakaappaukset nykytilasta), `mockup/` (ehdotuksen kuvakaappaukset),
`mockup-lesson2.html` ja `mockup-mission-projects.html` (staattiset sivut; avaa selaimessa tästä kansiosta, ne lataavat
KaTeXin ja fontit `templates/vendor/`-kansiosta), `make_mockup.py` + `mockup.css` (generoi ne `jakso.json`:sta; ei kuulu
rakennukseen).

## 1. Nykytila: TSC:n sivut

Kaikki viisi sivua tehdään `jakso.json`-lohkoista (`scripts/jaksot.py`), yksi pystysuora jono, ei vaiheita, ei sivukohtaista
kokonaiskuvaa. Pituus = `scrollHeight`; listat = `ul`+`ol` sivun `main`issa; `details` = suljetut laatikot.

| Sivu | px 390 | px 1280 | sanoja | lohkoja (tyypeittäin) | ul+ol / li | `details` | h2+h3 |
|---|---|---|---|---|---|---|---|
| Mission Control (`TSC.html`) | 7 232 | 5 636 | 901 | 13: periaate 1, kuva 4, pikavalikko 1, teksti 2, kortit 3, lista 2 | 7 / 31 | 3 | 8+4 |
| Flight Plan | 3 881 | 2 328 | 439 | 5: kuva 1, kortit 4 | 5 / 21 | 0 | 4+15 |
| Mission Projects | 6 890 | 5 097 | 968 | 13: pikavalikko 1, teksti 2, kuva 2, kortit 5, linkit 2, lista 1 | 10 / 42 | 0 | 11+14 |
| Book Club | 5 063 | 3 061 | 655 | 9: pikavalikko 1, kuva 1, kortit 3, teksti 3, linkit 1 | 6 / 25 | 0 | 8+12 |
| **Lesson 2** | **29 247** | **18 213** | **5 021** | **55**: teksti 18, lista 14, avattava 8, taulukko 6, kuva 5, kortit 1, vertailu 1, simulaatio 1, linkit 1 | **17 / 75** | 11 (kaikki suljettuja) | 42+6 |

Lesson 2:n havainnot (`nykytila/tsc-lesson2-390-yleiskuva.jpg`, `…-1280-koko.jpg`):
- **42 osiota samalla painoarvolla** (`section.ahjo-sec`, kullakin oma otsikko), keskimäärin 700 px puhelimella. Vain
  8 avattavaa (kaikki mallivastauksia) keventää; kaikki muu, myös "Go further (optional)", sanasto, "English for
  comparing" ja turvallisuuslista, on auki ja samassa jonossa.
- 14 luetteloa + 6 taulukkoa: niistä 7 on 3–6 rivin yksittäinen "Today's activities / Objectives / Key concepts / What you
  need / Safety / How to do it" -pino, joka toistaa sivun alun rakenteen kahdesti (osa 1 ja "part 2: work").
- Ei kokonaiskuvaa: ei vaihepalkkia, ei etenemistä, ei tietoa mitä on jäljellä; sivun sisäinen navigointi puuttuu
  kokonaan (`pikavalikko` on vain muilla sivuilla).
- Kuvat (5) ovat hyviä, mutta kuva 1 on 400 px korkea ja yksin leveällä sarakkeella (71.7a koskee kuvakokoa).
- 390 px:llä sivu on 29 247 px = 35 ruudullista; 1280 px:llä 18 213 px.

## 2. Vertailu: FY3 luku 8 (`fy3-7`, Olomuodon muutokset)

`nykytila/fy3-7-1280-ylos.png`, `fy3-7-390-yleiskuva.jpg`. Pituus 19 202 px (390) / 15 132 px (1280), 2 505 sanaa,
**80 suljettua `details`-laatikkoa**, 20 ul + 6 ol, 9 h2 + 14 h3: siis vain puolet TSC:n sanamäärästä mutta lähes sama
pituus, koska kuvia on 48 ja tehtäviä on paljon; **rakenne** on se, mikä erottaa:

| | FY-oppitunti | TSC Lesson 2 nyt |
|---|---|---|
| Avaus | otsikko, **Miksi**-kysymys, kuva ja "Tällä tunnilla opit" -kortti rinnakkain, suljettu *Pohjatiedot* | eyebrow, otsikko, lead, sitten kuva yksin; tavoitteet ja kysymys myöhemmin omina osioinaan |
| Kokonaiskuva | **vaihepalkki** 1 Pohdinta … 7 Testaa ja arvioi, sticky; puhelimella yksi painike "3/7 Tutki"; tekijä Jatka-rivi | ei mitään (vain sivusiirtymä kurssin sivuille) |
| Osiot | 7 vaihetta (h2 24 px), vaiheen sisällä 1–3 h3 | 42 samanarvoista h2:ta |
| Luettelot | lyhyitä; tarkistuslista = tehtäväkortti | 17 luetteloa, useita 4–6 rivin |
| Suljetut | vihjeet, ratkaisut, *Lisää ennusteita*, *Pohjatiedot*, *Yleinen virhekäsitys*, tehtävien tasot | vain mallivastaukset |
| Tehtävät | yksi kortti/tehtävä, tasotagit Perus/Soveltava, ratkaisu kortin sisällä | 6 tehtävää: otsikko-osio + erillinen avattava + erillinen aineisto-osio |
| Loppu | Testaa ja arvioi, Jatka-rivi | Next steps ja lähdeluettelo (auki, 157 sanaa) |
| Lukukolumni | 38 rem, kuva+kortti rinnakkain ≥ 1000 px | 38 rem sama, mutta leveä sivu 68 rem on käytännössä tyhjä |

## 3. Ehdotus: yhteinen paikallisen kurssin oppituntipohja ("jakso-oppitunti")

### 3.1 Periaate
Sama **rakenne ja käyttäytyminen** kuin FY-oppitunnissa (vaihepalkki, avaus, vaiheet, suljetut tiiviit kohdat, tehtäväkortit),
mutta **kiviruukkilainen teema** (navy `#012169`, pinkki `#fca5c7`, Lato + Work Sans) ja ilman FY:n opetussisältöön sidottuja
osia (Ennusta/Tutki-lomakkeet, itsearviointi, Jatka-tallennus, Ääneenluku jäävät pois tai tulevat vasta myöhemmin; ne
eivät ole tämän pohjan ehto). Sisältö ei muutu: **jokainen lohko ja jokainen sana säilyy**, vain järjestys, ryhmittely ja
oletuksena auki/kiinni vaihtuvat.

### 3.2 Rakenne (mockup: `mockup-lesson2.html`)
1. **Otsikkoalue**: eyebrow (kurssi), h1, lead, pinkki viiva (kuten nyt).
2. **Vaihepalkki** (sticky, kuten FY): `1 Start · 2 Learn · 3 Investigate · 4 Challenge · 5 Exercises · 6 Wrap-up`;
   puhelimella yksi painike "1/6 Start". Kuudesta vaiheesta ja niiden nimistä päättää oppitunnin kirjoittaja
   (`stages` kentässä, alla), joten Ahjon työpaja voi olla `Valmistele · Tee · Testaa · Esittele`.
3. **Avaus (vaihe 1)**: Essential question → FY:n *Miksi*-laatikon paikalle; kuva ja *Learning objectives* -kortti rinnakkain
   ≥ 1000 px; **Today's activities** muuttuu **vaihejanaksi** (3–4 numeroitua korttia, 4 sarakkeessa leveällä,
   yhdessä puhelimella) eikä enää pitkäksi luetteloksi; *Key concepts* suljettuun laatikkoon (numero 5 = rivimäärä).
4. **Vaiheet 2–6**: yksi h2 per vaihe, sen alla h3-lohkot (nyt jokainen lohko h2). Suhde: lohko → h3 **tai** suljettu
   laatikko. Sääntö, jonka `jaksot.py` voi soveltaa automaattisesti (`"open": "auto"`; kirjoittaja voi ohittaa):
   - **suljettu laatikko, otsikko + lukumäärä**: valinnaiset ("Go further (optional)"), sanasto (8 sanaa), "English
     for comparing…", vaiheen sisäiset 5+ rivin aputaulukot, lähteet;
   - **auki**: teksti, kuvat, vertailu, simulaatio, ydinluettelot (≤ 5 riviä), työvaiheet;
   - **rinnakkain ≥ 700 px**: "What you need" + "Safety first" (pienet pinot), kortit 2–3 sarakkeessa;
   - **tehtäväkortti**: harjoitus + mallivastaus (nyt kaksi erillistä lohkoa) = yksi kortti, tasotagi Level 1/2/3,
     ratkaisu kortin sisällä suljettuna; esimerkkiaineisto (Exercise 3) kortin sisällä suljettuna.
5. **Wrap-up (vaihe 6)**: Mission Log, *Check yourself* (vastaukset kortin sisällä), projektiyhteys, jatko; lähteet suljettuina.
6. **Tulostus**: kaikki `<details>` auki, vaihepalkki pois (kuten FY; nyt sama `@media print`).

### 3.3 Mitattu vaikutus (mockup, sama `jakso.json`, kaikki 55 lohkoa mukana)
| | nyt | mockup | muutos |
|---|---|---|---|
| Lesson 2, 390 px | 29 247 px | 19 327 px | **−34 %** |
| Lesson 2, 1280 px | 18 213 px | 14 386 px | **−21 %** |
| osiot h2 | 42 | 6 vaihetta + 28 h3 | |
| suljettuja laatikoita | 11 | 21 | |
| sanoja DOM:ssa | 5 021 | 5 021 (3 735 heti näkyvää + 1 286 suljettuina) | **0 poistettu** |
Alle puolet jää silti: 19 300 px on edelleen pitkä. Siksi valinta opettajalle (kohta 6, kysymys 1): **A** kaikki vaiheet
yhdellä sivulla kuten FY (mockup), tai **B** vain valittu vaihe näkyy kerrallaan (vaihepalkki vaihtaa; ~3 000 px per
vaihe, tulostuksessa kaikki). B vastaa parhaiten "kokonaisuus vaikea hahmottaa" -huomiota mutta poikkeaa FY:stä; en
toteuta sitä ilman sanaasi.
Mockupin tunnetut puutteet: KaTeX-näyttökaavat `$$…$$` ylittävät 390 px:llä 9 px (oikea toteutus käyttää
`mathlayout.py`:tä, ei muutosta tähän), kuvan 1 `foreignObject`-teksti leikkautuu mockupin KaTeX-ajossa (oikea
sivu renderöi sen oikein), simulaatio on paikkamerkki.

### 3.4 Toinen sivutyyppi (mockup: `mockup-mission-projects.html`)
Yleiskatsaussivu (kortit + linkit, esim. Mission Projects, Flight Plan, Book Club, kurssin etusivu): sama otsikkoalue,
vaihepalkki toimii ankkuripalkkina (4 jaksoa), jokainen "Mission" on suljettu laatikko (yksi auki), kortit 3 sarakkeessa.
Pituus 6 890 → 3 285 px (390), 5 097 → 2 576 px (1280); 459 + suljettujen sanat = kaikki 968 sanaa. Sivu on
yksinkertaisempi eikä tarvitse omaa pohjaa: sama `lesson`-sivutyyppi, vähemmän vaiheita.

## 4. Teema vaihdettavissa kursseittain
Pohjan väri- ja kirjasinarvot ovat **kuusi CSS-muuttujaa** (`mockup.css` ylin lohko): `--c-main`, `--c-accent`,
`--c-accent-soft`, `--c-tint`, `--f-head`, `--f-text`; kaikki muu (kehykset, tehtäväkortit, vaihepalkki) johdetaan niistä.
Nykyinen `site.css` määrittelee jo saman kaksi kertaa (`:root:has(main.kr-theme)` rivi 1920 ja `main.ahjo-page` rivi 1708,
sekä `kr-team` 1952) kovakoodattuina `--kr-navy`/`--kr-pink`-nimillä ja luokilla `kr-*`/`ahjo-*`. Ehdotus: yksi
`:root:has(main[data-jakso-teema="kiviruukki"])`-lohko (+ `ahjo`, `ruukkilabra`), uusi kurssi = uusi arvolohko tai
`jakso.json`:n `theme`-kenttä (jo olemassa: `ahjo | kiviruukki | ruukkilabra`); ei uusia luokkia per kurssi.

## 5. Sopivuus kursseille (B 352)
| Kurssi | Nyt | Sopii pohjaan | Siirtymä |
|---|---|---|---|
| TSC | `jakso.json`, 5 sivua, `kiviruukki` | pilotti; oppitunti 2 ensin | 71.8b |
| Kilparobotiikka | `jakso.json`, 5 sivua (7+3+2+5+4 lohkoa), `kiviruukki`, `local-courses` `building` | yleiskatsaus-/polkusivut = kohta 3.4; sen omat lohkot (`polku`, `kausi`, `taidot`) säilyvät | siirrytään vasta TSC:n jälkeen, vain jos opettaja haluaa |
| LUMA-tutor | `jakso.json` + oma `lumatutor.py` (738 r.), `kiviruukki`, `ready` | oppitunnit/ohjeet kuvineen: sama `lesson`-sivu; lomakepohjat ja työpajakortit pysyvät omina lohkoinaan | erillinen PR/kurssi; `lumatutor.py` ei muutu ennen hyväksyntää |
| Ahjo 1 / Ahjo 2 | ei vielä rekisterissä; nykyinen `jaksot/ahjo` (theme `ahjo`, `ahjo.py` 971 r.) | pohja mitoitettu: vaiheet vapaasti nimettävissä (Valmistele · Tee · Testaa · Esittele), teema `ahjo` | vain yhteensopivuus: ei kurssisivuja eikä sisältöä ennen rekisteröintiä (B 352) |
| Dronelab | ei vielä rekisterissä (`_planned` Dronelabra) | sama; turvallisuusaiheet pysyvät "valmisteilla"-säännön alla (`CLAUDE.md`) | vain yhteensopivuus |
| FY10/FY14 | omat sivutyypit, eivät tämän tehtävän piirissä | – | – |

Mikään nykyinen kurssi ei muutu ennen opettajan hyväksyntää.

## 6. Muutokset toteutuksessa (71.8b, jaettu osuus, yksin ja ensin)
**`jakso.json` (skeema, taaksepäin yhteensopiva):** sivulle valinnainen `"layout": "oppitunti"` ja `"stages":
[{"id","title","blocks":[lohko-id:t]}]`; ilman `stages` sivu piirretään kuten nyt (muut sivut ja kurssit eivät muutu).
Lohkolle valinnainen `"open": true|false` ja `"group"` (kaksi lohkoa rinnakkain). `avattava`-tehtäväpari: uusi lohko
`"tehtava": {"level", "text", "solution": [...], "data": [...]}`; vanha pari (teksti + avattava) toimii edelleen ja
`jaksot.py` voi koota sen kortiksi siirtymän ajan.
**`scripts/jaksot.py`:** `page_body()` tuntee `stages` ja tulostaa vaihepalkin (`<nav class="stagebar">`, sama merkintä
kuin `inquiry`, jotta `templates/lesson.js` + `site.css`:n vaihepalkki toimii sellaisenaan) ja vaiheiden `<section
class="stage">`; `_block()` saa `open`-säännön (suljettu = `_open_inner`, jo olemassa) ja `kortti`-lohkon `tehtava`.
`validate_pages()`: jokainen lohko on tasan yhdessä vaiheessa, vaiheita 2–7, lohko-id:t olemassa, `tehtava` kentät.
Uusi **sisällönsäilytystesti** `test_jaksot.py`: jokaisen lohkon kaikki tekstit löytyvät renderöidystä sivusta
(otsikot, kappaleet, rivit, solut, summary, alt, caption); oppitunti 2 ei lyhene.
**`templates/`:** `page.html` saa vaihepalkin ja `lesson.js`:n kevyen version (ankkuripalkki + puhelimen painike;
ei tallennusta, ei Jatka-riviä); mitään uutta käyttöliittymätekstiä ei lisätä (vaihenimet tulevat `jakso.json`:sta
- yleinen UI-linja).
**`templates/site.css`:** (1) teemamuuttujat yhteen lohkoon (kohta 4); (2) `.stage`, `.stagebar`, `.open` (kuva+kortti),
`.strip` (vaihejana), `.task` (tehtäväkortti), `details.more` (suljettu laatikko+lukumäärä) kierrätetään FY:n
luokista tai niiden jakavista säännöistä, ei kopioida; (3) luetaan nykyiset `kr-*`/`ahjo-sec`-säännöt pois käytöstä
vasta kun kaikki paikalliset kurssit on siirretty. `check_layout.py` ajetaan 8 leveydellä, kaikki auki-tilat.
**PR-jako:** 71.8b-1 skeema + `jaksot.py` + testi (ei muuta yhtään sivua); 71.8b-2 CSS + sivupohja; 71.8b-3 TSC Lesson 2
vaiheisiin (`jakso.json`, opettajan katselmointi mockupia vastaan); 71.8b-4 TSC:n muut sivut; kurssit erikseen myöhemmin.

## 7. Opettajan päätökset (2026-12-10, vastaus ehdotukseen; koordinaattorin välittämänä, kirjattu B 355:ksi #1229:ssä)
Opettajan sanat: "1A 2A 3 OK 4 ei tarvetta".
1. **A**: kaikki vaiheet yhdellä sivulla kuten FY (mockup sellaisenaan; yhden vaiheen näkymää ei toteuteta).
2. **A**: vaiheiden nimet Start · Learn · Investigate · Challenge · Exercises · Wrap-up; kirjoittaja saa nimetä vaiheet oppitunnin mukaan.
3. **OK**: *Key concepts* ja *Key vocabulary* suljettuina oletuksena, sisältö säilyy.
4. **Ei tarvetta**: pohjaa ei sidota FY:n tallennettuun etenemiseen (Jatka, itsearviointi, Ääneenluku).
5. Ei vastattu: Kilparobotiikka ja LUMA-tutor pysyvät nykymuodossa (kohdan 5 taulukko: ei siirtymää).
Toteutus 71.8b: uusi työntekijä, kohdan 6 PR-jaolla.
