# Fysiikan YO-kokeiden luokittelun tarkistus (työjono 44.2)

*Tekijä: worker-istunto. Ensimmäinen versio 2026-12-02 (PR #1051), päivitetty 2026-12-03 koordinaattorin pyynnöstä: kevät 2019 – kevät 2021 luettu. Vain docs. Opettajan toimeksianto: `docs/fy9/kehittaminen-toimeksianto-2026-12-02.md` §5; kartoitus `docs/audits/2026-12-02-fy9-kehittaminen-kartoitus.md` kohta 6. Päätökset (`docs/hyvaksynnat.md` B 184 ja B 185): (a) mekaaninen tarkistus kaikille, (b) otos; `info.ylioppilastutkinto.fi` sallittu; piirakkaa ei julkaista ennen kuin kaikki 16 koetta on tarkistettu.*

Tehtävätekstejä ei ole kopioitu: vain linkit, tehtävän nimi, numero, pisteet ja yhden lauseen oma kuvaus aiheesta.

## 1. Yhteenveto

**Kaikki 16 koetta on nyt tarkistettu mekaanisesti. Piirakan julkaisu "alustava"-huomautuksella on mahdollinen, mutta otoksen perusteella luvut ovat tulkinnanvaraisia ja FY7:n osuus poikkeaa; opettaja ratkaisee (kohta 8).**

1. **Rakenne pitää kaikissa 16 kokeessa** (2019 kevät – 2026 syksy): tehtävät 2–11 ovat kymmenen tehtävää, Osa II/2 tehtävät 2–8 (7 × 15 p) ja Osa III/3 tehtävät 9–11 (3 × 20 p). 16 × 10 = **160 tehtävää varmistettu**. Ei rakennepoikkeamaa eikä 30 p -tehtäviä. Valinnaisuus (4 / 7 ja 2 / 3; koe 120 p) lukee sivulla vain keväästä 2025 alkaen, joten sen osalta 2019 kevät – 2024 syksy on **tarkistamatta** näistä lähteistä.
2. **Otos kattaa nyt kaikki 16 kertaa:** 40 tehtävää luetuista 110:stä (siemen 20261202) + 12 tehtävää 2019 kevät – 2021 kevät -tehtävistä (siemen 20261203) = 52 tehtävää, joista jokaisella kerralla vähintään yksi.
3. **Otoksen jakauma (oma luokitukseni):** FY1 1 · FY2 2 · FY3 9 · FY4 9 · FY5 10 · FY6 8 · FY7 3 · FY8 10. Opettajan jakauman mukainen odotus 52:ssa on 1,3 · 2,9 · 7,8 · 8,1 · 8,8 · 7,2 · 7,8 · 8,1. FY1, FY2, FY3, FY4, FY5, FY6 ja FY8 ovat odotuksen ±2 sisällä; **FY7 poikkeaa: 3 vs 7,8** (todennäköisyys saada enintään 3 satunnaisesti, kun osuus on 15 %: noin 4 %). Eli sama poikkeama kuin 40 tehtävän otoksessa, ja se ei ole hävinnyt otoksen laajetessa.
4. **Yli 10 % tulkinnanvaraisia:** 12 / 52 (23 %) tehtävässä kohtuullinen toinen arvioija voisi valita eri pääosan; 26 / 52 on monimoduulisia. Opettaja ratkaisee (kohta 7).
5. Mikään luku ei ole YTL:n virallinen tilasto. Piirakkaa ei ole tehty eikä sivulle ole kirjoitettu lukuja.

## 2. Menetelmä

- **Lähteet** (kaikki luettu 2026-12-02 ja 2026-12-03): `www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/kokeiden-arvostelu` ja sen alasivut "Hyvän vastauksen piirteet"; `tiedostot.ylioppilastutkinto.fi/kokeet/<pvm>_FY_fi/grading-instructions.html` (11 kpl: 2021 syksy – 2026 syksy; sisältävät sisällysluettelon, tehtävänannot ja pisteet); `info.ylioppilastutkinto.fi/hvp/…_fy.pdf` (5 kpl: 2019 kevät – 2021 kevät; luettu `pdftotext`-työkalulla, tehtävänumerot, nimet ja pisteet otsikkoriveiltä).
- **(a)** Tehtävien numerot, nimet ja enimmäispisteet luettiin sisällysluettelosta tai tehtävien otsikkoriveiltä; skriptit ovat istunnon väliaikaisia, eivät repossa.
- **(b)** Otos 5a: `random.seed(20261202)`, `random.sample` 40 indeksiä 110 luetun tehtävän listasta (tutkintokerrat kronologisesti). Otos 5b: `random.seed(20261203)`, `random.sample` 12 indeksiä 50 tehtävän listasta (2019 kevät – 2021 kevät). Otoksessa 5a tutkintokertoja: 2021 syksy 4, 2022 kevät 4, 2022 syksy 2, 2023 kevät 4, 2023 syksy 4, 2024 kevät 3, 2024 syksy 5, 2025 kevät 3, 2025 syksy 2, 2026 kevät 5, 2026 syksy 4.
- **Luokitus:** yksi pääosa per tehtävä Ruukkilabran moduulien keskeisten sisältöjen mukaan (`curriculum.json`; FY1 mittaaminen ja graafinen malli · FY2 energia, teho ja ympäristö · FY3 työ, paine, lämpö ja kaasut · FY4 liike, Newtonin lait, energia ja liikemäärä · FY5 momentti, ympyräliike, gravitaatio, värähtely ja aallot · FY6 sähkö, sähkökenttä ja kondensaattori · FY7 magnetismi, induktio, valo ja mustan kappaleen säteily · FY8 kvantittuminen, ydin ja säteily). Perustelu tehtävän nimestä, osatehtävien aiheista ja hyvän vastauksen piirteistä. Rajanveto, jolla en voinut tietää opettajan käytäntöä: mustan kappaleen säteily (FY7 sisällössä), gravitaatio ja ympyräliike (FY5), paine ja kaasut (FY3), sähkökenttä (FY6).
- **Rajaus:** en nähnyt opettajan tehtäväkohtaista luokittelua, vain jakauman. Vertailu on jakaumatasolla, ei tehtävä tehtävältä; "samaa mieltä" -osuutta ei voi laskea.

## 3. Rakenteen poikkeamat ja huomiot

- Kymmenen tehtävän rakenne on sama kaikissa 16 kokeessa; poikkeamaa ei löytynyt. YTL ryhmittelee piirteet erikseen jaksoon "Syksy 2019 – kevät 2021", mutta tehtävärakenne on silti sama.
- Kevät 2019: luettu on "prel" (alustava) -PDF, koska lopullista (`final/2019_k_fy.pdf`) ei löytynyt (404). Kevät 2020: koe pidettiin poikkeuksellisesti 19.3.2020 (PDF:n otsikossa 26.3.2020).
- Valinnaisuus (neljä seitsemästä Osassa II/2, kaksi kolmesta Osassa III/3) lukee sivulla vain keväästä 2025; muilta kerroilta ei mainita luetuissa lähteissä. Rakenne ja pisteet (20 + 4 × 15 + 2 × 20 = 120 p) täsmäävät silti.
- Osa II:ssa on myös monivalinta- ja väittämätehtäviä (esim. 2021 kevät t5 voimakuviot, 2023 syksy t4 virtapiirit, 2024 kevät t4 voimakuviot, 2025 syksy t5 aallot, 2026 kevät t5 ja t6), ja Osassa I täydennys-, monivalinta- tai väittämätehtäviä. Hyödyllinen FY9:n tehtävätyyppiosioon.
- Aineistotehtävät (sarakkeessa **A**) ovat YTL:n sisällysluettelon merkintä keväästä 2025; aiempien aineistotehtäviä ei voi erottaa.
- Pisteet: tehtävä 15 p (tehtävät 2–8) tai 20 p (tehtävät 9–11); **30 p -tehtäviä ei ole yhdessäkään 16 kokeesta**.

# Fysiikan YO-kokeiden luokittelun tarkistus (työjono 44.2)

*Tekijä: worker-istunto. Ensimmäinen versio 2026-12-02 (PR #1051), päivitetty 2026-12-03 koordinaattorin pyynnöstä: kevät 2019 – kevät 2021 luettu. Vain docs. Opettajan toimeksianto: `docs/fy9/kehittaminen-toimeksianto-2026-12-02.md` §5; kartoitus `docs/audits/2026-12-02-fy9-kehittaminen-kartoitus.md` kohta 6. Päätökset (`docs/hyvaksynnat.md` B 184 ja B 185): (a) mekaaninen tarkistus kaikille, (b) otos; `info.ylioppilastutkinto.fi` sallittu; piirakkaa ei julkaista ennen kuin kaikki 16 koetta on tarkistettu.*

Tehtävätekstejä ei ole kopioitu: vain linkit, tehtävän nimi, numero, pisteet ja yhden lauseen oma kuvaus aiheesta.

## 1. Yhteenveto

**Kaikki 16 koetta on nyt tarkistettu mekaanisesti. Piirakan julkaisu "alustava"-huomautuksella on mahdollinen, mutta otoksen perusteella luvut ovat tulkinnanvaraisia ja FY7:n osuus poikkeaa; opettaja ratkaisee (kohta 8).**

1. **Rakenne pitää kaikissa 16 kokeessa** (2019 kevät – 2026 syksy): tehtävät 2–11 ovat kymmenen tehtävää, Osa II/2 tehtävät 2–8 (7 × 15 p) ja Osa III/3 tehtävät 9–11 (3 × 20 p). 16 × 10 = **160 tehtävää varmistettu**. Ei rakennepoikkeamaa eikä 30 p -tehtäviä. Valinnaisuus (4 / 7 ja 2 / 3; koe 120 p) lukee sivulla vain keväästä 2025 alkaen, joten sen osalta 2019 kevät – 2024 syksy on **tarkistamatta** näistä lähteistä.
2. **Otos kattaa nyt kaikki 16 kertaa:** 40 tehtävää luetuista 110:stä (siemen 20261202) + 12 tehtävää 2019 kevät – 2021 kevät -tehtävistä (siemen 20261203) = 52 tehtävää, joista jokaisella kerralla vähintään yksi.
3. **Otoksen jakauma (oma luokitukseni):** FY1 1 · FY2 2 · FY3 9 · FY4 9 · FY5 10 · FY6 8 · FY7 3 · FY8 10. Opettajan jakauman mukainen odotus 52:ssa on 1,3 · 2,9 · 7,8 · 8,1 · 8,8 · 7,2 · 7,8 · 8,1. FY1, FY2, FY3, FY4, FY5, FY6 ja FY8 ovat odotuksen ±2 sisällä; **FY7 poikkeaa: 3 vs 7,8** (todennäköisyys saada enintään 3 satunnaisesti, kun osuus on 15 %: noin 4 %). Eli sama poikkeama kuin 40 tehtävän otoksessa, ja se ei ole hävinnyt otoksen laajetessa.
4. **Yli 10 % tulkinnanvaraisia:** 12 / 52 (23 %) tehtävässä kohtuullinen toinen arvioija voisi valita eri pääosan; 26 / 52 on monimoduulisia. Opettaja ratkaisee (kohta 7).
5. Mikään luku ei ole YTL:n virallinen tilasto. Piirakkaa ei ole tehty eikä sivulle ole kirjoitettu lukuja.

## 2. Menetelmä

- **Lähteet** (kaikki luettu 2026-12-02 ja 2026-12-03): `www.ylioppilastutkinto.fi/fi/tutkinnon-suorittaminen/kokeiden-arvostelu` ja sen alasivut "Hyvän vastauksen piirteet"; `tiedostot.ylioppilastutkinto.fi/kokeet/<pvm>_FY_fi/grading-instructions.html` (11 kpl: 2021 syksy – 2026 syksy; sisältävät sisällysluettelon, tehtävänannot ja pisteet); `info.ylioppilastutkinto.fi/hvp/…_fy.pdf` (5 kpl: 2019 kevät – 2021 kevät; luettu `pdftotext`-työkalulla, tehtävänumerot, nimet ja pisteet otsikkoriveiltä).
- **(a)** Tehtävien numerot, nimet ja enimmäispisteet luettiin sisällysluettelosta tai tehtävien otsikkoriveiltä; skriptit ovat istunnon väliaikaisia, eivät repossa.
- **(b)** Otos 5a: `random.seed(20261202)`, `random.sample` 40 indeksiä 110 luetun tehtävän listasta (tutkintokerrat kronologisesti). Otos 5b: `random.seed(20261203)`, `random.sample` 12 indeksiä 50 tehtävän listasta (2019 kevät – 2021 kevät). Otoksessa 5a tutkintokertoja: 2021 syksy 4, 2022 kevät 4, 2022 syksy 2, 2023 kevät 4, 2023 syksy 4, 2024 kevät 3, 2024 syksy 5, 2025 kevät 3, 2025 syksy 2, 2026 kevät 5, 2026 syksy 4.
- **Luokitus:** yksi pääosa per tehtävä Ruukkilabran moduulien keskeisten sisältöjen mukaan (`curriculum.json`; FY1 mittaaminen ja graafinen malli · FY2 energia, teho ja ympäristö · FY3 työ, paine, lämpö ja kaasut · FY4 liike, Newtonin lait, energia ja liikemäärä · FY5 momentti, ympyräliike, gravitaatio, värähtely ja aallot · FY6 sähkö, sähkökenttä ja kondensaattori · FY7 magnetismi, induktio, valo ja mustan kappaleen säteily · FY8 kvantittuminen, ydin ja säteily). Perustelu tehtävän nimestä, osatehtävien aiheista ja hyvän vastauksen piirteistä. Rajanveto, jolla en voinut tietää opettajan käytäntöä: mustan kappaleen säteily (FY7 sisällössä), gravitaatio ja ympyräliike (FY5), paine ja kaasut (FY3), sähkökenttä (FY6).
- **Rajaus:** en nähnyt opettajan tehtäväkohtaista luokittelua, vain jakauman. Vertailu on jakaumatasolla, ei tehtävä tehtävältä; "samaa mieltä" -osuutta ei voi laskea.

## 3. Rakenteen poikkeamat ja huomiot

- Kymmenen tehtävän rakenne on sama kaikissa 16 kokeessa; poikkeamaa ei löytynyt. YTL ryhmittelee piirteet erikseen jaksoon "Syksy 2019 – kevät 2021", mutta tehtävärakenne on silti sama.
- Kevät 2019: luettu on "prel" (alustava) -PDF, koska lopullista (`final/2019_k_fy.pdf`) ei löytynyt (404). Kevät 2020: koe pidettiin poikkeuksellisesti 19.3.2020 (PDF:n otsikossa 26.3.2020).
- Valinnaisuus (neljä seitsemästä Osassa II/2, kaksi kolmesta Osassa III/3) lukee sivulla vain keväästä 2025; muilta kerroilta ei mainita luetuissa lähteissä. Rakenne ja pisteet (20 + 4 × 15 + 2 × 20 = 120 p) täsmäävät silti.
- Osa II:ssa on myös monivalinta- ja väittämätehtäviä (esim. 2021 kevät t5 voimakuviot, 2023 syksy t4 virtapiirit, 2024 kevät t4 voimakuviot, 2025 syksy t5 aallot, 2026 kevät t5 ja t6), ja Osassa I täydennys-, monivalinta- tai väittämätehtäviä. Hyödyllinen FY9:n tehtävätyyppiosioon.
- Aineistotehtävät (sarakkeessa **A**) ovat YTL:n sisällysluettelon merkintä keväästä 2025; aiempien aineistotehtäviä ei voi erottaa.
- Pisteet: tehtävä 15 p (tehtävät 2–8) tai 20 p (tehtävät 9–11); **30 p -tehtäviä ei ole yhdessäkään 16 kokeesta**.


## 4. (a) Mekaaninen tarkistus: 16 tutkintokertaa

"Linkki" on hyvän vastauksen piirteiden sivu tai PDF. Niissä ovat myös tehtävänannot ja liitteet; kokeen oma katseluversio (`…/kokeet/<pvm>_FY_fi/`) palautti 403. Kaikki 16 on nyt luettu.

| Tutkintokerta | Linkki | Rakenne | Tehtävät 2–11 (numero · nimi · enimmäispisteet · A = aineisto) |
|---|---|---|---|
| 2019 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/prel/2019_k_fy.pdf) | Osa I tehtävä 1; Osa II tehtävät 2–8, 15 p; Osa III tehtävät 9–11, 20 p (alustava "prel"-versio; lopullista PDF:ää ei löytynyt, `final/2019_k_fy.pdf` 404) | 2 Lämmönsiirtyminen 15 p · 3 Kondensaattorin kapasitanssin määrittäminen 15 p · 4 Vaunujen törmäyksiä 15 p · 5 Benji-hyppy 15 p · 6 Nopeusvalitsin 15 p · 7 Olkiluodon ydinvoimala 15 p · 8 Kangastuksia 15 p · 9 Ledin valotehon säätö 20 p · 10 Kaksoisrakokoe 20 p · 11 Sydämen sykkeen mittaus 20 p |
| 2019 syksy | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2019_s_fy.pdf) | Osa I tehtävä 1; Osa II tehtävät 2–8, 15 p; Osa III tehtävät 9–11, 20 p | 2 Kaasulämpömittari 15 p · 3 Ledilamppu autossa 15 p · 4 Mäenlaskua 15 p · 5 Kitaran kieli 15 p · 6 Heiluri magneettikentässä 15 p · 7 Beetahajoaminen 15 p · 8 Rehun radioaktiivisuus 15 p · 9 Tuulivoimala 20 p · 10 Grafeeni 20 p · 11 Vaimeneva värähtely 20 p |
| 2020 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_k_fy.pdf) | Osa I tehtävä 1; Osa II tehtävät 2–8, 15 p; Osa III tehtävät 9–11, 20 p (koe pidettiin poikkeuksellisesti 19.3.2020) | 2 Laatikko ja punnus 15 p · 3 Merenpinnan nousu 15 p · 4 Pimeässä huoneessa 15 p · 5 Kiertokäämimittari 15 p · 6 Hyppy ilman laskuvarjoa 15 p · 7 Putoava sauvamagneetti 15 p · 8 Röntgensäteily 15 p · 9 Ionin ominaisvarauksen määrittäminen 20 p · 10 Painovoima-aallot ja LIGO 20 p · 11 Höyrypuhdistin 20 p |
| 2020 syksy | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_s_fy.pdf) | Osa I tehtävä 1; Osa II tehtävät 2–8, 15 p; Osa III tehtävät 9–11, 20 p | 2 Sauna 15 p · 3 Varatut pingispallot 15 p · 4 Pitkäjousi 15 p · 5 Heiluri 15 p · 6 Nuppineulat 15 p · 7 Radioaktiivinen hajoaminen 15 p · 8 Apollo 11 15 p · 9 Pysäköintitutka 20 p · 10 Lentävä rengas 20 p · 11 Galaksi 20 p |
| 2021 kevät | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | Osa I tehtävä 1; Osa II tehtävät 2–8, 15 p; Osa III tehtävät 9–11, 20 p | 2 Pikajuoksu 15 p · 3 Kaasupullo 15 p · 4 Siltakytkentä 15 p · 5 Voimat 15 p · 6 Maanjäristysaallot 15 p · 7 Heijastuminen ohuesta kalvosta 15 p · 8 Radon 15 p · 9 Sauvan tasapaino 20 p · 10 Energiavarasto 20 p · 11 Aurinkopaneeli 20 p |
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

