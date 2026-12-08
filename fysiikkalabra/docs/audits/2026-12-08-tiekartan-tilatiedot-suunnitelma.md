# Tiekartan tilatietojen yhtenäistäminen ja strateginen kehitysnäkymä: selvitys ja suunnitelma (työjono 70.0)

Tilanne 8.12.2026 klo 08.15 (Suomen aikaa). Vain selvitys ja suunnitelma: ei koodia, skriptejä eikä workflow-muutoksia.
Mockup: `docs/audits/2026-12-08-tiekartan-strateginen-nakyma/`. Aineisto: GitHubin REST-rajapinta (`pulls?state=all`,
sivut 1–12, 1 181 PR:ää), `docs/tyojono.md`, `docs/tyojono-loki.md`, `docs/hyvaksynnat.md` (`main`, 231843fb) ja nykyinen
tiekartta (claude.ai-artifact 6BvcLbM5iSZQgvxKgLnYFY, versio 8.12.2026 klo 07.45). Kaikki ajat Suomen aikaa (EET, UTC+2),
ellei toisin sanota; GitHubin `merged_at` on UTC.

**Lyhyesti.** Nykyinen tiekartta ei ole johdettu mistään: se on käsin kirjoitettu HTML-sivu, jota ei ole repossa. Sen
tilarivit vanhenevat heti, kun PR yhdistetään; loki on laskettu käsin ja siinä on virheitä (kohta 2). Ehdotus: yksi
generoitu tiekartta, jonka lähteet ovat GitHub (PR:n tekninen tila), `hyvaksynnat.md` (opettajan päätökset) ja
`tyojono.md` (kokonaisuudet, vaiheet, järjestys, riippuvuudet), yksi pieni skripti ja yksi `check`-komento. Mitään uutta
projektinhallintajärjestelmää ei tarvita.

## 1. Nykyinen toteutus

### 1.1 Missä tiedot syntyvät ja kuka ylläpitää

| Tieto | Missä | Kuka kirjoittaa | Muoto |
|---|---|---|---|
| Avoin työ ja varaus | `docs/tyojono.md` (436 riviä, 57 numeroitua kohtaa) | tekijä (`Varattu: <haara>`, ensimmäinen commit) ja koordinaattori | vapaa teksti; kohdan numero `N` tai `N.k`, ei koneluettavaa tilaa |
| Valmis työ | `docs/tyojono-loki.md` (916 riviä) | se PR, joka viimeistelee kohdan | otsikko `### [loki] N. …` tai `## N.k …`, vapaa teksti |
| Opettajan päätökset | `docs/hyvaksynnat.md` (1 349 riviä, B 1–322) | vain koordinaattori, vain opettajan sanat | taulukot `\| # \| PR \| kohde \| mitä hyväksytään \|`; sarake PR voi olla `—` |
| PR:n tekninen tila | GitHub | GitHub | `state`, `draft`, `merged_at`, `closed_at`, tarkistukset |
| Suunnitelman kuvat | `docs/audits/<pvm>-<aihe>.md` | tekijä | vapaa md |
| Järjestys | `docs/ROADMAP.md` (84 riviä) | koordinaattori | **jäätynyt 13.11.2026:** "State on 2026-11-13", kohdat 0–25; kohdat 26–70 puuttuvat |
| Tiekartta | claude.ai-artifact (HTML, 183 674 tavua, 1 323 riviä) | koordinaattori käsin | ei repossa; ei skriptiä, joka sen muodostaisi |

Skriptejä, joita tiekartta voisi käyttää, ei ole. `scripts/`-kansiossa ei ole yhtään tiedostoa, joka lukisi
`tyojono.md`:tä, `hyvaksynnat.md`:tä tai GitHubia (`grep tyojono scripts/*.py` löytää vain yhden kommentin). Työnkulkuja
on neljä (`.github/workflows/`): `fysiikkalabra-ci.yml` (qa, ajastettu viikkoajo su 21.00), `ruukkilabra-deploy.yml`,
`tarjoukset.yml` (päivittäin) ja `yo-linkit.yml` (viikoittain); ajastetun työnkulun malli on siis jo olemassa.
`scripts/ci_scope.py`, `scripts/check_site_removals.py` ja `scripts/reviews.py verify` ovat samanlaisia
"tiedosto vastaa totuutta" -tarkistuksia, joiden tapaa uusi tarkistus voi seurata.

