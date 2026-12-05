# Simulaatioiden kehityskierros FY1–FY8: inventaario (liite)

2026-12-05. Liite suunnitelmaan `2026-12-05-sim-kehityskierros-suunnitelma.md`. Lähde: opettajan toimeksianto
`2026-12-05-simulaatioiden-kehityskierros-toimeksianto.md` (kohta 4, lukukohtaiset ehdotukset). Jokainen ehdotus on tarkistettu
koodista (`assets/sims/<kurssi>/<id>/sim.js`, FY3: `lessons/FY3/<id>/sim.js`; `content/fi/<KURSSI>/<id>/inquiry.json`;
`lang/fi.json` `sims.<id>`; `tests/sims/<id>.json`), haara `ccr-f7abda7e-h4pig6` (= `main` 4166deac + toimeksianto).
Selaimessa ei ole ajettu mitään eikä opiskelijoilla testattu mitään: tämä on staattinen koodikatselmointi.

**Luokat:** `ALREADY` = jo toteutettu · `BUG` = virhe (P0) · `HIGH` · `MEDIUM` · `LOW` · `NOT-REC` = ei suositella.
**Työ:** S alle ½ päivää · M ½–2 päivää · L yli 2 päivää tai uusi malli (ilman katselmointeja).
**Riski:** p pieni · k keskisuuri · s suuri (tekninen). **UI:** käyttöliittymän lisämonimutkaisuus 0 ei mitään · + yksi säädin tai
näkymä · ++ uusi tila tai paneeli · +++ uusi vuorovaikutustapa.
**Vaikutus:** mitä muuttuu nykyisissä kokeissa (`inquiry.json`), `simState`-avaimissa ja testeissä. "–" = ei mitään;
"avain" = uusi `simState`-avain tai sovittimen parametri (nykyiset kokeet säilyvät); "kokeet" = nykyisiä kokeita on muutettava.
**Hyödyntää:** A = jaettu raahausapu (suunnitelma 3.1) · GA = kuvaaja ja sovitus tehdään Graphical Analysis Prossa viedystä taulukosta (työjono 52; selaimeen ei tule analyysityökalua, opettaja 2026-12-05, B 280 täsmennys) · H = sovittimen `hide`
(53.1, B 278) · P = kokeen `predict` (53.1) · – = vain oma `sim.js`.

Yleishavainnot, jotka koskevat kaikkia 86 simulaatiota:
- Kaikkien kokeiden `initial`/`locked`/`vary`-avaimet ovat sovittimen parametreja ja `measure`-avaimet `simState`ssa (tarkistettu skriptillä ja käsin). Ei yhtään ristiriitaa.
- Toistonopeus muuttaa vain tahtia kaikissa simulaatioissa; ainoa ruutunopeudesta riippuva lukema on fy5-10:n `dyMax`/`dxMax` (BUG 3).
- Kuvassa raahataan vain kolmessa simulaatiossa: fy1-1 ja fy1-2 (näkymän siirto, näppäimet on) ja fy7-1 (kompassi, ei näppäimiä, BUG 1). Kaikki muu "raahattava" on tänään liukusäädin.
- *Mallin oletukset* -laatikko kertoo havainnollistavat osat rehellisesti lähes kaikkialla (teema E); laatikko on kiinni (house rule), ja näkyvä rajaus on päätetty viidelle luvulle (B 278, 53.5–53.7).

## 1. P0: löydetyt virheet (BUG)

| # | Luku | Löydös (tiedosto:rivi) | Varmuus | Korjaus | Työ |
|---|---|---|---|---|---|
| 1 | fy7-1 | Kompassin raahaus kirjoittaa liukuihin `r` ja `phi` tarkistamatta lukitusta (`sim.js:64–70`; lukitus on vain `input.disabled`, `sim-embed.js:455`). Kokeessa `exp-1` (`phi` vakio) raahaus muuttaa `phi`:tä: "yksi muuttuja kerrallaan" rikkoutuu. Ei näppäinvaihtoehtoa raahaukselle. | varma | raahaus ohittaa lukitun suureen (jaettu raahausapu, 3.1; välikorjaus kahdella rivillä) | S |
| 2 | fy2-2, fy3-2, fy3-6, fy3-14 | Painikkeet (▲/▼, *Vedä*, *Upota*, *Sekoita*) on kytketty p5:n `.mousePressed()`illä, joka kuuntelee vain `mousedown`ia (`p5.min.js`). Enter ja välilyönti eivät käynnistä niitä: simulaatiota ei voi käyttää näppäimistöllä (`fy2-2:114–115`, `fy3-2:31`, `fy3-6:34`, `fy3-14:41`). Testit eivät huomaa, koska Playwrightin `click` lähettää `mousedown`in. | varma | `addEventListener('click')` kuten muissa; testiin näppäinpainallus | S |
| 3 | fy5-10 | Lukemat `dyMax` ja `dxMax` ("poikittain (cm)", "pitkittäin (cm)", `koe-1`) ovat suurin piirretyissä ruuduissa nähty poikkeama (`sim.js:66`), eivät mallin amplitudi: tulos riippuu ruutunopeudesta ja Nopeus-valinnasta (esim. 2,5 Hz, nopea, 30 fps: noin 4,3–4,9 cm, oikea 5,0 cm). Rikkoo vaatimuksen "toistonopeus ei muuta tuloksia". | todennäköinen | lasketaan suurin poikkeama analyyttisesti jo kuljetulta ajalta | S |
| 4 | fy8-1 ↔ FY14 | Natriumin irrotustyö 2,28 eV (`fy8-1/sim.js:11`, luvun kuva ja testit) mutta 2,36 eV FY14:n valosähkösimulaatiossa (`fy14/photoelectric/sim.js:17`); Zn 4,31 / 4,3; vakiot h ja e eri tarkkuudella. Sama metalli antaa kahdessa luvussa eri rajataajuuden. | todennäköinen | arvot MAFY-taulukosta (house rule P8); korjataan fy8-1:n pysäytysjännitetyön yhteydessä (PR 8) | S |
| 5 | fy7-8 | Kun siirto ei onnistu (pieni U: `R·I ≥ U`), lukemarivi sanoo "Siirto ei onnistu", mutta `simState.Ph` ja `osuus` ovat silti lukuja (osuus yli 100 %) ja kirjautuvat kokeen `koe-1` taulukkoon (`sim.js:18–23`). | epävarma (vaatii ajon) | `null`, kun tilanne on mahdoton (taulukko näyttää jo "ei mitattavaa arvoa") | S |
| 6 | fy7-11 | Kun punainen tai violetti ei pääse prismasta ulos, `dP`, `dV`, `dd` ovat `simState`ssa 0 (`sim.js:92–93`), vaikka lukema kertoo muuta; taulukkoon kirjautuu poikkeama 0°. | epävarma | kuten 5 | S |
| 7 | fy3-3, fy3-10 | Paineen lukema on piilossa tasaantumisen ajan ("mittaus tasaantuu"), mutta `simState.pRel` / `pMeasured` on jo luku (`fy3-3:90`, `fy3-10:104`), joten *Kirjaa mittaus* voi tallentaa keskeneräisen arvon. fy4-8 tekee tämän oikein (`null` ajon loppuun asti). | epävarma | `null` tasaantumisen ajan | S |
| 8 | fy4-5 | Nopeus katkaistaan hiljaa arvoon 12 m/s (`sim.js:59`): lukemissa a ≠ 0 ja ΣF ≠ 0, mutta kuvan vauhti ei enää kasva. Mittausavaimet (N, Fx, a) eivät muutu. | varma, vähäinen | ajo pysähtyy rajalla tai raja kerrotaan *Mallin oletuksissa* (teksti: opettajan lupa) | S |
| 9 | fy1-2 | Rullan `wheel`-käsittelijä estää aina oletuksen (`sim.js:127–132`): sivua ei voi vierittää hiiren rullalla kuvan päällä. fy1-1 tarkistaa kohdistuksen ensin (`:148`). | todennäköinen (käytettävyys) | sama kohdistusehto kuin fy1-1:ssä | S |
| 10 | fy5-13 | *Mallin oletukset*: ajoamplitudi "a = 1,0 mm" pitää vain kielelle; putkissa pään poikkeama on a·cot(kL) tai a·tan(kL) (`sim.js:36–44`). | epävarma | tiedetarkastaja ratkaisee; mahdollinen tekstikorjaus | S |
| 11 | fy3-1 | Taivaankappaleen valinnan vaihtoehdot lisätään raakanimillä (`sim.js:41`), lukema kääntää ne (`__v`): en-sivulla valinnassa voi lukea suomea. | epävarma (vaatii en-sivun katsomisen) | vaihtoehdot `__v`:n kautta | S |

