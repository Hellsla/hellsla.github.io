# FY14 Road to Fusion: inventaario ja PR-jako (työjono 97.1, vain docs)

2026-12-16. Lähde: opettajan toimeksianto sanatarkasti `docs/briefs/fy14-road-to-fusion-2026-12-16.md` (16 osiota). Opettajan lupa: B 466 (kirjaus tulossa mainiin; vain 97.1). Tämä dokumentti on ainoa muutos: ei sivu-, sisältö-, kuva- eikä skriptimuutoksia. Mitään opiskelijalle näkyvää tekstiä tai kuvaa ei ole toteutettu; ne ovat alla ehdotuksia.

**Menetelmä ja rajaus.** Luettu: `local-courses.json` (FY14), `docs/FY14_PLAN.md`, `docs/fy14/` (brief, developer-brief, writing-guide, reviewer-brief, fotoni-worksheet), kaikki 29 `content/en/units/fy14-*/` (`unit.json`, `unit.md`, `inquiry.json`, `teacher.md`, `review/`), `assets/units/fy14/`, `assets/sims/fy14/`, `lessons/units/fy14-*`, FY14-auditoinnit (`docs/audits/2026-11-30…12-02-fy14-quality-audit*`). Ei rakennettu sivustoa, ei ajettu testejä eikä avattu selainta: "tila" tarkoittaa tiedostojen ja katselmointiraporttien sisältöä. Ulkoisia lähteitä (ITER, EUROfusion jne.) ei tässä PR:ssä tarkistettu; mikään kohta ei siis ole "tarkistettu" (osio 6).

---

## 1. Nykytilan inventaario

Tila: **valmis** = olemassa ja kolme katselmointia PASS; **osittain** = on, mutta toimeksianto vaatii muutoksen; **puuttuu** = ei ole.

### 1.1 Kurssin kehys

| kohta | polku | tila |
|---|---|---|
| Kurssirekisteri | `local-courses.json` → `FY14` (status `ready`, language `en`, `sessions: 16`, 10 lukua, 29 yksikköä, ★ = `optional`) | valmis; `overview` kertoo jo "8 fysiikan, 5 ranskan, 3 projektikertaa, Fotoni erikseen" ja ★ = valinnainen |
| Suunnitelma | `docs/FY14_PLAN.md` (2026-11-01; luvut 1–10, tarkistettavat faktat, rajoitukset) | valmis, mutta osin vanhentunut (kuvaa "planned"-komponentit, jotka ovat sittemmin valmiita) |
| Opettajan alkuperäinen brief ja kirjoitusohjeet | `docs/fy14/brief.md` (646 r.), `developer-brief.md`, `writing-guide.md`, `reviewer-brief.md` | valmis |
| Fotoni-työohje | `docs/fy14/fotoni-worksheet.md` (186 r.) ja yksikkö `fy14-fotoni` | valmis |
| Yksikköjärjestelmä | `scripts/units.py`, `scripts/test_unit_i18n.py`, hash `units.py hash --lang en`; kolmen katselmoijan portti | valmis |
| Kurssin etusivu (`FY14.html`, `en/FY14.html`) | rakennetaan `local-courses.json`:sta: tekijät, luvut + isot kysymykset, yksiköt, ★ | **osittain**: ei etenemispolkua, ei 8 kerran rakennetta, ei projektia, ei arviointia |
| Kielet | vain `content/en/units/` (englanti). `content/fi`, `content/fi-easy` sisältävät vain FY9-yksiköt. Kurssirekisterin kuvaus, tavoitteet ja `overview` ovat suomeksi | valmis (tarkoituksella en); fi/en-etusivun yhdenmukaisuus tarkistettava (osio 14) |
| Päätutkimuskysymys | `FY14_PLAN.md` "The central question" ja `local-courses.json` `description` | valmis; säilyy |

### 1.2 Yksiköt (29 kpl; kaikilla `unit.md`, `inquiry.json`, `teacher.md`, `review/` ja `lessons/units/<id>/figures.py`; kaikilla science/pedagogy/visual PASS)

`★` = `optional: true`. Sanat = `unit.md` (arvio). Kaikki `unit.json`:n `sources[].checked` = 2026-11-01. Jokaisessa fysiikka-, historia-, CLIL- ja explorer-yksikössä on "en français" -osio `inquiry.json`:ssa (französkielinen lause/sanasto; ks. osio 7).

