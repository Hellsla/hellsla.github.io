# FY5:n simulaatiot (työjono 111.2)

Simulaatioita on 15 (luvuissa fy5-16 ja fy5-17 ei ole simulaatiota). Päätulos: mallien lukemat täsmäävät itse laskettuihin arvoihin. Ainoa P0-vika on fy5-4:ssä: liukuvan auton normaalikiihtyvyydeksi näytetään radan vaatima arvo.

Yksittäisiä havaintoja: P0 1, P1 8, P2 12. Usean simulaation yhteiset poikkeamat ovat omassa osassaan eivätkä sisälly lukuihin.

**Miten luettiin.** Koodi ja tekstit haarojen `claude/korjauslista-fy4`, `claude/korjauslista-fy5` ja `claude/korjauslista-selain` yhdistetystä tilasta. Simulaatiot jaettiin neljälle lukijalle (agentti), jotka laskivat ja ajoivat jokaisesta vähintään kolme tilaa. Kirjaaja ajoi uudelleen tai tarkisti koodista P0-viat ja P1-viat sekä suurimman osan P2-vioista; pelkät tekstihuomiot on tarkistettu lukemalla. Korjausehdotuksia ei ole kokeiltu. Puhelinleveyden kuvia katsottiin vain osasta. `selain.md`:n havaintoja ei toisteta.

Kaikissa malleissa g = 9,81 m/s². Rivinumerot ovat yhdistetystä tilasta; polut alkavat kansiosta `fysiikkalabra/`. "NYT/UUSI" on ehdotus, jonka opettaja hyväksyy.

## Havainnot

