# Fysiikan YO-kokeiden luokittelun tarkistus (työjono 44.2)

*Tekijä: worker-istunto, 2026-12-02. Vain docs. Opettajan toimeksianto: `docs/fy9/kehittaminen-toimeksianto-2026-12-02.md` §5; kartoitus `docs/audits/2026-12-02-fy9-kehittaminen-kartoitus.md` kohta 6. Päätös (opettaja 2026-12-02, `docs/hyvaksynnat.md` B 184): (a) mekaaninen tarkistus kaikille, (b) 40 tehtävän otos, piirakka vasta sen jälkeen "alustava"-huomautuksella.*

Tehtävätekstejä ei ole kopioitu: vain linkit, tehtävän nimi, numero, pisteet ja yhden lauseen oma kuvaus aiheesta.

## 1. Yhteenveto

**Piirakkaa ei kannata vielä julkaista; opettaja ratkaisee (kohta 8).** Lyhyesti:

1. **Rakenne pitää luetuissa kokeissa, mutta vain 11 kokeesta 16:sta on luettu.** Syksyn 2021 – syksyn 2026 kokeissa (11 kpl) tehtävät 2–11 ovat kymmenen tehtävää: Osa 2 tehtävät 2–8 (7 × 15 p) ja Osa 3 tehtävät 9–11 (3 × 20 p), koe 120 p. Tehtävän 1 pisteet ja muoto vaihtelevat, mutta se on pakollinen. **Tutkintokerrat 2019 kevät – 2021 kevät (5 kpl, 50 tehtävää) ovat tarkistamatta**: niiden hyvän vastauksen piirteet ovat vain PDF:nä isännässä `info.ylioppilastutkinto.fi`, jota ympäristö ei sallinut, eikä `tiedostot`-isännästä löytynyt niille sivuja (kokeilin päivämääriä 10.–30. maalis- ja syyskuulle 2019–2021: vain syksy 2021 vastasi). Siksi 160 = 16 × 10 on varmistettu 110 tehtävän osalta.
2. **Otos ei ole "kaikista vuosista".** Satunnaisotos (siemen 20261202) tehtiin luetuista 110 tehtävästä, ja se kattaa 11 tutkintokertaa (2021 syksy – 2026 syksy). Vuodet 2019–2021 puuttuvat otoksesta.
3. **Yli 10 % tapauksista on tulkinnanvaraisia** (9 / 40 = 22,5 %: otoksen rivit 1, 7, 8, 13, 14, 21, 27, 28, 31, joissa kohtuullinen toinen arvioija voisi valita eri pääosan), ja 19 / 40 tehtävää on selvästi monimoduulisia. Lisäksi otoksen jakauma poikkeaa opettajan jakaumasta: FY7:ää on 2 (odotus 6,0) ja FY3:a 9 (odotus 6,0); FY7:n vajaus (≤ 2 / 40, kun osuus on 15 %) on todennäköisyydeltään noin 5 %, eli se voi olla otantaa mutta ei varmasti ole. **Opettaja ratkaisee** (kohta 7).
4. Yksikään luokittelu ei ole YTL:n virallinen tilasto. Jos opettaja haluaa piirakan julkaistavaksi, se kannattaa tehdä huomautuksella *"alustava pedagoginen luokittelu, ei YTL:n virallinen tilasto; 2019 kevät – 2021 kevät tarkistamatta"* eikä tarkoilla lukumäärillä (kohta 8).

## 2. Menetelmä

