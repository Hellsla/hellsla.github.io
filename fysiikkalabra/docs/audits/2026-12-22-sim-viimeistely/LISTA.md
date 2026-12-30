# Simulaatioiden grafiikkakierroksen viimeistelylista (työ 91, vaihe 1, 2026-12-22)

Ehdotus opettajalle. Mitään sisältöä, simulaatiota, sivua tai jaettua tiedostoa ei ole muutettu, eikä mitään tehdä ilman uutta PR:ää.

**Lähteet:** työn 91 PR-kuvausten viimeistelylistat, `tyojono.md`:n rivi 91 ja auditointikansiot `2026-12-17-` ja `2026-12-19-sim-grafiikka-*`. **Tarkistettu mainista `3af5b7bc`:** jokainen alla lainattu vanha teksti on haettu tiedostosta (rivinumerot ovat tuosta versiosta). Grafiikkakohdat on päätelty koodista; simulaatioita ei ajettu eikä uusia kuvakaappauksia otettu (nykyiset ennen–jälkeen-kuvat on linkitetty).

**Rajaus:** mukana fysiikan virheet, kielivirheet, tekstin, kuvan ja koodin ristiriidat sekä simulaatioviat. Pois jätetty pedagogiset ehdotukset (rakenne, häiriövaihtoehdot, kappaleiden pituus), "näin voi jäädä" -huomiot ja opettajan jo ratkaisemat kohdat.

**Yhteensä 73 kohtaa:** fysiikka 36, kieli 18, ristiriita 14, grafiikka tai käyttöliittymä 5. Fysiikkakohdat on merkitty **[FYSIIKKA]**. Numerointi on alkuperäinen, joten pois jätetyt numerot puuttuvat (ks. lopusta). Lista on tarkistettu erikseen, ja jokainen tarkistuksen muutos on luettu uudelleen lähteestä. Avoimet PR:t korjaavat kokonaan 2 kohtaa.

## Omat laskut

- fy1-2: $(127{,}6 - 50{,}2) : 2 = 38{,}7$ yksikköä/cm.
- fy4-11: pysähtymismatka 100 km/h:sta $70{,}64$ m; törmäysnopeus 60 km/h:sta 25 m:n päähän $40{,}69$ km/h.
- fy4-14: $5{,}5 : 49 \approx 0{,}11$, kun 64 kg:n rajanopeus $47{,}6\sqrt{64/60} \approx 49$ m/s.
- fy5-6: $30{,}8 : 7{,}66 = 4{,}02$.
- fy5-12: $343 : 20\,000 = 1{,}7$ cm ja $343 : 20 = 17$ m.
- fy6-6: $230^2 : 900 = 58{,}8\ \Omega$ ja $900 : 230 = 3{,}91$ A.
- fy6-9: $1{,}6 : 0{,}35 = 4{,}57$ A, joka on $14{,}3$ % suurempi kuin 4,0 A.
- fy8-10: palkin vasen pää laskee, kun `tilt > 0`, joten alaspäin osoittava jäykkä osoitin siirtyy oikealle; koodi siirtää sen vasemmalle.
- fy8-13: $50\ \mu\text{Sv/h} \cdot 0{,}25$ h $= 12{,}5\ \mu$Sv $= 1/1600 \cdot 20$ mSv.
- fy8-16: $365 \cdot 24 \cdot 3600 = 31\,536\,000$ ja $365{,}25 \cdot 24 \cdot 3600 = 31\,557\,600$.


## FY1

### 1. fy1-2 [ristiriita]

- **Vika:** Kuvan "quantity" aria-teksti sanoo 1 cm = 40 yksikköä, mutta kuvan lukujen väli on 38,7 yksikköä/cm (x = 50,2; 127,6; 205 kohdissa 0, 2, 4 cm).
- **Korjaus:** Lisätään "noin 39".
- fi: `content/fi/FY1/fy1-2/lesson.md:14`: `1 cm on 40 yksikköä` → `1 cm on noin 39 yksikköä`
- en: `content/en/FY1/fy1-2/lesson.md:14`: `1 cm is 40 units` → `1 cm is about 39 units`
- fi-easy: `content/fi-easy/FY1/fy1-2/lesson.md:14`: `1 cm on 40 yksikköä` → `1 cm on noin 39 yksikköä`
- **Avoin PR:** ei

### 2. fy1-3 [kieli]

- **Vika:** Yksikköluku ilman LaTeXia: "2,40 sekuntia".
- **Korjaus:** Kirjoitetaan `$2{,}40\,\text{s}$` (en `$2.40\,\text{s}$`).
- fi: `content/fi/FY1/fy1-3/inquiry.json:37`: `2,40 sekuntia` → `$2{,}40\\,\\text{s}$`
- en: `content/en/FY1/fy1-3/inquiry.json:37`: `2.40 seconds` → `$2.40\\,\\text{s}$`
- fi-easy: `content/fi-easy/FY1/fy1-3/inquiry.json:37`: `2,40 sekuntia` → `$2{,}40\\,\\text{s}$`
- **Avoin PR:** ei


## FY2

### 3. fy2-1 [FYSIIKKA]

- **Vika:** Kokeen oikea vaihtoehto "E_p pienenee ja E_k kasvaa yhtä paljon" pätee vain alamäessä; skeittari liikkuu edestakaisin, joten taulukon hetkillä E_p välillä kasvaa.
- **Korjaus:** Sanotaan vaihtelu molempiin suuntiin.
- fi: `content/fi/FY2/fy2-1/inquiry.json:178`: `$E_\\text{p}$ pienenee ja $E_\\text{k}$ kasvaa yhtä paljon, joten` → `Kun $E_\\text{p}$ pienenee, $E_\\text{k}$ kasvaa yhtä paljon, ja päinvastoin, joten`
- en: `content/en/FY2/fy2-1/inquiry.json:178`: `$E_\\text{p}$ decreases and $E_\\text{k}$ increases by the same amount, so` → `When $E_\\text{p}$ decreases, $E_\\text{k}$ increases by the same amount, and the other way round, so`
- fi-easy: `content/fi-easy/FY2/fy2-1/inquiry.json:178`: `$E_\\text{p}$ pienenee ja $E_\\text{k}$ kasvaa yhtä paljon, joten` → `Kun $E_\\text{p}$ pienenee, $E_\\text{k}$ kasvaa yhtä paljon. Toisinpäin käy samoin. Siksi`
- **Avoin PR:** ei

### 4. fy2-1 [kieli]

- **Vika:** "sileässä half-pipessä" tekstissä, jossa kitka vaikuttaa: "sileä" tarkoittaa fysiikassa usein kitkatonta.
- **Korjaus:** "jossa kitka on pieni".
- fi: `content/fi/FY2/fy2-1/lesson.md:186`: `sileässä half-pipessä.` → `half-pipessä, jossa kitka on pieni.`
- en: `content/en/FY2/fy2-1/lesson.md:186`: `on a smooth half-pipe.` → `for a half-pipe with little friction.`
- fi-easy: `content/fi-easy/FY2/fy2-1/lesson.md:188`: `sileässä half-pipessä.` → `half-pipessä, jossa kitka on pieni.`
- **Avoin PR:** ei

### 5. fy2-4 [FYSIIKKA]

- **Vika:** Palaute: "patterin ja johtojen lämpeneminen on hyötyä". Hyötyä on vain lämmitettävään huoneeseen jäävä energia.
- **Korjaus:** Rajataan huoneessa oleviin johtoihin.
- fi: `content/fi/FY2/fy2-4/inquiry.json:410`: `patterin ja johtojen lämpeneminen on hyötyä` → `patterin ja huoneessa kulkevien johtojen lämpeneminen on hyötyä`
- en: `content/en/FY2/fy2-4/inquiry.json:410`: `the warming of the heater and its wires is useful` → `the warming of the heater and of the wires inside the room is useful`
- fi-easy: `content/fi-easy/FY2/fy2-4/inquiry.json:410`: `patterin ja johtojen lämpeneminen on hyötyä` → `patterin ja huoneessa olevien johtojen lämpeneminen on hyötyä`
- **Avoin PR:** ei


## FY3

### 6. fy3-7 [FYSIIKKA]

