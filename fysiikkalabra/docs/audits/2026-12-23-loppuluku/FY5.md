# FY5: loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (opettajan lupa B 723). Vain raportti: sivuja tai sisältöä ei ole muutettu.
Polut ovat hakemiston `fysiikkalabra/content/fi/FY5/` alla, ellei toisin sanota.

## Tulos

- **Yhtään väärin laskettua vastausta tai väärää monivalinnan avainta ei löytynyt.** Kaikki 398 tehtävää, 7 koetehtävää ja
  4 Sovella-tehtävää on laskettu tehtävätekstistä. Yhdestäkään ei puutu lähtöarvoa.
- **Kahdessa rajatehtävässä vastaus on pyöristetty rajan yli** (kohdat 2 ja 3), ja vastauskenttä hylkää turvallisen arvon.
- Löydöksiä on 16: keskitasoa 5, pieniä 10, epävarmoja 1. Vakavia ei ole.
- Jokainen löydös on tarkistettu toiseen kertaan lähdetiedostosta ja laskulla tai kuvasta mittaamalla.

| Vakavuus | Merkitys |
|---|---|
| keskitaso | opiskelija voi jäädä jumiin, oppia väärin tai saada oikeasta vastauksesta hylkäyksen |
| pieni | epätarkkuus tai ristiriita, joka ei muuta vastausta |
| epävarma | voi olla tietoinen valinta |

**Lukutavan rajoitus:** laskut tehtiin tehtävätekstistä, mutta vastausavain oli näkyvissä samassa tiedosto-otteessa.
Ratkaisutiedostot luettiin vasta laskujen jälkeen.

## Keskitaso

### 1. fy5-14 L3-02: kitaran A-kieli ei soi taajuudella 444 Hz

`fy5-14/exercises/exercises.json:380`, sama rivi en- ja fi-easy-versioissa.

- **Nyt:** "Kitaristi soittaa A-kieltä yhtä aikaa $440\,\text{Hz}$:n viritysäänen kanssa …", vastaus $444\,\text{Hz}$.
- **Ongelma:** kitaran A-kielen perustaajuus on $110\,\text{Hz}$. Kurssin oma esimerkki käyttää tätä arvoa
  (`fy5-13/lesson.md:210`), joten opiskelija voi päätellä, että vastaus on mahdoton.
- **Ehdotus:** "Viulisti soittaa A-kieltä …" (viulun A-kieli on $440\,\text{Hz}$). Luvut ja ratkaisu eivät muutu, koska ratkaisu
  (`fy5-14/exercises/solutions.md:111`–`121`) puhuu vain kielestä.
- **Lasku:** $440 : 110 = 4$, eli viritysääni on kaksi oktaavia kitaran A-kielen yläpuolella. Vastaus $440 + 4 = 444\,\text{Hz}$ on viululle oikein.

### 2. fy5-17 L2-03: suurin pulssitaajuus on pyöristetty rajan yli

`fy5-17/exercises/exercises.json:171`; ratkaisu `fy5-17/exercises/solutions.md:79` (en `:81`, fi-easy `:79`).

- **Nyt:** "$3{,}9\,\text{kHz}$ eli noin $3900$ pulssia sekunnissa"; kenttä $3{,}9 \pm 2\,\%$.
- **Lasku:** $1540 : 0{,}40 = 3850\,\text{s}^{-1}$. Taajuudella $3900\,\text{s}^{-1}$ pulssien väli on $256\,\text{µs}$, mutta kaiku palaa vasta
  $260\,\text{µs}$:n kuluttua. Turvallinen arvo $3{,}8$ poikkeaa avaimesta $2{,}6\,\%$, joten kenttä hylkää sen.
- **Ehdotus:** vastaus "$3{,}8\,\text{kHz}$, pyöristetty alaspäin, koska kyseessä on yläraja (tarkempi arvo $3{,}85\,\text{kHz}$)".
  Kenttään `answer` 3.85 ja `tolerance` 0.02, jolloin $3{,}8$, $3{,}85$ ja $3{,}9$ kelpaavat.
- Muut FY5:n rajatehtävät pyöristävät jo turvalliselle puolelle (esim. `fy5-4/exercises/solutions.md:125` ja `sovella/solutions.md:24`).

### 3. fy5-2 L3-04 b: tikkaat liukuisivat jo vastauksen kohdalla

