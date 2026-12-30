# FY3 loppuluku (2026-12-23)

Riippumaton luku opiskelijan silmin `main`ista `80272833`: luvut 1–16, tehtävät, tutkimusosat, pohdintatehtävät, Sovella ja esimerkkikoe. Vain raportti: sivuja ja sisältöä ei muutettu. Polut alkavat kansiosta `fysiikkalabra/content/`.

## Yhteenveto

- Yhtään väärää fysiikkaa, väärää monivalinnan avainta tai puuttuvaa lähtöarvoa ei löytynyt tunnettujen lisäksi. Vakavia löydöksiä ei ole.
- Löydöksiä on 14: 2 keskitasoa ja 12 pientä. Pienistä yksi on epävarma (14).
- Useimmat koskevat samaa asiaa: raja-arvon pyöristyssuunta ja se, mitä vastauskenttä hyväksyy, eivät vastaa ratkaisun tekstiä (löydökset 1–5).
- Pois on jätetty kohdat, jotka on jo kirjattu tarkistukseen 2026-12-22 tai korjataan avoimissa PR:issä #1769, #1828, #1829, #1833 ja #1852, sekä kieliversioiden auditointi #1877.

## Löydökset

### 1. Keskitaso, varma: vähimmäisaika pyöristetään riittämättömäksi (fy3-2-L3-03)
- `fi/FY3/fy3-2/exercises/solutions.md:121` ja `fi/FY3/fy3-2/exercises/exercises.json:324` (en `solutions.md:127`, fi-easy `solutions.md:121`; json sama rivi)
- Nyt: "$45\,\text{min}$, kaksi merkitsevää numeroa kuten korkeudessa $50\,\text{m}$." ja `"answer": 45`
- Ehdotus: "$46\,\text{min}$. Laskettu $45{,}42\,\text{min}$ on lyhin riittävä aika, joten se pyöristetään ylöspäin." ja `"answer": 46` (toleranssi 0,02 hyväksyy yhä arvon 45,4).
- Lasku: 1000 kg · 9,81 m/s² · 50 m = 490,5 kJ; 490 500 J / 180 W = 2725 s = 45,42 min. Tarkistus: 45 minuutissa paneeli antaa 180 W · 2700 s = 486 kJ < 490,5 kJ. Tehtävä kysyy aikaa, "jotta energia riittää". Nyt kenttä hyväksyy 45:n ja sanoo 46:sta "Lähellä".
- Samalla tehtävään (`exercises.json:323`) kannattaa lisätä sana "vähintään", jotta pyöristyssuunta näkyy opiskelijalle.

### 2. Keskitaso, varma: ratkaisun oma pyöristetty vastaus hylätään (fy3-8-L3-04 a)
- `fi/FY3/fy3-8/exercises/exercises.json:409` ja `fi/FY3/fy3-8/exercises/solutions.md:277` (en ja fi-easy: json-rivi 409)
- Nyt: ratkaisu sanoo "alaraja pyöristetään ylöspäin: vähintään $14\,\text{mm}$", mutta kentän vastaus on 13,2 (toleranssi 0,03).
- Ehdotus: tehtävän loppuun "Vastauskenttään tulee kohdan a) tulos millimetreinä yhden desimaalin tarkkuudella."
- Lasku: 12 · 10⁻⁶ 1/K · 25,0 m · 44 K = 13,2 mm. Hyväksytty ero on 0,03 · 13,2 = 0,40 mm, joten 14 (ero 0,8) on väärin ja 13 (ero 0,2) oikein, vaikka 13 mm:n rako sulkeutuisi.

### 3. Pieni, varma: kenttä hyväksyy massan, jonka ratkaisu sanoo riittämättömäksi (fy3-16-L2-01 ja L3-03)
- `fi/FY3/fy3-16/exercises/exercises.json:134` ja `:319` (en ja fi-easy samat rivit); ratkaisut `fi/FY3/fy3-16/exercises/solutions.md:70` ja `:180`
- Nyt: `"tolerance": 0.07` kummassakin. Ehdotus: 0.05 (L2-01) ja 0.06 (L3-03).
- Lasku L2-01: 25 W · 21 600 s / 334 kJ/kg = 1,617 kg. Kenttä hyväksyy arvosta 1,7 · 0,93 = 1,581 alkaen, siis myös 1,6 kg:n. Toleranssilla 0,05 raja on 1,615.
- Lasku L3-03: (486 000 + 50 280) J / 355 000 J/kg = 1,511 kg. Raja on nyt 1,488, siis 1,5 kg hyväksytään. Toleranssilla 0,06 raja on 1,504.
- Pyöristämättömät 1,617 ja 1,511 kelpaavat ehdotuksen jälkeenkin. Epävarmaa on vain, onko väljyys tarkoituksellinen.

### 4. Pieni, varma: alaraja pyöristetään alaspäin (fy3-8-L2-07 c)
- `fi/FY3/fy3-8/exercises/solutions.md:253`; vastaus `fi/FY3/fy3-8/exercises/exercises.json:267` (en `solutions.md:252`, fi-easy `:249`)
- Nyt: "$l_0 \approx 10{,}4\,\text{m}$ … joten käytännössä pituus on noin $10\,\text{m}$."
- Ehdotus: "$l_0 \approx 10{,}42\,\text{m}$. Pituus on alaraja, joten se pyöristetään ylöspäin: putken pitää olla vähintään $10{,}5\,\text{m}$ pitkä." ja `"answer": 10.5` (toleranssi 0,03 hyväksyy yhä 10,4:n).
- Lasku: 0,010 m / (12 · 10⁻⁶ 1/K · 80 K) = 10,417 m. Tarkistus: 10 m antaa 9,6 mm ja 0,5/9,6 = 5,2 % > 5,0 %.

