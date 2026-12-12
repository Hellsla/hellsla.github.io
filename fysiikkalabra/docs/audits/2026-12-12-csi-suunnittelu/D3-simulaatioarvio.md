# D3: Kiviruukki CSI, simulaatio- ja työkaluarvio (vaihe 81.0, suunnitelma, ei toteutusta)

2026-12-12. Perustuu `BRIEF.md` kohtaan 14 ja `D1-kartoitus.md`:n §2:een (polut `fysiikkalabra/`-kansiossa, tarkistettu `assets/sims/`-puusta ja `templates/sim-embed.js`:stä). Ei ratkaisusisältöä.
**Ei vahvistettu** = ei tarkistettu koodista tai testattu.

## Periaatteet arvioinnille
1. **Oikea koe ensin**: simulaatio saa olla vain, jos se antaa jotain, mitä oikea koe ei voi (aikaa, vaihtelua, välineen puute, turvallisuus) ja sallii mittaamisen, muuttujien säädön ja johtopäätöksen.
   "Älä rakenna simulaatiota vain siksi, että se näyttää kiinnostavalta" (BRIEF 14). Ei Three.js. Ei analyysityökalua selaimeen (B 249 (12)/B 280): sovitus ja kuvaaja GA Prolla, GeoGebralla tai taulukkolaskennalla.
2. Rakenne: `defineSimAdapter` + `simState`, fysiikka erillisessä `model.js`:ssä ja Node-testi (`tests/models/`), tekstit `lang/` (jaettu) tai `strings.json` (FY14-malli) (`templates/sim-embed.js` r. 438–471; D1 §2.1).
3. Datan käytäntö: mittausdata on aina merkitty "simuloitu" (52-pilotin käytäntö, `docs/audits/2026-12-05-mittausdatan-vienti-suunnitelma.md`); "Mallin oletukset" -laatikko pakollinen (D1 §7 kelpoisuusriski).
4. CSV: mainissa vain TSV-kopio (`templates/inquiry.js`, "Kopioi taulukko"); CSV-vienti 52.1 on jaettu, ei mainissa (D1 §2.1). Pilotissa käytetään TSV-kopiota; 52.1:n jälkeen CSV tulee sellaisenaan.
5. Koot: S = alle ~1 päivä työtä (muutama sata riviä, ei mallia), M = ~2–4 päivää (oma `model.js`, testit, tekstit), L = yli viikko (useita tiloja). Karkeita arvioita; ei vahvistettu.

Lyhenteet suosituksessa: **R** = Rakenna, **RM** = Rakenna myöhemmin, **Ä** = Älä rakenna (korvaaja mainittu).

