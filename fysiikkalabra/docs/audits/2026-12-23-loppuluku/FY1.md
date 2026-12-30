# FY1: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista. Vain raportti: sivuja tai sisältöä ei ole muutettu. Polut ovat hakemiston
`fysiikkalabra/content/fi/FY1/` alla, ellei toisin sanota.

## Tulos

- **Fysiikan virheitä ei löytynyt.** Kaikki 187 tehtävää, 7 koetehtävää ja 2 Sovella-tehtävää on laskettu itse ennen
  ratkaisun katsomista. Jokainen vastaus ja monivalinnan avain täsmää, eikä yhdestäkään tehtävästä puutu lähtöarvoa.
- **Tärkein löydös on aukko opetuksessa** (kohta 1): koe ja viisi muuta tehtävää vaativat kahden tuloksen vertaamista
  epävarmuuden avulla, mutta yksikään luku ei opeta sitä.
- Löydöksiä on 8: keskitasoa 2, pieniä 5, epävarmoja 1.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelija voi jäädä jumiin tai menettää pisteitä |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | teksti on oikein, mutta sen voi lukea väärin |

## Löydökset

### 1. Keskitaso: epävarmuusvälien vertaamista vaaditaan, mutta sitä ei opeteta

**Missä vaaditaan**
- `koe/tasks.json:125` (fy1-k1 g, 2 p): oikea vaihtoehto on "epävarmuusvälit ovat osittain päällekkäin"
- `fy1-3/exercises/exercises.json:439` (L3-05) ja `:293` (L2-08, eron vertaaminen epävarmuuteen)
- `fy1-8/exercises/exercises.json:225` (L2-05) ja `:373` (L3-04)
- `sovella/solutions.md:128` (fy1-s2 b) ja `koe/tasks.json:624` (fy1-k5 c)

**Mitä puuttuu:** sääntö on vain ratkaisuissa (`fy1-3/exercises/solutions.md:210`, `fy1-8/exercises/solutions.md:148`).
Sanaa "päällekkäin" tai vastaavaa ohjetta ei ole yhdessäkään `lesson.md`:ssä tai `inquiry.json`:ssa (fi, en ja fi-easy).
Lähin kohta on `fy1-8/lesson.md:84`, jossa mittausta verrataan ennusteeseen "epävarmuuden rajoissa", ei kahta mittausta toisiinsa.

**Ehdotus:** lyhyt alaotsikko lukuun fy1-3 rivin 163 jälkeen, ennen otsikkoa "Pyöristys", esimerkiksi:

> ### Kahden tuloksen vertaaminen
> Kahta mittaustulosta verrataan niiden epävarmuusväleillä. Jos välit $x_1 \pm \Delta x_1$ ja $x_2 \pm \Delta x_2$ menevät
> päällekkäin, mittaukset eivät osoita eroa: tulokset sopivat yhteen. Jos välit eivät mene päällekkäin, ero on suurempi
> kuin epävarmuusarviot selittävät. Esimerkiksi $3{,}18\,\text{s} \pm 0{,}12\,\text{s}$ ja $3{,}35\,\text{s} \pm 0{,}10\,\text{s}$
> sopivat yhteen, koska välit $3{,}06$–$3{,}30\,\text{s}$ ja $3{,}25$–$3{,}45\,\text{s}$ menevät osittain päällekkäin.

Lisäksi yksi rivi tiivistelmään. Sama en- ja fi-easy-versioihin.

**Lasku:** koe k1 g: $1{,}42 + 0{,}03 = 1{,}45 > 1{,}47 - 0{,}04 = 1{,}43$, joten välit menevät päällekkäin (avain oikein).
fy1-3 L3-05: $(2{,}74 - 0{,}05) - (2{,}60 + 0{,}05) = 0{,}04$, joten eivät mene (vastaus oikein).

### 2. Keskitaso: laskeminen ääriarvoilla tulee ensi kertaa vastaan kokeessa