- **Vika:** Merkitsevien numeroiden perustelu: "teho 1500 W on annettu kolmella numerolla". Säännön P7 mukaan 1500 W:ssa on neljä; tarkkuuden rajaa aikaero 15,0 min.
- **Korjaus:** Perustellaan vain aikaerolla.
- fi: `content/fi/FY3/fy3-7/inquiry.json:401`: `koska aikojen erotus $15{,}0\\,\\text{min}$ ja teho $1500\\,\\text{W}$ on annettu kolmella numerolla` → `koska aikojen erotus $15{,}0\\,\\text{min}$ on annettu kolmella numerolla`
- en: `content/en/FY3/fy3-7/inquiry.json:404`: `because the time difference $15.0\\,\\text{min}$ and the power $1500\\,\\text{W}$ are given to three figures` → `because the time difference $15.0\\,\\text{min}$ is given to three figures`
- fi-easy: `content/fi-easy/FY3/fy3-7/inquiry.json:404`: `koska aikojen erotus $15{,}0\\,\\text{min}$ ja teho $1500\\,\\text{W}$ on annettu kolmella numerolla` → `koska aikojen erotus $15{,}0\\,\\text{min}$ on annettu kolmella numerolla`
- **Avoin PR:** ei

### 9. fy3-11 [ristiriita]

- **Vika:** "Kiertoprosesseja ei tällä kurssilla lasketa" on ristiriidassa kokeen 2 laskujen kanssa.
- **Korjaus:** Puhutaan teoriasta, ei laskemisesta.
- fi: `content/fi/FY3/fy3-11/lesson.md:33`: `Kiertoprosesseja ei tällä kurssilla lasketa; simulaatio näyttää vain,` → `Kiertoprosessien teoriaa ei tällä kurssilla käsitellä; simulaatio näyttää esimerkin avulla,`
- en: `content/en/FY3/fy3-11/lesson.md:33`: `Cyclic processes are not calculated in this course; the simulation only shows` → `The theory of cyclic processes is not covered in this course; the simulation uses an example to show`
- fi-easy: `content/fi-easy/FY3/fy3-11/lesson.md:35`: `Kiertoprosesseja ei tällä kurssilla lasketa. Simulaatio näyttää vain,` → `Kiertoprosessien teoriaa ei tällä kurssilla käsitellä. Simulaatio näyttää esimerkin avulla,`
- **Avoin PR:** ei


## FY4

### 10. fy4-1 [ristiriita]

- **Vika:** check-3:n neljäs kriteeri (yksiköt kilometreinä) ei mittaa sitä, mitä tehtävä kysyy (siirtymä on nolla).
- **Korjaus:** Vaihdetaan käsitteiden käyttöön (avoin kysymys 5).
- fi: `content/fi/FY4/fy4-1/inquiry.json:535`: `Käytän yksiköitä oikein: matka ja siirtymä kilometreinä.` → `Käytän käsitteitä paikka, siirtymä ja nopeus oikein.`
- en: `content/en/FY4/fy4-1/inquiry.json:539`: `I use the units correctly: distance and displacement in kilometres.` → `I use the concepts position, displacement and velocity correctly.`
- fi-easy: `content/fi-easy/FY4/fy4-1/inquiry.json:539`: `Käytän yksiköitä oikein: matka ja siirtymä kilometreinä.` → `Käytän käsitteitä paikka, siirtymä ja nopeus oikein.`
- **Avoin PR:** ei

### 11. fy4-1 [kieli]

- **Vika:** "kappale voi olla edellä" ilman suuntaa.
- **Korjaus:** Sanotaan "toista edellä".
- fi: `content/fi/FY4/fy4-1/lesson.md:241`: `kappale voi olla edellä ja` → `kappale voi olla toista edellä ja`
- en: `content/en/FY4/fy4-1/lesson.md:239`: `an object can be ahead and` → `an object can be ahead of another and`
- fi-easy: `content/fi-easy/FY4/fy4-1/lesson.md:241`: `Kappale voi olla edellä ja` → `Kappale voi olla toista edellä ja`
- **Avoin PR:** ei

### 12. fy4-2 [kieli]

- **Vika:** "Piirrä … tangentin kulmakerroin": kulmakerrointa ei piirretä.
- **Korjaus:** fi: "Laske". fi-easy on jo oikein.
- fi: `content/fi/FY4/fy4-2/inquiry.json:280`: `Piirrä kuvaajasta lukemillasi pisteillä tangentin kulmakerroin` → `Laske kuvaajasta lukemillasi pisteillä tangentin kulmakerroin`
- **Avoin PR:** ei

### 13. fy4-6 [ristiriita]

- **Vika:** Teksti sanoo "vasemmalla … oikealla", mutta puhelimella paneelit ovat päällekkäin.
- **Korjaus:** Lisätään "(puhelimella alla)".
- fi: `content/fi/FY4/fy4-6/inquiry.json:111`: `oikealla laatikon voimakuvio` → `oikealla (puhelimella alla) laatikon voimakuvio`
- en: `content/en/FY4/fy4-6/inquiry.json:111`: `Right: the free-body diagram` → `Right (below on a phone): the free-body diagram`
- fi-easy: `content/fi-easy/FY4/fy4-6/inquiry.json:111`: `Oikealla on laatikon voimakuvio` → `Oikealla (puhelimella alla) on laatikon voimakuvio`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1755 (tee vasta sen jälkeen)

### 14. fy4-8 [ristiriita]

- **Vika:** Teksti sanoo "vasemmalla … oikealla", mutta puhelimella paneelit ovat päällekkäin.
- **Korjaus:** Lisätään "(puhelimella alla)".
- fi: `content/fi/FY4/fy4-8/inquiry.json:130`: `oikealla vaunun energiat` → `oikealla (puhelimella alla) vaunun energiat`
- en: `content/en/FY4/fy4-8/inquiry.json:130`: `on the right the energies` → `on the right (below on a phone) the energies`
- fi-easy: `content/fi-easy/FY4/fy4-8/inquiry.json:130`: `Oikealla ovat vaunun energiat` → `Oikealla (puhelimella alla) ovat vaunun energiat`
- **Avoin PR:** ei

### 15. fy4-9 [FYSIIKKA]

- **Vika:** "Muuttuvan voiman suurin itseisarvo on aina keskimääräisen voiman suuruutta suurempi." Ei päde aina (vakiovoima: yhtä suuri).
- **Korjaus:** "vähintään yhtä suuri".
- fi: `content/fi/FY4/fy4-9/lesson.md:197`: `on aina keskimääräisen voiman suuruutta suurempi` → `on aina vähintään yhtä suuri kuin keskimääräisen voiman suuruus`
- en: `content/en/FY4/fy4-9/lesson.md:197`: `is always larger than the magnitude of the average force` → `is always at least as large as the magnitude of the average force`
- fi-easy: `content/fi-easy/FY4/fy4-9/lesson.md:197`: `on aina keskimääräisen voiman suuruutta suurempi` → `on aina vähintään yhtä suuri kuin keskimääräisen voiman suuruus`
- **Avoin PR:** ei

### 16. fy4-11 [FYSIIKKA]

- **Vika:** Lukkiutumaton jarrutus: kitka on suurimmillaan lepokitkaa. Kurssilla μ on liukukitkakerroin ja μ₀ lepokitkakerroin (fy4-6, fy5-4), mutta luku ja käsitekortti kirjoittavat μ.
- **Korjaus:** Käytetään merkintää μ₀ ja sovittuja termejä luvussa ja korteissa.
- fi: `content/fi/FY4/fy4-11/lesson.md:221`: `kitka on $F_\mu = \mu N$, jossa $\mu$ on renkaiden ja tien välinen kitkakerroin` → `kitka on täysin kehittynyt lepokitka eli lähtökitka $F_{\mu 0} = \mu_0 N$, jossa $\mu_0$ on renkaiden ja tien välinen lepokitkakerroin`
- en: `content/en/FY4/fy4-11/lesson.md:223`: `the friction is $F_\mu = \mu N$, where $\mu$ is the coefficient of friction` → `the friction is the maximum static friction $F_{\mu 0} = \mu_0 N$, where $\mu_0$ is the coefficient of static friction`
- fi-easy: `content/fi-easy/FY4/fy4-11/lesson.md:221`: `kitka on $F_\mu = \mu N$. Tässä $\mu$ on renkaiden ja tien välinen kitkakerroin` → `kitka on täysin kehittynyt lepokitka eli lähtökitka $F_{\mu 0} = \mu_0 N$. Tässä $\mu_0$ on renkaiden ja tien välinen lepokitkakerroin`
- fi: `content/fi/FY4/fy4-11/lesson.md:221`: `$\mu mg = ma$` → `$\mu_0 mg = ma$`
- en: `content/en/FY4/fy4-11/lesson.md:223`: `$\mu mg = ma$` → `$\mu_0 mg = ma$`
- fi-easy: `content/fi-easy/FY4/fy4-11/lesson.md:221`: `$\mu mg = ma$` → `$\mu_0 mg = ma$`
- fi: `content/fi/FY4/fy4-11/lesson.md:223, 344`: `a = \mu g` → `a = \mu_0 g`
- en: `content/en/FY4/fy4-11/lesson.md:225, 344`: `a = \mu g` → `a = \mu_0 g`
- fi-easy: `content/fi-easy/FY4/fy4-11/lesson.md:223, 344`: `a = \mu g` → `a = \mu_0 g`
- fi: `content/fi/FY4/fy4-11/lesson.md:225`: `missä $\mu$ on kitkakerroin` → `missä $\mu_0$ on lepokitkakerroin`
- en: `content/en/FY4/fy4-11/lesson.md:223, 227`: `where $\mu$ is the coefficient of friction` → `where $\mu_0$ is the coefficient of static friction`
- fi-easy: `content/fi-easy/FY4/fy4-11/lesson.md:225`: `missä $\mu$ on kitkakerroin` → `missä $\mu_0$ on lepokitkakerroin`
- fi: `content/fi/FY4/fy4-11/lesson.md:225`: `vastaa kitkakerrointa` → `vastaa lepokitkakerrointa`
- en: `content/en/FY4/fy4-11/lesson.md:227`: `corresponds to a coefficient of friction of` → `corresponds to a coefficient of static friction of`
- fi-easy: `content/fi-easy/FY4/fy4-11/lesson.md:225`: `vastaa kitkakerrointa` → `vastaa lepokitkakerrointa`
- `kortit/fy4.json:674`: `renkaiden ja tien välinen kitkakerroin.` → `renkaiden ja tien välinen lepokitkakerroin.`
- `kortit/fy4.json:675`: `a = \\mu g` → `a = \\mu_0 g`
- `kortit/fy4.json:676`: `a on myy kertaa g` → `a on myy nolla kertaa g`
- `kortit/en/fy4.json:674`: `the coefficient of friction between tyres and road` → `the coefficient of static friction between tyres and road`
- `kortit/en/fy4.json:675`: `a = \\mu g` → `a = \\mu_0 g`
- `kortit/en/fy4.json:676`: `a equals mu times g` → `a equals mu zero times g`
- **Avoin PR:** ei

