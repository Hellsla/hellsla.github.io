# FY3 quality audit, toinen otos (vaihe 1, vain raportti) — 2026-12-01

`/quality-audit` ilman `--fix`-valintaa, Työjono 43 (opettajan sanat "Audit + fix all courses" 30.11. ja "lisää työntekijöitä" 1.12.). Ensimmäinen otos: `2026-11-30-FY3-quality-audit.md` (PR #954: fy3-4, fy3-9, fy3-14, Sovella, koe). Tähän PR:ään tulevat vain tämä raportti, katselmoijien raakaraportit (`2026-12-01-FY3-quality-audit-2/`) ja `round.py`:n kirjoittama `review/checks.txt`; sisältö-, `lang/`-, skripti- tai mallipohjatiedostoja ei muuteta. Vaiheen 2 korjaukset (Critical ja Major) tehdään omassa PR:ssään.

## Otos
Kolme lukua kolmanneksista, joita ensimmäinen otos ei kattanut, suomeksi kokonaan; yksi luku lisäksi en- ja fi-easy-versiona. Kaikki kolme katselmoijaa ajettiin täytenä auditina (visual & editorial ensin), voimassa olevia PASS-raportteja ei käytetty.

| kohde | mitä | hash |
|---|---|---|
| `fy3-5` | Sisäenergia, lämpömäärä ja energian säilyminen (kolmannes 1) | `a8031a30849ae43f` |
| `fy3-10` | Ideaalikaasun tilanyhtälö $pV = nRT$ (kolmannes 2) | `ac57bc2c687ebeb0` |
| `fy3-12` | Lämmön siirtyminen, energiatasapaino ja ilmastonmuutos (kolmannes 3) | `78a9c896b33e0f84` |
| `fy3-10` en | sama luku englanniksi | `2f8384011b310e3d` |
| `fy3-10` fi-easy | sama luku selkosuomeksi (myös NOTES.md §12) | `8cf08d2cce01091f` |

Ei otoksessa: muut 13 lukua, fy3-5:n ja fy3-12:n en- ja fi-easy-versiot, tehtäväsarjat (`exercises/`), Sovella ja koe (ensimmäisessä otoksessa).
Rajaukset (katselmoijien ilmoittamat): visual-katselmoijat avasivat kuvat, aloituksen, teorian, simulaation ja esimerkin, mutta inquiry-vaiheet, osan tehtävätasoista ja Testaa ja arvioi -vaiheen vain osin tai kontaktiarkeista ja deterministisistä tarkistuksista. Pedagogy-katselmoijat arvioivat pääosin tekstistä (fy3-12:n pedagogy ei avannut yhtään kaappausta, fy3-5:n ja fy3-10 en:n vain yhden). Tehtäväsarjoja ei arvioitu.

## Edellytykset
- **`main` CI**: viimeisin päättynyt `fysiikkalabra-ci`-ajo `main`illa onnistui (2026-12-01 05.13 UTC); uudempi ajo oli kesken. Ei punainen `main`.
- **Avoimet PR:t** (2026-12-01): #972, #971, #970, #969, #968, #967, #966, #964, #963, #960, #958, #957, #956, #954, #951. **#966 on FY3:n avoin sisältö-PR (fy3-14 ja Sovella s3)**; se ei koske tämän otoksen lukuja (fy3-5, fy3-10, fy3-12). #954 (FY3:n ensimmäinen otos) on vain raportti.
- **Deterministiset tarkistukset** (`round.py fy3-5|fy3-10|fy3-12`, kaikki kielet): kaikissa `checks: ok`, myös `answer positions`. `round.py` päätteli, ettei katselmointeja tarvita (voimassa olevat PASS:t), joten paketit tehtiin `review_packet.py --audit` -komennolla (science, pedagogy) ja visual-paketit täyteen tilaan pakottavalla scratch-skriptillä (ei sitoutettu; sama menetelmä kuin ensimmäisessä otoksessa).

## Tulos

| kohde | visual & editorial | pedagogy | science |
|---|---|---|---|
| fy3-5 | PASS | PASS (1 Major) | PASS |
| fy3-10 | PASS | PASS | PASS |
| fy3-12 | PASS | PASS | PASS |
| fy3-10 en | PASS | PASS | **FAIL** (1 Major) |
| fy3-10 fi-easy | PASS | FAIL (1 Major, **hylätty, ks. alla**) | **FAIL** (1 Major, sama kuin en) |

Auditin FAIL ei poista sisältöä sivustolta eikä ole portin raportti.

**Löydökset: Critical 0 · Major 2 (kaksi eri löydöstä; ensimmäinen esiintyy kaikissa kielissä) · hylätty 1 · Minor: lueteltu kohteittain alla, ei yhdistetty.**

### Pisteet (1–5, vain missä katselmoija antoi)
| kohde | visual (kuvitus · typografia · suomi · saavutettavuus) | pedagogy dim 2–6 | science dim 1 · 6 |
|---|---|---|---|
| fy3-5 | 4 · 4 · 4 · 4 | 4 · 4 · 4 · 4 · 4 | 5 · 4 |
| fy3-10 | 4 · 5 · 4 · 4 | 4 · 4 · 4 · 4 · 4 | 5 · 4 |
| fy3-12 | 4 · 4 · 4 · 4 | 5 · 4 · 4 · 4 · 3 | 4 · 4 |
| fy3-10 en | 4 · 4 · 4 · 4 | 5 · 4 · 4 · 4 · 4 | 3 · 4 |
| fy3-10 fi-easy | 4 · 4 · 4 · 4 | 3 · 3 · 4 · 4 · 4 | 3 · 4 |

(Dimensioita 7–10 pisteytti vain visual-katselmoija omilla neljällä akselillaan.)

## Critical
Ei löydöksiä.

## Major
Jokaisella: kohde, todiste, ehdotettu korjaus, katselmoija.

1. **fy3-10, check-1:n palaute: paine kasvaa osumien määrän pinta-alaa kohti, ei kokonaisosumien mukana** (science, en ja fi-easy itsenäisesti; sama teksti suomeksi, joten **kaikki kielet**). `inquiry.json` check-1, oikean vaihtoehdon palaute (fi rivi 445): "kukin hiukkanen osuu seiniin useammin. Jokainen osuma painaa seinää yhtä paljon kuin ennen, joten paine kasvaa törmäystiheyden mukana", ja "hiukkaset törmäävät toisiinsa" -vaihtoehdon palaute (rivi 453): "Paine kasvaa, koska osumia on enemmän". Todiste (katselmoijien laskemat simulaation mukaan): simulaation `osumia/s` näyttää kaikkien seinien osumat yhteensä; kun tilavuus puolitetaan, osumia tulee vain noin 1,47–1,48-kertaisesti (fi-easy-katselmoija ajoi simulaation Pythonissa: 95 → 141 osumaa/s), mutta paine kaksinkertaistuu (1,00 → 2,00), koska vain sivuseinille osumat kaksinkertaistuvat. Opiskelija, joka tarkistaa palautteen simulaatiosta, näkee ristiriidan. Korjaus: "Seinän pinta-alayksikköön osuu sekunnissa kaksi kertaa enemmän hiukkasia ja jokainen osuma on yhtä voimakas, joten paine kaksinkertaistuu" ja vastaavasti rivillä 453. Vain tekstimuutos kolmessa kielitiedostossa. **Vaihe 2** (fi, en, fi-easy).
2. **fy3-5, pred-2:n oikea vaihtoehto paljastaa lain** (pedagogy; katselmoijan luokitus Major, "lievä"). Tarkistettu: oikean vaihtoehdon teksti on "Tehty työ: eristetyssä sylinterissä sisäenergia kasvaa työn verran ($\Delta U = W$), joten …" ja se on pisin vaihtoehto; ennuste ei vaadi päättelyä. Lieventävää: pred-2 avautuu vasta kokeen koe-1 jälkeen (`reveal after koe-1, min 2`) ja $\Delta U = W$ on jo pred-1:n palautteessa; en voinut arvioida opetuksellista painoa tätä tarkemmin. Korjaus: lyhennetään vaihtoehto muotoon "Tehty työ" ja jätetään perustelu palautteeseen. Vain tekstimuutos. **Vaihe 2** (kaikki kielet, joissa vaihtoehto on).

## Hylätty löydös (ei virhettä)
- **fy3-10 fi-easy, pedagogy, "Major": helium-ilma-kuvan hiukkasmäärät eri** (väite: noin 7 heliumpistettä, noin 10 ilmapistettä, kuvateksti sanoo yhtä monta). Tarkistus koodista: `lessons/FY3/fy3-10/figures.py` `helium_air()` piirtää kummassakin pallossa `scatter(seed, 12, …)` eli tasan 12 hiukkasta (ajettu: 12 ja 12); sama kuva kaikilla kielillä. Katselmoija laski silmällä ja ilmoitti itse, ettei lukumäärää varmistettu koodista. Löydös on virheellinen, ei korjata; fi-easy-pedagogyn FAIL ei siksi ole todellinen.

## Minor
Täydet lainaukset ja kaappausviitteet ovat raakaraporteissa (`2026-12-01-FY3-quality-audit-2/audit-<rooli>-<kohde>.md`). Yhteenveto kohteittain:

### fy3-5
- Visual: harhainen puolipiste ratkaisussa 6-13; Q-nimiön kohdistus kahden tavan kuvassa; työn etumerkin kuvassa sama tilavuus puristuksessa ja laajenemisessa; sim-nimiöt "V = 100 %" ja "eristetty seinä" melkein koskettavat 390 px:llä.
- Pedagogy: Ydinajatus-kappale ~170 sanaa ja neljä ajatusta; check-3:n esiehto (työ sama kummallakin pumppausnopeudella) on ristiriidassa koe-1:n kanssa; avauskysymyksen osa jäähtymisestä vastataan vain valinnaisessa pohdinnassa; "tehden mäntään työn" -muotoilu.
- Science: pikatyönnön "enemmän työtä" pätee vain, kun mäntä liikkuu merkittävällä osalla molekyylinopeudesta (ehto vain suljetussa mallilaatikossa); mallilaatikon 1 K:n ero idealiin ei johdu vain 40 hiukkasesta; esimerkin periaatevaihe ei mainitse, että liike- ja potentiaalienergia pysyvät; check-2:n "kaksi merkitsevää numeroa" tarkoittaa desimaaleja; `lesson-answers.py` laskee vain kertauskysymyksen.

### fy3-10
- Visual: yksiköt tekstinä ("g tai kg", "g/mol tai kg/mol"); hero-kuvan alt-teksti sanoo pallon nousseen kattoon, mutta kattoa ei ole piirretty; fig-2:n ja fig-3:n nimiöt pieniä 390 px:llä; Järkevyys-vaihe käyttää pyöristämätöntä 0,2073 mol sanomatta sitä tarkemmaksi arvoksi.
- Pedagogy: avauskappale ~150 sanaa; "liike-energia" kelvinlämpötilan yhteydessä (FY4); sim-teksti "2 s:n keskiarvo" vs. kaappauksen 0,5 s; Tutki-vaiheessa yhdeksän tehtävää, työmäärä lähes kaksi tuntia; poistumislippu on yksi sijoituslasku eikä testaa ydinideaa (sama p, V, T → sama n); pred-1 on päättelyä, ei ennuste.
- Science: lesson.md:161 "etenemisliikkeen" liike-energia; `punnitus-vertailu`: "erot alle 1 % eli punnituksen hajontaa" tekee hajonnasta syyn; `laske-r`:n periaatevaihe on kehäpäätelmä; helium-ilma-kuvan alt-teksti sanoo nuolet mittakaavassa 2,7 : 1, piirretty suhde ~3 : 1 ja osa nuolista liittyy toiseen hiukkaseen (kuva opettajan hyväksymä: **opettajalle** myöhempää kuvakierrosta varten); siirron järkevyystarkistus ei kerro 1,2 kg/m³:n olosuhteita.

### fy3-12
- Visual: fig 3:n "lämpösäteily"-nimiö ei kuulu selvästi ylösnuoleen, "ilmakehä" ei nimeä piirrettyä kerrosta; fig 2:n "kuuma" ja "kylmä" koskettavat palkin päitä; yksiköt tekstinä (W, m²·K, m², K, W/m²); ilmastonmuutos-kappale ~130 sanaa ja useita ajatuksia.
- Pedagogy: molemmat Tutki-vaiheet ovat kiinteitä taulukoita (mitään ei muuteta); `tase-ennusta` on yhden vaiheen vähennys ja ensimmäinen vihje antaa ajatuksen; lesson.md:117 vapaiden elektronien lause kömpelö; lesson.md:215 merkitsevien numeroiden kappale raskas; lesson.md:231 `scene`-kuva Tiivistelmän jälkeen ei selitä mitään.
- Science: `virhe`-tehtävän kelvin-vaihtoehdon palaute "ei muuta tulosta" on ristiriidassa laskun kanssa (293 K − 263 K = 30 K ≠ 10 K); "Ilman ilmakehää … −18 °C" tarkemmin "ilman kasvihuoneilmiötä"; check-2:n 100 W/m² avaruuteen vs. todellinen ~40 W/m² (merkitty esimerkkiarvoksi); `lesson-answers.py` laskee vain kertaus-dU:n; visual → science: "noin viidesosa imeytyy ilmakehään" vs. mallin 240 W/m².

### fy3-10 en
- Visual: yksiköt tekstinä ("g or kg", "$5.00$ litre"); "invented values with some scatter of weighing"; laajennuskuvake peittää tehtävän 12-2 rivin lopun 1280 px:llä (jaettu komponentti); simulaation liukusäätimet porrastettuja 1280 px:llä (jaettu); "same p, T" -nimiöt vaaleita ja pieniä.
- Pedagogy: Key idea "The gas laws … applied" → "apply"; sim-kanvaasissa desimaalipilkku englanniksi (jaettu, sallittu) ja "measurement settling…" epäselvä; pred-n lähes triviaali ja varsinainen yllätys (T kaksinkertaistuu → N puolittuu) testataan exp-2:ssa ilman ennustetta; punnitusdata kerrotaan Key idea -osassa ennen Tutkia.
- Science: punnitusratkaisun järkevyystarkistus "5.00 · 0.041 ≈ 0.21 mol" käyttää vasta testattavaa lukua; taulukon palaute "vakio muuttuu R:ksi" (suhteellinen luku on verrannollinen R:ään, ei yhtä suuri); pV:n "kaksinkertaistuu" -lauseessa puuttuu "muut suureet pysyvät".

### fy3-10 fi-easy
- Visual: sim-kanvaasin teksti ~8 px 390 px:llä (jaettu); Pohjatiedot kahdessa epätasaisessa sarakkeessa 1280 px:llä; lause "Heliumpallo on kevyempi, koska heliumhiukkaset ovat kevyempiä…" lähes sanasta sanaan kahdesti (Ydinajatus ja Järkevyys); Tulos-vaiheen "Massaa rajoittaa myös moolimassa…" abstrakti S2-lukijalle; mole-masses-kuva leveämpi kuin tekstisarake 1280 px:llä.
- Pedagogy: pred-1 on muistamista (vertailuvalinta on jo paljastanut vastauksen); mooli esitellään ohuesti `punnitus`-datatehtävässä ennen teoriaa; lesson.md:133 "liike-energia" (FY4) ja raskas sanamuoto fi-easylle; Tutki yhdeksän kohtaa, työmäärä yli tunti; esimerkissä 0,2073 mol vs. punnitustehtävän 0,2075 mol.
- Science: lesson.md:205 ja :198 "aina yhtä monta moolia" / "riippuu vain…" pätevät vain ideaalikaasulle; lesson.md:59 matalan lämpötilan mallin pettämisen syy väärä; lesson.md:53 "liike-energia" → "etenemisliikkeen"; sim.js:n kommentti "more flashes = more pressure" pätee vain hiukkasmäärän muuttuessa (jaettu `sim.js`, ei kosketa).

## Mikä piti (ei löydöstä)
Science-katselmoijat laskivat kaikki luvut riippumattomilla skripteillä: fy3-5:n kaikki luvut ja simulaation arvot (W 13,1 / 19,1 / 12,4 J, ΔT 37 / 53 K; sim siirrettiin Nodeen, 330 K vs. ideaalinen 329 K), fy3-10:n punnitukset, R, esimerkki, siirto, tarkistukset ja poistumislippu sekä fy3-12:n säteilylämpötilat (σT⁴ ≈ 240 ja 391 W/m², 30 % heijastus ≈ −18,6 °C), esimerkki (1454,4 W, 34,9 kWh) ja tasapainotehtävät; kaikki täsmäsivät. Kaikissa valintatehtävissä on täsmälleen yksi oikea vaihtoehto. Kokeet eristävät muuttujat oikein, ja sisältö pysyy FY3:n rajoissa (poikkeus: "liike-energia" Minor-kohdissa). Kaikki viisi visual-katselmointia antoi PASS-merkinnän.

## Vaiheen 2 rajaus
Korjataan: Major 1 (fy3-10, `inquiry.json` check-1 kolmessa kielitiedostossa) ja Major 2 (fy3-5, `inquiry.json` pred-2). Objektiiviset Minor-korjaukset (lause- tai sanatason tekstikorjaukset, esim. fy3-12:n `virhe`-palaute) vain, jos ne eivät laajenna katselmointia; ei makuasioita. Ei jaettuja tiedostoja, ei uusia piirroksia, ei uusia käyttöliittymätekstejä. **Opettajalle palattuaan** (ei tehdä): helium-ilma-kuvan alt-tekstin nuolisuhde 2,7 : 1 vs. piirretty ~3 : 1 (opettajan hyväksymä kuva); sim-kanvaasin ~8 px teksti 390 px:llä ja sim.js-kommentti (jaettu sim); "liike-energia"-viittaukset kelvinlämpötilan yhteydessä, jos opettaja haluaa tarkentaa FY3-rajausta.

## Kolme arvokkainta korjausta
1. fy3-10:n check-1:n palaute: paine kasvaa osumia pinta-alaa kohti, ei kokonaisosumia (Major 1; kaikki kielet; kaksi katselmoijaa itsenäisesti, osumaluvut ajettu simulaatiolla).
2. fy3-5:n pred-2:n oikean vaihtoehdon paljastava sanamuoto (Major 2).
3. fy3-12:n `virhe`-tehtävän kelvin-vaihtoehdon palaute, joka on ristiriidassa laskun kanssa (Minor, mutta opiskelija voi tarkistaa sen itse).

## Menetelmäsanat koordinaattorille
- Katselmoijille annettiin ohjeeksi kirjoittaa raportit `docs/audits/2026-12-01-FY3-quality-audit-2/`-kansioon, ei `review/<rooli>.md`:hen; portin raportit eivät muutu.
- `review_packet.py`:n visual-reitille ei ole `--audit`-lippua (sama ehdotus kuin ensimmäisessä otoksessa; jaettu tiedosto, ei tehty).
- `round.py` ei tee paketteja, kun kaikki PASS:t ovat voimassa; auditoinnissa paketit tehdään käsin.
- Katselmoijien Major- ja FAIL-merkinnät tarkistettiin todistetta vasten: yksi (hiukkasmäärä kuvassa) oli silmämääräinen laskuvirhe ja hylättiin.
- Kulutus: 15 katselmoija-ajoa, aliagenttien tokenit yhteensä noin 1,1 M (yksittäiset ajot 53–105 k; ei jaettu tarkemmin).