## Taulukko 1: Fysiikka
| Työkalu | Pedagoginen tarve (mitä oikea koe ei anna) | Säädetään / mitataan | Tukee johtopäätöstä | Nykyinen pohja (D1) | Koko | Riski | CSV | Suositus |
|---|---|---|---|---|---|---|---|---|
| Törmäys- ja videoanalyysi | Käytännössä ei mitään: dynamiikkavaunut ja puhelinvideo toimivat; vain "onnettomuuden" aikaa ei voi toistaa | massat, nopeudet, kitka / x(t), v, liikemäärä, energia | rekonstruktio: nopeus ennen törmäystä, energian häviö | `assets/sims/fy4/fy4-10` (model.js+testi), `fy4-11`, `fy4-12`, `fy4-6`, `fy10-liikemaara`, `tvt-videoanalyysi` | S (vain linkki) | Hash: fy4-sim.js:n muutos vanhentaa FY4-katselmoinnit, älä muokkaa | kyllä (olemassa oleva TSV) | **Ä**: oikea koe + Tracker + olemassa olevat simit. Jarrutusjäljestä nopeuden laskenta: taulukkolaskenta |
| Jäähtymiskäyrä (ajan arvio) | **Ei voi**: oikea jäähtyminen kestää tunteja ja ympäristöä ei voi vaihtaa tunnin sisällä; mallin herkkyys oletuksille on juuri opittava asia | alkulämpö, ympäristölämpötila, massa/eristys (aikavakio τ) / T(t), kohdan aika | aikahaarukka (ei yksittäistä aikaa); epävarmuuden suuruus | `assets/sims/transatlantic/thermal-insulation/{model.js,sim.js}` (Newton, `tests/models/thermal-insulation.test.js`); `fy10-jaahtyminen` (oikea mittaus); `fy3-6` | M | CSI-myytti "tarkka kuolinaika": pakko näyttää haarukka; kaksivaiheinen malli (tasanne) puuttuu eikä sen tieteellistä pätevyyttä ole tarkistettu | kyllä | **R** (pilotti): oikea jäähtymismittaus ensin, malli täydentää; kopio omaan kansioon `assets/sims/csi/` |
| Äänispektrianalysaattori | Spektri nähdään vain tallenteesta; mikrofoni selaimessa ei ole repossa (suunniteltu Ahjo 79 PR 8, ei mainissa); ääniaineisto ei saa olla repossa (D1 §4.3) | tallenne / taajuus, amplitudi, harmoniset | äänilähteen tunnistus vertailu referenssiin | `fy5-13`, `fy5-14`, `fy5-15`, `fy10-aanennopeus`, `fy10-resonanssi`; FFT puuttuu | M–L | selaimen FFT + ääniaineiston jakelu; yksityisyys (mikrofoni) | kyllä | **Ä**: Audacity (spektrikaavio) + opiskelijan oma referenssi; aineisto tauluna/kuvana. Uudelleenarvio, jos Ahjo 79 PR 8 valmistuu |
| Optiikka ja kuva-analyysi | Kuvan mittakaava ja perspektiivi vaativat kuvamittauksen; taitekerroin tehdään oikealla kokeella | kuvan kalibrointi, pisteet / pituus mm | mitat, mittakaavavirhe | `fy7-10…15`, `fy10-taitekerroin`, `fy10-hiuksen-paksuus`; kuvamittari puuttuu | S–M | kuvien oikeudet ja opettajan hyväksyntä | kyllä | **Ä** erillisenä; sama tarve katetaan **kuvamittarilla** (ks. yhteinen rivi alla) tai GeoGebralla |

## Taulukko 2: Kemia
| Työkalu | Pedagoginen tarve | Säädetään / mitataan | Tukee johtopäätöstä | Pohja | Koko | Riski | CSV | Suositus |
|---|---|---|---|---|---|---|---|---|
| Tuntemattomien aineiden analyysi | Oikea koe paras (turvalliset mallinäytteet, kontrollit); virtuaali vain jos reagenssit puuttuvat. Hakutaulukkosimu vähentää päättelyn | testi ja näyte / havainto (väri, liukoisuus, pH, johtavuus) | aineen tunnistus vertailunäytteisiin | ei mitään (`grep`-osumaa ei ole); `fy4`-tyyppistä pohjaa ei ole | M | muuttuu reseptiksi (arvaaminen); kemikaaliturva-asiat | osin | **Ä**: oikea koe + vertailutaulukko ja päätöspuu paperilla/`kuva`. Palaa, jos välineistö ei riitä |
| Kromatografia | Oikea paperikromatografia on halpa ja turvallinen, ensisijainen. Simu: vain toistettavuuden/liuottimen vertailu ja Rf-laskenta valokuvasta | liuotin, ajoaika / Rf = $d_\text{aine}/d_\text{liuotin}$ | seoksen komponentit, vertailu | ei simulaatiota; **kuvamittari** laskee Rf:n | S (mittari) / L (virtuaalilabra) | virtuaalilabra jää koristeeksi; kemian tiedekatselmoija puuttuu | kyllä | **Ä** virtuaalilabralle; **R** pilotissa **kuvamittari** (ks. yhteinen rivi). RM, jos poolisuusvertailu halutaan |
| Spektrofotometri + kalibrointisuora | Spektrofotometriä ei ole vahvistettu (D1 §5); simu antaa Beer–Lambert-datan ja suoran sovituksen ilman laitetta | pitoisuus, aallonpituus / A = $-\lg T$, kalibrointisuora, tuntematon c | pitoisuus ± epävarmuus | `fy8-12`/`fy8-13` (eksponentiaalinen vaimeneminen), `fy1-4` (suoran sovitus), `fy8-2` (spektri) | M | tarkkuuden illuusio; kemia-/tilasto-katselmoija | kyllä | **RM** (vaihe D, ei pilotissa); vaihtoehto: puhelimen kamera/väritarkistus + Python tai GA Pro |

