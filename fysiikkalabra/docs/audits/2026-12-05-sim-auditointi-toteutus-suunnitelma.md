# Simulaatioiden pedagoginen auditointi: toteutussuunnitelma

2026-12-05. Lähtökohta: opettajan koordinaattorin chattiin liittämä ulkoinen "FY1–FY8-simulaatioiden pedagoginen
auditointi" (staattinen koodikatselmointi) ja opettajan "ok". Tämä on suunnitelma: mitään ei ole toteutettu, eikä
yhtään uutta tekstiä lisätä sivustoon ennen hyväksyntää (kohta 6). Liittyy työjonon kohtiin 10 ja 53 (B 250).
Tarkistus: `main` b78878e1, sivut ruukkilab.fi 5.12.2026, Chromium 360 × 740 ja 390 × 844. Opiskelijoilla ei ole testattu mitään.

## 1. Tarkistetut faktat ja poikkeamat auditoinnista

| Auditoinnin väite | Repossa | Johtopäätös |
|---|---|---|
| fy4-8: ennuste pysähtymiskorkeudesta $h_2$ puuttuu | `pred-1/2/3` ovat monivalintaennusteita, jotka lukittuvat ja joiden palaute aukeaa vasta kokeen `exp-1/2/3` kahden mittauksen jälkeen. `simState.h2` ja `vpohja` ovat `null` ajon loppuun asti; $h_2$ on jo `exp-1`:n ja `exp-2`:n taulukossa. | Puuttuu vain **numeerinen** ennuste ja sen vertailu lukemaan. Sim.js ei tarvitse muutosta. |
| fy4-8: testit kitkalliselle radalle ja usealle massalle | `tests/sims/fy4-8.json`: 19 testiä, mm. 200 N → $h_2 = 7{,}66$ m, suora rata 200 N → 8,37 m, 400 ja 800 kg sama $v_\text{pohja}$. | Lisätään vain yksi: 800 kg ja 200 N (massa vaikuttaa, kun vastus on mukana). |
| fy6-4: "Laske ensin" -tila puuttuu | `ennuste-1/2` → `koe-1/2` (monivalinta). Lukemat ($I_1$, $I_2$, $U_1$, $U_2$, $R$) näkyvät aina lukemarivillä ja kuvassa. | Piilotus vaatii sim.js-muutoksen (lukemarivi ja kuvan nimiöt). |
| fy5-12: pisteen P ennuste puuttuu | `ennuste-2` → `koe-1` kysyy juuri vahvistusta/heikennystä pisteessä P. $A_P$ näkyy koko ajan lukemissa. | Puuttuu vain amplitudin piilotus ennen arvausta ja numeerinen ennuste. |
| Mallirajaukset puuttuvat (fy2-8, fy7-14, fy7-16, fy8-12, fy8-16) | Kaikki viisi **on kirjoitettu** kolmella kielellä laatikkoon *Mallin oletukset* (fy7-14:n vinot säteet *Käyttöohjeessa*). fy8-16:n lukema on jo $\tfrac{1}{H_0}$, ja teoria nimeää sen Hubblen ajaksi. | Kyse on vain näkyvyydestä: laatikko on kiinni (house rule "Little text in the simulation"). |
| fy1-2: painikkeiden jäsentely | #842 ryhmitteli säätimet kolmelle riville. 390 × 844: kaikki mahtuu ja kuva tarttuu; 360 × 740: säädinalue 541 px. | Jäljellä vain kapein puhelin. |
| Mobiili: 11 simulaatiota | Sama joukko kuin työjonon 10 "tyyppi D" (fy6-5, 6, 9, 12, 13, 14; B 250 (15)) ja PR 4b:n "korkea kuva" (fy4-13, fy7-4). Mittaus alla. | Yhdistetään kohtaan 53, ei erillistä hanketta. |
| Jaettu ennustekomponentti `sim-embed.js`:ään | Ennusteet, lukitus, `localStorage`, *Palaa ennusteisiisi* ja kokeen taulukko ovat `templates/inquiry.js`:ssä ja `scripts/inquiry.py`:ssä. | Komponentti kuuluu sinne; `sim-embed.js`:ään tulee vain sovittimen `hide`. |

