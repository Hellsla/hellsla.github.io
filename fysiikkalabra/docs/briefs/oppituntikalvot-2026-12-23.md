# Oppituntikalvot kaikille luvuille (työjono 87.20, 23.12.2026)

Opettajan toimeksianto (sanatarkasti): "Prepare to make this type of presentations for all lessons. Pen symbol, boxes
etc. But keep distinct ruukkilab vibe style and colors. These are for my lessons."

Tila: pohja ja pilotti fy5-3 (16 kalvoa, suomeksi). Opettaja valitsi tyylin A "Vihko" (B 760); se on pohjassa. Muita
lukuja ei ole tehty. Opettaja katsoo sarjan ja hyväksyy tekstit ennen kuin mitään yhdistetään.

## 1. Mitä tehtiin

| Osa | Tiedosto |
| --- | --- |
| Lähde (yksi per luku) | `content/fi/<kurssi>/<luku>/kalvot.json` |
| Vain kalvojen kuvat | `lessons/<kurssi>/<luku>/kalvot_figures.py` |
| Rakennusskripti | `scripts/oppituntikalvot.py` (`build.py` kutsuu sitä) |
| Tyylit ja simulaatiosivu | `assets/shared/oppituntikalvot/` |
| Testi | `scripts/test_oppituntikalvot.py` |
| Kuvat | `docs/audits/2026-12-23-oppituntikalvot/` (kaikki 16 kalvoa arkeilla `kalvot-1…3.png`, neljä kalvoa täysikokoisina) |

Moottori on sivuston oma `esitykset/kalvot.js`: ei reveal.js:ää, ei ulkoisia kirjastoja eikä pyyntöjä. Kokeile: rakenna
`python3 scripts/oppituntikalvot.py --write preview/kt` ja avaa `preview/kt/kalvot/index.html` paikallisen palvelimen
kautta.

## 2. Kalvotyypit

Jokaisella laatikkotyypillä on oma väri, kuvake ja nimi, joten ne erottuvat ilman väriäkin.

| `type` | Nimi kalvolla | Kynä oletuksena | Käyttö |
| --- | --- | --- | --- |
| `title` | (otsikkokalvo) | selite | luvun numero ja nimi, 3 käsitettä, iso kuva |
| `muistiinpano` | Muistiinpano | kyllä | ydinasia vihkoon: määritelmä, kaava, suureet, pieni kuva |
| `teoria` | Teoria | ei | sama kuin muistiinpano, mutta ei kirjoiteta |
| `esimerkki` | Esimerkki | ei | tehtävänanto a ja b, kuva |
| `ratkaisu` | Ratkaisu | ei | vaiheet a ja b, periaate, yhtälö, sijoitus, vastaus |
| `ennusta` | Ennusta | ei | vaihtoehdot A–D (kuvat tai teksti), oikea korostuu |
| `pohdi` | Pohdi | ei | kysymys ja perustelu, mieluiten kuvan kanssa |
| `tilanne` | Tilanne | ei | sama ilmiö eri tilanteessa, voimakuvio |
| `kokeile` | Kokeile | ei | luvun simulaatio koko kalvolla, otsikolla tai ilman |

### Kynän sääntö

Kynä tarkoittaa aina ja vain: **kirjoita vihkoon** (ruudunlukijan nimi "Kirjoita vihkoon"). Opettaja 23.12.2026
(sanatarkasti): "Huom jokaisessa kalvossa ei voi olla kynä" ja "Yksi esim kynä". Kynä on siis harvinainen:

- kalvon `"pen": true|false` ratkaisee; oletus on kynä vain `muistiinpano`-kalvolla;
- enintään 5 kynää lukua kohti ja enintään kolmasosa kalvoista, ei kolmella peräkkäisellä kalvolla;
- täsmälleen yhden esimerkin ratkaisukalvolla on kynä (`"pen": true`), muilla ei;
- teoria, jota ei kirjoiteta, on `teoria`, ei `muistiinpano`.