Katsottu eikä virhettä: fy4-8 (RK4, energiakirjanpito), fy4-9 (I = Δp), fy4-10 (energia säilyy), fy5-6, fy5-9, fy6-6 (Euler tarkka, kun P on
vakio), fy6-12 (tarkka kinematiikka), fy6-2:n sulake (kerrottu mallissa), fy7-6 `rako` = k/10, fy7-16 elliptiset integraalit, fy8-7 kynnys.
Vähäiset, ei korjata erikseen: fy4-6 ja fy4-14 (kuvan `v`, `d` ja viimeinen Euler-askel riippuvat hieman ruutunopeudesta; mittausavaimet
analyyttisiä), fy5-4 (luistossa käytetään lepokitkakerrointa; tiedetarkastajalle luvun seuraavassa muutoksessa), fy6-3 ja fy6-8 (pisteiden
nopeus kyllästyy, fy6-4:ssä lineaarinen: teema D), fy7-14 (vinot säteet: B 278 kohta 3 hoitaa), fy1-2 (Voyagerin oletuspäivä on kuluva päivä).

## 2. Koko sivustoa koskevat ehdotukset (toimeksianto 3 A–F)

| Teema | Nykytila koodissa | Luokka | Suositus | Työ / riski |
|---|---|---|---|---|
| A suora manipulointi | 3 simulaatiota 86:sta; ei jaettua koodia; fy7-1 ohittaa lukituksen (BUG 1) | HIGH | yksi jaettu raahausapu `sim-embed.js`:ään (osoitin, kosketus, nuolinäppäimet, lukitus, liuku pysyy totuutena); käyttöön vain P1-luvuissa ja fy7-1:ssä, ei kaikkialle | M / k |
| B analyysikomponentti | kokeen taulukko, TSV-kopio (`inquiry.js` osa 3), CSV-vienti tulossa (52, B 245–277); omat sovitukset fy1-4, fy4-4, fy6-8 | NOT-REC (opettajan päätös 2026-12-05, B 280 täsmennys: "ei analyysityökalua"; B 249 (12) pysyy) | ei toteuteta; analyysi GA Prossa viedystä CSV:stä (suunnitelman luku 2) | – |
| C perus- ja tutkimustila | *Lisää tutkittavaa* ja `optional`-kokeet, kolme suljettua laatikkoa; opettaja 14.11: ei Lisäasetukset-painiketta eikä uutta yleiskomponenttia | NOT-REC yleisenä kytkimenä | tutkimustila = valinnaiset kokeet + analyysilaatikko; simulaation oma `select` vain siellä, missä malli oikeasti vaihtuu (fy7-5, fy7-13, fy7-8, fy4-5) | – |
| D visuaalinen yhtenäisyys | tehty: lukemat kuvan alle, nimet (Nopeus, Käynnistä/Tauko/Alusta) FY1; jäljellä kurssi kerrallaan (työjono 10); värit ja vektorit: ei tarkistinta | MEDIUM | raportoiva `scripts/sim_style.py` (värit per suure, nuolien värit, akselien yksiköt, painikenimet) ennen käsityötä; korjaukset luvun seuraavan muutoksen yhteydessä (voimassa oleva päätös) | M / p |
| E malli vs. havainnollistus | *Mallin oletukset* kertoo; taulukon otsikko "Simulaation lukemat"; aineiston lähderivi; näkyvä rajaus 5 luvulle (B 278) | ALREADY (pääosin) | ei uutta mekanismia; samaa seliterivitapaa P1-luvuissa, joissa kuva on vain havainnollistus (fy3-8, fy7-13: korvautuvat lasketulla mallilla) | – |
| F tutkimuksellisuus | ennuste lukittuu ennen palautetta; `predict` ja `hide` päätetty (53.1); deterministinen malli; hajonta vain vientitiedostossa (B 255) | MEDIUM | "tuntematon suure" = `hide` + valinnan uusi vaihtoehto (malli: fy5-8:n jousi A/B/C, jonka k on jo piilossa); satunnaista kohinaa ei simulaatioihin | S per luku / p |

## 3. Lukukohtaiset ehdotukset

