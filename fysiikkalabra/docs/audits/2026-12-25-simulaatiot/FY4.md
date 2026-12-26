# FY4:n simulaatiot (työjono 111.2)

Simulaatioita on 15 (luvuissa fy4-15 ja fy4-16 ei ole simulaatiota). Päätulos: mallien lukemat täsmäävät itse laskettuihin arvoihin. Ainoa P0-vika on fy4-17:ssä: nesteen vastus vaikuttaa myös nesteen yläpuolella.

Yksittäisiä havaintoja: P0 1, P1 9, P2 15. Usean simulaation yhteiset poikkeamat ovat omassa osassaan eivätkä sisälly lukuihin.

**Miten luettiin.** Koodi ja tekstit haarojen `claude/korjauslista-fy4`, `claude/korjauslista-fy5` ja `claude/korjauslista-selain` yhdistetystä tilasta. Simulaatiot jaettiin neljälle lukijalle (agentti), jotka laskivat ja ajoivat jokaisesta vähintään kolme tilaa. Kirjaaja ajoi uudelleen tai tarkisti koodista P0-viat ja P1-viat sekä suurimman osan P2-vioista; pelkät tekstihuomiot on tarkistettu lukemalla. Korjausehdotuksia ei ole kokeiltu. Puhelinleveyden kuvia katsottiin vain osasta. `selain.md`:n havaintoja ei toisteta.

Kaikissa malleissa g = 9,81 m/s². Rivinumerot ovat yhdistetystä tilasta; polut alkavat kansiosta `fysiikkalabra/`. "NYT/UUSI" on ehdotus, jonka opettaja hyväksyy.

## Havainnot

