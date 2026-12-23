# Fysiikan tarkistus FY1–FY8: korjausehdotukset

Polut ovat hakemiston `fysiikkalabra/` alla. **Hyväksytty: B 557** (osat A, B ja C sekä alla olevat päätökset kohtaan D).

**Päätökset (D):** D1 nimi "keskivauhti" säilyy. D2 vain teksti (A4), simulaatio ennallaan. D3 ennallaan. D4 ehdotetut sanamuodot. D5 ennallaan. D6 "sisäenergia" → "muuttuu lämmöksi, joka siirtyy ympäristöön". D7 "suuri asunto". D8 "Kuulla ei ole ilmakehää eikä meriä, ja se pyörii hitaasti". D9 ennallaan. D10 lähdetarkistus erillisenä työnä, ei muutoksia ennen sitä. Muuttuvat kuvat (A2, A7, A12, C2) ja simulaatiot (A9, C39) näytetään opettajalle ennen julkaisua.
"fi 57 · en 57 · fi-easy 57" = rivinumerot kieliversioittain. JSON-tiedostoissa kenoviivat on kirjoitettava kahdennettuina; tässä ne näkyvät yksinkertaisina.
Kaavat ($…$) ovat ehdotuksissa samat kaikissa kielissä.

## A. Virheet (12)

### A1. FY1, luku 5 (Tasainen liike): keskivauhdin kaava voi antaa negatiivisen vauhdin
`content/{fi,en,fi-easy}/FY1/fy1-5/lesson.md`, fi 59 · en 59 · fi-easy 59 (fi-easy lisäksi 55)

**Nyt (fi):** kaavan nimi "keskivauhti", $v = \frac{\Delta s}{\Delta t}$, ja "missä $\Delta s$ on paikan muutos (m) ja $\Delta t$ sen aikaväli (s)."

**Uusi** (lisätään virke tämän virkkeen perään, kaava ja nimi ennallaan):
- fi: "Tasaisessa liikkeessä keskivauhti on $|\Delta s| : \Delta t$. Osamäärän $\Delta s : \Delta t$ etumerkki kertoo lisäksi suunnan."
- en: "In uniform motion the average speed is $|\Delta s| : \Delta t$. The sign of the quotient $\Delta s : \Delta t$ also tells the direction."
- fi-easy: "Tasaisessa liikkeessä keskivauhti on $|\Delta s| : \Delta t$. Osamäärän $\Delta s : \Delta t$ etumerkki kertoo suunnan."
- fi-easy 55 lisäksi: "Tasaisessa liikkeessä nopeus on sama kuin keskivauhti:" → "Tasaisessa liikkeessä keskivauhti on nopeuden suuruus:"

**Perustelu:** saman luvun esimerkissä $\Delta s = -8{,}0\,\text{m}$, $\Delta t = 4{,}0\,\text{s}$: osamäärä $-2{,}0\,\text{m/s}$ on nopeus, vauhti on $2{,}0\,\text{m/s}$. Nimi "keskivauhti" säilytetään, koska opettaja on päättänyt sen (`docs/fy1/kaavanimet.tsv`, 2026-11-12).

### A2. FY4, luku 2, tehtävän L1-06 vaihtoehtokuva: nollavektorin merkintä hajoaa
`lessons/FY4/fy4-2/figures.py:318` (yhteinen kaikille kielille)

**Nyt:** `r"\overline{a} = \\overline{0}"`
**Uusi:** `r"\overline{a} = \overline{0}"`
**Perustelu:** raakamerkkijonossa `\\` on LaTeXin rivinvaihto, joten kuvaan tulee "a =" ja erikseen sana "overline0".

### A3. FY4, luku 11, tehtävä L3-05 (törmäyskoe): väärä selitys keskinopeudelle
`content/{fi,en,fi-easy}/FY4/fy4-11/exercises/solutions.md`, fi 274 · en 294 · fi-easy 274

**Nyt (fi):** "…mikä on alle puolet alkunopeudesta $15{,}0\,\text{m/s}$, koska nopeus on pienentynyt keskivaiheilla nopeammin kuin tasaisessa hidastumisessa."

**Uusi** (vain koska-lause):
- fi: "…koska nopeus on pienentynyt suurimmaksi osaksi jo pysähtymisen alkupuoliskolla."
- en: "…because most of the speed was lost already during the first half of the stopping."
- fi-easy: "…koska nopeus on pienentynyt suurimmaksi osaksi jo pysähtymisen alkupuoliskolla."

**Perustelu:** $(t,v)$-pinta-ala $39{,}5 \cdot 0{,}020 = 0{,}79\,\text{m}$, keskinopeus $6{,}6 < 7{,}5\,\text{m/s}$. Ensimmäisten 60 ms:n aikana häviää $9{,}4\,\text{m/s}$ ja jälkimmäisten aikana $5{,}6\,\text{m/s}$. Keskelle symmetrisesti painottuva hidastuvuus antaisi tasan puolet.

### A4. FY4, luku 14 (Ilmanvastus): suurin ilmanvastus simulaatiossa ei ole viisinkertainen
`content/{fi,en,fi-easy}/FY4/fy4-14/lesson.md:147`

**Nyt (fi):** "…kuviossa se on kolminkertainen, esimerkissä lähes kolminkertainen ja simulaation mallissa suurimmillaan noin viisinkertainen."

**Uusi:**
- fi: "…kuviossa se on kolminkertainen, esimerkissä lähes kolminkertainen ja simulaation mallissa suurimmillaan noin viisinkertainen, kun varjo avataan vatsa alaspäin, ja jopa noin yhdeksänkertainen, kun se avataan pää edellä."
- en: "…in the diagram it is three times, in the example almost three times, and in the model of the simulation at most about five times when the parachute is opened belly down and up to about nine times when it is opened head down."
- fi-easy: "…Kuviossa se on kolminkertainen ja esimerkissä lähes kolminkertainen. Simulaation mallissa se on suurimmillaan noin viisinkertainen, kun varjo avataan vatsa alaspäin. Pää edellä avattaessa se on jopa noin yhdeksänkertainen."

**Perustelu:** `sim.js`:n malli uudelleen laskettuna (60/80/100 kg): vatsa 4,6/5,0/5,3 ja pää edellä 8,0/8,6/9,1 kertaa paino. `inquiry.json`:n "viisinkertainen" (80 kg, vatsa) on oikein. Ks. myös D2.