`fy5-2/exercises/exercises.json:287`; ratkaisu `fy5-2/exercises/solutions.md:228` ja `:229` (en `:309`, fi-easy `:229`).

- **Nyt:** "$4{,}6\,\text{m}$ tikkaiden alapäästä"; kenttä $4{,}6 \pm 2\,\%$.
- **Lasku:** $s = 4{,}575\,\text{m}$. Kohdassa $4{,}6\,\text{m}$ tarvittava kitkakerroin on $0{,}402 > 0{,}40$, joten tikkaat liukuvat.
  Turvallinen arvo $4{,}5$ poikkeaa avaimesta $2{,}2\,\%$, joten kenttä hylkää sen.
- **Ehdotus:** vastaus "$4{,}5\,\text{m}$, pyöristetty alaspäin, koska kyseessä on yläraja (tarkempi arvo $4{,}58\,\text{m}$)", kenttään `answer` 4.575 ja
  `tolerance` 0.02. Riville 229 "viimeiset noin $0{,}4\,\text{m}$" voi jäädä ($5{,}00 - 4{,}575 = 0{,}43$).
- Samalla lepokitkakertoimen merkintä $\mu$ → $\mu_0$ kuten muualla kurssissa.

### 4. fy5-2: lankun voimakuvion nuolet eivät ole mittakaavassa

`fy5-2/lesson.md:83`, kuva `fysiikkalabra/assets/pics/fy5/fy5-2-lankku.webp` (sama kaikissa kielissä).

- **Nyt:** kuvaus sanoo: "Nuolten pituudet ovat mittakaavassa: N2 on pidempi kuin N1, ja yhdessä ne ovat yhtä pitkät kuin G."
- **Mittaus (kuvan leveys 1600 px):** $N_1 \approx 133$, $N_2 \approx 250$ ja $G \approx 334$ painopisteestä kärkeen. Siis $N_1 + N_2 \approx 383$ eikä $334$.
  Varsien suhteen mukaan $N_1 : N_2 = r_2 : r_1 = 110 : 165 = 0{,}67$, mutta kuvassa suhde on $0{,}53$.
- **Ongelma:** kuva opettaa juuri tasapainoehtoa $N_1 + N_2 = G$, ja nuolista mitattuna ehto ei toteudu.
- **Ehdotus:** lyhennetään $N_2$ noin 200 pikseliin. Silloin $133 + 200 = 333$ ja $133 : 200 = 0{,}67$.
- Muut mitatut kuvat ovat kunnossa: `hirsi`, `two-radii`, `muutos`, `nyppyla`, `planeetat`, `paino` ja kokeen k2.

### 5. fy5-17 L3-05: aallonpituuden oletus on ristiriidassa itsensä kanssa

`fy5-17/exercises/exercises.json:424`, sama rivi en- ja fi-easy-versioissa.

- **Nyt:** "aallonpituus on kaikilla osuuksilla noin $200\,\text{km}$ valtamerellä ja yli $10\,\text{km}$ myös rannikolla".
- **Lasku:** jaksonaika säilyy, joten $\lambda \sim \sqrt{h}$. Jos $\lambda = 200\,\text{km}$ syvyydessä $4000\,\text{m}$, se on $100\,\text{km}$ syvyydessä
  $1000\,\text{m}$ ja $22\,\text{km}$ syvyydessä $50\,\text{m}$. Se ei siis ole "kaikilla osuuksilla noin $200\,\text{km}$".
- **Ehdotus:** "aallonpituus on valtamerellä noin $200\,\text{km}$ ja rannikollakin yli $10\,\text{km}$, eli kaikilla osuuksilla paljon suurempi kuin
  veden syvyys". Vastaus $57\,\text{min}$ ja ratkaisu eivät muutu.

## Pieni

### 6. fy5-1 L1-07: "oven reunan suuntainen" naru

`fy5-1/exercises/exercises.json:79`, sama rivi en- ja fi-easy-versioissa.
- Nyt: naru vetää kahvaa kohti saranoita "(naru on oven reunan suuntainen ja kiinnitetty kahvaan)".
- Oven reunana ymmärtää helposti kahvan viereisen pystyreunan. Silloin naru olisi pystysuora eikä vetäisi kohti saranoita.
- Ehdotus: "(naru on vaakasuora ja kiinnitetty kahvaan)". Momentti on nolla kummassakin tulkinnassa, joten avain on oikein.