## Taulukko 3: Biologia
| Työkalu | Pedagoginen tarve | Säädetään / mitataan | Tukee johtopäätöstä | Pohja | Koko | Riski | CSV | Suositus |
|---|---|---|---|---|---|---|---|---|
| Virtuaalimikroskooppi | Mikroskooppeja ei vahvistettu Ahjossa (D1 §5); jaetut kuvat antavat kaikille samat näytteet ja mitattavan mittakaavan | kuva, zoom, kalibrointi / halkaisija µm, määrä | kuitutyyppi, vertailu | ei; LUMA-tutorin mikroskooppikortti `jaksot/lumatutor/kohteet/mikroskooppi.json` (`idea`) | M (kuvamittari + zoom) / L (monitila) | kuvat tehtävä itse (synteettiset/oikeudet) + opettajan hyväksyntä; biologia-tiedekatselmoija | kyllä | **R** (pilotti, minimi): kalibroitu kuvamittari; oikea mikroskooppi ensisijainen. Monitilainen virtuaalimikroskooppi: **Ä** |
| DNA-elektroforeesi | Oikea geeli ei onnistu tavallisessa lukiossa; opiskelijoiden DNA kielletty; keinotekoiset profiilit | fragmenttien matka / log(koko) vs. matka, koon arvio | profiilien vertailu, tilastollinen tulkinta | `fy7-2`, `fy6-11` vain etäisesti; geeliä ei mallinnettu | M | väärä käsitys "sormenjälki on varma"; näytteet vain keinotekoisia | kyllä | **RM** (vaihe D): staattinen keinotekoinen geelikuva + kuvamittari + puolilogaritminen kuvaaja GeoGebralla; liikkuvaa geelisimulaatiota ei tarvita: **Ä** |
| Näytteiden tunnistus (siitepöly, kasvinosat) | Tunnistusavain ja laskenta tarvitsevat kuvia; määrällinen aineisto (laskenta, mitat) | kuvasarja / koko, määrä, osuus | lajisuhde, edustavuus | ei | S–M | kuvat; biologia-tiedekatselmoija | kyllä | **Ä** omana simuna: tulostettava avain + kuvamittari + laskenta taulukossa |

## Taulukko 4: Yhteiset
| Työkalu | Pedagoginen tarve | Säädetään / mitataan | Tukee johtopäätöstä | Pohja | Koko | Riski | CSV | Suositus |
|---|---|---|---|---|---|---|---|---|
| **Kuvamittari** (uusi, yhdistää optiikan, kromatografian, mikroskopian, geelin) | Mittaus kuvasta (Rf, kuidun halkaisija, geelin vyöhykkeen matka): sama työkalu 4:ään tarpeeseen | kuvan kalibrointi (kaksi pistettä), mitattavat pisteet / etäisyys | mitattu suure + epävarmuus (lukutarkkuus) | ei; `flSimDrag` (58.1, ei mainissa) | M | kuvat ja lisenssit; kosketustarkkuus puhelimella | kyllä | **R** (pilotti) |
| 2D-rikospaikka | Paikka ja todisteiden sijainti yhtenä kuvana | merkinnät / ei mittausta | hypoteesien rajaus (sijainti) | SVG + `kuva`-lohko (`jaksot/README.md`) | S | tarpeeton monimutkaisuus; ei Three.js | ei | **R** (pilotti, staattinen SVG + numeroidut merkinnät, `luonnokset/03`) |
| Tutkintamatriisi (tutkintataulu) | Todisteiden ja hypoteesien yhteys; BRIEF 15; ei pisteytystä | opiskelija valitsee tuki/ristiriita / ei mittausta | argumentti, ei tulos | ei; `templates/selfassess.js` vain tavoitteille | M | automaattinen "ratkaisu" kielletty; lupa teksteille | JSON-vienti | **R** (pilotti, `luonnokset/04`) |
| Aikajana | Tapahtumien ja kertomusten ristiriidat | tapahtumat / ajat | aikarajaukset | `assets/sims/transatlantic/space-timeline` (`sim.js`; mukautettava, ei vahvistettu) | S–M | paljastaa tapahtumakulun, jos tekijä ei varo | ei | **RM**; pilotissa taulukko Tutkintakansiossa |
| Tilastollinen päättely (herkkyys, spesifisyys, ehdollinen todennäköisyys) | Miksi herkkä testi ei tarkoita luotettavaa positiivista: esitetään luonnollisina frekvensseinä (1000 näytettä), ei kaavana | esiintyvyys, herkkyys, spesifisyys / osuus oikeista positiivisista | testin luotettavuuden rajat, **ei** syyllisyyspistettä | ei; `fy8-9` (`mulberry32`-siemen, uudelleenkäytettävä), `scripts/test_onnenpyora.py` | M | väärin tulkittu "syyllisyys %" (kielletty BRIEF 10); matematiikka-/tilastokatselmoija | ei tarvetta (taulukko) | **RM** (vaihe D, luku 12 / DNA-luku); esimerkit vain laboratoriotestistä |