### 17. fy4-11 [ristiriita]

- **Vika:** Koodikommentit väärin: 70,7 (laskettu 70,64 → 70,6) ja 41,8 (laskettu 40,69 → 40,7). Ei näy oppilaalle.
- **Korjaus:** Korjataan kommentit.
- `lessons/FY4/fy4-11/lesson-answers.py:25`: `24,6 m / 70,7 m` → `24,6 m / 70,6 m`
- `lessons/FY4/fy4-11/lesson-answers.py:36`: `41,8 /` → `40,7 /`
- **Avoin PR:** ei

### 18. fy4-11 [ristiriita]

- **Vika:** "41 km/h" annetaan ennen kuin oppilas lukee arvon taulukosta (luku itse on oikein: 40,7).
- **Korjaus:** Matala; pedagoginen. Ks. avoin kysymys 6.
- fi: `content/fi/FY4/fy4-11/inquiry.json:91, 95, 99, 103` (+4 muuta): nyt `41\\,\\text{km/h}`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1755 (tee vasta sen jälkeen)

### 19. fy4-12 [ristiriita]

- **Vika:** Tapaus 5 (juoksija ja bussi) piirretään autona ja pyöräilijänä.
- **Korjaus:** Piirretään bussi ja juoksija (sim.js).
- `assets/sims/fy4/fy4-12/sim.js:121`: nyt `if (who === 'A') carShape(`
- Kuva: `docs/audits/2026-12-18-sim-grafiikka-fy4b/fy4-12-ennen-jalkeen.png`
- **Avoin PR:** ei

### 20. fy4-13 [kieli]

- **Vika:** "eri kappaleisiin mutta kuuluvat eri vuorovaikutuksiin": "mutta" on väärä sidesana. fi-easy on jo oikein.
- **Korjaus:** "ja".
- fi: `content/fi/FY4/fy4-13/exit-ticket.json:4`: `eri kappaleisiin mutta kuuluvat` → `eri kappaleisiin ja kuuluvat`
- en: `content/en/FY4/fy4-13/exit-ticket.json:4`: `different bodies but belong to` → `different bodies and belong to`
- **Avoin PR:** ei

### 21. fy4-14 [FYSIIKKA]

- **Vika:** "nopeus on kymmenesosa": 5,5 m/s on noin 1/9 rajanopeudesta (64 kg: noin 49 m/s).
- **Korjaus:** Lisätään "noin" (suuruusluokka) tai "yhdeksäsosa".
- fi: `content/fi/FY4/fy4-14/inquiry.json:513`: `vaikka nopeus on kymmenesosa` → `vaikka nopeus on vain noin yhdeksäsosa`
- en: `content/en/FY4/fy4-14/inquiry.json:513`: `although the speed is a tenth of it` → `although the speed is only about a ninth of it`
- fi-easy: `content/fi-easy/FY4/fy4-14/inquiry.json:513`: `Nopeus on kuitenkin kymmenesosa siitä` → `Nopeus on kuitenkin vain noin yhdeksäsosa siitä`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1755 (tee vasta sen jälkeen)

### 22. fy4-17 [FYSIIKKA]

- **Vika:** "Kappale, joka on kevyempi kuin neste, nousee." Ratkaisee tiheys, ei massa.
- **Korjaus:** "jonka tiheys on pienempi".
- fi: `content/fi/FY4/fy4-17/lesson.md:193`: `tiheämpi kuin neste uppoaa ja kevyempi nousee` → `tiheämpi kuin neste uppoaa ja harvempi nousee`
- fi-easy: `content/fi-easy/FY4/fy4-17/lesson.md:193`: `Kappale, joka on kevyempi kuin neste, nousee.` → `Kappale, jonka tiheys on pienempi kuin nesteen, nousee.`
- en: `content/en/FY4/fy4-17/lesson.md:193`: `a lighter one rises` → `a less dense one rises`
- **Avoin PR:** #1755 muuttaa samaa riviä mutta ei korjaa tätä

### 23. fy4-17 [grafiikka/käyttöliittymä]

- **Vika:** Nopeusnuolta ei rajata, joten se menee altaan pohjan läpi.
- **Korjaus:** Rajataan nuolen pituus altaaseen (sim.js).
- `assets/sims/fy4/fy4-17/sim.js:184`: nyt `v * 100 * TK.px * 0.6`
- Kuva: `docs/audits/2026-12-18-sim-grafiikka-fy4b/fy4-17-ennen-jalkeen.png`
- **Avoin PR:** ei


## FY5

### 24. fy5-1 [FYSIIKKA]

- **Vika:** "Kaikki kulmat 0°–180° kiertävät": 0°:ssa ja 180°:ssa momentti on nolla.
- **Korjaus:** "0°:n ja 180°:n välissä olevat".
- fi: `content/fi/FY5/fy5-1/inquiry.json:108`: `Kaikki kulmat $0^\\circ$–$180^\\circ$ kiertävät` → `Kaikki kulmat väliltä $0^\\circ$–$180^\\circ$ (päätepisteitä lukuun ottamatta) kiertävät`
- en: `content/en/FY5/fy5-1/inquiry.json:108`: `All angles $0^\\circ$–$180^\\circ$ turn` → `All angles between $0^\\circ$ and $180^\\circ$, not including the end points, turn`
- fi-easy: `content/fi-easy/FY5/fy5-1/inquiry.json:108`: `Kaikki kulmat $0^\\circ$–$180^\\circ$ kiertävät` → `Kulmat, jotka ovat suurempia kuin $0^\\circ$ ja pienempiä kuin $180^\\circ$, kiertävät`
- **Avoin PR:** **#1756 korjaa** (poista listalta, kun yhdistetty)

### 25. fy5-1 [FYSIIKKA]

- **Vika:** "Lauseke Fd cos α vastaisi voiman … komponenttia": Fd cos α ei ole voiman komponentti (komponentti on F cos α).
- **Korjaus:** Korjataan lause.
- fi: `content/fi/FY5/fy5-1/inquiry.json:321`: `Lauseke $Fd\\cos\\alpha$ vastaisi voiman varren suuntaista komponenttia` → `Lausekkeessa $Fd\\cos\\alpha$ on käytetty voiman varren suuntaista komponenttia $F\\cos\\alpha$`
- en: `content/en/FY5/fy5-1/inquiry.json:321`: `The expression $Fd\\cos\\alpha$ would correspond to the component along the arm` → `The expression $Fd\\cos\\alpha$ uses the component of the force along the arm, $F\\cos\\alpha$`
- fi-easy: `content/fi-easy/FY5/fy5-1/inquiry.json:321`: `Lauseke $Fd\\cos\\alpha$ vastaisi voiman varren suuntaista komponenttia` → `Lausekkeessa $Fd\\cos\\alpha$ on käytetty voiman varren suuntaista komponenttia $F\\cos\\alpha$`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1756 (tee vasta sen jälkeen)