- `koe/tasks.json:398` (fy1-k3 c, 5 p) ja `:624` (fy1-k5 c, 4 p) edellyttävät, että tulos lasketaan lähtöarvon suurimmalla ja
  pienimmällä arvolla. Mallivastaukset: `koe/solutions.md:205` ja `:274`.
- Luvut opettavat vaihteluvälin puolikkaan, lukeman epävarmuuden ja suhteellisen epävarmuuden, mutta eivät ääriarvoilla laskemista.
  Lähin harjoitus on fy1-4 L3-03 (`fy1-4/exercises/exercises.json:475`): siinä kaksi lukemavirhettä summautuu, mutta tulosta ei
  lasketa kahdesti.

**Ehdotus:** 2–3 virkettä lukuun fy1-7 vedensiirtomenetelmän yhteyteen tai lukuun fy1-8: "Kun lähtöarvossa on epävarmuutta, laske
tulos kahdesti: kerran arvolla, joka tekee tuloksesta suurimman, ja kerran arvolla, joka tekee siitä pienimmän." Vaihtoehto on
vihje koetehtävään.

**Lasku:** k3 c: $s = \dfrac{v_\text{A} v_\text{E} t_0}{v_\text{A} - v_\text{E}}$; $v_\text{E} = 3{,}0$ antaa $1800\,\text{m}$ ja $3{,}4$ antaa $2354\,\text{m}$.
k5 c: $96 : 13{,}5 = 7{,}11$ ja $96 : 11{,}5 = 8{,}35$ (g/cm³). Ratkaisujen luvut ovat oikein.

### 3. Pieni: tutkimuspolku lupaa yhden kysymyksen, mutta niitä on kaksi

`fy1-5/inquiry.json:447`, sama rivi en- ja fi-easy-versioissa.
- fi: "Lopuksi yksi nopea kysymys." → "Lopuksi kaksi nopeaa kysymystä."
- en: "Finally, one quick question." → "Finally, two quick questions."
- fi-easy: "Lopuksi on yksi nopea kysymys." → "Lopuksi on kaksi nopeaa kysymystä."

**Tarkistus:** `exit-ticket.json`-tiedostojen kysymysmäärät luvuissa 1–8 ovat 2, 2, 3, 2, **2**, 1, 2, 2. Muissa luvuissa teksti täsmää.

### 4. Pieni: välitulos 19,55 ja vastaus 19,5 eivät sovi yhteen

`fy1-2/exercises/solutions.md:126` (L2-05), en rivi 134, fi-easy rivi 126.
- Nyt: "$= 19{,}55\,\text{m/s}$" ja vastaus "$19{,}5\,\text{m/s}$". Opiskelija pyöristää luvun 19,55 luvuksi 19,6.
- Ehdotus: "$= 19{,}549\,\text{m/s}$" ja alkuun "$70{,}376\,\text{km/h}$".

**Lasku:** $38{,}0 \cdot 1{,}852 = 70{,}376$ ja $70{,}376 : 3{,}6 = 19{,}5489 \approx 19{,}5$. Vastaus on siis oikein. Vastauskenttä
(±2 %) hyväksyy myös luvun 19,6.

### 5. Pieni: väärä perustelu merkitseville numeroille

`fy1-1/exercises/solutions.md:226` (L1-10), en rivi 242, fi-easy rivi 226.
- Nyt: "$k \approx 109$, kolme merkitsevää numeroa kuten taulukon arvoissa."
- Ehdotus: "$k \approx 109{,}1$, neljä merkitsevää numeroa kuten säteessä $6\,378\,\text{km}$." Rivin 227 "Tulos $109$" voi jäädä.

**Lasku:** $695\,700 : 6\,378 = 109{,}078$. Säteessä 6 378 km on neljä merkitsevää numeroa ja luvussa 695 700 km vähintään neljä.

### 6. Pieni: atomiytimen koko on eri luvuissa eri

