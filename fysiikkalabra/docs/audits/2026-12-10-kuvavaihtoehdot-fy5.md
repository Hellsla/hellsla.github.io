# Kuvavaihtoehdot, FY5: tarkka lista (työjono 61.3)

Perusta: `2026-12-06-kuvavaihtoehdot-suunnitelma.md`, FY1:n lista `2026-12-06-kuvavaihtoehdot-fy1.md` ja FY4:n lista
`2026-12-06-kuvavaihtoehdot-fy4.md` (opettajan päätökset B 288: luvun monivalinnat ja tehtäväpankki; perustelulliset ja
samaa kuvaa vastaavat vaihtoehdot jäävät tekstiksi; vanhat 4 FY5-tehtävää ennallaan). Sääntö: **kuvavaihtoehtoisessa
monivalinnassa on aina 4 vaihtoehtoa** (opettaja 2026-12-07).

Luettu: FY5:n kaikki monivalinnat, 158 kpl: luvun `inquiry.json` (fy5-1…fy5-17) ja tehtäväpankin `exercises.json`.
Jokaiselta kysyttiin suunnitelman kolme ehtoa: (1) vaihtoehdot eroavat piirrettävällä asialla, (2) jokainen vaihtoehto saa
eri kuvan, (3) kuva ei kerro oikeaa vastausta eikä korvaa ajattelua. Vaihtoehdon teksti, järjestys, `reveal`, `justify` ja
palautteet eivät muutu. Kuvat ovat luvun omissa `lessons/FY5/<id>/figures.py`-tiedostoissa (`opt-…` luvun tehtäville,
`pick-…` tehtäväpankin tehtäville), kuvatekstit kolmella kielellä.

## Valitut: 11 tehtävää, 44 kuvaa (rivit 9–11 ovat tehtäväpankin tehtäviä)

| # | Tehtävä | Vaihtoehdot ja kuvat | Miksi sopii |
|---|---|---|---|
| 1 | fy5-2 `ennuste-1` (tukivoimat, kun tukea siirretään) | kumpikin puolet painosta · siirretty tuki kantaa enemmän · kauempi tuki kantaa enemmän · kumpikin kasvaa | sama lankku ja painon nuoli, vain tukivoimien nuolten pituudet vaihtuvat |
| 2 | fy5-4 `check-1` (karusellin lapseen vaikuttavien voimien summa) | kohti keskipistettä · nopeuden suuntaan · poispäin keskipisteestä · nolla | sama karuselli ja lapsi, yksi nuoli vaihtaa suuntaa |
| 3 | fy5-6 `kertaus` (ISS:ään vaikuttava kokonaisvoima) | kohti Maata · liikkeen suuntaan · poispäin Maasta · nolla | sama rata ja asema, yksi nuoli vaihtaa suuntaa |
| 4 | fy5-6 `ennuste-1` (liian hidas satelliitti) | suoraan alas · pienempi ympyrä · soikea rata lähtökorkeudelle · jää paikalleen | sama Maa ja lähtökohta, vain rata vaihtuu |
| 5 | fy5-7 `ennuste-2` (jaksonaika kaksinkertaistuu) | huiput harvenevat · tihenevät · nousevat korkeammalle · **madaltuvat (uusi 4. vaihtoehto)** | neljä $(t,x)$-käyrää samoilla akseleilla ja alkuperäinen käyrä katkoviivalla |
| 6 | fy5-10 `ennuste-1` (narun merkityn kohdan liike) | edestakaisin narun suunnassa · ylös ja alas paikallaan · ylös ja alas ja eteenpäin · aallon mukana | sama naru ja aalto, vain kohdan liikkeen nuoli vaihtuu |
| 7 | fy5-13 `kertaus` (pulssin paluu kiinteästä päästä) | alaspäin · ylöspäin · ei mitään · kaksi kertaa suurempi | sama naru ja tuleva pulssi, vain paluupulssi vaihtuu |
| 8 | fy5-13 `tarkistus-1` (kitaran kielen perusvärähtely) | yksi aallonpituus · puoli, päät kupuja · neljännes · puoli, keskellä kupu | neljä seisovan aallon muotoa samalla kielen pituudella |
| 9 | fy5-3 L1-06 (nopeuden suunta ympyräliikkeessä) | kohti keskipistettä · poispäin · tangentin suuntaan · kiinteä suunta | sama rata ja kaksi pistettä, nuolten suunta vaihtuu |
| 10 | fy5-5 L1-06 (Maan ja Kuun vetovoimat) | yhtä suuret · Maahan paljon pienempi · Maahan suurempi · ei lainkaan | sama Maa ja Kuu, vain Maahan vaikuttavan voiman nuoli vaihtuu |
| 11 | fy5-14 L1-07 (lähestyvän ambulanssin kuultu taajuus) | kasvaa · sama kuin $f_0$ · pienempi · vakio ja suurempi | neljä $(t,f)$-käyrää samoilla akseleilla |