### 26. fy5-3 [kieli]

- **Vika:** en: "points to the side of the centre of the circle".
- **Korjaus:** "points towards the centre".
- en: `content/en/FY5/fy5-3/lesson.md:43`: `points to the side of the centre of the circle` → `points towards the centre of the circle`
- **Avoin PR:** ei

### 28. fy5-6 [FYSIIKKA]

- **Vika:** "lähes neljä kertaa liian suuri": 30,8 : 7,66 = 4,02, siis hieman yli neljä.
- **Korjaus:** "noin neljä kertaa".
- en: `content/en/FY5/fy5-6/inquiry.json:390`: `almost four times the correct speed` → `about four times the correct speed`
- fi-easy: `content/fi-easy/FY5/fy5-6/inquiry.json:390`: `lähes neljä kertaa liian suuri` → `noin neljä kertaa liian suuri`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1756 (tee vasta sen jälkeen)

### 29. fy5-8 [FYSIIKKA]

- **Vika:** "työ on … välissä oleva kolmio": työ on kolmion pinta-ala.
- **Korjaus:** Lisätään "pinta-ala".
- fi: `content/fi/FY5/fy5-8/lesson.md:185`: `väliin jäävä kolmio, jonka kanta` → `väliin jäävän kolmion pinta-ala. Kolmion kanta`
- en: `content/en/FY5/fy5-8/lesson.md:185`: `the work is the triangle between` → `the work is the area of the triangle between`
- fi-easy: `content/fi-easy/FY5/fy5-8/lesson.md:185`: `välissä oleva kolmio. Sen kanta` → `välisen kolmion pinta-ala. Kolmion kanta`
- **Avoin PR:** ei

### 31. fy5-10 [FYSIIKKA]

- **Vika:** Kuvan aria: "Rintaman takana naru on levossa". Levossa on osa, johon aalto ei ole vielä ehtinyt (edellä).
- **Korjaus:** "edellä".
- fi: `content/fi/FY5/fy5-10/lesson.md:48`: `Rintaman takana naru on levossa` → `Rintaman edellä naru on levossa`
- en: `content/en/FY5/fy5-10/lesson.md:48`: `Behind the front the rope is at rest` → `Ahead of the front the rope is at rest`
- fi-easy: `content/fi-easy/FY5/fy5-10/lesson.md:48`: `Rintaman takana naru on levossa` → `Rintaman edellä naru on levossa`
- **Avoin PR:** ei

### 32. fy5-11 [ristiriita]

- **Vika:** Simulaation luku näyttää leviämiskulman kokonaislukuna (9°, 18°), teksti sanoo 8,7° ja 17,6°.
- **Korjaus:** sim.js: `tx(theta, 1)`.
- `assets/sims/fy5/fy5-11/sim.js:106`: `th: tx(theta, 0)` → `th: tx(theta, 1)`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-11-ennen-jalkeen.png`
- **Avoin PR:** ei

### 33. fy5-11 [grafiikka/käyttöliittymä]

- **Vika:** Selite "… Altaassa aalto tulee vasemmalta" näkyy kaikissa tilanteissa, myös köydellä ja seinällä.
- **Korjaus:** Selite tilanteen mukaan (sim.js + lang).
- `assets/sims/fy5/fy5-11/sim.js:73`: nyt `p.createP(__('selite'))`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy5/fy5-11-ennen-jalkeen.png`
- **Ehdotetut selitteet** (hyväksyttävä erikseen; `lang/`-muutos yksinään):
  - `selite_koysi` (köysi): fi "Nuoli näyttää pulssin kulkusuunnan." · en "The arrow shows the direction in which the pulse travels." · fi-easy "Nuoli näyttää, mihin suuntaan pulssi kulkee."
  - `selite_seina` (aallot ja seinä): fi "Sininen: tuleva aalto, vihreä: heijastunut aalto." · en "Blue: incoming wave, green: reflected wave." · fi-easy sama kuin fi.
  - `selite_allas` (rako ja este): fi "Aalto tulee altaaseen vasemmalta." · en "The wave enters the basin from the left." · fi-easy "Aalto tulee altaaseen vasemmalta."
- **Avoin PR:** ei

### 34. fy5-11 [ristiriita]

- **Vika:** Koodikommentti "30 %" (laskettu 32,6 %). Ei näy oppilaalle.
- **Korjaus:** Korjataan kommentti.
- `lessons/FY5/fy5-11/lesson-answers.py:50`: `84 %, 71 %, 30 %` → `84 %, 71 %, 33 %`
- **Avoin PR:** ei

### 35. fy5-12 [FYSIIKKA]

- **Vika:** "senttimetreistä kymmeniin metreihin": kuuloalueella λ = 343/20 000 … 343/20 = 1,7 cm … 17 m.
- **Korjaus:** Annetaan yläraja 17 m.
- fi: `content/fi/FY5/fy5-12/inquiry.json:39`: `senttimetreistä kymmeniin metreihin` → `parista senttimetristä noin $17\\,\\text{m}$:iin`
- en: `content/en/FY5/fy5-12/inquiry.json:39`: `from centimetres to tens of metres` → `from a couple of centimetres to about $17\\,\\text{m}$`
- fi-easy: `content/fi-easy/FY5/fy5-12/inquiry.json:39`: `senttimetreistä kymmeniin metreihin` → `parista senttimetristä noin $17\\,\\text{m}$:iin`
- **Avoin PR:** ei


## FY6

### 37. fy6-1 [FYSIIKKA]

- **Vika:** "alkavat liikkua … yhtä aikaa": muutos etenee äärellisellä nopeudella.
- **Korjaus:** "lähes yhtä aikaa".
- fi: `content/fi/FY6/fy6-1/lesson.md:220`: `kaikkialla piirissä yhtä aikaa` → `kaikkialla piirissä lähes yhtä aikaa`
- en: `content/en/FY6/fy6-1/lesson.md:218`: `at the same time` → `almost at the same time`
- fi-easy: `content/fi-easy/FY6/fy6-1/lesson.md:220`: `kaikkialla piirissä yhtä aikaa` → `kaikkialla piirissä lähes yhtä aikaa`
- **Avoin PR:** **#1766 korjaa** (poista listalta, kun yhdistetty)

### 38. fy6-3 [kieli]

- **Vika:** "kaksi kertaa pidempi johdin, kaksinkertainen resistanssi" ei ole lause.
- **Korjaus:** Kokonainen lause.
- fi: `content/fi/FY6/fy6-3/inquiry.json:482`: `kaksi kertaa pidempi johdin, kaksinkertainen resistanssi` → `kaksi kertaa pidemmällä johtimella on kaksinkertainen resistanssi`
- fi-easy: `content/fi-easy/FY6/fy6-3/inquiry.json:482`: `kaksi kertaa pidempi johdin, kaksinkertainen resistanssi` → `kaksi kertaa pidemmällä johtimella on kaksinkertainen resistanssi`
- **Avoin PR:** ei

### 39. fy6-4 [FYSIIKKA]

- **Vika:** "aina yli 100 Ω": kuvaaja alkaa R2 = 0:sta, jolloin arvo on tasan 100 Ω.
- **Korjaus:** "vähintään".
- fi: `content/fi/FY6/fy6-4/lesson.md:103`: `aina yli` → `aina vähintään`
- en: `content/en/FY6/fy6-4/lesson.md:103`: `always over` → `always at least`
- fi-easy: `content/fi-easy/FY6/fy6-4/lesson.md:103`: `aina yli` → `aina vähintään`
- **Avoin PR:** ei

### 40. fy6-4 [kieli]

- **Vika:** "suurempi kuin pienempi vastuksista" on kömpelö.
- **Korjaus:** "suurempi kuin pienemmän vastuksen resistanssi".
- fi: `content/fi/FY6/fy6-4/inquiry.json:201`: `suurempi kuin pienempi vastuksista` → `suurempi kuin pienemmän vastuksen resistanssi`
- fi-easy: `content/fi-easy/FY6/fy6-4/inquiry.json:201`: `suurempi kuin pienempi vastuksista` → `suurempi kuin pienemmän vastuksen resistanssi`
- **Avoin PR:** ei

### 41. fy6-6 [kieli]

- **Vika:** "Oikeassa lasissa" sekoittuu "oikea/vasen"-merkitykseen.
- **Korjaus:** "Todellisessa lasissa".
- fi: `content/fi/FY6/fy6-6/inquiry.json:110`: `Oikeassa lasissa` → `Todellisessa lasissa`
- fi-easy: `content/fi-easy/FY6/fy6-6/inquiry.json:110`: `Oikeassa lasissa` → `Todellisessa lasissa`
- **Avoin PR:** ei

### 42. fy6-6 [FYSIIKKA]