| Simulaatio | Havaittu ongelma (tiedosto:rivi; toisto) | Luokka | Korjaus | Perustelu | Testi | Jäljellä |
|---|---|---|---|---|---|---|
| fy5-4 | Kun pito pettää, lukema ja taulukko antavat autolle väärän normaalikiihtyvyyden (assets/sims/fy5/fy5-4/sim.js:86 (`an: M.an`), 73 ja 162; lang/fi.json fy5-4 "lukemat"; content/fi/FY5/fy5-4/inquiry.json:172 (mittaus `an`); toisto: 30 m/s, 50 m, 1500 kg, kuiva: lukema a_n = 18,00 m/s² ja "tien kitka 11,77 kN, auto liukuu". Oma lasku: 11 772 N / 1500 kg = 7,85 m/s², jonka myös simState.a ja oranssi nuoli antavat. Nuoli a_n on yhtä pitkä nopeuksilla 25 ja 30 m/s, mutta lukemat ovat 12,50 ja 18,00. Kokeen 1 rivit 20, 25 ja 30 m/s: 8,00; 12,5; 18,0, todellinen 7,85) | P0 | nimeä suure radan vaatimaksi. Lukema NYT: "$a_\text{n} = …$" UUSI: "radalla tarvittava kiihtyvyys $\tfrac{v^2}{r} = …$"; taulukon sarake NYT: "$a_\text{n}$ (m/s²)" UUSI: "radalla tarvittava $a_\text{n}$ (m/s²)"; calc-kohtaan (rivi 134) UUSI: "Liukuvan auton kiihtyvyys on $\tfrac{F_\mu}{m} = \mu_0 g$." | lukemat rikkovat muuten yhtälöä F = ma samassa ruudussa | pito = 0 → a = Fmu/m ja lukeman sanamuoto | Opettajan hyväksyntä tekstille |
| fy5-1 | Suurenna simulaatio -painike peittää kuvaajan otsikon "Yritykset" loppua (assets/sims/fy5/fy5-1/sim.js:216; toisto: kangas 600 px leveä; painike x 572–612, y −25–14,6; otsikon laatikko x 537–590, y 9,8–22,8 (osuvat päällekkäin, näkyy kuvassa). Muissa fy5-2…7 ei osumaa oletustilassa) | P1 | leveässä näkymässä otsikon oikea reuna 590 → 560 | otsikko on osittain peitossa | labels-laatikot eivät leikkaa painikkeen laatikkoa | Korjaus (111.6) |
| fy5-2 | Ohje lupaa punaisen pallon, jota ei koskaan näy (content/fi/FY5/fy5-2/inquiry.json:116 (howto); assets/sims/fy5/fy5-2/sim.js:133–136; toisto: 40 kg, x2 3,0, xk 3,6 m: x_pp 3,07 m on tukien ulkopuolella, mutta katkoviiva ja pallo katoavat, koska ne piirretään vain ehdolla `!M.tip`; missään tasapainotilassa x_pp ei ole tukien ulkopuolella) | P1 | joko koodi: piirrä viiva ja punainen pallo myös kaatuneessa tilassa, tai teksti. NYT: "sen alapään pallo on vihreä, kun painopiste on tukien välissä, ja punainen, kun ei ole." UUSI: "sen alapäässä on vihreä pallo. Kun painopiste ei ole tukien välissä, lankku kaatuu eikä viivaa piirretä." | opiskelija etsii merkkiä, jota ei ole | kaatuneessa tilassa labels sisältää x_pp-nimiön (jos korjataan koodi) | Opettajan hyväksyntä tekstille |
| fy5-3 | Kiekon nopeusnuoli ei ole mittakaavassa säteellä 0,5 m, vaikka Koe 2 käskee vertailla nuolen pituutta (assets/sims/fy5/fy5-3/sim.js:162 (`Math.max(14 * sk, sp * A)`), content/fi/FY5/fy5-3/inquiry.json:160; toisto: T 4 s; A = 11,04 px/(m/s). r 0,5: v 0,785, oikea pituus 8,7 px, piirretty 14 px; r 1,0: v 1,57, piirretty 17,3 px. Suhde kuvassa 1,24, lukemissa 2,0. Haaleat aiemmat nuolet piirretään ilman alarajaa, joten samassa kuvassa on kaksi eri pituutta samalle nopeudelle huom.: ohje pyytää säteet 1,0 ja 2,0 (ja 3,0) m, joilla nuolet ovat oikein; 0,5 m on säätimen sallittu arvo, jota ei mainita) | P1 | alaraja pois tai pienemmäksi (nuolenkärki pienenee jo itsestään, `L * 0.6`) | kokeen johtopäätös on juuri suhde 2 | piirretty pituus / v vakio säteillä 0,5 ja 1,0 (pituus simStateen) | Kuva opettajalle |
| fy5-6 | F/m näytetään Kuun etäisyydellä yhdellä merkitsevällä numerolla (assets/sims/fy5/fy5-6/sim.js:113 (`st.g < 1 ? 3 : 2`); toisto: 378 029 km, 1000 kg, r 386 918 km: F = 2,66 N mutta F/m = 0,003 m/s²; oma lasku 2,66/1000 = 0,00266 m/s² (lukema 13 % liian suuri)) | P1 | arvolla < 0,01 viisi desimaalia (0,00266) | kaksi vierekkäistä lukemaa eivät sovi yhteen, ja opiskelija ei saa a = F/m oikein | h 378029 → lukemassa 0,00270 lähtöhetkellä | Korjaus (111.6) |
| fy5-7 | Lukemarivi vertaa mittausta ja mallia eri hetkillä, joten täydellinenkin malli näyttää poikkeavan (assets/sims/fy5/fy5-7/sim.js:67–68 ja 74; selitys content/fi/FY5/fy5-7/inquiry.json:114 kertoo vain mittauspisteen valinnan; toisto: aineisto 1, A 6,0, T 1,60, tauko hetkellä 1,718 s: lukema "t = 1,7 s: simuloitu mittaus x = 2,1 cm, malli x = 2,7 cm". Oma lasku: malli hetkellä 1,7 s on 6,0·sin(2π·1,7/1,6) = 2,30 cm, joten ero on 0,2 cm eikä 0,6 cm. Toiston aikana suurin ero oli 1,34 cm, vaikka pisteiden virhe on enintään 0,25 cm) | P1 | laske lukemarivin mallin arvo samalla hetkellä kuin mittauspiste (`model(P, iNear / 10)`) ja näytä t = iNear/10; kolmio ja kuvaaja ennallaan | näytetty mallin arvo ei vastaa näytettyä hetkeä | parhaalla sovituksella ∣mittaus − malli∣ ≤ 0,25 cm lukemarivillä koko toiston ajan | Korjaus (111.6) |
| fy5-9 | Heilurin nuolet eivät ole samassa mittakaavassa, vaikka ohje väittää niin: koodi katkaisee ne 90 px:iin (assets/sims/fy5/fy5-9/sim.js:231–232; content/fi/FY5/fy5-9/inquiry.json:103 (myös en, fi-easy); toisto l = 1,50 m, irrotushetki: 40° → 82,3 px (oikein), 50° → 90,0 px (mittakaavassa 98,1), 60° → 90,0 px (110,9). Alimmassa kohdassa 60°: v = 3,84 m/s → pitäisi 153 px, piirretään 90; a = g → pitäisi 128 px, piirretään 90. Katkaisu alkaa, kun v > 2,25 m/s tai a > 6,9 m/s². Juuri Koe 5 (40° ja 60°) osuu tähän) | P1 | mittakaava, jossa suurin arvo mahtuu: `sa = 90 * U / g, sv = 23 * U` (suurin a = g → 90 px, suurin v 3,84 m/s → 88 px) ja `cap` pois; 10°: a 16 px, v 13 px, näkyvät yhä. Vaihtoehto pelkkänä tekstinä: NYT "…samassa mittakaavassa kaikilla asetuksilla, joten pienessä heilahduksessa ne ovat lyhyitä." UUSI "…samassa mittakaavassa kaikilla asetuksilla, joten pienessä heilahduksessa ne ovat lyhyitä. Hyvin suuressa heilahduksessa pisimmät nuolet on lyhennetty, jotta ne mahtuvat kuvaan." | opiskelija vertaa nuolia ja näkee saman pituuden eri kiihtyvyyksille | nuolen pituuden ja arvon suhde sama 20°:lla ja 60°:lla | Opettajan hyväksyntä tekstille |
| fy5-9 | Jousen voimanuoli F leijuu kappaleen yläpuolella eikä kosketa sitä (assets/sims/fy5/fy5-9/sim.js:185 (`top - 14 * U`); toisto: oletustila, Käynnistä: nuoli on 14 px yläreunan yläpuolella ja alkaa kappaleen keskikohdan yläpuolelta · vastoin sääntöä B 815/B 820; samassa asiassa fy5-8 on oikein) | P1 | F kappaleen korkeudelle vasempaan pintaan kuten fy5-8:ssa: x > 0 alkaa vasemmasta pinnasta vasemmalle, x < 0 kärki koskettaa vasenta pintaa ulkopuolelta; a ja v jäävät yläpuolelle. HUOM: vasemmalla on tilaa vain noin 30 px, kun x = −0,20 m, joten työntönuolta on lyhennettävä tai seinää siirrettävä. Uusi kuva opettajalle (B 835 lupasi fy5-9:n erikseen) |  | nuolen pää kappaleen reunassa, ∣x∣ = A | Kuva opettajalle |
| fy5-9 | Jaksojen määrä n jää osittain Suurenna simulaatio -napin alle (assets/sims/fy5/fy5-9/sim.js:273; toisto 1280 px: nimiö x 1149–1181, y 129–142 px; nappi x 1165–1205, y 94–134 px; luvun "12" yläosa peittyy) | P1 | nimiön oikea reuna `G.x + G.w - 40` leveässä asettelussa | n on ohjeessa nimetty lukema | nimiön ja `.sim-expand`-napin laatikot eivät leikkaa 1280 px:ssä | Korjaus (111.6) |
| fy5-1 | Mallin sääntö esitetään havaintona: "Mutteri siis todella vaatii tietyn momentin." (content/fi/FY5/fy5-1/inquiry.json:180 (exp-1, ratkaisun Järkevyys); toisto: raja 30 Nm on kirjoitettu malliin (NEED), joten vakiotulo ei todista oikeasta mutterista) | P2 | NYT: "Mutteri siis todella vaatii tietyn momentin." UUSI: "Mallin mutteri vaatii siis tietyn momentin, ei tiettyä voimaa." | simulaatio ei ole näyttö oikeasta mutterista | luku | Opettajan hyväksyntä tekstille |
| fy5-2 | Näytettyjen momenttien summa ei aina ole nolla, vaikka teksti sanoo niin (content/fi/FY5/fy5-2/inquiry.json:118; sim.js:216; toisto: kokeen 2 tila xk 3,2 m: +1354 − 294 − 1059 = +1 Nm (tarkat 1353,78; −294,30; −1059,48, summa 0). Pyöristys tekee eron 8562 tilassa 46 930:stä (18 %); yksi desimaali ei poista eroa) | P2 | NYT: "ja niiden summa on nolla." UUSI: "ja niiden summa on nolla. Kokonaisiksi pyöristettyjen lukemien summa voi poiketa nollasta $1\,\text{Nm}$:n." | tarkka laskija luulee tasapainoehdon pettävän | luku | Opettajan hyväksyntä tekstille |
| fy5-3 | ∣Δv∣ putoaa nollaan heti katkeamisessa, vaikka lukeman mukaan väli on T/12 (sim.js:77 (`Math.max(t - dtStep, rel.t)`), inquiry.json:115 (calc); toisto: r 2, T 4: viimeinen ruutu radalla 1,63 m/s, ensimmäinen katkeamisen jälkeen 0,00 m/s, "ajassa Δt = T/12". T/12 = 0,33 s aiempi nopeus oli kuitenkin vielä radalla, joten määritelmän mukainen arvo pienenee 1,63:sta nollaan vasta 0,33 sekunnissa) | P2 | tekstiin, calc-kohdan loppuun. UUSI: "Katkeamisen jälkeen $\overline{v}_1$ on aikaisintaan katkeamishetken nopeus, joten muutos on heti nolla." | lukema ei muuten vastaa omaa selitystään | ei tarvita | Opettajan hyväksyntä tekstille |
| fy5-4 | Nopeudella 20 m/s auto ei aja ulkoreunan yli, vaikka teksti antaa ymmärtää niin (inquiry.json:134 ("muuten $F_\mu = \mu_0 mg$, ja auto liukuu radalta") ja 279 (johtopäätöksen malli: 20 m/s ylittää rajan, "ajautuu radan ulkoreunan yli"); toisto: 20 m/s, 50 m, kuiva, 14 s: suurin etäisyys 51,95 m, asfaltin reuna 57,31 m, auto kiertää loputtomiin. Oma lasku 2·400/7,848 − 50 = 51,94 m; reuna ylittyy vasta nopeudesta 21 m/s · calc NYT: "ja auto liukuu radalta." UUSI: "ja auto kaartaa loivemmin kuin rata. Juuri rajan yläpuolella, esimerkiksi nopeudella $20\,\text{m/s}$, ero on niin pieni, että auto pysyy vielä asfaltilla.") | P2 |  | opiskelija kokeilee juuri 20 m/s | 20 m/s: dmax < reuna | Korjaus (111.6) |
| fy5-4 | "Kitka osoittaa yhä kohti keskipistettä" ei pidä liukuvalla autolla (inquiry.json:87 (pred-2, oikean vaihtoehdon palaute); toisto: kitka on kohtisuorassa nopeutta vastaan; ulkoreunalla suunta poikkeaa radan keskipisteen suunnasta 17° (25 m/s) ja 21° (30 m/s), näkyy kuvassa oranssista nuolesta) | P2 | NYT: "Kitka osoittaa yhä kohti keskipistettä mutta ei riitä kääntämään autoa radan tahtiin." UUSI: "Kitka on yhä kohtisuorassa nopeutta vastaan, kaarteen sisäpuolelle päin, mutta ei riitä kääntämään autoa radan tahtiin." | mallilaatikko sanoo jo "kohtisuoraan auton nopeutta vastaan" | luku | Opettajan hyväksyntä tekstille |
| fy5-6 | Koe 2: kirjattu F riippuu hetkestä, tekstissä yksi arvo (content/fi/FY5/fy5-6/inquiry.json:315 (johtopäätöksen malli, "$8{,}69\,\text{N}$, $8{,}69\,\text{kN}$, $3{,}65\,\text{MN}$"); toisto: ohjeen mukaan kierroksen jälkeen kirjattuna sain 8,70 N; 8697 N; 3 652 877 N. Oma lasku: r vaihtelee 6767,4–6771 km, joten F/m on 8,691–8,700) | P2 | NYT: "($8{,}69\,\text{N}$, $8{,}69\,\text{kN}$, $3{,}65\,\text{MN}$)" UUSI: "(noin $8{,}7\,\text{N}$, $8{,}7\,\text{kN}$ ja $3{,}65\,\text{MN}$)" | oikein tehty koe antaa eri kolmannen numeron | luku | Opettajan hyväksyntä tekstille |
| fy5-6 | Kuun etäisyydellä Maa on noin kolme kertaa liian suuri mittajanaan verrattuna, eikä sitä kerrota (sim.js:146 (`Math.max(7, RE * sc)`), inquiry.json:154 (model); toisto: 378 029 km: mittakaava 170 px / 480 500 km, Maan säde mittakaavassa 2,25 px, piirretty 7 px) | P2 | UUSI (model-kohdan loppuun ennen lausetta "Kaikki lukemat…"): "Kuun etäisyydellä Maa on piirretty selvyyden vuoksi suuremmaksi kuin mittakaavassa." | kuvassa on mittajana | ei tarvita | Opettajan hyväksyntä tekstille |
| fy5-8 | Kokeen 3 ratkaisu vetoaa kuvaajaan, jota kokeessa ei synny (content/fi/FY5/fy5-8/inquiry.json:277 (samat kohdat en, fi-easy); toisto: Koe 3 → Alkutila, A, B, C: x on lukittu 0,10 m:iin ja kuvaaja näyttää vain valitun jousen pisteet; jousella C `pisteet` = 1, joten "jyrkintä suoraa" ei näy) | P2 | NYT "Jousen C pisteet asettuvat kuvaajassa jyrkimmälle suoralle." UUSI "Jousen C piste on kuvaajassa korkeimmalla, joten origosta siihen piirretty suora on jyrkin." | opiskelija ei voi tarkistaa nykyistä väitettä kokeessaan | Koe 3, `simState.pisteet` jousella C = 1 | Opettajan hyväksyntä tekstille |
| fy5-10 | Etenemisnopeuden nuolen tunnus on ilman vektoriviivaa (assets/sims/fy5/fy5-10/sim.js:159; toisto: oletustila, kuvassa "v") | P2 | NYT `'$v$'` UUSI `'$\\overline{v}$'` | opettajan valtuudella hyväksytty B 790 muutti saman merkinnän luvun kuviin, ja simulaatiot fy5-9, fy5-11 ja fy5-14 käyttävät viivaa | `simState.labels` sisältää `\overline{v}` | Opettajan hyväksyntä tekstille |
| fy5-11 | Pidempi aalto liikkuu kuvassa nopeammin, vaikka vesi on sama ja teksti sanoo nopeuden pysyvän (assets/sims/fy5/fy5-11/sim.js:15, 92 (`PERIOD` vakio); content/fi/FY5/fy5-11/inquiry.json:134 (myös en, fi-easy); toisto: rako, harjojen ohitusväli mitattu kuvasta 1,20 s sekä λ = 1,0 että 3,0 cm:llä → harjan vauhti 0,83 ja 2,5 cm/s, kolminkertainen) | P2 | koodiin: `phase + dt / (PERIOD * S.lam / 2)`, jolloin vauhti on aina 1,67 cm/s ja jakso kasvaa aallonpituuden mukana. Tai teksti: NYT "Animaation tahti on hidastettu, ja luvut ovat mallin laskemia arvoja." UUSI "Animaation tahti on hidastettu, ja harjoja kulkee kuvassa yhtä tiheään kaikilla aallonpituuksilla, joten kuvan vauhdista ei voi päätellä aallon nopeutta. Luvut ovat mallin laskemia arvoja." | Kokeessa 4 muutetaan vain aallonpituutta, ja edellisessä luvussa opetettiin, että väliaine määrää nopeuden | vaiheen kasvu sekunnissa · λ on vakio | Opettajan hyväksyntä tekstille |
| fy5-11 | θ:n desimaali on harvan lähdejaon virhettä, kun b/λ ≤ 1 (sim.js:26, 32; toisto b/λ = 1: 37,4° (tarkka 37,1°); 0,75: 54,4° (tarkka 53,6°)) | P2 | laske vain `thetaHalf` tiheämmällä jaolla (esim. λ/64); tekstien luvut 8,7; 17,6; noin 24 ja 90 eivät muutu | lukema näytetään kymmenesosan tarkkuudella | b = λ → 37,1 ± 0,1 | Korjaus (111.6) |
| fy5-12 | Mittausviiva y = L vaihtuu valkoisesta mustaksi, kun Näytä solmuviivat valitaan (assets/sims/fy5/fy5-12/sim.js:142–145; toisto: viivan pikselit pois/päällä 255 → 0; koodi pyytää kummassakin `p.stroke(255)`) | P2 | syy (päätelty): `c.save()`/`c.restore()` palauttaa kankaan värin, mutta p5 pitää valkoista yhä voimassa eikä aseta sitä uudelleen · solmuviivojen lohkoon p5:n `p.push()`/`p.pop()` canvas-kontekstin `save`/`restore`:n sijaan | sama viiva näyttää kahdelta eri viivalta; tumma viiva hukkuu tummaan aallonpohjaan | pikselin väri viivalla sama valinnan kummassakin tilassa | Kuva opettajalle |
| fy5-5 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy5-13 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy5-14 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |
| fy5-15 | Ei löydetty vikaa; tarkistus ja laskut alla | – | – | – | – | – |