### FY1
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy1-1 | kahden kohteen vertailu, kokojen suhde | yksi kohde kerrallaan (`:130–133`), lukemassa lähin kohde | MEDIUM | M | p | + | avain | – |
| fy1-1 | kertaluokkaero | `kohdeExp` on; opiskelija vähentää itse (koe mittaa sen) | LOW | S | p | 0 | – | – |
| fy1-1 | arviointi ennen paljastusta | `pred-1/2` → `exp-1/2` | ALREADY | | | | | |
| fy1-1 | pienten näyttöjen tekstit | fonttiskaala ja nimiöiden kutistus (`:175`, `:245–257`); mittaus 14.11. | ALREADY (ei uutta näyttöä ongelmasta) | | | | | |
| fy1-2 | yksiköt m/km/AU | km, AU, valon kulkuaika lukemissa; metrit puuttuvat | LOW | S | p | 0 | – | – |
| fy1-2 | valon kulkuajan ennuste | `ennuste-1` → `koe-2` | ALREADY | | | | | |
| fy1-2 | kahden etäisyyden vertailu | ei | LOW | M | p | + | avain | – |
| fy1-2 | todellinen mittakaava säilyy | `MOON_KM` (`:15`) | ALREADY | | | | | |
| fy1-3 | arvonta | kiinteä 40 luvun sarja (`:11–13`), n = ensimmäiset n | MEDIUM (siemennetty sarjan valinta 1–5 kuten fy8-9; ei aitoa satunnaisuutta) | S | p | + | avain | – |
| fy1-3 | todellisen arvon piilotus | T näkyy aina (viiva `:117`, lukema `:70`) | MEDIUM | S | p | + | avain | H |
| fy1-3 | mittausmäärän vaikutus keskiarvon epävarmuuteen; hajonta vs. keskiarvon epävarmuus | keskiarvo ja vaihteluvälin puolikas; ei keskihajontaa | MEDIUM (laajuus: keskiarvon keskivirhe ei ole FY1:n sisältöä; näytetään "keskiarvo eri sarjoissa") | M | p | + | avain | – |
| fy1-4 | jäännöskuvaaja | poikkeamat janoina pääkuvassa (`:94–96`), ei erillistä kuvaajaa | NOT-REC (opettaja 2026-12-05, B 280: fy1-4 ennallaan) | S–M | p | + | avain | – |
| fy1-4 | oman aineiston tuonti | kolme kiinteää aineistoa (`:11–21`) | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy1-4 | vapaa vs. origon kautta kulkeva sovitus | paras suora vain vapaa (`fit()` `:29–34`); b = 0 käsin | NOT-REC (opettaja 2026-12-05, B 280: fy1-4 ennallaan) | S | p | + | avain | – |
| fy1-4 | kulmakerroin ja vakiotermi | liukujen nimiöt ja lukema (`:66–69`) | ALREADY | | | | | |
| fy1-5 | negatiivinen nopeus, pysähtynyt kappale, negatiivinen lähtöpaikka | v 0,5…5, s₀ ≥ 0 (`:43`); rajaus kerrottu mallissa | MEDIUM | M | k | + | kokeet (akselit, testit) | – |
| fy1-5 | paikka/siirtymä/matka eroteltuna | s ja Δs; Δs:n nimi "Matka alusta" | MEDIUM (yhdessä edellisen kanssa: ero näkyy vasta, kun v voi olla negatiivinen) | S | p | 0 | avain | – |
| fy1-6 | pallon koon säätö; massan ja poikkipinta-alan vertailu | halkaisija kiinteä 0,20 m (`:11`) | MEDIUM | M | p | + | avain | – |
| fy1-6 | voimakuvio | vain nopeusnuolet | LOW (voimat kuuluvat FY3–FY4:ään; fy4-14 näyttää ne) | M | p | + | – | – |
| fy1-6 | tyhjiövertailu säilyy | `selEnv` | ALREADY | | | | | |
| fy1-7 | tiheys: uusi simulaatio (vaaka, mittalasi, tuntematon aine, m–V) | ei simulaatiota | MEDIUM (P3: paras uusista; m–V-kuvaaja GA Prossa) | L | k | ++ | uusi | H |
| fy1-8 | ei erillistä simulaatiota | ei simulaatiota | ALREADY | | | | | |

### FY2
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy2-1 | massan säätö | M = 50 kg vakio (`:11`) | MEDIUM | S | p | + | avain | – |
| fy2-1 | energiataseen tarkistus | summarivi ja E₀-viiva (`:116`, `:233`) | ALREADY | | | | | |
| fy2-1 | koeajojen vertailu | vain nykyinen ajo | LOW | M | p | + | avain | – |
| fy2-2 | kahden kohteen vertailu, suhde, kertaluokat | yksi kohde; tikapuut näyttävät kertaluokat | MEDIUM | S–M | p | + | avain | – |
| fy2-2 | arviointitehtävät | kaksi ennustetta + suuruusluokkatehtävät (työjono 51) | ALREADY | | | | | |
| fy2-3 | jaksottaiset laitteet; hetkellinen vs. keskiteho | jääkaappi vakio 100 W (`:10`), malli myöntää | MEDIUM | M | p | + | avain | – |
| fy2-4 | Sankey säilyy | on | ALREADY | | | | | |
| fy2-4 | hyötysuhteen säätö | η kiinteä laitteittain (`:12–19`) | MEDIUM | S | p | + | avain | – |
| fy2-4 | laitteiden vertailu samalla hyötyteholla | yksi laite | LOW | M | p | ++ | avain | – |
| fy2-5 | polttoaineet ja lämpöarvo (uusi) | ei simulaatiota; aineistotehtävät | LOW (taulukko ja aineistotehtävä riittävät) | L | p | ++ | uusi | – |
| fy2-6 | sähköjärjestelmän tasapainotus (uusi) | ei | NOT-REC (malli joko väärän yksinkertainen tai liian laaja; todellinen aineisto parempi) | L | s | +++ | uusi | – |
| fy2-7 | kaukolämmön häviöt (harkitse) | ei | NOT-REC | L | p | ++ | uusi | – |
| fy2-8 | mallilämpötilat ja kvalitatiivinen animaatio erotettava | *Mallin oletukset* kertoo; näkyvä rajaus 53.7 (B 278) | ALREADY | | | | | |
| fy2-8 | yhdistä FY3.12:een | fy3-12:ssa ei simulaatiota | LOW (linkki luvusta toiseen; teksti) | S | p | 0 | – | – |