- **Vika:** Leivänpaahtimen 59 Ω ja 3,9 A ilman jännitettä (230² : 900 = 58,8; 900 : 230 = 3,91).
- **Korjaus:** Lisätään jännite.
- fi: `content/fi/FY6/fy6-6/lesson.md:89`: `jonka teho on $900\,\text{W}$, vastuslangan` → `jonka teho on $230\,\text{V}$:n jännitteellä $900\,\text{W}$, vastuslangan`
- en: `content/en/FY6/fy6-6/lesson.md:89`: `In a toaster with a power of $900\,\text{W}$,` → `In a toaster with a power of $900\,\text{W}$ at $230\,\text{V}$,`
- fi-easy: `content/fi-easy/FY6/fy6-6/lesson.md:89`: `Paahtimen teho on $900\,\text{W}$.` → `Paahtimen teho on $900\,\text{W}$, kun jännite on $230\,\text{V}$.`
- **Avoin PR:** ei

### 43. fy6-9 [kieli]

- **Vika:** "laturi ja kenno ovat kytketty".
- **Korjaus:** "on kytketty".
- fi: `content/fi/FY6/fy6-9/inquiry.json:97`: `laturi ja kenno ovat kytketty` → `laturi ja kenno on kytketty`
- **Avoin PR:** ei

### 44. fy6-9 [FYSIIKKA]

- **Vika:** "noin 15 %": (14,0 − 12,4)/0,35 = 4,57 A on 14 % suurempi kuin 4,0 A.
- **Korjaus:** "noin 14 %".
- fi: `content/fi/FY6/fy6-9/inquiry.json:320`: `noin $15\\,\\%$` → `noin $14\\,\\%$`
- en: `content/en/FY6/fy6-9/inquiry.json:320`: `$15\\,\\%$` → `$14\\,\\%$`
- fi-easy: `content/fi-easy/FY6/fy6-9/inquiry.json:320`: `$15\\,\\%$` → `$14\\,\\%$`
- **Avoin PR:** ei

### 45. fy6-10 [FYSIIKKA]

- **Vika:** Alkukysymys: "vaikka seinässä ei ole sähkövarausta?" (myös inquiry.json:n kysymys): neutraalissakin seinässä on varauksia.
- **Korjaus:** "ei ole varautunut".
- fi: `content/fi/FY6/fy6-10/lesson.md:3`: `seinässä ei ole sähkövarausta` → `seinä ei ole varautunut`
- en: `content/en/FY6/fy6-10/lesson.md:3`: `the wall has no electric charge` → `the wall is not charged`
- fi-easy: `content/fi-easy/FY6/fy6-10/lesson.md:3`: `seinässä ei ole sähkövarausta` → `seinä ei ole varautunut`
- fi: `content/fi/FY6/fy6-10/inquiry.json:19`: `seinään, jossa ei ole sähkövarausta?` → `seinään, joka ei ole varautunut?`
- en: `content/en/FY6/fy6-10/inquiry.json:19`: `a wall that has no electric charge?` → `a wall that is not charged?`
- fi-easy: `content/fi-easy/FY6/fy6-10/inquiry.json:19`: `seinään, jossa ei ole sähkövarausta?` → `seinään, joka ei ole varautunut?`
- **Avoin PR:** ei

### 47. fy6-10 [FYSIIKKA]

- **Vika:** Mallivastaus "Kun q₂ muutettiin negatiiviseksi, voiman suuruus pysyi samana" pätee vain, jos varauksen itseisarvo ei muutu.
- **Korjaus:** Lisätään ehto.
- fi: `content/fi/FY6/fy6-10/inquiry.json:257`: `muutettiin negatiiviseksi` → `muutettiin yhtä suureksi negatiiviseksi varaukseksi`
- en: `content/en/FY6/fy6-10/inquiry.json:257`: `was changed to negative` → `was changed to a negative charge of the same magnitude`
- fi-easy: `content/fi-easy/FY6/fy6-10/inquiry.json:257`: `muutettiin negatiiviseksi` → `muutettiin yhtä suureksi negatiiviseksi varaukseksi`
- **Avoin PR:** ei

### 48. fy6-11 [FYSIIKKA]

- **Vika:** "ukkospilven alla … jopa kymmeniä kilovoltteja metriä kohti": maan pinnalla noin 5–20 kV/m.
- **Korjaus:** "noin kymmenen kilovolttia metriä kohti".
- fi: `content/fi/FY6/fy6-11/lesson.md:100`: `jopa kymmeniä kilovoltteja` → `jopa noin kymmenen kilovolttia`
- en: `content/en/FY6/fy6-11/lesson.md:100`: `tens of kilovolts` → `about ten kilovolts`
- fi-easy: `content/fi-easy/FY6/fy6-11/lesson.md:100`: `jopa kymmeniä kilovoltteja` → `jopa noin kymmenen kilovolttia`
- **Avoin PR:** ei

### 49. fy6-11 [FYSIIKKA]

- **Vika:** Tehtävänannossa elektroni "on levossa" levyjen välissä, vaikka siihen kohdistuu voima.
- **Korjaus:** Sanotaan, että elektroni vapautetaan levosta.
- fi: `content/fi/FY6/fy6-11/inquiry.json:488`: `Elektroni on levossa kahden` → `Elektroni vapautetaan levosta kahden`
- en: `content/en/FY6/fy6-11/inquiry.json:488`: `An electron is at rest between` → `An electron is released from rest between`
- fi-easy: `content/fi-easy/FY6/fy6-11/inquiry.json:488`: `Elektroni on levossa kahden` → `Elektroni päästetään levosta kahden`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1766 (tee vasta sen jälkeen)

### 50. fy6-13 [FYSIIKKA]

- **Vika:** "Kondensaattoriin siirtyy noin 2 W, lataus kestää vähintään 3,4 s": teho ei siirry, ja vähimmäisaika vaatii tehon ylärajan.
- **Korjaus:** "enintään". Arvo 3,4 s säilytetään, koska seuraava "yli kolmetuhatta kertaa" nojaa siihen.
- fi: `content/fi/FY6/fy6-13/lesson.md:239`: `Jos kondensaattoriin siirtyy noin $2\,\text{W}$,` → `Jos kondensaattoria ladataan enintään noin $2\,\text{W}$:n teholla,`
- en: `content/en/FY6/fy6-13/lesson.md:237`: `If about $2\,\text{W}$ is transferred to the capacitor,` → `If the capacitor is charged with a power of at most about $2\,\text{W}$,`
- fi-easy: `content/fi-easy/FY6/fy6-13/lesson.md:239`: `Oletetaan, että kondensaattoriin siirtyy noin $2\,\text{W}$.` → `Oletetaan, että kondensaattoria ladataan enintään noin $2\,\text{W}$:n teholla.`
- **Avoin PR:** ei

### 51. fy6-14 [grafiikka/käyttöliittymä]

- **Vika:** Selite "Oranssi suorakulmio: aurinkokennon teho" näkyy myös LED-piirissä.
- **Korjaus:** Selite piirin mukaan (sim.js + lang).
- `assets/sims/fy6/fy6-14/sim.js:63`: nyt `__('selite')`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy6/fy6-14-ennen-jalkeen.png`
- **Ehdotetut selitteet** (hyväksyttävä erikseen; `lang/`-muutos yksinään):
  - `selite_led`: fi "Violetti nuoli: sähkövirran suunta." · en "Purple arrow: direction of the electric current." · fi-easy "Violetti nuoli: virran suunta."
  - `selite_kenno`: nykyinen `selite` sellaisenaan kaikilla kolmella kielellä ("Violetti nuoli: … Oranssi suorakulmio: …").
- **Avoin PR:** ei


## FY7

### 52. fy7-1 [grafiikka/käyttöliittymä]

- **Vika:** Kompassin raahaus puhelimella: pt() skaalaa y:n `p.height`-arvolla (puhelimella skaalattu korkeus), vaikka piirroksen korkeus on 400.
- **Korjaus:** `p.height` → piirroskorkeus `H` (luettu koodista, ei ajettu).
- `assets/sims/fy7/fy7-1/sim.js:57`: `/ b.height * p.height` → `/ b.height * H`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy7/fy7-1-ennen-jalkeen.png`
- **Avoin PR:** ei

### 53. fy7-4 [FYSIIKKA]

- **Vika:** "kela ei liikkuisi": voiman puuttuminen ei tarkoita liikkumattomuutta.
- **Korjaus:** "nettovoimaa ei olisi".
- fi: `content/fi/FY7/fy7-4/inquiry.json:363`: `kela ei liikkuisi` → `kelaan ei kohdistuisi kokonaisvoimaa`
- en: `content/en/FY7/fy7-4/inquiry.json:363`: `the coil would not move` → `there would be no net force on the coil`
- fi-easy: `content/fi-easy/FY7/fy7-4/inquiry.json:363`: `kela ei liikkuisi` → `kelaan ei kohdistuisi kokonaisvoimaa`
- **Avoin PR:** ei