| Simulaatio | Havaittu ongelma (tiedosto:rivi; toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy4-17 | Nesteen vastus vaikuttaa kuutioon, vaikka se on kokonaan nesteen yläpuolella. (assets/sims/fy4/fy4-17/sim.js:34–35 (c ei riipu upoksissa olevasta osasta); toisto: koivu, elohopea, 1,0 dm³, 30 cm: t = 0,141 s, alapinta 1,9 cm pinnan yläpuolella, V_syrj = 0, F_v = 9,34 N alaspäin, kun G = 6,38 N; ΣF = −15,7 N, vaikka ilmassa oikea arvo on −G = −6,38 N ja F_v = 0. Männyllä sama (2,73 N, t = 0,144 s).) | P0 | kerro c osuudella hs/L tai aseta Fv = 0, kun hs = 0. | vain lyhyt välivaihe, ei muuta lopputilaa eikä mitään tekstin lukua. | y < 0 → Fv = 0. | Korjaus (111.6) |
| fy4-3 | Kokeen 1 taulukossa näkyvät ohjelmakoodin avaimet "puu", "jaa" ja "kitkaton" eikä valikon nimiä "puulattia", "jää" ja "kitkaton pinta (ajatuskoe)" (content/fi/FY4/fy4-3/inquiry.json:132–136 (fi-easy samat rivit; en :132–136, jossa taulukkoon tulee suomea); toisto: koe 1, neljä pintaa: rivit "matto ∣ puu ∣ jaa ∣ kitkaton") | P1 | NYT: "pinta": {"matto": "matto"} UUSI: "pinta": {"matto": "matto", "puu": "puulattia", "jaa": "jää", "kitkaton": "kitkaton pinta"} (en vastaavasti) | taulukon nimen pitää olla sama kuin valinnan | test_inquiry: koe 1:n rivien ensimmäinen solu = valikon teksti | Opettajan hyväksyntä tekstille |
| fy4-3 | Kuvaajan t ja lukeman t ovat eri suureita samalla tunnuksella: kuvaajan aika alkaa työnnöstä, lukema irrotuksesta (assets/sims/fy4/fy4-3/sim.js:92 ja graph(); lang/fi.json:1450 (fi-easy ja en samat rivit); toisto: v₀ = 3,0 m/s, puu: työnnön aikana lukema s = 0,00 m, t = 0,00 s, vaikka laatikko liikkuu (v = 1,70 m/s, kuvaajan t = 0,19 s); kitkaton, v₀ = 3: lukema t = 4,00 s, kuvaajan piste 4,33 s (oma lasku: työntö 2·0,50/3,0 = 0,33 s)) | P1 | NYT: "$v = …$, $s = …$, $t = …$" UUSI: "$v = …$, irrotuksesta: $s = …$, $t = …$" | oppilas lukee kuvaajasta liukuajaksi 4,33 s ja lukemasta 4,00 s | lukeman tekstissä on "irrotuksesta" | Opettajan hyväksyntä tekstille |
| fy4-3 | Kitkattomalla pinnalla (v₀ ≤ 2,0 m/s) ajo jatkuu kuvaajan ulkopuolelle: akseli loppuu 6 s:iin, viiva katkeaa ja nykyhetken piste katoaa (sim.js:17 ja :20 (tmax: 6), :244–:247; toisto: v₀ = 1: ajo kestää 1,0 + 12,0 = 13,0 s, kun t = 8,0 s, pistettä ei näy; v₀ = 2 (liukusäätimen oletus): 0,5 + 6,0 = 6,5 s) | P1 | akseli mukautuu (6 tai 14 s) ajon kestoon | juuri tapaus "nopeus pysyy" jää kuvaajassa kesken | kitkaton, v₀ = 1, lopussa kuvaajan tmax ≥ 13 s | Kuva opettajalle |
| fy4-3 | Radan päässä nopeusnuolen kärki leikkautuu kuvan reunaan ja v-tunnus tulee nuolen päälle (sim.js:136, situation(): len = 12 + v·18, tunnus Math.min(…, 590 − fh); toisto: kitkaton, v₀ = 3 (koe 1:n lukitut arvot): kärki x = 571 + 33 = 604 px, kuva 600 px; tunnus nuolen varren päällä myös v₀ = 2:lla) | P1 | siirrä nuolta sisäänpäin pituutta muuttamatta, kuten fy4-2:n tail() |  | nuolen kärki + tunnus ≤ 596 px, kun x = 12 m | Kuva opettajalle |
| fy4-6 | Nopeusnuolen kärki menee kuvan vasemman reunan yli, ja lopussa näkyy vain varren pätkä (assets/sims/fy4/fy4-6/sim.js:148, situation(): L = Math.min(70, 16 + 26v), x2 = x1 − L ilman rajausta; toisto: 35°, 2,0 kg, puu puulla (kokeen 2 alkutila): kärki on ulkona, kun liukumatka on yli 0,62 m (v ≥ 2,0 m/s; loppu 2,46 m/s); 27°: 0,74 m:stä alkaen; kuvakaappaukset d = 0,73 m ja 45°) | P1 | siirrä nuolta rinnettä ylös niin, että kärki pysyy kuvassa (x ≥ 6 px), pituutta muuttamatta | nuolen suunta ei näy juuri silloin, kun nopeus on suurin | nuolen kärjen x ≥ 0 liu'un lopussa kulmilla 27°, 35° ja 45° | Kuva opettajalle |
| fy4-7 | Käyttöohje neuvoo etsimään pylväitä oikealta, mutta leveällä näytöllä ne ovat kuvan yläosassa rampin yläpuolella (content/fi/FY4/fy4-7/inquiry.json:115 (fi-easy :115, en :115 "On the right"); toisto: 1280 px, kuvakaappaus; sim.js setLayout: pylväät y = 0–146 px, ramppi alla) | P1 | NYT: "Oikealla (puhelimessa alla) oranssi pylväs on liike-energia…" UUSI: "Rampin yläpuolella (puhelimessa alla) oranssi pylväs on liike-energia…" | ohje ei vastaa kuvaa | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-9 | Puhelimella kimmahduksen jälkeinen nopeusnuoli menee kuvan vasemman reunan yli ja kärki häviää; jäljelle jää viiva ilman suuntaa juuri silloin, kun suunnan kääntyminen on asia. (assets/sims/fy4/fy4-9/sim.js:167–168; toisto: leveys 390 px, 1,0 kg, 2,0 m/s, keskikova, kärry kimpoaa, ajo loppuun: v-nuoli leikkautuu, p mahtuu. Oma lasku: loppupaikassa nuolen alku on x ≈ 85 yksikköä, U = 0,8·600/324 = 1,48, pituus 2·34·U = 101 > 85. 2,0 kg:lla myös p: 4·22·U = 130 > 85. Työpöydällä 2,0 kg:lla p = 88 > 85, eli kärki juuri reunalla.) | P1 | sama pienempi kerroin molempiin suuntiin (kapealla v enintään noin 24·U ja p noin 13·U, leveällä p noin 20), tai ajo loppumaan aiemmin; ei hiljaista katkaisua. | lukema sanoo v = −2,00 m/s, mutta kuvassa suunta ei näy. | kapea näkymä, kaikki m ja v0 = 2, kimpoaa: nuolen kärki x ≥ 4. | Kuva opettajalle |
| fy4-14 | Kiihtyvyys- ja nopeusnuoli katkeavat ilman merkkiä, joten pituus ei enää kerro suuruutta. (assets/sims/fy4/fy4-14/sim.js:167–170 (`Math.min(Math.abs(val) * scale, room)`); toisto: 80 kg, vatsa, varjo, tauko t = 20,68 s: a = −35,0 m/s², pituuden pitäisi olla 35·4 = 140, piirtyy noin 81 (sama kuin 20 m/s²:lla). Ajossa ∣a∣ > 20,3 m/s² hetkestä 20,47 s hetkeen 21,51 s ja huippu on 39,2 m/s²; nuoli ei siis muutu koko sinä aikana. Nopeusnuoli: pää edellä 88,6 m/s pitäisi olla 84, piirtyy noin 75, joten 80 kg ja 100 kg (99,0 m/s) näyttävät samalta.) | P1 | pienempi kerroin, joka mahtuu (a: 80/40 = 2 px, v: 74/100 = 0,74 px leveällä; kapealla vastaavasti), tai sama kahden vinoviivan katkaisumerkki kuin voimanuolissa ja ohjeeseen lisäys. NYT: "Jos voimanuoli ei mahdu voimakuvioon, se katkaistaan kahdella vinoviivalla, ja sen arvo näkyy lukemissa." UUSI (vain jos valitaan merkki): "Jos nuoli ei mahdu kuvaan, se katkaistaan kahdella vinoviivalla, ja sen arvo näkyy lukemissa." | Koe 2 pyytää seuraamaan juuri nopeus- ja kiihtyvyysnuolta varjon auetessa. | nuolen pituus/∣a∣ vakio, kun a = −20 ja −39 (tai katkaisumerkki piirretty). | Opettajan hyväksyntä tekstille |
| fy4-17 | Liikkeen aikana lukemista puuttuu nesteen vastus Fv, vaikka se on voimakuviossa ja sisältyy ΣF:ään: näkyvät luvut eivät täsmää. (assets/sims/fy4/fy4-17/sim.js:100 ja 106; lang-avain "lukemat" (fy4-17); toisto: teräs, vesi, 1,0 dm³, vapautetaan 0 cm, tauko y ≈ 15 cm: G = 76,52, Fnoste = 9,81, N = 0,00, ΣF = −20,71 N. Oma lasku ilman Fv: 9,81 − 76,52 = −66,71; Fv = 45,99 N, ja 9,81 + 45,99 − 76,52 = −20,72.) | P1 | lisää lukemiin "$F_\text{v} = {{Fv}}\,\text{N}$" (fi ja en); tangolla 0,00. | ohje lupaa, että mahtumattoman voimanuolen suuruus näkyy lukemissa. | G, Fnoste, N, Fv ja Fp näkyvistä luvuista laskettu summa = ΣF. | Korjaus (111.6) |
| fy4-1 | Käyttöohje puhuu radan pisteistä, mutta radalla on lyhyet pystyviivat; pisteet ja neliöt ovat kuvaajassa (content/fi/FY4/fy4-1/inquiry.json:146 (en :150 "points on the track"; sim.js piirtää p.line-viivat); toisto: tapaus 3, t = 6 s, kuvakaappaus) | P2 | NYT: "…ja radan pisteet merkitsevät kokonaisia sekunteja." UUSI: "…ja radan pystyviivat merkitsevät kokonaisia sekunteja." | oppilas etsii radalta merkkiä, jota siellä ei ole | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-3 | Teksteissä taulukon liukumatka matolla on 1,125 m, mutta taulukko ja lukema näyttävät 1,13 m; silloin F_μ·s = 40 · 1,13 = 45,2 N·m eikä 45 (content/fi/FY4/fy4-3/inquiry.json:164, 181, 199 (fi-easy ja en samat); toisto: koe 1, matto: "1,13") | P2 | mittaukselle s "decimals": 3 (scripts/inquiry.py:279 tukee) → 1,125; 2,250; 4,500; 12,000 | vihje, ratkaisu ja mallivastaus nojaavat tarkkaan arvoon | koe 1:n solu "1,125" | Korjaus (111.6) |
| fy4-3 | Nopeusnuolen pituus ei ole verrannollinen nopeuteen (12 + 18v px): 1 m/s → 30 px, 3 m/s → 66 px eli 2,2-kertainen, vaikka nopeus on 3-kertainen (sim.js:136) | P2 | 22·v px | hidastuminen näyttää liian pieneltä | ei tarvita | Kuva opettajalle |
| fy4-4 | Kiihtyvyysnuolen vähimmäispituus 10 px vääristää vertailua: a = 0,5 m/s² → 10 px ja a = 1,0 m/s² → 12 px, vaikka kiihtyvyys kaksinkertaistuu; myös 0,33, 0,5 ja 0,67 m/s² piirtyvät yhtä pitkinä (assets/sims/fy4/fy4-4/sim.js:163, motion(): Math.max(10, ∣val∣·scale); toisto: koe 1, F = 0,5 ja 1,0 N, m = 1,0 kg) | P2 | a:n mittakaava 24 px per m/s² ja pienempi kärki lyhyelle nuolelle (6 m/s² → 144 px mahtuu, nuoli siirtyy jo reunalla) | kokeen 1 idea on juuri kaksinkertainen kiihtyvyys | ei tarvita | Kuva opettajalle |
| fy4-4 | Tahtia "normaali" ei kerrota hidastukseksi: 1,0 s:n ajo kestää 2,5 s, vain "nopea" on todellinen (content/fi/FY4/fy4-4/inquiry.json:131; toisto: mitattu 0,400 mallisekuntia/s) | P2 | NYT: "*Nopeus* hidastaa tai nopeuttaa liikettä muuttamatta lukemia." UUSI: "*Nopeus* muuttaa vain animaation tahtia: *nopea* on todellinen tahti, ja *normaali* on hidastettu ($1{,}0\,\text{s}$ näkyy $2{,}5\,\text{s}$:ssa)." | kärryn liike näyttää muuten 2,5 kertaa hitaammalta kuin lukema | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-5 | Ajo ei pääty, ja kuva lakkaa vastaamasta lukemaa: nopeusnuoli on aina 80 px, kun v ≥ 5,5 m/s, ja jää liikkuu enintään 12 m/s:n tahtia, vaikka lukema kasvaa (assets/sims/fy4/fy4-5/sim.js:144 ja :224 (Math.min(v, 12), Math.min(80, 14 + 12v)); toisto: 100 N, 0°, 20 kg: nuoli on täynnä 1,1 s:n jälkeen; noin 11 s:n kuluttua lukema 54,1 m/s (195 km/h)) | P2 | ajo pysähtyy esim. nopeuteen 12 m/s, tai mallilaatikkoon UUSI: "Nopeus kasvaa niin kauan kuin ajo jatkuu. Tilannekuvan nuoli ja jään liike eivät enää muutu suurilla nopeuksilla, mutta lukema $v$ on mallin arvo." | kuva näyttää tasaista liikettä, vaikka a = 5,0 m/s² | nykyinen testi vaatii, että v:tä ei rajoiteta; päätös opettajalle | Opettajan hyväksyntä tekstille |
| fy4-6 | Nopeusnuolen pituus ei kasva enää, kun v ≥ 2,1 m/s (raja 70 px), vaikka lukema kasvaa 3,23 m/s:iin · sama rivi (; toisto: 45°, muovi) | P2 | verrannollinen pituus, esim. 21 px per m/s |  | ei tarvita | Kuva opettajalle |
| fy4-6 | Selite ei mainitse sinistä nopeusnuolta, vaikka se piirretään; fy4-2…fy4-5:ssä ja fy4-7:ssä se on selitteessä (lang/fi.json:1592 (fi-easy, en vastaavat)) | P2 | NYT: "Punaiset nuolet ovat voimia ja katkoviivat komponentteja; kuvaajan rengas: laatikko liukuu. Nuolten mittakaava riippuu massasta." UUSI: "Punaiset nuolet ovat voimia, katkoviivat komponentteja ja sininen nuoli nopeus; kuvaajan rengas: laatikko liukuu. Voimanuolten mittakaava riippuu massasta." |  | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-6 | Tahtia "normaali" ei kerrota puolikkaaksi (content/fi/FY4/fy4-6/inquiry.json:112; toisto: tahti 0,5 (koodi; ajossa 0,52)) | P2 | NYT: "*Nopeus* hidastaa tai nopeuttaa liikettä muuttamatta lukemia." UUSI: "*Nopeus* muuttaa vain animaation tahtia: *nopea* on todellinen tahti, ja *normaali* on puolet hitaampi." |  | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-6 | Neljä esimerkkilukemaa esitetään varmana todisteena (content/fi/FY4/fy4-6/inquiry.json:279 (fi-easy sama)) | P2 | NYT: "Kaikki neljä suhdetta ovat lähellä toisiaan, joten kitka on todella verrannollinen tukivoimaan." UUSI: "Kaikki neljä suhdetta ovat lähellä toisiaan, joten kitka on tässä aineistossa likimain verrannollinen tukivoimaan." | suhteet 0,347–0,357 tukevat mallia, eivät todista sitä | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-6 | Lankun syykuvio jatkuu lankun pään yli (irrallinen ruskea viiva yläpäässä) (sim.js:136, situation(): x + 26, kun x < PL − 10 (238 + 26 = 264 > 250 px); toisto: kaikki kulmat, kuva 35°) | P2 | Math.min(PL, x + 26) |  | ei tarvita | Kuva opettajalle |
| fy4-7 | Laskentalaatikossa s on "kuljettu matka", mutta paluussa h = s sin α pätee vain, kun s on etäisyys rampin juuresta (content/fi/FY4/fy4-7/inquiry.json:117 (fi-easy :117, en :117 "distance travelled"); toisto: 4 m/s, 2 kg, loiva, kitka, paluussa t = 1,230 s: s = 1,280 m, h = 0,541 m = 1,280 · sin 25°; kuljettu matka on silloin 2 · 1,589 − 1,280 = 1,898 m, joka antaisi h = 0,802 m) | P2 | NYT: "missä $s$ on kuljettu matka rampin pintaa pitkin" UUSI: "missä $s$ on kärryn etäisyys rampin juuresta rampin pintaa pitkin" | fysiikan määritelmä on paluussa väärä | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-7 | Tahtia "normaali" ei kerrota puolikkaaksi (content/fi/FY4/fy4-7/inquiry.json:115) | P2 | NYT: "*Nopeus*-valinta muuttaa vain animaation tahtia." UUSI: "*Nopeus*-valinta muuttaa vain animaation tahtia: *nopea* on todellinen tahti, ja *normaali* on puolet hitaampi." |  | ei tarvita | Opettajan hyväksyntä tekstille |
| fy4-12 | Kokeen 3 sarake "kohtaamisia" lasketaan pisimmälle käydystä hetkestä, ei rivin hetkestä. (assets/sims/fy4/fy4-12/sim.js:88 (`m <= tmax`); toisto: tapaus 5, Kirjaa järjestyksessä 0, 7, 2, 6 s antaa kohtaamisia 0, 2, 2, 2. Oma lasku: kohtaamiset 1,55 ja 6,45 s, joten hetkeen 2 s ja 6 s mennessä niitä on 1. Tehtävän järjestyksessä (0, 2, 6, 7 s) sarake on oikein.) | P2 | vertaa hetkeen `tau`, kuvaajan rengas saa jäädä tmax:iin. | tehtävä pyytää katsomaan, miten määrä muuttuu ajan mukana, ja sama hetki antaa kaksi eri lukua. | t = 7 ja sitten t = 2 → meetings = 1. | Korjaus (111.6) |
| fy4-17 | Ohje ei vastaa lukemia: vapautuksessa G, Fnoste, ΣF, Vsyrj ja N näkyvät heti, ja ainoa "…" (F_p) jää myös asettumisen jälkeen. (content/fi/FY4/fy4-17/inquiry.json:136; toisto: teräs, vesi ennen käynnistystä ja kesken; teräs, elohopea asettumisen jälkeen "Fp = … N, kelluu".) | P2 | NYT: "Lukemat näkyvät kokonaan vasta asettumisen jälkeen." UUSI: "Lukemat muuttuvat liikkeen aikana, joten lue ne, kun kuutio on asettunut." Lisäksi F_p vapaalle kuutiolle pois tai 0,00. | oppilas voi odottaa F_p:n arvoa, joka ei tule. | vapaan ajon lopussa lukemissa ei ole "…". | Opettajan hyväksyntä tekstille |
| fy4-2 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy4-8 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy4-10 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy4-11 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy4-13 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |

## Yhteiset poikkeamat

**1. P1 Energialajien värit vaihtuvat simulaatiosta toiseen** (värivakiot koodista: `fy4-7/sim.js:12`, `fy4-8/sim.js:15, 208–209`, `fy4-10/sim.js:17`, `fy5-8/sim.js:18`, `fy5-9/sim.js:21`):

| Suure | fy4-7 | fy4-8 | fy4-10 | fy5-8 | fy5-9 |
|---|---|---|---|---|---|
| $E_\text{k}$ | oranssi | sininen (kuten nopeus) | vihreä | – | vihreä |
| $E_\text{p}$ | vihreä | vihreä | keltainen | vaalea oranssi (pinta-ala) | violetti (kuten liikemäärä) |
| $E_\text{mek}$ | harmaa | violetti | – | – | musta teksti |

Vihreä on siis luvuissa fy4-7 ja fy4-8 potentiaalienergia mutta luvuissa fy4-10 ja fy5-9 liike-energia. Nimiöt ovat aina näkyvissä, joten yksikään simulaatio ei ole yksinään virheellinen. Korjaus: yksi väri kullekin energialajille, myös lukujen teoriakuviin (`lessons/FY4/fy4-7/figures.py`, `lessons/FY5/fy5-9/figures.py` käyttävät samoja värejä kuin simulaationsa). Testi: värivakioiden vertailu. Jäljellä: opettajan päätös.

**2. P1 Tauon jälkeinen painike** on "Jatka" vain luvuissa fy4-11, fy4-14 ja fy4-17 (ja fy5-6); muissa se on taas "Käynnistä" (`lang/fi.json`, avain `jatka`). Korjaus: sama nimi kaikkiin. Testi: painikkeen teksti Käynnistä → Tauko ‑painallusten jälkeen.

**3. P2 "normaali" ei ole todellinen tahti, eikä sitä sanota**: 0,4 × todellinen (fy4-4, fy4-10, fy4-13), 0,5 × (fy4-6, fy4-7, fy4-17) ja 4 × (fy4-14); luvussa fy4-9 (0,25 ×) hidastus kerrotaan. Lukema $t$ on mallin aikaa ja oikein. Taulukossa on tekstit luvuille fy4-4, fy4-6 ja fy4-7; samaa muotoa voi käyttää muissa.

**4. Ei poikkeamia:** painikkeiden ja säädinten järjestys (Käynnistä, Alusta, säätimet, valikot), voimat punaisia, nopeus sininen, kiihtyvyys oranssi, vektoriviivat. fy4-1:n nopeusnuolet ovat kärryjen värisiä, ja se kerrotaan ohjeessa. fy4-2:n valikko on "Nopeus (toisto)", koska $v_0$ on siinä säädin.

**5. Todiste ja aineisto:** mallilaatikot nimeävät luvut mallin arvoiksi, ja esimerkkiaineistot on merkitty. Ainoa liian vahva lause on fy4-6:n aineistotehtävässä (taulukko).

## Ehdotus (vaihe 8)

Yksi ehdotus. `selain.md` ehdottaa avointa tehtävää lukuun fy4-6; tässä on sen koko teksti. Perustelu: valmiissa kokeissa muuttuja on valittu, ja kulman vaikutusta liukuvan laatikon kiihtyvyyteen sekä pintojen vaikutusta ei tutki kumpikaan koe.

**UUSI (fy4-6, vapaaehtoinen, kokeiden jälkeen): Suunnittele oma koe**

> Tutki, mistä liukuvan laatikon kiihtyvyys riippuu. Valitse itse yksi suure, jota muutat: kulma, massa tai pinnat. Päätä, mitkä arvot pidät samoina ja mitkä kolme arvoa kokeilet. Huolehdi siitä, että laatikko liukuu jokaisessa kokeessa. Kirjaa kiihtyvyydet taulukkoon. Mitä voit päätellä valitsemasi suureen vaikutuksesta, ja mitä et voi päätellä tämän kokeen perusteella?

**Mallivastaus (esimerkki: muutetaan kulmaa)**

> Muutan kulmaa ja pidän samoina massan ($2{,}0\,\text{kg}$) ja pinnat (puu puulla). Valitsen kulmat $30^\circ$, $35^\circ$ ja $40^\circ$, koska laatikko liukuu vasta, kun kulma on vähintään $27^\circ$.
>
> | $\alpha$ | $30^\circ$ | $35^\circ$ | $40^\circ$ |
> |---|---|---|---|
> | $a$ | $2{,}36\,\text{m/s}^2$ | $3{,}22\,\text{m/s}^2$ | $4{,}05\,\text{m/s}^2$ |
>
> Kiihtyvyys kasvaa, kun kulma kasvaa. Liikeyhtälö selittää tuloksen: $a = g(\sin\alpha - \mu\cos\alpha)$, ja kulman kasvaessa $\sin\alpha$ kasvaa ja $\cos\alpha$ pienenee.
>
> Jos muutan massaa kulmalla $40^\circ$, kiihtyvyys on $4{,}05\,\text{m/s}^2$ sekä massalla $2{,}0\,\text{kg}$ että massalla $4{,}0\,\text{kg}$. Jos muutan pintoja kulmalla $40^\circ$, kiihtyvyys on $4{,}80\,\text{m/s}^2$ (muovi puulla), $4{,}05\,\text{m/s}^2$ (puu puulla) ja $1{,}80\,\text{m/s}^2$ (kumi puulla): mitä suurempi liukukitkakerroin, sitä pienempi kiihtyvyys.
>
> Yhdestä kokeesta voi päätellä vain sen suureen vaikutuksen, jota muutin. Luvut ovat mallin arvoja. Ne eivät osoita, että oikea laatikko liukuisi täsmälleen näin, koska mallissa kitkakerroin on vakio eikä ilmanvastusta ole.

Kaikki luvut on ajettu simulaatiossa ja laskettu erikseen.

## Kysymykset opettajalle

1. **Energiavärit:** valitaanko yksi väri kullekin energialajille FY4:n ja FY5:n simulaatioihin ja teoriakuviin? Suositus: fy4-7:n värit (liike-energia oranssi, potentiaalienergia vihreä, mekaaninen energia harmaa).
2. **fy4-5:** pysäytetäänkö kelkan ajo esimerkiksi nopeuteen $12\,\text{m/s}$, vai lisätäänkö mallilaatikkoon lause? Nyt lukema kasvaa rajatta, mutta kuva ei muutu. Suositus: ajo pysähtyy (muuttaa nykyistä testiä).
3. **fy4-14:** pienennetäänkö kiihtyvyys- ja nopeusnuolen mittakaavaa, vai lisätäänkö niihin sama katkaisumerkki kuin voimanuoliin? Suositus: pienempi mittakaava.
4. **Avoin tehtävä fy4-6:** hyväksytäänkö teksti yllä?
5. **Tekstit NYT/UUSI** taulukossa: hyväksytäänkö ne sellaisinaan?

## Tarkistukset simulaatioittain

### fy4-1 Paikka, nopeus ja tasainen liike kuvaajina

- Malli: x = x₀ + vt; A: 0 m, +2 m/s; B: 0 m, +4 m/s; C: 20 m, +2 m/s; D: 30 m, −3 m/s; E: 4 s eteen (+2 m/s), 2 s paikallaan, 4 s takaisin. Tarkka lauseke, ei aika-askelvirhettä. Pätee 0–10 s.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| tapaus 1, t = 10 s | x_A 20, x_B 40 m | 20, 40 |
| tapaus 3, t = 6 s | x_A = 12, x_D = 30 − 18 = 12 m; s_D = 18 m | 12, 12, 18 |
| tapaus 3, t = 10 s | x_D = 0, s_D = 30 m | 0, 30 |
| tapaus 4, t = 8 s | x_E = 8 − 2·2 = 4 m; s = 12 m | 4, 12 |
| tapaus 4, t = 10 s | x_E = 0, s = 16 m | 0, 16 |

- Liike/aika-askel: 1,000 mallisekuntia/s (normaali), mitattu 3 s:n ajalta.
- Animaatio–kuvaaja–lukemat: samat (tapaus 3, t = 6 s ja tapaus 4, t = 8 s, kuvat katsottu). Nopeusnuoli 14 px per m/s, verrannollinen.
- Voimanuolet: ei ole. Nopeusnuolen väri on kärryn väri (oranssi/sininen), ei aina sininen; kerrotaan käyttöohjeessa (tiedoksi, ei vika).
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu) (ennusteet 1–3, kokeet 1–3, tapaus E), kaikki täsmäävät. Robottiaineiston sovitus: 1,494 ± 0,029 m/s, x₀ = 4,10 m (teksti 1,49 ± 0,03; 4,1).
- Todiste/aineisto: "Arvot ovat simulaation laskemia mallin arvoja, eivät mittauksia"; robottiaineisto nimetty esimerkkiaineistoksi. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (vakionopeus, heti täysi vauhti, ei kitkaa, kärryn kokoa ei huomioida).