### FY3
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy3-1 | tuntematon taivaankappale | neljä kiinteää (`:18`) | MEDIUM | S | p | + | avain | H |
| fy3-1 | painon kuvaaja G(m) | pylväät kappaleittain; koe kirjaa G ja m | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy3-2 | voiman suunnan säätö | voima vaakasuora (`:73`) | MEDIUM | M | p | + | avain | – |
| fy3-2 | muuttuva voima | F vakio | LOW | M | k | ++ | avain | – |
| fy3-2 | työ pinta-alasta | varjostettu ala (`:79`) | ALREADY | | | | | |
| fy3-3 | nopeusjakauma, histogrammi | **kaikilla 80 hiukkasella sama vauhti** v = v₃₀₀√(T/300) (`:32`), ei törmäyksiä; lukema "keskinopeus" on jokaisen hiukkasen vauhti; malli kertoo tämän | HIGH | M | k | ++ | avain; testit | – |
| fy3-3 | 2D vs. 3D | vain 2D | NOT-REC (tilana); eron selitys *Mallin oletuksiin* | – | | | | |
| fy3-4 | erimuotoiset astiat | yksi suorakulmainen allas (`:12`) | MEDIUM (hydrostaattinen paradoksi on yleinen virhekäsitys) | M | p | + | avain | – |
| fy3-4 | raahattava paineanturi | syvyys liu'ulla | LOW | S | p | +++ | – | A |
| fy3-5 | Q-, W- ja ΔU-kuvaajat | pylväät yhteisellä akselilla (`:155`) | LOW | M | p | ++ | avain | – |
| fy3-5 | hidas/nopea puristus | `selPush` (`:131`) | ALREADY | | | | | |
| fy3-6 | lämpeneminen havainnollistava | kerrottu mallissa | ALREADY | | | | | |
| fy3-6 | valinnainen lämpöhäviö | täysin eristetty | LOW | M | p | + | avain | – |
| fy3-7 | siirtynyt energia vaaka-akselina | akseli t, Q lukemassa (`:91`) | MEDIUM | S | p | + | avain | – |
| fy3-7 | massaosuudet | piirretty, ei lukuina | LOW | S | p | 0 | avain | – |
| fy3-8 | epäsymmetrinen potentiaalienergiakuvaaja | **ei potentiaalia**: hilan väli asetetaan suoraan kaavasta 1 + E·αΔT (`:70`, `:94`), amplitudi ∝ √T erikseen (`:71`); malli sanoo "näyttää *että*, ei *miksi*" | HIGH (laajuuspäätös: suunnitelma, päätös 6) | L | k | ++ | avain; kokeet ennallaan | – |
| fy3-8 | amplitudi ja keskietäisyys | molemmat piirretään, eivät kytkeydy | HIGH (sama työ) | | | | | |
| fy3-9 | p(V) ja p(1/V) | valintaruutu (`:71–72`, `:88`) | ALREADY | | | | | |
| fy3-9 | käyrien vertailu | tilan vaihto tyhjentää taulukon (`:39`) | LOW | S–M | p | + | avain | – |
| fy3-10 | tuntemattoman kaasumäärän määritys | N näkyy liu'ussa ja lukemassa | MEDIUM | M | p | + | avain | H |
| fy3-11 | pV-kierto, nettotyö, energiatase | polku, ala W, pylväät Q₁ ja W + Q₂ (`:217–279`) | ALREADY | | | | | |
| fy3-12 | säteilytasapainomalli (uusi) | ei simulaatiota | LOW (P3; yksikerrosmalli olisi laskettu malli fy2-8:n tueksi) | L | k | ++ | uusi | – |
| fy3-13 | sovitus ja ekstrapolointi nollapaineeseen | ei simulaatiota; aineisto luvussa | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy3-14 | lopputilakartta | neljä tapausta tekstinä ja pylväinä (`:59–72`) | LOW | M | p | ++ | avain | – |
| fy3-15 | säädettävä Sankey | ei simulaatiota (fy2-4:ssä on) | LOW | M–L | p | ++ | uusi | – |
| fy3-16 | kylmälaukku (uusi) | ei | NOT-REC (soveltava luku: aineistotehtävä) | L | p | ++ | uusi | – |

### FY4
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy4-1 | vapaa tila | neljä valmista tapausta (`:15–20`) | MEDIUM | M | k | ++ | avain (tapaus "oma") | – |
| fy4-2 | kiihtyvyyskuvaaja | (t,x) ja (t,v) | LOW (a vakio: vaakasuora viiva) | S | p | + | – | – |
| fy4-2 | mittakaavan lukitus | akselit seuraavat arvoja (`:37`, `:88–91`) | MEDIUM | S | p | + | – | – |
| fy4-3 | voima ja vastavoima eri kappaleisiin | vain laatikon voimat | MEDIUM | M | p | + | – | – |
| fy4-4 | a(F), a(1/m) | sim: vain v(t); kokeet kirjaavat F, m, a | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy4-4 | määritys sovituksesta | a sovitetaan v(t):stä simulaatiossa (`fit()` `:35`) | ALREADY (a simulaatiossa); massa kulmakertoimesta: GA Prossa | – | | | | GA |
| fy4-5 | opiskelija muodostaa voimakuvion itse | kuvio piirtyy automaattisesti (`diagram()` `:103`); ei raahausta; tehtävissä piirto paperille | HIGH | L | s | +++ | avain; uusi koe; testit | A |
| fy4-6 | tuntematon materiaalipari | pinnat nimetty; `mu0`, `mu` `simState`ssa | MEDIUM | S | p | + | avain | H |
| fy4-6 | lepokitkakerroin | rajakulma luettavissa kuvaajasta | MEDIUM (sama työ) | | | | | |
| fy4-7 | sisäenergia kitkasta | ei E_sis-pylvästä (fy4-10:ssä on) | MEDIUM | S | p | + | avain | – |
| fy4-8 | koeajojen vertailu | ei | LOW | M | p | + | – | – |
| fy4-8 | muokattava rata | kaksi kiinteää muotoa | NOT-REC | L | s | +++ | kokeet | – |
| fy4-8 | energian säilyminen numeerisesti | ΔE_mek ja W lukemissa | ALREADY (+ numeerinen ennuste 53.1) | | | | | |
| fy4-9 | pinta-alan määritys | ala varjostettu ja I annettu | MEDIUM | S | p | 0 | – | H |
| fy4-9 | impulssi–liikemäärä | I ja Δp lukemissa | ALREADY | | | | | |
| fy4-10 | kimmoisuuskerroin | ei lukemaa | LOW (ei LOPS-sisältöä; MAFY ei nimeä) | S | p | + | avain | – |
| fy4-11 | kahden ajoneuvon vertailu | yksi auto | LOW | M–L | k | ++ | avain | – |
| fy4-12 | itse määriteltävät lähtöarvot | viisi valmista tapausta (`:16–20`) | MEDIUM (sama malli kuin fy4-1) | M | k | ++ | avain | – |
| fy4-12 | graafinen ennuste (piirto) | ennusteet monivalintoina | NOT-REC (piirtotyökalu; paperi + kuvavalinta riittää) | L | s | +++ | – | – |
| fy4-13 | pöydän kitka | kitkaton (otsikkokommentti) | MEDIUM | S–M | p | + | avain | – |
| fy4-13 | kokonaisliikeyhtälö | ΣF₁, ΣF₂, a kappaleittain | LOW | S | p | 0 | – | – |
| fy4-14 | kiihtyvyys- ja voimakuvaajat | vain (t,v) | LOW | M | p | ++ | – | – |
| fy4-14 | rajanopeuksien vertailu | ei päällekkäisiä ajoja | MEDIUM (fy4-9:n "aiemmat ajot harmaana" -malli) | S–M | p | + | avain | – |
| fy4-15 | säädettävä tuulivoimala (uusi) | ei simulaatiota | LOW | L | k | ++ | uusi | – |
| fy4-16 | hissivaaka (uusi) | ei simulaatiota; luvussa voimakuvio paperille | MEDIUM (P3: yleinen YO-aihe; pieni malli) | M–L | p | ++ | uusi | – |

