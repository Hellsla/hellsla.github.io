# Opettajan työkalujen tarkistus 2026-12-23

Toimeksianto (opettaja 23.12.2026): tarkista opettajan työkalut käyttämällä niitä kuten luokassa. Vain raportti: sivuja, sisältöä ja koodia ei ole muutettu.

## Miten tarkistettiin

- Sivusto rakennettiin paikallisesti (`build.py`, `palautus_tasks.py`) ja käytettiin Playwright/Chromiumilla: 1920×1080, 1280, 768 ja 390 px; hiiri, kosketus ja näppäimistö. Vain keksittyjä nimiä, ulkoiset pyynnöt estetty.
- Olemassa olevat `test_palautus.py`, `test_luokkatyokalut.py`, `test_luokka_ryhmat.py` ja `test_onnenpyora.py` menevät läpi. Ne eivät huomaa alla olevia kahta kriittistä virhettä.
- **Ei kokeiltu:** oikea laite tai videotykki, kuultu ääni (AudioContext korvattiin tynkällä), selaimen aito koko näyttö ja sen Escape, ruudunlukija, Firefox ja Safari, Kysely-palvelu itse, pitkään taustalla olleen välilehden hidastus, tulostus.

## Työkaluittain

| Työkalu | Mitä kokeiltiin | Toimiiko |
|---|---|---|
| Ruukkitaulu (`luokkanaytto.html`) | ajastin, kello, onnenpyörä (1 ja 40 nimeä, reiluus), tiimit, nimilista ja CSV, tuntirunko, teksti, kaavat, kuvat, kynä, taulut (tallennus, vienti, tuonti, uudelleenlataus), laskin, koko näyttö, FI/EN | Pääosin kyllä. Puutteet: V3–V6 |
| Ajastin, kehäajastin (fi, en) | käynnistys, tauko, nollaus, valmiit ajat, 21 omaa aikaa, loppu, koko näyttö, F ja välilyönti, ohjausosoite | Kyllä. Lopun näkyvyys, näppäimet |
| Sekuntikello (fi, en) | väliajat, CSV ladattu ja luettu, tilastot, koenäkymä, 1 h kellohyppy | Kyllä. Laskenta täsmää |
| Oppitunnin rytmitys (fi, en) | vaiheet, aloitus, tauko, siirtymät, kellohypyt, pohjat (20 raja, rikkinäinen data) | **Logiikka kyllä, vaiheen aika ei näy (K2)** |
| Onnenpyörä | 0–100 numeroa, oma lista, pyöräytys, poisto, iso näkymä, 200 000 arvontaa | Arvonta tasainen, **osoitin näyttää väärin (K1)** |
| Ryhmäjako ja pöytäkartta | n = 1–40 kaikilla koilla ja määrillä, 20 000 jakoa, raahaus, PNG/SVG, iso näkymä | Jako reilu. Oppilaita voi kadota kartalta (V1, V2) |
| Joukkueiden pisteet | pisteet, kumous, 2–8 joukkuetta, iso näkymä | Kyllä. Ylivuoto pienellä näytöllä |
| Arviointityökalu (Työkalut-sivun lataus) | `test_palautus.py` (keksityt palautukset), lataus sivulta, avaus 1920 ja 390 | Kyllä (automaattitesti; ei käyty käsin läpi) |
| Työkalut-sivu (fi, en, fi-easy), Luokkahuonetyökalut (fi, en), kyselyn liittymissivu | linkit, konsoli, leveydet, tallennus | Linkit toimivat. Sijoittelu ja tekstit: S1–S4 |
| Ahjon sivut ja tuntikortit | linkit työkaluihin | Ei yhtään suoraa linkkiä (S1) |

Yksityisyys: onnenpyörä, ryhmäjako ja joukkueet eivät tallentaneet mitään eivätkä lähettäneet pyyntöjä. Rytmitys tallentaa vain avaimen `luokka:v1:rytmitys` (Tallenna-painikkeesta). Ruukkitaulu tallentaa asetukset, korttien paikat, tuntirungon ja valittaessa nimilistan localStorageen sekä taulut IndexedDB:hen. Ilman Kyselyä tai liitettyä verkkokuvaa ulkoisia pyyntöjä ei näkynyt.

## Löydökset

Merkintä: **[J]** = jaettu (usean työkalun yhteinen tiedosto tai `scripts/`), **[T]** = työkalukohtainen. Polut `fysiikkalabra/`. ✔ = koordinoiva tarkistaja toisti itse; muut testaaja toisti.

### Kriittiset

