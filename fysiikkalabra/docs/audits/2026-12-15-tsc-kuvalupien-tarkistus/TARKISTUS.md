# TSC-avaruuskuvat: lisenssi- ja saatavuustarkistus (työjono 92)

Tarkistus 2026-12-15, opettaja aloitti sen B 449:ssä ("Aloita tarkistus, ei lisäystä"). Vain docs: yhtään kuvaa ei lisätty sivustolle eikä ladattu repoon, `jaksot/` ja `tyojono.md` koskematta.
Toimeksianto: `docs/briefs/tsc-visuaalisuus-2026-12-14.md`. Kontaktilehti: PR #1448 (21 "ehkä"-kuvaa, aikajana).

## 1. Mitä luettiin ja mitä ei

Luettu sivulta (HTTP 200): `science.nasa.gov`, `www.nasa.gov` (myös NASA Images and Media Usage Guidelines), `www.esa.int` (kuvasivu ja ESA:n kuvien käyttöehdot), `www.aalto.fi` (palautti 406 oletus-user-agentilla, 200 selainotsikoilla).

**Estetty (proxy 403, "ei sallittu tämän session verkkosäännöissä")**, ei kierretty:
`images.nasa.gov`, `earthobservatory.nasa.gov`, `www.jpl.nasa.gov`, `commons.wikimedia.org`, `upload.wikimedia.org`, `assets.science.nasa.gov` (kuvatiedostojen oma isäntä: tiedostokokoa ja pikselimittoja ei voitu mitata), `media.esa.int`, `sci.esa.int`. `images-api.nasa.gov` ei vastannut (yhteys ei auennut). `images-assets.nasa.gov` ja `esawebb.org` jätettiin kokeilematta. Seuraus: **JPL Image Use Policy (`www.jpl.nasa.gov/jpl-image-use-policy/`) jäi lukematta**; photojournal-kuvien osalta nojataan NASA:n yleiseen ohjeeseen ja sivun krediittiriviin. Kuvien sisältöä (henkilöt, logot) ei nähty, koska kuvatiedostoja ei voitu hakea; se tarkistetaan silmällä ennen käyttöä.

Hakutulokset (WebSearch) auttoivat vain löytämään sivujen osoitteet; lupatieto on otettu sivulta tai merkitty "lukematta".

## 2. Säännöt, joihin verdictit nojaavat (sanatarkat lainaukset)

**NASA** (`https://www.nasa.gov/nasa-brand-center/images-and-media/`):
- "The NASA Insignia, Logotype, identifiers, and imagery are not in the public domain. The use of the Insignia, Logotype and NASA identifiers is protected by law, and imagery is made available for use consistent with [Media Usage Guidelines]"
- "NASA content … generally are not subject to copyright in the United States. You may use this material for educational or informational purposes, including photo collections, textbooks, public exhibits, computer graphical simulations and Internet Web pages."
- "News outlets, schools, and text-book authors may use NASA content without needing explicit permission, subject to compliance with these guidelines. NASA content used in a factual manner that does not imply endorsement may be used without needing explicit permission. NASA should be acknowledged as the source of the material. NASA occasionally uses copyright-protected material of third parties with permission on its website. Those images will be marked identified as copyright protected with the name of the copyright holder. NASA's use does not convey any rights to others to use the same material."
- Kaupallinen: "NASA imagery can be generally used editorially within published works that are not promotional in nature." ja "clearances may be necessary for images that include any NASA logos or NASA employees to be used as cover art or in promotional content."
- Henkilöt: "If a NASA image … includes an identifiable person, using the media for commercial purposes may infringe that person's right of privacy or publicity". Taustalla oleva ohje (Never-lista): ei tunnistettavia henkilöitä, ei logoja.
- Tulos: opetus-/tietokäyttö ja uudelleenjulkaisu sallittu ilman lupaa, kun NASA mainitaan lähteenä, ei kaupallista tai suosittelevaa käyttöä, ei logoja. WebP-muunnos (koon ja muodon muutos) ei ole ongelma, mutta muutos kirjataan lähderiville.

