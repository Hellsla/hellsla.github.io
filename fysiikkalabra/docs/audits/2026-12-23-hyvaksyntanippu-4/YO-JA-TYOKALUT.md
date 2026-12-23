# YO-kertaus, kaavasivu, Käsitetakomo ja sanasto: tarkistus

Luettu `origin/main` (c430d1adb). Polut ovat hakemistosta `fysiikkalabra/`. Mitään ei muutettu repossa.
Lähteet: YO-kertaus `content/fi/units/fy9-*/unit.md` (16 yksikköä), kaavasivu `scripts/kaavahakemisto.py` ja `docs/fy1–fy8/kaavanimet.tsv`, Käsitetakomo `kortit/fy1–fy8.json`, sanasto `glossary.json`.
Yhteensä 25 löydöstä: 7 virhettä, 8 epäselvää, 10 pientä.

## 1. Virheet

**V1. Linssin polttovälin määritelmä on väärä.** `kortit/fy7.json:191`
- NYT: "Etäisyys, jolla optiselta akselilta tuleva säteily kootaan pisteeseen."
- UUSI: "Etäisyys linssistä polttopisteeseen, johon kupera linssi kokoaa optisen akselin suuntaisesti tulevan valon."
- Miksi: polttopisteeseen kootaan akselin suuntaiset säteet, ei akselilta lähteviä. Englanninkielinen kortti on oikein ("rays parallel to the optical axis").

**V2. Virtaama-kortin kaava on tehon kaava.** `kortit/fy4.json:757` (kortti; kaava ja kaava_puhe kortin lopussa), sama `kortit/en/fy4.json:763`
- NYT: Virtaama, "montako kuutiometriä vettä virtaa sekunnissa", kaava P = ηρQgh
- UUSI: kaava Q = V/t, kaava_puhe "Q on V jaettuna t:llä". Tehon kaavalle oma kortti "Vesivoimalan teho".
- Miksi: opiskelija oppii kortista virtaaman kaavaksi tehon kaavan.

**V3. Kortti "Isoterminen prosessi" on väärässä luvussa.** `kortit/fy3.json:674`
- NYT: luku fy3-2. UUSI: luku fy3-9.
- Miksi: sana esiintyy vain luvussa fy3-9 (6 riviä). `luku` määrää, minkä luvun sivulla kortti näkyy. Muuta myös `kortit/en/fy3.json`, koska tarkistus vaatii saman luvun.

**V4. Kortti "Noste" on väärässä luvussa.** `kortit/fy4.json:445`
- NYT: luku fy4-6. UUSI: luku fy4-17.
- Miksi: noste on luvun fy4-17 aihe, ja sanasto (`glossary.json:5787`) viittaa sinne. Luvussa fy4-6 on siitä yksi virke (rivi 119).

**V5. Sanaston viittaukset lukuun, jossa asiaa ei ole.** `glossary.json:5747, 5761, 5774`
- NYT: kylläisen höyryn paine, suhteellinen kosteus ja kastepiste: luvut fy3-7 ja fy3-10. UUSI: vain fy3-7.
- Miksi: luvun fy3-10 (ideaalikaasun tilanyhtälö) tiedostoissa ei ole sanoja kastepiste, kosteus tai kylläinen.

**V6. Kirjoitusvirhe sanaston määritelmässä.** `glossary.json:1244`
- NYT: "kuinka suuren tilan kappale tai aine viemää". UUSI: "kuinka suuren tilan kappale tai aine vie".

**V7. Hyötysuhteen sanallinen kaava on taivutettu väärin.** `content/fi/units/fy9-sailymislait/unit.md:19` (kuvan aria-label)
- NYT: "antoteho jaettuna ottotehoon". UUSI: "antoteho jaettuna ottoteholla".
- Miksi: ruudunlukijan käyttäjä saa kaavan vain tästä.

## 2. Epäselvät

**E1. Hydrostaattinen paine: ei muuteta.** Opettaja on jo päättänyt kaavarivin p = p_0 + ρgh (2026-11-12 ja 2026-11-20).