- **Lähteet** (kaikki luettu 2026-12-02): `www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/kokeiden-arvostelu` ja sen alasivut "Hyvän vastauksen piirteet" (linkit kokeisiin), `tiedostot.ylioppilastutkinto.fi/kokeet/<pvm>_FY_fi/grading-instructions.html` (11 kpl, 200 OK; sisältävät sisällysluettelon, tehtävänannot ja pisteet), `yle.fi/abitreenit/fysiikka` (aukeaa, ei tarvittu).
- **(a)** Tehtävien numerot, nimet ja enimmäispisteet luettiin sivujen sisällysluettelosta ("Osa 2: 15 pisteen tehtävät … Osa 3: 20 pisteen tehtävät … Koe yhteensä 120 p"); skripti on istunnon väliaikainen, ei repossa.
- **(b)** Otos: `random.seed(20261202)`, `random.sample` 40 indeksiä 110 luetun tehtävän (tutkintokerrat kronologisesti, tehtävät 2–11) listasta. Otoksessa tutkintokertoja: 2021 syksy 4, 2022 kevät 4, 2022 syksy 2, 2023 kevät 4, 2023 syksy 4, 2024 kevät 3, 2024 syksy 5, 2025 kevät 3, 2025 syksy 2, 2026 kevät 5, 2026 syksy 4.
- **Luokitus:** yksi pääosa per tehtävä Ruukkilabran moduulien keskeisten sisältöjen mukaan (`curriculum.json`; FY1 mittaaminen ja graafinen malli · FY2 energia, teho ja ympäristö · FY3 työ, paine, lämpö ja kaasut · FY4 liike, Newtonin lait, energia ja liikemäärä · FY5 momentti, ympyräliike, gravitaatio, värähtely ja aallot · FY6 sähkö, sähkökenttä ja kondensaattori · FY7 magnetismi, induktio, valo ja mustan kappaleen säteily · FY8 kvantittuminen, ydin ja säteily). Perustelu tehtävän nimestä, osatehtävien aiheista ja hyvän vastauksen piirteistä. Rajanveto, jolla en voinut tietää opettajan käytäntöä: mustan kappaleen säteily (FY7 sisällössä), gravitaatio ja ympyräliike (FY5), paine ja kaasut (FY3), sähkökenttä (FY6).
- **Rajaus:** en nähnyt opettajan tehtäväkohtaista luokittelua, vain jakauman. Vertailu on siis jakaumatasolla, ei tehtävä tehtävältä; "samaa mieltä" -osuutta ei voi laskea.

## 3. Rakenteen poikkeamat ja huomiot

- Kymmenen tehtävän rakenne on sama kaikissa 11 luetussa kokeessa; poikkeamaa ei löytynyt. Vuosien 2019–2021 rakenne on tarkistamatta (kartoitus huomautti, että YTL ryhmittelee piirteet erikseen jaksoon "Syksy 2019 – kevät 2021").
- Valinnaisuus ("Vastaa neljään tehtävään" Osassa 2, "kahteen" Osassa 3) lukee sivulla vain keväästä 2025; syksyn 2021 – syksyn 2024 sivuilla on osajako ja pisteet mutta ei vastausmääriä. Niiden osalta valinnaisuus on **tarkistamatta** näistä lähteistä (rakenne on silti sama).
- Osa 2:ssa on myös monivalinta- ja väittämätehtäviä (esim. 2023 syksy t4 virtapiirit, 2024 kevät t4 voimakuviot, 2025 syksy t5 aallot, 2026 kevät t5 ja t6), ja Osassa 1 täydennys-, monivalinta- tai väittämätehtäviä; tehtävätyyppejä on enemmän kuin laskut ja selitykset. Hyödyllinen FY9:n tehtävätyyppiosioon.
- Aineistotehtävät (merkitty sarakkeessa **A**) ovat kevään 2025 kokeesta alkaen käytössä oleva merkintä YTL:n sisällysluettelossa; aiempien vuosien aineistotehtäviä ei voi erottaa tästä lähteestä.
- Pisteet: tehtävä 15 p (tehtävät 2–8) tai 20 p (tehtävät 9–11); **30 p -tehtäviä ei ole luetuissa 11 kokeessa** (kartoituksen avoin kysymys; 2019–2021 kevät tarkistamatta).

## 4. (a) Mekaaninen tarkistus: 16 tutkintokertaa

"Linkki" on hyvän vastauksen piirteiden sivu. Siinä ovat myös tehtävänannot ja liitteet, joten erillistä koelinkkiä ei tarvita; kokeen oma katseluversio (`…/kokeet/<pvm>_FY_fi/` ) palautti 403.

