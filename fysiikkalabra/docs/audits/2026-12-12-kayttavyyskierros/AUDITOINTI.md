# Käytettävyyskierros, kohta 0: nykytilan auditointi (jonorivi 82.0)

Toimeksianto sanatarkasti: `BRIEF.md`. Auditointi on tehty `main`-haarasta 157cd367 (2026-12-12), paikallisella rakennuksella (`python scripts/build.py`) ja Playwright-Chromiumilla
(`/opt/pw-browsers/chromium`, 390 ja 1280 px). Avoimet PR:t luettu GitHubista (#1336, #1335, #1344, #1341, #1338, #1343, #1345, #1333, #1331, #1329, #1325). Ei toteutusta, ei uusia käyttöliittymätekstejä.
Merkinnät: **Toistettu** = ajettu selaimessa tässä auditoinnissa; **Luettu** = todettu koodista tai toisen PR:n dokumentista, ei ajettu; **Ei tutkittu** = jää toteutuksen ensimmäiseksi vaiheeksi.

## Yhteenveto

| PR | Ongelma todennettu? | Jo olemassa | Työn alla | Toistettu | Seuraava askel |
|---|---|---|---|---|---|
| 1 Jatka | **Kyllä** (ankkuri puuttuu; vanhentunut tallennus antaa kuolleen linkin) | Tallennusmalli, viimeisin-avain, Tyhjennä, tyhjän selaimen tila, takaisin | ei mikään | **kyllä** | 82.1 (ensin, jaettu) |
| 2 FY9 | Pääosin jo ratkaistu #1336:ssa; jäljelle 3 pientä kohtaa | A, B, D lähes kokonaan, C osin | #1336 (78.2), #1344 (76.5) | luettu | 82.2 (vasta #1336:n jälkeen) |
| 3 Oppituntinavigointi | **Ei todennettu** (ei yksittäistä toistettua virhettä) | vaihepalkki, Seuraava luku -teksti, murupolku | 66.3a/b (jonossa, ei aloitettu) | osin (mitat) | 82.3 (kuvat ja päätös ennen toteutusta) |
| 4 Itsearviointi → harjoittelu | Aukko todennettu: tavoitteilla ei ole tunnisteita tehtäviin | itsearvio (4 tasoa), rasti (50.x), vaihe-/lukutila | 50.2–50.12; rivi 25 (lähtötesti) | luettu | 82.4 (suunnitelma + B, ei suoraan toteutukseen) |
| 5 Etusivu | **Ei todennettu** (korkeus ei ole ongelma tässä mielessä; ryhmittely on valinta) | 8 + 9 laattaa, Kiviruukki-tunniste | – | **kyllä** (mitat) | 82.5 (päätös opettajalle) |
| 6 Testit | Aukot todennettu: 320 px ja 1366 px puuttuvat asettelutestistä, ei kontrastitestiä, ei reittitestejä A–H | 8 leveyttä, check_a11y (staattinen), test_jatka, test_stagebar, test_home | #1341 (vienti/tuonti) | luettu | 82.6 (kulkee kierroksen mukana) |

## PR 1 – Jatka (ERITTÄIN KORKEA)

**Toisto (kyllä, 1280 ja 390 px).** Kuvat `kuvat/jatka-toisto-1280.webp`, `jatka-toisto-390.webp`. Kulku: avaa `fy5-1.html`, valitse vaihepalkista vaihe 4 *Teoria* (id `selita`) →
`lesson.js` kirjoittaa `ruukkilabra:viimeisin {file:"fy5-1.html", stage:"selita", label:"Teoria", n:4, of:7}` → etusivun kortti sanoo *Olet tässä: FY5 · Luku 1 … vaihe 4/7 Teoria* ja
sen Jatka-linkin `href` on `fy5-1.html` → sivu avautuu kohtaan `scrollY = 0`, aktiivinen vaihe *1 Pohdinta*. Toimeksiannon havainto pitää paikkansa.

**Syy (luettu koodista).**
- `templates/jatka.js`: kaikki kolme polkua (etusivun `.tile-start`, moduulisivun rivin `.resume-go` ja `show()`) tekevät `href = tiedosto` ilman `#<vaihe-id>`-ankkuria. Tallennettu `viimeisin.stage` (vaiheen id) jää käyttämättä.
- `templates/lesson.js`: ainoa latauksen jälkeinen siirtyminen on `location.hash` (`openTo` avaa `<details>`, `toHash` tehtävät). Mitään "palauta viimeisin vaihe" -logiikkaa ei ole, eikä sellaista pidäkään olla: sivun avaaminen ei saa muuttua suoritukseksi, ja ankkuri riittää.
- Kun `viimeisin` ei vastaa lukua (muu luku tai ei kirjausta), teksti "vaihe n/of" on `tehdyt+1` (lukumäärä), ei vaiheen id. Esim. kolme tehtyä vaihetta → "vaihe 4/7" ilman nimeä ja ilman ankkuria. Ankkuri on johdettava vaiheiden järjestyksestä: kolmas tehty ei ole välttämättä kolme ensimmäistä.

**Mikä jo toimii (toistettu).**
- Ankkurilinkki `fy5-1.html#selita` osuu oikein kiinteän palkin alle (`scroll-margin-top: var(--sticky-top)`; vaiheen yläreuna 72 px, palkin alareuna 54 px/58 px) 1280 ja 390 px:llä. Ensimmäisessä mittauksessa (100 ms) 1280 px:llä vaiheen reuna oli 111 px, mutta 800 ms kohdalla 72 px: selain/`lesson.js` korjaa asettelun siirtymän jo nyt, joten MathJax- ja kuvasiirtymä ei näytä riippuvan Jatkasta. Tämä on todennettava kuitenkin hitaalla yhteydellä (kuvat) ja simulaatiollisilla luvuilla (FY7) ennen kuin "toimii asettelumuutosten jälkeen" kirjataan.
- Takaisin: Jatka → `fy5-1.html` → Takaisin palaa kurssisivulle (toistettu).
- Tyhjä selain ja rikkinäinen JSON (`{broken`): etusivu näyttää *FY1 · Luku 1 … Aloita*, ei virheitä.
- Moduulisivun rivi (`FY5.html`) näyttää "Luku 1 · Momentti … vaihe 4/7 Teoria", Tyhjennä toimii, tallennusavaimet ovat entiset.

**Toinen todennettu vika: vanhentunut tallennus.** `viimeisin.file = "fy99-9.html"` (luku, jota ei enää ole) → etusivu näyttää *Olet tässä: FY99 · Luku 9 … Jatka*, linkki vie 404-sivulle. `jatka.js` tarkistaa vain tiedostonimen muodon (`/^[\w.-]+\.html$/`), ei sitä, että luku on kurssilaattojen `data-chapters`-listassa. Korjaus on pieni: hylkää `viimeisin`, jos tiedosto ei ole listassa (etusivu) tai laatoissa (moduulisivu), ja ota seuraava vaihtoehto (nykyinen "seuraava keskeneräinen" -haara).

**Erottelu (toimeksiannon: viimeksi katsottu / aloitettu / tehty / tarkistettu / itsearvioitu).** Nykyinen malli erottaa jo: viimeisin = katsottu vaihe (`viimeisin`), `done` = vaihe, jonka vaaditut vastaukset on annettu tai joka on selattu läpi, `itsearvio:<luku>` = oma arvio. "Tarkistettu suoritus" (esim. automaattisesti tarkistettu tehtävä) ei ole tallennettu erikseen. **Ei muuteta**: toimeksianto sanoo säilyttää tallennusmalli; erottelu jää tekstien tasolle (jos opettaja haluaa muutoksen), ei uusia avaimia.

**Ehdotettu toteutus (82.1; parannus nykykomponenttiin, ei uutta ominaisuutta).**
1. `jatka.js`: `href = tiedosto + '#' + stage`, kun `viimeisin` on poimittu; muuten vaiheen id johdetaan luvun vaiheiden järjestyksestä (moduulisivulla ei tunneta vaihe-id:itä ilman tallennettua `done`-listaa: `done` sisältää id:t; ensimmäinen luvun vaiheista, joka ei ole `done`-listassa; vaiheiden järjestys on kiinteä ja sama kaikissa luvuissa: Pohdinta, Ennusta, Tutki, Teoria, Esimerkit, Tehtävät, Testaa ja arvioi, jolloin järjestys voidaan lukea sivun rakennuksessa luvun metatiedoksi `data-stages` ja välttää arvaus).
2. Vanhentunut tallennus: tarkistus `data-chapters`/laattoja vasten (yllä).
3. Latauksen jälkeinen uudelleenkohdistus vain kun sivu avattiin Jatkasta (esim. `?jatka=1` tai `sessionStorage`-lippu; ei muuteta opettajan jakamia linkkejä): kerran `load`-tapahtuman ja kuvien/simulaation `ResizeObserver`-asettelun jälkeen, ja heti kun käyttäjä vierittää, kohdistus lopetetaan.
4. Tekstit (esim. "Jatka teoriaan →", kaksirivinen "FY5 · Luku 1 · Momentti / Vaihe 4/7 · Teoria") ovat **uusia käyttöliittymätekstejä: ei toteuteta ilman B-hyväksyntää** (kohta Päätettävät). Ensimmäinen PR voi sisältää vain ankkurin ja vanhentuneen tallennuksen, jolloin kuluvat tekstit eivät muutu.
5. Testit: `test_jatka.py` laajennetaan: kaikki seitsemän vaihetta (viimeisin.stage ∈ vaiheet), etusivu ja moduulisivu, 390 ja 1280 px, vaiheen yläreuna palkin alapuolella, vanhentunut tallennus, takaisin; opettajan linkki `fy5-1.html#tehtavat-…` ei muutu tallennuksesta riippumatta.
**Riskit.** Jaettu tiedosto (`templates/`), joten yksin ja ensin. Ankkuri avaa `<details>`-laatikot (`openTo`), mikä on toivottua. Uudelleenkohdistus saa jäädä pois, jos ankkurin selain- ja `lesson.js`-korjaus riittää hitaalla yhteydellä (mittaus 82.1:n ensimmäinen kohta).

## PR 2 – FY9:n käyttöliittymä

**Päällekkäisyys.** Toimeksiannon PR 2 on lähes sellaisenaan jo työn alla: 77.0/78.1 (#1334/#1335: analyysi, mockup, B 372: P1–P4) ja 78.2 (#1336: toteutus). #1336 sisältää: Valmentajan välilehdet Harjoittele · Osaaminen · Lukusuunnitelma, yhden suosituksen (`nextOne`), tiiviin Osaamisen, lukusuunnitelman luonnin oletuksilla ja Muokkaa/poiston varmistuksen, `#coach-path`- ja `#coach-mini`-ankkurit, kurssisivun yhden pääpainikkeen ja linkkirivin, päivän harjoittelun yksi tehtävä kerrallaan. **Ei toteuteta uudelleen. Mitään 82-riviä ei avata näistä.** #1344 (76.5) kirjaa FY9:n väliarvion havainnot (A–G) ja toistaa ne; ne ovat korjausrivejä, ei näiden uusia ominaisuuksia.

**Toimeksiannon kohdat A–D #1336:ta vasten (luettu PR:n kuvauksesta ja `ANALYYSI.md`:stä; ei ajettu, koska #1336 ei ole `mainissa`).**
- A (etusivu): yksi pääpainike + linkkirivi (Valmentaja · YO-sekoitin · Minikokeet · Käsitetakomo). Toimeksiannon "Kertaa aihetta / Harjoittele tehtäviä / Tee minikoe" toissijaisina painikkeina eivät ole mukana: #1336 poistaa "Kertaa aihetta" -painikkeen, koska luettelo on heti alla (`#chapters` säilyy). **Päätettävä (opettajalle):** riittääkö linkkirivi vai halutaanko toimeksiannon kolme toissijaista.
- B (suositus): `nextOne` yhtenä suosituksena; suositus datasta; "Näyttöä vähän" jne. #1344 B: laskenta antaa saman solutuloksen 4/24 ja 23/24 (17/19 solua samoin), eli "ei väitteitä ilman näyttöä" ei täysin toteudu; 76.5-B käsittelee.
- C (matriisi): #1336 siirtää matriisin Osaaminen-välilehden suljetuksi lisänäkymäksi (ei heti näkyviin). Mobiilin vaihtoehtoinen esitystapa ja "selitä luvut ja symbolit" eivät ilmene #1336:n kuvauksesta. **Todennettava #1336:n kuvista, ennen kuin rivi avataan** (kuvat `docs/audits/2026-12-12-fy9-valmentaja-ux/kuvat/toteutus-osaaminen-390.png`). #1344 G: matriisin tyhjät `th` kapealla näytöllä on jo todettu virhe (76.5-G).
- D (lukusuunnitelma): **eroavuus.** Toimeksianto: oletuksena 14 päivää, 4 harjoituspäivää/vk, 20 min/päivä; #1336/mockup: "14 päivää · 5 pv/vk · 40 min". #1344 A: viiden päivän viikko lasketaan alkupäivästä (la, su, ma, ke, to). Oletusten muuttaminen on pieni muutos, mutta se on **opettajan päätös** (kesto ei saa olla väite optimaalisesta määrästä).
- `#coach-path` vie suoraan lukusuunnitelmaan "myös dynaamisen sisällön yhteydessä": #1336:n kuvaus lupaa; **testattava** `test_valmentaja_polku.py`:ssä (ankkurin avaus renderöinnin jälkeen).

**Ehdotettu (82.2, vasta kun #1336 on yhdistetty).** Arvioidaan `main`illa: (i) onko lukusuunnitelman oletuksen muutos 4 pv/vk · 20 min haluttu, (ii) matriisin mobiiliesitys ja luvun/symbolien selite, (iii) toimeksiannon kolme toissijaista painiketta vs. linkkirivi. Ei muuta; jokainen vain todennetuksi osoitettuna.

## PR 3 – Oppituntien visuaalinen hierarkia

**Tila: ei todennettu virheeksi.** Mittasin (390 px, `fy5-1.html`): otsakepalkki 55 px + murupolku 56 px + vaihepalkki 58 px = 169 px ennen `h1`:tä (1280 px: 55 + 56 + 54 = 165 px). Tämä on korkea, mutta sitä ei ole osoitettu opiskelijalle ongelmaksi; katselun perusteella vaihepalkki ("1/7 Pohdinta ⌄") ja kuuntelu ovat jo yhdellä rivillä ja murupolku erillään (kuvaa ei liitetty).
**Jo olemassa.** Seitsemän vaiheen polku kiinteänä palkkina, 7/7-merkit, aktiivinen vaihe (`aria-current="step"`), puhelimella yksi painike *n/7 Vaihe*; luvun valinta murupolussa (`details.ch-menu`); *Seuraava luku* -teksti ja nimi (`a.next`, `rel="next"`); Kuuntele palkissa (#51, #1115 tehty).
**Työn alla / jonossa.** 66.3a (oppituntisivun numerot ja ruoste), 66.3b (vaihepalkin ilme), 66.4d (laskuesimerkin vaiheiden nimet): kaikki avoimia, jaettuja ja Bento 3 -kokonaisuutta (opettajan kuvahyväksyntä). Toimeksiannon "Seuraava vaihe / Seuraava luku / Seuraava tehtävä" -erottelu: vaiheesta toiseen ei ole painiketta tarkoituksella (opettaja 2026-11-12, `lesson.js`-kommentti "No Seuraavaksi link between the stages").
**Älä palauta hylättyä.** "Seuraavaksi"-linkki vaiheiden välissä poistettiin 2026-11-12; moduulisivujen laattatyyli hylättiin 2026-12-08 (66.2).
**Ehdotus (82.3).** Ei toteutusrivejä ennen kuin 66.3a/b on yhdistetty. Auditointi tehdään sen jälkeen seitsemälle tyypilliselle oppitunnille (FY1-1, FY3, FY4, FY5-1, FY6, FY7, FY8) 390/1280 px kuvilla: onko murupolun (56 px) ja palkin yhdistäminen pienemmäksi mahdollista **parantamalla** nykyistä, ja riittääkö erottelu. Ennen–jälkeen-kuvat ja opettajan hyväksyntä.

## PR 4 – Itsearvioinnista harjoitteluun (pilotti FY1)

**Jo olemassa (luettu).** Oma itsearvio: oppitunnin lopussa tavoitteittain neljä nimettyä tasoa + "ei vielä harjoiteltu" (`omaarvio.js`, `inquiry.js`, `ruukkilabra:itsearvio:<luku>` `items["tavoite-k"].level`); kurssisivun *Oma itsearvio* -ruudukko (sormenjälki, `c8a`); rastiarviointi tehtäviin (50.1 tehty, 50.2–50.12 jonossa); FY9-valmentaja: soludata ja suositus. Rivi 25 (Yksilöllinen oppimispolku, pilotti FY1) on hyväksytty suunnan pohjaksi 2026-11-28 ja kattaa **lähtötason** (3 kysymystä aiempien lukujen pohjataidoista, kolme aloituskohtaa); se ei kata toimeksiannon *itsearvio → harjoittelusuositus*.
**Todennettu aukko (luettu).** Tavoitteet ovat järjestysnumeroituja (`tavoite-1`, `-2`, …; `build.py:166`, `omaarvio.js`). Tehtävillä (`exercises.json`: `id, level, text, answer, unit, tolerance`) ja esimerkeillä ei ole tunnistetta, joka kertoisi, mitä tavoitetta ne harjoittavat. Toimeksiannon sääntö "älä päättele yhteyksiä pelkän järjestysnumeron perusteella" tarkoittaa siis **uutta metatietoa** (esim. sivutiedosto `kertaus/tavoite-yhteydet.json`, kuten 73.2:n `aineisto.json` -malli: tunniste → lista, ei `exercises.json`iin, jotta katselmointien tiivisteet eivät vanhene). Sisältöä ei muuteta.
**Päällekkäisyys.** Rivi 25 (lähtötaso) ja 82.4 käyttävät samaa luvun alun ja lopun aluetta; 50.x muokkaa itsearviointikomponenttia (`selfassess.js`, `practice.py`). Siksi 82.4 ei saa alkaa ennen 50.2:ta eikä ennen riviä 25:n suunnitelmaa; **yhdistetään riviin 25** (opettaja päättää, ks. alla), ettei synny kahta rinnakkaista "polku"-komponenttia.
**Ehdotettu (82.4).** (a) suunnitelma `docs/audits/…` (vain md): tunnistemalli, sääntötaulukko (tavoite + taso `c/d/x` → enintään kolme suositusta: kertaa esimerkki / tee ydintehtävät / arvioi uudelleen), tekstit lueteltuna; mockup; **B-hyväksyntä**; (b) FY1-metatiedot (`tavoite-yhteydet`), 119+ kohdan tarkistus; (c) komponentti, `selfassess.js`/`inquiry.js`: suositus luvun lopussa tai kurssisivulla, olemassa olevien laattojen tyyliä; (d) FY2–FY8 pilotin jälkeen. Periaatteet toimeksiannosta: katsottu teoria ≠ osaaminen; tekemätön tehtävä ≠ väärä vastaus; ei arvosanaennustetta; erota oma arvio ja tehtävänäyttö; ei verkkoa.
**Riskit.** Tehtävien ja tavoitteiden yhteyksien käsin tekeminen on sisältötyötä (kolme katselmointia vaatii tarkistuksen, vaikka tiedosto ei ole osa tehtävää); tekstit uusia; suosituksen "yksi ensisijainen" voi olla väärä pienellä datalla, joten vähintään yksi arvioitu tavoite ja yksi tehty tehtävä vaaditaan.

## PR 5 – Etusivun skaalautuvuus

**Nykytila (toistettu).** Etusivu: kahdeksan kansallisen FY1–FY8-laatan ruudukko (1280 px:llä 4 × 2, korkeus 1513 px, ensimmäisellä ruudulla kahdeksan laattaa ja Jatka/Aloita-kortti) ja sen alla `Kiviruukin lukio` -tunnisteen (`h3.mod-school`) alle yhdeksän paikallista laattaa: FY9, FY10, FY14, TSC, LUMA-tutor, Kilparobotiikka, Ahjo 1, Ahjo 2, Dronelabra (`local-courses.json`). 390 px: 17 laattaa pinossa, 3 337 px. Vaakavieritystä ei ole.
**Ryhmittely vs. todellinen asema (`local-courses.json`).** Kaikki yhdeksän ovat `school: Kiviruukin lukio` (TSC englanniksi: *Kiviruukki upper secondary school*); tila: FY9 building, FY10 planning, FY14 ready, TSC planning, LUMA-tutor ready, Kilparobotiikka building, Ahjo 1/2 planning, Dronelabra planning. Mikään kenttä ei kerro "syventävä opinto", "tiede ja teknologia" tai "projekti"; ehdotettu neljä ryhmää on siis **uusi luokittelu**, jonka opettaja päättää (esim. onko FY14 *Road to Fusion* syventävä vai projekti; onko LUMA-tutor projekti vai opinto).
**Ongelma ei ole todennettu:** korkeus on nykyisellä sisällöllä kohtuullinen, nimet näkyvät kokonaan, FY1–FY8 on ensimmäisellä ruudulla. Ryhmittely lisäisi otsikoita ja korkeutta; toimeksianto kieltää korkeuden kasvun. Skaalautuvuus tulee kyseeseen vasta, kun jaksoja on selvästi enemmän.
**Ehdotettu (82.5, vain jos opettaja haluaa).** Pieni muutos: `local-courses.json`:iin valinnainen `group`-kenttä ja `build.py` luo ryhmäotsikot vain, kun ryhmiä on useampi kuin yksi; Kiviruukin tunniste säilyy; uusi jakso ilman `group`-kenttää menee viimeiseen ryhmään. Otsikot ovat uusia tekstejä (B). Tehtävä pysyy `home.py`/`test_home.py`:n sisällä.

## PR 6 – Automaattinen testaus

**Jo olemassa (luettu).** CI: kahdeksan leveyttä `check_layout.py` (360, 390, 640, 768, 1024, 1280, 1440, 1920), `check_a11y.py` (staattinen: nimet, id:t, kielet, kuvat), `test_stagebar.py` (kiinteä palkki), `test_jatka.py` (etusivu/moduulisivu, tallennukset), `test_home.py`, `test_share.py`, `test_palautus.py` (työn vienti/tuonti), `test_sim_text.py` (1366×650), `test_koetila.py`, `test_valmentaja_*.py`; fi/en/fi-easy samoilla ajoilla.
**Aukot (todennettu luettuna).** (1) Asettelutestissä ei ole 320 px:ää eikä 1366 px:ää (1366 vain simulaatiotekstit); (2) ei kontrasti- eikä kohdistustestiä selaimessa (`check_a11y.py` on staattinen, sen kommentti: "keyboard and screen-reader behaviour stays a browser test"); kosketusalueiden (24/44 px) mittaus ei ole; (3) ei reittitestejä A–H toimeksiannon tavoin; Jatka-reitti B testataan tilatasolla, ei "avautuu oikeaan vaiheeseen" (aukko, jonka 82.1 sulkee); (4) kuvakaappaukset ennen–jälkeen tulevat PR-kohtaisesti.
**Ehdotettu (82.6).** Pienet jaetut PR:t kunkin toteutuksen mukana, ei yksi iso: (a) 82.1:n mukana reitit B ja G (opettajan linkki) ja ankkuri palkin alle; (b) 320 px ja 1366 px lisätään `check_layout.py`:n CI-leveyksiin vain, jos ajoaika kasvaa kohtuullisesti (mitataan; matriisi on jo 8 leveyttä × 3 kieltä); (c) `axe-core` ei lisää riippuvuuksia ilman päätöstä: vaihtoehto on pieni oma Playwright-tarkistus (kontrasti `getComputedStyle`-laskulla, kosketusalue ≥ 24 × 24 CSS px = WCAG 2.2 SC 2.5.8, ankkurin kohdistus SC 2.4.11 *Focus Not Obscured*); (d) reitit A, C, E, H (H = #1341:n jälkeen), F (#1336:n jälkeen), D (82.4:n jälkeen). Ei WCAG-väitettä ennen kuin tarkistus on ajettu.
**Riskit.** CI-aika (QUALITY: selaintarkistukset on rajattu `ci_scope.py`:llä); paikallinen Chromium eroaa CI-kuvasta (`QUALITY.md` aukko 2: kaavojen leveydet), joten raja-arvoja ei mitata paikallisesti.

## Rivit työjonoon (yksi md-PR, kohta 82)

- 82.0 Varattu: `claude/82-0-kayttavyyskierros-auditointi` (tämä).
- 82.1 Jatka-ankkuri ja vanhentunut tallennus (PR 1; jaettu, yksin, ensin). `templates/jatka.js`, tarvittaessa `lesson.js`, `test_jatka.py`; ei uusia tekstejä.
- 82.2 FY9:n jäännöskohdat (PR 2; vasta kun #1336 yhdistetty; `valmentaja.js`, `lang/` vain B:n jälkeen).
- 82.3 Oppituntinavigoinnin auditointi 66.3a/b:n jälkeen (PR 3; vain md + kuvat, toteutus vasta päätöksen jälkeen).
- 82.4 Itsearviointi → harjoittelu (PR 4; suunnitelma + B ensin; yhdistetään riviin 25 jos opettaja niin päättää).
- 82.5 Etusivun ryhmittely (PR 5; vasta opettajan päätöksen jälkeen).
- 82.6 Testien laajennus (PR 6; kulkee 82.1–82.5:n mukana, ei omaa isoa PR:ää).

Rivit eivät ole päällekkäisiä: 82.2 ei kata #1336:ta, 82.4 ei kata 50.x:ää eikä rivin 25 lähtötasoa, 82.6 ei kata #1341:n vientiä.

## Päätökset (opettaja 2026-12-12: "suositusten mukaan"; koordinaattorin ilmoituksen mukaan kirjattu B 380:ksi PR #1346:ssa; voimassa vasta kun B 380 on `hyvaksynnat.md`:ssä `mainilla`)

Kohdat 1–7 alla on päätetty suosituksen mukaan: (1) ankkuri ensin, ei tekstimuutosta; (2) lukusuunnitelman oletus 4 pv/vk · 20 min; (3) linkkirivi; (4) PR 3 odottaa 66.3a/b; (5) yhdistetään riviin 25 + `tavoite-yhteydet.json`, ei ennen 50.2:ta; (6) etusivun ryhmittelyä ei nyt (82.5 ei käynnisty); (7) 320/1366 px, kontrasti ja kosketusalue CI:hin.

1. **Jatka-tekstit** (PR 1): "Jatka opiskelua / FY5 · Luku 1 · Momentti / Vaihe 4/7 · Teoria / [Jatka teoriaan →]" uutena tekstinä? *Suositus: ankkuri ensin ilman tekstimuutosta; kaksirivinen teksti erikseen kuvilla.*
2. **FY9:n lukusuunnitelman oletus:** toimeksiannon 14 pv · 4 pv/vk · 20 min vai #1336:n 14 pv · 5 pv/vk · 40 min? *Suositus: 4 pv/vk · 20 min (kevyempi; muokattavissa), jos #1344:n 5 pv/vk -laskuvirhe korjataan samalla.*
3. **FY9-kurssisivun toissijaiset:** linkkirivi (#1336) vai kolme painiketta (Kertaa aihetta, Harjoittele tehtäviä, Tee minikoe)? *Suositus: linkkirivi, koska "Kertaa aihetta" toistaa alla olevan luettelon.*
4. **Oppituntinavigointi:** odotetaanko 66.3a/b ensin? *Suositus: kyllä.*
5. **Itsearviointi → harjoittelu:** yhdistetäänkö rivin 25 (lähtötaso) kanssa yhdeksi komponentiksi, ja hyväksytäänkö uusi tunnistetiedosto (`tavoite-yhteydet.json`, vain metatietoa)? *Suositus: kyllä molempiin; ei ennen 50.2:ta.*
6. **Etusivun ryhmittely:** tehdäänkö nyt vai vasta kun jaksoja on enemmän? Mitkä jaksot ovat "syventäviä / tiede ja teknologia / projektit"? *Suositus: ei nyt; sivu mahtuu, ja luokittelu on päätettävä ensin (FY14, LUMA-tutor).*
7. **Testit:** hyväksytäänkö 320 ja 1366 px CI:hin ja oma kontrasti-/kosketusaluetarkistus ilman uutta riippuvuutta? *Suositus: kyllä, mitattuna ajoajalla.*

## 17-vuotiaan kysymys: "Pääseekö opiskelija tämän muutoksen ansiosta helpommin opiskelemaan fysiikkaa?"

- 82.1: **kyllä, selvästi** (Jatka vie sinne, minne se lupaa; nyt luvun alkuun, ja vanhentuneella tallennuksella 404-sivulle).
- 82.2–82.6: vastaus on epäselvä ennen päätöksiä, joten kukaan ei aloita niitä ennen kuin edellä lueteltu päätös on tehty.
