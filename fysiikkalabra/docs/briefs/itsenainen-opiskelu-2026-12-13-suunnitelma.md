# Itsenäisen opiskelun täydennykset: auditointi ja kehityssuunnitelma (työjono 88.0, vaihe 1)

Toimeksianto tiivistettynä: `itsenainen-opiskelu-2026-12-13.md`. Rautalankamallit (osa C): `itsenainen-opiskelu-2026-12-13-rautalangat.html`.
**Tässä ei ole koodia eikä sivun muutoksia.** Jokainen uusi opiskelijalle näkyvä teksti on ehdotus ja vaatii B-hyväksynnän
(yleinen käyttöliittymälinja 2026-11-14). Toteutus alkaa vasta, kun opettaja on hyväksynyt rivit ja koordinaattori kirjannut ne.

Ohjaava kysymys koko työlle: *miten tämä auttaa opiskelijaa, joka opiskelee fysiikkaa yksin kello yhdeksän illalla, on ymmärtänyt jotakin
väärin eikä voi kysyä keneltäkään?*

## 0. Yhteenveto

1. **Suurin osa toimeksiannosta on jo jonossa.** Haku, etusivun pikalinkit, virhekäsityspalaute, vihjeportaat ja itsearvioinnin
   suositukset ovat rivillä 86 (hyväksytty B 409, kolme luonnos-PR:ää auki: #1413, #1414, #1416), etusivu rivillä 85, edistymisen
   vienti rivillä 80, lähtötasopolku rivillä 25, esitietokartta rivillä 48, FY9-valmentaja riveillä 11b ja 78. Niitä ei suunnitella
   tässä uudelleen.
2. **Aidosti uutta on kymmenen kohtaa** (rivi 88, kohta 3). Niistä tärkein on virhe, ei ominaisuus: **vastauskenttä hyväksyy minkä
   tahansa yksikön** (`22.5 kg`, `22.5 km`, `22.5 s` kun vastaus on 22,5 m). Todennettu selaimessa.
3. **Kolme toimeksiannon ehdotusta suositellaan jätettäväksi tekemättä** tai korvattavaksi halvemmalla: tehtäväkohtainen
   kolmen kielen valitsin, erillinen jaetun laitteen tila ja kymmenen teemapolun sarja (kohta 6).
4. **Kaksi ristiriitaa hyväksyttyjen päätösten kanssa**: FY4 pilottina (B 409 päätös 9: FY3 ensin) ja kaksikielinen haku (päätös 4:
   jokainen kieli hakee omasta sisällöstään). Molempiin on sovitus, joka ei kumoa päätöstä (kohta 6.5).
5. **Viisi parasta hyötysuhdetta**: yksikkötarkistus (88.1), FY9-palautteen uudelleenkäyttö viittauksena (88.2), kielenvaihto
   joka säilyttää kohdan (88.3), haun englanninkieliset termialiakset käsitekorteista (88.5a) ja jo jonossa oleva 86.12:n
   varapolkusuositus kaikille 114 luvulle.

## 1. Menetelmä ja rajaukset

**Todennettu (T)** tarkoittaa tässä yhtä kolmesta: (a) lähdetiedosto luettu ja rivi nimetty, (b) luku laskettu skriptillä lähdedatasta
(`content/fi/FY*/*/exercises/exercises.json`, `content/fi/FY9/pankki/*.json`, `kortit/`), (c) ajettu Chromiumissa paikallisessa
esikatselurakennuksessa (`build.py fy4-2`, 390 px, `main` 3b4b8ec2). **Oletus (O)** on merkitty erikseen.

Mitä ei ole tehty: julkaistua sivustoa ruukkilab.fi ei ole avattu (selainhavainnot ovat paikallisesta rakennuksesta samasta
lähteestä); vain yksi luku (`fy4-2`) on ajettu selaimessa; englannin ja fi-easyn sivuja on katsottu vain kielenvaihdon osalta;
19 FY9-parin läpikäynti (kohta 2.2) on tekijän ensimmäinen luku, ei science-reviewerin katselmointi; työmääräarviot ovat arvioita.

## 2. Osa A: nykytilan auditointi

Luokat: **On** (toteutettu) · **Osin** · **Jonossa** (rivi nimetty) · **Puuttuu** · **Korjattava** · **Ei kannata**.

### 2.1 Taulukko

| § | Ehdotus | Tila | Näyttö | Rivi |
|---|---|---|---|---|
| 2 | Virhekäsityskohtainen palaute FY1–FY8 | Jonossa, työn alla | T: 7 / 2 265 numeerisella tehtävällä on oma `mistakes` (kaikki FY8:ssa); FY9-pankissa 237 / 237. Yleiset säännöt `sign`, `magnitude`, `time`, `kelvin` ovat kaikilla (`templates/virhe.js` `flMistake`) | 86.8 (#1413), 86.9, 86.10 |
| 2 | Vihjeportaat 1–3 | Jonossa | B 409 päätös 8: porras 3 vasta vastauksen avautuessa; nyt `check_retry` → toisesta väärästä `check_give_up` (`lesson.js:97`) | 86.8–86.9 |
| 2 | "Samanlainen tehtävä eri luvuilla" onnistumisen jälkeen | Osin | T: satunnaistetut rutiinit vain FY1 (5 pohjaa) ja FY9 (13) (`rutiinit/`, `templates/rutiini.js`) | 46 |
| 2 | FY9-palautteen uudelleenkäyttö | **Puuttuu** | T: 19 paria, 17 eri FY1–FY8-tehtävää, sama kuva, vastaus ja yksikkö (kohta 2.2) | **88.2** |
| 2 | Esimerkkipari fy4-2-L1-07 / fy9-liike p-20 | Korjattava | T selaimessa: `35` → yleinen palaute; FY9:ssä "Kerroit loppunopeuden koko ajalla…" | **88.2** |
| 3 | Yksikön tarkistus | **Korjattava (kriittinen)** | T selaimessa ja Nodessa: `22.5 kg`, `22.5 km`, `22.5 s`, `22.5 banaania` → "Oikein."; `2250 cm` → "Tarkista yksikkömuunnokset ja etuliitteet." Syy: `flParse` lukee luvun ja jättää loppuosan huomiotta (`virhe.js:35-47`, kommentti "a unit after it") | **88.1** |
| 3 | Desimaalipilkku ja -piste, kymmenpotenssit, toleranssit | On | T: `flParse`, `flJudge`; testit `test_answer_check.py`, `test_virhe.py` | – |
| 4.1 | Kaksikielinen termitila | **Puuttuu**, aineisto on | T: 691 korttia, 691 yhteistä id:tä fi/en, ei yhtään identtistä paria (FY1 77, FY2 93, FY3 100, FY4 88, FY5 96, FY6 47, FY7 43, FY8 147). Kortissa `kasite`, `maaritelma`, `luku`, `aihe`; ei symbolia, yksikköä eikä kaavaa. `glossary.json` (479 termiä) on vain suomeksi | **88.5** |
| 4.2 | Tehtäväkohtainen kielivalitsin | **Ei kannata** | perustelu kohdassa 6.1 | korvaa 88.3 |
| 4.3 | Kielenvaihto säilyttää kohdan | **Korjattava** | T selaimessa: tehtävän kohdalta (scrollY 14 418) → `en/fy4-2.html`, scrollY 0. Linkki on pelkkä tiedostonimi (`build.py:1015` `link_languages`). Lisäksi kirjoitettu numerovastaus ei seuraa: avain `ruukkilabra:vastaukset:<kieli/sivu>` on kielikohtainen (`lesson.js:111`); editorin ratkaisut, valinnat ja `tarkistettu` ovat kielestä riippumattomia | **88.3** |
| 4.4 | Kielipariteetti | **Osin** | T: en ja fi-easy: 8+8+16+16+17+16+16+16 lukua, fi: FY4:ssä 17. Puuttuu `fy4-17` Noste (en, fi-easy) ja kaikki kahdeksan esimerkkikoetta (`content/en/FY*/koe`, `content/fi-easy/FY*/koe` ei ole). Sovella ja FY9-pankki ovat kaikilla kolmella. Puuttuva sivu ohjataan jo siististi moduulisivun huomautukseen (`link_languages`) | **88.4** |
| 5 | Etusivun navigointi, pikalinkit, Jatka | Jonossa / On | Jatka valmis (82.1), etusivun evoluutio 85.1–85.2, pikalinkit 86.3 | 85, 86.3 |
| 5 | Opettajan linkit toissijaisiksi | Jonossa | moduulisivun painikkeiden ryhmittely | 86.5 |
| 5.1 | Sivustohaku | Jonossa, työn alla | hakuindeksi #1414; kielet erikseen (B 409 päätös 4); tehtävätekstejä ei indeksoida (päätös 12) | 86.1–86.3 |
| 5.1 | Haku toisella kielellä | **Puuttuu**, halpa | korttien en-termit aliaksiksi suomen indeksiin ja päinvastoin | **88.5a** |
| 6 | Itsearviointi → suositus | Jonossa | 86.11–86.12 (korvaa 82.4:n); varapolku 114/114 luvulle | 86.11–86.12 |
| 6 | Itsearvioinnin tasot nimin, kosketus | Jonossa | 86.4 (B 409 päätös 1) | 86.4 |
| 6 | Esitiedot tavoitteeseen | On / Jonossa | esitietokartta 48 (PR 1–2b tehty), `needs.json` | 48, 25 |
| 6 | Opintosessiot 5/15/30/60 min | Osin (FY9) | Lukusuunnitelma 20/40/60 min (`valmentaja.js`, 11b PR 7); FY1–FY8: ei | 86.13 |
| 6.1 | Yritys ja osaaminen erikseen | **Puuttuu** | T: tehtävä lasketaan tehdyksi, kun jokainen kenttä on tarkistettu kerran, "right or wrong" (`lesson.js:30-45`, opettaja 2026-11-07); tallenne `ruukkilabra:tarkistettu` `{parts, of, done}` ei sisällä tulosta | **88.7** |
| 7 | Teemapolut moduulien yli | **Puuttuu** | T: pilotin neljä tehtävää ovat olemassa: fy3-2-L1-04 (190 J), fy4-2-L1-07 (22,5 m), fy6-6-L2-09 (780 kJ), fy6-9-L1-05 (4,0 Ah). Korttien leikkaus rakennetulta sivulta on jo olemassa (`koetila.card_of`, minikokeet) | **88.6** |
| 7 | Kymmenen lisäpolkua | Osin / Ei kannata nyt | päällekkäisyydet kohdassa 6.3 | – |
| 8 | Ajoitettu kertaus | Osin | T: käsitekortit palaavat 5, 10 ja 20 vrk:n päästä (17d PR 1, `kortit.js`); FY9: tila "Vahva, kertaa pian" ja erääntyvät solut; FY1–FY8:n tehtävillä ei ole | 86.13 (myöhemmin) |
| 9 | YO-yhteydet, "täydet pisteet" | On pääosin | seitsenkohtainen mallivastaus jokaisessa tehtävässä (sääntö 7), rastiarviointi (50), `fy9-koe`: rakenne ja vastaustekniikka (44.1), vaikein vaihe -valinta (11b PR 5), YO-vastaavuus (63) | 88.10 (pieni) |
| 10 | Tietosuojaviesti etusivulla | **Puuttuu** | T: `lang/fi.json` `site.home_*` ei sisällä riviä; Tietosuoja-sivu sanoo asian | **88.8** |
| 10 | Poista kaikki oppimistietoni | **Puuttuu** | T: `content/fi/tietosuoja.md` "Miten poistan tiedot?" neuvoo tyhjentämään selaimen sivustotiedot; osapoistot on (Jatka *Tyhjennä*, *Tyhjennä valmentajan tiedot*, rutiinilaskurit) | **88.8** |
| 10 | Jaetun laitteen tila | Puuttuu; **ei kannata omana tilanaan** | kohta 6.2 | 88.8 kattaa tarpeen |
| 10 | Vienti, siirto, ymmärrettävyys | On / Jonossa | 80.1 tehty (#1341), 80.2 QR auki (#1389), työtiedosto ja koko työn tiedosto (17b) | 80 |
| 11 | 360 px, saavutettavuus | On / Jonossa | `check_layout.py` kahdeksalla leveydellä, 320 ja 1366 px (82.6), axe (76.5-G) | 82.6 |
| 12 | Seitsemän vaihetta säilyy | On | sääntö 5, ei muuteta | – |

### 2.2 FY9-parien ensimmäinen läpikäynti (88.2:n lähtötieto)

Haku: sama `figure`, sama `answer`, sama `unit`. Tulos 19 paria, 17 eri FY1–FY8-tehtävää (toimeksiannon "noin 17" pitää). Kahdella
tehtävällä on kaksi FY9-lähdettä, joiden palautteet täydentävät toisiaan.

| FY1–FY8 | FY9-lähde | Vastaus | Ensimmäinen luku |
|---|---|---|---|
| fy2-2-L1-11 | fy9-energia#p-18 | 100 kJ | sopii |
| fy2-4-L2-09 | fy9-energia#p-11 | 25 % | sopii |
| fy3-2-L1-04 | fy9-energia#p-19, fy9-sailymislait#p-3 | 190 J | sopii; yhdiste 250, 150, 100 |
| fy3-3-L2-03 | fy9-kokeellisuus#p-22 | 47,5 kPa | sopii |
| fy3-11-L1-04 | fy9-kaasut#p-14 | 750 J | sopii |
| fy4-2-L1-04 | fy9-liike#p-7 | 1,0 m/s² | sopii |
| fy4-2-L1-07 | fy9-liike#p-20, fy9-kokeellisuus#p-28 | 22,5 m | sopii; yhdiste 35, 10, 5,0 |
| fy4-2-L2-02 | fy9-liike#p-21 | 4,0 m/s | sopii |
| fy4-9-L3-01 | fy9-sailymislait#p-19 | 3,0 m/s | **ei sovi**: FY4:ssä massa 24 kg ja alkunopeus 1,0 m/s, FY9:ssä 16 kg levosta; sama vastaus sattumalta, väärät arvot eri |
| fy4-10-L2-09 | fy9-sailymislait#p-20 | 0,30 kg | sopii |
| fy4-12-L1-04 | fy9-liike#p-22 | 5,0 s | **osin**: FY4 pyytää lukemaan kuvaajasta, FY9 laskemaan; arvo 10,0 sopii, 6,67:n teksti olettaa laskun |
| fy5-8-L1-04 | fy9-aallot#p-5 | 60 N/m | sopii |
| fy5-17-L2-09 | fy9-aallot#p-20 | 6,93 cm | sopii |
| fy6-5-L3-02 | fy9-tasavirta#p-21 | 30 Ω | sopii, jos kytkennän arvot ovat samat (tarkistettava kuvasta) |
| fy6-15-L3-03 | fy9-sahkokentta#p-24 | 50 mA | sopii |
| fy7-3-L2-10 | fy9-magnetismi-valo#p-12 | 6,0 A | sopii |
| fy7-9-L2-02 | fy9-magnetismi-valo#p-18 | 2 415 K | sopii |

Tulos: 15 näyttää suoraan käyttökelpoiselta, 1 osin, 1 ei. Tämä on juuri se syy, miksi toimeksianto vaatii yksittäisen tarkistuksen:
sama kuva ja sama vastaus eivät takaa samaa tilannetta. Lisäksi 20 paria, joilla on sama luku ja vastaus mutta ei samaa kuvaa, on
jätetty pois: ne ovat todennäköisesti sattumaa.

## 3. Osa B: priorisoitu kehitysjono (uudet rivit 88.1–88.10)

Jo jonossa olevia rivejä ei toisteta. Jaettu = `scripts/`, `templates/`, `site/site.css`, `lang/`, `build.py` (sääntö 3: yksin ja ensin).
Työmäärä: **S** yksi lyhyt PR, **M** yksi PR ja katselmointikierros, **L** useita PR:iä.

### 88.1 Yksikön tarkistus vastauskentässä (prioriteetti: kriittinen)
- **Kuvaus:** kirjoitettu yksikkö luetaan ja verrataan tehtävän yksikköön. Pelkkä luku hyväksytään kuten nyt.
- **Pedagoginen perustelu:** yksikkö on osa vastausta; sivu, joka kuittaa `22,5 kg` oikeaksi matkaksi, vahvistaa virhettä juuri silloin, kun kukaan ei korjaa. Formatiivinen palaute on arvokkainta virheen hetkellä.
- **Hyöty opiskelijalle:** väärä suure, väärä etuliite ja oikea mutta eri yksikössä annettu vastaus saavat kukin oman, oikean kuittauksensa.
- **Uudelleenkäyttö:** `flParse` palauttaa jo loppuosan sisäisesti (`m[5]`); `flJudge` on ainoa sääntö oppitunnille, tutkimustehtäville, rutiineille ja arviointisivulle (17e); `check_mistake_magnitude` on olemassa.
- **Toteutus:** `flUnit(teksti)` → `{dim, kerroin}` pienestä taulukosta (SI-perusyksiköt, johdannaiset N, J, W, Pa, V, Ω, C, Hz, T, Wb, F, eV, Wh, l, h, min, °C/K-ero erikseen; etuliitteet p…T). `flJudge`: (1) ei yksikköä → kuten nyt; (2) sama dimensio → arvo muunnetaan tehtävän yksikköön ja arvioidaan (`2250 cm` → oikein; `22.5 km` → väärä, palaute etuliitteestä); (3) eri dimensio → väärä, palaute "tarkista yksikkö"; (4) tunnistamaton loppuosa (`banaania`) → ei yritystä, ohje kuten `check_number`. **Varaventtiili:** jos tehtävän oma `unit` ei jäsenny taulukolla, tarkistus on pois päältä siltä tehtävältä (nykykäytös). Rakennusaikainen raportti kertoo osuuden.
- **Tiedostot:** `templates/virhe.js`, `templates/lesson.js` (palauteteksti), `lang/*.json` (js-lohko), `scripts/test_answer_check.py`, `scripts/test_virhe.py`, uusi `scripts/yksikot.py report`; arviointisivu (`test_luokka.py`) ja `rutiini.js` käyttävät samaa funktiota.
- **Riippuvuudet:** #1413 (86.8) muuttaa samoja tiedostoja → 88.1b vasta sen jälkeen. 88.1a (testit) voi mennä heti.
- **Toteutustyö:** M. **Sisältötyö:** ei. **Käännökset:** 2–3 uutta palautetekstiä × 3 kieltä (B). **Tieteellinen katselmointi:** yksikkötaulukko (dimensiot, kertoimet) kerran. **Pedagoginen:** palautetekstit. **Visuaalinen:** ei uutta asettelua; 360 px:n palautteen pituus.
- **Testit:** 88.1a ennen muutosta: kultainen taulukko nykykäytöksestä (kaikki hyväksyttävät syötemuodot, noin 200 riviä) ja jokainen 217 eri `unit`-merkkijonosta raporttiin; 88.1b: samat rivit + yksikkörivit; selaintesti kolmella kielellä.
- **Riskit:** väärä hylkäys on pahempi kuin nykyinen väärä hyväksyntä. 217 eri yksikkömerkkijonosta moni ei ole SI-yksikkö (`kertaa` 34, `kpl` 21, `€` 14, `· 10⁸ m/s`, tyhjä 95): siksi varaventtiili ja raportti. 894 tehtävän teksti nimeää vastausyksikön ("Anna vastaus kilojouleina"): päätös 1.
- **Hyväksymiskriteerit:** toimeksiannon seitsemän esimerkkiä täsmälleen; ei yhtään aiemmin hyväksyttyä pelkkää lukua hylätä (kultainen taulukko); raportissa jäsentymättömien yksiköiden lista; vanhat tallenteet ennallaan.

### 88.2 FY9-palautteen uudelleenkäyttö viittauksena (korkea)
- **Kuvaus:** 15–16 tarkistettua FY1–FY8-tehtävää saavat FY9-pankin virhepalautteen. Tekstiä ei kopioida: sivutiedostoon tulee viite (`"fy4-2-L1-07": ["fy9-liike#p-20", "fy9-kokeellisuus#p-28"]`), ja rakennus hakee palautteen sivun kielellä.
- **Perustelu:** virhekohtainen palaute samalle kuvalle on jo kirjoitettu ja kolmesti katselmoitu kolmella kielellä. Kuvaajatehtäviä 86.8:n moottori ei pysty johtamaan (lukeminen kuvaajasta ei ole lauseke), joten nämä täydentävät moottoria eivätkä kilpaile sen kanssa.
- **Uudelleenkäyttö:** tehtävän `mistakes` → `data-mistakes` on jo käytössä (FY8:n 7 tehtävää, tutkimusvaiheen 518 virhettä); 86.9:n sivutiedosto `kertaus/virhevihjeet.json`; sääntö "resurssilla on yksi koti, linkitetään, ei kopioida".
- **Tiedostot:** `kertaus/virhevihjeet.json` (viitteet), `scripts/build.py` tai `virhe_saannot.py` (haku pankista), tarkistus: viitattu tehtävä on olemassa, sama `figure`, `answer`, `unit`.
- **Riippuvuudet:** 86.8 mainissa (sama sivutiedosto ja liitos). **Työ:** S–M. **Sisältö:** ei uutta tekstiä. **Käännökset:** ei (pankki on kolmella kielellä). **Tieteellinen:** pari kerrallaan: sama tilanne, samat lähtöarvot, väärä arvo syntyy samasta virheestä (kohta 2.2 on vasta lähtötieto). **Pedagoginen:** delta, sävy tehtäväyhteydessä. **Visuaalinen:** ei.
- **Riskit:** pankin tekstin muutos muuttaa myös luvun palautetta (haluttu, mutta tarkistus sitoo parin vastaukseen ja kuvaan; ero kaataa CI:n). **Kriteerit:** `35` tehtävässä fy4-2-L1-07 antaa FY9:n palautteen kolmella kielellä; fy4-9-L3-01 ei ole mukana.

### 88.3 Kielenvaihto säilyttää kohdan ja numerovastaukset (korkea)
- **Kuvaus:** kielivalikon linkki saa klikkaushetkellä ankkurin: näkyvissä oleva tehtävä (`#fy4-2-L1-07`), muuten vaihe (`#tutki`). Tunnisteet ovat samat kaikilla kielillä. Numerovastaukset luetaan toisen kielen avaimesta, jos oma on tyhjä (vain luku; tallennemuoto ei muutu).
- **Perustelu:** kaksikielinen opiskelu on käytännössä "näytä sama kohta toisella kielellä". S2-opiskelija, joka tarkistaa yhden sanan selkosuomesta ja putoaa luvun alkuun 14 000 px:n päähän, ei tee sitä toista kertaa.
- **Uudelleenkäyttö:** 82.1:n ankkurilogiikka (`jatka.js` `withStage()`), vaihepalkin `aria-current="step"`, puuttuvan sivun ohjaus (`link_languages`).
- **Tiedostot:** `templates/lesson.js` (yksi kuuntelija `a.lang`:lle; lukuvara `ANS_KEY`:lle), `scripts/test_stagebar.py` tai uusi `test_kielenvaihto.py`. **Riippuvuudet:** ei; jaettu, yksin. **Työ:** S. **Uudet tekstit:** ei. **Katselmoinnit:** ei sisältöä; selaintesti.
- **Testit:** fi → en → fi-easy tehtävän kohdalta ja jokaisesta vaiheesta, 390 ja 1280 px; ankkuri osuu vaihepalkin alle; puuttuva käännös (`fy4-17`) vie edelleen moduulisivun huomautukseen; numerovastaus näkyy toisella kielellä.
- **Riskit:** suljetussa tasolaatikossa oleva tehtävä: laatikon pitää aueta ankkurista (toimii jo `#id`-linkeillä, tarkistettava). **Kriteerit:** scrollY ei ole 0 ja kohteen yläreuna on näkyvissä; ei uutta tallennusavainta.

### 88.4 Kielipariteetti: Noste ja esimerkkikokeet (keskitaso)
- **Kuvaus:** `fy4-17` Noste englanniksi ja selkosuomeksi (luku ja tehtävät); esimerkkikokeet FY1–FY8 englanniksi ja selkosuomeksi kurssi kerrallaan.
- **Perustelu:** englanninkielinen opiskelija ei nyt voi harjoitella kokeeseen eikä opiskella nostetta; puute on sisällössä, ei tekniikassa.
- **Uudelleenkäyttö:** `/lesson`- ja `/exam`-putket, `check_i18n.py`, kuvat ovat kielestä riippumattomia. **Riippuvuudet:** 50.x (rastit) koskee kokeita kurssi kerrallaan: käännös kannattaa tehdä saman kurssin 50.x-PR:n jälkeen, ettei katselmoida kahdesti. Painosmalli 2027 (45) ei estä: jäädytys ei koske kokeita, ja `fy4-17` on uusi kieliversio, ei muutos.
- **Työ:** L (1 + 8 PR:ää). **Sisältö:** käännös, ei uutta fysiikkaa. **Katselmoinnit:** kaikki kolme per kieliversio. **Kriteerit:** `content/en/FY*/koe` ja `content/fi-easy/FY*/koe` olemassa ja julkaistu; pariteettiraportti `check_i18n.py`:ssä tyhjä.
- **Päätös 5:** tehdäänkö selkosuomen kokeet (koe on arviointitilanne; selkokielinen koe voi olla tarpeen juuri S2-opiskelijalle).

### 88.5 Kaksikielinen käsitetila korttien pareista (korkea a, keskitaso b–c)
- **a. Haun aliakset:** 86.1:n indeksiin jokaisen käsitteen toisen kielen nimi hakusanaksi (`acceleration` → Kiihtyvyys suomen indeksissä). Ei muuta B 409:n päätöstä 4: sisältö pysyy kielikohtaisena, vain hakusana on kaksikielinen. Työ S, ei uusia tekstejä.
- **b. Luvun käsitteet kahdella kielellä:** luvun korteista (`luku`-kenttä) suljettu laatikko Teorian loppuun: käsite · toisen kielen käsite · määritelmä sivun kielellä · linkki Käsitetakomoon. Ei tekstin sisäistä sanantunnistusta (suomen taivutus tekee siitä epäluotettavan). Työ M; yksi uusi otsikko (B).
- **c. Käsitetakomo:** kortin kääntöpuolelle toisen kielen käsite. Työ S.
- **Perustelu:** käsitteen nimi kahdella kielellä tukee S2-opiskelijaa, englanninkielistä opiskelijaa ja jatko-opintoihin tähtäävää ilman uutta sisältöä. **Ei lisätä** kortteihin symbolia, yksikköä ja kaavaa: ne ovat jo kaavahakemistossa (17f PR 1), ja kolmas ylläpidettävä paikka rikkoisi säännön "kaava kerran".
- **Riippuvuudet:** a: 86.1; b: ei; c: ei. **Katselmoinnit:** korttiparien vastaavuus on jo katselmoitu (13, en-kortit FY6 ja FY8); b ja c: visuaalinen. **Riskit:** FY6:n ja FY7:n korttimäärä on pieni (47, 43), joten laatikko jää joissakin luvuissa tyhjäksi → ei näytetä.

### 88.6 Teemapolun pilotti "Mitä pinta-ala kertoo?" (keskitaso)
- **Kuvaus:** yksi sivu, jolle rakennus leikkaa neljän olemassa olevan tehtävän kortit rakennetuilta lukusivuilta (fy3-2-L1-04, fy4-2-L1-07, fy6-6-L2-09, fy6-9-L1-05) ja jonka lopussa on yksi uusi siirtokysymys mallivastauksineen: miten akselien suureet ja yksiköt kertovat pinta-alan merkityksen (N · m = J, m/s · s = m, W · s = J, A · h = Ah), myös negatiivinen pinta-ala.
- **Perustelu:** siirtovaikutus ja lomitus: sama rakenne neljässä asiayhteydessä. Kuvaajan pinta-alan tulkinta on YO-kokeessa toistuva taito, ja 88.2 antaa kolmelle tehtävistä virhekohtaisen palautteen.
- **Uudelleenkäyttö:** `koetila.card_of` ja minikoesivujen malli (ei tekstin kopiointia, tunnisteet yksilöllisiä), sivutiedosto `kertaus/`-kansiossa, FY9-kurssisivun laattarivi.
- **Tiedostot:** uusi `kertaus/polut.json`, `scripts/polku.py`, `build.py`, `ci_scope.py`, `lang/` (otsikko ja johdanto). **Riippuvuudet:** 88.2; sijoitus FY9:n alle (päätös 6). **Työ:** M. **Sisältö:** johdanto (alle 120 sanaa) ja siirtokysymys. **Käännökset:** 3 kieltä. **Katselmoinnit:** kaikki kolme uudelle tekstille; leikatut kortit kantavat omansa.
- **Riskit:** FY6-tehtävät opiskelijalle, joka ei ole käynyt FY6:ta: siksi polku kuuluu kertaukseen (FY9), ei FY3:n tai FY4:n luvun loppuun. **Kriteerit:** neljä korttia toimivat kuten luvussaan (tarkistus, ratkaisu, tallenne samalla tunnisteella); sivu toimii 360 px:llä.
- **Pysähdys:** toinen polku (Kulmakerroin fysiikassa) vasta, kun opettaja on nähnyt ensimmäisen.

### 88.7 Yritys ja osaaminen erikseen (keskitaso)
- **Kuvaus:** `ruukkilabra:tarkistettu`-tietueeseen lisäkentät `ok` (osat, joiden ensimmäinen tarkistus oli oikein) ja `apu` (ratkaisu avattu ennen oikeaa vastausta). "Tehty" lasketaan kuten ennen. Esitys: tasolaatikon tehtävän kohdalla kaksi eri merkkiä (yritetty · oikein ensimmäisellä), moduulisivulla ei uutta lukua.
- **Perustelu:** metakognitio: opiskelija näkee, mihin kannattaa palata. Yksi oikea vastaus ei tarkoita osaamista, joten prosentteja eikä "hallittu"-sanaa ei näytetä (sama linja kuin Valmentajassa: ei prosentteja, itsearvio ei yksin anna Vahva-tilaa).
- **Uudelleenkäyttö:** `fl:attempt` antaa jo `state` ja `first`; Valmentajan tilasanat. **Tiedostot:** `lesson.js`, `tehty.js`, `edistyminen.js` ja `siirto.js` (viennin validointi hyväksyy lisäkentät), `test_edistyminen.py`. **Riippuvuudet:** 80.2 mainissa; ennen 86.13:a (antaa sille näytön).
- **Työ:** M. **Uudet tekstit:** 1–2 `aria`-nimeä (B). **Riskit:** vientitiedoston v1-validointi hylkää tuntemattoman kentän → versiointi tai salliva luku; "Yritä ensin" -päätös (mitään ei tallenneta) ei muutu. **Kriteerit:** vanha tallenne ja vanha vientitiedosto toimivat; uusi kenttä kulkee viennissä.

### 88.8 Poista kaikki oppimistietoni ja tietosuojarivi (korkea, pieni)
- **Kuvaus:** Tietosuoja-sivulle painike, joka vahvistuksen jälkeen poistaa tämän selaimen oppimistiedot: kaikki `ruukkilabra:*`- ja `fl:*`-avaimet, istuntoavaimet ja ratkaisueditorin IndexedDB:n. Vahvistus kertoo, mitä poistuu, ja tarjoaa ensin varmuuskopion (koko työn tiedosto, 17b). Verkottoman käytön välimuisti ja ääneenluvun puhemalli säilyvät. Lisäksi yksi rivi sivun alatunnisteeseen Tietosuoja-linkin viereen: "Maksuton. Ei kirjautumista. Ei mainoksia. Edistymisesi tallentuu omalle laitteellesi."
- **Perustelu:** lupaus "tiedot ovat sinun" on uskottava vasta, kun ne voi poistaa yhdellä painikkeella. Koulun yhteiskoneella tämä on myös käytännön tarve.
- **Uudelleenkäyttö:** `kaikki.js` luettelee jo kaikki avaimet vientiä varten; `flPadStore.clear()`; Jatkan *Tyhjennä* ja *Tyhjennä valmentajan tiedot* säilyvät erillisinä (ne säilyttävät vastaukset tarkoituksella).
- **Tiedostot:** `templates/kaikki.js` tai uusi `poista.js`, `content/*/tietosuoja.md`, `lang/`, `scripts/test_poista.py`. **Riippuvuudet:** 80.2 mainissa (sama alue). **Työ:** S. **Tekstit:** painike, vahvistus, valmis-viesti, alatunnisterivi × 3 kieltä (B). **Katselmoinnit:** tietosuojatekstin delta.
- **Testit:** täytetään jokainen avaintyyppi, poistetaan, etuliitteillä ei jää avaimia, välimuisti jää, sivu toimii heti sen jälkeen. **Riskit:** peruuttamaton → vahvistus nimeää määrän ("37 ratkaisua, 112 tarkistettua tehtävää") ja varmuuskopio on yhden painalluksen päässä.

### 88.9 FY4: käsin kirjoitetut virhevihjeet kuvaajatehtäviin (korkea; 86.10:n FY4-osan täsmennys)
Katso kohta 5 (osa E). Ei uutta moottoria: 86.8 + 88.2 + tehtäväkohtaiset `mistakes` niille kuvaaja- ja kuvatehtäville, joita moottori ei voi johtaa.

### 88.10 Sovella itsenäisesti → vastaustekniikka (matala, pieni)
- **Kuvaus:** Sovella itsenäisesti -tehtävien pisteytysohjeen yhteyteen linkki `fy9-koe`-yksikön vastaustekniikkaan. Ei uutta komponenttia.
- **Perustelu:** "Miten tästä saisi täydet pisteet?" on jo olemassa kolmessa muodossa (seitsenkohtainen mallivastaus, rastittava pisteytysohje, vastaustekniikka). Neljäs muoto lisäisi tekstiä eikä ymmärrystä. YTL:n pisteytystä ei esitetä omana arviona.
- **Työ:** S, yksi linkkiteksti (B). **Riippuvuudet:** 50.2.

### 3.1 Rinnakkaisuus

| Yksin ja peräkkäin (jaettu) | Rinnakkain |
|---|---|
| 88.1a → (86.8 #1413) → 88.1b → 88.2 → 88.3 → 88.8 → 88.7 → 88.5b–c → 88.6 | 88.4 kurssi kerrallaan (eri kurssit rinnakkain), 88.9:n sisältö (FY4, yksi sessio), 88.5a 86.1:n mukana |

88.1b, 86.8 ja 88.2 koskevat samaa `virhe.js`/`lesson.js`-kohtaa: ei koskaan kahta yhtä aikaa.

## 4. Osa D: kolmen kuukauden tiekartta (sovitettu jonoon)

| Kuukausi | Jo jonossa (ei uutta päätöstä) | Uutta (rivi 88) |
|---|---|---|
| **1: oikeellisuus ja löydettävyys** (joulu–tammikuu) | 86.1–86.3 haku, 86.4 tasot nimin, 86.8–86.9 moottori ja FY3-pilotti, 85.1–85.2 etusivu, 80.2 QR | **88.1** yksikkötarkistus, **88.3** kielenvaihdon kohta, **88.5a** haun aliakset, **88.2** FY9-viitteet |
| **2: itsenäinen opiskelu** (tammi–helmikuu) | 86.10 kurssit, 86.11–86.12 suositukset, 86.5 moduulisivu, 86.6–86.7 galleria | **88.9** FY4:n kuvaajavihjeet, **88.8** tietojen poisto, **88.7** yritys ja osaaminen, **88.4** Noste (en, fi-easy) |
| **3: vakiinnutus** (helmi–maaliskuu) | 86.10 loput kurssit, 50.x rastit, 86.13:n suunnitelma (ajoitettu kertaus FY1–FY8 Valmentajan mallilla) | **88.6** teemapolun pilotti, **88.5b–c** luvun käsitteet, **88.4** esimerkkikokeet kurssi kerrallaan, **88.10** |

Muutos toimeksiannon pohjaan: yksikkötarkistus ja kielenvaihto ovat kuukauden 1 kärjessä, koska ne ovat pieniä ja korjaavat
virheen; FY4-pilotti on kuukaudessa 2, koska se tarvitsee 86.8:n ja 88.2:n; ajoitettu kertaus on kuukaudessa 3 vain suunnitelmana.

## 5. Osa E: FY4-pilotin toteutusmäärittely (88.9)

**Miksi FY4 on eri pilotti kuin FY3.** FY3 (86.9) testaa moottoria, joka johtaa väärät arvot laskulausekkeesta. FY4:n alkupää on
kuvaajia: 336 numeerisesta tehtävästä 40 on `kind: graph` ja 34:llä on kuva, eikä kuvaajan lukemista voi johtaa lausekkeesta.
FY4 testaa siis toista puolta: käsin kirjoitettu ja FY9:stä viitattu palaute.

**Valitut luvut ja tehtävät (ensimmäinen erä, noin 30 tehtävää):**

| Luku | Miksi | Lähde |
|---|---|---|
| Paikka, nopeus ja tasainen liike kuvaajina (fy4-1) | kulmakerroin ↔ arvo, paikka ↔ matka | käsin |
| Kiihtyvyys ja tasaisesti kiihtyvä liike (fy4-2) | pinta-ala ↔ kulmakerroin, loppunopeus ↔ keskinopeus | FY9-viitteet (L1-04, L1-07, L2-02) + käsin |
| Newtonin toinen laki (fy4-4) | kerto ↔ jako, massa ↔ paino | moottori (86.8) |
| Paino, kitka ja kalteva taso (fy4-6) | sin ↔ cos, massa ↔ paino | käsin (`suure`-perhe vaatii merkinnän) |
| Liikemäärä ja impulssi; säilyminen (fy4-9, fy4-10) | etumerkki ja suunta, pinta-ala (F,t)-kuvaajassa | FY9-viite (fy4-10-L2-09) + käsin |
| Kahden kappaleen liikkeiden vertailu (fy4-12) | leikkauspiste ↔ loppuhetki | FY9-viite osin (L1-04) |

**Miten se toimii (tehtävä fy4-2-L1-07, vastaus 22,5 m).** Tekstit ovat FY9-pankin omat, eivät uusia:

| Yritys | Syöte | Suomi | English | Selkeä suomi |
|---|---|---|---|---|
| 1 | `35` | Kerroit loppunopeuden koko ajalla. Nopeus kasvaa alusta loppuun, joten käytä keskinopeutta. | You multiplied the final speed by the whole time. The speed grows from start to end, so use the average speed. | Kerroit loppunopeuden koko ajalla. Nopeus kasvaa alusta loppuun, joten käytä keskinopeutta. |
| 1 | `10` | Kerroit alkunopeuden koko ajalla. Nopeus kasvaa, joten matka on suurempi. | You multiplied the initial speed by the whole time. The speed grows, so the distance is larger. | Kerroit alkunopeuden koko ajalla. Nopeus kasvaa, joten matka on suurempi. |
| 1 | `5` | Tämä on nopeuden muutos Δv. Matka on kuvaajan ja aika-akselin väliin jäävä pinta-ala. | This is the change in velocity Δv. The distance is the area between the graph and the time axis. | Tämä on nopeuden muutos Δv. Matka on kuvaajan ja aika-akselin väliin jäävä pinta-ala. |
| 1 | `22,5 km` | yksikköpalaute (88.1, teksti B-hyväksyntään) | | |
| 2 | sama virhe | porras 2 (86.9:n perheteksti) ja vastaus avautuu (B 409 päätös 8) | | |
| – | `18` | nykyinen yleinen viesti: tunnistamatonta virhettä ei arvata | | |

Huomio selkosuomesta: pankin fi-easy-palaute on tässä sama kuin suomen. Jos se halutaan selkeämmäksi, muutos tehdään pankkiin
(yksi koti), ei lukuun.

**Säännöt:** palaute ei koskaan kerro oikeaa vastausta eikä ehdokasarvoa; diagnoosi vain, kun arvo osuu yhteen virheeseen
tehtävän omalla hyväksymiskaistalla; kaksi mahdollista syytä → yleinen viesti; ratkaisun avautumissäännöt ennallaan.

**Arviointi ilman opiskelijatietoja:**
1. Kattavuusraportti (deterministinen, CI): kuinka monella FY4:n numeerisella tehtävällä on vähintään yksi tunnistettava virhe, lähteittäin (moottori, FY9-viite, käsin).
2. Väärien osumien koe: 10 000 satunnaista väärää arvoa per tehtävä; kahden diagnoosin osuma on virhe.
3. Opettajan otos: 30 satunnaista riviä (tehtävä, väärä arvo, palaute) ennen yhdistämistä.
4. Kolme katselmointia jokaiselle uudelle tekstille; science-reviewer tarkistaa, että väärä arvo todella syntyy nimetystä virheestä.
5. Vapaaehtoinen luokkahavainto: opettaja katsoo oman ryhmänsä kanssa, auttoiko vihje (paperilla tai keskustellen, ei sivuston kautta).

**Laajennus FY1–FY8:** sama kolmijako kurssi kerrallaan 86.10:n järjestyksessä: moottori ensin (ei tekstityötä), FY9-viitteet (kohta 2.2:n
lista), sitten käsin kirjoitetut vihjeet vain tehtäviin, joissa raportti näyttää aukon ja tehtävä on ydintehtävä (`core: true`, 342
numeerista tehtävää). Tavoite ei ole 2 265 / 2 265, vaan että jokaisen luvun ydintehtävissä yleisin virhe tunnistetaan.

## 6. Osa F: kriittinen arvio

### 6.1 Tehtäväkohtainen kielivalitsin: ei
Kolmen kielen tekstit jokaisen tehtävän sisään kolminkertaistaisivat tehtävätekstin sivulla ja verkottomassa välimuistissa, sitoisivat
kolmen kieliversion katselmoinnit samaan sivuun (nyt jokaisella on oma tiiviste) ja toisivat valitsimen jokaiseen 2 680 tehtävään
vastoin linjaa "käyttöliittymään ei lisätä tekstiä". 88.3 antaa saman hyödyn: kielivalikko vie samaan tehtävään, vastaukset mukana.

### 6.2 Jaetun laitteen tila: ei omana tilanaan
Tallennus tehdään suoraan 15 skriptistä (`templates/*.js`, joissa on `localStorage`). Tila, joka ohittaa tallennuksen, pitäisi kytkeä jokaiseen, ja sen suurin riski on
hiljainen: opiskelija unohtaa tilan päälle ja menettää työnsä. Selaimen yksityinen ikkuna tekee saman luotettavasti (sivu neuvoo
jo niin), ja 88.8:n poistopainike kattaa tilanteen, jossa työ on jo tehty.

### 6.3 Kymmenen teemapolkua: yksi pilotti, päällekkäisyydet ensin

| Ehdotettu polku | On jo |
|---|---|
| Säilymislait | `fy9-sailymislait` |
| Mittausepävarmuus ja kokeellisuus | `fy9-mittaaminen`, `fy9-kokeellisuus`, FY10:n tutkimukset |
| Onko vastaukseni järkevä? | suuruusluokkatehtävät (57), mallivastauksen kohta 7 jokaisessa tehtävässä |
| Matematiikka fysiikassa | `esitiedot-matematiikka.json`, esitietokartta (48), rutiiniharjoitukset (46) |
| Fysiikan yleisimmät virhekäsitykset | Yleinen virhekäsitys -laatikot (tiekartan kohta 8), lähtötasopolku (25) |
| Kuvaajasta malliin | aineistotehtävät (19), mittausdatan vienti (52) |

Aidosti uusia ovat *Mitä pinta-ala kertoo?*, *Kulmakerroin fysiikassa* ja *Kun suure kaksinkertaistuu*. Jokainen polku on sivu, jolla on
omat katselmointinsa ja joka vanhenee, kun sen tehtävät muuttuvat: siksi yksi pilotti ja pysähdys.

### 6.4 Muut varaukset
- **"Samanlainen tehtävä eri luvuilla"** toimii vain satunnaistetuissa rutiineissa (46). Tavallisilla tehtävillä ei ole parametreja; niiden muuttaminen pohjiksi olisi 2 265 tehtävän uudelleenkirjoitus.
- **Ajoitettu kertaus tehtäville** tarvitsee ensin näytön (88.7) ja pohjat (46). Toinen, Valmentajasta erillinen aikataulutin olisi kaksi ylläpidettävää järjestelmää: laajennus tehdään Valmentajan mallilla (86.13).
- **Korttien symboli, yksikkö ja kaava:** ei kolmatta kotia kaavalle (6.1:n tapaan ylläpitosyy).
- **Yksinkertaistettavaa nykyisessä:** kolme erillistä tyhjennyspainiketta ja neljä tiedostotoimintoa (työtiedosto, koko työ, edistyminen, QR) ovat opiskelijalle vaikeita erottaa; 86.5 ryhmittelee painikkeet, ja 88.8:n vahvistus on luonteva paikka selittää ero yhdellä virkkeellä.

### 6.5 Ristiriidat aiempien päätösten kanssa

| Toimeksianto | Päätös | Sovitus |
|---|---|---|
| FY4 pilottina | B 409 päätös 9: FY3 ensin, #1413 työn alla | FY3 pysyy moottorin pilottina; FY4 on käsin kirjoitetun ja viitatun palautteen pilotti (88.9) |
| Kaksikielinen haku | B 409 päätös 4: kielet erikseen | vain termialiakset (88.5a) |
| Tehtävät haussa | B 409 päätös 12: ei indeksoida | ei muuteta |
| Uusia otsikoita ja rivejä | yleinen linja 2026-11-14 | jokainen uusi teksti listattu B-hyväksyntään; ehdotukset minimoivat ne |
| Opettajan linkit pois näkyvistä | "ei opettajatoimintoja lisää" | ei poisteta mitään; 86.5 |
| Edistyminen "tehty" väärästä vastauksesta | opettaja 2026-11-07 | laskuri ei muutu; 88.7 lisää rinnalle |
| Porras 3 "näytä ensimmäinen laskuvaihe" | B 409 päätös 8 | porras 3 avautuu vastauksen kanssa |

### 6.6 Viisi parasta hyötysuhdetta

1. **88.1 yksikkötarkistus.** Yksi jaettu funktio, vaikuttaa jokaiseen vastauskenttään; korjaa virheen, joka opettaa väärin.
2. **88.2 FY9-viitteet.** Noin 15 tehtävää saa kolmikielisen, katselmoidun palautteen ilman yhtään uutta lausetta.
3. **88.3 kielenvaihdon kohta.** Muutama rivi; tekee kolmesta kieliversiosta yhden kaksikielisen oppimisympäristön.
4. **86.12 varapolkusuositus** (jo jonossa). Itsearvio saa seuraavan askeleen kaikissa 114 luvussa ilman uutta sisältöä.
5. **88.5a haun aliakset.** Kaksikielinen haku lähes ilmaiseksi 691 korttiparista.

Kuudes: 88.8 tietojen poisto (pieni, tekee tietosuojalupauksesta konkreettisen).

## 7. Päätöslista opettajalle

| # | Kysymys | Suositus |
|---|---|---|
| 1 | Hyväksytäänkö oikea arvo toisessa yhteensopivassa yksikössä (`2250 cm`, kun kysytään metreinä), myös kun tehtävä sanoo "Anna vastaus kilojouleina" (894 tehtävää nimeää yksikön)? | Kyllä: fysikaalisesti oikea vastaus on oikea. Tehtävän teksti ohjaa, kenttä ei rankaise. |
| 2 | Onko väärällä yksiköllä annettu oikea luku "väärä" vai "lähellä"? | Väärä, omalla palautteella; lasketaan yritykseksi. |
| 3 | Tunnistamaton loppuosa (`22,5 banaania`): hylätäänkö vai ohjataanko? | Ohjataan (ei yritys): "Kirjoita luku ja tarvittaessa yksikkö." |
| 4 | Rivi 88 jonoon ja järjestys kohdan 3.1 mukaan? | Kyllä; 88.1a heti. |
| 5 | Esimerkkikokeet myös selkosuomeksi? | Kyllä, kurssin 50.x-PR:n jälkeen. |
| 6 | Teemapolun paikka: FY9:n kurssisivu vai etusivu? | FY9:n kurssisivu (kertausta; FY6-tehtävät mukana). |
| 7 | Alatunnisteen tietosuojarivi: sanamuoto ja paikka | Toimeksiannon sanamuoto, alatunnisteeseen; ei etusivun yläosaan (85.2). |
| 8 | Luvun käsitteet kahdella kielellä (88.5b): uusi suljettu laatikko Teoriaan? | Kyllä pilottina yhdessä kurssissa (FY4), sitten päätös. |
| 9 | 88.7: näytetäänkö "oikein ensimmäisellä" tehtävän kohdalla? | Kyllä merkkinä, ei lukuna eikä prosenttina. |