### A5. FY5, luku 6, tehtävä L2-09: Neptunuksen "poikkeama" Keplerin laista johtuu taulukkoarvoista
`content/{fi,en,fi-easy}/FY5/fy5-6/exercises/solutions.md`, fi 299 · en 339 · fi-easy 303

**Nyt (fi):** "Uloimmilla planeetoilla poikkeama on suurempi: Uranuksen suhde on noin $0{,}3\,\%$, Saturnuksen noin $1{,}3\,\%$ ja Neptunuksen noin $2{,}5\,\%$ Maan arvoa pienempi."

**Uusi:**
- fi: "Uloimmilla planeetoilla taulukon luvuista laskettu suhde poikkeaa enemmän, Neptunuksella noin $2{,}5\,\%$. Se ei ole poikkeama Keplerin laista: näillä planeetoilla taulukon keskietäisyys ja kiertoaika eivät vastaa tarkasti toisiaan."
- en: "For the outermost planets the ratio calculated from the table values deviates more, for Neptune by about $2.5\,\%$. This is not a deviation from Kepler's law: for these planets the mean distance and the orbital period in the table do not correspond exactly to each other."
- fi-easy: "Uloimmilla planeetoilla taulukon luvuista laskettu suhde poikkeaa enemmän. Neptunuksella ero on noin $2{,}5\,\%$. Se ei ole poikkeama Keplerin laista. Näillä planeetoilla taulukon keskietäisyys ja kiertoaika eivät vastaa tarkasti toisiaan."

**Perustelu:** NASAn yhteenvetotaulukon Neptunuksen 59 800 d on trooppinen kiertoaika; sideerinen on 60 189 d (NASAn Neptunus-sivu, avattu). Sideerisellä ajalla ja $a = 30{,}07\,\text{au}$ ero on noin $0{,}1\,\%$. Nykyinen teksti saa lukijan uskomaan, että massa tai muut planeetat aiheuttavat 2,5 %.

### A6. FY6, luku 14, tehtävä "Selitä etuvastus": hehkulampun sanotaan noudattavan Ohmin lakia
`content/{fi,en,fi-easy}/FY6/fy6-14/inquiry.json:601`

**Nyt (fi):** "Hehkulampun lanka noudattaa likimain Ohmin lakia, ja sen resistanssi kasvaa langan kuumetessa, joten lamppu rajoittaa itse virtaansa."

**Uusi:**
- fi: "Hehkulampun lanka ei noudata Ohmin lakia: sen resistanssi kasvaa langan kuumetessa, joten virta kasvaa hitaammin kuin jännite ja lamppu rajoittaa itse virtaansa."
- en: "The filament of a light bulb does not obey Ohm's law: its resistance grows as the filament heats up, so the current grows more slowly than the voltage and the bulb limits its own current."
- fi-easy: "Hehkulampun lanka ei noudata Ohmin lakia. Sen resistanssi kasvaa, kun lanka kuumenee. Siksi virta kasvaa hitaammin kuin jännite, ja lamppu rajoittaa itse virtaansa."

**Perustelu:** jos $R$ kasvaa jännitteen mukana, $I$ ei ole verrannollinen $U$:hun. Luku 3 sanoo, ettei Ohmin laki päde hehkulampulle.

### A7. FY6, luku 15, suojausluokan III merkki: kuvasta puuttuu III
`lessons/FY6/fy6-15/figures.py:217–251`, käyttö `inquiry.json:316` (yhteinen kaikille kielille)

**Nyt:** kuva on tyhjä vinoneliö. Vaihtoteksti ja palaute sanovat "vinoneliö, jonka sisällä on roomalainen numero kolme".

**Uusi** (funktioon `merkki`, ennen `return`-riviä):
```python
    if k == 3: f.tex(150, 100, r"\text{III}", "middle", size=40, w=90)
```
ja `sym_class3`:sta poistetaan viivoina piirretty III (muuten se näkyisi kahdesti taustakuvattomassa piirroksessa).

**Perustelu:** `ASETTELU.tsv` korvaa piirroksen muodot kuvalla `assets/pics/fy6/fy6-15-merkki-3.webp`, jossa on pelkkä vinoneliö (katsottu). Vain tekstinimiöt säilyvät. Uusi kuva näytettävä opettajalle.

### A8. FY7, luku 4, tehtävä L3-03: lanka ei pysy paikallaan Maan kentässä
`content/{fi,en,fi-easy}/FY7/fy7-4/exercises/solutions.md`, fi (kohta Periaate) · en 192 · fi-easy 176

**Nyt (fi):** "Lanka pysyy paikallaan, kun tämä voima on painon suuruinen."

**Uusi:**
- fi: "Paino kumoutuu, kun tämä voima on painon suuruinen. Pystykomponentin aiheuttama vaakasuora voima on noin $3{,}5$ kertaa painon suuruinen, joten lanka pysyy paikallaan vain, jos tuet estävät sitä liikkumasta sivulle."
- en: "The weight is balanced when this force equals the weight. The horizontal force caused by the vertical component is about $3.5$ times the weight, so the wire stays in place only if supports stop it from moving sideways."
- fi-easy: "Paino kumoutuu, kun tämä voima on painon suuruinen. Pystykomponentti työntää lankaa sivulle. Tämä voima on noin $3{,}5$ kertaa painon suuruinen. Lanka pysyy paikallaan vain, jos tuet estävät sitä liikkumasta sivulle."

**Perustelu:** $I = 1813\,\text{A}$: vaakasuora $IlB\sin 74^\circ = 0{,}092\,\text{N}$, paino $0{,}026\,\text{N}$. Vastaus 1,8 kA ei muutu.

### A9. FY7, luku 6, simulaatio: rakoputkeen piirretään suljetut virtarenkaat
`assets/sims/fy7/fy7-6/sim.js:144–146` ja `ring()` riviltä 157

**Nyt:** `ring(yc + hh / 2 + 10, wgt, 1); ring(yc - hh / 2 - 10, wgt, -1);` myös kun `m.putki === 'rako'`; renkaan takakaari kulkee raon yli.