| Tutkintokerta | Linkki | Rakenne | Tehtävät 2–11 (numero · nimi · enimmäispisteet · A = aineisto) |
|---|---|---|---|
| 2019 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/prel/2019_k_fy.pdf) | **tarkistamatta** (isäntä `info.ylioppilastutkinto.fi` ei sallittu) | tarkistamatta |
| 2019 syksy | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2019_s_fy.pdf) | **tarkistamatta** (isäntä `info.ylioppilastutkinto.fi` ei sallittu) | tarkistamatta |
| 2020 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_k_fy.pdf) | **tarkistamatta** (isäntä `info.ylioppilastutkinto.fi` ei sallittu) | tarkistamatta |
| 2020 syksy | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_s_fy.pdf) | **tarkistamatta** (isäntä `info.ylioppilastutkinto.fi` ei sallittu) | tarkistamatta |
| 2021 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | **tarkistamatta** (isäntä `info.ylioppilastutkinto.fi` ei sallittu) | tarkistamatta |
| 2021 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-15_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Sulkapallo 15 p · 3 Lämmitysvastuksen teho 15 p · 4 Ilmapallo 15 p · 5 Keinu 15 p · 6 Huilu ja klarinetti 15 p · 7 Sähkömoottori 15 p · 8 Fuusio 15 p · 9 Keittolevyt 20 p · 10 Radiometrinen mittaus 20 p · 11 Gravitaatiokentän voimakkuuden mittaaminen 20 p |
| 2022 kevät | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-30_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Tuulivoimala 15 p · 3 Kaasun puristus 15 p · 4 Valovastus 15 p · 5 Hissi 15 p · 6 Itämeren aallot 15 p · 7 Sumukammio 15 p · 8 Boori-neutronikaappaushoito 15 p · 9 Maissipellon energiatuotanto 20 p · 10 Vierivä lieriö 20 p · 11 Maapallon pinnan lämpösäteily 20 p |
| 2022 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-09-22_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Astronautin hyppy 15 p · 3 Vastapainohissi 15 p · 4 Kirurginen polttolaite 15 p · 5 Varatut kuulat 15 p · 6 Sähkömagneettinen induktio 15 p · 7 Peltipurkkipuhelin 15 p · 8 Hiiliajoitus 15 p · 9 Diodi 20 p · 10 Saippuakuplat 20 p · 11 Juoman jäähdyttäminen 20 p |
| 2023 kevät | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-03-24_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Ariane 5 -kantoraketti 15 p · 3 Lämmönsiirtokoneet 15 p · 4 Kondensaattori 15 p · 5 Kynttilä 15 p · 6 Sipsipussin rapistelu 15 p · 7 Käsikäyttöinen generaattori 15 p · 8 Pieni Curie 15 p · 9 Gammasäteilyn ja aineen välinen vuorovaikutus 20 p · 10 Parafiinin sulamislämpö 20 p · 11 James Webb -avaruusteleskooppi 20 p |
| 2023 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-09-13_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Pirttikoski 15 p · 3 Olomuodon muutos 15 p · 4 Monivalintatehtäviä virtapiireistä 15 p · 5 Automatka 15 p · 6 Äänet Marsissa 15 p · 7 Deuterium-plasma 15 p · 8 Jodihoito 15 p · 9 Juoksupyöränosturi 20 p · 10 Sukellus 20 p · 11 Kylmälaukku 20 p |
| 2024 kevät | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-03-27_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Omenamehupuristin 15 p · 3 Uudenvuodentinojen valaminen 15 p · 4 Voimat 15 p · 5 Eksoplaneetan kiertoaika 15 p · 6 Pölyhiukkanen kondensaattorissa 15 p · 7 Leijulauta 15 p · 8 Ydinvoimalaitos Olkiluoto 3 15 p · 9 Aurinkovoimala 20 p · 10 Autorata 20 p · 11 Röntgendiffraktio ja elektronidiffraktio 20 p |
| 2024 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Aitajuoksu 15 p · 3 Ilmalämpöpumppu 15 p · 4 Maanvyöry 15 p · 5 Mars ja sen kuut 15 p · 6 Millikanin koetta mukaillen 15 p · 7 Sähkölukko 15 p · 8 Ydinreaktioita varhaisessa maailmankaikkeudessa 15 p · 9 Trampoliini 20 p · 10 Vesipullo 20 p · 11 Työselostus 20 p |
| 2025 kevät | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-03-21_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Puhelimen akun lataaminen 15 p A · 3 Hehkulamppu uppokuumentimena 15 p A · 4 Heliumpallo 15 p A · 5 Nosturi 15 p A · 6 Virtamittarit 15 p A · 7 Valo 15 p · 8 Alfahajoaminen 15 p A · 9 Kaasusylinteri 20 p A · 10 Ulvova ääniputki 20 p A · 11 DART-luotain 20 p A |
| 2025 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-09-17_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Kuula putkessa 15 p A · 3 Maalämpö 15 p A · 4 Jalkaprässi 15 p A · 5 Aaltoja 15 p A · 6 Kondensaattorin energia 15 p · 7 Liikkuva magneetti 15 p · 8 Säteilyn dualismi ja kvantittuminen 15 p · 9 Kalan uimarakko 20 p A · 10 Johdonsuojakatkaisija 20 p A · 11 Suprajohtavuus 20 p A |
| 2026 kevät | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Tuulivoimala 15 p A · 3 Hiilidioksidikapseli 15 p A · 4 Lentokone kiitoradalla 15 p · 5 Jouset 15 p A · 6 LED 15 p A · 7 Carringtonin tapaus 15 p A · 8 Radioaktiiviset lähteet 15 p · 9 Laava 20 p A · 10 Gammaspektri 20 p A · 11 Putkivirtauksen lakien tutkiminen 20 p A |
| 2026 syksy | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-09-22_FY_fi/grading-instructions.html) | Osa 2: tehtävät 2–8, 15 p; Osa 3: tehtävät 9–11, 20 p; koe 120 p | 2 Tennispallot 15 p A · 3 Lämpökäsitteitä 15 p A · 4 Lankku ja punnus 15 p A · 5 Interferenssi ja diffraktio 15 p A · 6 Ionisuihkumoottori 15 p · 7 Suurjännitetasavirran magneettikenttä 15 p · 8 Neutroniaktivointi 15 p A · 9 Ilmastointi ja vesihöyry 20 p A · 10 Induktiojarru 20 p · 11 Leija 20 p A |