## Yhteiset poikkeamat

**1. P1 Jatkuva animaatio ilman taukopainiketta: fy5-13, fy5-14 ja fy5-15.** Toisto: viisi kuvaa 1,5 s:n välein ilman toimenpiteitä, kaikki erilaisia; simulaatiossa ei ole Käynnistä/Tauko-painiketta (fy5-12:ssa on Tauko). Sivuston sääntö: animaation voi pysäyttää (`CLAUDE.md`, "pausable"); myös WCAG 2.2.2 edellyttää sitä yli 5 s kestävältä liikkeeltä, joka alkaa itsestään. Korjaus: sama Tauko-painike kuin fy5-12:ssa. Testi: Tauon jälkeen kaksi peräkkäistä kuvaa on samanlaisia.

**2. P2 Alusta-painike puuttuu** simulaatioista fy5-7 ja fy5-11, joissa on Käynnistä. Kesken pysäytettyä ajoa ei voi aloittaa alusta muuten kuin ajamalla sen loppuun tai vaihtamalla aineistoa tai tilannetta (`fy5-7/sim.js:32, 40–42`; `fy5-11/sim.js:52, 60–62`). Korjaus: Alusta-painike. Testi: Alusta → t = 0.

**3. P1 Energialajien värit vaihtuvat simulaatiosta toiseen**, myös FY4:n ja FY5:n välillä:

| Suure | fy4-7 | fy4-8 | fy4-10 | fy5-8 | fy5-9 |
|---|---|---|---|---|---|
| $E_\text{k}$ | oranssi | sininen (kuten nopeus) | vihreä | – | vihreä |
| $E_\text{p}$ | vihreä | vihreä | keltainen | vaalea oranssi (pinta-ala) | violetti (kuten liikemäärä) |
| $E_\text{mek}$ | harmaa | violetti | – | – | musta teksti |

Jäljellä: opettajan päätös (sama kuin `FY4.md`).

**4. P1 Tauon jälkeinen painike** on "Jatka" vain fy5-6:ssa, muissa "Käynnistä".

**5. Ei poikkeamia:** voimat punaisia, nopeus sininen, kiihtyvyys oranssi. fy5-2:n tukivoimat piirretään alapuolelta kärki lankussa, kuten opettajan hyväksymässä teoriakuvassa. Valikkojen ja säädinten järjestys vaihtelee (Nopeus on välillä ennen liukusäätimiä: fy5-7, fy5-9, fy5-11, fy5-12); tästä ei ehdoteta muutosta.

**6. Todiste ja aineisto:** fy5-7:n aineisto nimetään kaikkialla simuloiduksi mittaukseksi. Ainoa lause, joka esittää mallin säännön näyttönä, on fy5-1:ssä (taulukko).

## Ehdotus (vaihe 8)

Yksi ehdotus. `selain.md` ehdottaa avointa tehtävää lukuun fy5-9; tässä on sen koko teksti. Perustelu: kokeissa 1–5 tutkitaan amplitudi, massa, langan pituus ja lähtökulma, mutta jousivakion vaikutusta ei tutki mikään koe, vaikka säädin on.

**UUSI (fy5-9, vapaaehtoinen, kokeiden jälkeen): Suunnittele oma koe**

> Tutki, mistä jousivärähtelijän jaksonaika riippuu. Valitse itse yksi suure, jota muutat, ja kirjoita ensin ennusteesi. Päätä, mitkä suureet pidät samoina ja mitkä kolme arvoa kokeilet. Kirjaa jaksonajat taulukkoon. Vastaako tulos ennustettasi, ja miten tarkistaisit tuloksen oikealla jousella?

**Mallivastaus (esimerkki: muutetaan jousivakiota)**

> Ennustan, että jäykempi jousi vetää kappaletta voimakkaammin, joten jaksonaika lyhenee. Pidän samoina massan ($0{,}50\,\text{kg}$) ja amplitudin ($0{,}10\,\text{m}$).
>
> | $k$ | $20\,\text{N/m}$ | $40\,\text{N/m}$ | $80\,\text{N/m}$ |
> |---|---|---|---|
> | $T$ | $0{,}993\,\text{s}$ | $0{,}702\,\text{s}$ | $0{,}497\,\text{s}$ |
>
> Jaksonaika lyhenee, kun jousivakio kasvaa. Se ei kuitenkaan ole kääntäen verrannollinen jousivakioon: kun $k$ nelinkertaistuu, $T$ puolittuu ($0{,}993\,\text{s} : 0{,}497\,\text{s} \approx 2{,}0$). Tulos sopii kaavaan $T = 2\pi\sqrt{\tfrac{m}{k}}$.
>
> Luvut ovat mallin arvoja, eivät mittauksia. Oikealla jousella mittaisin kymmenen jakson ajan ja jakaisin sen kymmenellä, jotta käynnistyksen ja pysäytyksen virhe jakautuu kymmenelle jaksolle. Toistaisin mittauksen kolmella jousella, joiden jousivakiot olen määrittänyt punnuksilla. Kitka ja jousen oma massa voivat muuttaa tulosta, koska malli ei ota niitä huomioon.

Kaikki luvut on ajettu simulaatiossa ja laskettu erikseen.

## Kysymykset opettajalle

1. **fy5-4 (P0):** hyväksytäänkö lukeman ja taulukon uusi nimi "radalla tarvittava kiihtyvyys"? Vaihtoehto on näyttää auton todellinen kiihtyvyys, mutta silloin kokeen 1 vertailu rajaan katoaa.
2. **Energiavärit:** sama kysymys kuin `FY4.md`:ssä (kohta 1).
3. **fy5-9, voimanuoli F:** siirretäänkö se kappaleen pintaan (B 815, B 820)? Uusi kuva tarvitsee hyväksynnän, ja työntönuolelle on vähän tilaa, kun $x = -0{,}20\,\text{m}$.
4. **fy5-11:** muutetaanko animaatiota niin, että aallon vauhti pysyy samana kaikilla aallonpituuksilla, vai lisätäänkö mallilaatikkoon lause? Suositus: animaatio.
5. **Avoin tehtävä fy5-9:** hyväksytäänkö teksti yllä?
6. **Tekstit NYT/UUSI** taulukossa: hyväksytäänkö ne sellaisinaan?

## Tarkistukset simulaatioittain

### fy5-1 Momentti: voiman kiertävä vaikutus