### FY5
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy5-1 | raahattava otekohta ja voiman suunta | kolme liukua (`:35–37`) | MEDIUM | M | k | +++ | – | A |
| fy5-1 | momentin etumerkki | α 0…180°, M ≥ 0 aina | MEDIUM | S | p | 0 | kokeet (alue), testit | – |
| fy5-2 | raahattavat tuet ja kuormat | liu'ut `x1`, `x2`, `xk` | MEDIUM | M | k | +++ | – | A |
| fy5-2 | momenttipisteen valinta | aina tuen 1 suhteen | MEDIUM | M | p | + | avain (`sumM` säilyy oletuksena) | – |
| fy5-3 | liikesuunnan ennuste ennen katkaisua | `ennuste-1` kuvavaihtoehdoin → `koe-1` | ALREADY | | | | | |
| fy5-4 | kitkavoiman kuvaaja | palkki tarve vs. raja | LOW | M | p | ++ | – | – |
| fy5-4 | pidon raja | palkki, `pito`, `Fmax` | ALREADY | | | | | |
| fy5-5 | F(r) | kuvaaja (`:155`) | ALREADY | | | | | |
| fy5-5 | F(1/r²) | vain luku `Fr2` | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy5-5 | mittakaavan lukitus | nuolet ja akseli skaalautuvat (`:62`, `:159`) | MEDIUM | S | p | + | – | – |
| fy5-6 | ratojen vertailu | jälki nollautuu laukaisussa (`:21`) | MEDIUM | S–M | p | + | – | – |
| fy5-6 | pakorata | lasketaan, mutta v ≤ 10 km/s ei riitä h = 400 km:ssä; v_pako ei näy | LOW | S | p | 0 | kokeet (alue) | – |
| fy5-7 | vaihesiirto | ei vaihetta mallissa | LOW | M | p | + | avain | – |
| fy5-7 | oman aineiston tuonti | kiinteä `DATA` (`:12`) | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | M–L | k | ++ | – | GA |
| fy5-8 | raahattava poikkeama | liuku `x` (jokainen muutos kirjaa pisteen) | MEDIUM | S | p | +++ | – | A |
| fy5-8 | jousivakio kulmakertoimesta | pisteet kuvaajassa, ei sovitusta; k piilossa | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy5-9 | tarkka heiluri | epälineaarinen Verlet (`:5–6`) | ALREADY | | | | | |
| fy5-9 | vertailu pienen kulman likiarvoon | `T0` laskettu (`:34`), ei näy | MEDIUM | S | p | 0 | avain | – |
| fy5-9 | vaimennus | ei | LOW | M | p | + | avain | – |
| fy5-10 | raahattava piste P | `XP = 1,0` vakio (`:12`) | MEDIUM | M | p | + | avain | A |
| fy5-10 | toinen havaintopiste, viive | viive mallissa, ei näy | MEDIUM (sama työ) | | | | | |
| fy5-11 | b/λ | lukema ja `suhde` (`:103`, `:108`) | ALREADY | | | | | |
| fy5-11 | kahden raon vertailu | yksi rako | LOW (fy5-12 ja fy7-13 kattavat) | M–L | k | ++ | avain | – |
| fy5-12 | vapaasti raahattava 2D-havaintopiste | P liikkuu **vain suoralla y = 8,0 cm liu'ulla** `x` (`:34`, `:11`) | HIGH | M | k | +++ | avain `y`; kokeisiin `y` vakioksi; testit | A |
| fy5-12 | etäisyydet lähteisiin; matkaero; matkaero/λ | `s1`, `s2`, `ds`, `ratio` lukemissa (`:48`, `:57`) | ALREADY | | | | | |
| fy5-12 | aaltojen poikkeamat ja summa ajan funktiona | `signals()` (`:128`): y₁, y₂, y₁ + y₂ | ALREADY | | | | | |
| fy5-12 | solmuviivat | valintaruutu (`:35`, `:96`) | ALREADY | | | | | |
| fy5-12 | vaihe-eron säätö | lähteet samassa vaiheessa (`wave()` `:22`) | HIGH (sama PR) | S | p | + | avain | – |
| fy5-12 | ohjattujen kokeiden tarkat asetukset säilyvät | `koe-1/2` sovittimella | ALREADY | | | | | |
| fy5-13 | paine- ja siirtymäkuvaajat | vain siirtymä | MEDIUM (paineen ja siirtymän solmut sekoitetaan usein) | M | k | + | avain | – |
| fy5-13 | solmut ja kuvut | `solmut`, `kuvut`, merkit (`:50`) | ALREADY | | | | | |
| fy5-14 | äänen kuuntelu vain opiskelijan valinnasta | ei äänikoodia missään | LOW (uusi ominaisuus; luokkatilanne, kuulonsuojaus) | M | k | + | – | – |
| fy5-15 | raahattava äänitasomittari | liuku `r` | LOW | S | p | +++ | – | A |
| fy5-16 | meluannoslaskuri (uusi) | ei simulaatiota | LOW | M–L | p | ++ | uusi | – |
| fy5-17 | ultraäänen pulssikaiku (uusi) | ei | LOW | L | k | ++ | uusi | – |