**Uusi:**
```js
const draw = m.putki === 'rako' ? slitRings : ring;
draw(yc + hh / 2 + 10, wgt, 1); draw(yc - hh / 2 - 10, wgt, -1);
// ...
function slitRings(yr, wgt) {            // the slit breaks the loop: only small loops inside each wall
  if (yr < TOP + 4 || yr > BOT - 4) return;
  p.noFill(); p.stroke(...VIOLET); p.strokeWeight(Math.min(wgt, 2.5));
  for (const dx of [-13, 13]) p.ellipse(CX + dx, yr, 14, 10);
}
```
**Perustelu:** virta ei kulje raon yli, ja saman luvun teksti (`inquiry.json:85, 88`) sanoo raon katkaisevan putken ympäri kiertävät virrat. Koodia ei ole ajettu; ulkoasu katsottava.

### A10. FY8, luku 4: tummien kaistojen osuus on 16 %, ei 4 %
`content/{fi,en,fi-easy}/FY8/fy8-4/exercises/solutions.md`, fi 234 · en 244 · fi-easy 234

**Nyt (fi):** "Nyt tummille kaistoille osuu vain noin $4\,\%$ osumista (esimerkiksi $\tfrac{208}{5000} = 4{,}2\,\%$)."

**Uusi:**
- fi: "Nyt kullekin tummalle kaistalle osuu vain noin $4\,\%$ osumista (esimerkiksi $\tfrac{208}{5000} = 4{,}2\,\%$), neljälle yhteensä noin $16\,\%$."
- en: "Now only about $4\,\%$ of the hits land on each dark band (for example $\tfrac{208}{5000} = 4.2\,\%$), about $16\,\%$ on the four together."
- fi-easy: "Nyt kullekin tummalle kaistalle tulee vain noin $4\,\%$ osumista (esimerkiksi $\tfrac{208}{5000} = 4{,}2\,\%$). Neljälle tummalle kaistalle tulee yhteensä noin $16\,\%$."

**Perustelu:** $(191 + 208 + 213 + 208) : 5000 = 820 : 5000 = 16{,}4\,\%$.

### A11. FY8, luku 11 (Fissio): järkevyysarvio 210 MeV ei sovi reaktioon, jossa vapautuu kolme neutronia
**a)** `content/{fi,en,fi-easy}/FY8/fy8-11/lesson.md`, fi 302 · en 300 · fi-easy 304

**Nyt (fi):** "Tulos on myös samaa suuruusluokkaa kuin sidosenergiakuvaajasta saatava arvio: $236$ nukleonin sidosenergia nousee noin $0{,}9\,\text{MeV}$ nukleonia kohti, eli noin $210\,\text{MeV}$."

**Uusi:**
- fi: "Sama saadaan sidosenergioista: tuotteiden $1174\,\text{MeV} + 783\,\text{MeV}$ miinus uraanin $1784\,\text{MeV}$ on noin $173\,\text{MeV}$. Vapailla neutroneilla ei ole sidosenergiaa."
- en: "The binding energies give the same: $1174\,\text{MeV} + 783\,\text{MeV}$ for the products minus $1784\,\text{MeV}$ for uranium is about $173\,\text{MeV}$. Free neutrons have no binding energy."
- fi-easy: "Sama tulos saadaan sidosenergioista. Tuotteiden sidosenergia on $1174\,\text{MeV} + 783\,\text{MeV}$. Siitä vähennetään uraanin $1784\,\text{MeV}$, ja saadaan noin $173\,\text{MeV}$. Vapailla neutroneilla ei ole sidosenergiaa."

**b)** sama yleistys, `…/fy8-11/exercises/solutions.md`, fi 601 · en 627 · fi-easy 605
**Nyt (fi):** "Uraani-235:n kohdalla sidosenergia nukleonia kohti kasvaa noin $0{,}9\,\text{MeV}$, joten …"
**Uusi:**
- fi: "Jos uraani-235:n jakautuessa ei vapautuisi neutroneja, sidosenergia nukleonia kohti kasvaisi noin $0{,}9\,\text{MeV}$, joten …" (loppu ennallaan)
- en: "If no neutrons were released when uranium-235 splits, the binding energy per nucleon would increase by about $0.9\,\text{MeV}$, so …"
- fi-easy: "Oletetaan, että uraani-235:n jakautuessa ei vapautuisi neutroneja. Silloin sidosenergia nukleonia kohti kasvaisi noin $0{,}9\,\text{MeV}$." (seuraava virke ennallaan)

**Perustelu:** $141 \cdot 8{,}326 + 92 \cdot 8{,}513 - 235 \cdot 7{,}591 = 173{,}3\,\text{MeV}$ eli $0{,}73\,\text{MeV}$ nukleonia kohti.

### A12. FY8, luku 16: rautaa raskaampien alkuaineiden synnystä puuttuu hidas neutronisieppaus
`content/{fi,en,fi-easy}/FY8/fy8-16/lesson.md`: 224 (leipäteksti), 440 (yhteenveto), 141 (kuvan vaihtoteksti); vaihtoteksti muutetaan `lessons/FY8/fy8-16/figures.py:158`:ssa ja `content/{en,fi-easy}/…/figures.json:17`:ssä

**224, nyt (fi):** "…osa neutroneista muuttuu beeta miinus -hajoamisessa protoneiksi (luku …). Nopeaa neutronisieppausta tapahtuu supernovissa ja kahden neutronitähden törmäyksissä…"
**Lisätään ennen virkettä "Nopeaa…":**
- fi: "Noin puolet näistä ytimistä syntyy hitaassa neutronisieppauksessa punaisissa jättiläistähdissä."
- en: "About half of these nuclei form in slow neutron capture in red giant stars."
- fi-easy: "Noin puolet näistä ytimistä syntyy hitaasti: punaisissa jättiläistähdissä ytimet sieppaavat neutroneja pitkän ajan kuluessa."

**440, nyt (fi):** "…ja raskaammat syntyvät neutronisieppauksessa supernovissa ja neutronitähtien törmäyksissä."
- fi: "…ja raskaammat syntyvät neutronisieppauksessa punaisissa jättiläistähdissä, supernovissa ja neutronitähtien törmäyksissä."
- en: "…and the heavier ones form in neutron capture in red giant stars, in supernovae and in neutron star collisions."
- fi-easy: "Raskaammat alkuaineet syntyvät neutronisieppauksessa punaisissa jättiläistähdissä, supernovissa ja neutronitähtien törmäyksissä."