### 1.2 Merkintäkäytännöt tyojono.md:ssä (main)
- `Varattu: <haara>`: 35 eri haaraa, **kaikilla on yhdistetty PR, yhtäkään ei ole auki** (haku GitHubista haaran nimellä).
  Syy on rakenteellinen: varaus tehdään haaran ensimmäisessä commitissa, joten se näkyy `main`issa vasta yhdistämisen
  jälkeen, jolloin se on jo vanhentunut. Todellinen varaus on avoin PR (juuren `CLAUDE.md` sääntö 2), ei rivi `main`issa.
- `TEHTY`: 27 mainintaa; poistamisen ja merkitsemisen käytäntö vaihtelee (osa kohdista poistetaan, osa jää "TEHTY (#NNNN)").
- Otsikon sääntö "alle 200 riviä" ei pidä: 436 riviä.
- Kohdan numero ei ole yksilöivä avain historiassa: tiekartassa suuruusluokkatehtävät ovat "(51)", työjonossa 57 (51 on
  sticky-palkki); §46:n PR-jako on "PR 4–6" mutta §69 viittaa "46.4–46.7":ään.

## 2. Ristiriidat (tarkistettu GitHubista)

**A. Tilarivi sanoo muuta kuin GitHub.**

| # | Tiekartta (8.12. klo 07.45) | GitHub |
|---|---|---|
| R1 | "#1095 (44.3 b) viimeistelyssä" | **yhdistetty** 5.12. klo 14.50 (12:50Z) |
| R2 | "Korjausluettelo (#1105) työn alla" (45a jatko) | **yhdistetty** 5.12. klo 10.53 (08:53Z) |
| R3 | "FY1-pilotti #1117 työn alla" | **suljettu yhdistämättä** 6.12. klo 17.56 (15:56Z); korvaaja #1129 **yhdistetty** 6.12. klo 17.18 (15:18Z); kohta 57.1 on tehty |
| R4 | "#1123 Etusivun kurssirivin hover … luonnos, vihreä; tarkistettava" | **suljettu yhdistämättä** 6.12. klo 17.56 (sama hetki kuin #1117) |
| R5 | "B 322 (#1178) odottaa CI:tä" | **yhdistetty** 8.12. klo 07.51 (05:51Z); sivun aikaleima on 07.45, joten rivi oli oikein hetken ja on nyt vanhentunut: sivulla ei ole rivikohtaista tietoa siitä, mihin hetkeen rivi on tosi |
| R6 | "Mittausdatan vienti: PR 0 (#1118)" riville ei merkitty yhdistetyksi | #1118 **yhdistetty** 5.12. klo 21.53; sama PR puuttuu lokista (R10) |
| R7 | Jonon rivit 1–3 arvioitu valmistuminen 6.12. klo 12.00 ja 7.12. klo 18.00 | molemmat ajat ohi sivun omalla aikaleimalla; arvioita ei ole päivitetty eikä merkitty myöhässä oleviksi |
| R8 | Jonon rivien arviot: rivi 9 → 10.12., rivi 10 → 11.12., rivi 11 → 10.12. | järjestys ei vastaa päiviä; arvioiden lähdettä ei ole |
| R9 | "(51) Suuruusluokkatehtävät" ja "(54) Päätöslistasivu" | `tyojono.md`:ssä suuruusluokka on §57 ja 54:llä ei ole omaa kohtaa (vain maininta §49:ssä); numerot ovat vanhaa suunnitelmanumerointia |

**B. Sama työ useassa osiossa.** 50.2 (itsearviointi, FY1-pilotti) on sekä "Seuraavaksi"-rivillä että jonon rivillä 1;
mittausdatan vienti sekä "Seuraavaksi"-rivillä että jonon rivillä 7; simulaatiot sekä "Sim-kehityskierros"-rivillä
(58) että jonon rivillä 5 (53); 44.3 b sekä jonon rivillä 4 että lokissa 5.12. klo 14.50. Yksi työ voi siis näkyä
samanaikaisesti sekä "työn alla"- että "valmis"-tilassa (R1, R2).

**C. Loki.**

| # | Havainto |
|---|---|
| R10 | Otsikko sanoo "1000 PR:ää"; lokissa on **1 061** riviä; GitHubissa on **1 130** yhdistettyä PR:ää. Lokista puuttuu **69** yhdistettyä PR:ää, niistä 10 joulukuulta: #1118, #1120, #1122, #1125, #1126, #1127, #1128, #1130, #1150, #1178 (lisäksi #625 16.11. ja 59 vanhaa PR:ää ennen 18.10.) |
| R11 | Päiväotsikon lukumäärä ≠ otsikon alla olevien rivien määrä: 7.12. "16" vs 20 riviä; 5.12. "27" vs 23; muut päivät täsmäävät |
| R12 | Päiväkohtaiset luvut vs GitHubin yhdistetyt PR:t Suomen päivässä: 7.12. 16 vs 18; 6.12. 24 vs 25; 5.12. 27 vs 30; 16.11. 33 vs 34; 5.10. 3 vs 5; muut 46 päivää täsmäävät |
| R13 | Kolme 8.12.:n PR:ää (#1176 klo 07.06, #1174 klo 06.08, #1162 klo 00.25) on 7.12.:n otsikon alla |

**D. Aikaleimat.** Lokin rivin ajaksi pitäisi tulla `merged_at` Suomen aikaan. Verrattuna GitHubiin 1 061 riviä jakautuu:
1 021 täsmää (±1 min), **22 näyttää UTC-ajan Suomen aikana** (kellonaika 2 h liian aikaisin: #1131–#1160 6.–7.12., esim. #1129
15.19, oikein 17.18; #1148 22.07 → oikein 00.07 7.12., eli myös päivä väärin), **8 ei täsmää kumpaankaan**
(#1174 05.08 vs 06.08; #1173 22.21 vs 22.19; #1145 ja #1147 14.03/14.04 vs 16.01; #1135 06.20 vs 08.18; #1133 04.18 vs
04.27; #1114 00.30 vs 02.23; #712 13.33 vs 14.33) ja 2 on väärän päivän alla (R13). Lokin alkupää (ennen #1114:ää) on
johdonmukaisesti Suomen aikaa (esim. #1095 14.50 oikein). Syy on todennäköisesti ajonaikainen lähde: osa riveistä
rakennettu UTC-ajasta ilman muunnosta. Sivun omaa "Tilanne"-aikaleimaa ei voi tarkistaa.

**E. Työjono `main`issa.** `Varattu`-rivit ovat kaikki vanhentuneita (kohta 1.2); `TEHTY`-merkinnät ja poistetut rivit
sekoittuvat, joten valmiiden vaiheiden määrää ei voi laskea `tyojono.md`:stä (kohta 6). `ROADMAP.md` on jäätynyt
13.11.:een ja siinä on yli kolmekymmentä kohtaa vähemmän kuin jonossa.

**F. Päätöksen tila.** Kohdan 69 päätöksen (B 323) kirjaus on avoimessa PR:ssä #1180, joten sääntö 5:n mukaan
(`main`issa oleva `hyvaksynnat.md`) päätös ei vielä "laske"; tiekartta näyttää kohdan 69 hyväksyttynä. Kohdan 69.0
rivillä lukee `TEHTY`, vaikka PR #1179 on avoin luonnos: "TEHTY" ei siis tarkoita yhdistettyä.

## 3. Ehdotettu tietomalli

### 3.1 Tilasanasto (yksi, kaikille)
Suunnitteilla · Odottaa päätöstä · Hyväksytty · Jonossa · Toteutuksessa · Katselmoinnissa · Odottaa CI:tä ·
Yhdistämisjonossa · Yhdistetty · Estynyt · Siirretty myöhemmäksi. Lisäksi arvo **tuntematon**, kun tilaa ei voi johtaa
lähteestä. Tilat ovat kahdella tasolla, ja samaa sanaa käytetään niiden eri tarkoitukseen vain, kun taulukko 3.2 sanoo niin.

### 3.2 Kokonaisuus vs PR
- **PR:n tila** kertoo yhden PR:n teknisen vaiheen: Toteutuksessa (luonnos), Odottaa CI:tä (ei luonnos, `qa` kesken),
  Katselmoinnissa (ei luonnos, `qa` vihreä, ei opettajan kirjausta), Yhdistämisjonossa (ei luonnos, `qa` vihreä ja
  kirjaus tai pysyvä hyväksyntä A on `main`issa), Yhdistetty, Suljettu (ei tilasanastossa; näytetään "suljettu yhdistämättä").
- **Kokonaisuuden tila** kertoo, missä koko hanke on, ja johdetaan sen vaiheista. Suunnitelma-, selvitys- ja
  hyväksyntä-PR:n yhdistäminen vie kokonaisuuden enintään tilaan **Hyväksytty** tai **Jonossa**, ei tilaan Yhdistetty.

### 3.3 Kenttä ja sen ensisijainen lähde

| Kenttä | Ensisijainen lähde | Varalähde / jää tuntemattomaksi kun |
|---|---|---|
| PR: numero, otsikko, luonnos, tila, `merged_at`, `closed_at`, CI | GitHub | — (GitHub on aina ensisijainen PR:n tilalle) |
| PR → vaihe | `Varattu: <haara>` (haaran nimi → PR) tai PR:n rungon ensimmäinen rivi `Kohta: N.k` | otsikon alku `N.k`; muuten PR on "ilman kohtaa" ja tarkistus huomauttaa |
| Opettajan päätös | `hyvaksynnat.md` `main`issa (B-rivi: PR-sarake, kohde) | ei B-riviä → ei päätöstä; viesti muulta istunnolta on tietoa, ei hyväksyntä (sääntö 5) |
| Kokonaisuus, sen nimi ja vaiheet | `tyojono.md`: kohdan otsikko ja alikohdat `N.k` | `Vaiheet: y` -rivi, jos y on kiinteä |
| Järjestys, riippuvuudet | `tyojono.md`: "vasta N.k:n jälkeen", "Edellyttää N.k" -muodot | riippuvuus, jota ei voi jäsentää → tuntematon |
| Tavoitepäivä, arvio, määräaika | kohta 3.5 | tyhjä = tuntematon |
| Prioriteetti P0–P3 | `hyvaksynnat.md` B-rivi; ehdotus erikseen | ei hyväksyttyä → "ehdotus" |
| Loki (yhdistetyt PR:t) | GitHub `merged_at` (Suomen aika) | — |

### 3.4 Tilan johtaminen (säännöt, järjestyksessä)
**PR:lle.** `state=closed` ja `merged_at` → Yhdistetty. `state=closed` ilman → suljettu yhdistämättä. `draft` → Toteutuksessa.
Ei luonnos ja `qa` kesken → Odottaa CI:tä. Ei luonnos, `qa` punainen tai `mergeable_state=dirty` → Estynyt. Ei luonnos, `qa`
vihreä, ei B-riviä eikä A:ta → Katselmoinnissa. Sama ja B-rivi tai A on `main`issa → Yhdistämisjonossa.

**Vaiheelle** (`N.k`). Vaiheen tila on sen PR:n tila, jos PR on olemassa. Ilman PR:ää: B-rivi + `tyojono.md`:ssä → Jonossa;
pelkkä rivi ilman B-riviä → Odottaa päätöstä (tai Suunnitteilla, jos rivissä lukee "ehdotus" tai "suunnitelma"); vaiheen
edellytys on yhdistämättä → Jonossa, ja `tiekartta` näyttää "odottaa N.k:ta". **Estynyt** vaatii kirjatun syyn
(punainen `main`, punainen `qa`, konflikti, rivissä oleva `Estynyt: <syy>`); sitä ei päätellä arvaamalla.
**Siirretty myöhemmäksi** vaatii rivin `Myöhemmin: <syy tai B-numero>`.

**Kokonaisuudelle.** Tila on se kokonaisuuden vaiheista, joka on pisimmällä avoimista: ensin Estynyt (jos kaikki muu
etenee vain sen kautta), sitten Yhdistämisjonossa, Katselmoinnissa, Odottaa CI:tä, Toteutuksessa, Jonossa, Hyväksytty,
Odottaa päätöstä, Suunnitteilla. **Yhdistetty** vain jos y on määritelty ja jokainen vaihe on Yhdistetty; jos y on
tuntematon, kokonaisuus ei voi olla Yhdistetty (se pysyy edellisessä tilassa ja näyttää "y ei tiedossa").
Esimerkit: PR `hyvaksynnat: B 322` yhdistetty → kohta 69 on korkeintaan Hyväksytty; PR #1179 (suunnitelma) yhdistetty →
69.0 Yhdistetty, kohta 69 Jonossa; `69.1` ilman PR:ää ja ilman 46:n PR 1–3:a → Jonossa, odottaa kohtaa 46.

### 3.5 Tavoitepäivä, arvioitu valmistumisaika, todellinen määräaika
Kolme eri kenttää, ei yhtä "ETA":a. Kaikki ovat tyhjiä (= tuntematon), ellei niitä ole kirjattu.

| Kenttä | Merkitys | Lähde | Esimerkki |
|---|---|---|---|
| Tavoitepäivä | päivä, jolloin opettaja haluaa tuloksen | opettajan sana, B-rivi tai työjonon rivi `Tavoite: 2027-06-30 (B 229)` | painos 2028 tulostetaan elokuussa → "elokuu 2027, vain kuukausi" |
| Arvioitu valmistumisaika | koordinaattorin arvio, ei sitoumus; vanhenee | rivi `Arvio: 2026-12-12 (koordinaattori 2026-12-08)`; ilman päivämäärää ja arvioijaa ei näytetä | nykyisen tiekartan "6.12. klo 12.00" olisi tällä säännöllä "myöhässä 2 pv" |
| Todellinen määräaika | ulkoinen tai kiinteä raja, jota ei voi siirtää | opettajan sana ja syy `Määräaika: 2027-06-01 (B …, syy)` | tulostus, lukuvuoden alku |

Arvio on aina päivämäärä + arvioija + päiväys, ja tarkistus (E13) merkitsee sen myöhässä olevaksi, kun päivä on ohi eikä
kohta ole Yhdistetty. Opettajan tavoitepäivää ei saa muuttaa arviolla. Kellonaikoja ei näytetä, ellei lähde anna niitä.

## 4. Ehdotettu automaatio pienimmällä rakenteella

**Yksi skripti `scripts/tiekartta.py`**, jossa on kolme komentoa:
1. `tiekartta.py write` hakee GitHubista `pulls?state=all` (REST, ei GraphQL; sivutus `per_page=100&page=N`; vain
   muuttuneet `since`-parametrilla tai koko lista kerran) ja lukee `tyojono.md`:n, `tyojono-loki.md`:n ja `hyvaksynnat.md`:n;
   kirjoittaa **yhden JSON-tiedoston** (`docs/tiekartta.json` tai CI-artefakti) ja `docs/tiekartta.md`:n (generoitu, ei käsin
   muokattava, kuten `figures/catalog.json`: git-ignored, CI generoi).
2. `tiekartta.py check` ajaa eheyssäännöt (kohta 5) ja palauttaa ei-nollan, kun sääntö rikkoutuu. Ei verkkoa tarvita, kun
   `--pulls pulls.json` annetaan (testit käyttävät kiinteää otosta).
3. `tiekartta.py html` tuottaa nykyisen tiekartan tyylisen sivun (tokenit, fontit ja värit tilaan) JSONista; sivu voi
   edelleen olla artifact, mutta se kirjoitetaan koneesta, ei käsin.

**Työnkulku.** Ei uutta työnkulkua. Vaihtoehto A (pienin): `check`-askel lisätään olemassa olevaan `checks-4`- tai
`checks-5`-jobiin ja ajastettu viikkoajo (su 21.00) ajaa myös `write`. Vaihtoehto B: ajastus ja `main`in push generoi
JSONin. Päivittäinen kevyt ajo (kuten `tarjoukset.yml`) on mahdollinen, mutta ei tarpeen: PR:n tila haetaan, kun
tiekartta avataan (`write` ajetaan koordinaattorin sessiossa ennen sivun julkaisua).

**Muutokset muihin tiedostoihin (vähäiset, pysyvät lyhyinä).** (a) `tyojono.md`: jokaisen kohdan otsikkoon yksi
tunniste `[K05]` kokonaisuudelle; vaiheet pysyvät `N.k`-numeroina; valmis vaihe jää jonoon yhdelle riville
`N.k TEHTY #NNNN` tai siirtyy lokiin otsikolla `### [loki] N.k`, jolloin x lasketaan lokista. (b) PR-pohja: yksi rivi
`Kohta: N.k` (valinnainen; tekijän `Varattu`-haara toimii vielä varalähteenä). (c) `CLAUDE.md` sääntö 2: yksi virke.

**Koko ja kustannus (OLETUS, ei mitattu).** OLETUS: `tiekartta.py` noin 450–600 riviä, testit `test_tiekartta.py` noin
250–350 riviä (kiinteä `pulls.json`-otos, tämän selvityksen luvuilla); `.github/workflows/`-muutos noin 10 riviä; 3 PR:ää
(1: skripti + testit + `check`, jaettu `scripts/` ja `.github/workflows/`, yksin; 2: `tyojono.md`-kokonaisuustunnisteet
ja korjatut vanhat rivit, A3-kirjanpito; 3: HTML-sivu). OLETUS: kolme Sonnet-työntekijän sessiota; ensimmäinen noin
150–250 k tokenia, muut kukin alle 100 k. Jaettu muutos (`scripts/` + `.github/workflows/`) ajetaan yksin ja
yhdistetään ensin (sääntö 3). GitHubin API-kutsuja: 12 sivua kerralla, rajan 5 000/h sisällä.

Ei rakenneta: tietokantaa, oikeaa tikettijärjestelmää, GitHub Projects -taulua, labeleita jokaiselle PR:lle, erillistä
YAML-tiedostoa kokonaisuuksille (kokonaisuus on `tyojono.md`:n otsikon tunniste).

## 5. Eheystarkistussäännöt (testattavia)

Jokainen sääntö on yksi testi `test_tiekartta.py`:ssä: kiinteä syöte (`pulls.json` + kolme md-tiedostoa) ja odotettu
virheilmoitus. "Vika" tarkoittaa, että `check` palauttaa ei-nollan; "huomautus" tulostaa, ei estä.

| # | Sääntö | Vika / huomautus | Tämän selvityksen tapaus, jonka sääntö olisi löytänyt |
|---|---|---|---|
| E1 | PR, jonka yhdistetyksi merkitty teksti (`TEHTY`, "yhdistetty", "(#N yhdistetty)") viittaa, on `merged` GitHubissa | vika | R3 (#1117 "työn alla", suljettu) |
| E2 | Yhdistetty PR ei esiinny "avoimena" eikä "työn alla" missään tiekartan osiossa | vika | R1, R2, R5, R6 |
| E3 | Suljettu yhdistämättä oleva PR ei esiinny työn alla eikä vaiheen tekijänä; sen korvaaja on merkitty | vika | R3, R4 |
| E4 | Avoimien PR:ien joukko tiekartassa = GitHubin avoimet PR:t (ei puuttuvia, ei ylimääräisiä) | vika | R4 |
| E5 | Päiväkohtainen PR-määrä lokissa = GitHubin yhdistetyt PR:t Suomen päivässä; otsikon summa = rivit | vika | R10–R13 |
| E6 | Jokainen yhdistetty PR (päivämäärän `LOKI_ALKU` jälkeen) on lokissa tasan kerran; poikkeukset luettelossa syineen | vika | R10 (69 PR:ää) |
| E7 | Jokainen riippuvuus (`N.k`, "kohta N", `#NNNN`, `B NNN`) viittaa olemassa olevaan otsikkoon, PR:ään tai B-riviin | vika | R9, §46 "PR 4–6" vs §69 "46.4–46.7" |
| E8 | Yksi vaihe-id on tasan yhdessä tilassa; yksi `Varattu`-haara on yhdellä rivillä; yksi avoin PR kutakin vaihetta kohti, ellei rivillä lue `rinnakkain` | vika | B (kaksoisrivit) |
| E9 | Aikaleima on `merged_at` muunnettuna Europe/Helsinki-ajaksi (kesä- ja talviaika) ja päivän otsikko on sama paikallinen päivä | vika | R13, kohta 2 D (22 + 8 + 2 riviä) |
| E10 | Tila, jonka lähdettä ei ole, on "tuntematon"; prosenttimerkki ja `~`-arvio ilman päivämäärää ja arvioijaa ovat kiellettyjä tiekartan tekstikentissä | vika | R7, R8 |
| E11 | Kokonaisuus on Yhdistetty vain, kun y on määritelty ja jokainen vaihe on Yhdistetty; suunnitelma-/selvitys-/hyväksyntä-PR ei yksin siirrä kokonaisuutta yli tilan Hyväksytty/Jonossa | vika | F (69.0 "TEHTY" vs avoin PR) |
| E12 | Kokonaisuus on Hyväksytty vain, jos `main`in `hyvaksynnat.md`:ssä on B-rivi (tai pysyvä hyväksyntä A); muuten Odottaa päätöstä | vika | F (B 323, #1180) |
| E13 | Arvio tai tavoitepäivä on ohi ja kokonaisuus ei ole Yhdistetty → "myöhässä N pv" | huomautus | R7 |
| E14 | `Varattu`-rivi, jonka PR on yhdistetty tai suljettu, ilman `TEHTY`-merkintää samalla rivillä | huomautus | 35 haaraa kohdassa 1.2 |
| E15 | Hyväksytty prioriteetti muuttuu vain B-rivillä; ehdotettu prioriteetti merkitään "ehdotus" | vika | — |
| E16 | `tyojono.md` on alle 200 riviä (tai raja päivitetty päätöksellä) | huomautus | 436 riviä |

E1–E4 ja E9 olisivat estäneet suoraan ne viisi virhettä, jotka opettaja huomasi.

## 6. Strategisen näkymän tietomalli

**Tarkoitus.** Täydentää, ei korvaa: operatiivinen työjono ("mitä seuraavaksi, missä järjestyksessä") ja PR-loki ("mitä
tehtiin") pysyvät. Strateginen näkymä vastaa kysymykseen "missä kukin hanke on ja tarvitseeko se opettajaa".

**Kokonaisuus** (13 kpl, mockupissa; id `K01`–`K13` otsikon tunnisteena `tyojono.md`:ssä):

| Kenttä | Lähde | Huomio |
|---|---|---|
| id, nimi | `tyojono.md` otsikon tunniste | |
| Tavoite yhdellä virkkeellä | `tyojono.md` otsikon alla ensimmäinen virke tai `Tavoite:`-rivi | ei keksitä; puuttuu → tuntematon |
| Pedagoginen hyöty | sama kohta, `Hyöty:`-rivi | tuntematon, jos ei kirjattu |
| Nykyinen vaihe | johdettu vaiheiden tiloista (3.4) | |
| Valmistuneet osat | `x/y vaihetta`, x = Yhdistetty-vaiheet, y = määritellyt vaiheet | ei prosentteja |
| Seuraava konkreettinen toimenpide | ensimmäinen vaihe, jonka tila on Jonossa tai Toteutuksessa ja jonka edellytykset on yhdistetty | |
| Riippuvuudet | `tyojono.md` "vasta N.k:n jälkeen" | jäsentämätön → tuntematon |
| Opettajan päätös tarvitaan | kyllä, jos vaiheella on avoin kysymys (`Odottaa päätöstä`) tai PR vaatii B-rivin (uusi teksti, kuva, jaettu muutos kuvineen) | muuten "ei nyt" |
| Hyväksymiskriteerit | `tyojono.md`: "hyväksymiskriteerit" -rivi tai suunnitelma-dokumentin kohta | puuttuu → tuntematon |
| Prioriteetti | P0–P3: **hyväksytty** vain B-rivistä; muuten "ehdotus" | P0 vain dokumentoidusta todellisesta kriittisestä virheestä; oletuksena ei avoimia sisältövirheitä |

**x/y johtaminen työjonosta.** Vaihe on `tyojono.md`:n tai lokin alikohta `N.k` (`50.1`–`50.12`; `69.0`–`69.6e`). y = kohdan
alikohtien lukumäärä (ryhmä "50.4–50.10" laajennetaan 7:ksi; "69.5a–g" on 7), x = ne, joiden PR on yhdistetty. Kolme rajaa:
(1) jos kohdalla ei ole numeroituja alikohtia (esim. §25, §14), y on tuntematon, ei 1; (2) avoin ryhmä "44.5– suunnitelman
mukaan" ei anna lukua y: näytetään "y ei tiedossa"; (3) jos vaiheiden määrä muuttuu, muutos kirjataan `Vaiheet:`-riville
päivämäärineen, jotta x/y ei hypi huomaamatta. Koska valmis alikohta poistetaan jonosta, x luetaan lokista; siksi
lokin otsikon pitää olla `N.k`-tasolla (nyt vain osa on).

Esimerkkilukuja (tarkistettu jonosta ja GitHubista): itsearviointi (§50) 1/12 (50.1 #1110); mittausdatan vienti (§52) 1/4
(52.0 #1118); simulaatioiden pedagoginen auditointi (§53) 1/8 (53.1 #1132); suuruusluokkatehtävät (§57) 1/7 (57.1
#1129); FY9:n tehtäväpankki (§69) 0/17 (69.0 on avoimessa PR:ssä #1179). Yksikään luku ei ole prosentti.

## 7. Mockup

`docs/audits/2026-12-08-tiekartan-strateginen-nakyma/`: `mockup.html` ja kuvat `mockup-1280.png`, `mockup-360.png`.
Kolmetoista riviä, kukin yksi rivi (kapealla näytöllä pino): tilasana (ainoa väri), nimi, x/y, seuraava toimenpide,
prioriteetti (ehdotus), opettajan päätös tarvitaan. Avattava rivi näyttää loput kentät. Tiedot ovat `tyojono.md`:stä,
`hyvaksynnat.md`:stä ja GitHubista; tuntematon kenttä on "ei tiedossa". Kolmas ehdotettu pilotti-kokonaisuus K13 on
merkitty "ehdotus, ei hyväksytty".

Ehdotetut pilotit (K13; **eivät ole hyväksyttyjä**): opiskelijapilotti yhdellä kurssilla, käyttäjäpalaute ilman
kerättyä oppilastietoa, pedagogisen vaikuttavuuden arviointi opettajan omin mittarein. Rajaus: `fysiikkalabra/CLAUDE.md`
"Never": ei seurantaa, ei kirjautumisia, ei lomakkeita, jotka keräävät oppilastietoa. Palaute- ja vaikuttavuusmenetelmän
on siis oltava opettajan paperilla tai kokouksessa tekemä, ei sivustolla.

## 8. Päätökset (opettaja 2026-12-08)
Opettaja hyväksyi suunnitelman: kysymykset 1–8 suositusten mukaan, kokonaisuustason prioriteetit ehdotuksena P1–P3 (ei P0).
Kirjaus: `docs/hyvaksynnat.md` **B 325** (`main`issa). Toteutus 70.1–70.3 on työjonossa kohdan 4 mukaan (kolme jaettua PR:ää,
yksi kerrallaan); 70.4 (changelog-sivu) on siirretty myöhemmäksi, **B 326** (opettaja: "noh laita muistiin, ei ole nyt
ajankohtaista"). Alla olevat kysymykset ja suositukset ovat päätöshetken (8.12.2026 klo 08.15) tekstiä.

## 8a. Kysymykset opettajalle (suositus ensin)

1. **Hyväksytäänkö suunta: yksi generoitu tiekartta kolmesta lähteestä (GitHub, `hyvaksynnat.md`, `tyojono.md`)?**
   Suositus: kyllä; toteutus kolmena PR:nä (kohta 4), ensin `check` ilman muuta muutosta.
2. **Sanotaanko `Kohta: N.k` PR:n runkoon pakolliseksi?** Suositus: ei pakolliseksi; `Varattu`-haara ja otsikon alku
   riittävät, ja puuttuvasta tulee huomautus, ei vika.
3. **Tilasanasto: hyväksytäänkö 11 tilaa sellaisenaan, ja että suunnitelma-/hyväksyntä-PR:n yhdistäminen ei tee
   kokonaisuudesta Yhdistettyä?** Suositus: kyllä.
4. **Prioriteetit.** Hyväksyttyjä kokonaisuuskohtaisia P0–P3-merkintöjä ei ole (FY9:n §44:ssä on P0–P2 kohtakohtaisesti).
   Suositus: ehdotus P1 (K01–K05, K08), P2 (K09–K11), P3 (K06, K12), K07 = P2; P0 ei yhdellekään (ei dokumentoitua
   kriittistä virhettä). Hyväksytäänkö B-rivillä, vai jätetäänkö kaikki "ehdotus"-merkinnälle?
5. **Tavoitepäivä ja todellinen määräaika:** annetaanko ne vain sinulta (B-rivi)? Suositus: kyllä; koordinaattorin arvio
   merkitään aina arvioksi, päivämäärällä ja arvioijalla.
6. **Vanha tiekartta.** Suositus: pidetään artifact-sivu mutta merkitään siihen "käsin, ei lähdettä" ja siirrytään
   generoituun sivuun ensimmäisen `write`:n jälkeen; `ROADMAP.md` päivitetään tai poistetaan (jäätynyt 13.11.).
7. **Pilotit (K13):** tehdäänkö niistä erillinen päätös ja missä muodossa (ilman sivustolla kerättyä oppilastietoa)?
   Suositus: ei vielä; ensin yksi A4-ehdotus opettajalle, päätös sen jälkeen.
8. **Lokin korjaus:** korjataanko 69 puuttuvaa PR:ää, 22 UTC-aikaa ja päivälaskurit nykyiseen artifactiin heti käsin,
   vai odotetaanko generoitua sivua? Suositus: odotetaan; korjaa kerran koneella.