Lähtötaso (fi): kuvan korkeus / säädinalue / lukemat, px. Käytettävissä vaihepalkin (58 px) alla 682 ja 786 px.
45 %:n tarttumisraja (opettaja 17.11.2026) on 307 ja 354 px. **Yksikään 11 sivusta ei tartu.**

| Luku | 360 × 740 | kuvan osuus | 390 × 844 | kuvan osuus |
|---|---|---|---|---|
| fy4-13 | 657 / 258 / 69 | 96 % | 724 / 258 / 69 | 92 % |
| fy6-14 | 539 / 356 / 92 | 79 % | 594 / 283 / 92 | 76 % |
| fy6-9 | 529 / 283 / 159 | 78 % | 583 / 283 / 159 | 74 % |
| fy8-3 | 517 / 331 / 92 | 76 % | 570 / 306 / 92 | 73 % |
| fy6-13 | 510 / 308 / 137 | 75 % | 562 / 283 / 92 | 72 % |
| fy7-4 | 500 / 210 / 46 | 73 % | 551 / 210 / 46 | 70 % |
| fy5-7 | 480 / 283 / 114 | 70 % | 529 / 235 / 114 | 67 % |
| fy6-12, fy5-9 | 475 / 258–331 / 69–114 | 70 % | 524 / 258–331 / 69–114 | 67 % |
| fy6-5 | 473 / 429 / 114 | 69 % | 522 / 356 / 92 | 66 % |
| fy6-6 | 323 / 331 / 114 | 47 % | 356 / 331 / 114 | 45,3 % |
| fy1-2 (vertailu) | 196 / 541 / 159 | 29 %, tarttuu | 216 / 447 / 114 | 27 %, tarttuu |

## 2. P0: ennuste ja mittaus samaan kokeeseen

**Suositus: yksi jaettu komponentti**, kokeen (`experiment`) uusi valinnainen kenttä `predict`. Perustelut: (1) lukitus,
tallennus, *Ennustit …* -rivi ja taulukko ovat jo `inquiry.js`:ssä, joten uutta koodia tulee vähän; (2) kolme erillistä
toteutusta toisi käyttöliittymätekstit ja tilan kolmeen `sim.js`:ään ja kolmet testit; (3) muut luvut (P2 ja 69 muuta)
saavat saman pelkällä `inquiry.json`-muutoksella. Hinta: jaettu PR ajetaan yksin ja yhdistetään ensin.

```json
{ "id": "exp-2", "type": "experiment", "initial": {"h1": 10, "m": "400", "rata": "kaari", "F": 0},
  "locked": ["h1", "m", "rata"], "vary": "F", "measure": ["s", "h2", "dEm"],
  "predict": { "key": "h2", "at": {"F": 200}, "unit": "m", "tolerance": 0.05, "abs": 0.1, "hide": false,
               "prompt": "Laske ennen ajoa: kuinka korkealle vaunu nousee vastarinteellä, kun $F_\\text{vast} = 200\\,\\text{N}$?" } }
```

- `key` on yksi `measure`-avaimista. `at` asettaa muutettavan suureen arvon ennustetta varten (*Aseta alkutila* tekee sen).
- Kulku: *Aseta alkutila* → lukukenttä (desimaalipilkku tai -piste, sama jäsennin kuin `numeric`) → *Lukitse ennuste*.
  *Kirjaa mittaus* on pois käytöstä, kunnes ennuste on lukittu. Ensimmäisen kirjatun rivin alle tulee vertailu.
- Vertailu: `|ennuste − simState[key]| ≤ max(tolerance · |simState[key]|, abs)`; `abs` tarvitaan, kun arvo on lähellä
  nollaa (fy5-12:n solmukohta $A_P \approx 0$). Jos arvo on `null` (fy4-8 ennen ajon loppua), toimii nykyinen "anna simulaation pyöriä".
  Ei pisteitä, ei tallennusta palvelimelle; ennuste säilyy `localStorage`ssa kuten muutkin ja näkyy *Palaa ennusteisiisi* -kohdassa.