### 54. fy7-4 [kieli]

- **Vika:** "Tänään tällä kentällä selitetään" on kömpelö (en on jo sujuva).
- **Korjaus:** "tämän kentän avulla".
- fi: `content/fi/FY7/fy7-4/inquiry.json:31`: `Tänään tällä kentällä` → `Tänään tämän kentän avulla`
- fi-easy: `content/fi-easy/FY7/fy7-4/inquiry.json:31`: `Tänään tällä kentällä` → `Tänään tämän kentän avulla`
- **Avoin PR:** ei

### 55. fy7-5 [grafiikka/käyttöliittymä]

- **Vika:** Kenttäalueen sävy vaihtelee (reunat tummemmat), vaikka kenttä on homogeeninen.
- **Korjaus:** Tasoitetaan vain sim.js:106 (pystysuunta) ja 108 (reunavarjostus) (avoin kysymys 2).
- `assets/sims/fy7/fy7-5/sim.js:106`: nyt `fg.addColorStop(0, fc(0.34))`
- `assets/sims/fy7/fy7-5/sim.js:108`: nyt `eg.addColorStop(0, 'rgba(43,138,62,0.13)')`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy7/fy7-5-ennen-jalkeen.png`
- **Avoin PR:** ei

### 56. fy7-5 [FYSIIKKA]

- **Vika:** "muutosnopeus ΔΦ : Δt ja jännite e = −N·ΔΦ : Δt ovat nolla" huipun kohdalla: erotusosamäärä on keskimääräinen arvo, hetkellinen arvo on tangentin kulmakerroin.
- **Korjaus:** Jätetään erotusosamäärä pois (avoin kysymys 3).
- fi: `content/fi/FY7/fy7-5/exit-ticket.json:8`: `joten vuon muutosnopeus $\\Delta\\Phi : \\Delta t$ ja jännite $e = -N \\cdot \\Delta\\Phi : \\Delta t$ ovat nolla` → `joten vuon muutosnopeus sillä hetkellä ja siksi myös jännite ovat nolla`
- en: `content/en/FY7/fy7-5/exit-ticket.json:8`: `so the rate of change of flux $\\Delta\\Phi : \\Delta t$ and the voltage $e = -N \\cdot \\Delta\\Phi : \\Delta t$ are zero` → `so the rate of change of flux at that moment, and therefore also the voltage, are zero`
- fi-easy: `content/fi-easy/FY7/fy7-5/exit-ticket.json:8`: `Silloin vuon muutosnopeus $\\Delta\\Phi : \\Delta t$ ja jännite $e = -N \\cdot \\Delta\\Phi : \\Delta t$ ovat nolla` → `Silloin vuon muutosnopeus sillä hetkellä on nolla. Siksi myös jännite on nolla`
- **Avoin PR:** ei

### 57. fy7-6 [FYSIIKKA]

- **Vika:** "mgh = ½mv² + Q" ilman ehtoa, että ilmanvastus jätetään huomiotta.
- **Korjaus:** Lisätään ehto kaavaa edeltävään lauseeseen.
- fi: `content/fi/FY7/fy7-6/lesson.md:94`: `putken sisäenergiaksi $Q$:` → `putken sisäenergiaksi $Q$ (ilmanvastus jätetään huomiotta):`
- en: `content/en/FY7/fy7-6/lesson.md:93`: `into internal energy $Q$ of the tube:` → `into internal energy $Q$ of the tube (air resistance is ignored):`
- fi-easy: `content/fi-easy/FY7/fy7-6/lesson.md:119`: `putken sisäenergiaksi $Q$:` → `putken sisäenergiaksi $Q$. Ilmanvastus jätetään huomiotta:`
- **Avoin PR:** ei

### 58. fy7-6 [FYSIIKKA]

- **Vika:** "putken seinän läpi kulkeva vuo": induktion kannalta ratkaisee putken poikkileikkauksen läpi kulkeva vuo.
- **Korjaus:** "poikkileikkauksen läpi".
- fi: `content/fi/FY7/fy7-6/lesson.md:46`: `putken seinän läpi` → `putken poikkileikkauksen läpi`
- en: `content/en/FY7/fy7-6/lesson.md:46`: `through the wall` → `through the cross-section`
- fi-easy: `content/fi-easy/FY7/fy7-6/lesson.md:58`: `putken seinän läpi` → `putken poikkileikkauksen läpi`
- fi: `content/fi/FY7/fy7-6/inquiry.json:58`: `putken seinän läpi kulkevaa vuota` → `putken poikkileikkauksen läpi kulkevaa vuota`
- en: `content/en/FY7/fy7-6/inquiry.json:58`: `the flux through the wall of the tube` → `the flux through the cross-section of the tube`
- fi-easy: `content/fi-easy/FY7/fy7-6/inquiry.json:58`: `putken seinän läpi kulkevaa vuota` → `putken poikkileikkauksen läpi kulkevaa vuota`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1339 (tee vasta sen jälkeen)

### 59. fy7-9 [FYSIIKKA]

- **Vika:** "koska c = fλ on kaikille sama": sama on nopeus.
- **Korjaus:** Lisätään "nopeus".
- fi: `content/fi/FY7/fy7-9/exit-ticket.json:4`: `koska $c = f` → `koska nopeus $c = f`
- en: `content/en/FY7/fy7-9/exit-ticket.json:4`: `because $c = f` → `because the speed $c = f`
- fi-easy: `content/fi-easy/FY7/fy7-9/exit-ticket.json:4`: `koska $c = f` → `koska nopeus $c = f`
- **Avoin PR:** ei

### 60. fy7-10 [FYSIIKKA]

- **Vika:** "Mitä suurempi on taitekertoimien ero": taittumisen ratkaisee suhde n₂ : n₁.
- **Korjaus:** Puhutaan suhteesta.
- fi: `content/fi/FY7/fy7-10/lesson.md:51`: `Mitä suurempi on taitekertoimien ero` → `Mitä enemmän taitekertoimien suhde poikkeaa ykkösestä`
- en: `content/en/FY7/fy7-10/lesson.md:51`: `The greater the difference between the refractive indices` → `The further the ratio of the refractive indices is from one`
- fi-easy: `content/fi-easy/FY7/fy7-10/lesson.md:75`: `Mitä suurempi on taitekertoimien ero` → `Mitä enemmän taitekertoimien suhde eroaa ykkösestä`
- **Avoin PR:** ei

### 61. fy7-10 [kieli]

- **Vika:** Irtopiste `$$`-kaavan jälkeen kaikilla kolmella kielellä (rivit 293, 368, 426).
- **Korjaus:** Poistetaan piste.
- fi: `content/fi/FY7/fy7-10/inquiry.json:293, 368, 426`: `$$.` → `$$`
- en: `content/en/FY7/fy7-10/inquiry.json:293, 368, 426`: `$$.` → `$$`
- fi-easy: `content/fi-easy/FY7/fy7-10/inquiry.json:293, 368, 426`: `$$.` → `$$`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1339 (tee vasta sen jälkeen)

### 62. fy7-11 [kieli]

- **Vika:** fi-easy: "sivusateenkaareksi", muualla "sivukaari".
- **Korjaus:** Yhtenäistetään.
- fi-easy: `content/fi-easy/FY7/fy7-11/inquiry.json:18`: `sivusateenkaareksi` → `sivukaareksi`
- **Avoin PR:** ei

### 63. fy7-13 [kieli]

- **Vika:** en: "foil" (kalvo optiikassa).
- **Korjaus:** "film".
- en: `content/en/FY7/fy7-13/inquiry.json:27`: `foil` → `film`
- **Avoin PR:** ei

### 64. fy7-14 [kieli]

- **Vika:** en aria alkaa "Formula picture".
- **Korjaus:** "Schematic diagram".
- en: `content/en/FY7/fy7-14/lesson.md:43`: `Formula picture` → `Schematic diagram`
- **Avoin PR:** ei

### 65. fy7-15 [ristiriita]

- **Vika:** Säde piirretään heikkona, vaikka intensiteetti on nolla (B 501: vanha sääntö).
- **Korjaus:** Ei sädettä, kun I ≈ 0 (cos² 90° ei ole liukuluvuilla tasan 0; wave() ohittaa jo nollan) (avoin kysymys 1).
- `assets/sims/fy7/fy7-15/sim.js:82`: `const al = 60 + 195 * Math.min(1, I / 50);` → `const al = I < 0.05 ? 0 : 60 + 195 * Math.min(1, I / 50);`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy7/fy7-15-ennen-jalkeen.png`
- **Avoin PR:** ei