Kynäkalvot ovat ruutupaperia marginaaliviivalla, muut kalvot sileitä. Testi kaataa rajojen ylityksen.

### Tyylin luokat (`assets/shared/oppituntikalvot/oppitunti.css`)

Työntekijä ei kirjoita CSS:ää; luokat syntyvät lähteestä: `.slide.k-<tyyppi>` (kalvo), `.kbox` (arkki), `.bh`, `.badge`,
`.pen` (otsikkorivi), `.cols` (`"cols": "c46"` tai `"c64"`), `.stack`, `.step`/`.sk` (vaiheet a, b), `.math.key`
(pääkaava), `.sym`, `.ans` (vastaus), `.fig`, `.simbox`.

## 3. Lähdemuoto

`kalvot.json`: `id`, `title`, `calc` (lisälaskut Python-lausekkeina) ja `slides`. Kalvolla on `type`, `title`, `left` ja
`right` (lohkot) sekä `notes` (opettajan muistiinpano, ei näy kalvolla). Lohkot: `p`, `h`, `math` (`"key": true`
pääkaavalle), `answer`, `symbols`, `list`, `fig`, `img`, `options`
(`[{"fig": …} tai {"text": …, "right": true}]`; `"thick": true` paksuntaa ohuet viivapiirrokset). Jokainen lohko on oma paljastusvaiheensa, ellei
`"f": false`; sama `"f": "nimi"` yhdistää lohkot.

- **Kotitehtävän ratkaisua ei näytetä tunnilla:** esimerkki ei saa olla luvun tehtävä (ei sama teksti eikä samat
  lukuarvot). Käytä luvun tekstin esimerkkiä tai uusia lukuarvoja; testi kaataa, jos kalvolla on tehtävä.
- Luvut eivät ole käsin kirjoitettuja: `{n:avain:merkitsevät}` haetaan luvun `lesson-answers.py`- ja
  `answers.py`-laskuista tai `calc`-kentästä. Vastaus lasketaan, ei kirjoiteta.
- Kuvat: `"fy5-3/nimi"` on luvun oma kuva (`figures.py`), `"kalvo/nimi"` vain kalvojen kuva.

### Kuvien uudelleenkäyttö

1. Käytä ensin luvun omaa kuvaa sellaisenaan. `"crop": "x y leveys korkeus"` rajaa tyhjän paperin pois.
2. `nimiot.js` suurentaa kuvan nimiöt vähintään leipätekstin kokoisiksi; kuvaan ei kosketa.
3. Jos nimiö osuu viivaan tai toiseen nimiöön, tee `kalvot_figures.py`:hyn kuva, joka kutsuu luvun kuvaa ja siirtää
   vain sen nimiön (malli `two_radii`). Luvun `figures.py`:tä ei muuteta: se vanhentaisi katselmukset.
4. Uusi kuva vain, kun tilannetta ei ole (malli: `puck`, `car`, `sat`, `drum`, `wheel`). Voimat erilliseen
   voimakuvioon (`fbd.py`), vektorit `\overline`, värit sivun mukaan.
5. Jätä rajaukseen sama vähintään 30 yksikön marginaali joka puolelle.
- Kaavoissa `\qv \qa \qf` värittävät nopeuden, kiihtyvyyden ja voiman samoin kuin kuvissa.
### Opit pilotista (koskevat jokaista lukua)

- Teksti ja kuva täyttävät kalvon: kuva isoksi (`crop` pois tyhjä paperi), palstat alkavat samalta riviltä. Kuvaton
  kalvo kasvattaa tekstinsä itse; kuvallisella kalvolla testi varoittaa, kun yli 45 % arkista on tyhjää.