**ESA** (`https://www.esa.int/terms-and-conditions/terms-and-conditions-for-images-and-videos`):
- "provides to users an online access to space images and videos for education, editorial and/or information purposes only. All other uses (e.g. commercial ones) are excluded and require a specific licence."
- "can be used, reproduced, broadcasted and publicly performed for educational, editorial or informational purposes (e.g. … school textbooks and other educational materials, etc.), free of charge and without requesting a separate authorisation from ESA, on the following conditions: (i) You must always credit the ESA copyright - ©ESA … (plus the illustrator's or photographer's name, if specified)".
- "(ii) Non-ESA copyright: please contact the designated copyright holder".
- "(iv) … Some images … are licensed under Creative Commons (CC BY-SA 3.0 IGO) licence."
- "(v) … shall not be used for a commercial purpose".
- Tulos: opetuskäyttö sallittu ilman lupaa krediitillä; CC BY-SA 3.0 IGO -kuvan muunnelma (WebP, rajaus) pitää julkaista samalla lisenssillä (SA), joten valitaan ESA Standard Licence -reitti tai merkitään SA.

**Aalto** (`https://www.aalto.fi/en/spacecraft/aalto-1-the-finnish-student-satellite-project`): sivulla ei ole kuvalisenssiä, krediittiä eikä käyttöehtoja (vain bannerikuva). Lupaa ei voi päätellä.

## 3. Taulukko A: toimeksiannon kuvat

Verdict: **OK** = lupa selvä sivulta, vain krediittirivi ja alla oleva yleisehto; **EHDOLLA** = jotain puuttuu; **EI** = ei saa käyttää (ei yhtään).
Yleisehto kaikille: krediitti sivun mukaan, muutokset (koko, WebP, rajaus) lähderiville, silmämääräinen tarkistus ettei kuvassa ole tunnistettavaa henkilöä tai logoa (kuvia ei voitu nähdä). Koko = sivulla ilmoitettu; pikselimitat vain jos sivu antaa; WebP sopii kaikille valokuville (laatu 80–85, ks. PBD).

