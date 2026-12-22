# FY1: monivalintojen pituuserot, ehdotukset (NYT → UUSI)

Lähde: `docs/audits/2026-12-22-opiskelijan-silmin/mc-pituus.tsv`. Mitään ei ole viety sisältöön. Kaksi pahinta (`voyager-malli`, `exp-1`) on jo korjattu (B 624).
"Suhde" on oikean vaihtoehdon pituus jaettuna pisimmän väärän pituudella, raja 1,25. fi-easy ja en tehtäisiin suomen hyväksynnän jälkeen.

## 1. fy1-3 `virhe` (suhde 2.08 → 1.06)

- **NYT** (oikea): Keskiarvo vaimentaa vain satunnaisvirhettä. Kulunut nollakohta on systemaattinen virhe, joka on mukana jokaisessa lukemassa ja siis myös keskiarvossa.
  **UUSI:** Keskiarvo vaimentaa vain satunnaisvirhettä. Kulunut nollakohta on systemaattinen virhe.
- **NYT** (väärä): Mittauksia pitäisi olla sata eikä kymmenen, jolloin virhe kumoutuisi.
  **UUSI:** Mittauksia pitäisi olla sata eikä kymmenen, jolloin kulunut nollakohta kumoutuisi.

## 2. fy1-1 `menetelmat` (suhde 1.93 → 0.99)

- **NYT** (oikea): Kokeissa on ammuttu hiukkasia protoneihin ja mitattu, miten ne siroavat. Mallista lasketaan, minkä kokoinen protonin on oltava, jotta sironta näyttää tällaiselta.
  **UUSI:** Hiukkasia ammutaan protoneihin, ja niiden sironnasta päätellään mallin avulla koko.
- **NYT** (väärä): Fyysikot ovat sopineet koon äänestämällä, koska sitä ei voi mitata.
  **UUSI:** Koko lasketaan pelkästään teoriasta, eikä siihen tarvita lainkaan mittauksia.

## 3. fy1-3 `karkea` (suhde 1.62 → 0.89)

- **NYT** (oikea): Tarkistaa tuloksen $4{,}31\,\text{s}$ ja mitata tarvittaessa uudelleen. Tulos jätetään pois vain, jos sille löytyy selvä syy, esimerkiksi myöhään pysäytetty kello, ja poisjättö perustellaan ja kirjataan.
  **UUSI:** Tarkistaa tuloksen $4{,}31\,\text{s}$ ja hylätä sen vain, jos sille löytyy selvä syy.
- **NYT** (väärä): Jättää pois suurimman ja pienimmän tuloksen, $4{,}31\,\text{s}$ ja $3{,}07\,\text{s}$, koska ääripäät ovat aina virheellisiä.
  **UUSI:** Jättää aina pois suurimman ja pienimmän tuloksen, koska ne ovat virheellisiä.

## 4. fy1-5 `kertaus` (suhde 1.88 → 1.15)

- **NYT** (väärä): Kulkuajan, kun etäisyys on nolla.
  **UUSI:** Kulkuajan silloin, kun etäisyys on nolla.
- **NYT** (väärä): Kuinka pitkä suora on.
  **UUSI:** Kuinka pitkä mittauspisteiden kautta kulkeva suora on.

## 5. fy1-7 `neste` (suhde 1.37 → 0.57)

- **NYT** (oikea): Kokonaismassa ei ole suoraan verrannollinen tilavuuteen. Massa kasvaa kuitenkin joka $20\,\text{cm}^3$:n välein lähes saman verran, noin $16\,\text{g}$, ja tyhjän mittalasin massa on noin $42\,\text{g}$.
  **UUSI:** Ei ole suoraan verrannollinen, koska tyhjän mittalasin massa on noin $42\,\text{g}$.

## 6. fy1-8 `virhe` (epävarma, ks. myös vaihtoehto B lopussa) (suhde 2.97 → 0.86)

- **NYT** (oikea): Prosenttia ei muutettu desimaaliluvuksi: $5\,\% = 0{,}050$, joten oikea matka on $$\begin{aligned} &0{,}60\,\tfrac{\text{m}}{\text{s}} \cdot 0{,}2\,\text{s} : 0{,}050 \\ &= 2{,}4\,\text{m} \end{aligned}$$.
  **UUSI:** Prosenttia ei muutettu desimaaliluvuksi: $5\,\% = 0{,}050$.
- Huom. Nykyisessä palautteessa ei ole oikeaa matkaa. Ehdotus: lisätä palautteen alkuun "Oikea matka on $s = 2{,}4\,\text{m}$."