### fy4-2 Kiihtyvyys ja tasaisesti kiihtyvä liike

- Malli: v = v₀ + at, x = v₀t + ½at², x₀ = 0, t = 0–6 s, v₀ = −6…6 m/s, a = −3…3 m/s². Tarkka lauseke.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| v₀ 0, a 2, t 3 | 9 m; 6 m/s | 9; 6 |
| v₀ 6, a −2, t 4 | 8 m; −2 m/s | 8; −2 |
| v₀ −6, a −3, t 6 | −90 m; −24 m/s | −90; −24 |
| v₀ 6, a 3, t 6 | 90 m; 24 m/s | 90; 24 |
| v₀ 1, a −0,5, t 6 | −3 m; −2 m/s | −3; −2 |

- Liike/aika-askel: tahti 1,000 mallisekuntia/s; poikkeama x = t²:sta ajon aikana 4·10⁻¹⁶ m; loppu 36 m, 12 m/s.
- Animaatio–kuvaaja–lukemat: samat. Tangentti t = 3 s: päät (1,8 s; 1,8 m) ja (4,2 s; 16,2 m) kuten kokeessa 3. Pinta-ala vaihtaa sävyä kohdassa v = 0. Nuolet mahtuvat kuvaan myös ääriarvoilla (koodi siirtää nuolta, ei lyhennä).
- Voimanuolet: ei ole; v sininen, a oranssi kärryn vierellä.
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu) (ennusteet, kokeet 1–3, johtopäätös), kaikki täsmäävät. Putoamisaineiston sovitus: A = 4,884, B = 0,126, C = 0,0013, a = 9,77 m/s² (teksti sama).
- Todiste/aineisto: kunnossa ("eivät mittauksia"; putoamisaineisto on merkitty esimerkkiaineistoksi).
- Pätevyysrajat mallilaatikossa: kerrotaan (vakiokiihtyvyys, ei kitkaa eikä ilmanvastusta, mukautuva asteikko).
- Muut huomiot: (Tiedoksi koordinaattorin vertailuun: valinnan nimi on "Nopeus (toisto)", muissa fy4-1…fy4-7 "Nopeus"; lang/fi.json.)

