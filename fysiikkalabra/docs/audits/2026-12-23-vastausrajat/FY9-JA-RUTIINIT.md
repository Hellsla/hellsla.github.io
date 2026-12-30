# FY9, Sovella, kokeet ja rutiinit: vastausrajat (2026-12-23)

Vain raportti, mitään ei ole muutettu. FY9, Sovella ja kokeet on luettu tämän haaran `main`-pohjasta, rutiinit `main`-haarasta ja yhdeksästä avoimesta rutiinihaarasta.

## Tulos

| Osa | Tarkistettu | Löydökset |
|---|---|---|
| FY9:n yksiköt ja tehtäväpankki, vastausruutu | 470 | 10 hylkää oikean vastauksen, 11 hyväksyy väärän |
| FY9:n pitkät tehtävät ja kokeet, ei ruutua | 292 | 14 pientä tai keskitasoista arviointirajaa |
| Sovella ja esimerkkikokeet FY1–FY8, ei ruutua | 283 | 6 pientä tai keskitasoista |
| Rutiinit | 170 pohjaa, 473 varianttia | 1 vakava (Doppler), noin 40 epäuskottavaa arvoa tai lausetta |

- **Yhtään väärää avainta ei löytynyt.** Yhdessä ratkaisussa (fy3-s2 d) välitulos on katkaistu eikä pyöristetty.
- **Vakavin löydös:** FY9:n Doppler-rutiini hyväksyy väärän kaavan kaikissa 900 arvonnassa.
- **Rutiinien arvonnat:** noin 538 000 vertailua sivun omalla tarkistimella. Avain ja pyöristämätön tulos hyväksyttiin aina. Nimetyistä vääristä arvoista yksi sai "Lähellä" (fy6-r-latausaika), muut hylättiin.

## 1. FY9: ruutu hylkää oikean vastauksen

| Tehtävä | NYT | UUSI | Ongelma |
|---|---|---|---|
| fy9-liike-pankki p-20 ja fy9-kokeellisuus-pankki p-28 | 22,5 m, tol 0,02 | tol 0,025 | Lähtöarvoissa on kaksi numeroa, mutta 23 m hylätään. |
| fy9-sailymislait-s5 a | −6,32 %, "Kuinka monta prosenttia … muuttui" | "… **pieneni**", avain 6,32 | Ratkaisu sanoo "pieneni 6,3 %", mutta ruutu hylkää luvun 6,3. |
| fy9-voimat-s1 c | 19,29°, tol 0,03 | avain 19,67, tol 0,02; vastaus "vähintään 20° (raja 19,3°)" | Kysytään pienintä kulmaa. Turvallinen 20° hylätään ja liian pieni 19° hyväksytään. |
| fy9-sailymislait-pankki p-6 | 2,04 kg, tol 0,02 | tol 0,03 | Kuvaajan toinen ruudukkopiste antaa 1,99 kg, joka hylätään. |
| fy9-liike-pankki p-23 | 2,59 m/s, tol 0,02 | tol 0,04 | Tarkka lukema kuvaajasta antaa 2,65 m/s, joka hylätään. |
| fy9-magnetismi-valo-pankki p-18 | 2415 K, tol 0,03 | tol 0,05 | Laakean huipun lukemat 1,15 ja 1,25 µm hylätään. |
| fy9-ympyraliike-pankki p-21 | 12,53°, tol 0,02 | tol 0,04 | Ratkaisun oma "noin 13°" hylätään. |
| fy9-kaasut-pankki p-12, fy9-lampo-pankki p-21 | 124,65 kPa; 104,16 kJ; tol 0,02 | tol 0,045 | Ainemäärä ja massa on annettu kahdella numerolla, mutta 1,2 · 10² ja 1,0 · 10² hylätään. |

**Yhteinen syy pankissa:** kaikista 237 laskutehtävästä puuttuu näytetyn vastauksen tarkkuus, joten puolen numeron sääntö ei toimi. Katso [SUUNNITELMA-RAJA-ARVOT.md](SUUNNITELMA-RAJA-ARVOT.md).

## 2. FY9: ruutu hyväksyy väärän

