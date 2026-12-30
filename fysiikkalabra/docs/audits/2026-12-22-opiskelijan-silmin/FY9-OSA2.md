# FY9 (osuus b) – riippumaton fysiikan tarkistus: löydökset

Osuus: `content/{fi,en,fi-easy}/units/fy9-{kaasut,aallot,sahkokentta,tasavirta,magnetismi-valo,moderni,harjoituskoe,koe}` ja `content/*/FY9/pankki/fy9-{kaasut,aallot,sahkokentta,tasavirta,magnetismi-valo,moderni}.json` sekä rutiinit jaksonaika, jousienergia, sähköteho, sähköenergia.
Rivinumerot ovat samat kaikissa kolmessa kielessä, ellei toisin sanota. Laskut: `laskut.py` (234 sovella-arvoa, 0 poikkeamaa) ja `laskut_pankki.py` (101 pankkiarvoa, 0 poikkeamaa).

Yhteensä 7 löydöstä: A 1, B 1, C 5. Yhtään väärää numerovastausta (answer/tolerance) ei löytynyt.

---

## A – virhe

### A1. Pitkittäinen rako kupariputkessa ei poista pyörrevirtajarrutusta (fy9-magnetismi-valo)

Sama väite neljässä paikassa, kaikissa kielissä:

| Tiedosto | Rivi | Nyt (fi, sanatarkasti) |
|---|---|---|
| `units/fy9-magnetismi-valo/inquiry.json` | 168 | ”Magneetti hidastuu, koska pyörrevirrat jarruttavat sitä; rako katkaisee virtojen reitin, joten raollisessa putkessa jarrutus on paljon pienempi.” (merkitty oikeaksi) |
| sama | 170 | ”… Rako estää virtaa kiertämästä putken ympäri, joten raollisessa putkessa jarrutus jää pieneksi. Seuraava aineisto kertoo, kuinka paljon.” |
| sama | 173–174 | väärä vaihtoehto ”Magneetti hidastuu yhtä paljon raollisessa ja ehjässä putkessa …”, palaute: ”Pyörrevirta kiertää koko putken ympäri, ja kapeakin rako katkaisee sen reitin. Silloin virta ei pääse kiertämään, ja siihen perustuva jarrutus heikkenee paljon.” |
| sama | 185 | taulukon rivi ”kupari, jossa pitkittäinen rako \| 0,62” (ehjä kupari 6,3 s, muovi 0,46 s) |
| sama | 211 | ”Rako katkaisee putken ympäri kiertävien virtojen reitin, joten jarrutus jää pieneksi.” |
| `units/fy9-magnetismi-valo/teacher.md` | 5 | ”… ja miksi rako poistaa jarrutuksen.” |
| `units/fy9-magnetismi-valo/sovella/tasks.json` (s16 d) | 2651 | ”Ennustaa, että putoamisaika on selvästi lyhyempi kuin ehjässä putkessa ja lähellä vapaata pudotusta, koska rako katkaisee pyörrevirtojen renkaat.” |
| sama | 2666 | ”… reaalinen putoamisaika on silti hieman yli 0,45 s rakoputkessa.” |
| `units/fy9-magnetismi-valo/sovella/solutions.md` | 1311 | ”Pitkittäinen rako katkaisee kuparirenkaat, joten virta ei voi kiertää putken ympäri. Pyörrevirrat heikkenevät ja kulkevat vain pieninä silmukoina raon vierellä. Vastusvoima on pieni, ja magneetti putoaa lähes vapaasti: putoamisaika on lähellä 0,45 s, vähän yli.” |

**Perustelu.** Putoavan magneetin ylä- ja alapuolella vuo muuttuu vastakkaisiin suuntiin, joten seinämän virta kiertää magneetin yläpuolella yhteen ja alapuolella vastakkaiseen suuntaan. Ehjässäkin putkessa seinämän läpi kulkeva kehänsuuntainen kokonaisvirta on nolla (∫E_φ dz ∝ Φ(+∞) − Φ(−∞) = 0). Kun putkessa on pitkittäinen rako, ylempi ja alempi virtavyöhyke sulkeutuvat toisiinsa raon reunoja pitkin: silmukka kiertää lähes koko kehän, laskeutuu raon reunaa, palaa vastakkaiseen suuntaan ja nousee toista reunaa. Silmukan lähdejännite on sama kuin kahden renkaan yhteensä, ja lisäresistanssi on vain kaksi lyhyttä pystysuoraa osuutta (pituus ≈ putken säde, kun kehät ovat 2πr). Jarrutus heikkenee siksi vain osan (suuruusluokka kymmeniä prosentteja), ei kymmenesosaan: rakoputkessa magneetti putoaa edelleen sekunteja, ei 0,62 s. Tämä on tunnettu ”yllätys” samassa demonstraatiossa. (Yksittäinen ohut rengas, jossa on rako, on eri tapaus: siinä virta ei voi kiertää. `inquiry.json` tarkistus-3 on siksi oikein.)
Jarrutuksen tarkka heikkeneminen riippuu putkesta, joten **opettaja päättää korjaustavan**; suositus on mitata koulun rakoputkella. Kaksi vaihtoehtoa:

**Vaihtoehto 1 (pienin muutos): poista rako ennusteesta ja aineistosta**, ja muuta s16 d:n pisteytys ja mallivastaus:

- `tasks.json:2651` fi: ”Ennustaa, että putoamisaika lyhenee jonkin verran mutta jää selvästi vapaata pudotusta pidemmäksi, koska virrat pääsevät yhä kiertämään seinämässä.”
  en: ”Predicts that the falling time becomes somewhat shorter but stays clearly longer than in free fall, because the currents can still circulate in the wall.”
  fi-easy: ”Ennustaa, että putoamisaika lyhenee vähän. Se on silti selvästi pidempi kuin vapaassa pudotuksessa, koska virrat pääsevät yhä kiertämään seinämässä.”
- `tasks.json:2666` fi: ”Toteaa, että ennusteen voi testata mittaamalla putoamisajan rakoputkessa ja vertaamalla sitä ehjän putken ja muoviputken aikoihin.”
  en: ”States that the prediction can be tested by measuring the falling time in the slit tube and comparing it with the times in the intact tube and the plastic tube.”
  fi-easy: ”Toteaa, että ennusteen voi testata. Putoamisaika mitataan rakoputkessa, ja sitä verrataan ehjän putken ja muoviputken aikoihin.”
- `solutions.md:1311` fi: ”Pitkittäinen rako estää virtaa kiertämästä koko putken ympäri, mutta pyörrevirrat eivät häviä. Magneetin yläpuolella virta kiertää yhteen suuntaan ja alapuolella vastakkaiseen, joten virta pääsee sulkeutumaan raon reunoja pitkin. Virran reitti pitenee vain vähän, joten vastusvoima pienenee jonkin verran: magneetti putoaa nopeammin kuin ehjässä putkessa mutta selvästi hitaammin kuin vapaassa pudotuksessa.”
  en: ”A longitudinal slit stops the current from circulating all the way around the tube, but the eddy currents do not vanish. Above the magnet the current circulates one way and below it the opposite way, so the current can close along the edges of the slit. Its path becomes only a little longer, so the drag force decreases somewhat: the magnet falls faster than in the intact tube but clearly more slowly than in free fall.”
  fi-easy: ”Pitkittäinen rako estää virtaa kiertämästä koko putken ympäri. Pyörrevirrat eivät silti häviä. Magneetin yläpuolella virta kiertää yhteen suuntaan ja alapuolella toiseen suuntaan. Siksi virta pääsee sulkeutumaan raon reunoja pitkin. Vastusvoima pienenee vähän. Magneetti putoaa nopeammin kuin ehjässä putkessa, mutta selvästi hitaammin kuin vapaassa pudotuksessa.”
- `inquiry.json:161–174` (ennuste): poista rakoa koskeva osa kysymyksestä ja vaihtoehdoista; `inquiry.json:185` poista taulukon rakorivi (”neljässä putkessa” → ”kolmessa putkessa”, myös otsikko ja `teacher.md:5, 24`); `inquiry.json:211` poista virke ”Rako katkaisee …”.

**Vaihtoehto 2: säilytä rako, mutta korjaa väite ja luku.** Rivin 185 aika mitatuksi arvoksi (odotettavissa sekunteja), oikeaksi vaihtoehdoksi ”rako heikentää jarrutusta vain vähän, koska virrat sulkeutuvat raon reunoja pitkin”, ja rivien 170, 174, 211 sekä `teacher.md:5` tekstit sen mukaan.

---

## B – harhaanjohtava

### B1. LEDin kynnysjännitteelle käytetään valosähköistä yhtälöä (pankki, fy9-moderni p-20)

`FY9/pankki/fy9-moderni.json` rivit 704, 715, 720 (fi, en, fi-easy).