### 5. Pieni, varma: luvattu lukemaväli on leveämpi kuin kentän (fy3-4-L2-08)
- `fi/FY3/fy3-4/exercises/solutions.md:239` (en `:261`, fi-easy `:239`)
- Nyt: "Silmällä luettu arvo $1450$–$1600\,\text{kg/m}^3$ hyväksytään." Ehdotus: "$1470$–$1590\,\text{kg/m}^3$", tai `fi/FY3/fy3-4/exercises/exercises.json:320` toleranssiksi 0,06.
- Lasku: 15 000 / 9,81 = 1529; ± 4 % on 1468–1590, joten 1450 on kentässä väärin. ± 6 % on 1437–1621.

### 6. Pieni, varma: "lähes kolme kertaa", vaikka suhde on tasan 3,0 (koe, fy3-k7 b)
- `fi/FY3/koe/solutions.md:462` (en ja fi-easy sama rivi)
- Nyt: "suoralla sähkölämmityksellä noin $20\,\text{MWh}$, eli lähes kolme kertaa niin paljon." Ehdotus: "eli kolme kertaa niin paljon."
- Lasku: 20,34 MWh / 6,78 MWh = 3,00, joka on annettu lämpökerroin. "Lähes" syntyy vain pyöristetyistä luvuista 20/6,8 = 2,9.

### 7. Pieni, varma: kolme numeroa, vaikka korkeus on annettu kahdella (koe, fy3-k5 c)
- `fi/FY3/koe/tasks.json:685` ja `fi/FY3/koe/solutions.md:289` (en ja fi-easy samat rivit)
- Nyt: korkeus on $35\,\text{m}$, ja vastaus $325\,\text{kPa}$ on "kolmen merkitsevän numeron tarkkuudella, koska paineet on annettu kolmella".
- Ehdotus: tehtävään ja ratkaisuun $35{,}0\,\text{m}$; perusteluksi "koska paineet, tiheys ja korkeus on annettu kolmella".
- Lasku: 947 · 9,81 · 35 = 325 kPa. Korkeuden 35 m epävarmuus 0,5 m vastaa 947 · 9,81 · 0,5 = 4,6 kPa, joten kolmas numero ei ole nyt perusteltu.

### 8. Pieni, varma: väärä perustelu merkitseville numeroille (fy3-14, siirtotehtävä)
- `fi/FY3/fy3-14/inquiry.json:323` (en ja fi-easy `:327`)
- Nyt: "lisätään sulamislämpöön $334\,000$, joten se vaikuttaa vain kolmannen numeron tuhansien paikkaan."
- Ehdotus: "lisätään sulamislämpöön $334\,000$. Luvun $8{,}0$ epävarmuus muuttaa summaa vain noin $200\,\tfrac{\text{J}}{\text{kg}}$, joten se ei vaikuta vastauksen kolmanteen numeroon."
- Lasku: termi 33 520 on 9,1 % nimittäjästä 367 520. Ilman sitä tulos olisi 43,9 g eikä 39,9 g, kuten saman ratkaisun järkevyyskohta sanoo. 4190 · 0,05 ≈ 210.

### 9. Pieni, varma: heliumpallokappaleen koe toimii vain jäykällä, tyhjäksi pumpatulla astialla (fy3-10)
- `fi/FY3/fy3-10/lesson.md:10` ja `fi-easy/FY3/fy3-10/lesson.md:12`
- Nyt: "Kun $5{,}00$ litran pallo täytetään …" (fi-easy "Täytetään $5{,}00$ litran pallo.")
- Ehdotus: "Kun jäykkä, ensin tyhjäksi pumpattu $5{,}00$ litran lasipallo täytetään …" (fi-easy "Otetaan jäykkä $5{,}00$ litran lasipallo, joka on ensin pumpattu tyhjäksi.")
- Lasku: ilman noste on 1,204 kg/m³ · 5,00 l = 6,02 g. Kumipallossa vaaka näyttäisi ilmalle noin 0 g ja heliumille noin −5,2 g eikä 6,02 g ja 0,83 g. Tutkimusosa (`fi/FY3/fy3-10/inquiry.json:80`) ja englanninkielinen teoria sanovat ehdon jo.

### 10. Pieni, varma: eristettyyn astiaan siirtyy lämpöä (fy3-14, tarkistus-1)
- `fi/FY3/fy3-14/inquiry.json:337` (en ja fi-easy `:341`)
- Nyt: "Eristetyssä astiassa on jääsohjoa … Astiaan siirtyy lämpöä". Ehdotus: "Astiassa on jääsohjoa … Astiaan siirtyy ympäristöstä lämpöä".
- Peruste: luvussa "eristetty" tarkoittaa, ettei lämpöä siirry. Avain on oikein.