**141 (kuvan vaihtotekstin loppu):**
- fi: "…rautaa raskaammat ytimet syntyvät neutronisieppauksessa punaisissa jättiläistähdissä, supernovissa ja neutronitähtien törmäyksissä."
- en: "…nuclei heavier than iron form in neutron capture in red giant stars, in supernovae and in neutron star collisions."
- fi-easy: "…Sitä tapahtuu punaisissa jättiläistähdissä, supernovissa ja neutronitähtien törmäyksissä."

**Perustelu:** noin puolet rautaa raskaammista ytimistä syntyy s-prosessissa, pääosin AGB-vaiheen jättiläistähdissä (vakiintunut oppikirjatieto, ei erikseen haettu lähdettä). `inquiry.json`:n kultaa koskeva teksti kelpaa.

## B. Ehdolliset ja epätarkat väitteet (15)

### B1. FY1, luku 5: "kuljettu matka on $vt$" vain, kun $v > 0$
`content/*/FY1/fy1-5/lesson.md:52` ja `:183`
**Nyt (fi):** 52: "Kappaleen kulkema matka on $\Delta s = s - s_0 = vt$." 183: "- Kuljettu matka $\Delta s = vt$ on suoraan verrannollinen aikaan."
**Uusi:**
- fi 52: "Paikan muutos on $\Delta s = s - s_0 = vt$. Kun $v > 0$, se on myös kappaleen kulkema matka." 183: "- Kun $v > 0$, kuljettu matka $\Delta s = vt$ on suoraan verrannollinen aikaan."
- en 52: "The change in position is $\Delta s = s - s_0 = vt$. When $v > 0$, it is also the distance travelled by the object." 183: "- When $v > 0$, the distance travelled $\Delta s = vt$ is directly proportional to time."
- fi-easy: sama kuin fi.

**Perustelu:** kun $v < 0$, $vt$ on negatiivinen; luvun esimerkissä $-8{,}0\,\text{m}$, matka $8{,}0\,\text{m}$.

### B2. FY1, luku 5, Voyager 2: hidastuminen näkyy viimeisessä numerossa
`content/*/FY1/fy1-5/lesson.md:137`
**Nyt (fi):** "…vuosina 2018–2026 vain noin $0{,}1\,\text{km/s}$, mikä on tässä mitätöntä."
**Uusi:**
- fi: "…vuosina 2018–2026 noin $0{,}1\,\text{km/s}$. Siksi todellinen etäisyys on vajaat $0{,}1\,\text{AU}$ pienempi kuin mallin arvo."
- en: "…by about $0.1\,\text{km/s}$ over 2018–2026. The actual distance is therefore a little under $0.1\,\text{AU}$ smaller than the model value."
- fi-easy: "Vuosina 2018–2026 nopeus pienenee noin $0{,}1\,\text{km/s}$. Siksi todellinen etäisyys on vajaat $0{,}1\,\text{AU}$ pienempi kuin mallin arvo."

**Perustelu:** $a = GM/r^2 \approx 3{,}4 \cdot 10^{-7}\,\text{m/s}^2$, $\tfrac12 at^2 \approx 1{,}1 \cdot 10^{10}\,\text{m} = 0{,}07\,\text{AU}$: $144{,}89 - 0{,}07 = 144{,}82$.

### B3. FY1, luku 4: poikkeama suorasta ei vielä osoita kimmorajan ylitystä
`content/*/FY1/fy1-4/exercises/solutions.md`, fi 189 · en 225 · fi-easy 191
**Nyt (fi):** "…jousi ylikuormittuu eli venyy kimmoisen alueensa yli, jolloin venymä ei ole enää suoraan verrannollinen kuormaan ja jousi voi jäädä pysyvästi venyneeksi."
**Uusi:**
- fi: "…jousen lineaarinen alue ylittyy, eikä venymä ole enää suoraan verrannollinen kuormaan. Jos kuormaa lisätään vielä, jousi voi venyä pysyvästi."
- en: "…the linear range of the spring is exceeded, so the extension is no longer directly proportional to the load. If the load is increased further, the spring may stretch permanently."
- fi-easy: "Jousen lineaarinen alue ylittyy. Silloin venymä ei ole enää suoraan verrannollinen kuormaan. Jos kuormaa lisätään vielä, jousi voi venyä pysyvästi."

**Perustelu:** verrannollisuusraja ja kimmoraja ovat eri asioita; palautumista ei ole kokeiltu.

### B4. FY1, rutiinitehtävä (pinta-ala): järkevyystarkistus hylkää oikeita vastauksia
`content/*/FY1/rutiinit/fy1-r-sn.json:52`
**Nyt (fi):** "Pyöristä sivut kokonaisluvuiksi ja laske päässä: tuloksen pitää olla lähellä vastausta."
**Uusi:**
- fi: "**Järkevyys.** Pyöristä sivut kokonaisluvuiksi ensin alaspäin ja sitten ylöspäin ja laske tulot päässä: vastauksen pitää olla niiden välissä."
- en: "**Reasonableness.** Round the sides to whole numbers, first down and then up, and multiply in your head: the answer must lie between the two products."
- fi-easy: "**Onko järkevä?** Pyöristä sivut kokonaisluvuiksi ensin alaspäin ja sitten ylöspäin. Laske tulot päässä. Vastauksen pitää olla niiden välissä."

**Perustelu:** $1{,}52 \cdot 1{,}6$: arvio $2 \cdot 2 = 4$, vastaus 2,4 (arvio +65 %).

### B5. FY2, luku 8, tehtävä L2-11: elinkaariarvoa verrataan suoraan arvoon suhdeluvulla
`content/*/FY2/fy2-8/exercises/solutions.md`, fi 331 · en 375 · fi-easy 331
**Nyt (fi):** "…antaisi $8200\,\text{g}$, noin $55$ kertaa enemmän, joten suomalainen sähkö on näinä hetkinä hyvin vähäpäästöistä."
**Uusi:**
- fi: "…antaisi $8200\,\text{g}$. Luku $820$ on elinkaariarvo ja Fingridin arvio ei ole, joten tarkkaa kerrointa ei voi laskea, mutta suomalainen sähkö on näinä hetkinä hyvin vähäpäästöistä."
- en: "…would give $8200\,\text{g}$. The value $820$ is a life-cycle value and Fingrid's estimate is not, so an exact factor cannot be calculated, but Finnish electricity is very low in emissions at these moments."
- fi-easy: "…antaisi $8200\,\text{g}$. Luku $820$ on elinkaariarvo, mutta Fingridin arvio ei ole. Siksi tarkkaa kerrointa ei voi laskea. Suomalainen sähkö on kuitenkin näinä hetkinä hyvin vähäpäästöistä."

