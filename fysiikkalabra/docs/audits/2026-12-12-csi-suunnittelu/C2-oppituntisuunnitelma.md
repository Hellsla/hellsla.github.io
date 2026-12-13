# C2. Oppituntikohtainen suunnitelma, 23 × 75 min (Kiviruukki CSI, 2026-12-12)

Tila: ehdotus, ei hyväksytty. Laajuus ja opintopisteet ovat **suunniteltu / vahvistettava**. Järjestys ja luvut: C1 §3. Välineet ja hinnat: D4 (kaikki **ei vahvistettu**). Ei ratkaisua; tulokset kirjataan vasta ryhmän omista mittauksista. Tämä asiakirja on opettajan suunnitteluasiakirja: se ei ole opiskelijamateriaalia, eikä arviointikehystä julkaista opiskelijoille.

**Merkinnät.** Taso P = tavalliseen lukioon sopiva perustoteutus, A = Ahjo Makerspace -laajennus (syventävä, ei esivaatimus), V = virtuaalinen vaihtoehto tai valmis aineisto (oikea koe ensin; V korvaa vain, kun väline puuttuu). Kuorma: M matala, K kohtalainen, H korkea. Aikaylitysriski: **!** pieni, **!!** kohtalainen, **!!!** suuri. Tukitila: **O** Ohjattu, **P** Osittain ohjattu, **I** Itsenäinen (FY10:n tilat, `docs/inquiry.md`). Jokainen koe tehdään kolmesti (toistettavuus). Todisteet EV-xx: B2 §6; "tavoite = Osaan …" ja itsearviointi samalla väittämällä (Ruukkilabran rastit, D1 §3.2; avain `csi-N` ei vahvistettu).

## 1. Luvun rakenne ja Ruukkilabran seitsemän vaihetta

Sama oppituntisivu kuin FY-luvuissa (`templates/lesson.html`: Pohdinta · Ennusta · Tutki · Teoria · Esimerkit · Tehtävät · Testaa ja arvioi). Toimeksiannon 12 osiota eivät ole 12 näkyvää osiota vaan sisällön järjestys (D2 A2):

| Toimeksiannon osio | Vaihe | Käytännössä |
|---|---|---|
| 1 Tutkimuskysymys ja yhteys tapaukseen; 2 tavoitteet | Pohdinta | luvun kysymys ja todistenumero; "Tällä tunnilla opit" automaattisena |
| 3 Ennakkohypoteesi | Ennusta | sitoutuva ennuste ennen mittausta; kirjataan päiväkirjaan |
| 4 Tarvittava teoria | Teoria | lyhyt; luetaan etukäteen tai tunnin alussa (ei pitkää luentoa) |
| 6 Koe; 7 Mittausdata ja havainnot | Tutki | oikea koe ensin, taulukko, havainnot ennen tulkintaa |
| 8 Analyysi | Esimerkit | mallianalyysi toisella datalla (FY10 TVT-ohjeet linkkinä) |
| 5 Ydintehtävät; 9 Luotettavuus; 12 Syventävät | Tehtävät | ydintehtävät heti näkyvissä; epävarmuustehtävä aina mukana |
| 10 Johtopäätökset tapaukselle; 11 Itsearviointi | Testaa ja arvioi | "mitä tulos kertoo ja ei kerro" + rivi tutkintataululle |

Tuntiaikataulu (75 min = noin 70 + 5 siirtymää): aloitus (Pohdinta, Ennusta) / koe (Tutki) / data (Esimerkit, analyysi) / tulkinta (Tehtävät, Testaa ja arvioi) / päiväkirja. Sääntö: **enintään yksi uusi väline tai uusi analyysitapa per tunti** (D4 §1.5); jokaisella tunnilla minimitulos (kaikki ryhmät) ja laajennus; mittaus ei siirry kotiin, vain analyysi. Roolit kiertävät (mittaaja, kirjaaja, analysoija, tarkistaja); yksilöllinen osaaminen näkyy päiväkirjassa.

## 2. Taulukko A: tutkimus ja koe (tunnit 1–23)