### 11. Pieni, varma: merkitsevien numeroiden määrä (fy3-8-L3-05)
- `fi/FY3/fy3-8/exercises/solutions.md:303` (en `:304`, fi-easy `:301`)
- Nyt: "kertoimet $1{,}1 \cdot 10^{-3}$ ja $9{,}0 \cdot 10^{-6}$ ovat 2–3 numeron arvoja". Ehdotus: "ovat kahden numeron arvoja". Tulos 76 mm on oikein.

### 12. Pieni, varma: virheellinen lauserakenne (koe, fy3-k6 d)
- `fi/FY3/koe/solutions.md:418`
- Nyt: "noin $75$ kertaa niin paljon energiaa kuin kilogramman vettä lämmittäminen yhdellä asteella". Ehdotus: "kilogramman sulattaminen vaatii noin $75$ kertaa niin paljon energiaa kuin vesikilogramman lämmittäminen yhdellä asteella".
- Lasku: 316 / 4,19 = 75, kun massat ovat samat; nykyinen virke ei sano, että sulatettavaakin on yksi kilogramma.

### 13. Pieni, varma: marginaali ei ole "paljon" (fy3-13-L2-07 b)
- `fi/FY3/fy3-13/exercises/solutions.md:189` (en `:210`, fi-easy `:189`)
- Nyt: "Erot ovat paljon suurempia kuin epävarmuus $\pm 0{,}5\,\text{kPa}$". Ehdotus: "Kasvu pienenee yhteensä $2{,}6\,\text{kPa}$. Kahden paineen erotuksen epävarmuus on enintään $1{,}0\,\text{kPa}$, joten ensimmäinen ja viimeinen kasvu eroavat epävarmuutta enemmän".
- Lasku: kasvut 6,6, 5,4 ja 4,0 kPa ovat kukin ± 1,0 kPa, joten vierekkäiset menevät päällekkäin (5,6–7,6 ja 4,4–6,4). Vain ensimmäinen ja viimeinen (3,0–5,0) eivät. Johtopäätös pitää.

### 14. Pieni, epävarma: k:n vaihtelun syy (fy3-6-L3-05 c)
- `fi/FY3/fy3-6/exercises/solutions.md:306` (en `:314`, fi-easy `:306`)
- Nyt: "pienet erot johtuvat lämpötilalukemien $0{,}1\,{}^\circ\text{C}$:n tarkkuudesta." Ehdotus: "pienet erot johtuvat mittausepävarmuudesta."
- Lasku: kolmannella välillä k poikkeaa keskiarvosta 0,597 noin 2,5 %, mutta ± 0,1 °C kummassakin lukemassa selittää 0,2/10,1 = 2,0 %.

## Kuvaehdotukset (viisi, tärkein ensin)

1. **Höyrynpainekäyrä ja kastepiste**: `fi/FY3/fy3-7/lesson.md:82–98`, "Kylläinen höyry", taulukon jälkeen. Kylläisen vesihöyryn paine lämpötilan funktiona, normaali ilmanpaine vaakaviivana ja kiehumispiste; toinen piste käyrän alla ja vaakasuora siirtymä kastepisteeseen. Miksi: teksti puhuu käyrästä, kiehumisehdosta, suhteellisesta kosteudesta ja kastepisteestä, mutta luvussa on vain taulukko.
2. **Lämpövoimakoneen koko kierros (V, p)-kuvaajana**: `fi/FY3/fy3-11/lesson.md:28`. Laajeneminen suuremmassa paineessa, jäähdytys, paluu pienemmässä paineessa ja lämmitys; rajattu ala on nettotyö. Miksi: väite "paluu vaatii vähemmän työtä" näkyy nyt vain simulaatiossa; kuva `pv-work` näyttää yhden laajenemisen.
3. **Neljä lopputilannetta energia-akselilla**: `fi/FY3/fy3-14/lesson.md:78–85`. Akselilla veden luovuttama lämpö ja rajat jään lämmittämiselle ja sulattamiselle, kunkin alueen kohdalla pieni astia. Miksi: opiskelijan pitää valita tapaus ennen laskua, ja epäyhtälöt ovat vain tekstinä.
4. **U-putkimanometri**: `fi/FY3/fy3-4/exercises/exercises.json:281`, tehtävä fy3-4-L2-07. Kaasusäiliö toisessa haarassa, ilmakehä toisessa, pintojen ero Δh ja vaakasuora vertailutaso. Miksi: laite on kuviteltava tekstistä, ja juuri tasojen vertailu on tehtävän ydin.
5. **Maanpinnan energiatase luvuin**: `fi/FY3/fy3-12/inquiry.json:118`, tehtävä "tase". Rinnakkain ilman ilmakehää 240 sisään ja 240 ulos, ilmakehän kanssa 240 + 150 sisään ja 390 ulos (W/m²), nuolet mittakaavassa. Miksi: nykyiset kuvat ovat ilman lukuja tai näyttävät vain ilmakehän ylärajan. Avaruuteen lähtevää 140 W/m²:ä ei saa näyttää, koska check-2 kysyy sen, ja kuva sopii vasta ennusteen "tase-ennusta" jälkeen.

## Menetelmä ja rajaukset