### fy4-3 Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki

- Malli: työntö 0,50 m tasaisella kiihtyvyydellä v₀²/(2·0,50 m), F = ma + F_μ; sitten hidastuvuus F_μ/m (m = 10 kg; 40, 20, 10, 0 N) pysähtymiseen tai 12 m:n radan päähän. Vaiheet lasketaan tarkasti.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| puu, v₀ 2 (oletus) | s = v₀²m/(2F_μ) = 1,00 m; t = 1,00 s | 1; 1 |
| matto, v₀ 1 | 0,125 m; 0,25 s | 0,125; 0,25 |
| jää, v₀ 3 | 4,5 m; 3,0 s | 4,5; 3,0 |
| kitkaton, v₀ 3 | 12 m; 4,0 s; 3 m/s | 12; 4,0; 3 |
| puu, v₀ 3, työntö | F = 10·9 + 20 = 110 N, ΣF_x = 90 N | 110; 90 |

- Liike/aika-askel: ei virhettä (vaiheet katkaistaan tarkasti); normaali = todellinen aika.
- Animaatio–kuvaaja–lukemat: neljä ristiriitaa, ks. havainnot. Voimanuolet yhdessä mittakaavassa (0,7 px/N).
- Voimanuolet: sääntöjen mukaiset (työnnön kärki koskettaa laatikon takasivua, kitka ja N alkavat laatikosta, G keskeltä).
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu); 1,125 m ei näy taulukossa eikä lukemassa, muut täsmäävät.
- Todiste/aineisto: mallin arvot nimetään; törmäysaineisto on esimerkkiaineisto. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (vakiokitka, ajatuskoe, ei ilmanvastusta).