**K1 ✔ [T] Onnenpyörä näyttää eri kohtaa kuin ilmoittaa** (`tyokalut/luokka/onnenpyora.js:119-126`). Toisto: avaa sivu ("Poista arvottu" on oletuksena päällä), pyöräytä. NYT: tulos 5, osoitin lohkolla 4; pyörä piirretään uudelleen ilman arvottua vanhalla kulmalla → UUSI: arvottu lohko pysyy osoittimen alla korostettuna ja poistetaan vasta seuraavan pyöräytyksen alussa. ![](01-pyora-tulos.webp)

**K2 ✔ [T] Oppitunnin rytmityksen jäljellä oleva aika on näkymätön** (`tyokalut/luokka/aika.css:71-72`). Toisto: Aloita oppitunti. NYT: kirjasinkoko 0 px (leveys 0), koska `.stage{align-items:center}` kutistaa `container-type`-elementin → UUSI: `.pc .face{align-self:stretch}` ja koko esim. `min(22cqw,30vh)` (pelkkä venytys antaa 320 px ja työntää painikkeet ruudun alle). Testiin näkyvän koon tarkistus (`scripts/test_luokkatyokalut.py`, [J]). ![](02-rytmitys-aika-puuttuu.webp)

### Vakavat

**V1 [T] Oppilas katoaa pöytäkartasta, kun kaksi nimeä lyhenee samaksi** (`ryhmajako-poydat.js:88-89`, `ryhmajako.js:46-50`). Toisto: listassa "Aino Testinen" ja "Aino Tuomainen", lukitse toinen pöytä ja jaa uudelleen. NYT: 7/8 paikalla ilman ilmoitusta → UUSI: tunnista henkilöt rivinumerolla; erota lyhenteet ("Aino Te", "Aino Tu").

**V2 [T] Paikkojen vähentäminen tai pöydän poisto pudottaa oppilaita** (`ryhmajako-poydat.js:139-144`). Toisto: 24 oppilasta, paikat 4 → 3, tai "Poista viimeinen pöytä". NYT: 23 kartalla, ei ilmoitusta; lukittukin pöytä poistuu → UUSI: heti "Ilman paikkaa: N".

**V3 [T] Tuotu taulutiedosto voi ajaa koodia** (`luokkanaytto.html:3262` ja tuonti `:3327`, juurikopio samoin). Toisto: tuo JSON, jonka `html`-kentässä on `<img src=x onerror=…>`. NYT: koodi ajetaan, se pystyy lukemaan tallennetun nimilistan ja ajetaan uudelleen latauksen jälkeen → UUSI: puhdista tuotu HTML sallittujen elementtien ja attribuuttien listalla. Koskee tilannetta, jossa opettaja avaa toiselta saadun tiedoston.

**V4 [T] Kaksi ikkunaa hävittää tekstiä** (`luokkanaytto.html:3203-3215`). Toisto: sama taulu kahdessa välilehdessä, kirjoita A:ssa, sitten B:ssä, avaa uudelleen. NYT: A:n teksti katoaa → UUSI: vanhentunut ikkuna huomaa uudemman version ja varoittaa.

**V5 [T] Roskakori poistaa myös muistetun luokkalistan ilman varmistusta** (`luokkanaytto.html:2781, 2848`; myös "Unohda lista"). NYT: lista poissa, ei peruutusta → UUSI: "Poistetaanko tallennettu nimilista?".

**V6 [T] Näppäimistö** (`luokkanaytto.html:2982-2984` ja `:1959`). (a) Välilyönti Kello- tai EN-painikkeen kohdalla ei paina painiketta vaan käynnistää piilossa olevan ajastimen, joka soi 5 min päästä. (b) Tekstialueelta ei pääse pois sarkaimella (Tab ja Shift+Tab sisentävät, Esc ei vapauta) → UUSI: painike saa välilyönnin; piilossa oleva ajastin avataan ennen käynnistystä; Esc + Tab poistuu tekstistä.

**V7 [J] Välilyönti toistaa juuri painetun napin** (`aika.js:107`, `kehaajastin.html:994`). NYT: Väliaika-napin jälkeen välilyönti ottaa toisen väliajan eikä pysäytä; "10 min" -valinnan jälkeen ei käynnistä; juuri avatulla ajastinsivulla välilyönti ja F eivät tee mitään (kohdistus ei ole kehyksessä) → UUSI: siirrä kohdistus hiiripainalluksen jälkeen ja välitä näppäimet kehykseen; ohita `e.repeat`.

**V8 [J] Uudelleenlataus, kielenvaihto tai linkki hävittää kaiken varoittamatta** (aikatyökalut, onnenpyörä, ryhmäjako, pisteet). NYT: ei kysymystä → UUSI: `beforeunload`, kun ajastus käy tai on pisteitä, väliaikoja, arvottuja tai oma lista. Sekuntikellon Nollaa (`aika.js:162`) poistaa väliajat yhdellä painalluksella → kumous.