Huomiot: (1) kaikissa 16 kokeessa tehtävät 2–11 ovat 7 × 15 p + 3 × 20 p ja jakautuvat kolmeen osaan (I / II / III tai 1 / 2 / 3) samoin kuin 2021 syksystä alkaen; 16 × 10 = 160 on siis varmistettu. (2) Kokonaispistemäärä 120 p ja vastausmäärät (4 / 7 ja 2 / 3, yhteensä 6 / 10 valinnaista) lukevat sivulla vain keväästä 2025 alkaen; 2019 kevät – 2024 syksy niitä ei mainita luetuissa lähteissä, joten valinnaisuus on näiltä kerroilta **tarkistamatta** (rakenne ja pisteet ovat silti samat; 20 + 7 × 15 + 3 × 20 = 185 p, josta 6 valinnaista tehtävää, joiden enimmäispisteet ovat 20 + 4 × 15 + 2 × 20 = 120 p, täsmäävät 120 p:hen). (3) Tehtävän 1 muoto vaihtelee (monivalinta, täydennys, väittämät), mutta se on pakollinen eikä kuulu aineistoon. (4) Aineistotehtävät (A) merkitään sisällysluetteloon keväästä 2025; aiemmin ne eivät ole erotettavissa. (5) Ei 30 p -tehtäviä missään 16 kokeesta.