- `hide: true`: `inquiry.js` kutsuu `simAdapter.hide([key], true)` alkutilassa ja `false` lukituksen jälkeen. Sovitin saa
  uuden valinnaisen kyvyn `hide` (`sim-embed.js`, `capabilities.hide`); simulaatio näyttää lukemarivillä ja kuvan nimiössä
  arvon tilalla "?". `window.simState` ei muutu, joten `tests/sims/*.json` pysyvät. Validointi: `hide: true` ilman
  sovittimen kykyä on `test_inquiry.py <id>`:n virhe.
- Kolme lukua: **fy4-8** `predict` nykyiseen `exp-2`:een (`hide` ei tarvita, $h_2$ on tyhjä ajoon asti; +1 sim-testi).
  **fy6-4** uusi valinnainen koe "Laske ensin" (`optional: true`): rinnankytkentä, `key: "I2mA"`, `hide: true`; sim.js piilottaa
  $I_2$:n lukemista ja kuvasta. **fy5-12** uusi valinnainen koe: `key: "AP"`, `at: {"x": 3}`, `hide: true`, `abs: 0.2`.
- Uudet käyttöliittymätekstit (hyväksyttäväksi; fi-easy sama kuin fi, ellei katselmointi muuta):

| avain | fi | en |
|---|---|---|
| `predict_label` | Ennusteesi | Your prediction |
| `predict_commit` | Lukitse ennuste | Lock prediction |
| `predict_first` | Kirjoita ja lukitse ensin ennusteesi. | First write and lock your prediction. |
| `predict_result` | Ennustit {{p}}. Simulaatio antaa {{s}}. Ero {{d}}. | You predicted {{p}}. The simulation gives {{s}}. Difference {{d}}. |
| `predict_close` | Ennusteesi on lähellä mallin arvoa. | Your prediction is close to the model value. |
| `predict_far` | Ennuste ja mallin arvo eroavat. Etsi syy ennen seuraavaa mittausta. | The prediction and the model value differ. Find the reason before the next measurement. |
| `predict_hidden` | piilossa, kunnes lukitset ennusteen | hidden until you lock your prediction |

Testit: `test_inquiry.py` (ilman id:tä) saa tapaukset: kirjaus estetty ennen lukitusta, pilkku ja virheellinen syöte,
vertailu rajan molemmin puolin, `abs` nollan lähellä, `hide` päälle ja pois, uudelleenlataus säilyttää ennusteen, 360 px.

## 3. Mobiilimittaus

Uusi `scripts/sim_mobile.py` (Playwright, CI:n kontti; malli `test_inquiry.py` `stick_checks`): 12 sivua (11 + fy1-2)
× 360 × 740 ja 390 × 844 × fi, en, fi-easy (nimiöiden pituus muuttaa säädinalueen korkeutta). Tulos `docs/audits/53-mobiili/mittaus.tsv`
ja kuvat vain suomeksi: 12 sivua × 2 kokoa, ennen ja jälkeen rinnakkain (48 ruutua, 24 kuvatiedostoa).

| Mittari | Kynnys |
|---|---|
| M1 kuvan korkeus / (ikkuna − vaihepalkki) | ≤ 0,45, eli `sim-fits` ja kuva tarttuu (nykyinen sääntö, ei uutta rajaa) |
| M2 kuva tarttuneena ja kokeen `vary`-säädin vieritetty näkyviin: säädin ja lukemien lihavoitu päärivi kokonaan ikkunassa kuvan alla | tosi molemmilla ko'oilla ja kolmella kielellä |
| M3 ei vaakavieritystä; kuvan tekstit ≥ 11 px; kosketuskohteet ≥ 40 px | kuten nykyiset tarkistukset |
| M4 työpöytä 1280 × 800: canvasin kuva sama ennen ja jälkeen (pikselivertailu) | ei eroa |

Keinot luvuittain (vain `sim.js`:n kapea asettelu, `narrow`): pieni ylitys (fy6-6, 16 px) hoidetaan tiivistämällä;
kahden päällekkäisen paneelin kuvissa puhelimella näkyy pääpaneeli ja toinen avataan vaihtopainikkeesta. Säätimiä ei
piiloteta. Vaihtopainike tehdään kerran jaettuna apuna `sim-embed.js`:ään (tekstit kohdassa 6.3 hyväksyttäväksi).
Kunkin luvun työ pysähtyy opettajan kuvahyväksyntään (ennen/jälkeen), kuten kohdissa 10 ja 51.
fy1-2: 360 px:llä 14 painiketta tiiviimpään ruudukkoon; painikkeita ei poisteta eikä piiloteta.