- Malli: r = d·sin α, M = F·r; mutteri aukeaa, kun M ≥ 30 Nm (tiukka) tai 60 Nm (ruoste). Pätee 0–180°, ei dynamiikkaa (kerrotaan).
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| F 100, d 0,30, 90° (oletus) | M = 30,0, aukeaa | 30, aukesi |
| F 200, d 0,40, 60° | r 0,3464, M 69,28 | 0,3464; 69,28; aukesi |
| F 200, d 0,40, 45° | M 56,57 < 60 | 56,57; ei liikkunut |
| F 200, d 0,40, 0° ja 180° | M 0 | 0; ei liikkunut |

- Liike/aika-askel: kääntyminen on vain kuva tuloksesta (kerrotaan mallilaatikossa); ei aikalukemia.
- Animaatio–kuvaaja–lukemat: r-jana, kaari M, piste (r, F) ja risti vastaavat lukemia (kuvat 90° ja 150°).
- Voimanuolet: veto alkaa otekohdasta, työntö (α > 90°) päättyy siihen; kunnossa.
- Tekstit vs. lukemat: Kokeet 1 ja 2 ajettu Kirjaa-taulukolla; pienimmät voimat 300, 200, 150, 100 N ja kokeen 2 viisi riviä (80,0; 69,3; 56,6; 40,0; 40,0 Nm) toistuvat. Kaikki tekstien luvut oikein. Momentti on kokeessa 1 piilossa ("?"), kysymykseen voi vastata taulukosta.
- Todiste/aineisto: yksi lause, ks. havainto 2.
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy5-2 Kappaleen tasapaino: voimat ja momentit

- Malli: jäykkä lankku 4,0 m ja 20 kg, ΣF = 0 ja ΣM = 0 tuen 1 suhteen; tuki vain työntää, joten N < 0 tarkoittaa kaatumista.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| oletus x1 0,5, x2 3,5, xk 1,0, 20 kg | N2 = (196,2·1,5 + 196,2·0,5)/3 = 130,8; N1 = 261,6; x_pp 1,50 | samat |
| ei laatikkoa, x2 2,5 | N1 49,05; N2 147,15 | 49,1; 147,2 |
| 40 kg, x2 3,0, xk 3,5 | N1 0; N2 588,6; x_pp 3,00 | samat, "rajalla" |
| 40 kg, x2 3,0, xk 3,6 | N1 −15,7; N2 604,3; x_pp 3,07 | samat, kaatuu |

- Liike/aika-askel: ei animaatiota. Kaikki 46 930 tasapainotilaa käyty omalla laskulla: rajatiloissa (722) ei liukulukuvirhettä.
- Animaatio–kuvaaja–lukemat: voimakuvion nuolten pituudet samassa mittakaavassa lukemien kanssa; kaatuneessa tilassa kuviosta poistetaan voimat. Pistoviivasta ks. havainto 1.
- Voimanuolet: F_k ja tukivoimat päättyvät lankun pintaan ulkoa, G alkaa painopisteestä; kunnossa.
- Tekstit vs. lukemat: Kokeet 1 ja 2 ajettu taulukolla; 98, 147, 49, 196, 47 N, 3,5 m ja 3,0 m toistuvat. Kaikki oikein.
- Todiste/aineisto: "Arvot ovat mallin laskemia, eivät mittauksia" on mallilaatikossa.
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy5-3 Ympyrärata: jaksonaika ja ratanopeus

- Malli: v = 2πr/T, f = 1/T, |Δv| = 2v·sin 15° ajassa T/12; katkeamisen jälkeen suoraviivainen tasainen liike laitaan (3,8 m). Kitkaton (kerrotaan).
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| r 2, T 4 (oletus) | v 3,1416; f 0,25; Δv 1,6262 | samat |
| r 0,5, T 10 | v 0,3142; Δv 0,1626 | samat |
| r 3, T 2 | v 9,4248; Δv 4,8786 | samat |

- Liike/aika-askel: rata lasketaan tarkasti ajasta, säteen virhe < 1e-15 m; mallin aika / oikea aika 1,001. Katkeamisesta laitaan √(3,8² − 2²)/v = 1,0285 s, ajo 1,0285 s; lopussa etäisyys 3,800 m, α 90,0°, v_irti 3,1416.
- Animaatio–kuvaaja–lukemat: paikka, vektoripaneeli ja lukemat vastaavat toisiaan; poikkeukset havainnoissa.
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: Kokeet 1–3 ajettu taulukolla; 90,0°, 1,57, 3,14, 4,71, 6,28 m/s ja taajuudet toistuvat. Kaikki oikein.
- Todiste/aineisto: luvut nimetään mallin arvoiksi.
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy5-4 Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö

- Malli: tarvittava kitka m·v²/r, raja μ0·m·g; rajan yli kitka on μ0·m·g kohtisuoraan nopeutta vastaan, jolloin radan säde on v²/(μ0·g). Vauhti vakio.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 15 m/s, 50 m, 1500 kg, kuiva | a 4,50; 6750 N; raja 11 772 N | samat |
| 5 m/s, 20 m, 1000 kg, jää | tarve 1250 N; raja 981 N; todellinen a 0,981 | samat (an 1,25; a 0,981) |
| 30 m/s, 20 m, 2000 kg, kuiva | tarve 90 000 N; raja 15 696 N; todellinen a 7,848 | samat (an 45; a 7,848) |

- Liike/aika-askel: liu'un suurin etäisyys keskipisteestä 2v²/(μ0 g) − r: 20 m/s 51,94 m (ajo 51,95), 21 m/s 62,39 m (62,39). Askel ≤ 0,02 s riittää.
- Animaatio–kuvaaja–lukemat: palkki ja voimakuvio vastaavat lukemia; a_n ei (havainto 1).
- Voimanuolet: G keskeltä, N alapinnasta, kitka alakulmasta kohti keskipistettä; nopeus ja kiihtyvyys vieressä; kunnossa.
- Tekstit vs. lukemat: Kokeet 1 ja 2 ajettu; 3,0, 6,75, 12, 11,8 kN ja suhde 0,92 (0,91998) kaikilla massoilla toistuvat. (Vastauksen 15,6 toleranssi on jo FY5.md:ssä.)
- Todiste/aineisto: ei huomautettavaa.
- Pätevyysrajat mallilaatikossa: kerrotaan, myös liukumisen yksinkertaistus.

### fy5-5 Kappaleiden välinen gravitaatiovoima

- Malli: F = γ·m1·m2/r², a = F/m; tasa-aineiset pallot (3000 kg/m³), yksi hetki, ei liikettä.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| 10 t, 2 t, 4,0 m | 83,425 µN; 8,3425 ja 41,7125 nm/s² | samat |
| 1 t, 1 t, 10 m | 0,6674 µN; 0,6674 nm/s² | samat |
| 10 t, 10 t, 2,0 m | 1668,5 µN; 166,85 nm/s² | samat |
| 3 t, 7 t, 2,5 m | 224,25 µN; 74,75 ja 32,04 nm/s² | samat |

- Liike/aika-askel: ei animaatiota. "Enintään noin 0,3 mm minuutissa": ½·166,85e−9·60² = 0,30 mm, oikein.
- Animaatio–kuvaaja–lukemat: nuolet 24, 72 ja 120 px suhteessa 83,4 : 250 : 417 (Koe 1); kuvaajan piste ja asteikko vastaavat lukemaa. Pallot eivät leikkaa edes 2,0 m:ssä (säteiden summa 1,85 m). Pienin nuoli kerrotaan ohjeessa.
- Voimanuolet: alkavat omasta kappaleesta kohti toista; kiihtyvyydet alla; kunnossa.
- Tekstit vs. lukemat: Kokeet 1 ja 2 ajettu; 83,4, 250, 41,7, 8,34, 742, 185, 82,4, 66,7 ja Fr² 6674 toistuvat; suhde 742/185 = 4,01. Kuu-koe laskettu: 2,724 ja 2,70 mm/s², ero 1 %. Kaikki oikein.
- Todiste/aineisto: "mallin laskemia arvoja, eivät mittauksia" kerrotaan.
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy5-6 Satelliitit ja planeetat ympyräradalla

- Malli: a = −γM r̄/r³, nopeus-Verlet, askel 1/1500 paikallisen ympyräradan ajasta; Maa paikallaan, ei ilmakehää.
- Oma lasku ja ajo (radan toinen ääripää ja T energiasta ja Keplerin laista):

| tila | oma lasku | simState |
|---|---|---|
| 400 km, 7,00 km/s | alin piste maanpinnan alla: törmäys | törmäsi, 12,6 min |
| 400 km, 7,60 km/s | 154,9 km; 89,93 min | 154,9; 89,94 |
| 400 km, 7,67 km/s | 396,4 km; 92,40 min | 396,4; 92,40 |
| 400 km, 8,00 km/s | 1700,3 km; 106,06 min | 1700,4; 106,06 |
| 400 km, 10,0 km/s | 31 905,9 km; 560,8 min | 31 906,2; 560,8 |
| 35 786 km, 3,07 km/s | 35 551,3 km; 1430,0 min | 35 551,6; 1430,0 |
| 378 029 km, 1,02 km/s | 380 919 km; 39 762 min | 380 922; 39 762 |