| # | Kuva | Lähde-URL | Tekijä/laitos (sivun krediitti) | Lisenssi / ehdot | Edu + uudelleenjulkaisu | Koko | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Suomenlahden leväkukinta 13.7.2023 (Sentinel-2) | https://www.esa.int/ESA_Multimedia/Images/2023/09/Earth_from_Space_Blooms_in_the_Gulf_of_Finland | "contains modified Copernicus Sentinel data (2023), processed by ESA" | "CC BY-SA 3.0 IGO or ESA Standard Licence" | Kyllä (ESA:n ehdot §2: krediitti ©ESA) | JPEG ~2,1 MB, muut 15 MB / 161 MB | **OK**. Käytä krediittiä sivun sanoin + ©ESA; muunnos: ilmoita tai valitse SA |
| 2 | Lake Okeechobee, leväkukinta 12.6.2023 (Landsat 9 OLI-2) | https://science.nasa.gov/earth/earth-observatory/algae-bloom-in-lake-okeechobee-151581/ | "NASA Earth Observatory image by Wanmei Liang, using Landsat data from the U.S. Geological Survey. Story by Emily Cassidy." | NASA-ohje §2 (ei tekijänoikeusmerkintää kolmannelle) | Kyllä | JPEG 1,49 MB | **OK**. Mittakaavaero Suomenlahteen: kirjoita kuvatekstiin |
| 3 | Perseverance-kaksonen OPTIMISM (PIA23966) | https://science.nasa.gov/photojournal/perseverance-twin-drives-into-the-mars-yard/ | NASA/JPL-Caltech, lisätty 14.9.2020 | NASA-ohje §2; JPL-policy lukematta (esto) | Kyllä | JPEG 1,21 MB (TIFF 24,92 MB) | **OK**; tarkista silmällä rover-kyljen NASA-logo ja ihmiset |
| 4 | Nykyinen Perseverance-kuva | – | – | – | – | – | **ei tunnistettu** (opettajan "nykyinen kuva" ei ole sivulla tässä checkoutissa; kuva tarkistetaan sivun krediitistä kun se nimetään) |
| 5 | ISS:n yökuva Floridasta (Orlando, Cape Canaveral), maaliskuu 2017 | https://www.nasa.gov/image-article/space-stations-view-of-florida-night/ | "Image Credit: ESA/NASA"; kuvaaja ESA:n astronautti Thomas Pesquet (Expedition 51) | Ei lisenssiriviä NASA-sivulla; ESA-osuus → ESA:n ehdot | Todennäköisesti kyllä (ESA edu-ehdot), mutta ei vahvistettu kuvan ESA-sivulta | koko ei sivulla | **EHDOLLA**: puuttuu ESA:n oma kuvasivu (lisenssirivi, tarkka krediitti "ESA/NASA–T. Pesquet"?); NASA-sivu ei kerro. Kuvassa ei henkilöitä (yövalot) |
| 6 | Voyager 1 tähtienvälisessä avaruudessa, taiteilijan näkemys (PIA17462) | https://science.nasa.gov/photojournal/voyager-1-entering-interstellar-space-artist-concept/ | NASA/JPL-Caltech, 12.9.2013 | NASA-ohje §2 | Kyllä | JPEG 916 KB (TIFF 108 MB) | **OK**; kuvatekstiin "artist's concept" |
| 7 | Pale Blue Dot Revisited 2020 (PIA23645) | https://science.nasa.gov/photojournal/pale-blue-dot-revisited/ | NASA/JPL-Caltech, 12.2.2020 (jälkikäsittely nykytekniikalla, sivun mukaan "attempting to respect the original data") | NASA-ohje §2 | Kyllä | JPEG 617,91 KB (TIFF 29,85 MB) | **OK**. WebP: Maa on "less than a single pixel", pakkaus saa tuhota pisteen → käytä korkeaa laatua/lossless ja tarkista; kuvaan vedotaan myös alkuperäiseen PIA00452:een |
| 8 | Kultalevyn asennus 1977 (PIA21740) | https://science.nasa.gov/photojournal/voyager-installing-the-golden-record/ | NASA/JPL-Caltech, 5.7.2017: "Engineers secure the cover over the Voyager 1 Golden Record in archival image from 1977" | NASA-ohje §2 | Kyllä, mutta kuvassa insinöörejä | JPEG 259 KB (TIFF 2,54 MB: pieni) | **EHDOLLA**: tunnistettavia henkilöitä (Never-lista) → opettajan päätös tai kuvaa ei käytetä; pieni resoluutio |
| 9 | Golden Record -kansi (446eb9) | https://science.nasa.gov/image-detail/voyager-record-cover-446eb9/ | "Image Credit: NASA/JPL-Caltech" | NASA-ohje §2 | Kyllä | 2389×2389 px | **OK** (kaaviokuva, ei henkilöitä) |
| 10 | Kannen symbolien selitys | https://science.nasa.gov/mission/voyager/golden-record-cover/ | sivulla kuva `voyager-gold-record-display.jpg`, krediittiä ei luettu | – | – | – | **EHDOLLA**: kuva valitsematta ja sen krediitti lukematta; selitystekstit ovat NASA-sivun tekstiä (lainaa lyhyesti lähteineen, ei kopioi) |
| 11 | Salaatti ISS:llä (iss072e404269), 27.12.2024 | https://www.nasa.gov/image-detail/amf-iss072e404269 | "Image Credit: NASA", tuottaja JSC | NASA-ohje §2 | Kyllä | 1920×1280 px | **OK** (Advanced Plant Habitat, Kibo) |
| 12 | Aalto-1 -opiskelijasatelliitti | https://www.aalto.fi/en/spacecraft/aalto-1-the-finnish-student-satellite-project | ei kuvaa/krediittiä sivulla | **ei käyttöehtoja** | Tuntematon | – | **EHDOLLA**: kirjallinen lupa Aalto Spacelta/projektin johdolta puuttuu; ei kuvaa valittu. Ilman lupaa käytetään vain tekstiä |
| 13 | Apollo 13 "mail box" -sovitin (AS13-62-8929) | https://www.nasa.gov/image-article/apollo-13-lunar-module-mail-box/ | "Image Credit: NASA" | NASA-ohje §2 | Kyllä | koko ei sivulla | **OK** (laitteiston sisäkuva; tarkista silmällä) |
| 14 | "DARE MIGHTY THINGS" -laskuvarjo (PIA24431) | https://science.nasa.gov/photojournal/mars-decoder-ring/ | NASA/JPL-Caltech, 23.2.2021 | NASA-ohje §2 | Kyllä | JPEG 93 KB (TIFF 2,23 MB): pieni, annotoitu kuva | **OK**; kuva on merkitty annotated → kerro; resoluutio rajoittaa kokoa |
| 15 | Kuusi DSN-antennia, Madrid (PIA26147) | https://science.nasa.gov/photojournal/six-deep-space-network-antennas-in-madrid-arrayed-for-the-first-time/ | "MDSCC/INTA, Francisco 'Paco' Moreno" | NASA-sivu ei sano lupaa; tekijä kolmas osapuoli (INTA); Figure A on "screengrab of the DSN Now interactive app" | Epävarma | JPEG 369 KB (TIFF 6,05 MB) | **EHDOLLA**: INTA:n lupa ja se, onko kuva valokuva vai näyttökuva (logot!) |