| # | luku | yksikkö | ★ | laji | min | sanaa | simulaatio / fx-komponentit | tila |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | `fy14-classical-limits` | ★ | physics | 75 | 3 556 | fx order, timeline | valmis |
| 2 | 1 | `fy14-photoelectric` |  | physics | 75 | 3 076 | sim `fy14/photoelectric` | valmis |
| 3 | 1 | `fy14-atom-models` | ★ | physics | 75 | 2 661 | fx match | valmis |
| 4 | 1 | `fy14-quantum-tunnelling` | ★ | physics | 75 | n. 3 000* | fx match | valmis |
| 5 | 2 | `fy14-nucleus` |  | physics | 75 | 2 432 | fx isotopes (Isotope Builder, `data/nuclides.json`) | valmis |
| 6 | 2 | `fy14-binding-energy` | ★ | physics | 75 | 1 949 | fx binding | valmis |
| 7 | 3 | `fy14-sun-puzzle` |  | history | 75 | 1 920 | fx order | valmis |
| 8 | 3 | `fy14-fusion-reactions` |  | physics | 75 | 2 841 | fx reaction | valmis |
| 9 | 4 | `fy14-plasma` |  | physics | 75 | 2 497 | – | valmis |
| 10 | 4 | `fy14-magnetic-confinement` | ★ | physics | 75 | 2 648 | sim `fy14/magnetic` | valmis |
| 11 | 5 | `fy14-secret-fusion` |  | history | 75 | 2 782 | fx order | valmis |
| 12 | 5 | `fy14-iron-curtain` |  | clil | 75 | 2 587 | – | valmis |
| 13 | 5 | `fy14-big-machines` | ★ | history | 75 | 2 204 | fx order | valmis |
| 14 | 5 | `fy14-fusion-timeline` | ★ | explorer | 75 | 930 | fx timeline (`data/timeline.json`) | valmis |
| 15 | 6 | `fy14-confinement-concepts` | ★ | physics | 75 | 2 249 | fx match | valmis |
| 16 | 6 | `fy14-tokamak-stellarator` | ★ | physics | 75 | 1 617 | fx reactors | valmis |
| 17 | 7 | `fy14-iter-project` |  | history | 75 | 1 620 | fx timeline, order (`data/iter.json`) | valmis |
| 18 | 7 | `fy14-inside-iter` |  | physics | 75 | 2 204 | fx iter | valmis |
| 19 | 7 | `fy14-iter-video` | ★ | clil | 75 | 926 | fx video | valmis |
| 20 | 7 | `fy14-iter-media` | ★ | clil | 75 | 1 025 | – | valmis |
| 21 | 8 | `fy14-fusion-society` |  | physics | 75 | 2 337 | – | valmis |
| 22 | 8 | `fy14-fusion-debate` | ★ | clil | 75 | 2 303 | fx video | valmis |
| 23 | 8 | `fy14-global-fusion-explorer` | ★ | explorer | 75 | 969 | fx map (`data/facilities.json`) | valmis |
| 24 | 9 | `fy14-fotoni` |  | lab | **150** | 4 349 | – | valmis |
| 25–29 | 10 | `fy14-fr-bonjour`, `-nombres`, `-cafe`, `-cadarache`, `-lire` |  | french | 75 | 659–1 725 | fx say, dialogue, gapfill, match, video | valmis |

\* `unit.md` on yli 19 000 sanaa, koska tiedostossa on upotettua dataa; todellista tekstimäärää ei mitattu. 13 yksikköä on ★, 16 pakollista (10 fysiikka/historia/CLIL-ydinyksikköä + Fotoni + 5 ranskaa).

### 1.3 Muut osat