| # | Luku · aihe | Tutkimuskysymys ja yhteys tapaukseen | Ennakkohypoteesi (kirjataan ennen mittausta) | Ydinkoe, taso P | Ahjo-laajennus A | Virtuaalinen V |
|---|---|---|---|---|---|---|
| 1 | CSI.01 Rikospaikka ja hypoteesit | Mitä tiedetään ja mitä ei? Millä mittauksella H1–H5 voisi erottaa? (B2 §1–6) | oma ennakkohypoteesi H1–H5 ja perustelu; "mitä mittaisin ensin" | ei koetta: pohjapiirroksen mittaus (siirtymä A→B mittakaavasta), tiedetyn ja tuntemattoman aikajana, lausuntojen erottelu havaintoon ja tulkintaan | vaunun pienoismalli 3D-tulostettuna (valinn.) | 2D-pohjapiirros (SVG) ja todistelista selaimessa |
| 2 | CSI.02 FY Mekaniikka: lattia ja kitka | Voiko vaunu liikkua A:sta B:hen ilman ihmistä? (EV-01, EV-02) | "kaltevuus riittää/ei riitä vierittämään vaunun" | vertailuvaunu VV-1: vierintä- ja liukukitka (lukitut takapyörät) jousivaa'alla ja kaltevalla tasolla; lattiaprofiilin kaltevuus datasta; voimien vertailu | micro:bit-kiihtyvyysanturi, valoportit | `fy4-6`-simulaatio ja valmis sarja |
| 3 | CSI.02 FY Jäljet, liikemäärä, energia | Minkä nopeuden jäljen pituus sallii? (EV-01, EV-07 alustava) | "jäljen tekemiseen riittää pieni/suuri nopeus" | VV-1 vedetään lukitulla pyörällä, jarrutusmatka s(v), v = √(2μ_k g s); videoanalyysi; dynamiikkavaunujen törmäys (p, E_k ennen/jälkeen) | valoportit, liikeanturi | `fy4-10`, `fy4-11` + valmis video |
| 4 | CSI.06 KE Systemaattinen analyysi | Millä testeillä turvalliset jauheet erotetaan? (EV-08 menetelmä; vertailuaineet A–G) | "mitkä testit erottavat parhaiten" | liukoisuus, pH (punakaali/paperi), johtavuus, kuplinta etikalla, jodi–tärkkelys (opettaja); kontrolli; testi × aine -matriisi | pH- ja johtavuusanturi | opettajan valmis testimatriisi |
| 5 | CSI.06 KE Tuntemattomat J1–J3, N1 | Mitä J1–J3 ja N1 ovat, ja mikä jää epävarmaksi? (EV-08, EV-09) | päätöspuun ennuste jokaiselle | päätöspuu käytäntöön; kvantitatiivinen osa: kaasun määrä per gramma (stoikiometria) ja tiheys sokeriliuossarjaan verraten; kontrollit; "kaksi ainetta, sama testi" | digitaaliset anturit | opettajan tulostaulukko |
| 6 | CSI.03 FY Jäähtymiskoe | Mitä jäähtymiskäyrä kertoo ajasta, ja mikä muuttaa sitä? | "suurempi massa → aikavakio suurempi/sama" | kuuma vesi (turvallinen lämpö), kaksi astiaa, T 1 min välein 20–25 min, T_ymp; ln(T−T_ymp) vs t → τ ± | micro:bit/Pi-logger, lämpökamera | CSI-kopio `thermal-insulation`-mallista (D3) tai valmis data |
| 7 | CSI.03 FY Lämpöhistoria | Miltä lämpöhistoria näyttää ja missä aikahaarukassa (laitteen kellolla) se alkoi muuttua? (EV-03, EV-05) | ennuste aikahaarukalle ennen sovitusta | EV-03-CSV: sovitus T = T_ymp+(T₀−T_ymp)e^{−t/τ}; laukun τ vertailulaukulla VL-1; elementin sulamislämpö kalorimetrialla (VE-1), Q = mL | kaksivaiheinen malli Pythonilla | simulaatio + valmis EV-03 |
| 8 | CSI.07 KE Kromatografia: Rf | Miten osat erottuvat ja kuinka toistettava Rf on? (EV-12 kynät K1–K6) | "mitkä kynät erottuvat eniten" | paperikromatografia kahdella liuottimella, 3 ajoa; Rf = d_aine/d_liuotin kuvasta; kontrollit; sokkoutus (koodatut kynät) | digikuva, ImageJ, ohutlevy | valmiit kromatogrammikuvat (ei virtuaalilabraa) |
| 9 | CSI.07 KE Lokikirjan musteet | Sopivatko merkintöjen musteet kyniin ja kuinka vahva vertailu on? (EV-12) | "merkintä i vastaa kynää …" lukitaan ennen koodien purkua | merkintöjen mustenäytteet (jäljennös vs. näyte: toteutus ei vahvistettu); Rf-vertailu; toistettavuuden raja | kuva-analyysi Pythonilla | valmiit kromatogrammit |
| 10 | CSI.09 BI Mikroskopia ja kuidut | Miten kuidut erotetaan ja mittaus kalibroidaan? (R-F1–R-F6) | "mitkä kuitutyypit erottuvat halkaisijalla" | mikroskoopin käyttö; okulaarimikrometrin kalibrointi; ≥ 20 kuitua/näyte, rakenne (kierre, suomut); histogrammi | digitaalimikroskooppi, laser-diffraktio (`fy10-hiuksen-paksuus`) | valmiit mikrokuvat mittakaavapalkein (kuvamittari) |
| 11 | CSI.09 BI Teippinäytteet | Mitä kuituja T1–T4 sisältävät ja kuinka vahva vertailu on? (EV-15) | "mitä tyyppejä löytyy" | T1–T4 + negatiivinen kontrolli; tyypit, lukumäärät, keskiarvo ± hajonta; vertailu R-F:ään; kontaminaatio; **tutkintataulun 1. katsaus** | Python-histogrammi | valmiit kuvat |
| 12 | CSI.04 FY Ääni ja spektri | Mitä taajuus ja spektri kertovat äänilähteestä? | "sama perustaajuus, eri sointi näkyy spektrissä" | oma referenssiääni (virityshaarukka, kännykkä), Audacity-spektri, perustaajuus ja harmoniset, Δf = 1/T | mikrofoni + Python FFT | valmiit spektrikuvat (selainanalysaattori ei vahvistettu) |
| 13 | CSI.04 FY Ääniloki ja kello | Mikä on laitteen kellon virhe? (EV-04; B2 §4:n tunnetut tapahtumat, jos ne ovat lokissa: vahvistettava) | "virhe on pieni/suuri" | tunnetut tapahtumat ääniloki-aika-akselille → Δt ±; päivitetään tunnin 7 aikahaarukka | spektrogrammi Pythonilla | valmis spektrogrammikuva |
| 14 | CSI.08 KE Beer–Lambert | Miten pitoisuus mitataan absorptiolla? | "A kasvaa suoraan pitoisuuden mukana" (rajoineen) | ruokavärin laimennussarja (5 pit.), A 630 nm (kolorimetri tai LED+valoanturi; muuten valokuva-RGB), kalibrointisuora ± | oma LED-valoanturi tai micro:bit/Pi-spektrometri | valmis datasarja |
| 15 | CSI.08 KE Kalibrointi ja johtavuus | Onko KAL-B oikean pitoinen ja mittaavatko mittarit samaa? (EV-10, EV-11) | "KAL-B poikkeaa nimellisestä yli epävarmuuden" | KAL-B, KAL-0, tahra → c ± (c₁V₁ = c₂V₂); johtavuussarja (NaCl); laite vs. käsimittari | johtavuus- ja valoanturi | valmis data |
| 16 | CSI.11 BI Hiivan lämpötilakäyrä | Riippuuko kaasuntuotto lämpötilasta, ja voiko sillä mitata lämpöhistoriaa? (EV-13) | "10 °C nousu kaksinkertaistaa/ei kaksinkertaista tuottoa" | ryhmä = yksi lämpötila (5/12/21/30 °C), luokan yhteinen kalibrointikäyrä; V0–V5 ruiskukuvat → lämpöarvio; pH-liuska | paine-/kaasuanturi | valmis datasarja |
| 17 | CSI.11 BI Siitepöly, otanta, B-1 | Mitä T-näytteiden hiukkaset ja B-1 kertovat, ja kuinka edustava otos? (EV-14, EV-16) | "yleisin tyyppi on …" | R-P1–R-P3 referenssit; T-näyte: tyypit, halkaisija (µm), lukumäärä/cm²; negatiivinen kontrolli; B-1 vs R-H solukoko | digimikroskooppi + Python | kuvat + kuvamittari (virtuaalimikroskooppia ei rakenneta) |
| 18 | CSI.05 FY Taitekerroin | Mikä on N1:n taitekerroin ja mitä se lisää KE-tuloksiin? (EV-09) | "n(N1) lähempänä … kuin sokeriliuosten" | laser + puoliympyrälasi/vesiastia, Snell; n(c) sokeriliuossarjalle; polarisaatio (valinn.) | kulmateline 3D-tulostettuna | `fy7-10…15`-simulaatiot |
| 19 | CSI.05 FY Kuva-analyysi, IR | Kuinka epävarma kuvasta mitattu pituus on, ja mitä IR-kuva oikeasti kertoo? (EV-07, EV-06, EV-01) | "vino kuvauskulma muuttaa pituutta vähän/paljon" | kuvamittari: kaksipisteinen kalibrointi, perspektiivi, pituus ±; IR-kuva ja emissiviteetti (ε-korjattu T) | lämpökamera + mattamusta kalibrointi | valmiit kuvat |
| 20 | CSI.10 BI DNA: rakenne, eristys | Mitä DNA on, miten se eristetään, mitä PCR monistaa? (menetelmä) | "mistä näytteestä saa eniten DNA:ta" | kiivi/banaani/sipuli: pesuaine, suola, kylmä etanoli; kontrolli (ilman pesuainetta); PCR 2ⁿ taulukossa; **ei opiskelijan DNA:ta** | mikroskooppikuva, Python-monistussimulointi | opettajan video tai kuvasarja |
| 21 | CSI.10 BI Keinotekoiset profiilit | Mitä profiili voi ja ei voi kertoa? (EV-17) | alustava vastaavuusennuste (ei lopullinen) | geelikuva/taulukko: fragmenttikoko log-asteikolla (ladder), alleelit 6 lokuksessa, negatiivinen kontrolli D4, seos; satunnaisvastaavuus; 1000 näytteen taulukko (herkkyys, spesifisyys) | ruokavärielektroforeesi agarilla, ≤ 12 V (ei vahvistettu) | kuvamittari + puolilogaritminen kuvaaja |
| 22 | CSI.12 Yhdistäminen | Mitkä todisteet ovat riippumattomia, mikä ratkesi ja mikä ei? | "mikä hypoteesi on nyt tuetuin" (verrataan tuntiin 1) | riippuvuustaulu (lähde/laite/tapahtuma/kerääjä), täysi tutkintataulu, "mitä hypoteesin pitäisi vielä ennustaa" | – | tutkintataulu selaimessa, paikallinen, JSON-vienti |
| 23 | CSI.12 Lausunto | Mitä lausunto saa väittää kolmella kerroksella ja mitä ei? | palataan tunnin 1 ennakkohypoteesiin | asiantuntijalausunto 1–2 s; vertaispalaute ryhmien kesken (tutkimuksen laatu, ei oikea syyllinen) | – | sama |