### 7. fy5-2 L2-05 b: "suoraan verrannollisesti"

`fy5-2/exercises/solutions.md:133` (en `:190`, fi-easy `:136`).
- Nyt: "Siksi $N_1$ pienenee suoraan verrannollisesti paikkaan $x$". Ehdotus: "Siksi $N_1$ pienenee lineaarisesti, kun $x$ kasvaa".
- Lasku: $N_1 = 656{,}6\,\text{N} - (202{,}5\,\text{N/m})\,x$. Vakiotermi ei ole nolla, joten suureet eivät ole verrannollisia. Sama ratkaisu käyttää
  vakiotermiä rivillä 134.

### 8. fy5-3 L1-06: nopeuden suunta perustellaan voimalla

`fy5-3/exercises/solutions.md:126` (en `:136`, fi-easy `:126`).
- Nyt: nopeus "ei osoita myöskään poispäin keskipisteestä, koska mikään voima ei työnnä kappaletta ulospäin".
- Tästä voi oppia, että nopeus on voiman suuntainen. Ympyräliikkeessä voima osoittaa keskipisteeseen, mutta nopeus ei.
- Ehdotus: "… koska kappaleen etäisyys keskipisteestä ei kasva". Se on sama perustelu kuin edellisessä kappaleessa (rivi 124).

### 9. fy5-12 L3-01: matkaero ei kasva koko kävelyn ajan

`fy5-12/exercises/solutions.md:93` (en `:99`, fi-easy `:93`).
- Nyt: "Kun kuulija kävelee vasemmalta oikealle, matkaero kasvaa nollasta kohti arvoa $d$ kummallakin puolella keskinormaalia".
- Vasemmalta tullessa matkaero ensin pienenee nollaan ja kasvaa vasta keskinormaalin jälkeen.
- Ehdotus: "Kun kuulija etääntyy keskinormaalilta kummalle puolelle tahansa, matkaero kasvaa nollasta kohti arvoa $d$". Vastaus 6 on oikein.

### 10. fy5-3 L2-06: välitulos 3075 ja vastaus 3,07 eivät sovi yhteen

`fy5-3/exercises/solutions.md:199` (en `:213`, fi-easy `:199`).
- Nyt: "$= 3075\,\text{m/s}$" ja vastaus "$3{,}07\,\text{km/s}$". Opiskelija pyöristää luvun 3075 luvuksi 3,08.
- Ehdotus: "$= 3074{,}5\,\text{m/s}$". Lasku: $2\pi \cdot 42{,}16 \cdot 10^6 : 86\,160 = 3074{,}5$. Vastaus on oikein.

### 11. fy5-15 L1-04: sama ongelma, 2,55 ja 0,00025

`fy5-15/exercises/solutions.md:37` (sama rivi en- ja fi-easy-versioissa).
- Nyt: "$2{,}55 \cdot 10^{-4}\,\text{W/m}^2 = 0{,}000255\,\text{W/m}^2$" ja vastaus "$0{,}00025\,\text{W/m}^2$".
- Ehdotus: "$2{,}546 \cdot 10^{-4}\,\text{W/m}^2$". Lasku: $2{,}0 : (4\pi \cdot 25^2) = 2{,}546 \cdot 10^{-4}$. Vastaus on oikein.

### 12. fy5-5: taulukon $g$ ei tule taulukon arvoista

`fy5-5/lesson.md:139` ja taulukko `:141`–`:147` (sama en- ja fi-easy-versioissa).
- Nyt: $g$ "on laskettu kaavasta" taulukon massoista ja säteistä. Tarkistava opiskelija saa Maalle $9{,}79$ (taulukko $9{,}80$) ja Marsille
  $3{,}72$ (taulukko $3{,}71$).
- Lasku: $6{,}674 \cdot 10^{-11} \cdot 5{,}97 \cdot 10^{24} : (6{,}378 \cdot 10^6)^2 = 9{,}795$ ja Marsille $3{,}715$. Kuu, Jupiter ja Aurinko täsmäävät.
- Ehdotus: lisätään "Laskussa on käytetty tarkempia massoja kuin taulukossa, joten viimeinen numero voi poiketa omasta laskustasi."