| Tehtävä | NYT | UUSI | Ongelma |
|---|---|---|---|
| fy9-sailymislait, activities[13] | alkunopeus 3,0 m/s, avain 13,48 | alkunopeus 5,0 m/s, avain 14,06 | Alkunopeuden unohtaminen antaa 13,15 m/s. |
| fy9-ympyraliike, activities[17] | säde 15 m, avain 27,62 km/h, tol 0,03 | säde 18 m, avain 30,26, tol 0,02 | Suurin nopeus: 28 km/h hyväksytään, vaikka puhelin silloin liukuu. |
| fy9-sahkokentta-s8 c | 126,7 Ω, tol 0,04 | avain 127,5, tol 0,02 | Pienin vastus: 122 Ω hyväksytään, vaikka virta ylittää 30 mA. |
| fy9-moderni-s8 d | 23,6 cm, tol 0,03 | tol 0,02 | Vähimmäispaksuus: 23,0 cm hyväksytään, vaikka annosraja ylittyy (1,09 mSv). |
| fy9-moderni-s5 a | 153 s, tol 0,04 | tol 0,02 | Ilman taustan vähennystä saadaan 157 s. |
| fy9-kaasut-s11 b | 43,8 t, tol 0,03 | tol 0,02 | Meriveden tiheys joessa antaa 44,9 t. |
| fy9-aallot-s1 c | 108,5 Hz | `tight`, tol 0,005 | 110 Hz ja 109,3 Hz hyväksytään. Tarvitsee jaetun muutoksen. |
| fy9-aallot-s2 c | 31,08 kHz | kysytään taajuuden muutosta, avain 1,08 kHz, tol 0,03 | Vain toinen Doppler-vaihe antaa 30,54 kHz. |
| fy9-ympyraliike-s3 c | 0,1976 kg, tol 0,04 | ruutuun kulmakerroin 1,95 N·s² | Tehtävässä annettu 0,200 kg hyväksytään. |
| fy9-voimat-s7 c | 48,35 m/s, tol 0,03 | tol 0,02 | Kuvaajan viimeinen piste 47,3 m/s hyväksytään. |
| fy9-magnetismi-valo-s15 a | 100 kierrosta | `exact` | 98 ja 102 hyväksytään. Tarvitsee jaetun muutoksen: `exact` ei toimi pitkissä tehtävissä. |

fy9-ympyraliike-s5 a hyväksyy vaa'an lukeman 113 g (laskettu 114,3 g). En ehdota muutosta, koska ero kuuluu tehtävän ideaan.

Taulukoiden 1 ja 2 korjaukset, joissa on uusi avain tai raja, on ajettu sivun tarkistimella: oikeat arvot hyväksytään ja väärät hylätään tai saavat "Lähellä". Poikkeuksia ovat fy9-aallot-s1 c ja fy9-magnetismi-valo-s15 a, joiden korjaus vaatii ensin jaetun muutoksen.

## 3. Kohdat ilman ruutua (opettajan arviointiraja)

| Tehtävä | NYT | UUSI | Syy |
|---|---|---|---|
| fy9-sailymislait-s8 a, b, c [Ek], c [h], d | tol 0,2; 0,4; 1,0; 0,3; 0,5 | 0,05 (d: 0,08) | 100 %:n raja hyväksyy energian 0…67,8 J. |
| fy9-sailymislait-s7 b [W] | tol 0,5 | 0,05 | Raja hyväksyy työn −7,5…−22,5 J. |
| fy9-harjoituskoe-s4 c, d | tol 0,08 | 0,06; 0,04 | Johdon resistanssin unohtaminen hyväksytään. |
| fy9-kaasut-s11 c | tol 0,03 | 0,02 | Joen syväys 1,10 m hyväksytään. |
| fy9-kaasut-s2 b | tol 0,02 | 0,03 | Ratkaisun oma 170 kW jää ulkopuolelle. |
| fy9-lampo-s6 c | tol 0,03 | 0,05 | Pyöristetty b-kohta antaa 38,5 %, joka jää ulkopuolelle. |
| fy9-liike-s3 c | tol 0,07 | 0,085 | Ratkaisu lupaa välin 450–520 m. |
| fy9-voimat-s7 a [a2] | tol 0,03 | 0,15 | Kuvaajan lukutarkkuus on heikompi kuin raja. |
| fy9-aallot-s3 d | tol 0,02 | 0,01 | Systemaattinen virhe saa jäädä huomaamatta. |
| fy3-s2 d | 0,031 | 0,0315 | Välitulos on katkaistu. |
| fy5-s4 d | "1 h" | "1,0 h" | Yksi numero antaa liian väljän rajan. |
| fy5-s1 b | 2580 kg | ohje: hyväksy 2500–2579 kg | Yläraja: 2600 kg on liikaa. |
| fy7-s4 a | tol 0,03 | 0,035 | Ratkaisun oma lukutarkkuus antaa 1213 °C. |
| fy8-s3 d | tol 0,06 | 0,03 | Korjauksen d unohtaminen antaa 37,5 cm. |
| fy8-s5 a | tol 0,03 | 0,02 | Väärä suhde antaa 3,81 %. |