## Yhteenveto
Rakenna: jäähtymismalli (pilotti), kuvamittari (pilotti), rikospaikka-SVG (pilotti), tutkintataulu (pilotti). Rakenna myöhemmin: spektrofotometri+suora, DNA-geelin analyysi (staattinen), tilasto, aikajana.
Älä rakenna: törmäys-/videolaboratorio, äänispektri (nyt), optiikan oma sim, tuntemattomien aineiden analyysi, kromatografian virtuaalilabra, monitilainen virtuaalimikroskooppi, näytteentunnistus-sim, DNA-geelin liikkuva sim.
Korvaajat: Audacity, GeoGebra, Tracker, Python, GA Pro (ei kopioida repoon; viittaus, kuten `content/fi/tvt/`-ohjeet).

## Pilotin (vaihe B) rakennettavat osat, prioriteetti ja minimitoteutus
Pilotti: FY Lämpöjäljet, KE Kromatografia, BI Mikroskopia ja biologiset kuidut + alustava tutkintataulu (BRIEF 20).
| # | Osa | Minimitoteutus | Jaettu muutos? | Riippuvuus |
|---|---|---|---|---|
| 1 | Kurssin pohja (rekisteririvi, `units.py`-nollakoe, `csi/`-validointi, `ci_scope.py`) | tyhjä `csi-00`-yksikkö läpäisee CI:n | **kyllä, yksin**: `local-courses.json`, `scripts/units.py`, `scripts/ci_scope.py`, workflow (D2 B8 S-a…c) | ennen kaikkea muuta |
| 2 | Tutkintakansio: rikospaikka (SVG) + todisteluettelo + tutkintataulu + päiväkirja | `tyokalut/csi/index.html`, vanilla JS, `localStorage` `csi:…`, JSON-vienti/tuonti; ei sim-sovitinta | ei (oma kansio); `lang/`-tekstit **[OL]**, jaettu jos `lang/`-polku valitaan | 1 |
| 3 | Jäähtymismalli | `assets/sims/csi/jaahtyminen/{model.js,sim.js}`: kopio `thermal-insulation`-mallista (yksi τ), ympäristö ja alkulämpö säädettävissä, aikahaarukka näkyviin; `tests/models/`-testi; "Mallin oletukset" | **kyllä (pieni)**: `lang/`-tekstit tai `strings.json`, `tests/sims/<id>.json`, `STATIC`-rivi vain jos staattinen | 1; ei 52.1 (TSV riittää) |
| 4 | Kuvamittari | `assets/sims/csi/kuvamittari/`: kuva + kaksi kalibrointipistettä + pistemittaus + taulukko (TSV-kopio); kokeilee Rf (KE) ja halkaisija (BI) | kuten 3; sovitinsopivuus (`defineSimAdapter`, ei piirtotilaa) ei vahvistettu | 1, kuvat (todistekortit, **[OL]** uusille kuville) |
| 5 | Todisteaineisto pilotille | kromatogrammi- ja kuitukuvat, CSV (lämpötila-aikasarja) `csi/cases/case-001/`; vain opiskelijalle turvallinen | ei; CI-vartija `test_csi_ei_avainta.py` (jaettu osa kohdassa 1) | käsikirjoitus (muu tehtävä) |
| 6 | Katselmointi | kolme nykyistä katselmoijaa; kemia/biologia/tilasto erikseen (ohje, ei uusia agentteja pilotissa) | `.claude/` jaettu, jos agentit lisätään | – |

Ei pilotissa: spektrofotometri, elektroforeesin analyysi, tilastosimu, aikajana, CSV-vienti kokeisiin (52.1), edistymisen vienti (80.1), käsitekortit, uusi teema (D2 A5: suositus erillinen pieni PR).
Jaettujen muutosten järjestys (yksi kerrallaan, ei 80.1/52.1/58.1/79.1b/S3 kanssa samaan aikaan): kohta 1 → (teema) → kohta 3 `lang/`-tekstit → kohta 4.