| osa | polku | tila |
|---|---|---|
| Komponentit | `assets/units/fy14/fx/` (binding, dialogue, gapfill, isotopes, iter, map, match, order, reaction, reactors, say, timeline, video), `units.js`, `units.css`, `vendor/` (Leaflet), `data/` (facilities, iter, nuclides, timeline) | valmis |
| Simulaatiot | `assets/sims/fy14/photoelectric`, `assets/sims/fy14/magnetic` (kuvaukset `strings.json`) | valmis; muut "explorerit" ovat fx-komponentteja |
| Kuvat | `assets/units/fy14/pics/` (31 tiedostoa, lisenssit `unit.json` `media`), yksikköjen SVG:t `figures.py`:stä, avauskuvat `docs/audits/img24-fy14/` | valmis; FY14-kuvien hyväksyntä: `docs/hyvaksynnat.md` rivi 238 (tummat avauskuvat tarkistetaan CI:n koko ajolla) |
| Opettajan ohjeet | `content/en/units/<id>/teacher.md` jokaisessa yksikössä (75 min jaotus, roolit, tuntisuunnitelma) | valmis |
| Kielitoteutus | Word bank, Sentence starters, malli­vastaukset: `inquiry.json`-rakenne; CER (claim–evidence–reasoning) selvästi mm. `secret-fusion`, `fusion-society`, `fusion-debate`, `iron-curtain`, `iter-video`, `fusion-timeline`, `confinement-concepts` | osittain: CER vain kuudessa–seitsemässä yksikössä; muualla muu rakenne |
| Testit/tarkistukset | `scripts/units.py check`, `test_unit_i18n.py`, `check_layout.py`/`test_inquiry.py` yksikköjen sivuille CI:ssä, `figimage`/`figcat` FY14-kuville, kolmen katselmoijan portti; FY14-auditoinnit 2026-11-30…12-02 (kolme otosta; avoimia Major-löydöksiä: ks. `docs/audits/2026-12-02-fy14-quality-audit-3.md`) | valmis. Erillisiä FY14-simulaatiotestejä ei löytynyt tästä läpikäynnistä; tarkistetaan 97.7:ssa |
| Projektityö | – | **puuttuu**: ei suunnitelmaa, tehtävänantoa tai opettajien sopimaa sisältöä (haku: project/portfolio/summit vain Geneven huippukokouksena). Lähimmät: `iter-media`, `fusion-debate`, `global-fusion-explorer` |
| Etenemispolku "Your Road to Fusion" | – | **puuttuu** |
| "Last fact-checked" -merkintä | – | **puuttuu** opiskelijalle; `unit.json` `sources[].checked` (kaikki 2026-11-01) on ainoa päivämäärä |
| Arvioinnin työversio | – | **puuttuu**; yksiköissä on pohdinta/itsearviointi (yleinen Ruukkilabra-ratkaisu) ja `fusion-debate`:ssa kriteerit |
| Moduulin lopun "Sovella" | `sovella/` ei FY14-yksiköissä | puuttuu (2026-12-02-auditoinnin Major) |

---

## 2. Toimeksiannon 16 osiota vs nykytila

Merkintä: **kattaa** = jo olemassa; **aukko** = puuttuu; **ristiriita** = nykytila vastaa toimeksiantoa vastaan.