Pieniä lisäksi: fy9-magnetismi-valo-s6 c (80) ja s1 b (50) ovat tarkkoja kokonaislukuja. Saman yksikön pankin p-20:ssä 6,2 : 2,5 on 2,48 eikä 2,47.

## 4. Rutiinit

**Sivuilla** = pohja on jo `main`-haarassa. Muut ovat luonnos-PR:issä (FY9 pääosin #1921, muut #1888, #1851, #1857, #1887, #1895 ja #1911), joten ne voi korjata ennen yhdistämistä. Osuudet on laskettu pohjan omista arvonnoista.

### Vakava

| Pohja | NYT | UUSI |
|---|---|---|
| fy9-r-doppler (kaikki kolme varianttia) | Nopeus on 10–40 m/s. Lähteen ja kuulijan kaavan vaihtaminen antaa enintään 1,5 %:n eron, joten väärä kaava hyväksytään **900/900 arvonnassa**. | Nopea juna 78–90 m/s (ero yli 5 %) ja vaihdettu kaava nimetyksi virheeksi |

### Sivuilla nyt

| Pohja | NYT | UUSI |
|---|---|---|
| fy9-r-keskiarvo | Saman kirjan tai kynän mitat eroavat yli 5 mm 133/200 arvonnassa. Muna vaihtelee yli 1 g 68/100 arvonnassa. | kirja 24,0–24,3 cm, kynä 17,0–17,3 cm, pöytä 119–121 cm; muna 58,0–58,3 g, peruna 116–118 g, omena 155–157 g |
| fy9-r-jaksonaika, keinu | Jaksonaika on yli 3,5 s 71/100 arvonnassa (4,5 s vaatisi 5 m:n köydet). | 10 jakson aika 25–32 s |
| fy9-r-jousienergia, dynamometri | venymä jopa 30 cm | 2–10 cm |
| fy9-r-tyo, laatikko | vetolaatikko liikkuu jopa 95 cm | 20–45 cm |
| fy9-r-nollakorjaus, keittiö | jauhopussi 100 g | "jauhokulho" |
| fy9-r-teho, moottori | "pieni sähkömoottori", jopa 329 W | poista "pieni" |
| fy9-r-potentiaalienergia | "joulen kokoluokkaa", mutta jopa 17,6 J | "enintään joitakin kymmeniä jouleja" |

### Luonnoksissa, keskitaso

| Pohja | NYT | UUSI |
|---|---|---|
| fy9-r-coulomb | Varaus on liian suuri pienelle pallolle: langassa roikkuva kuula 2–8 µC. Ilma läpilyö. | mikro 0,02–0,06 µC; laatat 0,05–0,2 µC ja 20–40 cm; kuulat onttoja, halkaisija 10 cm, 0,2–0,8 µC; styroksi 5–20 nC |
| fy9-r-lammitysaika, vedenkeitin | teho alle 1 kW kaikissa 150 arvonnassa | "uppokuumennin" |
| fy9-r-hyotysuhde | moottori alle 60 % 93/150 arvonnassa, pumppu jopa 95 % | moottori 60–95 %, pumppu 20–80 % |
| fy9-r-noste, punnus | tiheys yli lyijyn (11,4 kg/dm³) 85/300 arvonnassa | m : V enintään 11 kg/dm³ |
| fy9-r-suhteellinen-epavarmuus | pituuden epävarmuus yli 5 mm 57/300 arvonnassa, enintään 30 mm | pöytä enintään 5 mm, putki enintään 3 mm |
| fy9-r-tilanyhtalo, ilmapallo | paine 100–130 kPa (alle ulkoilman tai liian suuri) | 102–106 kPa |
| fy9-r-liukukitka, kelkka | kitkakerroin lumella yli 0,15 90/150 arvonnassa | 0,05–0,15 |
| fy9-r-lampomaara, kahvi | vesi lämpenee vain 40–60 °C | 70–85 °C |
| fy9-r-tukivoima, kiihtyvyys | kolme numeroa lähes yhtä suurten lukujen erotuksesta | kaksi numeroa |
| fy9-r-kulmakerroin (rutiinijunan versio) | kolme numeroa, vaikka erotuksessa on kaksi (17 K) | kaksi numeroa, kuten `main`-versiossa |
| fy9-r-aaltoyhtalo, pilli | 800–900 Hz | 2000–4000 Hz |
| fy3-r-kaasun-tila | Lämpötila nousee enemmän kuin puristus voi nostaa 98/300 arvonnassa. | "puristetaan ja samalla lämmitetään" |
| fy4-r-energiahavio | kolme numeroa erotuksesta | kaksi numeroa |
| fy4-r-kiihtyva-matka, raitiovaunu | loppunopeus jopa 84 km/h (3/100 yli 70 km/h) | loppunopeus enintään 19 m/s |
| fy5-r-putoamiskiihtyvyys | planeetan tiheys epäuskottava 143/300 arvonnassa | 0,6 ≤ x : y³ ≤ 1,6 |
| fy5-r-jarjistys | P- ja S-aallon nopeuksien suhde epätavallinen 149/300 arvonnassa | suhde 1,65–1,85 |
| fy6-r-haarat | jännite jopa 96 V ja vastuksen teho noin 810 W | I₂ 0,100–0,500 A, R₂ 10,0–47,0 Ω |
| fy6-r-etuvastus | LEDin virta jopa 42 mA (3/300 yli 30 mA) | R 470–999 Ω |
| fy6-r-sisainen-resistanssi | 9 V:n pariston sisäinen resistanssi alle 1 Ω 69/150 arvonnassa | 1,0–2,0 Ω |
| fy7-r-kaami | "millitesloja tai milliteslan osia", mutta jopa 29 mT | "milliteslan osista muutamaan kymmeneen milliteslaan" |
| fy7-r-siirtohavio | 2 MW siirretään 447 kV:lla | 10–50 MW, 101–250 kV |
| fy7-r-snell | taitekerroin 1,21–2,49 | 1,30–2,42 |
| fy8-r-debroglie, putki | 300–999 V grafiittikalvoon | "kiteen pintaan" |
| fy8-r-led, työvalo | valkoiselle työvalolle yksi aallonpituus | "sininen koristelamppu" |
| fy8-r-fotonivirta | "miljardeja sekunnissa" ei pidä 135/600 arvonnassa | "satoja miljoonia tai miljardeja" |
| fy8-r-siirtyman-aallonpituus | 700–780 nm nimetään infrapunaksi (30/100) | 780–999 nm |

### Pienet

- **Arvot:** fy4-r-kiihtyva-matka (auto 135 km/h, kelkka 86 km/h), fy4-r-kuvaajanopeus (kärry 8 m/s), fy4-r-rekyyli (magneettivaunu 4 m/s), fy6-r-kuormitettu-paristo (9 V, 0,86 A), fy8-r-hajoamislaki (potilas odottaa 6 h), fy8-r-fotonivirta (sininen laser 400 nm), fy9-r-loppunopeus (juna 220 km/h), fy9-r-momenttiehto (orsi yli 5 m), fy9-r-manta-paine (punnus 51 kg), fy9-r-tiheys-upottamalla (79 cm³:n kappale 21 ml:ssa vettä), fy9-r-tukivoima (nostin 2,5 m/s²), fy9-r-tilanyhtalo (vajaa rengas).
- **Lauseet:** fy3-r-kokonaispaine (glyseroli 12,4 kPa/m), fy3-r-lampolaajeneminen (0,6 mm), fy5-r-satelliitti (105 min), fy6-r-aurinkopaneeli (0,4 W), fy7-r-suora-johdin (0,5 A), fy9-r-johdinvoima (15 A), fy9-r-paine, fy9-r-muuntaja, fy9-r-lampomaara (pesuvadissa 100 g vettä).
- **Tarkkuus:** fy5-r-intensiteettitaso, fy8-r-led.
- **Väärä kaava hyväksytään:** fy5-r-paikka: kosini sinin sijasta 3/300 arvonnassa.

Tarkat uudet välit voi antaa kullekin pohjalle, kun korjaus tehdään.

## Mitä ei tarkistettu

- **Kurssien FY1–FY8 oppituntien omat numeeriset kysymykset** (`inquiry.json`, 325 kohtaa). Ne eivät kuuluneet tähän pyyntöön eivätkä aiempiin raportteihin.
- **Kuvat:** kuvaajista luettavat arvot tarkistettiin tekstin ja mallien avulla, ei kuvista.
- **Kielet:** tarkistus tehtiin suomenkielisestä versiosta. Avaimet ja rajat ovat samat kaikissa kielissä, mutta en- ja fi-easy-tekstejä ei luettu.
- **Lähteistä luetut arvot** (esimerkiksi TVO:n luvut tehtävässä fy9-kaasut-s7).

## Miten tarkistettiin

Jokaisen kohdan luki yksi rinnakkaisista tarkistajista, joka laski avaimen ja tavallisimmat virheet. Ruutulöydösten tilat ja rutiinien keskeiset osuudet laskin sen jälkeen itse uudelleen.
Hylkäsin tarkistajien väitteet, joissa nimetty virhe osuisi oikeaan vastaukseen (esimerkiksi fy9-r-kulmakerroin, fy7-r-malus). Generaattori poistaa sellaiset arvonnat, ja 0/300 arvontaa hyväksyi virheen.