### FY6
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy6-1 | elektronien liike vs. sovittu virran suunta | siniset elektronit violetteja nuolia vastaan (`:101–105`, `:144–149`) | ALREADY | | | | | |
| fy6-2 | raahattavat mittajohdot | kytkentä valinnalla viidestä paikasta, johdot piirtyvät itse (`:70–72`, `:197–211`) | HIGH | L | s | +++ | avain; `kytkenta` säilyy synkronoituna, kokeet ennallaan; testit | A |
| fy6-2 | itse kytketty yleismittari | sama | HIGH (sama työ) | | | | | |
| fy6-2 | mittaussuure ja alue | valitsin V2/V20/mA200/A10, sisäresistanssit (`:15–21`) | ALREADY | | | | | |
| fy6-2 | väärät kytkennät | jännitemittari sarjassa, virtamittari rinnan, sulake, OL mallinnettu (`:40–62`); **napaisuus ja väärä liitin puuttuvat** | ALREADY / HIGH (napaisuus raahauksen mukana) | | | | | |
| fy6-3 | ominaiskäyrien vertailu | merkit vain nykyiselle komponentille (`:58`, `:183`) | MEDIUM | S–M | p | + | – | – |
| fy6-3 | resistanssi kuvaajasta | kuvaaja on, ei sovitusta | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy6-4 | itse rakennettava kytkentä | kolme kiinteää topologiaa (`:30–31`) | NOT-REC (yleinen piirieditori ja -ratkaisija; ks. suunnitelma 4) | L | s | +++ | kokeet | – |
| fy6-4 | haaran katkaisu | ei kytkintä | MEDIUM | S–M | p | + | avain | – |
| fy6-5 | silmukan valinta | yksi kiinteä silmukka (`:201`) | MEDIUM | M | p | + | avain | – |
| fy6-5 | valmiiden arvojen piilotus | kaikki näkyy | MEDIUM | S | p | 0 | – | H, P |
| fy6-5 | yhtälöt omasta kytkennästä | ei | NOT-REC (kuten fy6-4) | L | s | +++ | – | – |
| fy6-6 | lämpötilat samaan kuvaajaan | ei kuvaajaa | MEDIUM | M | p | ++ | avain | – |
| fy6-6 | lämpöhäviö | ei (malli kertoo) | LOW | M | p | + | avain | – |
| fy6-7 | kodin kulutus (uusi) | ei simulaatiota; `interpret`-aineistot | LOW | L | p | ++ | uusi | – |
| fy6-8 | hyötyteho, häviöteho | `P`, `Pin`, `Pcell` `simState`ssa, eivät näy | MEDIUM | S | p | 0 | avain | – |
| fy6-8 | hyötysuhde, maksimitehopiste | ei; R-liuku 0,5…10 Ω ei osu arvoon R = R_s | MEDIUM | S–M | p | + | avain; liu'un alue (testit) | – |
| fy6-9 | CC–CV-vertailu (ei latausohje) | vakio U_lat + sarjavastus; CC–CV vain tekstissä | LOW | M–L | k | ++ | avain | – |
| fy6-10 | raahattavat varaukset | liu'ut; pallot samalla suoralla | LOW (1D-geometria: liuku on yhtä hyvä) | M | p | +++ | – | A |
| fy6-10 | kolmas testivaraus | kaksi varausta (`force()` `:20`) | LOW | L | k | ++ | avain | – |
| fy6-11 | raahattava testivaraus | liu'ut `x`, `h`; `h` rajataan hiljaa (`:89–90`) | MEDIUM | S–M | p | +++ | – | A |
| fy6-11 | tasapotentiaalipinnat | ei (fy6-12 piirtää ne) | LOW | M | p | + | – | – |
| fy6-12 | alkunopeus, vapaa lähtöpaikka | lähtö levosta omalta levyltä (`:66`) | LOW | M | p | + | avain | – |
| fy6-13 | levyjen siirtotyö, energiatase | W ja (Q,U)-kolmio; ei W_ulk | LOW | S–M | p | + | avain | – |
| fy6-14 | kuormitussuora | ei | MEDIUM | M | p | + | – | – |
| fy6-14 | aurinkokennon P(U), maksimitehopiste | U·I-suorakulmio; `Ppv`, `Upv` | MEDIUM (simulaation oma P(U)-käyrä kuormitussuoran kanssa samassa työssä) | M | p | + | – | – |
| fy6-15 | sähköturvallisuus (uusi) | ei simulaatiota | NOT-REC (turvallisuusaihe: virtuaalinen "kokeilu" voi vähätellä vaaraa; aineisto riittää) | L | s | ++ | uusi | – |
| fy6-16 | sähköauton lataus (uusi) | ei | LOW | L | p | ++ | uusi | – |

### FY7
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy7-1 | kaksi vapaasti sijoitettavaa magneettia | yksi kiinteä magneetti; kompassi raahattava (BUG 1) | LOW | L | k | +++ | avain | A |
| fy7-2 | lähtökulma | aina vaakasuoraan | LOW | M | p | + | avain | – |
| fy7-2 | 3D-kierre | 2D-kammio | NOT-REC | L | s | +++ | – | – |
| fy7-3 | suora johdin; kenttä akselin ulkopuolella | käämin akseli (`:4`) | LOW | L | k | ++ | avain | – |
| fy7-4 | oikean käden säännön tila, suunnan ennuste | suunta vain piirretään; ennusteet muusta | MEDIUM | S–M | p | + | uusi ennuste (`inquiry.json`) | H |
| fy7-5 | opiskelija liikuttaa käämiä tai magneettia | **vain automaattinen ajo vakionopeudella** (`:28`, `:56`); ei raahausta | HIGH | M–L | k | +++ | uusi tila, avain; kokeet ennallaan; testit | A |
| fy7-5 | vuo ja jännite reaaliajassa | piirtyvät ajon aikana (`:135–142`) | ALREADY (ajossa) / HIGH (käsin liikutettaessa) | | | | | |
| fy7-5 | numeerinen kohina | **ei koske nykymallia**: e on analyyttinen paloittain vakio (`:30–35`); kohina syntyy vasta käsin liikutettaessa | HIGH (ratkaisu: e = −N·B·l·v, v suodatetusta osoittimen nopeudesta; ei erotusta vuosta) | | | | | |
| fy7-6 | halkaistu putki | `rako` (`:57`) | ALREADY | | | | | |
| fy7-7 | kuormitettu generaattori, momentti | kuormittamaton (malli kertoo) | LOW | M | k | + | avain | – |
| fy7-8 | muuntajan toimintaperiaate (ensiö, toisio, sydän, kierrokset, kuorma) | **simulaatio on siirtolinjan häviömalli**: U, P, l; muuntajat kuvakkeina, vain suhde N₂:N₁ lukemana (`:18–23`, `:111–114`) | HIGH | L | k | ++ | uusi tila + avaimet; nykyinen koe ennallaan | – |
| fy7-9 | useita lämpötiloja; pystyakselin lukitus | yksi käyrä, automaattinen skaala (`:114`) | MEDIUM | M | p | + | avain | – |
| fy7-9 | säteilyteho | vain näkyvän osuus | LOW | S | p | 0 | avain | – |
| fy7-10 | raahattava/käännettävä laser | kulma liu'ulla (`:39`) | MEDIUM | S–M | p | +++ | – | A |
| fy7-10 | sin-kuvaaja | `sin1`, `sin2` `simState`ssa | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | kokeen `measure`-lisäys | GA |
| fy7-10 | tuntematon taitekerroin | viisi nimettyä ainetta | MEDIUM | S | p | + | avain | H |
| fy7-11 | monokromaattinen valo, n(λ) | seitsemän väriä kerralla; n_p ja n_v lukemissa | LOW | M | p | + | avain | – |
| fy7-12 | hyväksymiskartio | α_r näkyy, θ_max ei | LOW | M | p | + | avain | – |
| fy7-12 | taivutettu kuitu | ei (malli kertoo) | NOT-REC | L | s | ++ | – | – |
| fy7-13 | intensiteettijakauma | **vain maksimien paikat** d sin θ = kλ; kirkkaus `max(90, 220 − 40k)` on havainnollistus (`:88`), malli sanoo sen | HIGH | L | k | ++ | uusi tila + avaimet; kolme koetta ennallaan; testit | – |
| fy7-13 | raon leveys ja lukumäärä; yksittäisen raon verhokäyrä | ei; N on viivaa/mm | HIGH (sama työ) | | | | | |
| fy7-14 | valinnainen tulokulma | kohtisuora | LOW | M | k | + | avain | – |
| fy7-15 | pyöritettävät polarisaattorit | kolme kulmaliukua (`:31`) | LOW | M | p | +++ | – | A |
| fy7-15 | Malus-kuvaaja | ei; kokeet kirjaavat kulman ja I:n | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy7-16 | sivuttaissiirtymä, kallistus, kuormitettu vastaanotin | koaksiaalinen, avoin piiri | LOW | L | s | ++ | avain | – |

