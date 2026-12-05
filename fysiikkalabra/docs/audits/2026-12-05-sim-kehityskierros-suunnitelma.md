# Simulaatioiden kehityskierros FY1–FY8: suunnitelma

2026-12-05. Pelkkä suunnitelma: mitään ei ole toteutettu, yhtään tekstiä ei ole lisätty sivustoon eikä työjonoa muutettu.
Päätökset: opettaja 2026-12-05, B 280 (luku 6).
Lähde: opettajan toimeksianto `2026-12-05-simulaatioiden-kehityskierros-toimeksianto.md`. Liite:
`2026-12-05-sim-kehityskierros-inventaario.md` (jokainen ehdotus luokiteltuna, P0-virheet, uudet tekstit).
Jatkaa, ei toista: `2026-11-14-simulaatioiden-kayttoliittyma.md` (työjono 10), `2026-12-05-sim-auditointi-toteutus-suunnitelma.md`
(PR #1126, B 278, työjono 53.1–53.8) ja `2026-12-05-mittausdatan-vienti-suunnitelma.md` (B 245–277).
Tarkistus: staattinen koodikatselmointi (86 `sim.js`, `inquiry.json`, `lang/fi.json`, testit), haara = `main` 4166deac.
Selaimessa ei ole ajettu mitään eikä opiskelijoilla testattu mitään; "epävarma"-löydökset vaativat ajon.

## 1. Inventaarion tulos

207 ehdotusriviä (liite, luku 4): **ALREADY 39 · HIGH 27 · MEDIUM 67 · LOW 61 · NOT-REC 13**, lisäksi **11 P0-virhettä**.

**Toimeksiannon oletus ja koodi eroavat näissä P1-kohdissa** (tarkistettu koodista, rivit liitteessä):

| P1 | Toimeksianto olettaa | Koodissa on | Jäljelle jäävä työ |
|---|---|---|---|
| 1 fy5-12 | havaintopiste, matkaero, suhde, summa ja solmuviivat puuttuvat | kaikki on jo: P liikkuu liu'ulla suoralla y = 8 cm; s₁, s₂, Δs, Δs/λ, A_P, y₁/y₂/summa ajan funktiona, solmuviivat | vain vapaa 2D-piste (raahaus + näppäimet) ja vaihe-ero |
| 2 fy7-5 | jännite lasketaan vuon muutosnopeudesta, kohina ongelma | jännite on analyyttinen paloittain vakio; ajo vain vakionopeudella, ei raahausta | uusi tila "liikuta itse"; kohina syntyy vasta siinä |
| 3 fy6-2 | yleismittari, alueet ja väärät kytkennät puuttuvat | yleismittari, neljä aluetta, sisäresistanssit, jännitemittari sarjassa, virtamittari rinnan, sulake ja OL on mallinnettu | vain johtojen raahaus, napaisuus ja "ei kytketty" |
| 4 fy8-1 | FY14:n toteutus siirrettävissä | FY14:ssä on jarrutusjännite ja virtamittari mutta ei E_k,max(f)-kuvaajaa; koodi ei ole jaettua, avain `I` tarkoittaa eri asiaa (FY8: intensiteetti, FY14: virta); Na:n irrotustyö eri (BUG 4) | malli kopioidaan (6 riviä + piiri), uusi asettelu; kuvaaja analyysikomponentista |
| 5 fy3-8 | mikromalli puutteellinen | pitää: hilan väli asetetaan suoraan kaavasta, amplitudi erikseen; potentiaalia ei ole (malli sanoo "näyttää että, ei miksi") | uusi laskettu kahden hiukkasen malli |
| 6 fy3-3 | "pelkkä keskinopeus" | pitää ja enemmän: kaikilla 80 hiukkasella on täsmälleen sama vauhti; fy3-10 arpoo jo Maxwell-jakauman | jakauma + histogrammi fy3-3:een |
| 7 fy7-13 | intensiteetti puuttuu | pitää: vain maksimien paikat, kirkkaus on havainnollistus | uusi tila (rakojen määrä ja leveys, I(x)) |
| 8 fy4-5 | kuvio valmiina | pitää: piirtyy automaattisesti, mitään ei raahata | rakennustila ja tarkistus |
| 9 fy7-8 | muuntajasimulaatio on | simulaatio on siirtolinjan häviömalli; muuntaja on kuvake | uusi malli samaan simulaatioon |
| 10 fy1-4 | sovitus puutteellinen | käsin asetettava suora, laskettu paras suora, poikkeamat janoina; ei origosovitusta, jäännöskuvaajaa eikä omaa aineistoa | analyysikomponentin pilotti (luku 2) |

**Tärkein yleishavainto:** 11 HIGH-ehdotusta ja noin 10 MEDIUM-ehdotusta ("a(F) ja a(1/m)", "jousivakio kulmakertoimesta",
"R kuvaajasta", "sin-kuvaaja", "Malus-kuvaaja", "Planckin vakio", "logaritminen kuvaaja", "F(1/r²)", "ekstrapolointi") ovat
sama asia: kokeen taulukosta piirretty kuvaaja ja suora. Ne toteutuvat **yhdellä jaetulla komponentilla ilman yhtään
`sim.js`-muutosta**, eikä yksikään katselmointi vanhene. Siksi analyysikomponentti tehdään aikaisin (opettajan ohje: arkkitehtuuri
ennen sitä tarvitsevia muutoksia), vaikka se on P1-listan kohta 10.

**P0-virheet** (liite, taulukko 1): varmat (1) fy7-1:n kompassin raahaus ohittaa kokeen lukitun muuttujan, (2) neljän simulaation
painikkeet eivät toimi näppäimistöllä (fy2-2, fy3-2, fy3-6, fy3-14), (8) fy4-5 katkaisee nopeuden hiljaa; todennäköiset (3) fy5-10:n
amplitudilukema riippuu ruutunopeudesta, (4) Na:n irrotustyö eri FY8:ssa ja FY14:ssä, (9) fy1-2 estää sivun vierityksen rullalla;
epävarmat (5–7, 10, 11) vaativat ajon tai tiedetarkastajan.

## 2. Yhteinen analyysikomponentti

**Nykytila.** Kokeen rivit ovat `templates/inquiry.js` osassa 3 muuttujassa `rows` (raakaluvut; `localStorage`
`ruukkilabra:<sivu>:koe<n>`). Vienti: *Kopioi taulukko* (TSV) ja tulossa CSV-lataus GA Prolle (52, B 245–277), joka lukee samaa
`rows`-taulukkoa. Omia sovituksia on kolmessa simulaatiossa (fy1-4, fy4-4, fy6-8). B 249 (12): "selaimessa toimivaa
analyysityökalua ei vielä"; toimeksianto pyytää sitä nyt (päätös 1: B 280 korvaa tämän).

**Vaihtoehdot**

| | Ratkaisu | Hyvää | Huonoa |
|---|---|---|---|
| a | **Yksi moduuli `templates/analyysi.js`, kaksi sisäänkäyntiä:** (1) kuvakepainike jokaisen kokeen taulukon rivillä avaa kuvaajan taulukon alle; (2) uusi aktiviteettityyppi `analyse` valmiille tai omalle aineistolle | ei `sim.js`-muutoksia; kohta (1) ei vanhenna yhtään katselmointia; sama koodi FY9:n aineistotehtäville; ladataan vasta avattaessa | jaettu muutos (yksin, Fable); uusia tekstejä (liite B, T1–T9) |
| b | Erillinen työkalusivu, johon taulukko viedään | yksinkertainen upotus | opiskelija poistuu luvusta; kaksi paikkaa samalle asialle; ei ratkaise fy1-4:ää |
| c | Kuvaaja jokaiseen simulaatioon erikseen | – | toimeksianto kieltää; 20+ `sim.js`-muutosta ja katselmoinnit |
| d | Vain GA Pro (nykyinen päätös) | ei koodia | puhelimella ei toimi (vientisuunnitelma 3, rivi 4); ei harjoittele linearisointia luvun sisällä |

**Suositus: a**, GA Pro säilyy pääohjelmana oikeille mittauksille ja laajemmalle analyysille.

**Arkkitehtuuri (a)**
- `window.flAnalyysi.mount(el, {columns: [{key, label, unit}], rows, lang})`: puhdas funktio aineistosta kuvaajaksi; ei tunne
  simulaatiota, sovitinta eikä `simState`a. `inquiry.js` antaa sille kokeen `rows`-taulukon ja kutsuu `update()` jokaisen kirjauksen
  jälkeen. Sanasarakkeet (`values`) eivät ole akselivaihtoehtoja; koe, jossa on alle kaksi lukusaraketta, ei saa painiketta.
- Vaihe 1: akselien valinta sarakkeista, pisteet, muunnokset x, x², 1/x, 1/x², ln x kummallekin akselille (yksikkö muuntuu mukana),
  sovitus *ei mitään* (oletus: teoriaa ei paljasteta, teema F) / suora / suora origon kautta, k ja b yksiköineen ja suoran yhtälö,
  jäännöskuvaaja. Vaihe 2 (K3): kuvaajan kopiointi kuvana, oma aineisto. Vaihe 3 (päätös 5): epävarmuudet.
- Piirto: SVG sivun kuvapaletilla; pisteet, sovitus ja jäännökset eroavat muodolla ja viivatyylillä, ei vain värillä. Akselien
  nimiöt KaTeXilla kuten muuallakin. **Kopiointi kuvana:** kuvaaja piirretään erikseen `<canvas>`ille tavallisella tekstillä (kursiivi
  suure, pysty yksikkö), koska `foreignObject` likaa canvasin eikä kuvaa silloin voi lukea; `navigator.clipboard.write` (PNG), ja
  jos selain ei tue, sama PNG latautuu tiedostona. Aineiston kopiointi on jo olemassa (*Kopioi taulukko*).
- **Oma aineisto** (vain `analyse`-aktiviteetissa): liitä-kenttä (TSV, puolipiste tai pilkku; desimaalipilkku tai -piste; otsikkorivi
  `nimi (yksikkö)` = B 275:n muoto, joten sivun oma CSV kelpaa takaisin), enintään 200 riviä × 6 saraketta. **Tietosuoja:** jäsennys
  selaimessa, ei verkkopyyntöä, ei seurantaa, ei tallennusta (`localStorage`en ei kirjoiteta; lataus tyhjentää), ei mukana
  palautustiedostossa (`palautus_tasks.py`), koko työn tiedostossa (`kaikki.js`) eikä valmentajan lokissa. Tiedostonvalitsin myöhemmin.
- Ei vaikuta: `selfassess.js`, itsearviointi rastein (50), YO-hakemisto (47), `predict`/`hide` (53.1; sama `inquiry.js` osa 3, siksi K2 vasta 53.1:n jälkeen).
- Vienti (52): kuvaaja näyttää **taulukon luvut**; sisäänrakennettu hajonta on vain vientitiedostossa (B 255) (päätös 3).
- Testit: `scripts/test_analyysi.py` (sovitukset vertailulaskentaa vastaan, muunnosten määrittelyalueet: 1/x ja ln x hylkäävät
  x ≤ 0 ilmoituksetta piirtämättä pistettä, 2 pisteen ja pystysuoran aineiston rajatapaukset, näppäimistö, 360–1920 px, ei
  vaakavieritystä, kopiointi), oma CI-työ `ci_parallel.py`:n tapaan; `docs/inquiry.md` ja `QUALITY.md` saavat rivinsä.

**FY1.4 pilottina.** fy1-4:n simulaatio (suoran asettaminen käsin ja poikkeamien näkeminen) säilyy sellaisenaan: se opettaa, mitä
sovitus tarkoittaa. Luku saa `analyse`-aktiviteetin, jossa ovat samat kolme esimerkkiaineistoa ja *Oma aineisto*: jäännöskuvaaja,
vapaa ja origon kautta kulkeva sovitus sekä kahvin jäähtymisaineiston linearisointi (ln) tulevat komponentista. `inquiry.json`
muuttuu (kolme kieltä, täydet katselmoinnit). Toinen pilotti ilman sisältömuutosta: fy3-4 (viennin pilotti, p = p₀ + ρgh).

## 3. Muut jaetut osat ja P1-ratkaisut

**3.1 Jaettu raahausapu (teema A).** `sim-embed.js`: `flSimDrag(canvas, {hit, toParams, params})`. Osoitintapahtumat (hiiri ja
kosketus, `touch-action` vain tartuttaessa kuten fy7-1), nuolinäppäimet kohdistetulle kahvalle (askel = liu'un askel), kirjoittaa
aina sovittimen liukuun ja laukaisee `input`in (liuku on totuus: toistettavuus, saavutettavuus, kokeet ja testit ennallaan) ja
**ohittaa lukitun parametrin** (korjaa BUG 1). Kahvan osuma-alue vähintään 40 px. Käyttöön vain alla nimetyissä luvuissa.

**3.2 P1-luvut** (jokainen: `sim.js` = luokka `simulation`, täydet tiede- ja pedagogiikkakatselmoinnit kolmella kielellä, kuva
opettajan hyväksyttäväksi; nykyiset kokeet ja `simState`-avaimet säilyvät, ellei toisin lue)

| Luku | Ratkaisu | Työ | Riski |
|---|---|---|---|
| fy5-12 | uusi parametri `y` (liuku 2–10 cm, oletus 8) + P:n raahaus (3.1); vaihe-ero Δφ (0…1 jaksoa, askel ⅛); solmuviivat seuraavat vaihe-eroa; kokeisiin `y` vakioksi | 1 pv | k |
| fy7-5 | valinta *ajo / liikuta itse*; käsin liikutettaessa Φ lasketaan paikasta analyyttisesti ja e = −N·B·l·v, missä v on osoittimen nopeus 0,15 s:n alipäästösuodatuksella (ei erotusta vuosta: ei kohinaa); kuvaajat vierivät; käsitilan arvoja ei kirjata taulukkoon (ei toistettavia) | 1,5 pv | k |
| fy6-2 | punainen ja musta mittapää raahataan piirin solmuihin (napsahtaa); tunnistettu kytkentä päivittää nykyisen `kytkenta`-valinnan, muu = "ei kytketty"; väärin päin = negatiivinen lukema; valinta säilyy rinnalla | 2 pv | s (pienet kohteet 360 px:llä) |
| fy8-1 | jarrutusjännite U, virtamittari ja U_s FY14:n mallista (tasainen energiajakauma, kerrotaan mallissa); virralle uusi avain; irrotustyöt MAFY:sta (BUG 4); uusi koe λ → f, U_s; h kulmakertoimesta analyysikomponentilla | 2 pv | k (kapea asettelu) |
| fy3-3 | vauhdit 2D-Maxwell-jakaumasta (fy3-10:n tapa), histogrammi ja keskivauhdin merkki; paineen mittaus ennallaan; "2D vs. 3D" vain *Mallin oletuksiin* | 1 pv | k (testit, paineen heilunta) |
| fy3-8 | hilan tilalle tai rinnalle kahden hiukkasen sidos: epäsymmetrinen E_p(r), energiataso lämpötilasta, kääntöpisteet ja ajallinen keskietäisyys lasketaan numeerisesti; kvalitatiivinen, ei kaavaa; (T, Δl)-kuvaaja ennallaan | 2 pv | k (laajuus: päätös 6) |
| fy7-13 | valinta *hila / kaksi rakoa / yksi rako*, raon leveys b; I(x) = monirakointerferenssi × yhden raon verhokäyrä varjostimen viereen; hilatila ja kolme koetta ennallaan | 2 pv | k (mittakaava vaihtuu tilan mukana) |
| fy4-5 | valinta *valmis kuvio / rakenna itse*: voimat paletista (myös harhavoima), suunta ja pituus kahvoista (3.1, 15°:n askel); *Tarkista* vertaa malliin (voimat, suunnat ±10°, suuruusjärjestys) ja antaa palautteen jaetuilla `fbd_*`-kriteereillä | 3 pv | s |
| fy7-8 | valinta *muuntaja / siirtolinja*: ideaalimuuntaja (N₁, N₂, U₁, kuorma R → U₂, I₂, I₁, P), sydän ja vuo havainnollistuksena (kerrotaan); siirtolinja ennallaan | 2 pv | k |

**3.3 Ei tehdä (NOT-REC, 13 riviä):** yleinen perus-/tutkimustilakytkin (opettaja 14.11: ei uutta yleiskomponenttia; tutkimustila =
valinnaiset kokeet ja analyysilaatikko), vapaa piirieditori (fy6-4, fy6-5), muokattava rata (fy4-8), piirtotyökalu (fy4-12),
3D-näkymät (fy7-2, fy8-5, fy3-3), taivutettu kuitu, uudet simulaatiot fy2-6, fy2-7, fy3-16 ja fy6-15. Perustelut liitteessä.

## 4. PR-jako

Jaetut yksin ja ensin (root `CLAUDE.md` sääntö 3), kurssit rinnakkain, yhden kurssin työt peräkkäin, enintään viisi tekijää (B 196).
53.1–53.8 (B 278) on jo päätetty ja kulkee ensin; tämä suunnitelma lisää siihen vain P0-korjaukset.

| # | Sisältö | Tiedostot | Malli | Työ | Edellyttää |
|---|---|---|---|---|---|
| K0 | **P0-korjaukset 53-kurssi-PR:ien mukana** (samat katselmoinnit): FY7 → 53.5 (BUG 1 välikorjaus, 5, 6); FY5 → 53.4 (3, 10); FY2, FY1, FY3 → 53.7 (2, 7, 9, 11); FY4 oma pieni PR (8); BUG 4 → K7 | `sim.js`, testit | Sonnet | + ¼ pv / PR | 53.1 |
| K1 | **Jaettu, yksin:** raahausapu `flSimDrag`, testi (lukitus, näppäimet, kosketus); pilotti fy7-1 | `sim-embed.js`, `test_sims.py`, fy7-1 | Fable | 1 pv | 53.1, 53.2, 53.5 |
| K2 | **Jaettu, yksin:** analyysimoduuli vaihe 1, painike kokeen riville, tekstit T1–T6, testit, dokumentit; näkyviin aluksi vain pilottisivuilla fy3-4 ja fy1-4 (luettelo `build.py`:ssä) | `templates/analyysi.js`, `inquiry.js`, `inquiry.py`, `site.css`, `lang/`, testit, CI | Fable | 2 pv | 53.1; 52 PR 1 |
| K3 | **Jaettu, yksin:** `analyse`-aktiviteetti, oma aineisto, kuvaajan kopiointi (T7–T9); pilotti fy1-4 (kolme kieltä) | kuten K2 + FY1/fy1-4 | Fable | 1,5 pv | K2 |
| K4 | FY5: fy5-12 | FY5 | Sonnet | 1 pv | K1, 53.4 |
| K5 | FY6: fy6-2 | FY6 | Sonnet | 2 pv | K1, 53.3 |
| K6 | FY4: fy4-5 | FY4 | Sonnet | 3 pv | K1, K0 (FY4) |
| K7 | FY8: fy8-1 | FY8 | Sonnet | 2 pv | 53.6 |
| K8 | FY3: fy3-3, sitten K9 fy3-8 (kaksi PR:ää peräkkäin) | FY3 | Sonnet | 1 + 2 pv | 53.7 (FY3) |
| K10 | FY7: fy7-13, sitten K11 fy7-8, sitten K12 fy7-5 (peräkkäin) | FY7 | Sonnet | 2 + 2 + 1,5 pv | 53.5; K12: K1 |
| K13 | **Jaettu, yksin:** analyysi näkyviin kaikissa kokeissa (luettelo pois), kun opettaja on katsonut pilotit | `build.py` | Sonnet | ¼ pv | K3 + opettaja |
| K14 | Kurssikohtaiset `measure`-lisäykset analyysia varten (fy7-10 `sin1`/`sin2`, fy8-6 `Uk`, fy6-14, fy5-5 …): vain `inquiry.json` | kurssi kerrallaan | Sonnet | ¼ pv / kurssi | K13 |

Kurssi-PR:t, jotka eivät tarvitse K1:tä (K7, K8, K10, K11), voivat alkaa heti 53-kurssi-PR:n jälkeen jaettujen rinnalla.
**Arvio:** 53.1–53.8 + K0 noin 3 työpäivää (ennallaan); jaettu ketju K1 → K2 → K3 noin 4,5 työpäivää; kurssityöt rinnakkain, pisin
ketju FY7 (5,5 pv). Yhteensä noin **8–10 työpäivää** ilman hyväksyntöjen odotusta, tekijätyötä noin 22 päivää. Mallit: K1–K3 Fable
(B 271), muut Sonnet, katselmoijat `lesson.md`:n reitityksen mukaan. P2 (MEDIUM, 67 riviä) ja P3: ei työtä ennen kuin P1 on ollut
opiskelijoilla (sama linja kuin B 278 kohta 4); poikkeus K14, joka on lähes ilmainen.

**Yhteys työjonoon.** 53 (53.1–53.8): edeltää tätä; K0 liitetään sen PR:iin. 10 (käyttöliittymä): teema D jatkuu sen "kurssi
kerrallaan" -päätöksellä, ei uutta hanketta. 52 (mittausdatan vienti): K2 lukee samaa `rows`-taulukkoa ja tulee sen PR 1:n
jälkeen. 50 (itsearviointi rastein) ja 51 (sticky-palkki, suuruusluokkatehtävät): ei yhteisiä osia paitsi tiedostot `inquiry.js`
ja `site.css`; jaetut PR:t eivät saa olla auki yhtä aikaa. K0–K14 kirjataan omaksi kohdakseen 58 (58.0–58.14; liite C).

## 5. Riskit

1. **Katselmointikuorma.** Yhdeksän P1-lukua × kolme kieltä × täydet katselmoinnit; kolmen kierroksen raja on ehdoton. Torjunta: yksi luku per PR, kuva opettajalle ennen katselmointeja.
2. **Kosketusraahaus puhelimella** (fy6-2, fy4-5): pienet kohteet, vieritys ja raahaus kilpailevat. Torjunta: liuku tai valinta säilyy aina rinnalla; 53.2:n mittari M1–M3 ajetaan näille; fy6-2 ja fy4-5 tehdään vasta, kun K1 on todettu toimivaksi fy7-1:ssä ja fy5-12:ssa.
3. **Kuvan korkeus kasvaa** (fy8-1:n piiri, fy7-13:n I(x), fy3-3:n histogrammi) ja rikkoo 45 %:n tarttumisrajan. Torjunta: toissijainen paneeli puhelimella 53.2:n vaihtopainikkeen taakse.
4. **Analyysikuvaaja näyttää mallin lukemat täydellisinä** (suora osuu jokaiseen pisteeseen): voi antaa väärän kuvan mittaamisesta. Torjunta: otsikko "Simulaation lukemat" säilyy; hajonnallinen aineisto GA Prossa (B 255) ja oikeat aineistot `analyse`-aktiviteetissa.
5. **Jaettujen PR:ien ruuhka:** 53.1, 53.2, 52 PR 1, 50, K1–K3 muuttavat samoja tiedostoja (`inquiry.js`, `sim-embed.js`, `site.css`, `lang/`). Torjunta: yksi kerrallaan, tämä järjestys.
6. **Laajuus:** fy3-8:n potentiaali ja fy7-13:n verhokäyrä ylittävät LOPS:n kaavat. Torjunta: vain kvalitatiivisina, ei uusia kaavoja teoriaan; tiedetarkastaja ja opettaja (päätös 6).
7. **Epävarmat P0-löydökset** (5–7, 10, 11) voivat osoittautua aiheettomiksi; tekijä toistaa ne selaimessa ennen korjausta ja kirjaa tuloksen PR:ään.

## 6. Päätökset (opettaja 2026-12-05, B 280)

Opettaja vastasi koordinaattorin chatissa 5.12.2026 alla oleviin kohtiin 1–13 "ok kaikki" (koordinaattorin välittämä): jokaisessa
kohdassa pätee **vaihtoehto a**. Kirjaus B 280 tulee koordinaattorilta `docs/hyvaksynnat.md`:hen, ja toteutus alkaa vasta, kun se
on `main`issa (root `CLAUDE.md` sääntö 5). **Tekstit T1–T19 (liite B) eivät ole hyväksyttyjä:** kunkin PR:n lopulliset tekstit
tuodaan hyväksyttäviksi PR kerrallaan ennen sivustoon lisäämistä. Työjonolohko on liitteen lopussa (liite C).

1. **Analyysi selaimessa nyt?** a) Kyllä, vaiheittain: K2 näkyy ensin vain pilottisivuilla, GA Pro pysyy pääohjelmana (korvaa B 249 (12):n "ei vielä"). b) Odotetaan viennin (52) kokemuksia.
2. **Komponentin muoto:** a) yksi moduuli, painike kokeen taulukolla + `analyse`-aktiviteetti. b) erillinen työkalusivu. c) simulaatiokohtaiset kuvaajat.
3. **Kuvaajan luvut:** a) taulukon luvut sellaisinaan; hajonta vain vientitiedostossa (B 255). b) sama hajonta kuvaajaan.
4. **Oma aineisto:** a) liitä-kenttä, ei tallenneta mihinkään, ei palautustiedostoon. b) tallennetaan selaimeen kuten kokeiden taulukot.
5. **Epävarmuudet (vaihe 3):** a) myöhemmin; opiskelija antaa ± sarakkeelle, virhepalkit ja käsin asetettavat jyrkin ja loivin suora (YO-kokeen tapa). b) kulmakertoimen keskivirhe laskettuna. c) ei lainkaan (GA Pro).
6. **fy3-8:n mikromalli:** a) laskettu epäsymmetrinen potentiaali kvalitatiivisena. b) nykyinen kuva säilyy ja vain näkyvä rajaus lisätään (kevyt, ¼ pv).
7. **Perus- ja tutkimustila:** a) ei yleistä kytkintä; tilavalinta vain neljässä P1-simulaatiossa, joissa malli vaihtuu. b) yleinen kytkin.
8. **fy4-5:n voimakuvion rakentaminen:** a) pilotti vain fy4-5:ssä, P1:n viimeisenä. b) heti jaettuna komponenttina usealle luvulle. c) ei tehdä (paperi + kuvavalinnat riittävät).
9. **fy7-8:** a) muuntajanäkymä samaan simulaatioon, siirtolinja säilyy. b) muuntaja korvaa siirtolinjan.
10. **P0-korjausten reitti:** a) 53-kurssi-PR:ien mukana (K0). b) omina PR:inään heti.
11. **P2 ja P3:** a) ei ennen P1:n opiskelijakokeilua; uusista simulaatioista ehdokkaina vain fy1-7 (tiheys) ja fy4-16 (hissivaaka). b) P2 heti P1:n perään.
12. **Järjestys ja mallit:** a) taulukon 4 järjestys (analyysi aikaisin; FY7 pisin ketju), K1–K3 Fable, muut Sonnet. b) opettajan P1-järjestys kirjaimellisesti (fy5-12 ensin, analyysi viimeisenä).
13. **Uudet tekstit:** liitteen B taulukko T1–T19 on luonnos; kunkin PR:n lopulliset tekstit (fi, en, fi-easy) tuodaan hyväksyttäviksi ennen sivustoon lisäämistä.