- Liike/aika-askel: energian suhteellinen vaihtelu ≤ 2e−5. Simuloitu aika ja ruutuaika erotetaan tekstissä.
- Animaatio–kuvaaja–lukemat: rata, korkeuskuvaaja ja lukemat vastaavat (kuvat 7,00, 8,00 ja Kuun etäisyys); poikkeukset havainnoissa.
- Voimanuolet: F alkaa satelliitista kohti Maata, v vieressä; kunnossa.
- Tekstit vs. lukemat: Kokeet 1 ja 2 ajettu; 155, 396, 503, 686, 1700 km, 92,4 min ja 7,67 km/s toistuvat; voimista havainto 2. GPS-tehtävä 3,874 km/s oikein.
- Todiste/aineisto: mallin arvot ja oikeat radat erotetaan.
- Pätevyysrajat mallilaatikossa: kerrotaan.

### fy5-7 Värähtelyn suureet: jaksonaika, taajuus ja amplitudi

- Malli: x = A·sin(2πt/T) sovitetaan 51 simuloituun pisteeseen (virhe ≤ 0,25 cm); d = poikkeamien itseisarvojen keskiarvo.
- Oma lasku ja ajo (pisteet laskettu itse uudelleen):

| tila | oma lasku d | simState |
|---|---|---|
| aineisto 1, A 2,0, T 1,00 (oletus) | 3,91798 | 3,91798 |
| aineisto 2, A 4,5, T 0,80 | 0,11896; N 6 | samat |
| aineisto 3, A 8,5, T 2,20 | 0,12705; N 2; f 0,4545 | samat |
| aineisto 3, A 12, T 0,40 | 8,51583; N 12 | samat |

- Liike/aika-askel: paikka lasketaan tarkasti ajasta; mallin aika / oikea aika 1,001; pysähtyy hetkeen 5,0 s.
- Animaatio–kuvaaja–lukemat: punnus, kolmio ja kuvaajan renkaat ovat samalla korkeudella; lukemarivi ei (havainto 1).
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: Kokeet 1–3 ajettu; 0,13, 1,85, 3,70 cm, N 6 ja 3, f 1,25, 0,625 ja 0,455 Hz toistuvat. Kaikki säädinyhdistelmät (24 × 53) laskettu: paras on 6,0/1,60, 4,5/0,80 ja 8,5/2,20, joten kokeen 3 vastaus on yksikäsitteinen.
- Todiste/aineisto: "simuloitu mittaus" nimetään kaikkialla. (Koe 3:n Muutetaan-kohta on jo FY5.md:ssä.)
- Pätevyysrajat mallilaatikossa: kerrotaan (ei vaimennusta).

### fy5-8 Jousivoima ja jousen energia

- Malli: $F=-kx$, $F_\text{k}=F_\text{v}=kx$, $E_\text{p}=\tfrac12kx^2$; k = 20, 50, 80 N/m (piilotettu), x = −0,20…0,20 m. Kitkaton rata, kärry levossa. Koodi oikein.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| B, −0,10 m | F = +5,0 N; Ep = 0,250 J | 5; 0,25 |
| B, 0,05 m | −2,5 N; 0,0625 J | −2,5; 0,0625 |
| B, 0,20 m | −10 N; 1,00 J | −10; 1 |
| C, ±0,20 m | ∓16 N; 1,60 J | ∓16; 1,6 |
| A, −0,20 m | +4,0 N; 0,40 J | 4; 0,4 |

- Liike/aika-askel: staattinen.
- Animaatio–kuvaaja–lukemat: yhtäpitävät (C ±0,20 m, kuva katsottu). Nuolet 6 px/N, 16 N = 96 px, mahtuvat kuvaan. Kolmion pinta-ala = Ep.
- Voimanuolet: säännön B 820 mukaiset (veto alkaa kärryn pinnasta, työnnön kärki koskettaa pintaa ulkopuolelta).
- Tekstit vs. lukemat: kokeiden 1–3 kaikki luvut toistettiin (5 paikkaa jousella B, 3 jousta kohdassa 0,10 m), oikein; Koe 3: 8,0/0,10 = 80 N/m. Yksi lause ei näy kokeessa (alla).
- Todiste/aineisto: "mallin arvoissa"; jousimittaus merkitty keksityksi esimerkkiaineistoksi. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (kitkaton, lineaarinen koko alueella, ei pysyvää venymää).

### fy5-9 Jousivärähtelijä ja heiluri

- Malli: $\ddot x=-(k/m)x$ ja tarkka $\ddot\alpha=-(g/l)\sin\alpha$, velocity Verlet, askel ≤ T/400; T mitataan liikkeestä (4000 askelta/jakso). Pätee kaikilla säädöillä.
- Oma lasku ja ajo (heiluri: aritmeettis-geometrinen keskiarvo, ei koodin kaava):

| tila | oma lasku | simState |
|---|---|---|
| jousi 0,50 kg, 20 N/m, A 0,10 | T 0,99346 s; v 0,63246; E 0,100 J | 0,99346; 0,63246; 0,1 |
| jousi 0,10 kg, 100 N/m, A 0,20 | 0,19869 s; 6,3246 m/s; 2,00 J | 0,19869; 6,32455; 2 |
| jousi 2,00 kg, 20 N/m | 1,98692 s | 1,98692 |
| heiluri 1,00 m: 5/10/20/40/60° | 2,007; 2,0099; 2,0215; 2,0689; 2,1529 s | 2,0070; 2,0099; 2,02145; 2,0689; 2,1529 |
| heiluri 1,50 m, 60° | 2,6367 s; 3,8360 m/s | 2,6367; 3,8360 |

- Liike/aika-askel: energian suhteellinen virhe ≤ 6·10⁻⁵; normaali tahti = todellinen aika (t/kello 1,00–1,03); n = 12 hetkellä 2,51 s (oma: 2,51/0,1987 = 12,6). Nopeusvalikon merkitys kerrotaan.
- Animaatio–kuvaaja–lukemat: paikka, kuvaaja, T-merkki ja energiapalkki yhtäpitävät; heilurin nuolet katkaistaan (havainto 1), n jää napin alle (havainto 3).
- Voimanuolet: jousen F-nuoli on irti kappaleesta (havainto 2).
- Tekstit vs. lukemat: kaikki ennusteiden, kokeiden 1–5 ja johtopäätöksen luvut toistettiin (T 0,993; 1,987; 2,010; 1,005; 2,007…2,153; vmax 0,316/0,632; E nelinkertainen; kalvo 0,795 s), oikein.
- Todiste/aineisto: "Arvot ovat mallin laskemia"; mittaustehtävä erikseen esimerkkiaineistona. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (kitkaton, matemaattinen heiluri, ei pienen kulman likiarvoa).

### fy5-10 Aaltojen synty ja eteneminen

- Malli: $y=A\sin(2\pi f(t-x/v))$ rintaman takana, A = 5,0 cm, v = 2,0 tai 1,0 m/s, f = 0,5…2,5 Hz; ei heijastusta eikä vaimennusta.
- Oma lasku ja ajo:

| tila | oma lasku | simState |
|---|---|---|
| suuri, 1 Hz, t = 3,028 s | x = 6,056 m; λ 2,0 m; y_P = 5 sin(2π·2,528) = −0,88 cm | 6,056; 2; −0,878 |
| pieni, 2 Hz, pitkittäinen, t = 3,500 s | x = 3,50 m; λ 0,50 m; y_P ≈ 0; suurin 5,0 cm pitkittäin | 3,500; 0,5; −0,006; 5 |
| suuri, 0,5 Hz | λ 4,0 m; T 2,0 s | 4; 2 |
| pulssi 0,5 Hz, t = 1,7 s | x 3,4 m; pituus λ/2 = 2,00 m; P taas levossa (0,5 s + 1,0 s < 1,7 s) | 3,4; 2,00; yP 0; suurin 5 |

- Liike/aika-askel: suljettu lauseke, ei integrointivirhettä; normaali tahti = todellinen aika (3,028 s / 3,022 s).
- Animaatio–kuvaaja–lukemat: harjojen väli 240 px = 2,0 m viivaimella, tihentymien väli 0,50 m, kuvaajan piste = yP. Kuvat katsottu (poikittainen, pitkittäinen).
- Voimanuolet: ei voimia; aallon nopeusnuoli sininen.
- Tekstit vs. lukemat: kokeiden 1–3 luvut (6,0 m, 5,0 cm, 0; λ 2,0/1,0/4,0; v 2,0/1,0) toistettiin, oikein. Kahden harjan näkyminen 0,5 Hz:llä "vain hetkittäin" pitää paikkansa (4,6 m kuvaa, λ 4,0 m).
- Todiste/aineisto: "Luvut ovat mallin arvoja, eivät mittauksia." Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan.
- Muut huomiot: Huomio (ei vika): Nopeus "hidas" on tässä 0,25 ×, muissa saman kurssin liikkuvissa 0,5 ×.

### fy5-11 Aalto kohtaa esteen tai raon

- Malli: köysi Gaussin pulssi + peilipulssi (L 5,0 m, v 2,0 m/s, A 3,0 cm); seinä Huygens; rako 2D-Kirchhoffin summa, este Babinet'n mukaan. θ = puoliamplitudin kulma kaukana.
- Oma lasku ja ajo (θ analyyttisesti sin θ = 0,6034 λ/b; AP 20 000 lähteen summa):