Nyt (fi): 704 ”… Laske Planckin vakio suoran kulmakertoimesta, kun $eU_\text{k} = hf - W$ ja $e = 1{,}602 \cdot 10^{-19}\,\text{C}$.” · 715 ”… Suora ei kulje origon kautta, koska $eU_\text{k} = hf - W$. …” · 720 ”**Periaate:** Ehdosta $eU_\text{k} = hf - W$ saadaan $U_\text{k} = \dfrac{h}{e}f - \dfrac{W}{e}$, joten kulmakerroin on $k = \dfrac{h}{e}$ ja $h = ek$.”

**Perustelu.** $W$ on samassa jaksossa määritelty metallin irrotustyöksi (`unit.md`: ”$W$ metallin irrotustyö”), ja yhtälö $hf = W + E_\text{k,max}$ on valosähköisen ilmiön yhtälö. LEDissä ei irroteta elektroneja metallista; malli on $eU_\text{k} \approx E_\text{g} \approx hf$ (fy8-6 ja fy9-moderni `unit.md`: ”LEDin kynnysjännitteellä $eU_\text{k} \approx hf$”). Tehtävän suoran vakiotermi on −0,117 V, eli ”$W$” olisi 0,12 eV, mikä ei ole minkään aineen irrotustyö. Lukuarvo (6,675 · 10⁻³⁴ J s) on oikein; väärä on malli, joka opettaa sekoittamaan kaksi ilmiötä.

Uusi:
- fi 704: ”… Laske Planckin vakio suoran kulmakertoimesta, kun mallin $eU_\text{k} \approx hf$ mukaan suoran kulmakerroin on $\dfrac{h}{e}$ ja $e = 1{,}602 \cdot 10^{-19}\,\text{C}$.”
  715: ”Käytit pelkkää toista pistettä. Sovitettu suora ei kulje aivan origon kautta, koska $eU_\text{k} \approx hf$ on likimääräinen malli. Vain kulmakerroin antaa $\dfrac{h}{e}$, ja se saadaan kahden pisteen erotuksesta.”
  720: ”**Periaate:** Mallin $eU_\text{k} \approx hf$ mukaan $U_\text{k}$ kasvaa taajuuden mukana kulmakertoimella $k = \dfrac{h}{e}$, joten $h = ek$. Sovitteen pieni vakiotermi ei vaikuta kulmakertoimeen.”
- en 704: ”… Calculate Planck's constant from the slope of the line: in the model $eU_\text{k} \approx hf$ the slope is $\dfrac{h}{e}$, and $e = 1.602 \cdot 10^{-19}\,\text{C}$.”
  715: ”You used only one of the points. The fitted line does not pass exactly through the origin, because $eU_\text{k} \approx hf$ is an approximate model. Only the slope gives $\dfrac{h}{e}$, and it is obtained from the difference of two points.”
  720: ”**Principle:** In the model $eU_\text{k} \approx hf$ the threshold voltage grows with frequency with the slope $k = \dfrac{h}{e}$, so $h = ek$. The small constant term of the fit does not affect the slope.”
- fi-easy 704: ”… Laske Planckin vakio suoran kulmakertoimesta. Mallin $eU_\text{k} \approx hf$ mukaan suoran kulmakerroin on $\dfrac{h}{e}$. Lisäksi $e = 1{,}602 \cdot 10^{-19}\,\text{C}$.”
  715: ”Käytit vain toista pistettä. Suora ei kulje aivan origon kautta, koska $eU_\text{k} \approx hf$ on likimääräinen malli. Vain kulmakerroin antaa $\dfrac{h}{e}$. Kulmakerroin saadaan kahden pisteen erotuksesta.”
  720: ”**Periaate:** Mallin $eU_\text{k} \approx hf$ mukaan kulmakerroin on $k = \dfrac{h}{e}$. Siis $h = ek$. Sovitteen pieni vakiotermi ei muuta kulmakerrointa.”

---

## C – epätarkkuus

### C1. Järkevyystarkastelun vertailu ei täsmää (fy9-magnetismi-valo s16 b)