### FY8
| Luku | Ehdotus | Nykytila (todiste) | Luokka | Työ | Riski | UI | Vaikutus | Hyödyntää |
|---|---|---|---|---|---|---|---|---|
| fy8-1 | pysäytysjännite ja virtamittari (FY14:n toteutus) | **ei jännitettä, ei virtamittaria**: λ, intensiteetti, metalli; energiapylväät (`:32–57`) | HIGH | L | k | ++ | avaimet `U`, `Us`, virta **uudella nimellä** (`I` on jo intensiteetti-%; FY14:ssä virta); uusi koe; kuvahyväksyntä | – |
| fy8-1 | E_k,max(f), Planckin vakio kulmakertoimesta | staattinen kuva luvussa; simulaatiossa ei kuvaajaa (FY14:ssäkään ei: taulukko + aineisto) | HIGH (uusi koe: `vary` λ, `measure` f, U_s → taulukko ja vienti GA Prohon; ei kuvaajaa simulaatioon, B 280) | S | p | 0 | uusi koe | GA |
| fy8-2 | useita alkuaineita | vain vety (`:1–9`) | MEDIUM | M–L | k | + | avain | – |
| fy8-2 | tuntemattoman tunnistus | `interpret` "Tunnista kaasu spektristä" | ALREADY (aineistona) | | | | | |
| fy8-3 | valittavat siirtymät | `ny`, `na` | ALREADY | | | | | |
| fy8-3 | mallin historiallisuus | luvun teksti; sim: säteet kaavamaisia | ALREADY (teksti) | | | | | |
| fy8-4 | raon leveys, rakoväli, aallonpituus | kiinteät vakiot (`:4–6`) | MEDIUM | M | k | + | avain | – |
| fy8-5 | 3D-näkymä | projektio | NOT-REC | L | s | +++ | – | – |
| fy8-5 | leikkauskuva; radiaalinen vs. tiheys | läpinäkymä ja radiaalinen histogrammi (`:5–9`) | LOW | M | p | + | – | – |
| fy8-6 | kynnys–taajuus-kuvaaja, Planckin vakio | (U,I)-kuvaaja; `Uk` `simState`ssa; aineisto `interpret`inä | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | kokeen `measure`-lisäys | GA |
| fy8-7 | energiatasokaavio, pumppaus, emissiot, inversio | `levelsPanel` (`:178`), `inv` | ALREADY | | | | | |
| fy8-8 | seuraavan hajoamisen ennuste | ennusteet on; lukema kertoo aina "Hajoaa seuraavaksi" | MEDIUM | S | p | 0 | – | H |
| fy8-9 | sarjojen vertailu | yksi sarja kerrallaan | LOW | S–M | p | + | – | – |
| fy8-9 | logaritminen kuvaaja | ei | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy8-10 | fissio ja fuusio sidosenergiakäyrällä | nuklidit piirrettävissä; ei reaktionuolia | MEDIUM | S–M | p | + | avain | – |
| fy8-11 | fuusion havainnollistus (Coulomb, tunnelointi) | simulaatio vain fissioketju | LOW (tunnelointi: FY14) | L | k | ++ | avain | – |
| fy8-12 | lähteen etäisyys | kiinteä 3 cm | LOW (fy8-13 kattaa etäisyyden) | M | p | + | avain | – |
| fy8-12 | toistomittaukset, keskiarvo ja hajonta | jokainen *Mittaa* on uusi siemennetty laskenta; ei keskiarvoa | MEDIUM | S–M | p | + | avain | – |
| fy8-13 | materiaalivertailu | vain lyijy | MEDIUM | S–M | p | + | avain | – |
| fy8-13 | annosnopeus–etäisyys | koe kirjaa H ja r | NOT-REC (opettaja 2026-12-05, B 280 täsmennys: ei analyysityökalua selaimeen; vienti GA Prohon, työjono 52) | – | | | – | GA |
| fy8-14 | kuvien vertailu, kohina, ilmaisimien määrä | N näyttää tilastollisen kohinan; 48 ilmaisinta | LOW (P2 jo rajattu opiskelijatestin taakse, B 278) | M | k | ++ | avain | – |
| fy8-15 | hadronien rakennustyökalu (uusi) | ei simulaatiota | LOW | L | p | ++ | uusi | – |
| fy8-16 | todellinen galaksiaineisto | keksityt galaksit (`:13–14`, malli kertoo) | MEDIUM (aineistona `interpret`-tehtävässä ja GA Prossa, ei simulaation datan vaihtona; lähde ja lisenssi tarkistettava) | M | k | 0 | uusi aktiviteetti | GA |

### Koulukohtaiset (toimeksiannon loppu; ei tämän kierroksen työtä)
| Kurssi | Ehdotus | Luokka | Huomio |
|---|---|---|---|
| FY9 | valikoidut simulaatiot kertaukseen, YO-tyyppiset aineistotehtävät, yhteinen kuvaajatyökalu | MEDIUM | yhteistä kuvaajatyökalua ei tehdä (B 280 täsmennys); simulaatioiden upotus ja aineistotehtävät työjonon 44 ja 47 jälkeen |
| FY10 | linkit simulaatioihin ennakkotehtävinä | LOW | pelkkiä linkkejä; ei korvaa laboratoriotöitä |
| FY14 | valosähköinen muihin moduuleihin; tunnelointi, plasma, fuusio | LOW | valosähköinen: PR 8 kopioi mallin fy8-1:een; muu myöhemmin |

## 4. Lukumäärät

Rivejä yhteensä 207 (teemat A–F 6, lukukohtaiset 198, koulukohtaiset 3); P0-virheet (11) lasketaan erikseen. Rivi, jonka
luokassa on kaksi merkintää tai "sama työ", on laskettu ensimmäisen merkinnän mukaan.

| Luokka | Rivejä |
|---|---|
| ALREADY | 39 |
| HIGH | 16 |
| MEDIUM | 63 |
| LOW | 60 |
| NOT-REC | 29 (13 suunnittelijan arvio; 16 opettajan päätös 2026-12-05: ei analyysityökalua selaimeen) |
| BUG (taulukko 1) | 11 (varmoja 3, todennäköisiä 3, epävarmoja 5) |

Merkintä GA (kuvaaja ja sovitus GA Prossa) on NOT-REC-riveistä niillä, jotka olisivat vaatineet selaimen analyysikomponentin; opiskelija tekee saman
analyysin GA Prossa, kun kokeen taulukon vienti (työjono 52) on käytössä siinä kokeessa.