## FY8

### 66. fy8-1 [FYSIIKKA]

- **Vika:** "Jos hf > W, elektroni irtoaa": kaikki fotonit eivät irrota elektronia, ja raja on hf ≥ W.
- **Korjaus:** "voi irrota".
- fi: `content/fi/FY8/fy8-1/lesson.md:36`: `elektroni irtoaa` → `elektroni voi irrota`
- en: `content/en/FY8/fy8-1/lesson.md:36`: `electron is released` → `electron can be released`
- fi-easy: `content/fi-easy/FY8/fy8-1/lesson.md:36`: `elektroni irtoaa` → `elektroni voi irrota`
- **Avoin PR:** ei

### 67. fy8-2 [FYSIIKKA]

- **Vika:** "lämpönä molekyylin värähtelyihin" / "as heat": värähtelyihin siirtynyt energia ei ole lämpöä (B 504: listalla).
- **Korjaus:** Poistetaan "lämpönä" / " as heat" kaikista paikoista: lesson.md:108 ja 110 (aria), inquiry.json:347, fi-easy figures.json:11 ja en figures.json:11 (jossa lause on myös avaimena).
- fi: `content/fi/FY8/fy8-2/lesson.md:108`: `lämpönä molekyylin` → `molekyylin`
- en: `content/en/FY8/fy8-2/lesson.md:108`: ` as heat to the vibrations` → ` to the vibrations`
- fi-easy: `content/fi-easy/FY8/fy8-2/lesson.md:108, 110`: `osan energiasta lämpönä` → `osan energiasta`
- fi: `content/fi/FY8/fy8-2/lesson.md:110`: `osan energiasta lämpönä` → `osan energiasta`
- en: `content/en/FY8/fy8-2/lesson.md:108, 110`: ` as heat` → ``
- fi: `content/fi/FY8/fy8-2/inquiry.json:347`: `osan energiasta lämpönä` → `osan energiasta`
- en: `content/en/FY8/fy8-2/inquiry.json:347`: ` as heat` → ``
- fi-easy: `content/fi-easy/FY8/fy8-2/inquiry.json:347`: `osan energiasta lämpönä` → `osan energiasta`
- fi-easy: `content/fi-easy/FY8/fy8-2/figures.json:11`: `osan energiasta lämpönä` → `osan energiasta`
- en: `content/en/FY8/fy8-2/figures.json:11`: `osan energiasta lämpönä` → `osan energiasta`
- en: `content/en/FY8/fy8-2/figures.json:11`: ` as heat` → ``
- **Avoin PR:** ei

### 68. fy8-2 [FYSIIKKA]

- **Vika:** "lähetetyn fotonin energian ja lämmön summa".
- **Korjaus:** "sisäenergian lisäyksen".
- fi: `content/fi/FY8/fy8-2/inquiry.json:347`: `energian ja lämmön summa` → `energian ja sisäenergian lisäyksen summa`
- fi-easy: `content/fi-easy/FY8/fy8-2/inquiry.json:347`: `energian ja lämmön summa` → `energian ja sisäenergian lisäyksen summa`
- **Avoin PR:** ei

### 69. fy8-2 [FYSIIKKA]

- **Vika:** "Muut aallonpituudet kulkevat kaasun läpi heikkenemättä": ei päde ionisaatiorajan (vety 91 nm) alapuolella.
- **Korjaus:** Rajataan ionisaatiorajaa pidempiin aallonpituuksiin.
- fi: `content/fi/FY8/fy8-2/inquiry.json:106`: `Muut aallonpituudet kulkevat` → `Muut ionisaatiorajaa ($91\\,\\text{nm}$) pidemmät aallonpituudet kulkevat`
- en: `content/en/FY8/fy8-2/inquiry.json:106`: `The other wavelengths pass` → `The other wavelengths longer than the ionisation limit ($91\\,\\text{nm}$) pass`
- fi-easy: `content/fi-easy/FY8/fy8-2/inquiry.json:106`: `Muut aallonpituudet kulkevat` → `Muut aallonpituudet, jotka ovat pidempiä kuin ionisaatioraja $91\\,\\text{nm}$, kulkevat`
- **Avoin PR:** ei

### 71. fy8-3 [ristiriita]