`fy1-2/lesson.md:137`, sama rivi en- ja fi-easy-versioissa.
- Nyt: "noin $10^{-15}\,\text{m}$"
- Ehdotus: "$10^{-15}$–$10^{-14}\,\text{m}$"

**Perustelu:** `fy1-1/lesson.md:157`, luvun 1 kuva `matter-ladder` ja `koe/solutions.md:4` antavat välin $10^{-15}$–$10^{-14}\,\text{m}$.
Vain vety-ydin eli protoni on noin $1{,}7 \cdot 10^{-15}\,\text{m}$, ja lyijy-ydin on noin $1{,}4 \cdot 10^{-14}\,\text{m}$.

### 7. Pieni: kuvaaja, jossa nimiö peittää suoran ja poikkeamia ei näe

`fy1-6/inquiry.json:321` (osio "Kuulan nopeus kuvista"), sama rivi en- ja fi-easy-versioissa.
- **Nimiö:** tekstin "sovitettu suora" valkoinen tausta peittää suoran yläpään, ja suorasta jää nimiön oikealle puolelle irrallinen
  piste. Ehdotus: nimiö suoran alapuolelle, esimerkiksi kohtaan (0,4 s; 2,5 m/s).
- **Teksti:** "pisteet eivät osu täsmälleen samalle suoralle", mutta kuvassa kaikki viisi pistettä näyttävät olevan suoralla.
  Ehdotus: lisätään virke "Poikkeamat ovat tässä niin pieniä, että niitä tuskin erottaa kuvaajasta."

**Lasku:** poikkeamat suorasta $v = 9{,}8t$ ovat 0,02; 0,04; −0,04; −0,02 ja 0,00 m/s. Kuvassa 1 m/s on 39 yksikköä, joten suurin
poikkeama on 1,6 yksikköä, kun pisteen säde on 6,5. Tehtävän vastaus 9,8 m/s² on oikein.

### 8. Epävarma: "koko matkan samalla nopeudella"

`fy1-6/exercises/solutions.md:126` (L1-06). Virkkeen "ne ovat koko matkan samalla nopeudella" voi lukea niin, että nopeus ei muutu,
vaikka virkkeen alku sanoo sen kasvavan.
- Ehdotus: "joten niiden nopeudet ovat joka hetki yhtä suuret". Vastaava en rivillä 128 ja fi-easy rivillä 126.

## Kuvaehdotukset (tärkein ensin)

1. **fy1-3, kohdan 1 uusi teksti.** Kaksi paria vaakasuoria epävarmuusjanoja samalla akselilla: ylempi pari menee osittain
   päällekkäin ("sopivat yhteen"), alemman väliin jää rako ("ero on suurempi kuin epävarmuudet selittävät"). *Miksi:* sama päättely
   toistuu kokeessa ja luvuissa 3 ja 8, ja kuvasta sen näkee yhdellä silmäyksellä.
2. **fy1-5, `lesson.md:39` jälkeen.** Kolme $(t, s)$-suoraa samassa koordinaatistossa: nouseva ($v > 0$), vaakasuora ($v = 0$) ja
   laskeva ($v < 0$). *Miksi:* luku kertoo negatiivisesta nopeudesta vain sanoin, ja laskeva $(t, s)$-suora näkyy kuvana vasta tehtävässä
   L2-08 ja kokeessa (k1 h).
3. **fy1-2, `lesson.md:160`.** Neliö, jonka sivu on 1 km = 1000 m, jaettuna ruutuihin, ja merkintä
   $1000 \cdot 1000 = 10^{6}$ ruutua. *Miksi:* kertoimen neliöinti unohtuu helposti, ja rutiiniharjoitus cm² → m² kaipaa samaa kuvaa.
4. **fy1-1, `lesson.md:67`.** Yksi kymmenpotenssien väli suurennettuna ($10^{3}$–$10^{4}$), raja noin kohdassa 3 ja esimerkki
   $8{,}8 \cdot 10^{3} \rightarrow 10^{4}$. *Miksi:* raja 3 eikä 5 jää tekstissä perustelematta. Kuvasta näkee, että 3 on akselilla
   välin puolivälissä ($\sqrt{10} \approx 3{,}2$).