- Luvut luettiin neljässä erässä (1–4, 5–8, 9–12, 13–16) erillisillä apulukijoilla; koe ja Sovella luettiin ja laskettiin erikseen. Kaikki löydökset tarkistettiin toiseen kertaan lähdetekstistä ja laskemalla. Lukujen 13–16 laskutehtävät laskettiin lisäksi kokonaan uudelleen Pythonilla.
- en ja fi-easy: vastaukset, toleranssit, avaimet ja luvut verrattiin skriptillä suomeen kaikissa luvuissa, ja muutaman tehtävän teksti luettiin lukua kohti. Kokeen ja Sovellan luvut täsmäävät. Uusia fysiikan eroja ei löytynyt. Käännösten sanamuotoja ei luettu läpi.
- Kuvien tiedot tarkistettiin piirtokoodista (`figures.py`) ja kuvateksteistä; vain kokeen ja Sovellan mallikuvaajat katsottiin piirrettyinä. Valmiita sivuja ja valokuvia ei katsottu selaimessa.
- Simulaatioita ei ajettu. MAFY-taulukoita ja ulkoisia lähteitä ei avattu, eikä fy3-8-L2-10:n NASA-lukemia, fy3-9-L2-10:n PhET-lukemia tai fy3-11-L2-10:n Motiva-lainauksia saatu varmistettua lähteestä.

## Lasketut tehtävät

Merkintä: oma arvo → julkaistu arvo. "Avain" = käsitteellinen tehtävä, jonka avain ja palautteet tarkistettiin.

### Esimerkkikoe (kaikki kohdat)
- k1: a 4,05 N, b 160 J, c avain, d 10,3 m, e avain, f avain (1,1 / 2,6 / 7,7 K), g suhde 6,8, h avain, i +6,8 %, j avain: kaikki avaimet OK.
- k2: a kuvaaja OK (pienimmän neliösumman suora L = 58,06 mm + 0,2124 mm/°C · θ); b −273,4 → −273 °C OK; c OK; d −282,8 → −282 °C OK.
- k3: a 130,4 kPa ja 0,0535 mol OK; b 5,117 → 5,1 cm OK; c 26,7 → 27 J OK; d 66,3 → 66 J OK (annettu 93 J sopii ilmaan: (7/2)nRΔT = 93,4 J).
- k4: a 922,5 → 922 kJ OK; b 47,7 → 48 % OK; c 45,6–50,1 % OK; d 252 → 250 kJ OK.
- k5: a 15,1 → 15 cm OK; b OK; c 324,8 → 325 kPa OK (löydös 7); d 51,8 → 51 m OK (yläraja alaspäin).
- k6: a OK; b 7,60 → 7,6 min OK; c 276 → 277 W OK; d 315 → 316 kJ/kg OK; e virhesuunnat OK.
- k7: a 2420 W, eniten ulkoseinät OK; b 20,3 ja 6,78 MWh OK (löydös 6); c OK; d 748 kWh, 112 €, 80 a OK; e 284 ja 296 kg OK.
- Pistesummat: 20 + 2 · 15 + 20 = 70 OK.

### Sovella (kaikki kohdat)
- s1: a OK; b 237 → 240 W OK; c 0,594 → 0,59 OK; d 118 → 120 W OK; e suunnat OK.
- s2: a 117,0 → 117 °C OK; b OK; c 0,127 → 0,13 kg OK; d 0,0315 → 0,031 OK.
- s3: a 10,3 cm³ OK; b 14,7 l OK; c 36,3 → 36 min OK; d OK (Δn pienenee hieman reaalikaasulla, lämpeneminen 279 K → 310 K lisää aikaa 11 %).

### fy3-1 (20 laskua, 3 käsitettä)
L1-01 39,24 → 39 N OK · L1-02 6,0 cm OK · L1-03 48,6 → 49 N OK · L1-04 7,0 N OK · L1-05 62 N OK · L1-08 667,8 → 670 N OK · L1-10 316,2 N OK · L2-01 4,995 → 5,0 kg OK · L2-02 0,5886 → 0,59 N OK · L2-03 1187,6 → 1190 N OK · L2-04 5,886 → 5,9 N OK · L2-05 9,80 → 9,8 OK · L2-06 3,71 → 3,7 m/s² OK · L2-07 0,4995 → 0,50 kg OK · L2-08 60 N OK · L3-01 6,81 → 6,8 N OK · L3-02 133,2 → 133 kg OK · L3-03 68,75 → 69 kg OK · L3-04 3,59 → 3,6 m/s² OK · L3-05 682,25 → 682 kg OK · L1-06, L1-07, L1-09: avain OK

### fy3-2 (20 laskua, 3 käsitettä)
L1-01 2,0 kJ OK · L1-02 180 J OK · L1-03 3,0 kW OK · L1-04 190 J OK · L1-05 60 W OK · L1-07 1,5 m/s OK · L1-09 18,36 → 18,4 kJ OK · L2-01 30 m OK · L2-02 360 kJ OK · L2-03 250,2 → 250 kJ OK · L2-04 100 J OK · L2-05 55,3 → 55 J OK · L2-06 229,8 → 230 W OK · L2-07 588,6 → 590 J OK · L2-09 19 N OK · L3-01 30 N OK · L3-02 588,6 → 590 J OK · **L3-03 45,42, vähintään 46 → 45 min EROAA (pyöristyssuunta)** · L3-04 25,48 → 25 cm OK · L3-05 3,598 → 3,6 kW OK · L1-06, L1-08, L2-08: avain OK