### fy4-4 Newtonin toinen laki

- Malli: a = ±F/m, ei kitkaa; ajo 1,0 s tai 0,1 m ennen radan päätä; a_x on 0,05 s:n näytteisiin sovitetun suoran kulmakerroin.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 1 N, 1,0 kg, levosta oikealle | a 1,00; 1 s: x 0,700 m, v 1,00 | samat |
| 3 N, 0,50 kg, levosta vasemmalle | a −6,00; t 0,753 s: x 0,099, v −4,518 | samat |
| 2 N, 1,0 kg, liikkeessä, vasemmalle | a −2,00; 1 s: x 0,700, v −0,50 | samat |
| 2 N, 1,0 kg, liikkeessä, oikealle | a 2,00; t 0,7545 s: v 3,009 | samat |
| 0,5 N, 1,5 kg, levosta | a 0,333; v 0,333 | samat |

- Liike/aika-askel: tarkka lauseke. Tahti: hidas 0,200, normaali 0,400, nopea 1 mallisekunti/s.
- Animaatio–kuvaaja–lukemat: paikka, pisteet ja suora täsmäävät (2 N vasemmalle, t = 0,30 ja 1,00 s; 0,5 N, 1,5 kg). Pienten v- ja a-nuolten pituudessa vähimmäisraja, ks. havainto.
- Voimanuolet: kaikki alkavat kappaleesta, 11 px/N, sääntöjen mukaiset.
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu), kaikki täsmäävät (1,00; 2,00; 0,667; −2,00 m/s²). Mittausta ei voi kirjata ennen ajon loppua.
- Todiste/aineisto: "mallin arvoissa" käytössä. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (ei kitkaa, vakiovoima).

### fy4-5 Voimakuvio ja voimien yhteisvaikutus

- Malli: N = mg ∓ F sin α (veto/työntö), a = F cos α / m, ei kitkaa; F ≤ 150 N ja m ≥ 20 kg, joten N > 0 aina.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| veto 100 N, 30°, 20 kg | N 146,2; F_x 86,60; a 4,330 | samat |
| veto 150 N, 80°, 20 kg | N 48,48; F_x 26,05; a 1,302 | samat |
| työntö 150 N, 45°, 40 kg | N 498,47; a 2,652 | samat |
| työntö 100 N, 30°, 20 kg | N 246,2 | 246,2 |
| veto 0 N, 30 kg | N 294,3; a 0 | samat |

- Liike/aika-askel: v kasvaa 4,98 m/s sekunnissa (oma 5,00; mittaustarkkuus), normaali = todellinen aika.
- Animaatio–kuvaaja–lukemat: voimakuvio mittakaavassa (0,34 px/N); nopeusnuoli ja jään liike lakkaavat kasvamasta, ks. havainto.
- Voimanuolet: sääntöjen mukaiset (vedon nuoli alkaa kulmasta, työnnön kärki koskettaa kulmaa ulkoa). Rakenna itse -tarkistus: väärät suunnat hylätään; oikea ratkaisu on jo testissä.
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu) (196, 146, 110, 246 N; 5,00, 4,33, 2,50 m/s²; 50 N; 87 N; 4,886 N), kaikki täsmäävät.
- Todiste/aineisto: kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan, paitsi loputon kiihdytys (havainto).

### fy4-6 Paino, kitka ja kalteva taso

- Malli: levossa F_μ = mg sin α, jos tan α ≤ μ₀; muuten F_μ = μmg cos α ja a = g(sin α − μ cos α). Liuku 0,94 m, s = at²/2 tarkasti.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 10°, 2 kg, puu (oletus) | F_μ 3,407; N 19,322; a 0 | samat |
| 26° / 27°, 2 kg, puu | 8,601 N lepo / 5,244 N, a 1,831 | samat |
| 35°, 3 ja 4 kg, puu | a 3,216; loppu √(2·a·0,94) = 2,459 m/s | 3,216; 2,459 |
| 45°, 4 kg, muovi | a 5,549; 3,230 m/s | samat |
| 38° / 39°, 2 kg, kumi | lepo 12,079 N / a 1,599 | samat |

- Liike/aika-askel: ei virhettä. Tahti: hidas 0,25, normaali 0,5, nopea 1.
- Animaatio–kuvaaja–lukemat: kuvaajan piste, voimakuvio ja lukemat samat; nopeusnuoli karkaa kuvasta (havainto).
- Voimanuolet: sääntöjen mukaiset (kitka alkaa laatikon ylärinteen puoleisesta kulmasta).
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu) (3,4; 6,7; 8,6; 5,2; 17,6 N; 3,22 m/s²; rajat 26°/27°; tan 26,5° = 0,4986; aineisto 0,350), kaikki täsmäävät.
- Todiste/aineisto: yksi liian vahva sana aineiston ratkaisussa (havainto).
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy4-7 Liike-energia, potentiaalienergia ja mekaaninen energia

- Malli: ramppi 25° tai 50°, μ = 0 tai 0,10; ylös hidastuvuus g(sin α + μ cos α), alas g(sin α − μ cos α). Tarkka lauseke vaiheittain. E_mek säilyy ilman kitkaa.
- Oma lasku ja ajo (h = v₀²/(2g(1 + μ cot α)), v_paluu = √(2gh(1 − μ cot α))):

| tila | oma lasku | simState |
|---|---|---|
| 2 m/s, 1 kg, loiva, ei kitkaa (oletus) | 0,2039 m; 2,000; 2,000 J | samat |
| 4 m/s, 2 kg, jyrkkä, ei kitkaa | 0,8155 m; 4,000; 16,00 J | samat |
| 4 m/s, 2 kg, loiva, kitka | 0,6715 m; 3,217; 10,349 J | samat |
| 3 m/s, 1 kg, loiva, kitka | 0,3777 m; 2,4128; 2,911 J | samat |
| 3 m/s, 1 kg, jyrkkä, kitka | 0,4232 m; 2,758; 3,803 J | samat |

- Liike/aika-askel: ei virhettä. Tahti normaali 0,501 mallisekuntia/s (mitattu).
- Animaatio–kuvaaja–lukemat: pylväät, h_max-viiva, kärryn takapyörä ja lukemat samat (kitka, 4 m/s, 2 kg nousussa ja laskussa). Nopeusnuoli 19 px per m/s, verrannollinen. Suurin arvo 16 J mahtuu asteikolle.
- Voimanuolet: ei ole.
- Tekstit vs. lukemat: ennusteiden, kokeiden, ratkaisujen ja mallivastausten luvut toistettiin (lukumäärää ei laskettu) (0,051; 0,204; 0,459; 0,378 m; 2,41 m/s; 2,91 J; 0,50/2,0/4,5 J), kaikki täsmäävät.
- Todiste/aineisto: kunnossa ("mallin arvoja, eivät mittauksia").
- Pätevyysrajat mallilaatikossa: kerrotaan (pistemäinen, ei ilmanvastusta, μ).