## 4. Mallirajausten näkyvät tekstit (EI lisätty sivustoon; hyväksyttäväksi)

Ehdotus: kuvan alla jo oleva yhden rivin seliterivi (`lang/<kieli>.json` `sims.<id>.selite`, enintään 15 sanaa,
`lint_lesson.py`) vaihdetaan rajaukseen. Uutta elementtiä ei tule. Tämä yhdistetään kohtaan 53 (toistuvien seliterivien
poisto): rivi, joka toistaa Käyttöohjetta, korvataan rivillä, joka kertoo mallin rajan. fy8-12:ssa riviä ei nyt ole
(lisätään sim.js:ään). Tekijä tarkistaa, että poistuva virke on Käyttöohjeessa; muuten se jää ja rajaus tulee lyhyempänä.

| Luku | fi | en | fi-easy |
|---|---|---|---|
| fy2-8 | Lämpötilat ovat pyöristettyjä lähdearvoja, eivät simulaation laskemia. Keltainen on auringon säteilyä, punainen lämpösäteilyä. | Temperatures are rounded source values, not calculated here. Yellow: solar radiation, red: thermal radiation. | Simulaatio ei laske lämpötiloja. Ne ovat pyöristettyjä lähdearvoja. Keltainen on auringon säteilyä, punainen lämpösäteilyä. |
| fy7-14 | Säteet on piirretty vinoon, jotta ne erottuvat. Malli laskee kohtisuoran tulon. Kalvon paksuus on suurennettu. | Rays are drawn slanted for clarity; the model calculates normal incidence. Film thickness is exaggerated. | Säteet on piirretty vinoon, jotta ne erottuvat. Malli laskee kohtisuoran tulon. Kalvon paksuus on suurennettu. |
| fy7-16 | Vastaanotinkäämiä ei ole kytketty kuormaan: lukema on sen jännite, ei latausteho. | The receiver coil has no load: the reading is its voltage, not the charging power. | Vastaanotinkäämiä ei ole kytketty kuormaan. Lukema on käämin jännite. Se ei ole latausteho. |
| fy8-12 | Gammasäteilyn energia on aina $662\,\text{keV}$ (cesium-137). Lukemat ovat mallin arvoja, eivät mittauksia. | Gamma energy is always $662\,\text{keV}$ (caesium-137). Readings are model values, not measurements. | Gammasäteilyn energia on aina $662\,\text{keV}$ (cesium-137). Lukemat ovat mallin arvoja. Ne eivät ole mittauksia. |
| fy8-16 | $\tfrac{1}{H_0}$ on Hubblen aika, ei suoraan maailmankaikkeuden ikä. $v = cz$ pätee vain pienillä punasiirtymillä. | $\tfrac{1}{H_0}$ is the Hubble time, not exactly the universe's age. $v = cz$: small redshifts only. | $\tfrac{1}{H_0}$ on Hubblen aika. Se ei ole suoraan maailmankaikkeuden ikä. $v = cz$ pätee vain pienillä punasiirtymillä. |

Jo tehty, ei kosketa: *Mallin oletukset* -laatikoiden tekstit (kaikki viisi rajausta), fy7-14:n lyhyt johdanto
("kohtisuoraan"), fy8-16:n lukema $\tfrac{1}{H_0}$. Kohdan 53 omat osat (fy3-8 Tauko/Jatka, fy6-12 ja fy6-14 seliterivi pois) ennallaan.

## 5. PR-jako