### fy3-3 (20 laskua, 3 käsitettä)
L1-01 294,15 → 294 K OK · L1-02 76,85 → 77 °C OK · L1-03 −195,75 → −196 °C OK · L1-04 25 K OK · L1-05 −270,45 → −270 °C OK · L1-07 255,15 → 255 K OK · L1-10 77,15 K OK · L2-01 59,85 → 60 °C OK · L2-02 101,55 → 102 OK · L2-03 47,5 kPa OK · L2-04 3,9955 → 4,0 OK · L2-05 1,5 K OK · L2-06 1,741 → 1,7 OK · L2-07 40 s OK · L2-08 90,9 °C OK · L3-01 320,8 → 321 OK · L3-02 127,05 → 127 OK · L3-03 −126,6 → −127 °C OK · L3-04 0,6 K OK · L3-05 145,46 → 145 °C OK (a: 796,7 ja 695,7 kPa; c: 13,6 %) · L1-06, L1-08, L1-09: avain OK

### fy3-4 (20 laskua, 4 käsitettä)
L1-01 2400 Pa OK · L1-02 931,95 → 930 kPa OK · L1-03 275,08 → 275 kPa OK · L1-04 300 OK · L1-05 4414,5 → 4400 Pa OK · L1-07 394,4 → 390 OK · L1-10 351,2 kPa OK · L2-01 4,0 MPa OK · L2-02 35,68 → 35,7 m OK · L2-03 6,0 m OK · L2-04 3,23 → 3,2 kN OK · L2-05 99,73 → 99,7 kPa OK · L2-06 2,943 → 2,94 kPa OK · L2-07 1,42 kPa OK · L2-08 1529 kg/m³ OK (**luvattu lukemaväli EROAA tarkistimesta**) · L3-01 0,139 → 0,14 m² OK · L3-02 9,81 → 9,8 kN OK · L3-03 19,03 → 19 kPa OK · L3-04 0,118 → 0,12 kPa OK · L3-05 858,4 → 858 kN OK (summa 1962 kN) · L1-06, L1-08, L1-09, L2-09: avain OK

Yhteensä 93 harjoitustehtävää: 80 laskua ja 13 käsitetehtävää.

**Tutkimusosat (noin 38 kysymystä), kaikki OK.** Laskut: fy3-1: 4,5 cm; 3,5 N; 4,91 N; 72,7 N; 15 N; 8,8 m/s². fy3-2: 98 N; 4,0 J; 240 W; 98 J; 180 J; Joulen taulukko. fy3-3: 20 K; 128 kPa; 122 kPa; 3,5 %; −273 °C. fy3-4: 29 kN; 9,81 kPa/m; 29 kPa; 0,757 m; 890; 1,8 N. Myös väärien vastausten palautearvot laskettiin.

**Esimerkit (4), kaikki OK:** 1177,2 N ja 445,2 N; 4,0 J; −270 °C; 218,7 kPa ja 1766 N. **Pysähdy-ruudut OK:** 9,0 cm; 30 W; −23,15 °C; 300 kPa.
**Poistumisliput (5 kysymystä), kaikki OK:** 7,5 cm; 20 J; fy3-3 käsitteellinen; fy3-4 käsitteellinen sekä 49 ja 150 kPa.

### fy3-5
Harjoitukset (23): L1-01 570/570 J OK; L1-02 −8,4/−8,4 kJ OK; L1-03 250/250 J OK; L1-04 −500/−500 OK; L1-05 −70/−70 OK; L1-06 avain OK; L1-07 avain OK; L1-08 36/36 kJ OK; L1-09 (T T E E E) avain OK; L1-10 11,37/11,3736 kJ OK; L2-01 −15/−15 J OK; L2-02 160/160 kJ OK; L2-03 800/800 J OK; L2-04 40/40 s OK; L2-05 −90/−90 J OK; L2-06 20/20 J OK; L2-07 50,4/50,4 J OK; L2-08 60/60 J OK; L3-01 −18/−18 J OK; L3-02 1,70/1,7 m OK; L3-03 310/310 J OK; L3-04 18,72/18,7 J OK (c −14,0 J); L3-05 34,8/34,8 kJ OK.
Esimerkki 110/110 J OK. Tutkimusosa (10): kertaus 9,0 J, pred-1, pred-2, koe-2, virhe 160 J, siirto 5,4/5,4 J, check-1, check-c2, check-2 30/30 J, check-3: OK. Pohdintatehtävä (2): 180/180 J OK, termospullo OK.

### fy3-6
Harjoitukset (25): L1-01 0,634/0,63 MJ OK; L1-02 210,6/210 kJ OK; L1-03 720/720 OK; L1-04 −35,2/−35 MJ OK; L1-05 18,9/19 kJ OK; L1-06 avain OK; L1-07 77,9/78 K OK; L1-08 32,4/32 kJ OK; L1-09 57,34/57,344 kJ OK; L1-10 avain 10⁷ OK; L2-01 77,6/78 °C OK; L2-02 900/900 OK; L2-03 53,7/54 °C OK; L2-04 27,1/27 °C OK; L2-05 4138/4100 OK; L2-06 2083/2100 OK; L2-07 22,8/23 °C OK; L2-08 avain OK; L2-09 69,3/69,3 kJ OK; L2-10 167,6/170 kJ OK; L3-01 12,09/12 kg OK; L3-02 3,58/3,6 K OK; L3-03 3,27/3,3 m³ OK; L3-04 81,3/81 W OK; L3-05 0,599/0,60 W/K OK (selitys: löydös 14).
Esimerkki 374,6 → 3,7·10² OK. Tutkimusosa (9): kertaus, ennuste-1 26,8 ja 44,0 °C, ennuste-2 40,0 ja 63,1 °C, virhe 30,0 °C, siirto 29,09/29,1 kg, tarkistus-1, check-c2 35 °C, tarkistus-2 890,6/891, tarkistus-3: OK. Pohdintatehtävä (2): 419/419 kJ OK, rautavertailu OK.