| # | osio | nykytila | arvio |
|---|---|---|---|
| 1 | Lähtökohta (16 kertaa, 29 sivua säilyy, kantava kysymys) | `sessions: 16`, 8/5/3-jako ja Fotoni erikseen jo `overview`:ssa; kantava kysymys `description`:ssa | **kattaa**; huomio: 29 yksikköä × 75 min ei mahdu 8 fysiikkakertaan (osio 3) |
| 2 | Etenemispolku, 8 kertaa, kertakohtaiset kentät | ei; etusivulla luvut (10) ja yksikkölista | **aukko**. Lisäksi 8 kertaa ≠ 8 lukua: luvut 1 ja 5 kantavat 4 yksikköä, luku 6 kaksi ★-yksikköä |
| 3 | Pakollinen/valinnainen ristiriidat | ★-merkintä on; esitiedot `inquiry.json` `prior`-listoissa viittaavat ★-yksikköihin (ks. 2.1) | **ristiriita**: vähintään 8 pakollista yksikköä nojaa ★-yksikköön |
| 4 | Lähtötasot FY01–FY02 | yksiköissä `prior` ("earlier physics courses"); ei erillisiä tukiosuuksia eikä "Go further" -erottelua | **osittain**; tarkistus tehtävä osa kerrallaan (ks. 2.2) |
| 5 | Projektityö | ei olemassa; opettajan työversio-ehdotus on toimeksiannossa | **aukko**; ei ristiriitaa olemassa olevan suunnitelman kanssa |
| 6 | Punainen lanka "Why is fusion still so difficult?" | kantava kysymys kurssin tasolla ja luvuittain iso kysymys; yksikköjen "Pohdinta"/pohdintatehtävät ja "contribution" `inquiry.json`:ssa (esim. `big-machines`) kertovat, mitä luku lisää vastaukseen | **osittain**; ei yhtenäistä kokoavaa osuutta, ei opiskelijan keräämää vastausta |
| 7 | Ranska | 5 ranskan yksikköä (säilyvät); "en français" kaikissa muissa yksiköissä; Provence/Cadarache: `fr-cadarache` | **kattaa suurelta osin**; aukko: sanaston ja luontevuuden systemaattinen tarkistus (ei vielä tehty, ranskan opettaja) |
| 8 | CLIL | Word bank, sentence starters, malli­vastaukset, CER, kriteerit olemassa; Think–Pair–Share osissa; yksiköt 1 900–3 500 sanaa | **osittain**; CLIL-kuorman mittaus (sanojen määrä, virkepituus, uudet termit/yksikkö) tekemättä; suullinen käyttö vaihtelee |
| 9 | Fotoni | yksikkö `fy14-fotoni`: 150 min, "Before the visit … During the visit … After the visit" jo otsikoina (Stations, Planning, Worksheet, Evidence, Report); asemat: valosähköinen, e/m, kaksoisrako, hehkulanka + spektrit, Millikan | **osittain**: kolme vaihetta on tekstissä, mutta ei valittavaa/rajattavaa mittauspistenäkymää, ei erillistä mobiili- ja tulostusnäkymää; mittauspisteiden sisältöä ei ole verrattu Fotonin nykyisiin materiaaleihin (`FY14_PLAN.md`: luettu 2026-11-01) |
| 10 | Fysiikan tarkistus, Q-kaksoismerkitys | `binding-energy`: "Q-value = ... , Q = 17.6 MeV"; `fusion-reactions`: Q = 17.6 MeV; `inside-iter`: Q = P_fusion/P_heating; `inside-iter` sanoo jo, että gain ≠ sähkö | **osittain/ristiriita**: sama tunnus Q kolmessa yksikössä kahdessa merkityksessä; eksplisiittinen ero tekstissä on vain osin (luettava 97.7:ssä). Lisäksi 2.3: yksittäiset tarkistuskohteet |
| 11 | Ajantasaisuus ja lähteet | `unit.json` `sources` (title, url, checked) kaikissa; ITERin 2024-baseline tekstissä; ero "plan vs result" `iter-project`:ssa ja `iter-media`:ssa; vanhat uutiset kriittiseen lukuun (`iter-media`, `fr-lire`) | **osittain**; ei nelijakoa (demonstrated/targets/projections/commercial) opiskelijalle; kaikki lähdepäivät 2026-11-01, mutta tekstissä on myöhempiä lukuja (esim. 2025 sähkön kysyntä, fuusiosähkön osuus) → ei voi tietää, mitkä päivät pitävät |
| 12 | Arviointi | ei kurssitason arviointia | **aukko**; ei päätetä asteikkoa, painoja tai poissaoloja |
| 13 | Käyttöliittymä | Ruukkilabran yhteinen ulkoasu ja kurssisivu | **aukko** (polku, "mistä aloitan", sijainti kurssissa, projektilinkki) |
| 14 | Tekninen toteutus | rakenne, hash, CI, i18n-testit olemassa | **kattaa** menetelmän; vaatii fi/en-etusivun yhdenmukaisuuden |
| 15 | Riippumaton arviointi (7 näkökulmaa) | nykyiset 3 katselmoijaa; ei ranskan opettajaa, lukiolaista eikä saavutettavuusasiantuntijaa | **aukko** (viimeinen vaihe) |
| 16 | Loppuraportti | – | **aukko** (viimeinen vaihe) |

### 2.1 Esitietokartta: pakollinen yksikkö → ★-yksikkö (luettu `inquiry.json` `prior` ja tekstiviitteet)

| pakollinen yksikkö | nojaa ★-yksikköön | toimeksiannon kohta |
|---|---|---|
| `photoelectric` | `classical-limits` (mustan kappaleen lämpösäteily) | 1.1 |
| `nucleus` | `atom-models` (Rutherford, ydin) | – (uusi löydös) |
| `sun-puzzle` | `binding-energy` | – |
| `fusion-reactions` | `quantum-tunnelling` ja `binding-energy` | 1.4, 2.2 |
| `secret-fusion` | `magnetic-confinement` | – |
| `iter-project` | `big-machines`, `tokamak-stellarator` | – |
| `inside-iter` | `magnetic-confinement` | 4.2 |
| `fotoni` | `classical-limits`, `atom-models`, `quantum-tunnelling`, `magnetic-confinement` | 1.1, 1.3 |

Jokainen näistä on ristiriita toimeksiannon "ydinsisältö ilman valinnaisia lukuja" -vaatimukseen. Kriittisimmät: massavaje/Q (`binding-energy`) ja tunneloituminen (`quantum-tunnelling`) tarvitaan `fusion-reactions`:ssa, ja magneettinen koossapito tarvitaan `inside-iter`:ssä. `tokamak-stellarator` on ★, vaikka kuudes kerta "How does a tokamak work?" tarvitsee tokamakin. Ratkaisu ei ole ★:n poisto kaikilta (osio 3 ehdottaa rajatut "Essential background" -osat).