| tila | oma lasku | simState |
|---|---|---|
| kiinteä / vapaa pää, t = 4 s | yh = −3,0 / +3,0 cm; pään suurin 0 / 6,0 cm | −3 / +3; 0 / 5,996 |
| α 0, 30, 60, 75° | β = α | samat |
| b/λ 4; 2; 1,5; 1; 0,5 | 8,68; 17,56; 23,72; 37,11; 90° | 8,7; 17,6; 23,8; 37,4; 90 |
| b/λ 0,75 (1,5/2) | 53,56° | 54,4 |
| este 4/2, 8/1, 0,5/3, 8/2 | 51,5; 23,4; 93,0; 32,5 % | 51,6; 23,5; 93,0; 32,6 |

- Liike/aika-askel: köyden aika todellinen (4,0 s); aallot 1,2 s:n jaksolla.
- Animaatio–kuvaaja–lukemat: α ja β, katkoviivat ja kentän keila vastaavat lukemia (kuvat 60°, rako 4/2, este 8/2 katsottu). Alkeisaallot sivuavat heijastunutta rintamaa (koodi laskettu).
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: ennusteiden, kokeiden 1–4 ja johtopäätöksen luvut (8,7; 17,6; 90; ±3,0; 60; 30; noin 24°) toistettiin, oikein. Koe 2 ajettu Kirjaa-napilla: tyhjää riviä ei synny ennen heijastusta, taulukkoon −3,00 ja 3,00.
- Todiste/aineisto: "mallin arvot". Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan, paitsi aallonpituuden vaikutus animaation vauhtiin (alla).
- Muut huomiot: Huomio (EPÄVARMA, sivuston käytäntö): ei Alusta-nappia; kesken pysäytettyä köysipulssia ei voi aloittaa alusta muuten kuin ajamalla se loppuun tai vaihtamalla tilannetta.

### fy5-12 Aaltojen yhteisvaikutus: superpositio ja interferenssi

- Malli: $y=A\sin2\pi(ft-s_1/\lambda)+A\sin2\pi(ft-s_2/\lambda-k)$, A 1,0 mm, v 20 cm/s, ei vaimenemista etäisyyden mukana. Oikein.
- Oma lasku ja ajo ($A_\text{P}=2|\cos\pi((s_2-s_1)/\lambda+k)|$):

| tila | oma lasku | simState |
|---|---|---|
| d 6, λ 2, x 0 | Δs 0; 2,00 mm | 0; 2,000 |
| x 1,4 / 4,9 / 7,4 | Δs 0,972/3,021/3,991; 0,089/0,065/2,000 mm | 0,97/3,02/3,99; 0,0888/0,0650/1,9997 |
| x 3, λ 1/2/4 | 2; 2; 0 mm; f 20/10/5 Hz | 2; 2; 2·10⁻¹⁵; 20/10/5 |
| d 10, λ 1, x 11, L 2 | s 16,125/6,325; 1,618 mm | 16,1245/6,3246; 1,6179 |
| x 3, k 0,25 | 1,414 mm; solmut Δ = (n+¼)·2 cm | 1,4142; −5,5…4,5 |

- Liike/aika-askel: suljettu lauseke; hidastus kerrotaan. 360 näytteen virhe enintään 8·10⁻⁵ mm.
- Animaatio–kuvaaja–lukemat: P, matkat, käyrät ja ±A_P-viivat vastaavat lukemia; solmuviivat kulkevat hiljaisissa kohdissa (kuvat katsottu, k = 0 ja 0,25).
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: kokeiden 1–2, ennusteen ja johtopäätöksen kaikki luvut toistettiin, oikein. Kokeiden lukitus pitää L = 8,0 cm ja k = 0.
- Todiste/aineisto: "mallin arvoja, eivät mitattuja". Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (Δs-lukeman etumerkki jo korjattu tekstiin aiemmin).

### fy5-13 Seisova aalto: solmut, kuvut ja ominaistaajuudet

- Malli: pakotetun, heikosti vaimennetun aallon pysyvä tila, $k=2\pi f/v-i\,0{,}06/L$; kieli sin/sin, avoin cos/sin, suljettu sin/cos. Reunaehdot ja vaimenemisen suunta oikein; punnus ∝ v².
- Oma lasku ja ajo (oma kompleksilaskenta, 20 000 pistettä; f_n = nv/2L, nv/4L):

| tila | oma lasku A (mm) | simState |
|---|---|---|
| kieli 0,60 m, 120 m/s: 50/100/150/200/300 Hz | 1,0/16,66/1,0/16,67/16,68 | 1/16,664/1/16,674/16,677; solmut 1/2/2/3/4 |
| suljettu 0,85 m: 100/150/200/300/400/500 | 16,69/1,41/1,00/16,69/1,00/16,69 | 16,687/1,410/0,999/16,687/0,999/16,687 |
| avoin 0,85 m: 100/200/300/400 | 1,00/16,69/1,00/16,69 | 0,998/16,687/0,999/16,687 |

- Liike/aika-askel: suljettu lauseke; hidastus kerrotaan mallissa.
- Animaatio–kuvaaja–lukemat: S- ja K-merkit, verhokäyrä, (f, A)-pisteet ja lukemat yhtäpitävät kolmessa tilanteessa (kuvat katsottu). A ≤ 16,7 mm mahtuu akselille.
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: ennusteiden, kokeiden 1–3 ja johtopäätöksen kaikki luvut (noin 16,7; 1,0; 1,4 mm; solmut 2, 3, 4; λ 1,20/0,60/0,40 m) toistettiin, oikein. 5 Hz:n askel osuu kaikkiin huippuihin.
- Todiste/aineisto: "Kaikki luvut ovat mallin laskemia arvoja, eivät mittauksia." Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (vaimennus, päätykorjaus, siirtymäsolmut).
- Muut huomiot: Huomio järjestelmälliseen vertailuun: jatkuva liike ilman Tauko-nappia (sama fy5-14 ja fy5-15).

### fy5-14 Ääni aaltona: korkeus, sointiväri ja Dopplerin ilmiö

- Malli: rintamien geometria, v = 340 m/s seisovan ilman suhteen; taajuus kahden saapumishetken erotuksesta. Oikein, u ≤ 150 m/s < v.
- Oma lasku ja ajo (f₀ 400 Hz):

| tila | oma lasku fA / fB (Hz), λA (m) | simState |
|---|---|---|
| u = 0 | 400 / 400; 0,850 | samat |
| lähde 34 | 444,44 / 363,64; 0,765 | 444,44 / 363,64; 0,765 |
| lähde 102 | 571,43 / 307,69; 0,595 | samat |
| kuulija 34 | 440 / 360; 0,850 | samat |
| kuulija 102 | 520 / 280; 0,850 | samat |
| lähde 150, 800 Hz | 1431,58 / 555,10 | samat |

- Liike/aika-askel: suljettu lauseke; tahti 1/400 (mitattu suhde 1,003); fA pysyi 444,44 Hz:ssä koko 3 s:n seurannan.
- Animaatio–kuvaaja–lukemat: rintamien väli = λ·100 px, taajuusjanan pisteet ja kuvan lukemat samat (kuvat 102 m/s, kumpikin tilanne). Suurin taajuus 1432 Hz mahtuu janalle.
- Voimanuolet: ei voimia; nopeusnuolet sinisiä.
- Tekstit vs. lukemat: kaikki kokeiden ja ennusteiden luvut (444, 571, 440, 520; 0,765; 0,595; 0,85) toistettiin; säädin (2 m/s:n askel) osuu 34:ään ja 102:een.
- Todiste/aineisto: FFT-aineistot merkitty keksityiksi, luvut mallin laskemiksi. Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (u < v, ei tuulta, ei heikkenemistä, liike samalla suoralla).
- Muut huomiot: Huomio järjestelmälliseen vertailuun: jatkuva liike ilman Tauko-nappia.

### fy5-15 Intensiteetti ja desibeliasteikko

- Malli: $I=NP/(4\pi r^2)$, $L=10\lg(I/I_0)$ dB; pistemäinen lähde, ei heijastuksia eikä vaimenemista, tehot summataan. Oikein.
- Oma lasku ja ajo (P = 50 mW):

| tila | oma lasku I (mW/m²); L (dB) | simState |
|---|---|---|
| N 1, r 1/2/4/8 m | 3,979; 0,9947; 0,2487; 0,0622 · 96,0; 89,98; 83,96; 77,94 | samat |
| N 2/4/10, r 2 m | 1,989; 3,979; 9,947 · 92,99; 96,00; 99,98 | samat |
| 1 mW, 20 m | 52,99 dB | 52,99 |
| 10 × 100 mW, 1 m | 109,01 dB | 109,01 |

- Liike/aika-askel: kaarten liike vain havainnollistus, kerrotaan.
- Animaatio–kuvaaja–lukemat: mittarin paikka, L(r)-käyrän rengas ja lukema samat oletuksen lisäksi kummassakin ääritilassa (kuvat katsottu); 53–109 dB mahtuu akselille 40–120 dB.
- Voimanuolet: ei voimia.
- Tekstit vs. lukemat: kaikki luvut (90,0; 84,0; 77,9; 93,0; 96,0; 100,0 dB; 0,995 ja 0,249 mW/m²) toistettiin, oikein; taulukon yksikkö mW/m² kerrotaan. 90 dB → 180 dB = 10⁹ oikein.
- Todiste/aineisto: "mallin laskemia arvoja, eivät mittauksia". Kunnossa.
- Pätevyysrajat mallilaatikossa: kerrotaan (myös interferenssin poisjättö).
- Muut huomiot: Huomio järjestelmälliseen vertailuun: jatkuva liike ilman Tauko-nappia.

## Inventaario