- Myös `pohdi`-kalvolle kuva, kun tilanteen voi piirtää.
- Desimaalipilkku kuten sivulla (`{,}` kaavoissa); luvut aina `{n:…}`-kentillä.
- Vastaukset ja ratkaisuvaiheet omina paljastusvaiheinaan: mitään vastausta ei näy ennen painallusta.
- Simulaatiolle ei tehdä mitään: ohjaimet sovittuvat kehykseen (kutistuvat tai asettuvat kahteen palstaan), ja testi
  kaataa, jos ohjain jää kehyksen ulkopuolelle. Myös FY3:n luvun oma `sim.js` toimii.
- Valokuvan tekijä ja lisenssi tulevat kalvolle itsestään (`photos.json`); kuvaa ilman tietoa ei hyväksytä. Luvun oma
  piirretty aloituskuva ei ole valokuva.
- Jos luvussa on yksi esimerkki, tunniste on "Esimerkki" ja "Ratkaisu" ilman numeroa (skripti poistaa numeron).
- Simulaatio latautuu vasta kalvolla. Page Down ja Page Up toimivat myös, kun kohdistus on simulaatiossa.

en ja fi-easy: sama rakenne tiedostoon `content/<kieli>/…/kalvot.json`; pilotti on vain suomeksi.

## 4. Mikä rakentuu itsestään ja mikä kirjoitetaan käsin

Itsestään: HTML, simulaatiosivu, numerot, kaavojen ladonta, luvun omat kuvat ja valokuvat, opettajan sisällysluettelo,
tulostus ja PDF kaikki vaiheet näkyvissä.

Käsin (tekoälytyöntekijä kirjoittaa, opettaja hyväksyy): kalvojen järjestys, lyhyet tekstit, esimerkkien valinta,
paljastusvaiheet, muistiinpanot, tilannekuvat ja voimakuviot sekä kuvien koko ja rajaus kalvolle. Pilotissa kuvia piti
piirtää 10, ja asettelu vaati useita kuvakaappauskierroksia. Automaattista muunnosta `lesson.md` → kalvot ei
suositella: luvun teksti on opiskelijan luettavaa, kalvolla pitää olla murto-osa siitä.

## 5. Julkaisu

Opettaja päätti (B 748): esitykset julkiselle sivustolle, `ruukkilab.fi/kalvot/<luku>.html`, ei linkkiä opiskelijan
sivuilta eikä esityskatalogista, `noindex`. Opettajan oma luettelo kurssin ja luvun mukaan:
`ruukkilab.fi/kalvot/` (linkitön, `noindex`). Testi varmistaa, ettei luettelo eikä kalvo ole sivukartassa eikä
mikään skripti, sivupohja tai sisältö kirjoita niiden osoitetta.

Huomaa: repo ja sivusto ovat julkisia. "Linkitön" ei ole salainen: osoitteen tietävä, myös opiskelija, näkee
ratkaisut. Tätä varten ei ole tehty salasanaa eikä kirjautumista (kielletty).

## 6. Katselmointi

1. `test_oppituntikalvot.py`: 12–17 kalvoa; numerot täytetty; yksikään kalvo ei käytä luvun tehtävää; 1920×1080:lla mikään
   ei mene yli, leipäteksti vähintään 36 px ja kuvan nimiöt vähintään leipätekstin kokoisia; 1920×1080 ja 1280×720 ilman päällekkäisyyksiä;
   puhelimessa ei sivuttaisvieritystä; tulostus; simulaation näppäimet.
2. Työntekijä katsoo jokaisen kalvon kuvana kaikki vaiheet näkyvissä (`--shots`).
3. Fysiikan tarkastaja (science-reviewer) lukee kalvojen tekstit: uusi tilanne ja uusi selitys on uutta sisältöä, jota
   luvun katselmus ei kata. Yksi tarkastus per luku, ei pedagogiikka- eikä ulkoasukatselmusta.
4. Opettaja katsoo kontaktiarkin ja hyväksyy kurssin kerrallaan.

## 7. Työmäärä, erät ja järjestys