## Liite B. Uudet käyttöliittymätekstit hyväksyttäväksi (EI lisätty sivustoon; EI hyväksytty B 280:ssa)

Ehdotuksia; lopullinen sanamuoto tuodaan kunkin PR:n taulukossa (fi, en, fi-easy) ennen sivustoon lisäämistä. Painikkeet ovat
kuvakepainikkeita, joiden teksti on vain esteettömyysnimi (kuten B 276), ellei toisin lue.

| # | Missä | Teksti (fi) | Laji |
|---|---|---|---|
| T1–T9 | analyysikomponentti ja `analyse`-aktiviteetti | poistettu: ei toteuteta (opettaja 2026-12-05, B 280 täsmennys) | – |
| T10 | fy5-12 | Vaihe-ero Δφ | liu'un nimiö |
| T11 | fy5-12, fy7-5, fy6-2, fy4-5 (raahaus) | Käyttöohjeen lisävirke: "Voit myös raahata pistettä P kuvassa tai siirtää sitä nuolinäppäimillä." (vastaava kullekin) | Käyttöohje-laatikko (suljettu) |
| T12 | fy7-5 | Liike: ajo vakionopeudella · liikuta itse | valinta |
| T13 | fy7-13 | Raot: hila · kaksi rakoa · yksi rako; Raon leveys b | valinta ja liuku |
| T14 | fy7-8 | Näkymä: muuntaja · siirtolinja; Ensiökäämin kierrokset N₁ · Toisiokäämin kierrokset N₂ · Kuorma R | valinta ja liu'ut |
| T15 | fy8-1 | Jarrutusjännite U; lukema: virta I = … nA, pysäytysjännite U_s (nimet FY14:n simulaatiosta, jossa ne ovat jo sivustolla) | liuku ja lukemat |
| T16 | fy3-3 | histogrammin akselit: vauhti · hiukkasten määrä; lukema "keskivauhti" | kuvan nimiöt |
| T17 | fy3-8 | kuvaajan akselit: hiukkasten etäisyys r · potentiaalienergia E_p; nimiö "keskietäisyys" | kuvan nimiöt |
| T18 | fy4-5 | Tila: valmis kuvio · rakenna itse; painike Tarkista; voimien nimet palettiin (paino, tukivoima, vetävä voima, kitka) | valinta, painike, nimiöt; palaute jaetuilla `fbd_*`-kriteereillä (jo sivustolla) |
| T19 | fy6-2 | lukema "ei kytketty"; negatiivinen lukema, kun johdot ovat väärin päin (ei uutta sanaa) | mittarin näyttö |

P0-korjaukset (inventaarion taulukko 1) eivät lisää tekstiä, paitsi BUG 8, jos opettaja valitsee selityksen *Mallin oletuksiin*.

## Liite C. Työjonolohko (liitettäväksi `docs/tyojono.md`:hen; numero 58 tai seuraava vapaa)

```markdown
## 58. Simulaatioiden kehityskierros FY1–FY8 (opettaja 2026-12-05, B 280 ja sen täsmennys "ei analyysityökalua"; suunnitelma `docs/audits/2026-12-05-sim-kehityskierros-suunnitelma.md`, inventaario `docs/audits/2026-12-05-sim-kehityskierros-inventaario.md`)
Kohdan 53 (53.1–53.8) jälkeen. Selaimeen ei tehdä analyysityökalua (B 249 (12) pysyy; GA Pro ja vienti, kohta mittausdatan vienti). Jaettu 58.1 yksin (Fable, B 271); kurssi-PR:t Sonnetilla, yhden kurssin työt peräkkäin. Jokainen `sim.js`-muutos: täydet katselmoinnit kolmella kielellä ja kuva opettajan hyväksyttäväksi. Uudet käyttöliittymätekstit (inventaarion liite B, T10–T19) EIVÄT ole hyväksyttyjä: kunkin PR:n tekstit (fi, en, fi-easy) taulukkona opettajalle ennen sivustoon lisäämistä. Epävarmat P0-löydökset toistetaan selaimessa ennen korjausta. P2 ja P3 (inventaarion MEDIUM, LOW ja uudet simulaatiot): ei työtä ennen P1:n opiskelijakokeilua.
- 58.0 P0-korjaukset kohdan 53 kurssi-PR:ien mukana (inventaarion taulukko 1): FY7 → 53.5 (BUG 1 välikorjaus, 5, 6); FY5 → 53.4 (3, 10); FY2, FY1, FY3 → 53.7 (2, 7, 9, 11); FY4 oma pieni PR (8); BUG 4 → 58.5.
- 58.1 **Jaettu, yksin (Fable):** raahausapu `flSimDrag` `sim-embed.js`:ään (osoitin, kosketus, nuolinäppäimet, lukittu parametri ohitetaan, liuku pysyy totuutena), testi; pilotti fy7-1. Edellyttää 53.1, 53.2, 53.5.
- 58.2 FY5: fy5-12 vapaa 2D-havaintopiste (`y`, raahaus) ja vaihe-ero. Edellyttää 58.1, 53.4.
- 58.3 FY6: fy6-2 raahattavat mittapäät, napaisuus, "ei kytketty"; `kytkenta`-valinta säilyy. Edellyttää 58.1, 53.3.
- 58.4 FY4: fy4-5 voimakuvion rakentaminen (pilotti, P1:n viimeisenä). Edellyttää 58.1 ja 58.2:n kokemukset.
- 58.5 FY8: fy8-1 jarrutusjännite, virtamittari, U_s; irrotustyöt MAFY:sta (BUG 4); uusi koe (λ → f, U_s) taulukkoon ja vientiin. Edellyttää 53.6.
- 58.6 FY3: fy3-3 nopeusjakauma ja histogrammi. Edellyttää 53.7 (FY3).
- 58.7 FY3: fy3-8 laskettu epäsymmetrinen potentiaali (kvalitatiivinen). Edellyttää 58.6.
- 58.8 FY7: fy7-13 intensiteettijakauma (hila / kaksi rakoa / yksi rako, raon leveys). Edellyttää 53.5.
- 58.9 FY7: fy7-8 muuntajanäkymä siirtolinjan rinnalle. Edellyttää 58.8.
- 58.10 FY7: fy7-5 "liikuta itse" -tila. Edellyttää 58.9, 58.1.
- 58.11 Mittausdatan viennin jatko (B 280): `export` kokeisiin, joissa määritetään kulmakerroin: fy8-1:n uusi koe (58.5:n mukana), fy5-8, fy6-3, fy7-10 (`measure` + `sin1`, `sin2`), fy8-6 (`measure` + `Uk`); vain `inquiry.json`, kurssi kerrallaan. Edellyttää viennin jaetun PR 1:n ja pilotin fy3-4 hyväksynnän.
- Ratkaistu (B 280): fy1-4:n simulaatio ennallaan; fy8-1:een ei omaa kuvaajaa (vain taulukko f, U_s).
```