## 3. Taulukko B: aika, tulos ja rajat

Ajat min: aloitus / koe / data / tulkinta / päiväkirja (summa 70). Tulos kirjataan tutkintataululle ja päiväkirjaan.

| # | min | Konkreettinen tulos | Mitä ei voi päätellä | Kuorma · riski |
|---|---|---|---|---|
| 1 | 15/15/20/15/5 | oma ennakkohypoteesi; siirtymä A→B ± (pohjapiirros); aikajanan aukot | mitä tapahtui; kuka; että tapahtui rikos | K · !! (tunti ylikuormitettu, ks. C1 §7) |
| 2 | 10/30/15/10/5 | μ_vierintä, μ_liuku ± ja kaltevuus; sallittu liike | kuka tai mikä vaunua liikutti | K · !! |
| 3 | 5/30/20/10/5 | nopeusväli ± jäljen pituudesta; mahdottomat sarjat | tahallisuutta; nopeutta ilman kitkan tuntemista | K–H (videoanalyysi uusi) · !! |
| 4 | 10/30/15/10/5 | testi × aine -matriisi, päätöspuu | aineen alkuperää; sitä, ettei testi erota | K · !! (monta pientä testiä × 6 ryhmää) |
| 5 | 5/25/20/15/5 | J1–J3, N1: tunnistus tai "ei erotettavissa"; tiheys ± | alkuperää; tahallisuutta; N1:tä vain yhdellä testillä | K · !! |
| 6 | 10/25/20/10/5 | τ ± ja mallin pätevyysalue | todellista aikaa muussa ympäristössä; "tarkka aika" | K · !! (jäähtyminen hidas; tauko täytetään datalla) |
| 7 | 5/20/25/15/5 | aikahaarukka laitteen kellolla, kello tarkistamatta | oikeaa kellonaikaa; kuka avasi tai siirsi | K–H · !!! |
| 8 | 10/30/20/5/5 | Rf ± ja erottelukyky | mustetta kirjoittajan kannalta; yhteistä kynää | M–K · !! (eluutio 15–20 min) |
| 9 | 5/20/25/15/5 | yhteensopivat merkintä–kynä -parit; vertailun vahvuus | kuka kirjoitti; milloin; muutettiinko tekstiä | K · !! |
| 10 | 10/30/20/5/5 | halkaisijajakaumat ± ja rakenne | mistä kuitu on peräisin | H (mikroskooppi + kalibrointi) · !!! |
| 11 | 5/25/20/15/5 | kuitutyypit ja lukumäärät pinnoittain; ensimmäinen kolmen tieteen rivi | milloin kuitu jäi; tarkoitusta; että sama laji = sama lähde | H · !!! |
| 12 | 10/20/25/10/5 | referenssispektrit ± | äänilähteen tunnistus ilman referenssiä | H (Fourier uusi) · !!! |
| 13 | 5/20/25/15/5 | kellon virhe ± ja päivitetty aikahaarukka | todellista tapahtumahetkeä ilman riippumatonta ankkuria | K · !! |
| 14 | 10/25/25/5/5 | kalibrointisuora ± ja mittausrajat | pitoisuutta lineaarialueen ulkopuolella | H (pitoisuus + A + sovitus) · !!! |
| 15 | 5/25/20/15/5 | KAL-B pitoisuus ±; mittarien ero; kalibroinnin pätevyys | miksi liuos on tässä tilassa; tahallisuutta | K · !! |
| 16 | 5/30/15/15/5 | kalibrointikäyrä; riippumaton lämpöarvio V0–V5; vertailu tuntiin 7 | tarkkaa hetkeä (hiiva integroi); sitä että kaksi mittaria olisi sama todiste | H · !!! |
| 17 | 5/30/15/15/5 | tyypit ja lukumäärät; B-1 vs R-H; edustavuus | milloin ja mitä reittiä hiukkaset tulivat | K–H · !!! |
| 18 | 10/25/20/10/5 | n(N1) ±; yhdistelmä KE-tulokseen | N1:n alkuperää yksin | K · ! |
| 19 | 5/20/25/15/5 | korjattu pituus ± (EV-07/01); emissiviteettikorjattu T (EV-06) | tarkkaa nopeutta; "tuoreutta" ilman mallia | K–H · !! |
| 20 | 10/25/10/20/5 | eristyssaanto ± ja kontrollin rooli | kenen DNA; että sakka on puhdasta DNA:ta | M–K · !! (etanoli kylmäksi ja sakan odotus) |
| 21 | 5/15/25/20/5 | alleelit, poissulut, seoksen tulkinta; herkkyys–spesifisyys–taulukko | osallisuutta tai kosketuksen aikaa; "syyllisyyttä" | H · !!! |
| 22 | 10/20/20/15/5 | täysi tutkintataulu (tuki, vastaan, riippuvuus, luotettavuus, jatkotutkimus) | tahallisuutta mittauksista; "kaksi riippuvaa = kaksi todistetta" | K–H · !!! |
| 23 | 10/0/35/20/5 | lausunto kolmella kerroksella; epävarmuus näkyvissä | oikeaa syyllistä; prosenttisyyttä | H · !!! (kirjoitus 2 tunnin vaatima) |