## 4. Taulukko B: PR #1448:n 21 "ehkä"-kuvaa

Numero = rivi PR #1448:ssa. Osoitteet löydetty hausta, krediitit luettu sivulta.

| # | Tapahtuma | Lähde-URL | Krediitti (sivu) | Lisenssi / ehdot | Koko | Verdict |
|---|---|---|---|---|---|---|
| 3 | Apollo 8 Earthrise, AS08-14-2383 | https://www.nasa.gov/image-article/earthrise-by-nasa-astronaut-bill-anders/ | "Image Credit: NASA" (Anders) | NASA-ohje §2 | ei sivulla | **OK** |
| 4 | Apollo 11 saapasjälki | https://www.nasa.gov/image-article/bootprint-lunar-surface/ | "Image Credit: NASA" | NASA-ohje §2 | ei sivulla | **OK**; kuvanumero (5877/5878) epäselvä eri sivuilla → kirjaa sivun mukaan |
| 5 | Apollo 13 vaurioitunut huoltomoduuli | https://www.nasa.gov/image-article/damage-from-apollo-13-explosion/ | "Photo Credit: NASA" (AS13-59-8500A) | NASA-ohje §2 | ei sivulla | **OK** |
| 6 | Apollo 17 Blue Marble, AS17-148-22727 | https://www.nasa.gov/image-article/blue-marble-view-from-apollo-17/ | "Image Credit: NASA" | NASA-ohje §2 | ei sivulla | **OK** |
| 7 | Voyager 1 -laukaisu | – | – | – | – | **ei tarkistettu** (kuvaa ei valittu) |
| 8 | STS-1 | – | – | – | – | **ei tarkistettu** |
| 9 | Hubble irrotettuna Discoverysta | https://science.nasa.gov/resource/hubble-space-telescope-deployed/ | "Credit NASA" | NASA-ohje §2 | JPEG 3,69 MB | **OK** |
| 10 | Mars Pathfinder | – | – | – | – | **ei tarkistettu** |
| 12 | ISS (Pesquet/Crew Dragon) | – | PR #1448: "ESA / NASA / T. Pesquet" | ESA:n ehdot, jos ESA-krediitti | – | **ei tarkistettu** (sama ESA-kysymys kuin rivi 5) |
| 13 | Spirit ja Opportunity | – | – | – | – | **ei tarkistettu** |
| 14 | Huygens, Titanin pinta | https://www.esa.int/ESA_Multimedia/Images/2005/01/Huygens_view_of_Titan | "ESA/NASA/JPL/University of Arizona" | "ESA Standard Licence" (edu sallittu, ©ESA) | lähdetiedosto 87,8 KB: pieni | **OK** (krediitti ESA:n sanoin; pieni kuva) |
| 15 | Curiosity-itsekuva, Big Sky (PIA19920) | https://science.nasa.gov/photojournal/curiosity-self-portrait-at-big-sky-drilling-site/ | NASA/JPL-Caltech/MSSS, 13.10.2015 | NASA-ohje §2 | JPEG 5,72 MB (TIFF 157,94 MB) | **OK** |
| 16 | Pale Blue Dot | ks. taulukko A rivi 7 | | | | **OK** |
| 17 | Rosetta, 67P NAVCAM | sci.esa.int (estetty) | haun mukaan "ESA/Rosetta/NAVCAM, CC BY-SA IGO 3.0" (ESA:n blogi 2014; ei luettu sivulta) | CC BY-SA 3.0 IGO (SA!) | – | **EHDOLLA**: luettava ESA:n kuvasivu (esto); SA-ehto vaatii muunnelmalle saman lisenssin ja lisenssilinkin |
| 18 | Pluto "in True Color" | https://science.nasa.gov/photojournal/pluto-in-true-color/ | NASA/Johns Hopkins University Applied Physics Laboratory/Southwest Research Institute, 25.7.2015 | NASA-ohje §2 | JPEG 128 KB (TIFF 5,93 MB) | **OK** (pieni) |
| 19 | Crew Dragon Demo-2 | – | – | – | – | **ei tarkistettu** (varo SpaceXin omia kuvia) |
| 20 | Perseverance (laskeutuminen/rover) | – | – | – | – | **ei tarkistettu** |
| 21 | Ingenuityn ensimmäinen lento, Mastcam-Z | https://science.nasa.gov/photojournal/ingenuitys-first-flight-recorded-by-mastcam-z/ | NASA/JPL-Caltech/ASU/MSSS, 19.4.2021 | NASA-ohje §2 | JPEG 345 KB (TIFF 5,21 MB) | **OK** |
| 22 | Webbin ensimmäinen syväkenttä (NIRCam) | https://science.nasa.gov/asset/webb/webbs-first-deep-field-nircam-image/ | "NASA, ESA, CSA, STScI" | NASA-ohje §2; ESA/CSA-osuudet; esawebb.org-lisenssi lukematta | ei sivulla | **OK** NASA-sivun krediitillä (täysi krediittirivi); ESA-lisenssi vahvistamatta |
| 24 | Artemis II | https://www.nasa.gov/image-article/hello-world/ ym. | krediittiä ei luettu | NASA-ohje §2 | – | **EHDOLLA**: kuvaa ei valittu; miehistön kasvot pois (Never-lista) |
| 25 | Voyager 1, yksi valopäivä | – | – | – | – | **ei tarkistettu** |