### fy4-8 Mekaanisen energian säilyminen ja energiaperiaate

- Malli: massapiste radalla (kaari R = 21 m tai 45° suorat, pohja 6 m), a = −g·sin θ − F/m, RK4 2 ms (suora rata tarkasti). Ajo päättyy ensimmäiseen pysähdykseen.
- Oma lasku (energiayhtälö mg h1 − F s = mg h2, puolitushaku) ja ajo:

| tila | oma lasku (vpohja, h2, s, W) | simState |
|---|---|---|
| 10 m, 0 N, 400 kg, kaari | 14,007; 10,000; 48,818; 0 | 14,007; 10,000; 48,818; 0 |
| 10 m, 100 N | 13,564; 8,793; 47,369; −4736,9 | 13,564; 8,793; 47,369; −4736,9 |
| 10 m, 200 N | 13,107; 7,659; 45,939; −9187,9 | 13,107; 7,659; 45,939; −9187,9 |
| 5 m, 300 N, 400 kg | 8,450; 2,602; 31,361; −9408,4 | sama |
| 20 m, 300 N, 400 kg | 18,437; 15,036; 64,926; −19477,8 | sama |
| 20 m, 300 N, 800 kg, suora | 19,208; 17,731; 59,360 | sama |

- Liike/aika-askel: koko ajo seurattu (207 näytettä): |Emek − Emek0 − W| enintään 0,008 J / 39 240 J.
- Animaatio–kuvaaja–lukemat: kuva t = 2,52 s, 200 N: Ek 35,03 + Ep 0,02 = 35,05 kJ, W −4,19 kJ; palkit ja vaunun paikka täsmäävät. Puhelinkuva 20 m kunnossa.
- Voimanuolet: ei voimanuolia (vain v).
- Tekstit vs. lukemat: 14,0 m/s; 45,9 m; −9,19 kJ; 7,66 m; 39,2 → 30,1 kJ; −4,74 kJ; h2 = 10,0 m kaikki toistuivat; massa ei muuta nopeutta (400/800 kg ajettu).
- Todiste/aineisto: arvot sanotaan mallin arvoiksi.
- Pätevyysrajat mallilaatikossa: kyllä.
- Muut huomiot: Tiedossa 2026-12-23 (kuvien-fysiikka FY3-4.md:823), yhä koodissa: korkeusasteikon viivat 10, 15 ja 20 m puuttuvat, vain 5 m piirtyy (kuvassa nähty) · assets/sims/fy4/fy4-8/sim.js:145, lab() kutsuu noStroke().

### fy4-9 Liikemäärä ja impulssi

- Malli: kimpoaa F = −kc (RK4 0,1 ms); pysähtyy sinipulssi, Fmax = v√(km), Δt = (π/2)√(m/k). k = 1600/400/100 N/m.
- Oma lasku ja ajo:

| tila | oma lasku (Δt, Fmax, I) | simState |
|---|---|---|
| 1 kg, 2 m/s, kova, pysähtyy | 0,03927; 80,0; −2,00 | sama |
| 1 kg, 2 m/s, keskikova / pehmeä | 0,07854; 40,0 / 0,15708; 20,0 | sama |
| 1 kg, 2 m/s, keskikova, kimpoaa | 0,15708; 40,0; −4,00 | sama |
| 2 kg, 2 m/s, pehmeä, kimpoaa | 0,44429; 28,28; −8,00 | sama |
| 0,5 kg, 0,5 m/s, pehmeä, kimpoaa | 0,22214; 3,54; −0,50 | sama |
| 2 kg, 2 m/s, kova, kimpoaa | 0,11107; 113,14; −8,00 | sama |

- Liike/aika-askel: Δp = I kuuden numeron tarkkuudella; Ek palautuu (4,000000 J), kimmahdusnopeus −2,000. Hidastus kerrotaan ohjeessa.
- Animaatio–kuvaaja–lukemat: ks. havainto; muuten täsmää (t = 0,525 s: F = −15,05 N, sama piste kuvaajassa).
- Voimanuolet: puskurin voima alkaa kosketuskohdasta ja menee kärryn sisään (tiedossa).
- Tekstit vs. lukemat: 0,0393/0,0785/0,157 s, 80/40/20 N, −2,00/−4,00 N·s toistuivat.
- Todiste/aineisto: mallin arvoiksi sanottu.
- Pätevyysrajat mallilaatikossa: kyllä.
- Muut huomiot: Tiedossa 2026-12-23, yhä koodissa: F-nuoli kärryn sisään (FY3-4.md:837, sim.js:169) ja kaksi eri aikaa t (FY3-4.md:845).

### fy4-10 Liikemäärän säilyminen ja yksiulotteiset törmäykset

- Malli: jousikosketus K = 300 N/m (kimmoton C = 3,0 N·s/m, tarra kriittisesti vaimennettu), räjähdys 0,24 J; RK4 0,2 ms.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| tarra 0,4 + 0,2/0,4/0,6 kg, 0,6 m/s | u = 0,40/0,30/0,24; Ek 0,048/0,036/0,0288 | samat |
| kimmoisa 0,4 + 0,2 | 0,20; 0,80 | 0,200; 0,800 |
| kimmoisa 0,4 + 0,6 | −0,12; 0,48 | −0,120; 0,480 |
| räjähdys 0,4 + 0,2 | −0,6325; 1,2649 | −0,63245; 1,26491 |
| kimmoton 0,2 (1 m/s) + 0,6 (−1 m/s), suljettu vaimennetun värähtelyn ratkaisu | −1,3091; −0,2303 | −1,3097; −0,2301 |

- Liike/aika-askel: koko kimmoisa ajo: energian poikkeama enintään 1,4·10⁻⁷ J, liikemäärän 3·10⁻¹⁶.
- Animaatio–kuvaaja–lukemat: kesken törmäyksen Ek 0,037 + Ep 0,035 = 0,072 J; palkit, nuolet ja lukemat täsmäävät.
- Voimanuolet: F1 ja F2 alkavat kosketuspinnasta ja menevät kappaleen yli (tiedossa, kysytty opettajalta).
- Tekstit vs. lukemat: 0,30; 0,240; 0,072 → 0,036; 0,20/0,80; −0,12/0,48; 0,63/1,26 ja 0,253 toistuivat.
- Todiste/aineisto: mallin arvoiksi sanottu.
- Pätevyysrajat mallilaatikossa: kyllä.
- Muut huomiot: Aiempi "3,91e − 7" (2026-12-23) ei enää toistu: Kirjaa antaa 0,00.

### fy4-11 Liikenneturvallisuus: jarrutus, turvavyö ja turvatyyny

- Malli: vakionopeus reaktioajan, sitten vakiohidastuvuus 9/6/3/1,5 m/s²; tarkat kaavat.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 50 km/h, 1 s, kuiva | 13,889 + 10,717 = 24,606 m; 2,543 s | sama |
| 100 km/h, 1 s, kuiva | 27,778 + 42,867 = 70,645 m | sama |
| 60 km/h, este 25 m | törmäys 40,694 km/h | 40,694 |
| 80 km/h, jää | 22,222 + 164,609 = 186,831 m; 15,815 s | sama |
| 120 km/h, 2 s, jää | 437,037 m; 24,222 s | sama |
| 120 km/h, 2 s, este 50 m | 120 km/h (reaktioaikana) | 120,0 |

- Yhteensä 14 tilaa, kaikki täsmäävät.
- Liike/aika-askel: t = 11,856 s jäällä: v = 22,222 − 1,5·10,856 = 5,938; simState 5,938.
- Animaatio–kuvaaja–lukemat: auto, matkapalkit ja käyrä täsmäävät (kuva 80 km/h jää, puhelin 120 km/h).
- Voimanuolet: ei voimanuolia.
- Tekstit vs. lukemat: 13,9/27,8; 10,7/42,9; 24,6/70,6; 32,1; 41 km/h; 27,4 → 165 m; 75 kg·13,9 = 1042 ≈ 1040 kg·m/s, 10/100 kN: toistuivat.
- Todiste/aineisto: turvavyötaulukko on merkitty esimerkkiarvoiksi.
- Pätevyysrajat mallilaatikossa: kyllä.
- Muut huomiot: Tiedossa 2026-12-23 (FY3-4.md:890), yhä koodissa: nuolten vähimmäispituus tekee lumen ja jään a-nuolet yhtä pitkiksi.