## 4. Taulukko C: oppiminen, tuki ja havainnointi

Tavoite alkaa "Osaan …"; itsearviointi on sama väittämä (tasot a–d). Havaintopisteet: opettajan formatiiviset huomiot (ei prosenttimallia, ei pisteytystä syyllisyydestä). Kytkennät vain D1 §1:n vahvistamiin lukuihin; KE- ja BI-aiheille ei ole Ruukkilabran omaa lukua (D1 §7 kysymys 7). "ei vahvistettu" = tunnusta ei tarkistettu.

| # | Tavoite (Osaan …) · itsearviointi | Valinnainen syventävä | Kytkentä: FY-luvut, TVT | Tuki | Havaintopisteet |
|---|---|---|---|---|---|
| 1 | erottaa havainnon, tulkinnan ja johtopäätöksen; kirjata ennakkohypoteesin | lausuntojen ristiriitojen luokittelu | `fy1-3`; `tvt-tyoselostus` | O | ennakkohypoteesi perusteltu; havainto ja tulkinta eri sarakkeissa |
| 2 | mitata kitkakertoimen ja esittää epävarmuuden | kaltevan tason sovitus | `fy4-6`, `fy10-liukukitka`, `fy1-5` | O | toistot; yksiköt; virhearvio |
| 3 | päätellä nopeuden jarrutusmatkasta ja käyttää liikemäärää ja energiaa | videoanalyysi (Tracker) | `fy4-9`, `fy4-10`, `fy4-11`, `tvt-videoanalyysi`, `tvt-nopeus-datasta` | O→P | kaava symbolisesti ensin; mallin raja mainittu |
| 4 | suunnitella testisarjan kontrolleineen | testien erottelukyvyn arvio | `fy1-3` | O | kontrolli mukana; testit kirjattu |
| 5 | tunnistaa aineen useasta testistä ja sanoa, milloin testi ei erota | väärä positiivinen ensimmäisenä esimerkkinä | `fy1-7` (tiheys) | P | "ei erotettavissa" sallittu ja perusteltu |
| 6 | sovittaa jäähtymismallin ja tulkita τ:n | ympäristökorjaus | `fy3-6`, `fy3-12`, `fy10-jaahtyminen`, `tvt-epavarmuus` | O | puolilogaritminen käyrä; τ ± |
| 7 | arvioida ajan haarukkana, ei tarkkana arvona | kaksivaiheinen malli (pätevyys tarkistettava) | `fy3-5`, `fy3-7`, `fy10-lammonjohtuminen` (ei vahvistettu) | P | haarukka ja syy; kello mainittu |
| 8 | laskea Rf:n ja arvioida sen toistettavuuden | poolisuuden vertailu liuottimilla | `fy1-3` | O | 3 ajoa; Rf ± |
| 9 | verrata näytteitä sokkona ja kertoa vertailun rajan | ohutlevy | `tvt-epavarmuus` | P | koodit lukittu ennen avausta |
| 10 | käyttää mikroskooppia ja kalibroida mittakaavan | halkaisija diffraktiolla | `fy10-hiuksen-paksuus`, `fy1-3` | O | kalibrointi; ≥ 20 mittausta |
| 11 | vertailla jakaumia keskiarvon ja hajonnan avulla; huomioida kontaminaation | kuitujen ominaisuuksien vertailu tilastollisesti | `tvt-epavarmuus` | P | kontrolli; ei "sama laji = sama lähde" |
| 12 | lukea spektriä ja erottaa harmoniset | spektrogrammi, Python | `fy5-10`–`fy5-13`, `fy10-resonanssi`, `fy10-aanennopeus` | O | Δf; referenssi oma |
| 13 | korjata kellon virheen riippumattomalla ankkurilla | Doppler | `fy5-14`, `fy5-15` | P | ankkuri nimetty; päivitetty rivi |
| 14 | tehdä kalibrointisuoran ja käyttää sitä | oma kolorimetri | `fy1-4`, `fy8-2`, `fy8-12`/`fy8-13` (eksponentiaalinen vaimeneminen: analogia, ei vahvistettu), `fy7-9` | O | lineaarisuus; mittausrajat |
| 15 | laskea laimennuksen ja vertailla mittareita | virheen eteneminen | `fy6-3` (johtavuus), `tvt-epavarmuus` | P | c ±; mittarien ero kirjattu |
| 16 | tulkita kalibrointikäyrästä lämpötilan ja arvioida kahden mittarin riippumattomuuden | Q₁₀ ja denaturoituminen | `fy3-6`, `fy1-4` | P | kaksi mittaria ristiin; ero ± |
| 17 | laskea otoksesta jakauman ja arvioida edustavuuden | Poisson-laskenta | `fy1-3` | P→I | otos; kontrolli; epävarmuus |
| 18 | mitata taitekertoimen ja käyttää sitä aineen tunnistukseen | polarisaatio | `fy7-10`–`fy7-12`, `fy7-15`, `fy10-taitekerroin` | P | n ±; yhdistely |
| 19 | arvioida kuvamittauksen virheet ja emissiviteetin vaikutuksen | IR-kalibrointi | `fy7-9`, `fy10-lammonjohtuminen` (ei vahvistettu) | I | suunnittelee oman tarkistuksen |
| 20 | kuvata DNA:n rakenteen ja eristyksen vaiheet; perustella miksi opiskelijan DNA:ta ei käytetä | PCR-laskenta, perimäetiikka | ei FY-lukua; `fy8-9` (satunnaisuus, ei vahvistettu) | O | kontrolli; etiikkamerkintä |
| 21 | lukea geelin, erottaa herkkyyden ja positiivisen ennustearvon | satunnaisvastaavuus | `fy1-4` (log-asteikko, ei vahvistettu) | P | luonnolliset frekvenssit; ei syyllisyys-% |
| 22 | arvioida todisteiden riippumattomuuden ja jättää kysymyksiä avoimeksi | ristiriitataulukko | `tvt-tyoselostus`, FY10:n raporttikehys | I | riippuvuudet nimetty; avoimet kohdat |
| 23 | kirjoittaa lausunnon, jossa kolme kerrosta eroteltu | vertaisarvion perustelu | `tvt-tyoselostus` | I | kerrokset; epävarmuus; vaihtoehtoiset selitykset |