- **Vika:** sim.js: näkyvän valon raja 750 nm, piirretty kaista päättyy 700 nm:iin.
- **Korjaus:** Raja 750 nm säilyy (kurssi käyttää väliä 380–750 nm, fy7-9); piirretty kaista jatketaan 750 nm:iin (sim.js ZONES).
- `assets/sims/fy8/fy8-3/sim.js:22`: `a: 380, b: 700` → `a: 380, b: 750`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy8/fy8-3-ennen-jalkeen.png`
- **Avoin PR:** ei

### 72. fy8-8 [FYSIIKKA]

- **Vika:** en: "two cells down and to the left" (oikea: kaksi alas, kaksi vasemmalle).
- **Korjaus:** Lisätään "two".
- en: `content/en/FY8/fy8-8/inquiry.json:169`: `two cells down and to the left` → `two cells down and two to the left`
- fi: `content/fi/FY8/fy8-8/inquiry.json:169`: `kaksi ruutua alas ja vasemmalle` → `kaksi ruutua alas ja kaksi vasemmalle`
- **Avoin PR:** ei

### 73. fy8-8 [kieli]

- **Vika:** "elektroninsieppaus" / "elektronisieppauksessa": kirjoitusasu vaihtelee.
- **Korjaus:** Yhtenäistetään: "elektroninsieppaus" myös tiivistelmissä, ratkaisuissa ja kortissa. Kortin `id` (fy8-elektronisieppaus) on pysyvä, sitä ei muuteta.
- fi: `content/fi/FY8/fy8-8/lesson.md:271`: `elektronisieppauksessa` → `elektroninsieppauksessa`
- fi-easy: `content/fi-easy/FY8/fy8-8/lesson.md:273`: `elektronisieppauksessa` → `elektroninsieppauksessa`
- fi: `content/fi/FY8/fy8-8/lesson.md:276`: `Elektronisieppauksessa` → `Elektroninsieppauksessa`
- fi-easy: `content/fi-easy/FY8/fy8-8/lesson.md:278`: `Elektronisieppauksessa` → `Elektroninsieppauksessa`
- fi: `content/fi/FY8/fy8-8/exercises/solutions.md:177`: `elektronisieppaus` → `elektroninsieppaus`
- fi-easy: `content/fi-easy/FY8/fy8-8/exercises/solutions.md:177`: `elektronisieppaus` → `elektroninsieppaus`
- `kortit/fy8.json:802`: `"kasite": "Elektronisieppaus"` → `"kasite": "Elektroninsieppaus"`
- **Avoin PR:** ei

### 74. fy8-9 [FYSIIKKA]

- **Vika:** "aktiivisuus on pudonnut nollaan": aktiivisuus ei saavuta nollaa.
- **Korjaus:** "käytännössä nollaan".
- fi: `content/fi/FY8/fy8-9/inquiry.json:443`: `aktiivisuus on pudonnut nollaan` → `aktiivisuus on häviävän pieni`
- en: `content/en/FY8/fy8-9/inquiry.json:443`: `the activity has dropped to zero` → `the activity is negligibly small`
- fi-easy: `content/fi-easy/FY8/fy8-9/inquiry.json:443`: `aktiivisuus on pudonnut nollaan` → `aktiivisuus on häviävän pieni`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1752 (tee vasta sen jälkeen)

### 75. fy8-10 [ristiriita]

- **Vika:** Vaa'an osoitin kääntyy painavampaa kuppia vastaan: palkin kiinteä, alaspäin osoittava osoitin siirtyy oikealle, kun vasen pää laskee.
- **Korjaus:** sim.js: `G.cx - 70…` → `G.cx + 70…`.
- `assets/sims/fy8/fy8-10/sim.js:100`: `G.cx - 70 * s * Math.sin(tilt)` → `G.cx + 70 * s * Math.sin(tilt)`
- Kuva: `docs/audits/2026-12-19-sim-grafiikka-fy8/fy8-10-ennen-jalkeen.png`
- **Avoin PR:** ei

### 76. fy8-11 [kieli]

- **Vika:** fi ja fi-easy: aria-labelissa raakaa LaTeXia ("17{,}6", "236{,}0526"), rivit 147 ja 179.
- **Korjaus:** Vain aria-labeleissa riveillä 147 ja 179 `{,}` → `,`. Rivi 181 on KaTeX-nimiö ja jää ennalleen.
- fi: `content/fi/FY8/fy8-11/lesson.md:3, 12, 108, 120` (+34 muuta): `{,}` → `,`
- fi-easy: `content/fi-easy/FY8/fy8-11/lesson.md:3, 12, 108, 120` (+34 muuta): `{,}` → `,`
- **Avoin PR:** #1752 muuttaa samaa riviä mutta ei korjaa tätä

### 77. fy8-13 [FYSIIKKA]

- **Vika:** "alle sadasosa … 20 mSv": annos 12,5 µSv on 1/1600.
- **Korjaus:** "alle tuhannesosa".
- fi: `content/fi/FY8/fy8-13/inquiry.json:309`: `alle sadasosa` → `alle tuhannesosa`
- en: `content/en/FY8/fy8-13/inquiry.json:309`: `less than a hundredth` → `less than a thousandth`
- fi-easy: `content/fi-easy/FY8/fy8-13/inquiry.json:309`: `alle sadasosa` → `alle tuhannesosa`
- **Avoin PR:** ei

### 79. fy8-16 [kieli]

- **Vika:** fi-easy: "eikä hylkii".
- **Korjaus:** "eikä hylji".
- fi-easy: `content/fi-easy/FY8/fy8-16/inquiry.json:108`: `eikä hylkii` → `eikä hylji`
- **Avoin PR:** ei

### 80. fy8-16 [FYSIIKKA]

- **Vika:** Palautteessa "365 · 24 · 3600 s ≈ 3,156·10⁷ s": tämä tulo on 3,1536·10⁷. Arvo 3,156·10⁷ s on juliaaninen vuosi (365,25 d), jota sim.js, answers.py ja lesson.md käyttävät.
- **Korjaus:** Arvo säilyy; kerrotaan 365,25:llä (rivi 260).
- fi: `content/fi/FY8/fy8-16/inquiry.json:260`: `365 \\cdot 24 \\cdot 3600` → `365{,}25 \\cdot 24 \\cdot 3600`
- en: `content/en/FY8/fy8-16/inquiry.json:260`: `365 \\cdot 24 \\cdot 3600` → `365.25 \\cdot 24 \\cdot 3600`
- fi-easy: `content/fi-easy/FY8/fy8-16/inquiry.json:260`: `365 \\cdot 24 \\cdot 3600` → `365{,}25 \\cdot 24 \\cdot 3600`
- **Avoin PR:** ei

### 81. fy8-16 [ristiriita]

- **Vika:** PR #1752 lisää punaiset jättiläistähdet tekstiin, aria-tekstiin ja tiivistelmään, mutta kuvan "alkuaineet" nimiö sanoo yhä vain supernovat ja törmäykset.
- **Korjaus:** Nimiöön "tähdissä" (#1752:n jälkeen) ja lesson.md:219:n foreignObject leveämmäksi: fi ja fi-easy 183 → noin 300, en 195 → noin 290 (arvio, ei piirretty).
- fi: `content/fi/FY8/fy8-16/lesson.md:219`: `>$\text{supernovissa ja}$<` → `>$\text{tähdissä, supernovissa ja}$<`
- en: `content/en/FY8/fy8-16/lesson.md:219`: `>$\text{in supernovae and}$<` → `>$\text{in stars, supernovae and}$<`
- fi-easy: `content/fi-easy/FY8/fy8-16/lesson.md:219`: `>$\text{supernovissa ja}$<` → `>$\text{tähdissä, supernovissa ja}$<`
- **Avoin PR:** sama tiedosto avoimessa PR:ssä #1752 (tee vasta sen jälkeen)

## Jo korjattu tai suljettu (ei toimenpiteitä)

- Korjattu mainissa: fy2-1 "joulina" (#1566); fy7-4 (en) "2,5 cm" ja fy7-2 (en) "Speed" (#1650); fy8-16 (en) "galaksi"; fy3-11 pylväsnimiö jäähtyessä; fy4-1 kriteerin metrit ja m/s (#1569); fy8-2 (#1591).
- Haulla ei enää löydy: fy6-12 aria "attached to" ja E_p-kommentti, fy5-14 "äänirauralla", fy8-2 "578" ja "yhdeksän liekkiä", fy5-10 "2,0 Hz", fy6-2 "Paristojen jännite on", fy5-5 (en) kuvaajaväite, fy6-14 "lähes koko 4,5", fy1-4 "noin 63 g".
- Opettaja on ratkaissut: fy3-6 pisterengas jää (B 491); fy6-6 ja fy6-9 nuolenkärjet jäävät (B 499).
- Englannin desimaalipiste simulaatioissa: #1519 (FY1), #1763 (FY2), #1764 (FY3), #1771 (fy7-9).

## PR-jako

Sisältöpohjaiset PR:t kurssin mukaan, kukin vasta saman kurssin avoimen PR:n jälkeen:

1. **FY1**: 2 kohtaa (1–2), joista simulaatiokoodia 0; odottaa: #1519.
2. **FY2**: 3 kohtaa (3–5), joista simulaatiokoodia 0; odottaa: #1767, #1763.
3. **FY3**: 2 kohtaa (6, 9), joista simulaatiokoodia 0; odottaa: #1769, #1764.
4. **FY4**: 14 kohtaa (10–23), joista simulaatiokoodia 2; odottaa: #1755.
5. **FY5**: 10 kohtaa (24–35), joista simulaatiokoodia 2; odottaa: #1756.
6. **FY6**: 14 kohtaa (37–51), joista simulaatiokoodia 1; odottaa: #1766.
7. **FY7**: 14 kohtaa (52–65), joista simulaatiokoodia 3; odottaa: #1339, #1771.
8. **FY8**: 14 kohtaa (66–81), joista simulaatiokoodia 2; odottaa: #1752.

Jaettu muutos erikseen, yksinään ja ensin: kohtien 33 (fy5-11 selite) ja 51 (fy6-14 selite) uudet `lang/`-avaimet. Uudet selitetekstit kirjoitetaan ja hyväksytetään siinä PR:ssä.
Käsitekortit `kortit/fy4.json`, `kortit/en/fy4.json` ja `kortit/fy8.json` muutetaan kurssin PR:ssä (kohdat 16 ja 73).
Fysiikkatekstien sanamuodot tarvitsevat opettajan hyväksynnän (B-erä) ennen yhdistämistä.

## Avoimet kysymykset ja suositukset

1. fy7-15: piirretäänkö säde, kun intensiteetti on nolla? **Suositus:** ei.
2. fy7-5: tasoitetaanko kenttäalueen sävy (molemmat liukuvärit)? **Suositus:** kyllä, kenttä on homogeeninen.
3. fy7-5: poistetaanko erotusosamäärä hetkellisen arvon perustelusta? **Suositus:** kyllä, listan sanamuodolla.
4. fy3-7 (kohta 7): **ratkaistu.** MAFY-taulukot (mafytaulukot.fi) → Fysiikka → Lämpöoppi → "Kylläisen vesihöyryn paine ja tiheys", luettu 2026-12-22: 10 °C: paine 1,227 kPa (tiheys 9,41 g/m³). Luvun arvo on oikein.
5. fy4-1: vaihdetaanko check-3:n yksikkökriteeri käsitekriteeriksi? **Suositus:** kyllä.
6. Matalat kohdat: **suositus:** fy2-1 "sileä" korjataan, fy4-11 "41 km/h" jätetään (kohta 18 jää listalle ilman muutosta).
7. fy4-12 tapaus 5: piirretäänkö juoksija ja bussi? **Suositus:** kyllä.

## Tarkistuksessa pois jätetyt kohdat

- 7 (fy3-7): ei vikaa. MAFY-taulukot → Fysiikka → Lämpöoppi → "Kylläisen vesihöyryn paine ja tiheys": 10 °C = 1,227 kPa, sama kuin lesson.md:89.
- 8 (fy3-10): Alkuperäinen teksti on oikein: noste on syrjäytetyn ulkoilman paino (noin 3360 kg · g), ei 720 kg · g, joten ehdotettu uusi teksti olisi ollut väärä.
- 27 (fy5-4): Vaadittu 0,51 verrattuna arvoon "noin 0,5": "pito on rajoilla" pitää paikkansa.
- 30 (fy5-9): 2,010 : 2,006 on +0,199 %, joten "alle 0,2 %" on oikein.
- 36 (fy5-13): "Yläpäästään suljettu" käy, ja sama on suomenkielisessä tekstissä; vain fi-easyn muutos erottaisi ne.
- 46 (fy6-10): "Kummankin varauksen kaksinkertaistaminen" on oikeaa suomea.
- 70 (fy8-3): "Absorboi vain, jos energia on tasojen erotus" on oikea välttämätön ehto.
- 78 (fy8-14): "Teoriatiivistelmä" (en "Theory summary") on käytössä kaikissa kursseissa; yhden paikan muutos rikkoisi yhtenäisyyden.