## 7. fy1-8 `reilu-koe` (suhde 1.79 → 0.97)

- **NYT** (oikea): Useampi asia muuttuu yhtä aikaa: paristot, auto ja alusta. Nopeuden muutoksen syytä ei voi päätellä.
  **UUSI:** Paristot, auto ja alusta muuttuvat yhtä aikaa, joten syytä ei voi päätellä.
- **NYT** (väärä): Paristojen määrä pitäisi mitata eikä valita itse.
  **UUSI:** Paristojen määrää ei saisi valita itse, vaan se pitäisi aina mitata kokeessa.

## 8. fy1-8 `fy1-8-L1-07` (suhde 1.72 → 1.12)

- **NYT** (väärä): Millainen heiluri on?
  **UUSI:** Millainen heiluri on ja mistä osista se on tehty?
- **NYT** (väärä): Miksi heiluri ylipäätään heiluu?
  **UUSI:** Miksi heiluri ylipäätään heiluu edestakaisin?
- Huom. Oikea vastaus ennallaan.

## 9. fy1-8 `tarkistus-1` (suhde 1.71 → 0.96)

- **NYT** (oikea): Jos auton akselit öljytään, auto kulkee saman matkan lyhyemmässä ajassa kuin ennen öljyämistä.
  **UUSI:** Jos akselit öljytään, auto kulkee saman matkan lyhyemmässä ajassa.
- **NYT** (väärä): Tutkitaan, mitä auton akseleille tapahtuu öljyn kanssa.
  **UUSI:** Tutkitaan, mitä auton akseleille tapahtuu, kun niihin lisätään öljyä.

## 10. fy1-4 `ennuste-2` (suhde 1.40 → 0.80)

- **NYT** (oikea): Tyhjän mittalasin massan kohdalle, koska kun nestettä on nolla, jäljelle jää vain lasi.
  **UUSI:** Tyhjän lasin massan kohdalle, koska ilman nestettä jäljelle jää lasi.
- **NYT** (väärä): Ensimmäisen mittauspisteen kohdalle, noin $78{,}5\,\text{g}$.
  **UUSI:** Ensimmäisen mittauspisteen kohdalle, koska suora alkaa siitä, noin $78{,}5\,\text{g}$.

## 11. fy1-7 `virhe` (epävarma, ks. myös vaihtoehto B lopussa) (suhde 2.01 → 0.96)

- **NYT** (oikea): Tilavuus on kuutiosenttimetreinä, vaikka tiheys on yksikössä $\text{kg/m}^3$. Oikein: $250\,\text{cm}^3 = 2{,}5 \cdot 10^{-4}\,\text{m}^3$ ja $m = 0{,}675\,\text{kg}$.
  **UUSI:** Tilavuus on yksikössä $\text{cm}^3$, vaikka tiheys on yksikössä $\text{kg/m}^3$.
- Huom. Oikea lasku ($0{,}675\,\text{kg}$) on jo palautteessa.

## 12. fy1-7 `alumiini` (suhde 1.54 → 0.81)

- **NYT** (oikea): Suhde $m : V$ on joka rivillä lähes sama, noin $2{,}7\,\text{g/cm}^3$, joten massa on suoraan verrannollinen tilavuuteen. Pienet erot johtuvat mittausvirheestä.
  **UUSI:** Suhde $m : V$ on joka rivillä lähes sama, joten massa on verrannollinen tilavuuteen.
- **NYT** (väärä): Erotus $m - V$ pysyy samana, joten massa on aina saman verran tilavuutta suurempi.
  **UUSI:** Erotus $m - V$ pysyy samana, joten massa on aina yhtä paljon tilavuutta suurempi.
- Huom. Virke pienistä eroista ja mittausvirheestä jää pois vaihtoehdosta. Palaute sanoo erojen olevan alle prosentin mutta ei mainitse mittausvirhettä. Ehdotus: lisätä palautteeseen "Pienet erot johtuvat mittausvirheestä."

## 13. fy1-5 `virhe` (epävarma, ks. myös vaihtoehto B lopussa) (suhde 2.24 → 0.71)

- **NYT** (oikea): Paikka ei ole suoraan verrannollinen aikaan, koska alkupaikka ei ole nolla. Oikea tulos on $$\begin{aligned} s &= 5{,}0\,\text{m} \\ &+ 3{,}0\,\text{m/s} \cdot 6{,}0\,\text{s} \\ &= 23\,\text{m} \end{aligned}$$.
  **UUSI:** Paikka ei ole verrannollinen aikaan, koska alkupaikka ei ole nolla.