**V9 [T] Rytmityksen Muokkaa nollaa käynnissä olevan tunnin** (`aika.js:215, 295`). NYT: 10 min kohdalla Muokkaa + Aloita aloittaa vaiheesta 1 → UUSI: "Palaa tuntiin" säilyttää ajan ja äänirastin.

**V10 [T] "Aika loppui" näkyy huonosti** (`kehaajastin.html:116`). NYT: 0:00 vaaleanpunaisella valkoisella (noin 1,9:1), muu merkki vain ääni → UUSI: tummansininen 0:00 vaaleanpunaisella pohjalla. ![](06-ajastin-loppu.webp)

**V11 [T] Pöytäkartalla tavalliset nimet katkeavat, myös isossa näkymässä** (`luokka-ryhmat.css:129-136`). NYT: 8 nimestä 4 katkeaa 1920 px:llä lähes tyhjällä kartalla → UUSI: yksi nimi riviä kohti tai leveämpi pöytä, fontti vapaan tilan mukaan. ![](03-poytakartta-nimet.webp)

**V12 [T] Yli 24 vaihtoehdon pyörässä ei näy yhtään numeroa** (`onnenpyora.js:22, 75`): koko luokalla (25–40) pelkkä värikiekko → UUSI: numerot 40 asti säteen suuntaan. ![](04-pyora-30.webp)

### Kohtalaiset

- [T] Pyörän kenttien muokkaus kesken pyörinnän antaa väärän kohdan (`onnenpyora.js:158-167`) → lukitse kentät pyörinnän ajaksi.
- [J] Isosta näkymästä puuttuvat "Jaa uudelleen" ja "Palauta kaikki" (`luokka-ryhmat.css:86`); loppuun arvottu pyörä on umpikuja → toiminnot näkyviin. ![](05-pyora-iso-umpikuja.webp)
- [J] Iso näkymä vuotaa yli: 40 oppilasta koolla 4 (1211/1080 px), 8 joukkuetta 1280×720 (+/− piiloon) → skaalaus määrän mukaan.
- [T] Ryhmäjako: Enter pöydän nimikentässä arpoo ryhmät uudelleen (`ryhmajako.js:85`); pilkuilla liitetty lista on yksi rivi (`:43`); vanha jako jää näkyviin asetuksia muutettaessa ja virheen kohdalla, tyhjä "Määrä" antaa väärän virheilmoituksen (`:56-77`); Ryhmät ja Pöydät ovat kaksi eri arvontaa (`ryhmajako-poydat.js:86-96`, koodin perusteella).
- [T] Ruukkitaulu: päiväys "23. Joulukuuta" → "23. joulukuuta" (`luokkanaytto.html:315`, `text-transform:capitalize`) ![](09-ruukkitaulu-paivays.webp); kuvan siirtokahva peittää "Teksti kuvaan" -tekstin (`:234, 1805`) ![](08-ruukkitaulu-kahva.webp); CSV:n `Sukunimi;Etunimi` -otsikko arvotaan oppilaana ja etunimet puuttuvat (`:2808`); ajan "2.30" tulkitaan 2:18:ksi ja virheellinen syöte palautuu hiljaa (`:2026-2050`); Kysely-kortti jää tyhjäksi ilman virheilmoitusta, kun palvelu ei vastaa (`:2113`) ![](10-ruukkitaulu-kysely.webp); liitetyn HTML:n verkkokuva haetaan ulkoiselta palvelimelta (`:1695`).
- [T] Ajastimen numerot pienet: 62 px 1920-näytöllä, sekuntikellossa 216 px (`kehaajastin.html:105-108`). Ajan päättyminen ei näy välilehden otsikossa. `?min=` ei välity kehykselle (`luokka/ajastin.html:21`).
- [T] Rytmitys: pitkä yhtenäinen vaiheen nimi leventää sivun (`aika.css:69`) → `overflow-wrap:anywhere` ![](07-rytmitys-pitka-nimi.webp); 21. pohjasta virhe "Selain ei salli tallennusta" → "Enintään 20 pohjaa"; sama nimi korvaa ja Avaa/Poista toimivat kysymättä (`aika.js:303-307`).
- [T] Ilman Fullscreen-APIa (iPhonen kaltainen) ajastimen koko näyttö ei suurenna kehystä eikä Escape pura tilaa (`kehaajastin.html:1014`, `ajastin-kehys.js`).

### Koontisivut, tekstit ja yksityisyys