Uusi neljäs vaihtoehto vain tehtävässä 5 (fy5-7 `ennuste-2`, 3 → 4; teksti ja palaute kolmella kielellä, viimeiseksi,
muu ennallaan). Tukivoima ja muut voimat piirretään kosketuskohdasta kuten FY4:ssä (opettaja 2026-12-07).

## Hylätyt tai epäselvät (ryhmittäin)

| Ryhmä | Tehtävät | Syy |
|---|---|---|
| Lukuarvot, laskennalliset | fy5-1 `pred-1`, fy5-3 `ennuste-2`, fy5-5 `ennuste-2`, fy5-6 `tarkistus-1`, fy5-7 `ennuste-1` ja `tarkistus-1`, fy5-15 ja fy5-16 `ennuste`-tehtävät, fy5-17 `kertaus` ja `ennuste-1`, lähes kaikki pankin L1-07/L2-08 | vaihtoehdot lukuja tai suuruusluokkia |
| Syy, väite, virhe, selitys | `virhe`, `etsi-virhe`, `epavarmuus`, `models`-asettelu (fy5-6 `ennuste-3`, fy5-16 `ennuste-2`, fy5-17 `ennuste-2`), fy5-12 `tarkistus-1`, fy5-15 `tarkistus-1`, fy5-17 `tarkistus-1`, pankin selitystehtävät | vaihtoehdot eroavat selityksellä |
| Kaksi vaihtoehtoa saisi saman kuvan (B 288) | fy5-1 `check-1` (lukittu ovi ja kohtisuora työntö saranan vieressä), fy5-2 L1-06 (vaihtoehdot 0 ja 3: tanko pysyy levossa) | tekstiksi |
| Annetun aineiston lukeminen | fy5-7 `kertaus`, `virhe` ja `vaihe`, fy5-10 `virhe`, fy5-12 L2-08 | kuva toistaisi tehtävänannon |
| Kolme vaihtoehtoa, neljäs olisi lähellä oikeaa tai keinotekoinen | fy5-4 `pred-2` (neljäs, "suoraan tangenttia pitkin", olisi lähes oikea), fy5-5 `ennuste-1`, fy5-8 `pred-1`, fy5-9 `kertaus` ja `ennuste-1`, fy5-11 `ennuste-2` ja `ennuste-3`, fy5-11 `ennuste-1` (neljäs "riippuu aallonpituudesta" ei ole piirrettävissä) | koordinaattorille: tekstiä ei muuteta kuvan takia |
| **Sopii, ei tehty (kuluarvio)** | fy5-10 `tarkistus-3` (ilmamolekyylin liike), fy5-12 `ennuste-1` (vastakkaiset pulssit kohtaavat), fy5-4 L1-07 (kiihtyvyyden suunta; sama piirros kuin tehtävässä 2), fy5-8 `pred-1` (jousen voima kärryyn, tarvitsee neljännen vaihtoehdon) | seuraava PR, jos koordinaattori haluaa; arvio noin 4 tehtävää |
| Jo kuvina (ennallaan) | fy5-3 `ennuste-1`, fy5-4 `valitse`, fy5-4 L2-08, fy5-7 L1-09 | vanhat tehtävät |

Mitta-arvio: suunnitelman arvio FY5:lle oli 8–11 tehtävää; valitut 11 ovat arvion ylärajalla.

Kuvakaappaukset ennen ja jälkeen (360 px ja 1280 px, vastaukset kiinni): `2026-12-10-kuvavaihtoehdot-fy5-kuvat/` (jälkeen) ja
`2026-12-10-kuvavaihtoehdot-fy5-kuvat/ennen/` (ennen). Kuvat ovat uusia piirroksia: opettajan hyväksyntä (B) ja sen jälkeen
`reviews.py approve-figures` kunkin luvun ja tehtäväpankin osalta.