### fy3-7
Harjoitukset (25): L1-01 400,8/401 kJ OK; L1-02 0,904/0,90 MJ OK; L1-03 15,03/15 MJ OK; L1-04 67,8/68 kJ OK; L1-05 333/333 kJ/kg OK; L1-06 avain OK; L1-07 avain OK; L1-08 0,602/0,602 kg OK; L1-09 4,2/4,2 kJ OK; L1-10 avain 10⁶ OK; L2-01 9,42/9,4 min OK; L2-02 278,9/280 kJ OK; L2-03 35,9/36 kg OK; L2-04 0,938/0,94 MJ OK; L2-05 334/334 kJ/kg OK; L2-06 0,398/0,40 kg OK; L2-07 14,35/14,4 K OK; L2-08 järjestys OK; L2-09 2083/2083,3 OK; L2-10 66,8/67 kJ OK; L3-01 9,68/9,7 °C OK; L3-02 27,03/27 K OK; L3-03 2,264/2,26 MJ/kg OK; L3-04 19,9/20 kJ OK; L3-05 23,5/23,5 g OK.
Esimerkki 2,34/2,34 MJ/kg OK. Tutkimusosa (10): pr-lampo 21 s, pred-1, pred-2, pred-3, virhe 66,8 kJ, siirto 188,3/188 W, check-1, check-c2, check-2 0,597/0,597 kg, check-3: OK. Pohdintatehtävä (2, käsitteellisiä) OK.

### fy3-8
Harjoitukset (25): L1-01 2,88/2,9 mm OK; L1-02 −51,75/−52 mm OK; L1-03 0,85/0,85 mm OK; L1-04 0,84/0,84 l OK; L1-05 0,3375/0,34 mm OK; L1-06 avain OK; L1-07 avain OK; L1-08 2,3/2,3 mm OK; L1-09 15/15 mm OK; L2-01 52,08/52 m OK; L2-02 3,024/3,0 cm³ OK; L2-03 36/36 °C OK; L2-04 12/12 OK; L2-05 45,0/45 OK; L2-06 22,9/22,9 OK; L2-07 10,417/10,4 m, toleranssin sisällä, pyöristyssuunta: löydös 4; L2-08 avain 1,5 OK; L2-09 53,3/53,3 °C OK; L2-10 60/60 mm OK; L2-11 0,48 m, avain 10⁰ OK; L3-01 120/120 °C OK; L3-02 20/20 µm OK; L3-03 457/460 cm³ OK; L3-04 13,2/13,2 mm OK (b 18 mm; kenttä: löydös 2); L3-05 75,9/75,9 mm OK (b 2,5 %, c 12,9 mm).
Esimerkki 86,4 → 87 mm OK. Tutkimusosa (11): kertaus 60 K, pred-1, pred-2, pred-3, olomuodot, virhe 1,84 mm, siirto 44/44 mm, check-1, check-c2, check-2 23/23, check-3: OK. Pohdintatehtävä (1): 21,25/21 mm OK.

Kaikki OK. "Avain" = käsitteellinen tehtävä, oikea vaihtoehto ja palautteet tarkistettu.

### fy3-9 (24 tehtävää)
L1-01 67,33→67,3; L1-02 13,71→13,7; L1-03 80→80; L1-04 2,593→2,6; L1-05 87,31→87,3; L1-06 avain; L1-07 0,631→0,63; L1-08 avain; L1-09 2,88→2,9.
L2-01 2,02→2,0; L2-02 89,7→90; L2-03 2,009→2,0; L2-04 890→890; L2-05 126,6–126,9→127; L2-06 1,99→2,0; L2-07 −276→−276; L2-08 avain; L2-09 149,3→149; L2-10 1,50→1,5 (esimerkkiaineiston sovitus: 3,924 origon kautta, vapaa 3,840 ja 32,3 kPa, poikkeamat 51 ja enintään 19 kPa, ennuste 2358 kPa).
L3-01 5,885→5,9; L3-02 202,1→202; L3-03 29,9→29,9; L3-04 75,9→76; L3-05 30,4→30.
Esimerkki 1,036→1,0 l; lähtölippu 160 kPa.
Tutkimus (13): kertaus 2,02 kN; pred-1, pred-2, pred-3, exp-2, ruisku, virhe, check-1, check-c2 avain; siirto 1,069→1,07; check-2 120→120; johtopaatos ja check-3 mallivastaus.