### 2.2 Lähtötaso FY01–FY02: tarkistuslista (ei vielä tarkistettu yksikkö kerrallaan)

Toimeksiannon kymmenestä aiheesta (energia ja teho, liikemäärä, potentiaaliero, sähkö- ja magneettikentät, ympyräliike, Doppler, sähkömagneettinen säteily, eV, u, eksponenttimuoto) tekstissä näkyy tukea vain osalle: `magnetic-confinement` ottaa ympyräliikkeen `prior`-kohtana "earlier physics courses"; `fusion-reactions` käyttää liikemäärää ja u:ta ilman tukiosaa; `photoelectric` käyttää eV:ta (todennäköisesti selitetty; tarkistettava). **Doppler** ei tässä läpikäynnissä löytynyt FY14:n ydinsisällöstä, joten se on mahdollisesti tarpeeton tarkistuskohde (97.2 varmistaa grepillä). FY1–FY2 ei kata kaikkia (sähkö- ja magneettikentät, ympyräliike kuuluvat myöhempiin kursseihin: tarkista `curriculum.json`).

### 2.3 Fysiikan huomioita lukemasta (kaikki vain huomioita, ei virhelöydöksiä; 97.7 tarkistaa)

- Q-merkintä: ks. rivi 10 yllä.
- `inside-iter`: "No magnetic fusion experiment has reached [Q=1] with real D–T" – merkitty tarkistettavaksi (JET:n 1997 ennätys ja uudemmat tulokset; ks. osio 6).
- Luvut, joiden päivämäärä/lähde on tarkistettava: ITERin kustannusarviot (`fusion-society`: 5,9 mrd € vuonna 2006; 18–22 mrd € "yhteensä"), EU:n osuus 45,6 % (`iter-project`), 2025 maailman sähkönkysynnän kasvu 2,8 % ja fuusiosähkön osuus (`fusion-society`), aikataulu 2034/2035/2039.
- Kaikki `unit.json`-lähteiden `checked` = 2026-11-01.

---

## 3. Ehdotettu kurssirakenne (sisällysluettelo; kaikki sisältö on jo olemassa, uutta ei keksitty)

Rakenne noudattaa toimeksiannon alustavaa 8 kertaa. Kahdeksan kertaa mahtuu 600 minuuttiin, mutta pakollisia fysiikka/historia/CLIL-ydinyksiköitä on 10 (750 min) ja kerroille 5 ja 7 osuu kaksi pakollista yksikköä. Siksi jokaisella kerralla on **ydinosa** (rajattu osa pakollisista yksiköistä) ja **syventävä** ★-aines. Rajaukset ovat ehdotuksia; tarkka jako vaatii 97.2:n tuntikohtaisen mittauksen.

| kerta | otsikko / tutkimuskysymys (toimeksianto) | ydin (pakollinen) | tarvittava taustaosa (uusi/rajattu, ehdotus) | syventävä (★) | Fotoni/ranska |
|---|---|---|---|---|---|
| 1 | The quantum revolution — Why did classical physics fail? | `photoelectric` | lyhyt "Essential background": musta kappale ja Planckin vakio otteena `classical-limits`:stä | `classical-limits`, `atom-models`, `quantum-tunnelling` (osittain, ks. kerta 3) | – |
| 2 | Inside the nucleus — Where does nuclear energy come from? | `nucleus` | massavaje ja Q-arvo `binding-energy`:stä ydinosaksi (lyhyt) | `binding-energy` (täysi), `atom-models` | – |
| 3 | The energy of the Sun — How can stars shine for billions of years? | `sun-puzzle`, `fusion-reactions` | tunneloituminen (tulkinta, ei laskuja) `quantum-tunnelling`:sta rajattuna | `quantum-tunnelling` (täysi) | – |
| 4 | Plasma and magnetic fields — How can we contain a star on Earth? | `plasma` | Lorentzin voima ja ympyräliike `magnetic-confinement`:stä rajattuna | `magnetic-confinement` (täysi, simulaatio) | – |
| 5 | The Cold War and the race for fusion — Can we trust our rivals' results? | `iron-curtain` (verifiointi, 1969 Culham) + `secret-fusion` ydinosa | – | `big-machines`, `fusion-timeline` | – |
| 6 | Building a fusion reactor — How does a tokamak work? | **ei pakollista yksikköä nykyisin** | `tokamak-stellarator` ydinosa (tokamak) ydinosaksi | `confinement-concepts`, `tokamak-stellarator` (täysi) | – |
| 7 | Inside ITER — What does Q = 10 actually mean? | `inside-iter` + `iter-project` ydinosa | – | `iter-video`, `iter-media` | – |
| 8 | The future of fusion — Will fusion change our energy system? | `fusion-society` | – | `fusion-debate`, `global-fusion-explorer` | – |
| Fotoni | erillinen vierailu (150 min materiaali) | `fotoni` | esitiedot: `classical-limits`, `atom-models`, `quantum-tunnelling`, `magnetic-confinement` -osat (ks. 2.1) | – | – |
| Ranska 1–5 | viisi ranskan kertaa | `fr-bonjour`, `fr-nombres`, `fr-cafe`, `fr-cadarache`, `fr-lire` | – | – | – |
| Projekti 1–3 | The European Fusion Challenge (työversio) | **uusi**; hyödyntää `iter-media`, `fusion-debate`, `global-fusion-explorer` | – | – | – |