- **NYT** (väärä): Nopeus pitäisi muuntaa kilometreiksi tunnissa ennen sijoitusta.
  **UUSI:** Kolminkertainen aika kolminkertaistaa myös nopeuden ja siksi paikan.
- Huom. Oikea tulos ($23\,\text{m}$) on jo palautteessa.

## 14. fy1-2 `virhe` (suhde 1.94 → 0.99)

- **NYT** (oikea): Hän kertoi vain yhdellä tuhannella. Neliökilometri on $(1000\,\text{m})^2 = 10^{6}\,\text{m}^2$, joten oikea tulos on $2{,}5\cdot10^{6}\,\text{m}^2$.
  **UUSI:** Hän kertoi vain yhdellä tuhannella, vaikka $1\,\text{km}^2 = (1000\,\text{m})^2$.
- **NYT** (väärä): Tulos pitää kirjoittaa kymmenpotenssimuodossa $2{,}5\cdot10^{3}\,\text{m}^2$.
  **UUSI:** Tulos pitää aina kirjoittaa kymmenpotenssimuodossa $2{,}5\cdot10^{3}\,\text{m}^2$.

## 15. fy1-3 `check-1` (suhde 1.42 → 1.03)

- **NYT** (oikea): Toistettavuus on hyvä, mutta mittauksessa on systemaattinen virhe, joten tulos ei ole oikea.
  **UUSI:** Toistettavuus on hyvä, mutta mittauksessa on systemaattinen virhe.
- **NYT** (väärä): Systemaattinen virhe poistuu, kun tuloksista lasketaan keskiarvo.
  **UUSI:** Systemaattinen virhe poistuu, kun tuloksista otetaan keskiarvo.

## 16. fy1-4 `check-c2` (suhde 1.41 → 1.00)

- **NYT** (oikea): Suora piirretään pisteiden joukon keskeltä niin, että pisteitä on sen molemmin puolin suunnilleen yhtä paljon.
  **UUSI:** Suora vedetään pisteiden keskeltä, niin että pisteitä jää sen molemmin puolin.
- **NYT** (väärä): Suora piirretään aina origon kautta, koska kaksi suuretta ovat verrannolliset.
  **UUSI:** Suora piirretään aina origon kautta, koska suureet ovat verrannolliset.

## 17. fy1-1 `check-c2` (suhde 1.12 → 0.71)

- **NYT** (väärä): Noin $10^{11}$ kertaa suurempi
  **UUSI:** Noin $10^{11}$ eli sata miljardia kertaa suurempi
- **NYT** (väärä): Noin $8/3 \approx 2{,}7$ kertaa suurempi
  **UUSI:** Noin $8/3 \approx 2{,}7$ kertaa eli lähes kolme kertaa suurempi

## 18. fy1-6 `fy1-6-L2-08` (suhde 1.46 → 0.94)

- **NYT** (oikea): Putoamiskiihtyvyys $g$ on sama kaikille kappaleille ilman ilmanvastusta, joten nopeus $v = g\,t$ ei riipu massasta.
  **UUSI:** $g$ on tyhjiössä kaikille sama, joten nopeus $v = g\,t$ ei riipu massasta.

## 19. fy1-7 `tarkistus-1` (suhde 1.46 → 0.81)

- **NYT** (oikea): Ruokaöljy, koska sen tiheys on pienempi ja sama massa vie siksi suuremman tilavuuden: $V = m : \rho$.
  **UUSI:** Ruokaöljy, koska sen tiheys on pienempi: $V = m : \rho$.

## 20. fy1-4 `tarkistus-1` (suhde 1.52 → 1.15)

- **NYT** (oikea): Kaksinkertainen $x$ ei anna kaksinkertaista $y$:tä, koska $y = kx + b$ ja $b$ ei ole nolla.
  **UUSI:** Kaksinkertainen $x$ ei anna kaksinkertaista $y$:tä, koska $b \neq 0$.

## 21. fy1-3 `check-c2` (suhde 1.53 → 1.04)

- **NYT** (oikea): Sekunnin kymmenesosien luokkaa, esimerkiksi noin $0{,}2\,\text{s}$, koska kello käynnistetään ja pysäytetään käsin.
  **UUSI:** Noin $0{,}2\,\text{s}$, koska kello käynnistetään ja pysäytetään käsin.
- **NYT** (väärä): Epävarmuutta ei ole, koska digitaalinen näyttö ei vaadi asteikon tulkintaa.
  **UUSI:** Epävarmuutta ei ole, koska digitaalista näyttöä ei tarvitse tulkita.