`units/fy9-magnetismi-valo/sovella/solutions.md:1297` (fi, en, fi-easy).
Nyt (fi): ”Nopeus on noin $3\,\%$ vapaan pudotuksen loppunopeudesta ($4{,}4\,\text{m/s}$), mikä vastaa aikojen suhdetta $0{,}45/6{,}8$.”
Lasku: 0,147 / 4,43 = 3,3 %, mutta 0,45 / 6,8 = 6,6 %. Aikojen suhde vastaa keskinopeuksien suhdetta (vapaan pudotuksen keskinopeus 1,00 m / 0,45 s = 2,2 m/s), ei loppunopeutta.
Uusi fi: ”Nopeus on noin $7\,\%$ vapaan pudotuksen keskinopeudesta ($2{,}2\,\text{m/s}$), mikä vastaa aikojen suhdetta $0{,}45/6{,}8$.”
en: ”The speed is about $7\,\%$ of the average speed in free fall ($2.2\,\text{m/s}$), which corresponds to the ratio of the times $0.45/6.8$.”
fi-easy: ”Nopeus on noin $7\,\%$ vapaan pudotuksen keskinopeudesta ($2{,}2\,\text{m/s}$). Tämä vastaa aikojen suhdetta $0{,}45/6{,}8$.”

### C2. Radonin keskimääräinen annos (fy9-moderni s1 c)

`units/fy9-moderni/sovella/solutions.md:39` (fi, en, fi-easy).
Nyt (fi): ”Se on pieni verrattuna radonin noin $3\,\text{mSv}$:n keskimääräiseen osuuteen …”
Sama tehtävä käyttää keskiarvoa 5,9 mSv (STUK-A263), jossa sisäilman radonin osuus on noin 4 mSv; niin sanoo myös `FY8/fy8-13/lesson.md:297`.
Uusi fi: ”… radonin noin $4\,\text{mSv}$:n keskimääräiseen osuuteen …” · en: ”… the average share of radon, about $4\,\text{mSv}$, …” · fi-easy: ”… radoniin, jonka osuus on keskimäärin noin $4\,\text{mSv}$.”

### C3. ”lämmöksi” kahdessa pankkitehtävässä (CLAUDE.md, Energy into heat, P1)

Kumpikaan ei ole väärän vaihtoehdon teksti eikä `docs/physics-phrases-known/`-listalla; saman jakson `solutions.md` (kaasut:604, magnetismi-valo:1321) nimeää ilmauksen ”muuttuu lämmöksi” yleiseksi virheeksi.

a) `FY9/pankki/fy9-tasavirta.json:128` (p-4, palaute).
Nyt fi: ”Virta ei kulu lampuissa. Lamput muuttavat sähköenergiaa valoksi ja lämmöksi, mutta niiden läpi kulkee yhtä paljon varausta kuin niihin tulee.” · en: ”… They change electrical energy into light and heat, but …” · fi-easy: ”… Lamput muuttavat energiaa valoksi ja lämmöksi. …”
Uusi fi: ”… Lamput muuttavat sähköenergiaa valoksi ja sisäenergiaksi, mutta …” · en: ”… They change electrical energy into light and internal energy, but …” · fi-easy: ”… Lamput muuttavat sähköenergiaa valoksi ja sisäenergiaksi. …”

b) `FY9/pankki/fy9-magnetismi-valo.json:845` (p-24, kysymys).
Nyt fi: ”… Laske johdossa lämmöksi muuttuva häviöteho kilowatteina.” · en: ”… Calculate the power loss in the line that is converted to heat, in kilowatts.” · fi-easy: ”… Laske häviöteho kilowatteina. Se on teho, joka muuttuu johdossa lämmöksi.”
Uusi fi: ”… Laske johdossa sisäenergiaksi muuttuva häviöteho kilowatteina.” · en: ”… Calculate the power loss that is converted into internal energy of the line, in kilowatts.” · fi-easy: ”… Laske häviöteho kilowatteina. Se on teho, joka muuttuu johdossa sisäenergiaksi.”

### C4. Opettajan ohjeen tehtävä- ja pistemäärät eivät vastaa tehtäviä (fy9-kaasut)

`units/fy9-kaasut/teacher.md:14` ja `:36` (fi, en, fi-easy). `tasks.json`: 11 tehtävää, kaikki paitsi kuvaajatehtävä 15 p (myös *Kaksi suljettua astiaa* 5+6+4 ja *Lämmitetty kaasu sylinterissä* 4+4+4+3).
Nyt fi :14: ”Tehtävän loppu ja muut kahdeksan tehtävää ovat kotitehtäviä …” → ”… muut kymmenen tehtävää …” (en ”the other ten problems”, fi-easy ”muut kymmenen tehtävää”).
Nyt fi :36: ”… kaksi viimeistä tehtävää (*Kaksi suljettua astiaa* $11$ pistettä ja *Lämmitetty kaasu sylinterissä* $14$ pistettä) ovat lyhyempiä.” → poista lause (kaikki ovat 15 p) ja lisää *Heliumilla täytetty sääpallo* ja *Proomu joella ja merellä* laskutehtäviin. Samalla rivillä ”Muiden kahdeksan tehtävän tilanteet ja luvut ovat keksittyjä …” → ”Muiden kymmenen tehtävän …” (en ”the other ten problems”).