Kommentit:
- Kerrat 1 ja 3 voivat vaatia uudelleenjärjestelyä tai jaon (kerran ensimmäinen "quantum revolution" kantaa nyt neljää yksikköä). 
- Kerta 5 vaatii päätöksen: kaksi pakollista yksikköä 75 minuutissa vai ydinosa yhdestä ja toinen kotona/valinnaisena.
- Kerta 6 on rakenteellisesti aukko: sen tarvitsema tokamak-aines on ★-yksikössä.
- Jokaisen kerran loppuun "Why is fusion still so difficult?" (osio 6): ehdotus on käyttää olemassa olevaa pohdintatehtävää/muistiinpanoa ja yhtä uutta riviä (opettajan lupa tarvitaan uuteen tekstiin).
- Alustava 29 yksikön sijoittuminen: kerrat 1–8 kattavat 23 yksikköä, `fotoni` 1, ranska 5 = 29 (yksikkö 4 `quantum-tunnelling` on kerrassa 3).

---

## 4. PR-jako ja järjestys (97.2 → 97.10)

Koko 97: **vaiheet erillisinä PR:inä, yksi tekijä kerrallaan (FY14)**. Saman kurssin PR:t peräkkäin; jaetut muutokset (`scripts/`, `templates/`, `site/site.css`, `local-courses.json`, `lang/`) yksin ja ensin (CLAUDE.md sääntö 3). `local-courses.json` on jaettu tiedosto, joten sen muutokset kuuluvat jaettuihin PR:iin. Työmääräarvio: S ≈ lyhyt tekijäsessio, M ≈ yksi tavallinen luvun kokoinen työ, L ≈ useita katselmointikierroksia.

| PR | sisältö | tyyppi | koko | edeltää | huom. |
|---|---|---|---|---|---|
| **97.2** | **Esitietokartta ja mittaus (docs):** per yksikkö 75 min jaotus, uusien tukiosien tarkka paikka, FY01–FY02-tarkistus (2.2), CLIL-kuorman mittaus (sanat/virke/termit), mitä ydinosiin rajataan | docs | M | 97.1 | pohja kaikelle; ei sivumuutoksia |
| **97.3** | **Rekisteri ja etusivun rakenne:** `local-courses.json` (8 kertaa, kertakohtaiset kentät, "Your Road to Fusion"), `build.py`-render, fi/en-yhdenmukaisuus, 360–1440 px | **jaettu** | L | 97.2 | yksin ja ensin; uudet tekstit ja kuvat opettajalle |
| 97.4 | **Pakollinen/valinnainen + tukiosat (osa 1: kerrat 1–4):** "Essential background" ja "Go further" -erottelu yksiköissä `classical-limits`, `atom-models`, `binding-energy`, `quantum-tunnelling`, `magnetic-confinement` | kurssi | L | 97.3 | kolmen katselmoijan portti, yksiköt peräkkäin |
| 97.5 | **Pakollinen/valinnainen (osa 2: kerrat 5–8):** `secret-fusion`, `iron-curtain`, `iter-project`, `inside-iter`, `tokamak-stellarator` | kurssi | L | 97.4 | |
| 97.6 | **Q_reaction / Q_plasma ja punainen lanka** (tekstimuutokset `binding-energy`, `fusion-reactions`, `inside-iter`, `iter-media`, 8 kerran kokoava "Why is fusion still so difficult?") | kurssi | M–L | 97.5 | fysiikkatarkistuksen tulokset sulautetaan |
| 97.7 | **Fysiikan ja lähteiden tarkistus** (osio 10–11): oikea ulkoinen lähteiden tarkistus, "Last fact-checked" (vain tarkistetulle), simulaatiotestit | kurssi | L | 97.6 | vain todelliset tarkistukset merkitään |
| 97.8 | **Projekti: The European Fusion Challenge** (työversio): Project 1–3, tehtävänanto, vaiheet, tuotokset, kriteerit; 30 hengen viimeinen kerta | kurssi | L | 97.7 | uusi sisältö; uudet tekstit opettajalle; ei `local-courses.json`-muutosta, ellei tarvita |
| 97.9 | **Ranska ("En français") ja CLIL:** sanaston oikeellisuus (ranskan opettajan katselmointi), CLIL-parannukset (vältä mekaanista kopiointia) | kurssi | M–L | 97.8 | |
| 97.10 | **Fotoni: kolme vaihetta** (valittavat mittauspisteet, mobiili, tulostus) | kurssi + mahdollisesti jaettu komponentti | M–L | 97.9 | Fotonin turvaohjeita ei muuteta; mittauspisteet verrataan Fotonin viralliseen aineistoon |
| 97.11 | **Arvioinnin työversio** (osaamiskuvaukset, ei asteikkoa/painoja) | docs + kurssi | M | 97.10 | |
| 97.12 | **Riippumainen arviointi ja loppuraportti** (7 näkökulmaa) | docs | M–L | 97.11 | |