## 22. fy1-6 `virhe` (suhde 2.10 → 0.99)

- **NYT** (oikea): Hän pitää kiihtyvyyttä nopeutena. Nopeus on $$\begin{aligned} v &= g\,t \\ &= 9{,}81\,\text{m/s}^2 \cdot 2{,}0\,\text{s} \\ &= 19{,}6\,\text{m/s} \end{aligned}$$.
  **UUSI:** Hän pitää kiihtyvyyttä nopeutena: nopeus on $v = g\,t = 19{,}6\,\text{m/s}$.

## 23. fy1-5 `koe-1` (suhde 1.33 → 1.08)

- **NYT** (väärä): Ne kasvavat, koska paikka kasvaa.
  **UUSI:** Ne kasvavat, koska paikka $s$ kasvaa ajan kuluessa.
- **NYT** (väärä): Ne pienenevät, koska aika kasvaa jakajassa.
  **UUSI:** Ne pienenevät, koska jakajassa oleva aika $t$ kasvaa.

## 24. fy1-6 `exp-3` (suhde 1.42 → 1.07)

- **NYT** (oikea): Ilmassa samankokoisista palloista raskaampi on nopeampi, mutta kumpikin jää alle arvon $g\,t = 39{,}2\,\text{m/s}$.
  **UUSI:** Raskaampi pallo on nopeampi, mutta kumpikin jää alle arvon $g\,t = 39{,}2\,\text{m/s}$.
- **NYT** (väärä): Ilmassa kevyt pallo on nopeampi, koska ilma kannattelee raskasta palloa enemmän.
  **UUSI:** Ilmassa kevyt pallo on nopeampi, koska ilma kannattelee raskasta enemmän.


## Epävarmat kohdat: vaihtoehto B (oikea vaihtoehto ennallaan, väärät pidempiä)

Koskee kohtia `fy1-8 virhe`, `fy1-7 virhe` ja `fy1-5 virhe`. Yllä olevassa ehdotuksessa A oikeaa vaihtoehtoa lyhennetään. Vaihtoehdossa B siihen ei kosketa. Väärien vaihtoehtojen palautteet on tarkistettava uusia lukuja vasten ennen vientiä.

### fy1-8 `virhe` (suhde 2.97 → 1.07)

- **NYT** (väärä): Kaava on väärä: matka pitäisi laskea jakamalla epävarmuus nopeudella.
  **UUSI:** Kaava on väärä: matka pitäisi laskea jakamalla epävarmuus nopeudella: $$\begin{aligned} s_\text{min} &= \Delta t : v \\ &= 0{,}2\,\text{s} : 0{,}60\,\tfrac{\text{m}}{\text{s}} \end{aligned}$$.
- **NYT** (väärä): Epävarmuus pitäisi muuttaa millisekunneiksi ennen sijoitusta.
  **UUSI:** Epävarmuus pitäisi muuttaa millisekunneiksi ennen sijoitusta, jolloin lyhin matka on $$\begin{aligned} &0{,}60\,\tfrac{\text{m}}{\text{s}} \cdot 200\,\text{ms} : 5 \end{aligned}$$.

### fy1-7 `virhe` (suhde 2.01 → 0.95)

- **NYT** (väärä): Kaava on väärä: massa pitäisi laskea jakamalla tilavuus tiheydellä, $m = V : \rho$.
  **UUSI:** Kaava on väärä: massa pitäisi laskea jakamalla tilavuus tiheydellä, $m = V : \rho$, jolloin palan massaksi tulisi luku $250 : 2700 \approx 0{,}093$.
- **NYT** (väärä): Tiheys pitää aina antaa yksikössä $\text{g/cm}^3$, joten $\text{kg/m}^3$ ei kelpaa.
  **UUSI:** Tiheys pitää aina antaa yksikössä $\text{g/cm}^3$, joten $\text{kg/m}^3$ ei kelpaa. Kun tiheydeksi sijoitetaan $2{,}7$, massa on $2{,}7 \cdot 250\,\text{kg} = 675\,\text{kg}$.

### fy1-5 `virhe` (suhde 2.24 → 1.06)

- **NYT** (väärä): Kolminkertainen aika kolminkertaistaa myös nopeuden, joten paikan pitäisi olla vielä suurempi.
  **UUSI:** Kolminkertainen aika kolminkertaistaa myös nopeuden, joten paikan pitäisi olla $$\begin{aligned} s &= 5{,}0\,\text{m} \\ &+ 9{,}0\,\text{m/s} \cdot 6{,}0\,\text{s} \\ &= 59\,\text{m} \end{aligned}$$.