## 5. (b) Otos: 52 tehtävää

Kaksi satunnaisotosta: **5a** 40 tehtävää luetuista 110:stä (siemen 20261202, 2021 syksy – 2026 syksy; ensimmäinen versio) ja **5b** 12 tehtävää 2019 kevät – 2021 kevät -tehtävistä (50 kpl, siemen 20261203; 12 ≈ 40 × 50 / 160 pyöristettynä). Yhdessä otokset kattavat kaikki 16 tutkintokertaa (2019 kevät 3, 2019 syksy 3, 2020 kevät 1, 2020 syksy 1, 2021 kevät 4 tehtävää; 2021 syksy – 2026 syksy kuten 5a:ssa), mutta yhdistelmä ei ole yksi tasapainotettu satunnaisotos: 5b:n 12 on valittu erikseen 50 tehtävästä, joten vanhat kerrat ovat hieman aliedustettuja (12 / 52 = 23 % otoksesta, 50 / 160 = 31 % tehtävistä). Moduulien odotetut osuudet eivät siitä muutu.

Moduuli on **oma itsenäinen luokitteluni** Ruukkilabran moduulien keskeisten sisältöjen mukaan (`curriculum.json`); en nähnyt opettajan tehtäväkohtaista luokittelua. Perustelut ovat omia sanojani; tehtävätekstejä ei ole kopioitu. Sivuaa-sarake listaa muut sivuttavat moduulit.