**E2. Työn etumerkki puuttuu kaavasivulta ja kortista.** `docs/fy3/kaavanimet.tsv:132–133`, `kortit/fy3.json:656`
- NYT: W = pΔV ja ΔU = Q + W ilman selitystä
- UUSI: korttiin lisäys "Pääsäännössä ΔU = Q + W työ W on kaasuun tehty työ, joten laajenevalle kaasulle ΔU = Q − pΔV."; sama huomautus kaavasivulle
- Miksi: W on toisessa kaasun tekemä ja toisessa kaasuun tehty työ. Luku fy3-11 (rivi 201) selittää tämän oikein, mutta kaavasivu ja kortti eivät.

**E3. Irrotustyön tunnus vaihtelee.** `kortit/fy8.json:178` ja `:188`
- NYT: hf = W_0 + E_k,max ja E_k,max = hf − W_0. UUSI: W_0 → W, myös kaava_puhe "W nolla" → "W".
- Miksi: luku fy8-1 (rivi 119), sanasto, fy9-moderni (rivi 279) ja englanninkielinen kortti (`kortit/en/fy8.json:178`) käyttävät tunnusta W.

**E4. Vaimennuskerroin vai heikennyskerroin.** `content/fi/units/fy9-moderni/unit.md:377`, `glossary.json:5823`
- NYT: "heikennyskerroin", paksuus x. UUSI: "vaimennuskerroin (heikennyskerroin)", paksuus d.
- Miksi: luvut fy8-12 ja fy7-16 sekä kortti käyttävät sanaa vaimennuskerroin, ja luvussa fy8-12 paksuus on d.

**E5. Tasavirran tunnistuskaaviossa on eri tunnukset kuin tekstissä.** `content/fi/units/fy9-tasavirta/unit.md:13, 199, 237, 257, 258`
- NYT: ε, r, "sisäinen vastus". UUSI: E, R_s, "sisäinen resistanssi".
- Miksi: sama sivu käyttää riveillä 344–387 tunnuksia E ja R_s.

**E6. Sähkökentän tunnistuskaaviossa E tarkoittaa kahta suuretta.** `content/fi/units/fy9-sahkokentta/unit.md:19, 184, 194`
- NYT: E = ½CU². UUSI: W = ½CU² (myös kuvan merkintä ja aria-label).
- Miksi: samassa kaaviossa E on kentänvoimakkuus (rivi 56), ja saman sivun lasku rivillä 250 käyttää W:tä.

**E7. Säteilyenergian määritelmä on liian suppea.** `kortit/fy2.json:84` (kortti)
- NYT: "Auringosta Maahan kulkeutuva energiamuoto, joka mahdollistaa suuren osan maapallon energiavirroista."
- UUSI: "Sähkömagneettisen säteilyn kuljettama energia. Auringon säteilyenergia ylläpitää suurta osaa maapallon energiavirroista."
- Miksi: myös lamppu ja kuuma kappale säteilevät energiaa. Sama kohta englanniksi: `kortit/en/fy2.json:89`.

**E8. Resistiivisyyden suunta puuttuu.** `kortit/fy6.json:104` (kortti)
- NYT: "Aineelle ominainen suure, joka kertoo sen sähkönjohtavuudesta."
- UUSI: "Aineelle ominainen suure, joka kertoo, kuinka voimakkaasti aine vastustaa sähkövirtaa. Mitä suurempi resistiivisyys, sitä huonommin aine johtaa."

## 3. Pienet