### fy4-12 Kahden kappaleen liikkeiden vertailu

- Malli: x = x0 + v0 t + ½at², tarkat kaavat, viisi tapausta, 12 s.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 1, t = 10 s | 10 + 40 = 70 − 20 = 50 m | 50; 50; 1 kohtaaminen |
| 3, t = 3 s ja 8 s | etumatka 16 + 18 − 9 = 25 m; 64 = 64 m, 16 ja 6 m/s | samat |
| 5, t = 2 / 6 / 7 s | juuret 4 ± √6 = 1,55 ja 6,45 s; etumatka 1; 1; −1,5 | samat |
| 4, t = 10 s | 30; 70, ei kohtaa (t = −10 s) | 30; 70; 0 |

- Liike/aika-askel: hidas = 0,4996 × todellinen aika (0,5).
- Animaatio–kuvaaja–lukemat: tapaus 3, t = 12 s: autot, akseli ja käyrä 144/88 m; nuolten pituudet verrannolliset (vanha virhe korjattu).
- Voimanuolet: ei voimanuolia.
- Tekstit vs. lukemat: 50 m/10 s, 64 m/8 s, 16 ja 6 m/s, 25 m/3 s, 1,55/6,45 s, −10 s toistuivat.
- Todiste/aineisto: esimerkit merkitty keksityiksi.
- Pätevyysrajat mallilaatikossa: kyllä.

### fy4-13 Liikeyhtälö kytketyille kappaleille

- Malli: massaton lanka ja väkipyörä, ei kitkaa. Kärry: a = m2 g/(m1+m2), T = m1 a; kaksi riippuvaa: a = |m2−m1|g/(m1+m2), T = 2m1m2g/(m1+m2). Matka 0,60 m.
- Oma lasku ja ajo:

| tila | oma lasku (a, T, t, v) | simState |
|---|---|---|
| kärry 1,0/0,5 | 3,270; 3,270; 0,6058; 1,981 | sama |
| kärry 0,3/1,0 | 7,546; 2,264; 0,3988; 3,009 | sama |
| kaksi 0,3/0,5 | 2,4525; 3,679; 0,6995; 1,716 | sama |
| kaksi 1,5/0,3 | 6,540; 4,905; 0,4284; 2,801 | sama |
| kaksi 0,5/0,5 | 0; 4,905 | 0; 4,905 |

- Yhteensä 10 tilaa, kaikki täsmäävät.
- Liike/aika-askel: loppuaika ja -nopeus √(2s/a) ja √(2as) täsmäävät.
- Animaatio–kuvaaja–lukemat: molempien kappaleiden v ja a yhtä pitkät (vanha virhe korjattu); voimakuviot suhteessa lukemiin.
- Voimanuolet: G keskeltä, T ja N kappaleesta: sääntöjen mukaan.
- Tekstit vs. lukemat: 2,45/3,27/3,68 N; 1,635 N; 3,68, 2,94, 2,45 ja 0,736; aineisto 2·0,80/0,70² = 3,265 N toistuivat.
- Todiste/aineisto: aineisto merkitty esimerkiksi.
- Pätevyysrajat mallilaatikossa: kyllä.

### fy4-14 Ilmanvastus ja putoaminen ilmassa

- Malli: ma = mg − kv², k = 0,26/0,10, varjolla 30 kg/m (avautuu 20–23 s); 2 ms askel, 40 s.
- Oma lasku (RK4 0,1 ms) ja ajo:

| tila | oma lasku (v lopussa, suurin Fv, h) | simState |
|---|---|---|
| 60 kg, vatsa | 47,580; 588,6; 2257 | 47,580; 588,6; 2257 |
| 100 kg, vatsa | 61,425; 981,0; 1810 | 61,425; 981,0; 1809 |
| 80 kg, vatsa, varjo | 5,115; 3919; 2952 | 5,115; 3923; 2952 |
| 80 kg, pää edellä | 88,564; 784,4; 1011 | 88,564; 784,4; 1011 |
| 100 kg, pää edellä | 98,974; 979,6; 731 | 98,974; 979,6; 731 |

- Liike/aika-askel: askeleen virhe suurimmassa Fv:ssä 0,1 %, ei näy teksteissä.
- Animaatio–kuvaaja–lukemat: ks. havainto. Voimakuvio, käyrä ja lukemat täsmäävät.
- Voimanuolet: Fv alhaalta kärki pintaan, avatun varjon veto yläpinnasta (B 920); katkaisumerkki näkyy.
- Tekstit vs. lukemat: 47,6/61,4 m/s; 589/981 N; 3,9 kN ≈ 5·785 N; 5,1 m/s toistuivat.
- Todiste/aineisto: mallin arvoiksi sanottu.
- Pätevyysrajat mallilaatikossa: kyllä. (Pää edellä avaamisen suuri voima on jo opettajalla.)

### fy4-17 Noste

- Malli: Fnoste = ρ_neste·V_syrj·g, liikkeessä lisäksi vastus c·v (vaimennussuhde 0,7), askel 1 ms; kelluva asetetaan lopuksi tasapainoon.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| tanko, mänty, 15 cm | G 4,4145; Fn 9,81; Fp −5,3955 | samat |
| tanko, teräs, 15 cm | 76,518; 9,81; 66,708 | samat |
| tanko, alumiini 0/5/10/20 cm | Fn 0; 4,905; 9,81; 9,81 | samat |
| tanko, mänty, elohopea 2 dm³, 30 cm | Fn 265,46; Fp −256,63 | samat |
| vapaa, mänty / jää, vesi | 45,0 % / 91,7 % | 45,0 / 91,7 |
| vapaa, teräs, elohopea | 57,65 % | 57,65 |
| vapaa, alumiini, vesi | N = 26,487 − 9,81 = 16,677 | 16,677 |

- Liike/aika-askel: 13 vapautusta ajettu; lopputila ei riipu lähtösyvyydestä.
- Animaatio–kuvaaja–lukemat: ks. havainto 1.
- Voimanuolet: noste, N ja Fv kärki pintaan ulkoa; G keskeltä; tangon työntö ylhäältä: sääntöjen mukaan.
- Tekstit vs. lukemat: 9,81/4,41/76,5 N; 45,0 %; 91,7 %; 26,5; 9,00; 4,91 (5 cm); 57,6 % toistuivat.
- Todiste/aineisto: mallin arvoiksi sanottu.
- Pätevyysrajat mallilaatikossa: kyllä (mukana liikkuva vesi, vastus vain havainnollinen).

## Inventaario

Liukusäätimestä alue ja askel, valikosta vaihtoehtojen määrä. Testit: `tests/sims/<id>.json`:n väitteet.