5. **fy1-4, tehtävän L3-05 ratkaisu (`exercises/solutions.md:192`).** Mittauspisteet, keskisuora sekä jyrkempi ja loivempi suora.
   *Miksi:* tehtävä pyytää piirtämään kolme suoraa, mutta ratkaisussa ei ole mallikuvaa, johon omaa piirrosta voi verrata.

## Mitä tarkistettiin

- **Suomi:** kaikki 8 lukua (`lesson.md`, `inquiry.json`, `exercises.json`, `solutions.md`, `exit-ticket.json`), koe, Sovella ja
  5 rutiinipohjaa (24 muunnelmaa: kaavat, kertoimet ja virhepalautteet).
- **Kuvat:** kaikki 92 kuvakoodin kuvaa ja 3 tutkimuspolun kuvaajaa piirrettiin ja verrattiin tekstiin. Lukemat, avaimet ja
  mallisuorat täsmäävät kohtaa 7 lukuun ottamatta.
- **en ja fi-easy, pistokoe:** vastaukset, toleranssit ja avaimet verrattiin suomeen kaikissa tehtävissä ja vähintään
  kolminumeroiset luvut luvuissa, ratkaisuissa, kokeessa ja Sovella-tehtävissä. Ristiriitoja ei löytynyt. Kieltä ei luettu
  kokonaan (ks. #1873).
- **Aiempi tarkistus** (`2026-12-22-fysiikan-tarkistus`): FY1:n kohdat A1, B1–B4 ja C1–C3 ovat mainissa korjattuina.
- **Jätetty pois**, koska ne ovat jo avoimissa PR:issä: #1873 (kieliversiot), #1814, #1820, #1831 ja #1807.

**Ei tarkistettu:** simulaatioita ei ajettu, rutiinien arvottuja lukuja ei käyty läpi, valokuvia ei verrattu teksteihin eikä julkaistua
sivustoa avattu (verkko esti sen). Kuvat piirrettiin suoraan kuvakoodista, joten niiden asettelua valmiilla sivulla ei arvioitu.

## Lasketut tehtävät

Kaikissa oma tulos on sama kuin sivuston vastaus.

- **fy1-1 (23):** L1-01…L1-11, L2-01…L2-07, L3-01…L3-05
- **fy1-2 (24):** L1-01…L1-10, L2-01…L2-09, L3-01…L3-05
- **fy1-3 (24):** L1-01…L1-10, L2-01…L2-08, L3-01…L3-06
- **fy1-4 (23):** L1-01…L1-09, L2-01…L2-09, L3-01…L3-05
- **fy1-5 (23):** L1-01…L1-09, L2-01…L2-09, L3-01…L3-05
- **fy1-6 (23):** L1-01…L1-10, L2-01…L2-08, L3-01…L3-05
- **fy1-7 (25):** L1-01…L1-10, L2-01…L2-10, L3-01…L3-05
- **fy1-8 (22):** L1-01…L1-10, L2-01…L2-07, L3-01…L3-05
- **Koe:** k1 a–j (avaimet); k2 $-0{,}117\,\text{cm/min}$ ja 110 min; k3 643 s, 2,06 km ja 1,8–2,4 km; k4 $(1{,}42 \pm 0{,}03)\,\text{s}$;
  k5 $7{,}7\,\text{g/cm}^3$ ja 7,1–8,3; k6 $9{,}7\,\text{m/s}^2$ ja 42 km/h; k7 $(102 \pm 2)\,\mu\text{m}$ ja $784\,\text{kg/m}^3$. Pisteet yhteensä 70.
- **Sovella:** s1 $0{,}80\,\text{m/s}$ (sovitus 0,7998) ja vakiotermi $-0{,}16\,\text{m}$; s2 $(2{,}37 \pm 0{,}08)\,\text{s}$ ja $(2{,}40 \pm 0{,}07)\,\text{s}$.