**Perustelu:** $8200 : 150 = 55$ vertaa eri rajauksia; sama ratkaisu (rivi 334) sanoo, ettei Fingridin arvio ole elinkaariarvo.

### B6. FY2, luku 6: tuulivoimaa voi säätää nopeasti alaspäin
`content/*/FY2/fy2-6/inquiry.json:388`
**Nyt (fi):** "Kumpaakaan ei voi säätää nopeasti: ydinvoiman säätö on hidasta ja tuulta ei voi lisätä."
**Uusi:**
- fi: "Kumpikaan ei sovi tuotannon nopeaan lisäämiseen: ydinvoimalaa ajetaan yleensä tasaisella teholla, eikä tuulivoimalasta saa enempää kuin tuuli antaa."
- en: "Neither is suited to increasing production quickly: a nuclear plant usually runs at steady power, and a wind turbine cannot give more than the wind provides."
- fi-easy: "Kumpikaan ei sovi tuotannon nopeaan lisäämiseen. Ydinvoimalaa ajetaan yleensä tasaisella teholla. Tuulivoimalasta ei saa enempää kuin tuuli antaa."

**Perustelu:** lapakulman säätö pienentää tuulivoimalan tehoa sekunneissa.

### B7. FY2, luku 5: "kuivan puun" kaksi lämpöarvoa
`content/*/FY2/fy2-5/lesson.md:143`
**Nyt (fi):** "Kuivemmasta puusta saa enemmän: MAFY-taulukossa kuivan puun lämpöarvo on $16{,}2\,\text{MJ/kg}$."
**Lisätään perään:**
- fi: "Täysin kuivan puun lämpöarvo on vielä suurempi, noin $19\,\text{MJ/kg}$."
- en: "Completely dry wood gives even more, about $19\,\text{MJ/kg}$."
- fi-easy: sama kuin fi.

**Perustelu:** tehtävän L2-05 aineistossa 0 % = 19,0 ja 10 % = 16,9 MJ/kg, joten 16,2 ei ole vedetöntä puuta.

### B8. FY3, luku 13: menetelmä (keskikohta) ja tulos (paras suora) eivät vastaa toisiaan
`content/*/FY3/fy3-13/lesson.md:61`
**Nyt (fi):** "Tulos ilmoitetaan keskikohdan ja puolen välin avulla:"
**Uusi:**
- fi: "Tulokseksi ilmoitetaan parhaan suoran antama arvo ja epävarmuudeksi puolet välin pituudesta:"
- en: "As the result you give the value from the best-fit line, and as the uncertainty half the length of the interval:"
- fi-easy: "Ilmoita tulokseksi parhaan suoran antama arvo. Epävarmuus on puolet välin pituudesta:"

**Perustelu:** ääriviivat $-258{,}7$ ja $-294{,}8$: keskikohta $-276{,}7 \approx -277$, mutta luku ilmoittaa $-276 \pm 18$. Muutos säilyttää kaikki luvut.

### B9. FY4, luku 17: alkukiihtyvyyden oletus puuttuu teoriasta
`content/*/FY4/fy4-17/lesson.md:193`
**Nyt (fi):** "Jos kappale vapautetaan, liikeyhtälö on heti vapautushetkellä, kun nesteen vastus on vielä nolla, $F_\text{noste} - G = ma$ …"
**Uusi** (virkkeen jälkeen, "…tiheämpi kuin neste uppoaa ja kevyempi nousee."):
- fi: "Yhtälö jättää huomiotta ympäröivän nesteen liikkeen. Todellisuudessa kiihtyvyys on pienempi, koska myös nestettä on saatava liikkeelle."
- en: "The equation ignores the motion of the surrounding liquid. In reality the acceleration is smaller, because some of the liquid must also be set in motion."
- fi-easy: "Yhtälö ei ota huomioon ympäröivän nesteen liikettä. Todellisuudessa kiihtyvyys on pienempi, koska myös nestettä on saatava liikkeelle."

**Perustelu:** pallolle ($\rho = 600$) lisätty massa: $a = 400g : 1100 = 3{,}6$, ei $6{,}5\,\text{m/s}^2$. Tehtävän L3-05 ratkaisu mainitsee oletuksen jo.

### B10. FY4, luku 12, yhteenveto: suurimman etumatkan ehto
`content/*/FY4/fy4-12/lesson.md`, fi 383 · en 381 · fi-easy 383
**Nyt (fi):** "- Kun takana oleva lähtee hitaampana, etumatka on suurimmillaan silloin, kun nopeudet ovat yhtä suuret, eikä se ole kohtaamishetki."
**Uusi:**
- fi: "- Kun takana oleva lähtee hitaampana ja kiihtyy lopulta nopeammaksi, etumatka on …" (loppu ennallaan)
- en: "- When the one behind starts slower and eventually becomes faster, the lead is …"
- fi-easy: "- Kun takana oleva kappale lähtee hitaampana ja tulee lopulta nopeammaksi, etumatka on …"

**Perustelu:** jos takana oleva pysyy hitaampana, etumatka kasvaa rajatta.

### B11. FY4, luku 9, tehtävä L2-10: 620 N näyttää lattian voimalta
`content/*/FY4/fy4-9/exercises/solutions.md`, fi 293 · en 327 · fi-easy 295
**Nyt (fi):** "…pysähtyminen kestää $0{,}5\,\text{s}$, voima on vain $620\,\text{N}$."
**Uusi:**
- fi: "…kokonaisvoima on vain $620\,\text{N}$ (lattian voima noin $1{,}3\,\text{kN}$)."
- en: "…the net force is only $620\,\text{N}$ (the force of the floor is about $1.3\,\text{kN}$)."
- fi-easy: "…kokonaisvoima on vain $620\,\text{N}$. Lattian voima on silloin noin $1{,}3\,\text{kN}$."

**Perustelu:** $620 + 690 = 1310\,\text{N}$; 620 N on alle painon.