**P1.** `glossary.json:1052` (paine). NYT: "Paineeseen paneudutaan tarkemmin myöhemmin." UUSI: poista virke. Se on tuntitekstiä, ei määritelmää.
**P2.** `glossary.json:3154` (yläsävel). NYT: "suljetun putken vain sen parittomia kertoja". UUSI: "toisesta päästä suljetun putken vain sen parittomia kertoja". Molemmista päistä suljetussa putkessa kaikki monikerrat ovat mahdollisia.
**P3.** `kortit/fy3.json:256` (Normaalipaine). NYT: "noin 101 325 Pa". UUSI: "101 325 Pa (noin 101 kPa)". Arvo on sovittu ja tarkka.
**P4.** `kortit/fy3.json:556` (Kriittinen piste). NYT: "Tämän lämpötilan yläpuolella…". UUSI: "Faasikaavion piste, jonka lämpötilan yläpuolella kaasua ei voi nesteyttää pelkästään painetta kasvattamalla." Piste ei ole pelkkä lämpötila.
**P5.** `kortit/fy6.json:148` (Lähdejännite). NYT: "Virtalähteen napojen". UUSI: "Jännitelähteen napojen".
**P6.** `kortit/fy2.json:276` (Energian siirtyminen). NYT: "muuttamatta säilymisen periaatetta". UUSI: "Energia kulkee kohteesta tai systeemistä toiseen. Energian kokonaismäärä säilyy."
**P7.** `content/fi/units/fy9-aallot/unit.md:249`. NYT: "Kaksi samassa vaiheessa värähtelevää lähdettä on havaintopisteestä matkaeron Δs = ½λ päässä." UUSI: "Kahdesta samassa vaiheessa värähtelevästä lähteestä havaintopisteeseen kulkevien aaltojen matkaero on Δs = ½λ."
**P8.** `content/fi/units/fy9-koe/unit.md:113–115` (piirakka). NYT: osuudet 3 + 6 + 15 + 16 + 17 + 14 + 15 + 16 = 102 %. UUSI: lisää "Pyöristyksen takia osuuksien summa on 102 %." tai näytä tehtävien määrät. Osuudet voivat olla oikein: 160 tehtävää voi pyöristyä näin.
**P9.** `content/fi/units/fy9-lampo/unit.md:269`. NYT: "T = θ + 273,15". UUSI: "T = θ + 273,15 K", kuten `fy9-kaasut/unit.md:575`, tai sama lukuarvomuoto molempiin.
**P10.** Taivutus "yksiköineen", esimerkiksi `content/fi/units/fy9-harjoituskoe/unit.md:328`, `lang/fi.json:2791` ja `:2852`. UUSI: "yksikköineen". Komitatiivissa on vahva aste (vrt. "tyttöineen"). Suomenkielisessä sisällössä ja `lang/fi.json`-tiedostossa on 57 väärää ja 29 oikeaa muotoa; oikea muoto on esimerkiksi `fy9-harjoituskoe/unit.md:388`.

## Tarkistettu ja kunnossa
- Laskettu Pythonilla ja oikein: geostationaarinen rata 42 200 km ja 3,07 km/s, renkaan paine 331 → 286 kPa, jään ja veden lämmitys 774 kJ, 320 MJ = 89 kWh, hyötysuhde 0,40, putoamisnopeus 9,9 m/s, kylpyvesi 4,73 kWh, kondensaattori 0,90 µC ja 4 mJ, fotoni 650 nm = 1,9 eV, ketjun hyötysuhde 11 %.
- Muut teoriatekstien luvut laskettiin vain käsin; niistä ei löytynyt virheitä.
- FY9:n sisäiset lukulinkit: kohteet ovat olemassa, ja linkin teksti vastaa luvun otsikkoa. Sanaston `lessons`- ja `see_also`-kohteet ovat olemassa.
- Kaavasivun muut kaavat ja nimet: ei virheitä.

## Mitä ei tarkistettu
- FY9:n `sovella/`-tehtävät ja ratkaisut, `inquiry.json`-tehtävien vastaukset ja poistumisliput (vain osa luettiin), tehtäväpankki, rutiinit ja minikokeet.
- Englanninkieliset ja selkokieliset versiot; englannin kortteja katsottiin vain löydösten kohdalla.
- Kuvien ulkoasu ja piirrokset: kuvat luettiin aria-label-tekstistä ja muutamasta merkinnästä.
- YO-tehtävähakemiston (`yo/tehtavat.json`, 535 riviä, joista 158 luonnosta) luokittelu YTL:n sivuja vasten sekä piirakan lukumäärät.
- Ulkoisten linkkien toimivuus verkossa ja sivut selaimessa.
- FY1–FY8:n lukuja ei luettu kokonaan: määritelmiä verrattiin niihin hauilla ja pistokokein.