| Kokonaisuus | Esityksiä |
| --- | --- |
| FY1, FY2 | 8 + 8 = 16 |
| FY3–FY8 | 16, 17, 17, 16, 16, 16 = 98 |
| FY1–FY8 yhteensä | 114 |
| FY9 (teemayksiköt) | 14 |
| FY14 (yksiköt, englanniksi) | 29 |
| Ahjo 1 ja Ahjo 2 | ei vielä: kurssit ovat suunnitteluvaiheessa |

Työmäärä lukua kohti (arvio tekoälytyöntekijälle, ei mitattu sarjassa): 15–25 minuuttia, josta lähde ja kuvat noin
kaksi kolmasosaa ja kalvojen katsominen ja korjaaminen loput. FY1 ja FY2 kahdella rinnakkaisella tekijällä noin 2–4
tuntia; 114 lukua noin 30–50 työtuntia.

Ennen FY1:tä tämä haara (tyyli A, tumma teema ja puhelin tarkistettu) pitää olla yhdistetty.

1. **Erä 1 (opettaja, B 757):** FY1 ja FY2, kaksi rinnakkaista tekijää, yksi kurssi kummallekin.
2. Erä 2: kurssit sitä mukaa kuin opettaja niitä opettaa (ehdotus FY3, FY4, FY5).
3. Erä 3: FY6–FY8.
4. Erä 4: FY9 ja FY14. FY14:n lähde ja kieli (englanti) vaativat pienen muutoksen skriptiin.

Rajat nyt: skripti hakee lähteet `content/`-kansiosta FY-kursseille; yksiköille (FY9, FY14) pitää lisätä polku.

## 8. Työntekijän ohje (annetaan sellaisenaan, kurssi vaihdetaan)

> Tee kurssin FY1 oppituntiesitykset (työjono 87.20), kaikki 8 lukua, yhteen haaraan ja yhteen luonnos-PR:ään. Lue
> `CLAUDE.md`, `fysiikkalabra/CLAUDE.md`, `docs/briefs/oppituntikalvot-2026-12-23.md` ja mallina
> `content/fi/FY5/fy5-3/kalvot.json` sekä `lessons/FY5/fy5-3/kalvot_figures.py`. Luo vain
> `content/fi/FY1/<luku>/kalvot.json` ja `lessons/FY1/<luku>/kalvot_figures.py`; älä muuta skriptiä, tyylejä, testiä,
> luvun tekstejä, kuvia tai tehtäviä (tarvittava jaettu muutos ilmoitetaan koordinaattorille). 12–16 kalvoa, noin 75
> minuuttia. Fysiikka, luvut ja esimerkit luvun hyväksytystä sisällöstä; sivun termit; älä kirjoita Studeon,
> oppikirjan tai YTL:n tehtäviä uudelleen. Aja `python3 scripts/test_oppituntikalvot.py`, katso jokainen kalvo kuvana
> (`--shots`) ja pyydä yksi fysiikan tarkastus per luku. Toimita kontaktiarkki per luku. Älä yhdistä mitään.

Toiselle tekijälle sama ohje, FY2.

## 9. Ehdotus: piirtäminen kalvon päälle (ei toteutettu)

Kynäpainike tai näppäin `D` avaa kalvon päälle piirtopinnan: kosketuskynä tai hiiri, kaksi väriä, pyyhi kaikki,
kalvon vaihto tyhjentää. Ei tallennusta eikä kirjastoja (yksi `canvas`, noin sata riviä omassa tiedostossa). Näppäimet
ja sivunvaihto pysyvät ennallaan. Toteutetaan vain, jos opettaja haluaa.

## 10. Poikkeamat ja avoimet asiat opettajalle

- Voimanuolet ovat erillisessä ylhäältä piirretyssä voimakuviossa (kappale suorakulmiona), koska sivuston
  voimakuviosääntö kieltää voimat pistemäisellä kappaleella isossa kuvassa.