| Simulaatio | Ohjaimet | Lukemat | Kuvaaja | Kokeet ja mitattavat | Vienti | Mallilaatikko | Testit |
|---|---|---|---|---|---|---|---|
| fy4-1 Paikka, nopeus ja tasainen liike kuvaajina | [Käynnistä] · [Alusta] · Tapaus (4) · Hetki t 0…10 (askel 0,5) · Nopeus (3) | (sanallinen) | x(t), kaksi autoa | exp-1: t → xA, x2; exp-2: t → xA, x2; exp-3: t → xA, x2 | Kopioi taulukko; CSV (ei kytketty) | on | 51 väitettä |
| fy4-2 Kiihtyvyys ja tasaisesti kiihtyvä liike | [Käynnistä] · [Alusta] · Alkunopeus v₀ -6…6 (askel 1) · Kiihtyvyys a -3…3 (askel 0,5) · Hetki t 0…6 (askel 0,5) · Nopeus (toisto) (3) | $t$, $x$, $v$, $a$ | x(t) ja v(t) | exp-1: t → x, v; exp-2: t → x, v; exp-3: t → x, v | Kopioi taulukko; CSV (ei kytketty) | on | 36 väitettä |
| fy4-3 Vuorovaikutus ja voima: Newtonin ensimmäinen ja kolmas laki | [Käynnistä] · [Alusta] · Pinta (4) · Lähtönopeus v₀ 1…3 (askel 0,5) · Nopeus (3) | $F$, $F_\mu$, $\Sigma F_x$, $G$, $N$, $v$, $s$, $t$ | v(t) + voimakuvio | exp-1: pinta → s, tl, vl | Kopioi taulukko; CSV (ei kytketty) | on | 19 väitettä |
| fy4-4 Newtonin toinen laki | [Käynnistä] · [Alusta] · Vetävä voima F 0…3 (askel 0,5) · Massa (3) · Alussa kärry on (2) · Naru vetää (2) · Nopeus (3) | $G$, $\Sigma F_x$, $m$, $t$, $x$, $v_x$, $a_x$ | vₓ(t) + voimakuvio | exp-1: F → sumFx, a; exp-2: m → m, a; exp-3: suunta → sumFx, a, v | Kopioi taulukko; CSV (ei kytketty) | on | 16 väitettä |
| fy4-5 Voimakuvio ja voimien yhteisvaikutus | [Käynnistä] · [Alusta] · Tilanne (2) · Voima F 0…150 (askel 10) · Kulma α 0…80 (askel 5) · Massa (3) · Nopeus (3) · Voimakuvio (2) · [Tarkista] · 6 valintaruutua | $G$, $N$, $F_x$, $\lvert F_y\rvert$, $\Sigma F_x$, $a$, $v$ | ei kuvaajaa; voimakuvio (valmis tai rakennettava) | exp-1: alpha → N, Fx, a; exp-2: alpha → N, a | Kopioi taulukko; CSV (ei kytketty) | on | 32 väitettä |
| fy4-6 Paino, kitka ja kalteva taso | [Käynnistä] · [Alusta] · Kulma α 0…45 (askel 1) · Massa (3) · Pinnat (3) · Nopeus (3) · 1 valintaruutua | $G$, $G_x$, $N$, $F_\mu$, $\mu_0 N$, $a$, $v$ | F_μ(α), pisteet jäävät + voimakuvio | exp-1: alpha → Gx, N, Fmu, a; exp-2: m → Gx, Fmu, a | Kopioi taulukko; CSV (ei kytketty) | on | 27 väitettä |
| fy4-7 Liike-energia, potentiaalienergia ja mekaaninen energia | [Käynnistä] · [Alusta] · Alkunopeus v₀ 1…4 (askel 0,5) · Massa (3) · Ramppi (2) · Kitka (2) · Nopeus (3) | $v$, $h$, $E_\text{k}$, $E_\text{p}$, $E_\text{mek}$, $h_\text{max}$, $v_\text{paluu}$ | energiapalkit | exp-1: v0 → hmax, Ek0; exp-2: rinne → hmax, vback; exp-3: kitka → hmax, vback, Emek; exp-4: m → hmax, Ek0 | Kopioi taulukko; CSV (ei kytketty) | on | 20 väitettä |
| fy4-8 Mekaanisen energian säilyminen ja energiaperiaate | [Käynnistä] · [Alusta] · Lähtökorkeus h₁ 5…20 (askel 2,5) · Vastusvoima F_vast 0…300 (askel 50) · Massa (3) · Rata (2) · Nopeus (3) | $v_\text{pohja}$, $h_2$, $h$, $v$, $s$, $E_\text{p}$, $E_\text{k}$, $E_\text{mek}$, $W$, $\Delta E_\text{mek}$ | energiapalkit | exp-1: m → vpohja, h2; exp-2: F → s, h2, dEm; exp-3: rata → vpohja, s | Kopioi taulukko; CSV (ei kytketty) | on | 22 väitettä |
| fy4-9 Liikemäärä ja impulssi | [Käynnistä] · [Alusta] · Alkunopeus v₀ 0,5…2 (askel 0,5) · Massa (3) · Puskuri (3) · Törmäys (2) · Nopeus (3) | $\Delta t$, $F_\text{max}$, $I$, $v_0$, $v$, $p_0$, $p$, $\Delta p$ | F(t), pinta-ala = impulssi | exp-1: puskuri → dt, Fmax, I; exp-2: tormays → v2, dp, I; exp-3: m → p1, I, Fmax | Kopioi taulukko; CSV (ei kytketty) | on | 25 väitettä |
| fy4-10 Liikemäärän säilyminen ja yksiulotteiset törmäykset | [Käynnistä] · [Alusta] · Tilanne (4) · Vaunun 1 massa (3) · Vaunun 2 massa (3) · Alkunopeus v₁ 0…1 (askel 0,1) · Alkunopeus v₂ -1…1 (askel 0,1) · Nopeus (3) | $p_\text{kok}$, $E_\text{k}$, $E_\text{p}$, $v_1'$, $v_2'$, $p_\text{kok}'$, $E_\text{k}'$, $t$, $v_1$, $v_2$, $E_\text{sis}$ | liikemäärä- ja energiapalkit | exp-1: m2 → u1, pJ, EkJ; exp-2: m2 → u1, u2, pJ, EkJ; exp-3: m2 → u1, u2, pJ | Kopioi taulukko; CSV (ei kytketty) | on | 24 väitettä |
| fy4-11 Liikenneturvallisuus: jarrutus, turvavyö ja turvatyyny | [Käynnistä] · [Alusta] · Ajonopeus (7) · Reaktioaika (4) · Keli (4) · Edessä (3) · Nopeus (3) | $v_0$, $a$, $t$, $v$, $s$, $d$, $s_\text{r}$, $s_\text{j}$, $s_\text{p}$, $t_\text{p}$ | v(t) | exp-1: v0 → sR, sJ, sP; exp-2: v0 → vImpact; exp-3: keli → a, sJ, sP | Kopioi taulukko; CSV (ei kytketty) | on | 22 väitettä |
| fy4-12 Kahden kappaleen liikkeiden vertailu | [Käynnistä] · [Alusta] · Tapaus (5) · Hetki t 0…12 (askel 0,5) · Nopeus (3) | $t$, $x_\text{A}$, $v_\text{A}$, $a_\text{A}$, $x_\text{B}$, $v_\text{B}$, $a_\text{B}$, $x_\text{B} - x_\text{A}$ | x(t), kaksi kulkijaa | exp-1: t → xA, xB, gap; exp-2: t → xA, xB, vA, gap; exp-3: t → xA, xB, gap, meetings | Kopioi taulukko; CSV (ei kytketty) | on | 105 väitettä |
| fy4-13 Liikeyhtälö kytketyille kappaleille | [Käynnistä] · [Alusta] · Tilanne (2) · Massa m₁ (4) · Massa m₂ (4) · Nopeus (3) | $G_1$, $G_2$, $T$, $a$, $v$, $t$ | ei kuvaajaa; kaksi voimakuviota | exp-1: m1 → T, a; exp-2: m1 → G1, T, a | Kopioi taulukko; CSV (ei kytketty) | on | 37 väitettä |
| fy4-14 Ilmanvastus ja putoaminen ilmassa | [Käynnistä] · [Alusta] · Massa varusteineen (3) · Asento (2) · Laskuvarjo (2) · Nopeus (3) | $G$, $F_\text{v}$, $\Sigma F$, $t$, $v$, $a$ | v(t) + voimakuvio | exp-1: m → G, vT, Fv; exp-2: varjo → vT, FvMax, G; exp-3: asento → vT, Fv | Kopioi taulukko; CSV (ei kytketty) | on | 17 väitettä |
| fy4-17 Noste | [Käynnistä] · [Alusta] · Kappaleen aine (5) · Neste (3) · Tilavuus (3) · Kappale (2) · Syvyys 0 cm0 0…30 (askel 1) · Nopeus (3) | $\rho_\text{kappale}$, $\rho_\text{neste}$, $V$, $G$, $F_\text{noste}$, $\Sigma F$, $V_\text{syrj}$, $N$, $F_\text{p}$ | ei kuvaajaa; voimakuvio | exp-1: aine → G, Fn, Fp; exp-2: aine → G, FnS, VsS, fracS; exp-3: syvyys → Vs, Fn; exp-4: neste → G, FnS, NS, fracS | Kopioi taulukko; CSV (ei kytketty) | on | 37 väitettä |