### C5. Opettajan ohjeen pistesumma (fy9-aallot)

`units/fy9-aallot/teacher.md:33` (fi, en, fi-easy).
Nyt fi: ”… muut seitsemän Osa II:n tyyppisiä (viisi $15$, yksi $12$ ja yksi $13$ pistettä), yhteensä $120$ pistettä.” `tasks.json`: kaikki seitsemän ovat 15 p (s7: 4+3+4+4, s8: 4+3+5+3), summa 20 + 7 · 15 = 125.
Uusi fi: ”… muut seitsemän Osa II:n tyyppisiä ($15$ pistettä kukin), yhteensä $125$ pistettä.” · en: ”… the other seven of the Part II type ($15$ points each), $125$ points in total.” · fi-easy: ”Muut seitsemän tehtävää ovat Osa II:n tyyppisiä ($15$ pistettä kukin). Yhteensä pisteitä on $125$.”

---

## Tarkistettu ja hylätty (ei löydöksiä)

- kaasut s5 b ”$30\,{}^\circ\text{C}$:n ilma antaisi noin 27 g/mol”: pelkällä Δp:llä 26,2, mutta kokonaispaineella 311 kPa lämpötilassa 303 K 26,6 ≈ 27. Hyväksyttävä.
- sähkökenttä pankki p-12 ja `unit.md` ”toinen puoli muuttuu latauksessa johtimien sisäenergiaksi”: pätee vakiojännitelähteestä ladattaessa; jätetty.
- C-14:n puoliintumisaika 5700 a (moderni) ja 5730 a (harjoituskoe s6): CLAUDE.md P9 sallii.
- magnetismi-valo s3: sovitteen vakiotermi 10,5 µT (pns) / 10,9 µT (luettu); vastaus toleranssin sisällä.
- LHC- ja OL3-aineistojen luvut (verkkolähteet) ja Ylen artikkelin luvut: ei voitu avata lähdettä; laskut annetuista luvuista oikein.

## Mitä tarkistettiin

| Kohde (fi luettu kokonaan) | Määrä | Tulos |
|---|---|---|
| Sovella-tehtävät (tasks.json + solutions.md: tehtäväteksti, vastaus, pisteytyskriteerit, Vastaus- ja Järkevyys-rivit, yleiset virheet) | 75 tehtävää, 293 kohtaa; 234 numeroarvoa laskettu uudelleen | 0 väärää arvoa; pistesummat = kohtien pisteet kaikissa |
| Pankki (6 aihetta) | 168 tehtävää: 101 numeerista (kaikki laskettu), 67 monivalintaa; kaikki väärien vastausten palautteet ja mistake-arvot | 0 väärää arvoa |
| inquiry.json (8 jaksoa) | 154 tehtäväaktiviteettia, joista 52 numeerista; koe: 24 kertaustestin tehtävää, harjoituskoe: Osa I 10 kohtaa | 0 väärää arvoa |
| unit.md (8), exit-ticket (7), teacher.md (8) | teksti, kaavat, pätevyysehdot, pohdinnan laskut | ks. C4, C5 |
| Rutiinit: jaksonaika, jousienergia, sähköteho, sähköenergia | mallipohjien kaavat, muunnokset ja virhepalautteet | ei löydöksiä |
| en ja fi-easy | jokainen löydös haettu samalta riviltä; pisteet ja tehtävämäärät verrattu | sama virhe kaikissa kielissä |

## Mitä ei tarkistettu

- Kuvat (SVG) ja simulaatiot: kuvaajista luettavat arvot otettiin ratkaisun nimeämistä lukemista, kuvaa itseään ei mitattu.
- solutions.md:n välivaiheet (Annettu, Periaate, Kaava, Muunnokset, Sijoitus) luettiin kokonaan vain jaksoista kaasut ja aallot (alkuosa); muissa tarkistettiin lopputulos, kriteerit, Vastaus ja Järkevyys.
- Sovella-tehtävien vihjeet (hints) vain kaasuista.
- en- ja fi-easy-versioita ei luettu kokonaan: käännöksen omia virheitä ei etsitty.
- Rutiinien generoituja lukuarvoja (`scripts/rutiini.py`) ei ajettu.
- Verkkolähteiden (TVO, CERN, Yle, YTL) nykysisältöä ei voitu tarkistaa.