Huomiot: (1) kaikissa 11 luetussa kokeessa tehtävät 2–11 ovat 7 × 15 p + 3 × 20 p ja koe on 120 p. (2) Vastausmäärä "neljään ja kahteen tehtävään" luetaan sivulta vain keväästä 2025 alkaen; syksyn 2021 – syksyn 2024 sivut antavat osajaon ja pisteet mutta eivät vastausmääriä, joten niiden valinnaisuus (6 kymmenestä) on **tarkistamatta** näistä lähteistä. (3) Tehtävän 1 muoto vaihtelee (täydennystehtäviä, monivalinta, väittämiä), mutta se on pakollinen eikä kuulu aineistoon. (4) 11 koetta × 10 = 110 tehtävää luettu; 5 × 10 = 50 tehtävää (2019 kevät – 2021 kevät) tarkistamatta, joten 160 = 16 × 10 on varmistettu vain 110:n osalta.

## 5. (b) Otos: 40 tehtävää

Moduuli on **oma itsenäinen luokitteluni** Ruukkilabran moduulien keskeisten sisältöjen mukaan (`curriculum.json`); en nähnyt opettajan tehtäväkohtaista luokittelua. Luokittelu perustuu tehtävien nimeen, osatehtäviin ja hyvän vastauksen piirteisiin. Perustelut ovat omia sanojani; tehtävätekstejä ei ole kopioitu. M = monimoduulinen (sivuavat moduulit sarakkeessa).