## 5. Tukitila ja itsenäisyys kurssin yli

Tuki laskee polulla, mutta palaa uuden aiheen alussa: **O** tunnit 1–2, 4, 6, 8, 10, 12, 14, 20; **P** tunnit 3, 5, 7, 9, 11, 13, 15–18, 21; **I** tunnit 19, 22–23. Luvun sisällä ensimmäinen tunti ohjattu, toinen avoimempi (ryhmä valitsee menetelmän ja perustelee). Tunnilla 19 ryhmä suunnittelee oman tarkistusmittauksen; tunneilla 22–23 ryhmä itse päättää, mitä lisätutkimusta sen lausunto edellyttäisi. Tämä noudattaa pedagogiikan §19 kaarta, ei sitä jäykkänä sääntönä.

## 6. Realismin ja kuorman yhteenveto

- **Suurin aikaylitysriski (!!!):** tunnit 7, 10–12, 14, 16–17, 21–23. Varaudu: valmis V-aineisto jokaiselle, minimitulos ensin, analyysi voi siirtyä seuraavan tunnin alkuun.
- **Raskain kuorma (H):** 10–12, 14, 16, 21, 23. Näiden vuoksi lukujen toinen tunti on kevyempi uuden työkalun osalta.
- **Valmistelu opettajalle** ennen tunteja: hiivapullot ja jäähdytetty etanoli edellisenä päivänä (16, 20), mustekynät ja kromatografiapaperit (8–9), vertailunäytteet (4–5, 10–11, 17), geelikuvat ja profiilitaulukko (21) – D4 §5.
- Turvallisuus: vain turvalliset mallinäytteet; ei opiskelijan DNA:ta, ei ruumiinnesteitä; hyväksyntä koulun vastuuhenkilöltä (D4 §4, valmisteilla).
- Ei ratkaisuavainta tässä eikä opiskelijamateriaalissa; B2:n opiskelijan osa riittää tunnin 1 aineistoksi.