Käsittelyjärjestys on sama kuin taulukon; 97.3 voisi tarvittaessa nousta ennen 97.2:ta, jos opettaja haluaa nähdä polun nopeasti, mutta silloin rakenne tehdään ilman mittausta.

---

## 5. Avoimet kysymykset opettajalle (lyhyt lista)

1. **Kaksi pakollista yksikköä yhdellä kerralla** (kerrat 5 ja 7; fysiikkaan 600 min, ydinyksiköitä 750 min): rajataanko yksiköiden osiin (ehdotus), vai siirretäänkö osa kotityöhön tai valinnaiseksi?
2. **Kerta 6 ("How does a tokamak work?")**: tarvitaanko pakollinen tokamak-osa? Ehdotus: nostetaan `tokamak-stellarator`:n tokamak-osa ydinosaksi, stellaraattori ★.
3. **Pakollisuusrajaukset:** nostetaanko massavaje/Q (`binding-energy`), tunneloituminen (tulkinta) ja Lorentzin voima pakollisiksi lyhyinä "Essential background" -osina (ehdotus), ja jäävätkö kokonaisuudet ★:ksi?
4. **Ydinosan rajaus Fotonille:** vaatiiko Fotoni vierailuun ★-yksikköjen luennan (2.1), vai riittääkö Fotoni-yksikön oma "Before the visit"?
5. **Projekti:** onko olemassa opettajien (Hellsten, Inkala) jo sopimia projektisisältöjä tai arviointitapaa? Jos ei, merkitäänkö toimeksiannon ehdotus työversioksi (kuten toimeksianto sanoo)?
6. **Tutkimusaiheet 1–8:** kaikki kahdeksan vai valittu osa; ryhmäkoko ja ryhmien lukumäärä 30 hengelle (esim. 6–8 ryhmää)?
7. **Arviointi:** riittääkö laadullinen työversio ilman asteikkoa, kuten toimeksianto sanoo? Kuka päättää ranskan osaamiskuvausten tason?
8. **Ranska ja CLIL:** kuka katselmoi (ranskan opettaja Inkala?); nykyisen "en français" -osion laajuus kaikissa fysiikkayksiköissä säilytetäänkö ennallaan?
9. **Uudet opiskelijanäkyvät tekstit** (ehdotuksia, ei toteutettu): "Your Road to Fusion" (kurssisivun osion otsikko, toimeksiannossa), "Essential background", "Go further", "En français", "Why is fusion still so difficult?" ja "Last fact-checked". Hyväksytäänkö nämä englanninkieliset otsikot sellaisenaan ja saako kurssisivu uuden osion (CLAUDE.md "General UI line")?
10. **Uudet kuvat/ikoni:** tarvitaanko FY14-teemakuva ("Road to Fusion"-polku) vai riittääkö nykyinen ulkoasu ja kurssin hero? (ehdotus: ei uutta kuvaa ennen kuin 97.3 näytetään.)
11. **B 413 -viittaus:** toimeksiannon työjonorivi viittaa "B 413":een kuvien/tekstien hyväksyntänä; `docs/hyvaksynnat.md`:n rivi 413 koskee Esityksiä (työjono 87.0). Koordinaattori tarkistaa, mikä kirjaus oli tarkoitus.