| # | Tutkintokerta | Tehtävä | p | Linkki | Moduuli | Sivuaa | Perustelu |
|---|---|---|---|---|---|---|---|
| 1 | 2021 syksy | 3 Lämmitysvastuksen teho | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-15_FY_fi/grading-instructions.html) | **FY3** | FY1, FY6 | veden lämpeneminen sähkövastuksella; kuvaaja ja suoran sovitus mittauspisteisiin |
| 2 | 2021 syksy | 6 Huilu ja klarinetti | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-15_FY_fi/grading-instructions.html) | **FY5** | – | äänen taajuusspektri, perussävel ja pillin/putken seisovat aallot |
| 3 | 2021 syksy | 10 Radiometrinen mittaus | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-15_FY_fi/grading-instructions.html) | **FY8** | – | alfahajoaminen, ytimen viritystila ja gammasäteily; aktiivisuuden mittaus |
| 4 | 2021 syksy | 11 Gravitaatiokentän voimakkuuden mittaaminen | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2021-09-15_FY_fi/grading-instructions.html) | **FY5** | FY4 | satelliittiparin liike ja gravitaatiokentän vaihtelu; gravitaatiolaki ja kiertorata |
| 5 | 2022 kevät | 6 Itämeren aallot | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-30_FY_fi/grading-instructions.html) | **FY5** | – | aallon amplitudi, taajuus, nopeus ja syvän veden aallot |
| 6 | 2022 kevät | 8 Boori-neutronikaappaushoito | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-30_FY_fi/grading-instructions.html) | **FY8** | – | ydinreaktio, alfahiukkanen ja gammasäteily, säteilyn vaikutus kudokseen |
| 7 | 2022 kevät | 9 Maissipellon energiatuotanto | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-30_FY_fi/grading-instructions.html) | **FY2** | FY3 | kasvibiomassan energia, hyötysuhde ja energiantuotannon rajat; energiantuotanto yhteiskunnassa |
| 8 | 2022 kevät | 11 Maapallon pinnan lämpösäteily | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-03-30_FY_fi/grading-instructions.html) | **FY7** | FY3, FY2 | mustan kappaleen säteilyspektri ja Maan pinnan lämpösäteilyn absorptio ilmakehässä |
| 9 | 2022 syksy | 3 Vastapainohissi | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-09-22_FY_fi/grading-instructions.html) | **FY4** | – | voimat ja liikeyhtälö kiihtyvässä hississä (Newtonin lait) |
| 10 | 2022 syksy | 10 Saippuakuplat | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2022-09-22_FY_fi/grading-instructions.html) | **FY7** | – | ohutkalvon interferenssi ja heijastuneen valon värit |
| 11 | 2023 kevät | 2 Ariane 5 -kantoraketti | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-03-24_FY_fi/grading-instructions.html) | **FY4** | FY1 | vauhti–aika-aineisto: kuvaaja, kiihtyvyys ja liikemäärä kantoraketin liikkeessä |
| 12 | 2023 kevät | 9 Gammasäteilyn ja aineen välinen vuorovaikutus | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-03-24_FY_fi/grading-instructions.html) | **FY8** | – | gammafotonin vuorovaikutustavat aineessa (valosähköinen, parinmuodostus) |
| 13 | 2023 kevät | 10 Parafiinin sulamislämpö | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-03-24_FY_fi/grading-instructions.html) | **FY3** | FY1 | sulamislämmön mittauksen suunnittelu ja tulosten käsittely: kokeellinen, mutta aihe on lämpöoppia |
| 14 | 2023 kevät | 11 James Webb -avaruusteleskooppi | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-03-24_FY_fi/grading-instructions.html) | **FY5** | FY3, FY7 | Lagrangen piste (kiertorata), voimakuvio, lämpösäteily ja infrapuna: kolmen moduulin sekoitus |
| 15 | 2023 syksy | 4 Monivalintatehtäviä virtapiireistä | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-09-13_FY_fi/grading-instructions.html) | **FY6** | – | virtapiirien potentiaalit, virrat ja kytkennät monivalintana |
| 16 | 2023 syksy | 9 Juoksupyöränosturi | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-09-13_FY_fi/grading-instructions.html) | **FY5** | FY4 | voimien momentit akselin suhteen; pyörivä nosturi ja työ |
| 17 | 2023 syksy | 10 Sukellus | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-09-13_FY_fi/grading-instructions.html) | **FY3** | – | hydrostaattinen paine ja kaasun paine syvyyden mukaan |
| 18 | 2023 syksy | 11 Kylmälaukku | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2023-09-13_FY_fi/grading-instructions.html) | **FY6** | FY2 | akun varaus, teho ja invertterin hyötysuhde |
| 19 | 2024 kevät | 4 Voimat | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-03-27_FY_fi/grading-instructions.html) | **FY4** | – | voimakuvioiden valinta ja voimien nimeäminen (paino, kitka, tukivoima, ilmanvastus) |
| 20 | 2024 kevät | 6 Pölyhiukkanen kondensaattorissa | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-03-27_FY_fi/grading-instructions.html) | **FY6** | FY4 | sähkökenttä levykondensaattorissa ja varatun hiukkasen tasapaino |
| 21 | 2024 kevät | 8 Ydinvoimalaitos Olkiluoto 3 | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-03-27_FY_fi/grading-instructions.html) | **FY8** | FY2 | fissio, massan häviäminen ja laitoksen hyötysuhde; loppu vertailee voimalaitosten haittoja |
| 22 | 2024 syksy | 2 Aitajuoksu | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | **FY4** | FY1 | vauhti–aika-aineistot kahdesta juoksijasta: kuvaaja, kiihtyvyys ja työ |
| 23 | 2024 syksy | 5 Mars ja sen kuut | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | **FY5** | – | gravitaatiovoima ja kuiden kiertoaika planeetan ympäri |
| 24 | 2024 syksy | 6 Millikanin koetta mukaillen | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | **FY6** | FY4 | sähkökenttä ja voimatasapaino varatulle öljypisaralle |
| 25 | 2024 syksy | 10 Vesipullo | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | **FY3** | FY1 | veden lämpeneminen huoneessa: lämpötilaeron kuvaaja ja lämmönsiirto |
| 26 | 2024 syksy | 11 Työselostus | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2024-09-24_FY_fi/grading-instructions.html) | **FY1** | FY4 | kokeellisen työselostuksen virheiden tunnistaminen (jousi toimii vain esimerkkinä) |
| 27 | 2025 kevät | 3 Hehkulamppu uppokuumentimena | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-03-21_FY_fi/grading-instructions.html) | **FY3** | FY6, FY1 | veden lämmitys hehkulampulla: kuvaaja ja sovite, sähköteho ja lämpömäärä |
| 28 | 2025 kevät | 4 Heliumpallo | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-03-21_FY_fi/grading-instructions.html) | **FY4** | FY3 | voimakuvio ja noste heliumpallolle; tilanteessa myös kaasun ominaisuuksia |
| 29 | 2025 kevät | 10 Ulvova ääniputki | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-03-21_FY_fi/grading-instructions.html) | **FY5** | – | putken seisova aalto, resonanssitaajuudet ja taajuusspektri |
| 30 | 2025 syksy | 5 Aaltoja | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-09-17_FY_fi/grading-instructions.html) | **FY5** | – | äänen paineaallot, interferenssi ja aaltoilmiöt monivalintana |
| 31 | 2025 syksy | 9 Kalan uimarakko | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2025-09-17_FY_fi/grading-instructions.html) | **FY3** | FY4, FY5 | paine ja kaasun tilavuus syvyyden mukaan; noste ja kaikuluotaus sivuavat muita moduuleja |
| 32 | 2026 kevät | 4 Lentokone kiitoradalla | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | **FY4** | – | liikeyhtälö ja kiihtyvä liike kiitoradalla; nostovoiman riippuvuus nopeudesta |
| 33 | 2026 kevät | 5 Jouset | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | **FY5** | – | jousessa värähtelevä kappale: suurin nopeus, kiihtyvyys ja jousivakio |
| 34 | 2026 kevät | 6 LED | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | **FY6** | – | virtapiiri, mittareiden kytkentä ja LED-komponentin jännite–virta-kuvaaja |
| 35 | 2026 kevät | 8 Radioaktiiviset lähteet | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | **FY8** | – | hajoamislaki, puoliintumisaika ja aktiivisuus |
| 36 | 2026 kevät | 9 Laava | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-03-25_FY_fi/grading-instructions.html) | **FY3** | – | laavan jäähtyminen, lämmönjohtuminen ja jähmettyminen (olomuodon muutos) |
| 37 | 2026 syksy | 3 Lämpökäsitteitä | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-09-22_FY_fi/grading-instructions.html) | **FY3** | – | tilanmuuttujat ja lämpöopin peruskäsitteet kyllä/ei-väittäminä |
| 38 | 2026 syksy | 4 Lankku ja punnus | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-09-22_FY_fi/grading-instructions.html) | **FY4** | – | voimakuviot ja tasapaino narujen varassa roikkuvalle lankulle |
| 39 | 2026 syksy | 8 Neutroniaktivointi | 15 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-09-22_FY_fi/grading-instructions.html) | **FY8** | – | kultaytimen aktivoituminen, radioaktiivinen hajoaminen ja gammasäteilyn mittaus |
| 40 | 2026 syksy | 9 Ilmastointi ja vesihöyry | 20 | [HVP](https://tiedostot.ylioppilastutkinto.fi/kokeet/2026-09-22_FY_fi/grading-instructions.html) | **FY3** | FY2 | vesihöyryn kylläinen paine, kastepiste ja tiivistymislämpö |

## 6. Vertailu opettajan jakaumaan

| Moduuli | Opettaja (160) | Odotus 40:ssä | Otos (oma luokitteluni) | Ero |
|---|---:|---:|---:|---:|
| FY1 | 4 (2.5 %) | 1.0 | 1 | +0.0 |
| FY2 | 9 (5.6 %) | 2.2 | 1 | -1.2 |
| FY3 | 24 (15.0 %) | 6.0 | 9 | +3.0 |
| FY4 | 25 (15.6 %) | 6.2 | 7 | +0.8 |
| FY5 | 27 (16.9 %) | 6.8 | 9 | +2.2 |
| FY6 | 22 (13.8 %) | 5.5 | 5 | -0.5 |
| FY7 | 24 (15.0 %) | 6.0 | 2 | -4.0 |
| FY8 | 25 (15.6 %) | 6.2 | 6 | -0.2 |
| Yht. | 160 | 40 | 40 | |

Taulukon perusteella: **FY3** +3,0 ja **FY5** +2,2 yli odotuksen, **FY7** −4,0 ja **FY2** −1,2 alle; FY1, FY4, FY6 ja FY8 ovat odotuksen ±1 sisällä. Pieni otos (40) antaa jokaiselle luvulle noin ±2–3 kappaleen satunnaisvaihtelun, joten vain FY7:n vajaus on lähellä rajaa (kohta 1).

## 7. Mikä on tulkinnanvaraista ja mitä opettajan tulee ratkaista

Selvästi tulkinnanvaraiset (toinen kohtuullinen luokitus samalle tehtävälle), 9 / 40 = **22,5 %** > 10 %:

| # | Tehtävä | Valintani | Toinen kohtuullinen |
|---|---|---|---|
| 1 | 2021 syksy t3 Lämmitysvastuksen teho | FY3 | FY1 (kuvaaja, sovite) tai FY6 (teho) |
| 7 | 2022 kevät t9 Maissipellon energiatuotanto | FY2 | FY3 (hyötysuhde, energia) |
| 8 | 2022 kevät t11 Maapallon pinnan lämpösäteily | FY7 | FY3 tai FY2 (ilmasto) |
| 13 | 2023 kevät t10 Parafiinin sulamislämpö | FY3 | FY1 (kokeen suunnittelu) |
| 14 | 2023 kevät t11 James Webb -avaruusteleskooppi | FY5 | FY3 tai FY7 |
| 21 | 2024 kevät t8 Olkiluoto 3 | FY8 | FY2 (teho, hyötysuhde, ympäristö) |
| 27 | 2025 kevät t3 Hehkulamppu uppokuumentimena | FY3 | FY6 tai FY1 |
| 28 | 2025 kevät t4 Heliumpallo | FY4 | FY3 (kaasu, noste) |
| 31 | 2025 syksy t9 Kalan uimarakko | FY3 | FY4 tai FY5 |

Rajanvedot, jotka muuttavat jakaumaa eniten ja joissa opettajan käytäntö ratkaisee: (1) **mustan kappaleen säteily ja lämpösäteily** (FY7 keskeisissä sisällöissä, mutta sisältö on myös FY3:n ja FY2:n); (2) **kokeelliset tehtävät** (FY1 vai aihemoduuli: otoksessa vain työselostus-tehtävä sai FY1:n); (3) **energiantuotanto ja hyötysuhde** (FY2 vai FY3/FY8); (4) **gravitaatio ja ympyräliike** (FY5 vai FY4). Kysymys opettajalle: noudattaako hänen luokittelunsa tätä rajanvetoa, ja saako monimoduulinen tehtävä (19 / 40) laskea kahteen moduuliin? Mikään ei ole ratkaistu tässä; kohdan 6 luvut ovat vain minun luokitteluni.

## 8. Voiko piirakan julkaista "alustava"-huomautuksella?

- **Ehdoton este:** 5 / 16 tutkintokerrasta (2019 kevät – 2021 kevät) on tarkistamatta, joten "16 tutkintokertaa, 160 tehtävää" ei ole varmistettu. Ratkaisu: sallitaan `info.ylioppilastutkinto.fi` (PDF-piirteet) tai opettaja tarkistaa nuo viisi (50 tehtävää, 0,2–0,3 M tokenia tai noin tunti), tai huomautus kertoo avoimesti, että luku koskee vain kuutta tai 11:tä luettua kertaa.
- **Sisällöllinen este:** >10 % tulkinnanvaraisia ja FY7:n poikkeama (kohdat 6–7). Kartoituksen sääntö: yli 10 % → tee kaikki 160. Se ei kuulu tähän tehtävään (opettaja ratkaisee); 160 tehtävän oma luokittelu maksaisi noin 0,8–1,2 M tokenia.
- **Jos opettaja silti haluaa julkaista nyt:** huomautus *"alustava pedagoginen luokittelu, ei YTL:n virallinen tilasto; tehtävät 2–11, 16 tutkintokertaa 2019–2026; luokittelu harkinnanvaraista, monimoduulinen tehtävä on luokiteltu yhteen pääosaan"* ja prosentit **kokonaisina lukuina** (ei tehtävämääriä), jotta näennäinen tarkkuus ei ylitä sitä, minkä tämä tarkistus kantaa. En suosittele: kohdan 1 syyt 1 ja 3 ovat auki. Piirakkaa ei ole tehty eikä sivulle ole kirjoitettu lukuja.
- **Sanamuoto toimeksiannossa:** "FY3–FY8 ovat varsin tasaisesti edustettuina" pitää otoksen perusteella yleisesti (FY3–FY8: 38 / 40 tehtävää, mutta FY7 vain 2); "FY1:n taitoja tarvitaan myös muiden moduulien tehtävissä" saa tukea: 7 / 40 otoksen tehtävää nojaa kuvaajaan, mittaukseen tai kokeen suunnitteluun (rivit 1, 11, 13, 22, 25, 26, 27).

## 9. Mitä jäi tarkistamatta

| Asia | Syy |
|---|---|
| Tutkintokerrat 2019 kevät, 2019 syksy, 2020 kevät, 2020 syksy, 2021 kevät (rakenne, numerot, pisteet) | Piirteet vain `info.ylioppilastutkinto.fi`-PDF:nä, isäntä ei ole sallittu (yhteys evätty); linkit taulukossa 4 on poimittu YTL:n sivulta, mutta ei avattu. Kevään 2019 linkki on "prel" (alustava) -PDF; lopullista versiota en etsinyt |
| Vastausmäärät (4/7, 2/3) syksy 2021 – syksy 2024 | Sivuilla ei lue; osajako ja pisteet luettu |
| Kokeen oma katseluversio | `tiedostot…/kokeet/<pvm>_FY_fi/` palauttaa 403; piirteiden sivu sisältää tehtävänannot |
| Opettajan tehtäväkohtainen luokittelu | Ei saatavilla; vertailu vain jakaumatasolla |
| Tehtävien 1 sisältö | Ei kuulu aineistoon |