### 13. fy5-8 L3-04: "ripustamalla siihen eri suuruisia voimia"

`fy5-8/exercises/exercises.json:311`, sama ilmaus en- ja fi-easy-versioissa.
- Voimaa ei ripusteta. Ehdotus: "ripustamalla siihen eri painoisia punnuksia".

### 14. fy5-15 `ennuste-1`: kirjoitusvirhe (vain fi)

`fy5-15/inquiry.json:67`: "Taso ei kuitenkaan jaeta neljällä" → "Tasoa ei kuitenkaan jaeta neljällä".

### 15. fy5-16 `ennuste-2`: kirjoitusvirhe (fi ja fi-easy)

`fy5-16/inquiry.json:103`: "ilman paksuja kuvuja" → "ilman paksuja kupuja".

## Epävarma

### 16. fy5-14 L2-05: kolme numeroa, vaikka hajonta on 1 m/s

`fy5-14/exercises/solutions.md:158` (en `:170`, fi-easy `:158`).
- Nyt: "$30{,}4\,\text{m/s}$, kolme merkitsevää numeroa kuten taajuuksissa". Seuraava rivi toteaa hajonnaksi noin $1\,\text{m/s}$, ja L2-04
  vastaa kahdella numerolla, koska taajuuksien erotus on pieni.
- Lasku: yksittäiset mittaukset antavat $29{,}3$–$31{,}5\,\text{m/s}$. Vastaus "noin $30\,\text{m/s}$" olisi johdonmukaisempi. Kenttä ($\pm 3\,\%$)
  hyväksyy sen jo.

## Ehdotukset uusiksi kuviksi

1. **fy5-2 L3-04, ratkaisu: tikkaiden voimakuvio.** Tikkaat seinää vasten, viisi voimaa, varret $s\cos\alpha$ ja $L\sin\alpha$. Tehtävä pyytää
   piirtämään kuvion, mutta ratkaisu kuvailee sen vain sanoin, joten opiskelija ei voi tarkistaa omaansa.
2. **fy5-14 L3-02, ratkaisu: huojunta taajuusakselilla.** Akselilla 436, 440 ja 444 Hz ja nuoli ylöspäin kiristettäessä kummastakin
   vaihtoehdosta. Kuva näyttää heti, miksi huojunta nopeutuu vain, jos kieli on viritysääntä korkeammalla.
3. **fy5-12 L3-01, ratkaisu: matkaero kuulijan paikan funktiona.** V-muotoinen käyrä, joka lähestyy arvoa $d$, ja vaakaviivat
   $\tfrac{1}{2}\lambda$, $\tfrac{3}{2}\lambda$ ja $\tfrac{5}{2}\lambda$. Kuusi leikkauspistettä ovat hiljaiset kohdat. Auttaa myös löydökseen 9.
4. **fy5-17, tsunamin teoria (`lesson.md:229` jälkeen): aalto matalaan veteen tullessa.** Merenpohjan profiili syvyyksillä 4000, 1000 ja 50 m
   ja aallonpituudet 200, 100 ja 22 km. Kuva näyttää, että nopeus ja aallonpituus pienenevät mutta jaksonaika säilyy (löydös 5).
5. **fy5-17 L2-03, ratkaisu: pulssien ajoitus.** Aikajana, jossa pulssi lähtee, kaiku palaa $260\,\text{µs}$:n kuluttua ja vasta sitten
   lähtee uusi pulssi. Kuva selittää kertoimen 2 ja sen, miksi vastaus on yläraja (löydös 2).

## Jätetty pois, koska korjaus on jo olemassa

- PR #1756, #1892, #1876, #1845, #1853 ja #1855 sekä haaran `claude/fy5-fy6-loput` ehdotukset A3–A5 ja A12–A15 (fy5-10:n "kireä" naru, fy5-11:n
  aaltokuvan selite, fy5-14:n "soitettu" sävel ja "äänirauralla").
- `2026-12-22-fysiikan-tarkistus/KORJAUKSET.md`: A5, B12, C24–C28 ja D9.
- Löydösten 1–9 ja 13–15 kohdat ovat vielä ennallaan haaroissa `5d-fy5`, `fy5-viimeistely`, `86-10-toteutus-fy5`,
  `48-7-esitiedot-fy5-fy6` ja `kieliversiot-fy5-fy6`. Kohtia 10–12 ja 16 ei verrattu haaroihin.