### B12. FY5, luku 1, tehtävä L3-01: momentista ei seuraa, milloin poljetaan kovimmin
`content/*/FY5/fy5-1/exercises/solutions.md`, fi 175 · en 201 · fi-easy 175
**Nyt (fi):** "Siksi pyöräilijä painaa poljinta voimakkaimmin kammen ollessa edessä vaakasuorassa eli ajosuuntaan osoittaessaan."
**Uusi:**
- fi ja fi-easy: "Siksi sama pystysuora voima antaa suurimman momentin, kun kampi on edessä vaakasuorassa eli osoittaa ajosuuntaan."
- en: "This is why the same vertical force gives the greatest moment when the crank is horizontal at the front, that is, pointing in the direction of travel."

**Perustelu:** lasku koskee momentin vartta, ei polkijan voimaa.

### B13. FY6, Sovella s2 d: 3,15 A:n sulake ei todennäköisesti pala 4,3 A:lla
`content/*/FY6/sovella/solutions.md` fi 191 · en 205 · fi-easy 179, ja `sovella/tasks.json:276`
**Nyt (fi):** "…joten sulake todennäköisesti palaa ylivirran jatkuessa ja katkaisee piirin (…)."
**Uusi:**
- fi: "…joten kolmatta lamppua ei pidä kytkeä. Näin pieni ylitys ei välttämättä polta sulaketta pitkään aikaan (toiminta-aika riippuu sulakkeen tyypistä)."
- en: "…so the third lamp should not be connected. Such a small excess does not necessarily blow the fuse for a long time (the operating time depends on the type of the fuse)."
- fi-easy: "…Siksi kolmatta lamppua ei pidä kytkeä. Näin pieni ylitys ei välttämättä polta sulaketta pitkään aikaan. Toiminta-aika riippuu sulakkeen tyypistä."

`tasks.json`: sama lause; poistetaan "sulakkeen toiminta-aika on yksinkertaistettu, sillä pieni ylivirta voi kestää hetken", muu arviointiperuste ennallaan.
**Perustelu:** $4{,}3 : 3{,}15 = 1{,}36$; lasiputkisulakkeen on yleensä kestettävä 1,5-kertainen virta pitkään (standardiraja muistista, ks. D4). Tehtävä kysyy, toimiiko suojaus, joten mallivastauksen johtopäätös muuttuu.

### B14. FY6, luku 15: sulakkeen laukeaminen pienellä ylikuormalla ei ole varmaa
**a)** `content/*/FY6/fy6-15/lesson.md`, fi 237 · en 235 · fi-easy 245
**Nyt (fi):** "Näin pieni ylivirta ei katkaise virtaa heti, mutta sulake laukeaa, jos kuormitus jatkuu riittävän kauan."
**Uusi:**
- fi: "Näin pieni ylivirta ei katkaise virtaa heti. Sulake voi toimia vasta pitkän ajan kuluttua tai ei lainkaan, joten ylikuormaa ei saa jättää päälle sulakkeen varaan."
- en: "Such a small overcurrent does not cut off the current at once. The fuse may act only after a long time or not at all, so an overload must not be left on in the hope that the fuse will act."
- fi-easy: "Näin pieni ylivirta ei katkaise virtaa heti. Sulake voi toimia vasta pitkän ajan kuluttua tai ei lainkaan. Siksi ylikuormaa ei saa jättää päälle sulakkeen varaan."

**b)** `…/fy6-15/inquiry.json:178`
**Nyt (fi):** "…mutta yhdessä virta on $13{,}9\,\text{A}$, joten sulake katkaisee virran ennen kuin johto kuumenee liikaa."
**Uusi:**
- fi: "…mutta yhdessä virta on $13{,}9\,\text{A}$ eli yli sulakkeen nimellisvirran, joten laitteita ei pidä käyttää samaan aikaan."
- en: "…but together the current is $13.9\,\text{A}$, more than the rated current of the fuse, so the devices should not be used at the same time."
- fi-easy: "…mutta yhdessä virta on $13{,}9\,\text{A}$, yli sulakkeen nimellisvirran. Siksi laitteita ei pidä käyttää samaan aikaan."

**Perustelu:** $19{,}6 : 16 = 1{,}22$ ja $13{,}9 : 10 = 1{,}39$ ovat alle taatun toimintarajan (noin 1,45).

### B15. FY8, luku 14: "150 000-kertainen" vain violetille valolle
`content/*/FY8/fy8-14/lesson.md`, fi 224 · en 224 · fi-easy 256
**Nyt (fi):** "Energia on noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna"
**Uusi:**
- fi ja fi-easy: "Energia on noin $150\,000$–$300\,000$-kertainen näkyvän valon fotoniin verrattuna"
- en: "This energy is about $150\,000$–$300\,000$ times that of a photon of visible light"

**Perustelu:** $511\,\text{keV} : (1{,}7\ldots3{,}3\,\text{eV})$.

## C. Pienet

Rivit ovat fi-tiedoston; en- ja fi-easy-versiot korjataan samalla (rivit voivat poiketa), ellei toisin sanota.

