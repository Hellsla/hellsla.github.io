# FY14 quality audit (vain raportti) — 2026-11-30

`/quality-audit` ilman `--fix`-valitsinta. Vain tämä raportti ja katselmoijien raakaraportit (`2026-11-30-fy14-quality-audit/`) lisätään; sisältöä, `lang/`-tiedostoja, skriptejä tai pohjia ei muuteta. Opettaja valitsi auditoinnin koordinaattorin chatissa 2026-11-30 ("Quality audits FY10, FY14"). Korjaukset vasta opettajan luettua raportin. Malli: `2026-11-30-fy9-quality-audit.md` (PR #944).

## Rajaus (otos)
`/quality-audit` ei tue `units/`-tunnisteita kurssin auditointiin (sen taulukko tuntee oppitunnit, tutkimukset, TVT-ohjeet ja Sovella-sarjat), joten tehtiin otos: kaksi yksikköä, kolme katselmoijaa (visual & editorial ensin, sitten pedagogia ja tiede rinnakkain), kukin täytenä auditointina (nykyisiin PASS-raportteihin ei nojattu). Kieli: yksiköt on kirjoitettu englanniksi (`content/en/units/`; FY14:llä ei ole suomenkielistä versiota), raportit suomeksi, lainaukset englanniksi.

| kohde | sisältö | hash (`units.py hash --lang en`) |
|---|---|---|
| `fy14-fotoni` | Fotoni-laboratoriovierailu: valosähköinen ilmiö, e/m, kaksoisrako (150 min, kaksi tuntia) | `45015eceb9a26a91` |
| `fy14-atom-models` | Atomimallit: Rutherfordin sironta, Bohrin malli, spektriviivat | `67800f3e1f9a72ef` |

Ei otoksessa: yksikön muut 27 yksikköä (yht. 29) ja ranskankieliset `fy14-fr-*`-sivut. Rajoitteet:
- Kummallakaan yksiköllä ei ole `sovella/tasks.json`-tiedostoa (deterministinen tarkistus: "No such file"). Sovella-vaihetta ja tehtäviä arvioitiin siksi `inquiry.json`:n omina vaiheina; itsenäistä moduulin lopun tehtäväsarjaa ei ole arvioitavana.
- Visuaalinen katselmoija ei avannut yhtäkään contact-sheet-kuvaa erikseen. Täysikokoisina avattuja capture-kuvia: `fy14-fotoni` 25, `fy14-atom-models` 18. Avaamatta jäi mm. fotonin `tutki-390-3/6/9/10`, `sovella-390-5…10`, `sovella-1280-1/4…8`, `tarkista-*`, `teacher-*`; atom-modelsin `herata-*`, `intro-*`, `selita-390-1/4/5`, `tarkista-*`, `teacher-*`. Sovella-ratkaisuja avattuna katsottiin vain esimerkeistä 2 (fotoni) ja 1–2 (atom-models).
- Pedagogia- ja tiedekatselmoijat arvioivat kuvat vain tekstinä; kuvien kelpoisuus on visuaalisen katselmoijan arvio.
- `reviews.py hash` ei tunne yksiköitä; hash on `units.py hash`.

## Edellytykset
- **Avoimet PR:t** (2026-11-30): #947, #941, #940, #938, #937, #936, #935, #933. **#941** (8l-b: fy14-fotoni en "Example data:" pois) ja **#933** (5d: tähderivien mittaus, mm. FY14) voivat koskea samoja tiedostoja kuin tämän raportin löydökset fotonista; tämä audit arvioi `mainin` nykytilan (`dd0ef725`).
- **`main`-CI**: viimeisin `fysiikkalabra-ci`-ajo `mainissa` oli tarkistettaessa kesken (edellinen onnistui). Ei punainen `main`.
- **Deterministiset tarkistukset**: `units.py` ok (77 yksikköä), kaappaukset otettu (`fy14-fotoni` 87, `fy14-atom-models` 54). Nykyiset PASS-katselmoinnit olivat voimassa molemmille yksiköille ennen auditointia.

## Tulos

| kohde | visual & editorial | pedagogia | tiede |
|---|---|---|---|
| fy14-fotoni | **FAIL** (1 Major) | PASS (3 Major) | **FAIL** (1 Major) |
| fy14-atom-models | PASS | PASS (2 Major) | **FAIL** (1 Major) |

Huom.: katselmoija antoi pedagogiaraportille PASS, vaikka siinä on Major-löydöksiä; audit-FAIL ei poista sisältöä julkaisusta eikä ole portin raportti (se ei koskaan korvaa julkaisevaa PASSia).

Löydökset: **Critical 0 · Major 8 · Minor 25** (kahden katselmoijan samat löydökset lasketaan kummankin kohdalla).

### Pisteet (1–5, vain annetut)
| kohde | katselmoija | pisteet |
|---|---|---|
| fy14-fotoni | visual | kuvat 3, typografia 4, suomi/englanti 4, saavutettavuus 4 |
| fy14-fotoni | pedagogia | dim 2 = 4, dim 3 = 4, dim 4 = 3, dim 5 = 3, dim 6 = 4, dim 10 = 4 |
| fy14-fotoni | tiede | dim 1 = 3, dim 6 = 4 |
| fy14-atom-models | visual | kuvat 4, typografia 4, kieli 4, saavutettavuus 4 |
| fy14-atom-models | pedagogia | dim 2 = 4, dim 3 = 4, dim 4 = 3, dim 5 = 3, dim 6 = 3, dim 10 = 4 |
| fy14-atom-models | tiede | dim 1 = 3, dim 6 = 4 |

## Critical
Ei löytynyt.

## Major

### fy14-fotoni
1. **Tiede: check-3:n oikea vaihtoehto on ristiriidassa yksikön oman teorian kanssa** (`inquiry.json` check-3). Oikea vaihtoehto "${(405 \pm 16)}$ counts in $10\ \text{s}$, the mean" antaa puolet vaihteluvälistä keskiarvon epävarmuutena. *Planning*-osio sanoo: "It is not the uncertainty of the mean, which is smaller". Uudelleenlasku: yhden lukeman hajonta s = 12,3; keskiarvon epävarmuus s/√5 ≈ 5,5 (Poisson ≈ 9). Korjaus: "mean 405 counts; single counts spread by about ±16" ja palautteeseen lause, että keskiarvon epävarmuus on pienempi (≈ 16/√5 ≈ 7).
2. **Visual: työstetyn esimerkin kuvaaja `fit` heikko** (`unit.md` Worked example; kaappaukset `sovella-390-2`, `sovella-1280-2`). (a) Akselit katkaistu merkitsemättä (x alkaa noin 4:stä, y noin 0,3:sta); (b) sovitettu suora jatkuu datan (4,80–7,40) ulkopuolelle yhtenäisenä, joten ekstrapolaatio ei eroa interpolaatiosta; (c) analyysin leikkauskohta b = −1,34 V ja W ≈ 1,34 eV ei näy kuvassa; (d) teksti "fit: slope = …" ja "example data" ovat kuvaajan sisällä ruudukon päällä, ja kuva on pieni. Korjaus: suora vain datan välille ja jatko katkoviivalla y-akselille tai akselikatko merkitty; selitteet ulos; kuva suuremmaksi.
3. **Pedagogia: `own-data` toistaa työstetyn esimerkin.** Tehtävä sallii varaksi "the example table above", jolloin vastaus on sivulla valmiina ja mallivastaus toistaa esimerkin luvut. Korjaus: erillinen varaaineisto tai e/m-pisteiden sovitus (2U vs B²r²).
4. **Pedagogia: `pred-peak` ei ole perusteltavissa.** Wienin vakiota ja volframin sulamispistettä (3695 K) ei anneta ennen palautetta, joten oikea vastaus ("stays in the infrared") on arvaus. Korjaus: anna Wienin laki ja sulamispiste tehtävässä tai kysy vain suunta.
5. **Pedagogia: työstetyn esimerkin yhteensopivuusväite toteutuu vasta pyöristyksen jälkeen.** Väli on 6,351 ± 0,246 eli 6,105–6,597; hyväksytty 6,626 jää sen ulkopuolelle, vasta pyöristetty ±0,3 tuo sen sisään. `k_max`/`k_min` on laskettu päätepistesuorista (keskiarvo 4,04), ei sovitetusta suorasta (3,96). Korjaus: kerro, että päätepistemenetelmä on karkea ja väli epäsymmetrinen, tai käytä pyöristämätöntä lukua ("juuri epävarmuuden rajalla").

### fy14-atom-models
6. **Tiede: `check-explain`:n mallivastaus jättää väärän kuvan fuusiosta** (B). Mallivastaus siirtää alfa–kulta-luvun (q₁q₂ = 158e², 8,3 MeV, 27 fm) kevyiden ytimien fuusioon, ja jää kuva, että fuusio vaatisi yli 8,3 MeV. Uudelleenlasku: kahdelle protonille 8,3 MeV riittäisi 0,17 fm:iin; kevyiden ytimien este 3 fm:ssä on vain noin 0,48 MeV, mikä on silti satoja kertoja kT ≈ 1,3 keV. Korjaus: lause, että hylkintä riippuu varauksista; kriteeriin 3 sama.
7. **Pedagogia: työstetty esimerkki ei ole harjoiteltavissa.** Esimerkki (lähin etäisyys, energiansäilyminen) on eri lasku kuin ainoa oppilaan laskutehtävä `blue-line` (siirtymä 5→2); `teacher.md` myöntää tämän. Korjaus: tehtävä lähimmästä etäisyydestä toiselle energialle tai ytimelle (esim. protoni vs alfa).
8. **Pedagogia: Bohrin kolmas idea (absorptio) ei ole missään tehtävässä, ennusteessa tai tarkistuksessa.** Vain `teacher.md`:n laajennus mainitsee (Auringon tummat viivat). Korjaus: yksi valinta- tai selitystehtävä (miksi 2 eV:n fotoni ei kelpaa).

## Minor

### fy14-fotoni
- Visual: yksiköt kirjoitettu `\ `-välilyönnillä eikä `\,`-ohuella välillä (`$10\ \text{s}$` vs `$0.93\,\text{V}$`); kirjoitus epäjohdonmukaista.
- Visual: Test and assess -tehtävien "e/m" ja "not exactly 6.626" ovat tavallista tekstiä, ei LaTeXia (`tarkista-390-1`).
- Visual: "After the visit" -kortin yhteenvedossa neljä riviä "You have not answered yet", mutta vain kolmella on otsikko (Prediction 4 puuttuu).
- Visual: $B = 0{,}7155\cdots$ sijoitetaan ilman välivaihetta $(4/5)^{3/2} = 0.7155$ (`sovella-390-4`).
- Visual: Worksheet-taulukoiden tyhjät rivit matalia (noin 40 px) käsinkirjoitukseen.
- Pedagogia: `em-task` ja `slit-task` valinnaisia; `slit-task` antaa kaavan tehtävätekstissä; e/m-asemalla ei oppilaan omaa sovitustehtävää.
- Pedagogia: tunti 2 (75 min) on raskas; sivulla ei ole merkintää ytimestä (`teacher.md` tunnistaa).
- Pedagogia: ennusteiden 1–4 palaute avautuu vasta käynnin jälkeen (perusteltu, mutta sitoumukset ovat auki viikkoja).
- Pedagogia: Millikan-asemalla ei ole ennustetta, tehtävää eikä tarkistusta.
- Tiede: Helmholtz-kaava pätee vain kelaparin keskipisteessä R:n etäisyydellä; ehto vain lähdeluettelossa.
- Tiede: `pred-current`-palaute "no current in the opposite direction" on ideaalinen; todellisessa fotokennossa on usein pieni käänteisvirta.
- Tiede: `report-write`:n mallivastaus luokittelee nollakohdan arvioinnin puhtaasti satunnaiseksi virheeksi; se voi olla myös systemaattinen.

### fy14-atom-models
- Visual: `scatter`-kuvion polkujen värit (punainen/sininen/oranssi) muistuttavat FY4:n voima/nopeus/kiihtyvyys-värejä, ja polut risteävät.
- Visual: `levels`-kuviossa tasot n = 3 ja n = 4 sulautuvat 390 px:llä, nimiöt luetaan vaivalla.
- Visual: alaindeksit $E_{n_\text{u}}$, $E_{n_\text{l}}$ hyvin pieniä 390 px:llä.
- Visual: Esimerkki 2 -otsikko "Example 2: Apply: which line is it?" toistaa sanan ja kaksoispisteen; kaksi kysymystä, vain toiseen kenttä.
- Visual: "Show the model answer and assessment" -nappi rivittyy 390 px:llä (jaettu komponentti; huomio koordinaattorille).
- Pedagogia: `foil-read` on vastattavissa tekstistä ilman kuvaa; `compare-spectra` ei näytä spektrejä; `blue-line`:n toleranssi (434 vs 434,2) tarkistettava; kolmas harhakäsitys sanamuodoltaan hankala; `pred-gold`:n hook paljastaa Thomsonin mallin.
- Tiede: Bohrin kolmas idea unohtaa ionisaation (yli 13,6 eV:n fotoni absorboituu).
- Tiede: `red-line`-ratkaisu sanoo "three significant figures, like hc", mutta talon säännön mukaan 1240 on neljä numeroa.
- Tiede: Bohrin laskettu aallonpituus on tyhjiössä, mitattu ilmassa (C-tason yksinkertaistus; korkeintaan huomio `teacher.md`:hen).

## Mikä piti
Tiede laski uudelleen omalla skriptillä (`recompute_fy14.py`, ei lisätty): fotonin sovite (k = 3,9644·10⁻¹⁵ V·s, h = 6,351·10⁻³⁴ J·s, −4,15 %), e/m = 1,741·10¹¹ C/kg, kaksoisraon Δy, Wien 4140 K sekä atom-modelsin kaikki siirtymät ja virhevastausten arvot, Rutherfordin d = 27,4 fm ja 8,29 MeV, tasokuvion mittakaava. Kaikki muut luvut täsmäävät. Fotonin e/m-kuvion voiman suunta on oikein; kuvioiden tekstit ovat 24–28 px.

## Kolme arvokkainta korjausta
1. `fy14-fotoni` `check-3` (keskiarvon epävarmuus) ja työstetyn esimerkin yhteensopivuusperustelu (Major 1 ja 5): yksi johdonmukainen epävarmuuskäsittely.
2. `fy14-fotoni` `fit`-kuvaaja (Major 2) ja `own-data`-varavaihtoehto (Major 3).
3. `fy14-atom-models` `check-explain`:n fuusiomalli (Major 6) sekä lähimmän etäisyyden tehtävä ja absorptiotehtävä (Major 7–8).

## Menetelmä (koordinaattorille)
Visuaaliset paketit tehtiin `review_packet.item_packet`-funktiolla pakottamalla visuaalinen tila ei-PASSiksi (scratch-skripti, ei lisätty), `units/<id>-sovella`-tunnuksella; tiede- ja pedagogiapaketit `practice.py packet units/<id> --role <r> --lang en`. Kaappaukset: `screenshot.py <id> --if-stale` (`PW_CHROMIUM` asetettu esiasennettuun selaimeen). Reitti `units/`-tunnuksille `/quality-audit`issa tekisi koko kurssin auditoinnista mahdollisen (jaettu muutos, ei tehty). Kulutus (subagentit): visual 129 k, pedagogia noin 101 k, tiede noin 138 k, yhteensä noin 370 k (ei jaettu yksiköittäin).