## Mitä tarkistettiin

- **fi:** kaikki 17 lukua, tutkimusosat, lopputehtävät, tehtävät, ratkaisut, Sovella ja koe kokonaan.
- **Kuvat:** kaikki FY5:n piirretyt kuvat ja `assets/pics/fy5`-kuvat katsottiin. Tehtäväkuvien lukemat täsmäävät ratkaisuihin.
- **en ja fi-easy:** tehtävien luvut, vastaukset, toleranssit, avaimet ja taulukot verrattiin koneellisesti suomeen: ei eroja, jotka
  muuttaisivat vastausta. Tekstit vain pistokokein löydösten kohdalta.
- **Ei tarkistettu:** simulaatioiden ajo, ulkoiset lähteet ja sivujen asettelu.

## Lasketut tehtävät

| Luku | Tehtävät | Määrä |
|---|---|---|
| fy5-1 | L1-01–10, L2-01–07, L3-01–05 | 22 |
| fy5-2 | L1-01–08, L2-01–08, L3-01–05 | 21 |
| fy5-3 | L1-01–12, L2-01–08, L3-01–05 | 25 |
| fy5-4 | L1-01–08, L2-01–09, L3-01–06 | 23 |
| fy5-5 | L1-01–09, L2-01–10, L3-01–05 | 24 |
| fy5-6 | L1-01–12, L2-01–09, L3-01–05 | 26 |
| fy5-7 | L1-01–09, L2-01–07, L3-01–05 | 21 |
| fy5-8 | L1-01–08, L2-01–08, L3-01–05 | 21 |
| fy5-9 | L1-01–10, L2-01–09, L3-01–05 | 24 |
| fy5-10 | L1-01–10, L2-01–09, L3-01–05 | 24 |
| fy5-11 | L1-01–08, L2-01–10, L3-01–05 | 23 |
| fy5-12 | L1-01–08, L2-01–10, L3-01–06 | 24 |
| fy5-13 | L1-01–09, L2-01–09, L3-01–05 | 23 |
| fy5-14 | L1-01–11, L2-01–09, L3-01–05 | 25 |
| fy5-15 | L1-01–09, L2-01–10, L3-01–05 | 24 |
| fy5-16 | L1-01–09, L2-01–10, L3-01–05 | 24 |
| fy5-17 | L1-01–09, L2-01–10, L3-01–05 | 24 |
| **Yhteensä** | | **398** |

Esimerkkikoe k1–k7 (70 p), omat tulokset:
- k2: $1635\,\text{N}$, $2616\,\text{N}$, $0{,}667\,\text{m}$, $6540\,\text{N/m}$, $0{,}602\,\text{s}$
- k3: $33{,}6\,\text{N}$, $85{,}5\,\%$, $7604\,\text{m/s}$, $94{,}9\,\text{min}$, $7671\,\text{m/s}$
- k4: kulmakerroin $4{,}016$, $g = 9{,}83\,\text{m/s}^2$, siirtymä $0{,}022\,\text{m}$
- k5: $215{,}6$, $392$, $588$, $1{,}75$ ja $43{,}9$
- k6: $333$, $336$, $2{,}9\,\%$, $0{,}67\,\%$, $12{,}7\,\text{dB}$
- k7: $0{,}020$, $63$, $7{,}5\,\text{min}$, $2{,}0\,\text{h}$, $95{,}0\,\text{dB}$, noin $150\,\%$ ja $9{,}9\,\%$
- k1: kaikkien monivalintojen avaimet täsmäävät.

Sovella s1–s4, omat tulokset:
- s1: $21\,\text{m}$, $2579\,\text{kg}$, $412$ ja $608\,\text{kNm}$, $1{,}9\,\text{t}$, $0{,}60^\circ$
- s2: $M = 1{,}904 \cdot 10^{27}\,\text{kg}$, $r = 1{,}602 \cdot 10^8\,\text{m}$
- s3: $k = 19{,}91\,\text{N/m}$, $m_0 = 14{,}0\,\text{g}$, nopeus $0{,}434\,\text{m/s}$
- s4: $250\,\text{Hz}$, $0{,}686\,\text{m}$, $5{,}2\,\text{Hz}$, $1{,}0\,\text{h}$