| # | Kurssi, kohta, tiedosto:rivi (`content/fi/…`) | Vanha → uusi |
|---|---|---|
| C1 | FY1 4, `fy1-4/inquiry.json:103` | "≈ 63 g" → "noin 61–63 g" |
| C2 | FY1 6, kuva vt-graph, `lessons/FY1/fy1-6/figures.py:143` (+ vaihtoteksti 130) | "= 9,81 m/s²" (19,6 : 2,0) → "≈ 9,8 m/s²" |
| C3 | FY1 7, `fy1-7/inquiry.json:167` | "Kaikkiin viiteen pisteeseen sovitetun suoran kulmakerroin on myös 8,96" → "Origon kautta kaikkiin viiteen pisteeseen sovitetun suoran kulmakerroin on 8,97" |
| C4 | FY2 3, `fy2-3/exercises/solutions.md:301` | "vähän vedenkeittimen tehoa suurempi" → "lähes kaksi kertaa vedenkeittimen tehon suuruinen" |
| C5 | FY2 5, `fy2-5/inquiry.json:114` | "puun ja turpeen vain 10–15 MJ/kg" → "polttopuun ja turpeen vain 10–15 MJ/kg" |
| C6 | FY2 5, `fy2-5/lesson.md:82` (maakaasu 48, tehtävissä 47) | lisäys taulukon alle: "Eri taulukoiden arvot poikkeavat hieman." |
| C7 | FY2 6, kuva fi-bars, `fy2-6/lesson.md:110` | pylväät 79,1 TWh, kokonaisuus 79,9 → mainitaan "muut lähteet 0,8 TWh" |
| C8 | FY2 koe, `koe/tasks.json:169` | "lähes esteettä läpi" → "suurelta osin läpi" |
| C9 | FY3 3, `fy3-3/exercises/solutions.md:32, 58` | −196 ja −270 °C → −195,8 ja −270,5 °C (vähennyslaskussa desimaalit ratkaisevat) |
| C10 | FY3 9, `fy3-9/exercises/solutions.md:221` | "kuten paineissa" → "tarkkuutta rajoittavat kuvaajan lukeminen ja ekstrapolointi" |
| C11 | FY3 9, sama:250 | poistetaan "ja alkulämpötila 20,0 °C rajoittaa tuloksen kokonaisiin asteisiin" → "tulos ilmoitetaan kokonaisina asteina" |
| C12 | FY3 13, `fy3-13/exercises/solutions.md:59` | "yksi bar vastaa noin 270 °C" → "yksi bar vastaa noin 260 °C, joten 1,05 bar noin 270 °C" |
| C13 | FY3 koe, `koe/solutions.md:215` | "noin 920 kJ … kolmella merkitsevällä" → "922 kJ …" (myös `tasks.json`-kriteeri) |
| C14 | FY3 koe, `koe/solutions.md:413` | "7,6 · 60 s ≈ 457 s" → "7,61 · 60 s ≈ 457 s" (myös `tasks.json`) |
| C15 | FY4 7, `fy4-7/lesson.md:250` | "eikä kappaletta työnnetä tai vedetä" → "ja vain paino tai jousivoima tekee työtä" |
| C16 | FY4 8, `fy4-8/exercises/solutions.md:148, 151` | k = 19,5 → 19,53 m/s² (19,5 : 2 ≠ 9,77) |
| C17 | FY4 8, sama:310 | "turvavyön jousto ja auton keulan kasaan painuminen yhteensä" → "turvavyön jousto" |
| C18 | FY4 11, `fy4-11/inquiry.json:535` | "auto olisi pysähtynyt 49,7 m:ssä ja törmännyt silti" → "pysähtymismatka olisi 49,7 m, joten auto olisi törmännyt silti" |
| C19 | FY4 13, `fy4-13/inquiry.json:263` | "kolme merkitsevää numeroa kuten…, mutta erotuksella on vain kaksi" → "kaksi merkitsevää numeroa, koska tulos on lukemien erotus" |
| C20 | FY4 14, `fy4-14/exercises/solutions.md:269` | "Kartion paino on noin 5 g, ja 1 g:n paino" → "Kartion massa on noin 5 g, ja 1 g:n massan paino" |
| C21 | FY4 14, sama:312 | "kokee putoamisen vain noin 190 s ajan" → "putoaminen kestää noin 190 s" |
| C22 | FY4 16, `fy4-16/exercises/solutions.md:390–392`, `inquiry.json:139` | 0,643 ja 1,02 m/s² → 0,64 ja 1,0 m/s² (erotuksia) |
| C23 | FY4 17, `fy4-17/inquiry.json:465` | "133 N, painoa 76,5 N suurempi" → "133 N, suurempi kuin paino 76,5 N" (en ja fi-easy kunnossa) |
| C24 | FY5 1, `fy5-1/inquiry.json:108` | "Kaikki kulmat 0°–180° kiertävät…" → "Kaikki kulmat 0°:n ja 180°:n välillä kiertävät…; päätearvoilla momentti on nolla." |
| C25 | FY5 3, `fy5-3/exercises/solutions.md:298–299` | 3,15·10⁷ s → 3,1536·10⁷ s |
| C26 | FY5 6, `fy5-6/exercises/solutions.md:176` | "400 km:n korkeudella nopeudella 7,66 km/s" → "7,67 km/s" |
| C27 | FY5 sovella, `sovella/solutions.md:90` | "ei siis heitty ulospäin vaan jää jälkeen suoraviivaisesta radastaan" → "ei siis heity ulospäin. Se pyrkii jatkamaan suoraan ja poikkeaa vaunun ympyräradalta vain sen verran, että vaijeri voi kääntää sitä." |
| C28 | FY5 16, `fy5-16/inquiry.json:292` (vain fi) | "se vain kaksi kaksinkertaistumista" → "se on vain kaksi kaksinkertaistumista" |
| C29 | FY6 1, `fy6-1/lesson.md:220`, `exercises/solutions.md:136` | "kaikkialla … yhtä aikaa" → "lähes samanaikaisesti" |
| C30 | FY6 15, `fy6-15/exercises/solutions.md:269` | "16 A:n sulake riittää suojaamaan tämän johdon" → "16 A on pienempi kuin johdon sallima noin 21 A, joten 16 A:n sulake sopii tälle johdolle" |
| C31 | FY7 14, `fy7-14/exercises/solutions.md:244` (en 282, fi-easy 248) | 5,8 % → 5,7 % |
| C32 | FY8 4, `fy8-4/exercises/solutions.md:432` | "tuhatkertaa pienempi" → "tuhansia kertoja pienempi" (noin 7000) |
| C33 | FY8 1, 5, koe: `fy8-5/lesson.md:1237`, `fy8-5/inquiry.json:392`, `fy8-1/exercises/solutions.md:26, 67`, `fy8-1/inquiry.json:428`, `koe/solutions.md:387` | 1,6–3,3 ja 1,8–3,1 eV → 1,7–3,3 eV (tarkista, että ympäröivä vertailu pitää) |
| C34 | FY8 9, `fy8-9/exercises/solutions.md:306` | "koska puoliintumisaika on annettu muodossa 'noin 30 a'" → "koska todellinen puoliintumisaika on 30,1 a ja 30 a on pyöristys" |
| C35 | FY8 9, `fy8-9/inquiry.json:447` | "satoja puoliintumisaikoja" → "yli tuhat puoliintumisaikaa" |
| C36 | FY8 9 L3-04, `exercises.json:484–486`, `solutions.md:394` | "2,68 d, kolme merkitsevää numeroa" → "noin 2,7 d"; `answer` 2.7, `tolerance` 0.07 |
| C37 | FY8 10, `fy8-10/exercises/exercises.json:405, 411`, `solutions.md:597, 599` | 140,914411 → 140,914403; 91,926156 → 91,926173 (välitulokset laskettava uudelleen) |
| C38 | FY8 14, `fy8-14/exercises/exercises.json:39`, `solutions.md:70, 80` | Am-241: 432 a → 433 a |
| C39 | FY8 14, `assets/sims/fy8/fy8-14/sim.js:115` | viivaosuus lasketaan vain kasvaimelle `T[0]` → molemmille (jana mukaan, jos alle 1,0 cm jommastakummasta) |
| C40 | FY8 16 L3-02, `fy8-16/exercises/solutions.md:253`, `exercises.json:310` | 7,274 MeV → 7,27 MeV (muuntoluvun 931,5 pyöristys) |