Liukusäätimestä alue ja askel, valikosta vaihtoehtojen määrä. Testit: `tests/sims/<id>.json`:n väitteet.

| Simulaatio | Ohjaimet | Lukemat | Kuvaaja | Kokeet ja mitattavat | Vienti | Mallilaatikko | Testit |
|---|---|---|---|---|---|---|---|
| fy5-1 Momentti: voiman kiertävä vaikutus | [Väännä] · [Alusta] · Voima F 0…300 (askel 10) · Otekohta d 0,1…0,4 (askel 0,05) · Kulma α 0…180 (askel 15) · Mutteri (2) · Nopeus (3) · 1 valintaruutua | $F$, $d$, $\alpha$, $r$, $M$ | yritykset (r, F)-tasossa | exp-1: d → F, tulos; exp-2: alpha → r, M, tulos | Kopioi taulukko; CSV (ei kytketty) | on | 21 väitettä |
| fy5-2 Kappaleen tasapaino: voimat ja momentit | [Alusta] · Tuki 1: x₁ 0…1,8 (askel 0,1) · Tuki 2: x₂ 2,2…4 (askel 0,1) · Laatikko: x_k 0,2…3,8 (askel 0,1) · Laatikon massa (4) | $N_1$, $N_2$, $G$, $F_\text{k}$, $x_\text{pp}$, $M_{N_2}$, $M_G$, $M_\text{k}$ | ei kuvaajaa; voimakuvio | koe-1: x2 → N1, N2; koe-2: xk → N1, N2, xpp, kaatuu | Kopioi taulukko; CSV (ei kytketty) | on | 22 väitettä |
| fy5-3 Ympyrärata: jaksonaika ja ratanopeus | [Käynnistä] · [Alusta] · Säde r 0,5…3 (askel 0,5) · Kierrosaika T 2…10 (askel 1) · Nopeus (3) · 1 valintaruutua | $f$, $v$, $t$, $s$, $\text{täysiä kierroksia } N$, $\lvert \Delta\overline{v}\rvert$ | ei kuvaajaa; nopeuden muutoksen vektorikuva | koe-1: r → alpha, v, vIrti; koe-2: r → v, s, t; koe-3: T → f, v | Kopioi taulukko; CSV (ei kytketty) | on | 24 väitettä |
| fy5-4 Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö | [Käynnistä] · [Alusta] · Ratanopeus v 5…30 (askel 1) · Säde r 20…100 (askel 5) · Massa (3) · Pinta (3) · Nopeus (3) | $a_\text{n}$, $F_\mu$ | kitkapalkki + voimakuvio | exp-1: v → an, Ftarve, Fmax, pito; exp-2: m → Ftarve, Fmax, pito | Kopioi taulukko; CSV (ei kytketty) | on | 29 väitettä |
| fy5-5 Kappaleiden välinen gravitaatiovoima | [Tyhjennä kuvaaja] · Massa m1 1…10 (askel 1) · Massa m2 1…10 (askel 1) · Etäisyys r 2…10 (askel 0,5) | $F_1$, $F_2$, $a_1$, $a_2$ | F(r), pisteet jäävät | koe-1: m2 → F1, F2, a1, a2; koe-2: r → F1 | Kopioi taulukko; CSV (ei kytketty) | on | 26 väitettä |
| fy5-6 Satelliitit ja planeetat ympyräradalla | [Laukaise] · [Alusta] · Lähtönopeus v 1…10 (askel 0,01) · Lähtökorkeus (5) · Satelliitin massa (3) · Nopeus (3) | $r$, $F$, $\tfrac{F}{m}$, $t$ | h(kulma) | koe-1: v → hmin, hmax; koe-2: m → hmin, hmax, T, F | Kopioi taulukko; CSV (ei kytketty) | on | 27 väitettä |
| fy5-7 Värähtelyn suureet: jaksonaika, taajuus ja amplitudi | [Käynnistä] · Aineisto (3) · Nopeus (3) · Mallin amplitudi A 0,5…12 (askel 0,5) · Mallin jaksonaika T 0,4…3 (askel 0,05) | $A$, $T$, $f$, $N$, $d$, $t$, $x$ | x(t), aineisto ja malli | koe-1: A → d; koe-2: T → N, f, d; koe-3: T → A, f, d | Kopioi taulukko; CSV (ei kytketty) | on | 24 väitettä |
| fy5-8 Jousivoima ja jousen energia | Paikka x -0,2…0,2 (askel 0,01) · Jousi (3) · [Tyhjennä kuvaaja] | $F$, $F_\text{k}$, $F_\text{v}$, $E_\text{p}$ | F_v(x), pisteet jäävät | exp-1: x → F, Fk; exp-2: x → Fv, Ep; exp-3: jousi → Fv | Kopioi taulukko; CSV (ei kytketty) | on | 24 väitettä |
| fy5-9 Jousivärähtelijä ja heiluri | [Käynnistä] · [Alusta] · Värähtelijä (2) · Nopeus (3) · Massa m 0,1…2 (askel 0,05) · Jousivakio k 5…100 (askel 5) · Amplitudi A 0,02…0,2 (askel 0,01) · Pituus l 0,25…1,5 (askel 0,05) · Lähtökulma α₀ 2…60 (askel 1) | $T$, $f$, $10T$, $E_\text{k}$, $E_\text{p}$, $E$ | x(t) tai α(t) + energiapalkki | koe-1: A → T, vmax, E; koe-2: m → T; koe-3: m → T, E; koe-4: l → T; koe-5: alfa → T | Kopioi taulukko; CSV (ei kytketty) | on | 50 väitettä |
| fy5-10 Aaltojen synty ja eteneminen | [Käynnistä] · [Alusta] · Aalto (2) · Lähde (2) · Jännitys (2) · Taajuus f 0,5…2,5 (askel 0,25) · Nopeus (3) | $f$, $T$, $v$, $\lambda$, $t$, $x$ | y(t) kohdassa P | koe-1: aalto → xFront, dyMax, dxMax; koe-2: f → lambda, v; koe-3: jannitys → f, v, lambda | Kopioi taulukko; CSV (ei kytketty) | on | 29 väitettä |
| fy5-11 Aalto kohtaa esteen tai raon | [Käynnistä] · Tilanne (5) · Nopeus (3) · Aallonpituus λ 1…3 (askel 0,5) · Tulokulma α 0…75 (askel 5) · Raon leveys b 0,5…8 (askel 0,5) · 1 valintaruutua | $t$, $y$, $y_\text{h}$, $y_\text{pää}$, $\alpha$, $\beta$, $\lambda$, $b$, $b/\lambda$, $\theta$ | ei kuvaajaa | koe-1: alpha → beta, pinta; koe-2: tila → yh; koe-3: b → suhde, theta; koe-4: lam → suhde, theta | Kopioi taulukko; CSV (ei kytketty) | on | 33 väitettä |
| fy5-12 Aaltojen yhteisvaikutus: superpositio ja interferenssi | [Tauko] · Nopeus (3) · Lähteiden väli d 2…10 (askel 0,5) · Aallonpituus λ 1…4 (askel 0,5) · Pisteen P paikka x -11…11 (askel 0,1) · Viivan etäisyys lähteistä L 2…10 (askel 0,1) · Lähteiden vaihe-ero (jaksoa) 0…1 (askel 0,125) · 1 valintaruutua | $s_1$, $s_2$, $\Delta s$, $\tfrac{\Delta s}{\lambda}$, $A_\text{P}$, $f$ | y₁(t), y₂(t) ja summa | koe-1: x → ds, ratio, AP; koe-2: lam → ratio, AP, f | Kopioi taulukko; CSV (ei kytketty) | on | 36 väitettä |
| fy5-13 Seisova aalto: solmut, kuvut ja ominaistaajuudet | Tilanne (3) · Taajuus f 50…700 (askel 5) · Pituus L 0,4…1,5 (askel 0,05) · Aallon nopeus kielessä v 60…300 (askel 5) · Nopeus (3) | $\lambda$, $A$ | A(f), pisteet jäävät | koe-1: f → A, solmut, lambda; koe-2: f → A, solmut, kuvut; koe-3: f → A, solmut, kuvut | Kopioi taulukko; CSV (ei kytketty) | on | 41 väitettä |
| fy5-14 Ääni aaltona: korkeus, sointiväri ja Dopplerin ilmiö | Tilanne (2) · Lähteen taajuus f₀ 200…800 (askel 10) · Lähteen nopeus v_L 0…150 (askel 2) · Nopeus (3) | $f_\text{A}$, $\lambda_\text{A}$, $f_\text{B}$, $\lambda_\text{B}$ | taajuusjana | koe-1: u → fA, fB, lamA; koe-2: u → fA, fB, lamA | Kopioi taulukko; CSV (ei kytketty) | on | 36 väitettä |
| fy5-15 Intensiteetti ja desibeliasteikko | Yhden kaiuttimen ääniteho P 1…100 (askel 1) · Kaiuttimia (4) · Etäisyys r 1…20 (askel 0,5) · Nopeus (3) | $P_\text{kok}$, $A$, $I$, $L$ | L(r) | koe-1: r → ImW, L; koe-2: N → ImW, L | Kopioi taulukko; CSV (ei kytketty) | on | 33 väitettä |

## Korjattu (claude/sim-fy5)

Päätökset B 815, B 820 ja B 1038–B 1041. Jokaisella näkyvällä korjauksella on kuvapari `fy5/<nimi>-nyt.png` ja `-uusi.png` (1280 px, suomi). Uudet väitteet tiedostoissa `tests/sims/<id>.json` kaatuvat vanhalla koodilla ja menevät läpi uudella.