---

## 6. Fysiikan ja ITERin tarkkuus: epävarmat väitteet ja lähteet

Mitään alla olevaa ei ole tässä PR:ssä todennettu ulkoisesti. **Merkintä "tarkistettava" ≠ "väärin".** Ei lisätä "Last fact-checked" -merkintää ennen 97.7:ää (toimeksianto: ei tarkistetuksi ilman todellista lähdetarkistusta).

| väite (yksikkö) | miksi epävarma | lähdeluokka tarkistukseen |
|---|---|---|
| ITERin aikataulu 2034 / 2035 / 2039 (`iter-project`, `fusion-society`) | muuttuu; `FY14_PLAN.md` mainitsee 2024-baselinen lähteenä iter.org ja Wikipedia (2026-11-01) | ITER Organization (virallinen tavoite = *official project target*) |
| ITERin kustannus (5,9 mrd € 2006; 18–22 mrd €) (`fusion-society`) | kustannusluvut riippuvat laskentatavasta ja lähteestä; osa "arviota" | ITER Organization, EU:n lähteet |
| EU:n osuus 45,6 % (`iter-project`) | tarkista nykyinen jako | ITER Organization |
| "No magnetic fusion experiment has reached Q = 1 with D–T" (`inside-iter`) | JET:n tulokset (1997 ja uudemmat) ja tarkka Q-määritelmä | EUROfusion/UKAEA (*experimentally demonstrated*) |
| Q_plasma vs. laitoksen energiatase (`inside-iter`, `fusion-society`) | selvästi erotettava, määritelmäkohtaisesti | ITER, IAEA; tieteellinen kirjallisuus |
| Maailman sähkönkysynnän kasvu 2025 (2,8 %), fuusion osuus 0 % (`fusion-society`) | ajasidonnainen luku; lähde? | IAEA / IEA tai vastaava; merkitään vuosi |
| Kaupalliset ennusteet ja yritysten väitteet (`fusion-society`, `fusion-debate`, `iter-media`) | vaativat luokan "commercial claim" | yritysten omat julkaisut vs. vertaisarvioidut artikkelit |
| D–T-energian jako 3,5 + 14,1 MeV (`fusion-reactions`), Q = 17,6 MeV | standardi, mutta lasketaan massoista; luku sidonnainen massatauluihin | AME2020/CODATA (lähteet `unit.json`:ssa) |
| Fotoni-asemat (`fotoni`) | kaikki asemat eivät ole käytössä joka vierailulla; sisältö luettu 2026-11-01 | Helsingin yliopisto, Fotoni (virallinen aineisto) |
| Auringon pp-ketju, Bohrin malli, mustan kappaleen säteily, tunneloitumisen tulkinta | opetuksellinen yksinkertaistus; kuuluu 97.7:n tiedekatselmoijalle | `docs/physics-guardrails.md`; oppikirjat; vertaisarvioitu kirjallisuus |
| Vanhat uutiset (`iter-media`: HS 2018; `fr-lire`) | käytetään tarkoituksella lähdekritiikkiin; julkaisuajankohdan on pysyttävä selvänä | – |

Nelijako (toimeksianto 11): (1) experimentally demonstrated results, (2) official project targets, (3) scientific projections, (4) commercial claims. Ehdotus: käytetään samaa jaottelua sekä lähderivillä että 97.7:n tarkistuslistassa; opiskelijalle näkyvä muoto on opettajan päätettävä (kysymys 9).

---

## 7. Rajat ja sääntöjen noudattaminen

- Ei muutettu sivuja, sisältöä, kuvia, skriptejä eikä `tyojono.md`:tä.
- Ei lupauksia rahoituksesta, matkoista (ITER/CEA) tai opintopisteistä; ei oppilastietojen keruuta; ei uusia virallisia esitietovaatimuksia, arviointiasteikkoa, painokertoimia tai poissaoloja.
- Henkilönimet: vain `local-courses.json`:ssa jo olevat tekijät (kysymys 8) mainittu; ITER-organisaation nimeä käytetään vain lähdeluokkana.
- Yksikköjen tila on luettu tiedostoista ja raporteista; tämä PR ei ajanut `units.py check`:iä, rakennusta eikä selaintestejä.