- Kiihtyvyys on kalvoilla "kiihtyvyys"; *normaalikiihtyvyys* kuuluu seuraavaan lukuun.
- Luvun nimessä on "jaksonaika", tekstissä "kierrosaika", eikä luku itse yhdistä niitä. Kalvolla: "Kierrosaika T (luvun
  nimessä *jaksonaika*)". Luvun tekstiin voisi lisätä saman; sitä ei muutettu.
- Tilanne-esimerkit (auto ja lepokitka, satelliitti ja vetovoima) ja lyhyet tekstit ovat uusia: hyväksy tai korjaa.
- Esimerkki 2 (maailmanpyörä) sai uudet lukuarvot (30 m, 0,45 m/s), koska alkuperäiset olivat kotitehtävästä.
- Moottori (`kalvot.js`, jaettu esitysten kanssa): Home ja End eivät kutsu `preventDefault`ia; korjataan moottorin
  omassa muutoksessa. 1280×720:lla tekstit pienenevät kalvon mukana (leipäteksti noin 26 px); testi vaatii vähintään
  15 px.

## Englanti ja FY9 (opettaja 23.12., B 809 ja B 810: "Kalvot pitää olla myös en")

- Tekstit: `content/en/<KURSSI>/<luku>/kalvot.json`; sama rakenne, `id`:t, kalvomäärä, kynät, `calc` ja kuvaviittaukset kuin
  suomeksi; desimaalipiste käsin kirjoitetuissa luvuissa (`{n:…}`-luvut saavat sen itsestään). Oma `box` ja `alt` käännetään.
- Kuvien sanat: `kalvot_figures.json` saman luvun `content/en/…`-kansiossa, `{"suomi": "English"}`: `\text{…}`:n sisältö ja
  kuvien kuvaukset. Luvun `figures.json` luetaan myös; sitä ei muuteta. Jos `kalvot_figures.py` etsii suomenkielistä tekstiä
  SVG:stä, se etsii `figlib.TEXTS.get(teksti, teksti)`.
- Pohjan omat sanat (laatikoiden nimet, vastaus, kynän teksti, simulaatio, noscript) tulevat kielen mukaan skriptistä.
- Osoite `kalvot/<luku>-en.html`; opettajan hakemistosivulla molemmat kielet.
- FY9: `content/<kieli>/units/<yksikkö>/kalvot.json`, kuvat `lessons/units/<yksikkö>/figures.py` (`"<yksikkö>/nimi"`) ja
  `kalvot_figures.py` (`"kalvo/nimi"`). Kokeile-kalvo nimeää simulaation luvun: `"sim": "fy4-3"`.
- Testi: jokaisella en-sarjalla on suomenkielinen pari, samat kalvot ja kynät; kurssilla, jolla on en-sarjoja, on ne kaikissa
  luvuissa; kaikki kuvasanat on käännetty; kalvolle ei jää suomea; yksikään nimiö ei leikkaudu kuvan reunaan.
- **Voimakuviot (opettaja B 815, sanatarkasti):** "Huom voimia ei piirretä irti kappaleista". Voimanuoli alkaa kappaleesta;
  nopeus ja kiihtyvyys saavat olla erillään.
- **Työntävät voimat (opettaja B 820, tapa A):** työntö-, paine- ja vastusvoiman nuolen kärki koskettaa kappaletta
  ulkopuolelta, ΣF kappaleen viereen, muut voimat alkavat kappaleesta.
- **Ei valkoista taustaa (opettaja B 825, sanatarkasti):** "En halua valkoistq taustaa kalvojen kuviib". Kuvien,
  vaihtoehtokorttien ja simulaatiokehyksen alla näkyy kalvon paperi; kalvot ovat aina vaaleat. Kuvaan ei piirretä
  valkoista taustapintaa (testi kaatuu); valkoiset esineet ja paperit ovat sallittuja.