Jaetut yksin ja ensin (root CLAUDE.md sääntö 3). Kurssi-PR:t koskevat `lang/*.json`:ssa vain omia `sims.<id>`-avaimiaan
(kuten #842–#940), joten ne yhdistetään yksi kerrallaan `main` haarassa. `inquiry.json`- ja sim-muutos vanhentaa luvun
katselmoinnit kolmella kielellä; tehtäväsarjat kulkevat `carry`-reittiä.

| # | Sisältö | Tiedostot | Malli | Työ |
|---|---|---|---|---|
| 1 | **Jaettu, yksin:** `predict`, sovittimen `hide`, tekstit, testit, `docs/inquiry.md`; pilotti fy4-8 (fi, en, fi-easy) ja kuvat | `inquiry.py`, `inquiry.js`, `sim-embed.js`, `site.css`, `lang/`, `test_inquiry.py`, FY4/fy4-8 | Fable (B 271) | 1 päivä + katselmoinnit |
| 2 | **Jaettu, yksin, PR 1:n jälkeen:** `sim_mobile.py`, lähtötason kuvat, paneelin vaihtopainike; pilotit fy6-6 (tiivistys) ja fy4-13 (vaihto); pysähdys kuvahyväksyntään | `scripts/`, `sim-embed.js`, `lang/`, CI (raportoiva), 2 sim.js | Sonnet | 1 päivä |
| 3 | FY6: fy6-4 "Laske ensin"; fy6-5, 9, 12, 13, 14 mobiili; 53: fy6-12 ja fy6-14 seliterivi | FY6 | Sonnet | 1 päivä |
| 4 | FY5: fy5-12 ennuste ja piilotus; fy5-7, fy5-9 mobiili | FY5 | Sonnet | ½ päivää |
| 5 | FY7: fy7-4 mobiili; fy7-14 ja fy7-16 seliterivi | FY7 | Sonnet | ½ päivää |
| 6 | FY8: fy8-3 mobiili; fy8-12 ja fy8-16 seliterivi | FY8 | Sonnet | ½ päivää |
| 7 | FY2: fy2-8 seliterivi. FY1: fy1-2 360 px. FY3 (53): fy3-8 Tauko/Jatka | kolme pientä PR:ää | Sonnet | ¼ päivää kukin |
| 8 | `sim_mobile.py` CI:ssä pakottavaksi 12 sivulle, kun 3–7 on yhdistetty | `.github/workflows/` | Sonnet | pieni, yksin |

PR 3–7 rinnakkain (eri kurssit, enintään viisi tekijää, B 196). Arvio: PR 1 ja 2 kaksi työpäivää peräkkäin, PR 3–7
yksi päivä rinnakkain, yhteensä noin kolme työpäivää ilman hyväksyntöjen odotusta. P2 (fy5-1, fy5-3, fy2-4, fy3-5,
fy3-9, fy4-10, fy8-7, fy8-14): ei työtä ennen opiskelijatestiä.

## 6. Päätettävät asiat (suositus ensin)

1. **P0:n muoto.** (a) Jaettu numeerinen `predict`: fy4-8:ssa nykyiseen kokeeseen `exp-2`, fy6-4:ssä ja fy5-12:ssa uusi
   valinnainen koe, jossa lukema on piilossa. (b) Kaikki kolme valinnaisina. (c) Ei numeerista kenttää.
   Samalla: hyväksytäänkö, että kolmen luvun katselmoinnit vanhenevat kolmella kielellä?
2. **P0:n käyttöliittymätekstit** (kohdan 2 taulukko, 7 avainta). (a) Hyväksy sellaisinaan. (b) Muutokset.
3. **Mobiilin tavoite ja keino.** (a) M1–M4, raja 45 % ennallaan; toissijainen paneeli puhelimella vaihtopainikkeen
   taakse, tekstit "Kuva" / "Kuvaaja" (en "Picture" / "Graph"; luvun oma nimi, jos paneeli ei ole kuvaaja).
   (b) Paneelit madalletaan, kaikki näkyvissä, 45 % ei aina täyty. (c) Vain mittaus ja kuvat, päätös niiden perusteella.
4. **Mallirajaukset.** (a) Seliterivi vaihdetaan kohdan 4 teksteihin. (b) *Mallin oletukset* auki näissä viidessä.
   (c) Ei muutosta. Jos (a): hyväksytäänkö 15 tekstiä sellaisinaan?
5. **Laajuus ja mallit.** (a) P0 ja P1 nyt, P2 ei ennen opiskelijatestiä; PR 1 Fablella, muut Sonnetilla. (b) Vain P0.
6. **Työjono.** (a) Koordinaattori kirjaa PR 1–8 kohdan 53 alakohdiksi (53.1–53.8). (b) Oma kohta.

Koordinaattorille lähetetty 5.12.2026 kysymykset 1, 3, 4 ja 5; vastaukset päivitetään tähän ennen PR:n valmistumista.