- **S1 ✔ [J] Työkaluihin ei pääse tunnilta suoraan.** Vain Työkalut-sivu (fi, en, fi-easy) linkittää niihin. Ahjon tuntikorteilta ja oppitunneilta tie on ylävalikko → Opettajalle → vieritys videon ja pedagogiikkatekstin ohi: painike on 1724 px sivun ylälaidasta 1920×1080-näytöllä, 1838 px puhelimella (`scripts/build.py:279-284`) → UUSI: työkaluosiot ennen videota. ![](11-opettajan-sivu.webp)
- **S2 ✔ [J] Alatunniste lupaa Tallenna-painikkeen, jota useimmissa työkaluissa ei ole** (`luokka.js:41, 48`). NYT: "Valinnat tallentuvat vain tähän selaimeen, kun painat Tallenna." → UUSI: "Mitään ei lähetetä. Vain oppitunnin pohjat tallentuvat, kun painat Tallenna."
- **S3 ✔ [J] Tietosuojasivu ei mainitse opettajan työkaluja** (`content/{fi,en,fi-easy}/tietosuoja.md`): ei rytmityspohjia eikä Ruukkitaulun nimilistaa ja tauluja. Tekstiehdotus on jo `docs/audits/2026-12-12-ahjo-opettajan-tyokalut/PR2.md`:ssä, mutta sitä ei ole viety sivulle; lisäksi Ruukkitaulu pitää mainita. Lisäksi arviointisivu tallentaa localStorageen avaimen `ruukkilabra:arviointi:…` (pisteet opettajan selaimessa), mikä kannattaa mainita samassa.
- **S4 [T] Pienet tekstit:** "1 vaihetta" → "1 vaihe"; 13. tuntirungon vaihetta ei voi lisätä, mutta nappi näyttää aktiiviselta eikä kerro rajaa (`luokkanaytto.html:2234-2304`); välilehden otsikko "Kiviruukki Classroom Screen" suomenkielisenä (`:7`); ohje lupaa "Etunimi S.", tulos "Aino V" (`:2401`); EN-näkymässä "Lisää kuva", "Tulostaulu", "Kehäajastin"; "Tallenna"/"Avaa" haaleat (noin 3,1:1); "Koenäkymä" → "Mittausnäkymä"; "Etunimi S" → "Lyhennä: etunimi ja sukunimen alkukirjain"; ajastimessa Aloita/Tauko, muissa Käynnistä/Pysäytä; etusivukortti "1–45 min", vaikka valmiit ajat ovat 1–30; Ruukkitaululta ei ole linkkiä takaisin sivustolle. Uudet käyttöliittymätekstit vaativat opettajan hyväksynnän.

### Tunnetut (ei uusia)

Ruukkitaulun yläpalkki ei himmene koko näytössä (84.L3); ajastimen numerot Ruukkitaulussa (84.L9); 390 ja 768 px:n puutteet (84.L5/L7); taulun poistoa ei voi perua (84.L13). Ajastimesta tietoisesti poistetut +1/+5 ja "Aika loppui" -teksti (yhteenveto 2026-12-14).

## Viisi ehdotusta, jotka säästäisivät eniten opettajan aikaa

1. **Luokkalista kerran:** vapaaehtoinen "tallenna tälle laitteelle" (useampi nimetty ryhmä), jota Ruukkitaulu, onnenpyörä, ryhmäjako ja pisteet käyttävät; samassa "Poissa tänään" napauttamalla. Vaatii tietosuojatekstin.
2. **Työkalut yhden painalluksen päähän:** linkki ylös Työkalut-sivulle ja Ahjon tuntikorteille (ajastin valmiilla ajalla, `ajastin.html?min=10`).
3. **Rytmitys ja tuntirunko valmiina:** viimeisin tunti muistetaan latauksen yli, nimettyjä runkoja kurssia kohti, ja linkki, jossa vaiheet ovat osoitteessa.
4. **Isoon näkymään "Uudelleen" ja "Kumoa"**, niin että vahingossa tehty arvonta tai jako palautuu projektorilta poistumatta.
5. **Iso ajastinnäkymä yhdellä napilla** (Ruukkitaulu ja Ajastin), suuret numerot ja selvä loppunäkymä, joka näkyy luokan perälle ilman ääntä.

## Ehdotettu järjestys korjauksille

Ensin K1 ja K2 (pieniä, työkalukohtaisia), sitten V1–V3 ja V5, sitten yhteinen näppäimistö- ja varoituskorjaus (V7, V8). Ruukkitaulun korjaukset tehdään sekä `tyokalut/luokkanaytto.html`:ään että juurikopioon `kiviruukki-classroom-screen.html`.