### fy3-10 (24 tehtävää)
L1-01 10,93→10,9; L1-02 157,7→158; L1-03 0,00896→0,00896; L1-04 323,8→324; L1-05 9,66→9,7; L1-06 avain; L1-07 2,314→2,3; L1-08 avain; L1-09 3,047→3,05.
L2-01 179,6→180; L2-02 27,93→27,9; L2-03 555,3→555; L2-04 0,0241→0,024; L2-05 5,47→5,5; L2-06 4,96→4,95 (origon kautta 5,00; toleranssissa); L2-07 avain; L2-08 avain; L2-09 1,667→1,67; L2-10 avain.
L3-01 1,298→1,3; L3-02 10,96→11; L3-03 0,719→0,72; L3-04 27,87→28; L3-05 7,379→7,4.
Esimerkki 0,2073 mol ja 0,83 g; lähtölippu 0,601.
Tutkimus (15): kertaus 150 kPa; pred-n, punnitus-vertailu, pred-1, taulukko, virhe, check-1, check-c2 avain; punnitus 0,2075→0,2075; exp-2 50→50; laske-r 8,302→8,3; siirto 2645→2640; check-2 3,0→3,0; johtopaatos ja check-3 mallivastaus.

### fy3-11 (24 tehtävää)
L1-01 12,0→12,0; L1-02 171,7→172; L1-03 37,2→37,2; L1-04 750→750; L1-05 21,67→21,7; L1-06 avain; L1-07 avain; L1-08 3,25→3,25; L1-09 202,65→200.
L2-01 41,04→41,0; L2-02 9,0→9,0; L2-03 500→500; L2-04 720→720; L2-05 31,4→31,4; L2-06 avain; L2-07 20,9→20,9; L2-08 avain; L2-09 0,60→0,60; L2-10 7,5→7,5.
L3-01 120→120; L3-02 9,60→9,6; L3-03 12,04→12,0; L3-04 2,743→2,74; L3-05 0,74→0,74.
Esimerkki 38,0 % ja 310 MW, 88,0 % ja 60 MW; lähtöliput 100 J sekä 18 kW ja 42 kW.
Tutkimus (13): kertaus 250 J; pred-1 300 J; exp-1 400→400; exp-2 η = 15 %; virhe 360 J; suunnittele 800→800; siirto 22,5→22,5; check-2 450→450; pred-2, check-1, check-c2 avain; johtopaatos ja check-3 mallivastaus.

### fy3-12 (23 tehtävää)
L1-01 432→432; L1-02 1,20→1,2; L1-03 30→30; L1-04 49→49; L1-05 239→239; L1-06, L1-07, L1-08 avain; L1-09 210→210.
L2-01 −20→−20; L2-02 149,2→149; L2-03 211,7→212; L2-04 3,4→3,4; L2-05 6,98→7,0; L2-06 57,6→57,6; L2-07 0,350→0,35 (pienimmän neliösumman sovitus origon kautta 0,3505); L2-08 60/216/288/459 W, järjestys OK; L2-09 52,02→52,02.
L3-01 20,05→20; L3-02 0,139→0,139; L3-03 983,9→984; L3-04 0,343→0,34; L3-05 16,27→16,3 (Stefanin–Boltzmannin laista 16,4; taulukon viisi arvoa täsmäävät).
Esimerkki 1454,4 W ja 34,9 kWh; lähtölippu 300 W.
Tutkimus (13): pr-tasapaino −3,0 kJ; pred-1, pred-2, tase, check-1, check-c2 avain; tase-ennusta 150→150; epatasapaino 3,0→3,0; virhe 45 W; siirto 0,4608→0,461; check-2 140→140; johtopaatos ja check-3 mallivastaus.

Yhteensä 158 kohtaa: 95 tehtävää, 54 tutkimuksen kysymystä, 4 esimerkkiä ja 5 lähtölipun kysymystä.

### fy3-13
L1-01 −272,22 °C → −272 °C OK; L1-02 0,3667 kPa/°C → 0,367 kPa/°C OK; L1-03 5,25 °C → 5,25 °C OK; L1-04 13,0 °C → 13 °C OK; L1-05 0,893 % → 0,89 % OK; L1-06 avain OK; L1-07 77,35 K → 77,4 K OK; L1-08 avain OK; L1-09 −273,15 °C → −273,15 °C OK; L2-01 −255,97 °C → −256 °C OK; L2-02 14,14 °C → 14 °C OK; L2-03 −270 °C → −270 °C OK; L2-04 18 % → 18 % OK; L2-05 −274,46 °C → −274 °C OK; L2-06 −302,2 °C → −302 °C OK; L2-07 −370 °C → −370 °C OK; L2-08 avain OK; L2-09 −272,73 °C → −272,727 °C OK; L2-10 54,88 kPa → 54,884 kPa OK; L3-01 20,31 °C → 20,3 °C OK; L3-02 28,19 kPa → 28,2 kPa OK; L3-03 1,858 kertaa → 1,86 kertaa OK; L3-04 10,73 °C → 10,7 °C OK; L3-05 −17,49 °C → −17,5 °C OK; tutkimus: kertaus avain OK; tutkimus: ennuste-1 avain OK; tutkimus: ennuste-2 avain OK; tutkimus: aineisto/ääriviivat avain OK; tutkimus: suora −275,8 → −276 OK; tutkimus: epävarmuus 18,08 → 18 OK; tutkimus: virhe avain OK; tutkimus: siirto −276,9 → −277 OK; tutkimus: tarkistus-1 avain OK; tutkimus: check-c2 avain OK; tutkimus: tarkistus-2 −282,9 → −283 OK; esimerkki −276,0 ± 18,1 °C → −276 ± 18 °C OK; poistumislippu 0,36 → sama pyöristettynä OK.