## D. Kysymykset opettajalle

| # | Kysymys | Suositus |
|---|---|---|
| D1 | A1: säilytetäänkö kaavan nimi "keskivauhti" (päätös 2026-11-12) vai vaihdetaanko "keskinopeus"? | Säilytetään ja lisätään virke (A1). |
| D2 | A4: saako FY4:n simulaatiossa avata varjon pää edellä (8–9 kertaa paino ei ole tavallinen hyppy)? | Korjaa teksti nyt; asennon lukitus varjon auetessa vain, jos haluat muuttaa simulaatiota. |
| D3 | FY6 2: simulaatio polttaa mittarin sulakkeen heti alueen ylittyessä, tehtävä näyttää 200 mA:n alueella OL. Kumpikin voi tapahtua oikeissa mittareissa. | Ennallaan; halutessa tehtävään "tässä mittarissa". |
| D4 | Sulakkeiden koestusvirrat (IEC 60127-2, 60269-1): standardeja ei avattu, lähdesivut eivät auenneet (B13, B14). | Ehdotetut sanamuodot eivät nojaa tarkkoihin rajoihin; hyväksy ne tai tarkista rajat. |
| D5 | FY2 koe: kevyt polttoöljy 42,7 MJ/kg, luvuissa 4–5 40,6 MJ/kg. Ei laskuvirhettä (arvo annetaan). | Yhtenäistä 40,6:een vain, jos muutenkin avaat kokeen (massa 1690 → 1770 kg). |
| D6 | FY2 7 käyttää sanaa "sisäenergia", jonka `curriculum.json` rajaa pois FY2:sta. | Joko hyväksyt sanan tai "muuttuu lämmöksi, joka siirtyy ympäristöön". |
| D7 | FY2 7: kerrostaloasunnon sähkön keskiteho 0,5 kW (4380 kWh/a) vaikuttaa suurelta; lähdettä ei tarkistettu. | Tarkista Motivalta; muuten "suuri asunto". |
| D8 | FY3 12: "Kuun pinnan keskilämpötila on selvästi pakkasen puolella": NASAn sivut eivät vahvistaneet; ero ei johdu vain ilmakehästä. | "Kuulla ei ole ilmakehää eikä meriä, ja se pyörii hitaasti" tai rajaa vertailu yöhön. |
| D9 | FY5 11, rako-kuva: aaltorintama puoliympyränä, vaikka b/λ = 1,5. | Hyväksyttävä kaaviona, jos niin haluat. |
| D10 | Tarkistamatta: BIPM:n 25 µg (FY1), JPL:n 143,05 AU (FY1), Tilastokeskuksen 18 snt/kWh (FY2), jääpeitteen vuosiarvot (FY3), Ilmatieteen laitoksen R/1350 (FY7), useimmat puoliintumisajat (FY8), MAFY-taulukon arvot verkosta, muut ulkoiset tilastot. | Ei muutoksia ennen lähdetarkistusta. |

**Hylätyt löydökset (ei toimenpiteitä):** FY6 16 L2-03:n toleranssi hyväksyy 12 A (opettajan päätös 2026-11-15, `lessons/FY6/fy6-16/answers.py:27`); FY4 12 rivi 214 (pätee asiayhteydessään); FY4 11 ABS ja lepokitka (lukiotason idealisointi); FY3 12 jääminimi (tehtävä sanoo arvion ylärajaksi); FY5 3/6 Maan radan säde (kumpikin annettu lähtöarvo); FY8 296 nm (oikea annetuille tasoille); FY3 3 typen 77 K (ratkaisu selittää, toleranssi hyväksyy 77,4 K).

## E. Työnjako ja vaikutukset

**Omistus.** Kaikki A–C-korjaukset ovat kurssin omissa tiedostoissa (`content/<kieli>/FYn/`, `lessons/FYn/`, `assets/sims/fyn/`). Yhtään `scripts/`-, `templates/`-, `site.css`-, `curriculum.json`-, `lang/`- tai CI-muutosta ei tarvita. Yksi PR kurssia kohti, kurssit rinnakkain.

**Generoidut tiedostot.**
- Kuvamuutokset (A2, A7, A12, C2): `python scripts/figures.py <luku>`; käännökset `figures.json`:iin. Jos kuvaluettelo (`docs/figures/catalog.json`) muuttuu, PR:ää ei yhdistetä jäljessä `main`ista, koska tiedosto on kurssien yhteinen.
- B4: rutiinivariantit uudelleen (`scripts/rutiini.py build`, `rutiinit/FY1/`).
- Painoksen jäädytys ei ole päällä (`docs/painos/2027/jaadytys.json`: `active: false`), joten korjausriviä ei tarvita.

**Muuttuvat vastaukset ja toleranssit.**
- A-osa: ei yhtään numerovastausta eikä toleranssia.
- B13: mallivastauksen ja arviointiperusteen johtopäätös muuttuu (luku 4,3 A ennallaan).
- C36: FY8 9-L3-04 `answer` 2.68 → 2.7, `tolerance` 0.05 → 0.07.
- C40: FY8 16-L3-02 `answer` 7.274 → 7.27 (toleranssi ennallaan).
- C37, C38: välitulokset muuttuvat, lopulliset vastaukset näytetyllä tarkkuudella eivät.
- C9: uudet tarkemmat arvot mahtuvat nykyiseen 2 %:n toleranssiin.
- C36–C40: päivitä samalla vastaava `lessons/*/answers.py`.