## 5. Yhteenveto

Taulukko A (14 tunnistettua kuvaa + 1 nimeämätön): **OK 9** (rivit 1, 2, 3, 6, 7, 9, 11, 13, 14), **EHDOLLA 5** (5 Orlando, 8 kultalevyn asennus, 10 kannen selitys, 12 Aalto-1, 15 DSN), **EI 0**, ei tunnistettu 1 (rivi 4).
Taulukko B (21): **OK 10** (3, 4, 5, 6, 9, 14, 15, 18, 21, 22; rivi 16 = A7), **EHDOLLA 2** (17, 24), **ei tarkistettu 8** (7, 8, 10, 12, 13, 19, 20, 25) ja yksi kaksoisrivi (16).

## 6. Ehdotus opettajalle

1. **Hyväksy käyttöön (lupa selvä, vain krediittirivi):** Suomenlahti (ESA), Okeechobee, OPTIMISM, Voyager 1 -taiteilijakuva, Pale Blue Dot 2020, kultalevyn kansi, salaatti ISS:llä, Apollo 13 mail box, DARE MIGHTY THINGS; lisäksi Earthrise, Blue Marble, Apollo 13 -moduuli, Hubble-irrotus, Curiosity-itsekuva, Ingenuityn lento ja Webbin syväkenttä, jos niitä halutaan. Ehto: silmämääräinen henkilö- ja logotarkistus, kun kuvat ladataan.
2. **Orlando-yökuva:** hyväksy vasta kun ESA:n oma kuvasivu on luettu (lisenssi ja krediitti "ESA/NASA – T. Pesquet"); tarvitaan pääsy `www.esa.int`-hakuun tai käsin tarkistus.
3. **Kultalevyn asennuskuva (insinöörit):** ei, ellei opettaja hyväksy tunnistettavia henkilöitä; korvaa kannella (OK).
4. **Aalto-1 ja DSN-kuva (INTA):** älä hyväksy ennen kirjallista lupaa; Aalto-1 pysyy tekstinä.
5. **Estetyt isännät** (`images.nasa.gov`, `commons.wikimedia.org`, `www.jpl.nasa.gov`, `assets.science.nasa.gov`, `media.esa.int`, `sci.esa.int`): tarvitaan, jotta tiedostokoot/mitat mitataan ja JPL-policy luetaan ennen kuvien lisäämistä; muuten ne tarkistetaan lisäys-PR:ssä.
6. Seuraava työ: lisäys-PR kurssi kerrallaan hyväksytyistä kuvista (`Source and licence` -rivi: sivu, URL, tekijä, ehdot, "checked 2026-12-15", muutokset), opettajan hyväksymän listan mukaan.