### fy3-14
L1-01 16,7 kJ → 17 kJ OK; L1-02 83,5 kJ → 84 kJ OK; L1-03 59,88 g → 60 g OK; L1-04 179,6 g → 180 g OK; L1-05 5,04 kJ → 5,0 kJ OK; L1-06 avain OK; L1-07 20,95 kJ → 21 kJ OK; L1-08 avain OK; L1-09 26,64 kJ → 26,64 kJ OK; L2-01 13,94 °C → 14 °C OK; L2-02 67,74 g → 68 g OK; L2-03 177,5 s → 180 s OK; L2-04 333,1 kJ/kg → 333 kJ/kg OK; L2-05 338,3 kJ/kg → 338 kJ/kg OK; L2-06 61,12 g → 61 g OK; L2-07 avain OK; L2-08 avain OK; L2-09 40,0 kJ → 40 kJ OK; L3-01 234,0 g → 234 g OK; L3-02 281,2 g → 281 g OK; L3-03 −3,50 °C → −3,5 °C OK; L3-04 335,1 kJ/kg → 335 kJ/kg OK; L3-05 29,2 °C → 29 °C OK; tutkimus: kertaus avain OK; tutkimus: ennuste-1 avain OK; tutkimus: ennuste-2 avain OK; tutkimus: koe-1 26,57 → 26,6 OK; tutkimus: koe-2 12,6 → 12,6 OK; tutkimus: virhe avain OK; tutkimus: siirto 39,90 → 39,9 OK; tutkimus: tarkistus-1 avain OK; tutkimus: check-c2 avain OK; tutkimus: tarkistus-2 40,06 → 40 OK; esimerkki 6,05 °C → 6,05 °C OK; poistumislippu 66,8 kJ; 12,5 g → sama pyöristettynä OK.

### fy3-15
L1-01 90,16 % → 90,2 % OK; L1-02 42,0 % → 42,0 % OK; L1-03 4,20 kW → 4,2 kW OK; L1-04 200 MW → 200 MW OK; L1-05 90,0 % → 90,0 % OK; L1-06 avain OK; L1-07 34,0 % → 34,0 % OK; L1-08 12,0 GWh → 12,0 GWh OK; L1-09 13,38 MW → 13,3824 MW OK; L2-01 108,7 MW → 109 MW OK; L2-02 43,08 % → 43,1 % OK; L2-03 166,7 t → 167 t OK; L2-04 7,160 t/s → 7,16 t/s OK; L2-05 90,0 % → 90,0 % OK; L2-06 1560 MW → 1560 MW OK; L2-07 36,59 % → 36,6 % OK; L2-08 avain OK; L2-09 42,86 % → 42,857 % OK; L2-10 avain OK; L3-01 205,5 MW → 206 MW OK; L3-02 13,64 kt → 13,6 kt OK; L3-03 87,72 kWh → 87,7 kWh OK; L3-04 131,9 MW → 132 MW OK; L3-05 1716 MW → 1716 MW OK; tutkimus: kertaus avain OK; tutkimus: pred-1 avain OK; tutkimus: pred-2 avain OK; tutkimus: ketju 248,4 → 248 OK; tutkimus: kaukolämpö 48 → 48 OK; tutkimus: kaukolämpötarve 130 → 130 OK; tutkimus: virhe avain OK; tutkimus: siirto 8,64 → 8,64 OK; tutkimus: check-1 avain OK; tutkimus: check-c2 avain OK; tutkimus: check-2 216 → 216 OK; esimerkki 228,2 / 0,380 / 371,8 → samat OK; poistumislippu 0,432 → sama pyöristettynä OK.

### fy3-16
L1-01 4,48 MJ → 4,5 MJ OK; L1-02 452 kJ → 450 kJ OK; L1-03 26,88 W → 27 W OK; L1-04 250,5 kJ → 250 kJ OK; L1-05 14,0 kW → 14 kW OK; L1-06 avain OK; L1-07 avain OK; L1-08 251,4 s → 250 s OK; L1-09 678 kJ → 678,0 kJ OK; L2-01 1,617 kg → 1,7 kg OK; L2-02 648,8 kJ → 650 kJ OK; L2-03 0,857 kg/s → 0,86 kg/s OK; L2-04 91,08 g → 91 g OK; L2-05 75,56 % → 76 % OK; L2-06 138,6 W/K → 139 W/K OK; L2-07 2,913 h → 2,9 h OK; L2-08 avain OK; L2-09 900 J/(kg·K) → 900,0 J/(kg·K) OK; L2-10 2,444 h → 2,4444 h OK; L3-01 25,95 K → 26 K OK; L3-02 8,06 °C → 8,1 °C OK; L3-03 1,511 kg → 1,6 kg OK; L3-04 480,6 € → 480 € OK; L3-05 592,2 kW → 590 kW OK; tutkimus: pr-teho avain OK; tutkimus: pred-1 avain OK; tutkimus: pred-2 avain OK; tutkimus: käyrä 333 → 333 OK; tutkimus: taulukko rivit → rivit OK; tutkimus: löyly 85,7 → 85,7 OK; tutkimus: virhe avain OK; tutkimus: siirto 64,88 → 65 OK; tutkimus: check-1 avain OK; tutkimus: check-c2 avain OK; tutkimus: check-2 213 → 210 OK; esimerkki 2,415 h; 19 K/h → samat (pyöristettyinä) OK; poistumislippu 175,5 → sama pyöristettynä OK.