### 5a. Otos 1: 40 tehtävää (2021 syksy – 2026 syksy)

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

### 5b. Otos 2: 12 tehtävää (2019 kevät – 2021 kevät)

| # | Tutkintokerta | Tehtävä | p | Linkki | Moduuli | Sivuaa | Perustelu |
|---|---|---|---|---|---|---|---|
| 41 | 2019 kevät | 4 Vaunujen törmäyksiä | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/prel/2019_k_fy.pdf) | **FY4** | FY1 | vaunujen törmäys: paikka–aika-kuvaajat, suoran sovitus, liikemäärä ja liike-energia |
| 42 | 2019 kevät | 7 Olkiluodon ydinvoimala | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/prel/2019_k_fy.pdf) | **FY8** | FY2 | fissioreaktio, massakato ja vapautuva energia; reaktorin teho ja polttoaineen kulutus |
| 43 | 2019 kevät | 10 Kaksoisrakokoe | 20 | [PDF](https://info.ylioppilastutkinto.fi/hvp/prel/2019_k_fy.pdf) | **FY8** | FY7 | hiukkasten aaltoluonne: de Broglien aallonpituus ja interferenssikuvio kaksoisraossa |
| 44 | 2019 syksy | 3 Ledilamppu autossa | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2019_s_fy.pdf) | **FY6** | – | ledin etuvastus: sarjakytkentä, kynnysjännite ja Kirchhoffin II laki |
| 45 | 2019 syksy | 9 Tuulivoimala | 20 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2019_s_fy.pdf) | **FY2** | FY3 | tuulivoimalan energian muuntumiset, ilmavirran teho ja hyötysuhde; energiantuotanto |
| 46 | 2019 syksy | 11 Vaimeneva värähtely | 20 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2019_s_fy.pdf) | **FY5** | FY1 | vaimenevan värähtelyn mittausaineisto: kuvaaja, sovite, taajuus ja jaksonaika |
| 47 | 2020 kevät | 5 Kiertokäämimittari | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_k_fy.pdf) | **FY6** | FY7 | virtamittarin rinnakkaisvastus ja käämin virta: Kirchhoffin lait ja Ohmin laki |
| 48 | 2020 syksy | 6 Nuppineulat | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2020_s_fy.pdf) | **FY7** | – | sähkömagneetti ja magnetoituminen: virran magneettikenttä ja ferromagnetismi |
| 49 | 2021 kevät | 4 Siltakytkentä | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | **FY6** | – | siltakytkentä: virran suunnat, jännitteet ja vastusten kytkennät |
| 50 | 2021 kevät | 5 Voimat | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | **FY4** | – | voimakuvioiden valinta ja voimien nimeäminen monivalintana |
| 51 | 2021 kevät | 8 Radon | 15 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | **FY8** | – | radonin hajoamisketju ja ionisoivan säteilyn terveysvaikutukset |
| 52 | 2021 kevät | 11 Aurinkopaneeli | 20 | [PDF](https://info.ylioppilastutkinto.fi/hvp/final/2021_k_fy.pdf) | **FY8** | FY6, FY2 | aurinkokennon toiminta: fotonin energia, puolijohteen energiaero ja kennon teho |

## 6. Vertailu opettajan jakaumaan (52 tehtävän otos)

| Moduuli | Opettaja (160) | Odotus 52:ssa | Otos 5a (40) | Otos 5b (12) | Yht. (52) | Ero |
|---|---:|---:|---:|---:|---:|---:|
| FY1 | 4 (2.5 %) | 1.3 | 1 | 0 | 1 | -0.3 |
| FY2 | 9 (5.6 %) | 2.9 | 1 | 1 | 2 | -0.9 |
| FY3 | 24 (15.0 %) | 7.8 | 9 | 0 | 9 | +1.2 |
| FY4 | 25 (15.6 %) | 8.1 | 7 | 2 | 9 | +0.9 |
| FY5 | 27 (16.9 %) | 8.8 | 9 | 1 | 10 | +1.2 |
| FY6 | 22 (13.8 %) | 7.2 | 5 | 3 | 8 | +0.8 |
| FY7 | 24 (15.0 %) | 7.8 | 2 | 1 | 3 | -4.8 |
| FY8 | 25 (15.6 %) | 8.1 | 6 | 4 | 10 | +1.9 |
| Yht. | 160 | 52 | 40 | 12 | 52 | |

Taulukon perusteella: **FY7** −4,8 alle odotuksen; **FY3** +1,2, **FY5** +1,2 ja **FY6** +0,8 hieman yli; FY1 −0,3, FY2 −0,9, FY4 +0,9 ja FY8 +1,9 ovat odotuksen ±2 sisällä. Otos 5b (vanhat kerrat) antoi FY7:lle 1 / 12 (odotus 1,8), joten FY7:n vajaus tulee pääosin otoksesta 5a. Pieni otos antaa jokaiselle luvulle noin ±2–3 kappaleen satunnaisvaihtelun, joten vain FY7:n vajaus on lähellä rajaa (kohta 1).

## 7. Mikä on tulkinnanvaraista ja mitä opettajan tulee ratkaista

Selvästi tulkinnanvaraiset (toinen kohtuullinen luokitus samalle tehtävälle), 12 / 52 = **23 %** > 10 %:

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
| 45 | 2019 syksy t9 Tuulivoimala | FY2 | FY3 (energian muuntuminen, teho) |
| 47 | 2020 kevät t5 Kiertokäämimittari | FY6 | FY7 (käämi magneettikentässä) |
| 52 | 2021 kevät t11 Aurinkopaneeli | FY8 | FY6 (puolijohde) tai FY2 (teho) |

Rajanvedot, jotka muuttavat jakaumaa eniten ja joissa opettajan käytäntö ratkaisee: (1) **mustan kappaleen säteily ja lämpösäteily** (FY7 keskeisissä sisällöissä, mutta sisältö on myös FY3:n ja FY2:n); (2) **kokeelliset tehtävät** (FY1 vai aihemoduuli: otoksessa vain työselostus-tehtävä sai FY1:n); (3) **energiantuotanto ja hyötysuhde** (FY2 vai FY3/FY8); (4) **gravitaatio ja ympyräliike** (FY5 vai FY4). Kysymys opettajalle: noudattaako hänen luokittelunsa tätä rajanvetoa, ja saako monimoduulinen tehtävä (26 / 52) laskea kahteen moduuliin? Mikään ei ole ratkaistu tässä; kohdan 6 luvut ovat vain minun luokitteluni.

## 8. Voiko piirakan julkaista "alustava"-huomautuksella?

- **Ehdoton este on poistunut:** kaikki 16 koetta on tarkistettu mekaanisesti ja rakenne varmistettu (B 185 vaihtoehto a täyttyy tältä osin). Valinnaisuuden vastausmäärät (4 / 7, 2 / 3) ovat vain kevät 2025 → sivuilla; muut kerrat rakenteen ja pisteiden varassa.
- **Sisällöllinen este on edelleen:** >10 % tulkinnanvaraisia (23 %) ja FY7:n poikkeama (3 vs 7,8, p ≈ 4 %), eikä opettajan oma luokitus ole nähtävissä. Kartoituksen sääntö: yli 10 % → tee kaikki 160. Se ei kuulu tähän tehtävään (opettaja ratkaisee); 160 tehtävän oma luokitus maksaisi noin 0,8–1,2 M tokenia.
- **Jos opettaja haluaa julkaista:** huomautus *"alustava pedagoginen luokittelu, ei YTL:n virallinen tilasto; tehtävät 2–11, 16 tutkintokertaa 2019–2026; luokittelu harkinnanvaraista, monimoduulinen tehtävä on luokiteltu yhteen pääosaan"* ja prosentit **kokonaisina lukuina** (ei tehtävämääriä). Suositus: tarkista ensin FY7:n osuus (esim. koko 160 tehtävän FY7-ehdokkaat tai opettajan oma lista), koska se on ainoa moduuli, jonka otos poikkeaa selvästi. Piirakkaa ei ole tehty eikä sivulle ole kirjoitettu lukuja.
- **Sanamuoto toimeksiannossa:** "FY3–FY8 ovat varsin tasaisesti edustettuina" pitää otoksessa yleisesti (FY3–FY8: 49 / 52 tehtävää, mutta FY7 vain 3 / 52 vs odotus 7,8); "FY1:n taitoja tarvitaan myös muiden moduulien tehtävissä" saa tukea: 7 / 40 ensimmäisen otoksen ja 2 / 12 toisen otoksen tehtävää nojaa kuvaajaan, mittaukseen tai kokeen suunnitteluun.

## 9. Mitä jäi tarkistamatta

| Asia | Syy |
|---|---|
| Valinnaisuuden vastausmäärät (4 / 7 ja 2 / 3) ja kokonaispisteet 120 p kerroilta 2019 kevät – 2024 syksy | Ei mainita luetuissa lähteissä; rakenne ja pisteet täsmäävät silti |
| Kevään 2019 lopullinen hyvän vastauksen piirteet -PDF | Vain "prel"-versio löytyi (`final/2019_k_fy.pdf` 404) |
| Kokeen oma katseluversio | `tiedostot…/kokeet/<pvm>_FY_fi/` palauttaa 403; piirteiden sivu/PDF sisältää tehtävänannot |
| Opettajan tehtäväkohtainen luokittelu | Ei saatavilla; vertailu vain jakaumatasolla |
| Tehtävien 1 sisältö | Ei kuulu aineistoon |