| Havainto | Tila | Testi | Kuva |
|---|---|---|---|
| fy5-4 P0, liukuvan auton a_n | korjattu B 1041:n mukaan: lukema ja sarake ovat edelleen v²/r, nimenä "radalla tarvittava"; μ0 g mainitaan calc-kohdassa | fy5-4: lukema pito pettäessä ja pitäessä, sarakkeen nimi | fy5-4-liukuu, fy5-4-taulukko |
| fy5-1 otsikko napin alla | korjattu | nimiöt eivät leikkaa nappia | fy5-1-otsikko |
| fy5-2 punainen pallo | korjattu koodissa (viiva ja pallo myös kaatuneena) | x_pp kaatuneessa tilassa | fy5-2-kaatuu |
| fy5-3 nopeusnuolen alaraja | korjattu | pituus / v sama säteillä 0,5 ja 1,0 | fy5-3-nuoli-r05 |
| fy5-6 F/m Kuun etäisyydellä | korjattu (viisi desimaalia, kun alle 0,01) | 0,00270 | fy5-6-kuu |
| fy5-7 eri hetket | korjattu | mittaus ja malli samalta hetkeltä | fy5-7-alusta |
| fy5-7, fy5-11 Alusta | lisätty | Alusta → t = 0 | fy5-7-alusta, fy5-11-alusta |
| fy5-13, 14, 15 Tauko | lisätty | Tauko pysäyttää, Käynnistä jatkaa | fy5-1x-tauko |
| fy5-9 heilurin nuolet | korjattu mittakaavalla, ei katkaisua eikä tekstimuutosta | sama px/arvo 20° ja 60° | fy5-9-heiluri |
| fy5-9 voimanuoli F (B 815, B 820) | siirretty kappaleen pintaan; nuoli lyhyempi ja seinä–kappale-väli leveämpi | veto alkaa pinnasta, työntö päättyy siihen | fy5-9-veto, fy5-9-tyonto |
| fy5-9 n napin alla | korjattu | nimiö ei leikkaa nappia | fy5-9-veto |
| Energiavärit (B 1039): fy5-8, fy5-9 ja niiden teoriakuvat | E_k oranssi (teksti #b84700), E_p vihreä, E harmaa | pikselivärit | fy5-8-energia, fy5-8-kuva-pinta-ala, fy5-9-kuva-energia |
| fy5-10 nopeuden tunnus | korjattu | `\overline{v}` | fy5-10-v |
| fy5-11 aallon vauhti | korjattu koodissa: 1,67 cm/s kaikilla λ | vauhti λ = 1 ja 3 cm | ei pysäytyskuvassa näkyvä |
| Avoin tehtävä fy5-9 (B 1038) | lisätty `avoin-1`, koe 5:n jälkeen; T:t laskettu `lesson-answers.py`:ssä | `scripts/inquiry.py`, `test_inquiry.py` | fy5-9-avoin-tehtava-uusi |
| Muut NYT/UUSI-tekstit (fy5-1, 2, 3, 4, 6, 8) | tehty | | |
| Palautesanat (B 1040) | tehty kaikissa FY5-luvuissa, kolme kieltä | | |
| Ei tehty: fy5-11 θ:n tiheämpi jako, fy5-12 mittausviivan väri (P2, ei listalla), B 1037 (oranssin tekstin väri fy5-4:ssä), "Jatka"/"Käynnistä" | | | |

Huom: B 1041 ja alkuperäinen ohje ("näytä todellinen kiihtyvyys") ovat ristiriidassa; noudatettiin B 1041:tä.

### Tekstit NYT/UUSI

Uudet tai muuttuneet näkyvät tekstit. en ja fi-easy vastaavat suomea.

**Simulaatiot (lang/*.json, sims.fy5-*)**

- fy5-4 `lukemat_eipida`, UUSI: "radalla tarvittava kiihtyvyys $\tfrac{v^2}{r} = …\,\text{m/s}^2$" (en "acceleration needed to follow the path …"). NYT: "$a_\text{n} = …$".
- fy5-7, fy5-11: UUSI painike "Alusta" (en "Reset").
- fy5-13, 14, 15: UUSI painikkeet "Tauko" / "Käynnistä" (en "Pause" / "Start").

**fy5-4**

- Sarake NYT: "$a_\text{n}$ (m/s²)" UUSI: "radalla tarvittava $a_\text{n}$ (m/s²)" (en "$a_\text{n}$ needed to follow the path (m/s²)").
- Calc NYT: "…muuten $F_\mu = \mu_0 mg$, ja auto liukuu radalta." UUSI: "…muuten $F_\mu = \mu_0 mg$, ja auto kaartaa loivemmin kuin rata. Juuri rajan yläpuolella, esimerkiksi nopeudella $20\,\text{m/s}$, ero on niin pieni, että auto pysyy vielä asfaltilla. Liukuvan auton kiihtyvyys on $\tfrac{F_\mu}{m} = \mu_0 g$."
- Ennuste 2, palaute NYT: "Kitka osoittaa yhä kohti keskipistettä mutta ei riitä kääntämään autoa radan tahtiin." UUSI: "Mallissa kitka on yhä kohtisuorassa nopeutta vastaan, kaarteen sisäpuolelle päin, mutta ei riitä kääntämään autoa radan tahtiin."

**fy5-1, 2, 3, 6, 8**

- fy5-1 NYT: "Mutteri siis todella vaatii tietyn momentin." UUSI: "Mallin mutteri vaatii siis tietyn momentin, ei tiettyä voimaa."
- fy5-2 UUSI (lisäys): "Kokonaisiksi pyöristettyjen lukemien summa voi poiketa nollasta $1\,\text{Nm}$:n."
- fy5-3 UUSI (calc, lisäys): "Katkeamisen jälkeen $\overline{v}_1$ on aikaisintaan katkeamishetken nopeus, joten muutos on heti nolla."
- fy5-6 NYT: "($8{,}69\,\text{N}$, $8{,}69\,\text{kN}$, $3{,}65\,\text{MN}$)" UUSI: "(noin $8{,}7\,\text{N}$, $8{,}7\,\text{kN}$ ja $3{,}65\,\text{MN}$)".
- fy5-6 UUSI (model, lisäys): "Kuun etäisyydellä Maa on piirretty selvyyden vuoksi suuremmaksi kuin mittakaavassa."
- fy5-8 NYT: "Jousen C pisteet asettuvat kuvaajassa jyrkimmälle suoralle." UUSI: "Jousen C piste on kuvaajassa korkeimmalla, joten origosta siihen piirretty suora on jyrkin."
- fy5-8 teoriakuvan kuvaus NYT: "väritetty oranssiksi" UUSI: "väritetty vihreäksi".

**Simulaation lukemat (B 1040)**

- fy5-1, 4, 8 johtopäätös NYT: "Selitä mittaustesi avulla" UUSI: "Selitä simulaation lukemien avulla" (en "Using the readings of the simulation").
- fy5-1, 4, 8 reflektio NYT: "Vertaa ennusteitasi mittauksiin" UUSI: "Vertaa ennusteitasi simulaation lukemiin".
- fy5-3 koe 1 NYT: "Tee mittaus eri katkaisukohdissa" UUSI: "Toista eri katkaisukohdissa"; fy5-1 selkokieli NYT: "Tee mittaus ainakin etäisyyksillä" UUSI: "Toista ainakin etäisyyksillä".
- Ennallaan: painikkeen nimi "Kirjaa mittaus", lauseet "arvoja, eivät mittauksia", fy5-7:n "simuloitu mittaus" (nimetty simuloiduksi aineistoksi) ja oikeita mittauksia käsittelevät tehtävät.

**Palautteet (B 1040), kaikki FY5-luvut**

- NYT: "Mallin arvot tukevat tätä" UUSI: "Mallissa käy juuri näin" (en "The values of the model support this" / "The model's values support this" → "This is exactly what happens in the model").
- NYT: "Mallin arvot kumoavat tämän", "näyttävät päinvastaista", "osoittavat tämän vääräksi", "näyttävät, että tämä on väärin" UUSI: "Mallissa käy toisin" (kiinteä pää: "Mallissa käy kiinteällä päällä toisin"); en "refute / contradict / disprove / rule out / show the opposite" → "In the model, something different happens".

**Avoin tehtävä fy5-9 (UUSI)**

Otsikko "Suunnittele oma koe"; tehtävä ja mallivastaus sanasta sanaan kuten yllä kohdassa Ehdotus. en ja fi-easy on käännetty (`content/{en,fi-easy}/FY5/fy5-9/inquiry.json`). Arviointikriteerit ovat uutta tekstiä:

1. Vastaus sisältää ennusteen, yhden muutettavan suureen ja ne suureet, jotka pidetään samoina.
2. Vastauksessa on jaksonajat kolmella eri arvolla.
3. Vastaus vertaa tulosta ennusteeseen ja kertoo, miten jaksonaika riippuu valitusta suureesta.
4. Vastaus ehdottaa, miten tuloksen voisi tarkistaa oikealla jousella.

Opettaja: kuvat (B 1039) ja tekstit (B 1040) on tarkoitettu katsottaviksi ennen julkaisua. Sim-, kieli- ja sisältömuutokset vanhentavat lukujen katselmoinnit; katselmointeja ei ajettu.
