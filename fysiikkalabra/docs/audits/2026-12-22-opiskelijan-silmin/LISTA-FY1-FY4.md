# FY1–FY4 opiskelijan silmin: 15 kohtaa, joissa putoaa kyydistä

Lukija: 16–17-vuotias, yksin, puhelimella, peruskoulufysiikka hataraa. Polut ovat muotoa `content/fi/<kurssi>/<luku>/lesson.md:<rivi>`.

## Mitä luin ja mitä en

- **Luettu kokonaan:** kaikkien 49 luvun `lesson.md` (teoria, esimerkki, virhekäsitykset), kuvista tekstivastineet.
- **Luettu osittain:** `inquiry.json` kokonaan luvuista fy1-5, fy4-2 ja fy1-8, muista vaiherunko ja jokaisen luvun ensimmäinen siirtotehtävä vihjeineen; tehtävät kokonaan luvuista fy4-2 ja fy1-8, muista hakuna (opettamattomat käsitteet, piirtotehtävät, termien käyttö); Sovella-tehtävistä FY1, FY3 ja FY4 alku.
- **Ei luettu:** exit-ticketit, valtaosa `solutions.md`-tiedostoista, esimerkkikokeet, rutiinipohjat. Väitettä "ratkaisu sanoo mitä muttei miksi" en siksi pysty tukemaan enkä kumoamaan; lukemissani ratkaisuissa Periaate-vaihe perusteli valinnan.
- **Ei löytynyt:** tehtävää, jota ei voi ratkaista opetetulla (haku FY1–FY3:n tehtävistä ei tuottanut yhtään), eikä vaihetta, jossa opiskelijan ei tarvitse tuottaa mitään: piirtämistä, suunnitelmaa ja selitystä vaaditaan (esim. fy4-5 voimakuviot, fy1-8 oma tutkimus).

Fysiikka ja luvut on tarkistettu jokaisen korjausehdotuksen kohdalla; tarkistus on merkitty kohtaan.

---

## 1. Tasaisesti kiihtyvän liikkeen ainoa esimerkki hyppää ratkaisukaavan yli

**Luku:** Kiihtyvyys ja tasaisesti kiihtyvä liike, `FY4/fy4-2/lesson.md:175–177`

**Opiskelija ajattelee:** "Yhtälö on tuossa, ja seuraavalla rivillä on valmis lauseke, jossa on neliöjuuri. Mistä se tuli? Mikä tässä on a, b ja c, kun a on jo kiihtyvyys?"

**Miksi haittaa:** Luvun ainoa laskettu esimerkki on sen vaikein tapaus (aika toisen asteen yhtälöstä), ja juuri ratkaiseva askel puuttuu. Sama askel on kirjoitettu auki vasta kymmenen lukua myöhemmin (`fy4-12/lesson.md:289`). Ratkaisukaavan nimeäminen esitiedoksi ei auta, koska vaikeus on kertoimien tunnistaminen ja sieventäminen, ei itse kaava.

**Korjaus.** Korvaa rivin 175 loppu ("ja ratkaistaan se … Positiivinen ratkaisu on") ja lisää kaavan jälkeen:

> **Kaava ratkaistuna.** Kirjoitetaan yhtälö muotoon $\tfrac{1}{2}\,a\,t^2 + v_0\,t - \Delta x = 0$. Se on toisen asteen yhtälö $A\,t^2 + B\,t + C = 0$, jonka kertoimet ovat $A = \tfrac{1}{2}a$, $B = v_0$ ja $C = -\Delta x$. Ratkaisukaava $t = \dfrac{-B \pm \sqrt{B^2 - 4AC}}{2A}$ antaa
>
> $$t = \frac{-v_0 \pm \sqrt{v_0^2 - 4\cdot\tfrac{1}{2}a\cdot(-\Delta x)}}{2\cdot\tfrac{1}{2}a} = \frac{-v_0 \pm \sqrt{v_0^2 + 2a\,\Delta x}}{a}$$
>
> Miinusmerkki antaisi negatiivisen ajan, joten valitaan plusmerkki:

Tarkistus: $\sqrt{16 + 60} = 8{,}72$; $(-4{,}0 + 8{,}72) : 0{,}50 = 9{,}44\,\text{s}$; toinen juuri $-25{,}4\,\text{s}$, kuten tekstissä.

**Työmäärä:** pieni. (Suurempi vaihtoehto: toinen, helppo esimerkki ennen tätä, esim. $v = v_0 + at$ ja $x$ tunnetulla ajalla; vaatii nimen `example-names.json`:iin.)

---

## 2. Jään ja veden loppulämpötilan kaava toimii vain celsiusasteilla, eikä sitä sanota

**Luku:** Lämpötasapaino olomuodon muuttuessa, `FY3/fy3-14/lesson.md:93–105` ja esimerkin rivi `201`

**Opiskelija ajattelee:** "Kolmessa aiemmassa luvussa $T$ oli kelvinlämpötila ja celsius oli $\theta$. Sijoitan siis $T$:n kelvineinä." Tai: "Jaoin joulet yksiköllä J/K ja sain kelvinejä. Miksi vastauksessa lukee °C?"

**Miksi haittaa:** Termi $c_\text{v} m_\text{j} T$ on oikein vain, kun $T$ on celsiuslämpötilan lukuarvo, koska se tarkoittaa lämpenemistä $0\,{}^\circ\text{C}$:sta. Kelvineillä tulos on mieletön. Luku *Termodynaaminen systeemi, tilanmuuttujat ja lämpötila* (`fy3-3/lesson.md:56`) opetti juuri päinvastaisen merkintätavan, ja *Aineen lämpeneminen ja jäähtyminen* (`fy3-6/lesson.md:140`) alkoi käyttää $T$:tä celsiuslämpötilana selittämättä.

**Korjaus.** Rivi 98: kirjoita termi auki ja lisää rivin 100 selitykseen virke.

> `&\qquad + c_\text{v} m_\text{j} (T - 0\,{}^\circ\text{C})`
>
> missä vasen puoli on veden luovuttama lämpömäärä ja oikealla ovat jään lämpeneminen, jään sulaminen ja sulamisveden lämpeneminen $0\,{}^\circ\text{C}$:sta lämpötilaan $T$. **Tässä luvussa $T$, $T_\text{v}$ ja $T_\text{j}$ ovat celsiuslämpötiloja.** Kelvinlämpötilaa ei saa sijoittaa, koska sulamisvesi lähtee nollasta celsiusasteesta, ei nollasta kelvinistä. Ratkaistuna
>
> $$T = 0\,{}^\circ\text{C} + \frac{Q_\text{v} - Q_\text{j}}{c_\text{v} (m_\text{v} + m_\text{j})}$$

Esimerkin rivit 198–201: viimeinen rivi muotoon `&= 0\,{}^\circ\text{C} + 6{,}05\,\text{K} = 6{,}05\,{}^\circ\text{C}`.

Tarkistus: $Q_\text{v} = 4190 \cdot 0{,}250 \cdot 24{,}0 = 25\,140\,\text{J}$; $Q_\text{j} = 840 + 16\,700 = 17\,540\,\text{J}$; $7600 : 1257 = 6{,}05\,\text{K}$.

**Työmäärä:** pieni.

---

## 3. Δ tarkoittaa ensin virhearviota, heti seuraavassa luvussa muutosta, eikä kukaan sano sitä

**Luvut:** Mittaaminen ja mittauksen luotettavuus `FY1/fy1-3/lesson.md:123–125`; Graafinen esitys ja suoran sovittaminen `FY1/fy1-4/lesson.md:253–255`; Oma kokeellinen tutkimus `FY1/fy1-8/lesson.md:87`

**Opiskelija ajattelee:** "Eilen $\Delta x$ oli se plus-miinus-luku. Nyt kulmakerroin on $\Delta y$ jaettuna $\Delta x$:llä. Jaanko siis virheet keskenään?" Luvussa fy1-8: "$\Delta t$ oli kahdessa edellisessä luvussa aikaväli. Miksi se on nyt 0,2 s?"

**Miksi haittaa:** Sama merkintä vaihtaa merkitystä kolme kertaa kurssin aikana (virhearvio → muutos → virhearvio). Δ on koko lukiofysiikan yleisin merkki, ja hatara opiskelija lukitsee ensimmäisen merkityksen.

**Korjaus.** Lisää `fy1-4/lesson.md` rivin 255 alkuun, ennen virkettä "Kulmakertoimen yksikkö…":

> Kreikkalainen kirjain $\Delta$ (delta) suureen edessä tarkoittaa tästä eteenpäin yleensä **muutosta**: loppuarvo miinus alkuarvo, esimerkiksi $\Delta x = x_2 - x_1$. Luvussa *Mittaaminen ja mittauksen luotettavuus* sama merkki tarkoitti virhearviota. Merkityksen tunnistaa yhteydestä: virhearvio on tuloksen perässä merkin $\pm$ jälkeen, muutos lasketaan kahden arvon erotuksena.

Lisää `fy1-8/lesson.md` rivin 87 ensimmäisen virkkeen perään:

> Tässä $\Delta t$ on ajan epävarmuus kuten luvussa *Mittaaminen ja mittauksen luotettavuus*, ei aikaväli kuten liikkeen luvuissa.

**Työmäärä:** pieni.

---

## 4. Liike-energian kaava johdetaan tuloksesta, jota ei ole näytetty

**Luku:** Liike-energia, potentiaalienergia ja mekaaninen energia, `FY4/fy4-7/lesson.md:20` ja `:78`

**Opiskelija ajattelee:** "Pallo nousee korkeudelle $v^2/2g$ 'kuten luvussa Kiihtyvyys'. En muista sellaista." (Oikein muistettu: tulos on vain yhden soveltavan tehtävän ratkaisussa, `fy4-2/exercises/solutions.md:77`, ei luvun tekstissä.) "Ja miksi rampilla nousee yhtä korkealle?"

**Miksi haittaa:** Koko energiajakson peruskaava $E_\text{k} = \tfrac{1}{2}mv^2$ ja alun kysymyksen vastaus (kaksinkertainen nopeus, nelinkertainen korkeus) nojaavat tähän yhteen lausekkeeseen. Jos se otetaan annettuna, luku muuttuu ulkoa opeteltavaksi.

**Korjaus.** Korvaa rivillä 78 virkkeet "Lauseke saadaan rampin nousukorkeudesta. Kitkaton kärry nousee korkeudelle $h = \tfrac{v^2}{2g}$, ja" tekstillä:

> Lauseke saadaan nousukorkeudesta. Suoraan ylös nopeudella $v$ heitetyn pallon nopeus pienenee joka sekunti määrän $g$, joten pallo pysähtyy ajassa $t = \tfrac{v}{g}$. $(t,v)$-kuvaajassa nousumatka on kolmion pinta-ala: $h = \tfrac{1}{2}\,v\,t = \tfrac{1}{2}\,v\cdot\tfrac{v}{g} = \tfrac{v^2}{2g}$. Kitkattomalla rampilla kiihtyvyyden suuruus on vain $g\sin\alpha$ (luku *Paino, kitka ja kalteva taso*), joten kärry kulkee rampilla matkan $\tfrac{v^2}{2g\sin\alpha}$. Korkeutta siitä kertyy osuus $\sin\alpha$, eli sama $h = \tfrac{v^2}{2g}$. Kärryn potentiaalienergia kasvaa silloin

ja jatka nykyisellä tekstillä "määrän $mgh = \dots$". Rivillä 20 riittää vaihtaa viittaus muotoon "(perustelu kohdassa *Kaava: Liike-energia ja potentiaalienergia*)".

Tarkistus: tasainen hidastuvuus $g$, keskinopeus $v/2$, aika $v/g$ → $h = v^2/2g$; rampilla $L\sin\alpha = \tfrac{v^2}{2g\sin\alpha}\sin\alpha$.

**Työmäärä:** pieni.

---

## 5. Kaavan nimi on keskivauhti, mutta sillä lasketaan negatiivinen nopeus

**Luku:** Tasainen liike – nopeus, paikka ja kuvaajat, `FY1/fy1-5/lesson.md:56–59` (vrt. `:39` ja `:44`)

**Opiskelija ajattelee:** "Lihavoituna lukee keskivauhti. Edellisellä sivulla vauhti oli nopeuden suuruus eikä voi olla negatiivinen. Silti samalla kaavalla saatiin $-2{,}0\,\text{m/s}$. Kumpi tämä on?"

**Miksi haittaa:** Sanaa keskivauhti ei selitetä missään luvun tekstissä, tutkimuksessa eikä tehtävissä (haku: 0 osumaa), mutta se on ruudulla kaavan otsikkona. Nopeuden ja vauhdin ero on juuri se asia, jonka FY4 myöhemmin rakentaa tämän päälle.

**Korjaus.** MAFY-nimeä ei muuteta. Lisää rivin 59 alkuun:

> Kaavan nimi MAFY-taulukoissa on keskivauhti, koska siellä $s$ on kuljettu matka. Tässä luvussa $s$ on paikka, joten $\Delta s$ voi olla myös negatiivinen ja sama osamäärä antaa nopeuden etumerkkeineen. Vauhti on sen itseisarvo.

**Työmäärä:** pieni.

---

## 6. Hyötysuhteen tunnukset vaihtuvat luvusta toiseen, ja $P_1$ tarkoittaa kahta eri asiaa

**Luvut:** Kaasun tekemä työ ja lämpövoimakone `FY3/fy3-11/lesson.md:142–181`; Energiantuotanto ja voimalaitosten hyötysuhde `FY3/fy3-15/lesson.md:94–111`; Hyötysuhde `FY2/fy2-4/lesson.md:56, 73–75`

**Opiskelija ajattelee:** "Luvussa 11 polttoaineteho oli $P_1$ ja hukkalämpö $P_2$. Luvussa 15 polttoaineteho onkin $P_\text{o}$, ja $P_1$, $P_2$ ovat tehoja kattilan ja höyrykierron jälkeen. Laskenko nyt väärällä $P_2$:lla?"

**Miksi haittaa:** FY2 (`P_o`, `P_a`, `P_h`) ja fy3-15 (`P_o`, `P_a`, `P_h`) ovat keskenään yhtenäiset; fy3-11:n esimerkki on ainoa poikkeus ja osuu juuri niiden väliin. Esimerkki on lisäksi sama tilanne (voimalaitoksen tehot), joten sekaannus on lähes varma.

**Korjaus.** Vaihda fy3-11:n esimerkissä tunnukset (luvut eivät muutu):

> **Tunnetut ja kysytty.** Polttoaineteho eli ottoteho $P_\text{o} = 500\,\text{MW}$. […] Kysytään hyötysuhteita $\eta$ ja hukkalämmön tehoa $P_\text{h}$ kummassakin tapauksessa.
>
> $$\eta = \frac{P_\text{a}}{P_\text{o}} \qquad P_\text{h} = P_\text{o} - P_\text{a}$$
>
> Sijoituksessa: $\eta_\text{s} = \tfrac{P_\text{s}}{P_\text{o}} = 0{,}380$, $P_\text{h} = 310\,\text{MW}$; $\eta_\text{kok} = \tfrac{P_\text{s} + P_\text{k}}{P_\text{o}} = 0{,}880$, $P_\text{h} = 60\,\text{MW}$.

($\eta_\text{kok}$ on sama tunnus kuin `fy3-15/lesson.md:150`.) Tarkistus: $190:500 = 0{,}380$; $440:500 = 0{,}880$; $500-190 = 310$; $500-440 = 60$.

**Työmäärä:** keskikokoinen (esimerkin teksti ja kaavat, `lesson-answers.py`, mahdollisesti saman luvun tehtävien ratkaisut).

---

## 7. FY1:n paikka $s$ on FY4:ssä $x$, ja $s$ tarkoittaa nyt matkaa

**Luvut:** Paikka, nopeus ja tasainen liike kuvaajina `FY4/fy4-1/lesson.md:10–12`; Kiihtyvyys ja tasaisesti kiihtyvä liike `FY4/fy4-2/lesson.md:152`

**Opiskelija ajattelee:** "FY1:ssä opin $s = s_0 + vt$ ja $s$ oli paikka. Nyt $s$ on kuljettu matka, joka ei voi olla negatiivinen, ja paikka on $x$. Onko tämä eri kaava?" Seuraavassa luvussa: "Paikan polynomi onkin taas $s = At^2 + Bt + C$."

**Miksi haittaa:** fy4-1 ei mainitse FY1:n lukua *Tasainen liike* lainkaan, joten opiskelija ei huomaa, että hän osaa jo puolet luvusta. Rivi 152 rikkoo luvun oman merkinnän.

**Korjaus.** Lisää `fy4-1/lesson.md` rivin 12 loppuun:

> FY1:n luvussa *Tasainen liike – nopeus, paikka ja kuvaajat* paikkaa merkittiin kirjaimella $s$ ja yhtälö oli $s = s_0 + vt$. Tästä eteenpäin paikka on $x$ ja kirjain $s$ varataan kuljetulle matkalle. Yhtälö on sama: $x = x_0 + vt$.

`fy4-2/lesson.md:152`: vaihda "$s = A\,t^2 + B\,t + C$" muotoon "$x = A\,t^2 + B\,t + C$".

**Työmäärä:** pieni.

---

## 8. Tasaisen liikkeen ainoa esimerkki hukuttaa yhtälön yksikkömuunnokseen

**Luku:** Tasainen liike – nopeus, paikka ja kuvaajat, `FY1/fy1-5/lesson.md:48–52` ja `:120–169`

**Opiskelija ajattelee:** "Yhtälö on $s = s_0 + vt$. Esimerkissä on kahdeksannumeroisia lukuja ja yksikkö AU/vrk. En näe, missä kohdassa itse yhtälöä käytettiin."

**Miksi haittaa:** Teoriaosassa yhtälöä ei kokeilla yhdelläkään pienellä luvulla ennen Voyager-esimerkkiä; kärryesimerkki (6,0 m, 2,0 m/s) on vain suljetussa virhekäsityslaatikossa ja ennusteessa. Esimerkin seitsemästä vaiheesta raskain on muunnos, ja syy sille (miksi juuri AU/vrk) jää sanomatta.

**Korjaus.** Lisää rivin 52 loppuun:

> Esimerkiksi kärry, joka on alussa kohdassa $s_0 = 6{,}0\,\text{m}$ ja liikkuu nopeudella $2{,}0\,\text{m/s}$, on hetkellä $4{,}0\,\text{s}$ paikassa $s = 6{,}0\,\text{m} + 2{,}0\,\text{m/s}\cdot 4{,}0\,\text{s} = 14\,\text{m}$.

Lisää rivin 148 alkuun, heti "**Yksikkömuunnokset.**" jälkeen:

> Yhtälön kaikkien termien on oltava samassa yksikössä. Alkupaikka on tähtitieteellisinä yksikköinä ja aika vuorokausina, joten nopeuskin tarvitaan yksikössä AU/vrk.

Tarkistus: $15{,}341\cdot 86\,400 = 1\,325\,462$; $:149\,597\,870{,}7 = 0{,}0088602$; $\cdot 2922 = 25{,}89\,\text{AU}$.

**Työmäärä:** pieni.

---

## 9. Työn määritelmän ensimmäinen virke käyttää sanaa, joka opetetaan vasta FY4:ssä

**Luku:** Työ ja energia, `FY3/fy3-2/lesson.md:10` ja `:32`

**Opiskelija ajattelee:** "'Voimalla on siirtymän suuntainen komponentti.' Mikä komponentti?" Rivillä 32: "Työ kasvatti veden sisäenergiaa. FY2:ssa puhuttiin lämpöenergiasta. Onko tämä eri asia?"

**Miksi haittaa:** Luvun määritelmävirke kaatuu yhteen sanaan. Sisäenergia määritellään ja sidotaan FY2:n lämpöenergiaan vasta kolme lukua myöhemmin (`fy3-5/lesson.md:10`), vaikka sitä käytetään jo täällä ja luvussa fy3-3.

**Korjaus.** Rivi 10, virkkeen loppu:

> Fysiikassa työllä on täsmällisempi merkitys: voima tekee työtä, kun kappale siirtyy ja voima vaikuttaa ainakin osittain siirtymän suuntaan.

Rivi 32, virkkeen "työ kasvatti veden sisäenergiaa" perään:

> Sisäenergia on aineen hiukkasten energiaa; FY2:n luvussa *Energialajit ja energian säilyminen* sitä kutsuttiin lämpöenergiaksi, ja siihen palataan luvussa *Sisäenergia, lämpömäärä ja energian säilyminen*.

**Työmäärä:** pieni.

---

## 10. Kaavalaatikko ja teksti kutsuvat hydrostaattiseksi paineeksi eri asiaa

**Luku:** Paine ja hydrostaattinen paine, `FY3/fy3-4/lesson.md:75–77`

**Opiskelija ajattelee:** "Lihavoitu nimi sanoo, että hydrostaattinen paine on $p_0 + \rho g h$. Heti alla lukee, että termi $\rho g h$ on hydrostaattinen paine. Tehtävä kysyy hydrostaattista painetta 40 metrin syvyydessä. Lisäänkö ilmanpaineen?"

**Miksi haittaa:** Luvun tehtävät käyttävät sanaa merkityksessä $\rho g h$ (`exercises.json`: "Hydrostaattinen paine on $\rho g h$"), joten laatikon nimeä seuraava opiskelija vastaa noin $101\,\text{kPa}$ pieleen.

**Korjaus.** Lisää rivin 77 alkuun:

> MAFY-taulukoissa koko lausekkeen $p = p_0 + \rho g h$ nimi on hydrostaattinen paine. Tässä kirjassa ja sen tehtävissä hydrostaattinen paine tarkoittaa nesteen omaa osuutta $\rho g h$, ja summaa $p$ sanotaan kokonaispaineeksi.

**Työmäärä:** pieni.

---

## 11. Jännite ja sähkövirta kantavat luvun pääselityksen, mutta niitä ei selitetä

**Luku:** Energian siirtäminen: sähkö ja lämpö, `FY2/fy2-7/lesson.md:15` ja `:31`

**Opiskelija ajattelee:** "Jännite on 400 kV. Mikä jännite on? Ja miksi suuri jännite tarkoittaa pientä virtaa?"

**Miksi haittaa:** Luvun Miksi-kysymyksen vastaus on kokonaan näiden kahden sanan varassa, ja kaksi tehtävää (fy2-7-L2-06, fy2-7-L3-05) rakentuu niiden päälle. Hataralla pohjalla virke "pienellä jännitteellä ja suurella sähkövirralla" on tyhjä.

**Korjaus.** Lisää rivin 31 alkuun (ei kaavaa, joten sähkökurssien rajaus pysyy):

> Sähkövirta kertoo, kuinka paljon sähkövarausta kulkee johtimessa sekunnissa; sen yksikkö on ampeeri ($\text{A}$). Jännite kertoo, kuinka paljon energiaa kukin varausmäärä kuljettaa mukanaan; sen yksikkö on voltti ($\text{V}$). Siirtyvä teho riippuu molemmista: mitä enemmän energiaa kukin varaus kuljettaa, sitä vähemmän varausta tarvitsee kulkea.

**Työmäärä:** pieni.

---

## 12. Painon kaavassa on putoamiskiihtyvyys, eikä kukaan sano miksi

**Luku:** Voima vuorovaikutuksen mittana ja paino, `FY3/fy3-1/lesson.md:95–99`

**Opiskelija ajattelee:** "Jousi venyy kaksinkertaisesti, joten paino on verrannollinen massaan. Selvä. Mutta miksi kerroin on juuri se $g$, jolla FY1:ssä laskettiin putoavan kiven nopeutta? Kappalehan roikkuu paikallaan."

**Miksi haittaa:** Teksti perustelee verrannollisuuden mutta ei kerrointa; "tämä perustellaan FY4:ssä" koskee vain yksikköä. Opiskelija, joka huomaa aukon, jää siihen; joka ei huomaa, oppii kaavan ulkoa.

**Korjaus.** Lisää rivin 99 virkkeen "Yhden kilogramman massan paino Maassa on siis $9{,}81\,\text{N}$." perään:

> Kerroin on sama luku kuin putoamiskiihtyvyys luvussa *Putoamiskiihtyvyys* (FY1), eikä se ole sattumaa: vapaasti putoavaan kappaleeseen vaikuttaa vain paino, ja juuri paino antaa sille kiihtyvyyden $g$. Yhteys perustellaan FY4:n luvussa *Newtonin toinen laki*. Tässä se otetaan mittaustuloksena.

Tarkistus: $\Sigma F = ma$, kun $\Sigma F = G$ ja $a = g$, antaa $G = mg$.

**Työmäärä:** pieni.

---

## 13. Energiaperiaatteen $W$ ei ole sama kuin työperiaatteen $W$

**Luku:** Mekaanisen energian säilyminen ja energiaperiaate, `FY4/fy4-8/lesson.md:152–161`, virhekäsitykset `:243–245`

**Opiskelija ajattelee:** "Ylemmässä kaavassa $W$ on kaikkien voimien työ. Alemmassa on sama $W$. Lasken siis painon työn $mgh$ mukaan siihenkin." Paino tulee laskuun kahdesti: kerran potentiaalienergiana ja kerran työnä.

**Miksi haittaa:** Kaksi peräkkäistä nimettyä kaavaa käyttää samaa kirjainta eri sisällöllä. Ero sanotaan kerran pitkän kappaleen keskellä (rivi 157), mutta ei siellä, mistä sitä haetaan laskiessa, eikä virhekäsityksissä. Tuplalaskenta on energiaperiaatteen tavallisin virhe.

**Korjaus.** Lisää rivin 245 loppuun neljäs virhe:

> Neljäs virhe on laskea painon työ kahteen kertaan. Energiaperiaatteessa painon työ on jo mukana potentiaalienergian muutoksena, joten työhön $W$ kuuluvat vain muut voimat, kuten kitka, ilmanvastus tai vetävä köysi. Jos kirjoitat $mgh$:n sekä potentiaalienergiaksi että työksi, tulos on väärä.

**Työmäärä:** pieni.

---

## 14. Absoluuttisen nollapisteen luku ei kerro, että sama lasku tehtiin jo

**Luvut:** Absoluuttisen nollapisteen määrittäminen `FY3/fy3-13/lesson.md:10`; vrt. Termodynaaminen systeemi, tilanmuuttujat ja lämpötila `FY3/fy3-3/lesson.md:89–203`

**Opiskelija ajattelee:** "Suljettu astia, paine lämpötilan funktiona, suora jatketaan nollaan. Tämän minä tein kymmenen lukua sitten ja sain $-270\,{}^\circ\text{C}$. Miksi tämä on oma lukunsa?"

**Miksi haittaa:** Luvun todellinen uusi sisältö (hajonta, ääriviivat, tuloksen epävarmuus) hukkuu, koska alku näyttää toistolta eikä luku viittaa aiempaan. Opiskelija joko selaa ohi tai luulee, ettei ymmärtänyt ensimmäistä kertaa.

**Korjaus.** Lisää rivin 10 alkuun:

> Luvun *Termodynaaminen systeemi, tilanmuuttujat ja lämpötila* esimerkissä jatkoit paineen suoraa nollaan ja sait noin $-270\,{}^\circ\text{C}$. Siinä pisteet olivat valmiiksi suoralla. Nyt aineistossa on hajontaa, ja uutta on kysymys: kuinka tarkka tulos on?

**Työmäärä:** pieni.

---

## 15. Faasikaavion kuvassa lukee kolmoispiste, tekstissä ei

**Luku:** Olomuodon muutokset, `FY3/fy3-7/lesson.md:44` (kuva riveillä 46–75, nimiö rivillä 70)

**Opiskelija ajattelee:** "Kolme käyrää kohtaa pisteessä, jonka vieressä lukee kolmoispiste. Mikä se on? Pitääkö se osata?"

**Miksi haittaa:** Kuvan ainoa nimetty piste on juuri se, jota teksti ei mainitse, eikä sitä ole tutkimuksessa tai tehtävissä (haku: 0 osumaa). Puhelimella kuva täyttää ruudun, ja selitystä ei löydy vierittämällä.

**Korjaus.** Lisää rivin 44 loppuun:

> Käyrät kohtaavat kolmoispisteessä. Siinä lämpötilassa ja paineessa kiinteä, neste ja kaasu voivat olla yhtä aikaa tasapainossa; vedellä se on $0{,}01\,{}^\circ\text{C}$ ja noin $0{,}61\,\text{kPa}$. Sitä pienemmässä paineessa jää ei sula vaan sublimoituu suoraan höyryksi.

Tarkistus: veden kolmoispiste $273{,}16\,\text{K}$, $611{,}66\,\text{Pa}$.

**Työmäärä:** pieni.

---

## Listan ulkopuolelle jääneet, pienemmät

- `FY1/fy1-1/lesson.md:67`: suuruusluokan raja "noin 3" ilman syytä. Lisäys: "Raja on noin 3 eikä 5, koska akselilla jokainen askel on kertominen kymmenellä: lukujen 1 ja 10 puolivälissä on luku, joka itsellään kerrottuna on 10, eli noin 3,2."
- fy1-1:n ensimmäinen laskettava siirtotehtävä on Eratostheneen mittaus (kaarikulma, $C = \pi d$), jossa ei käytetä mitään luvun opettamaa. Se on valinnainen ja vihjeet kantavat, mutta kurssin ensimmäiseksi laskuksi se on jyrkkä.
- Sama kirjain kahdessa merkityksessä: $e$ (`fy2-5:152` energiasisältö, `fy2-8:78` päästökerroin), $U$ (`fy3-5:45` sisäenergia, `fy3-12:67` U-arvo), $Q$ (`fy3-6` lämpömäärä, `fy4-15:62` virtaama). Yksi sivulause kussakin riittää.
- Selittämättä: nollataso (`fy2-1:140`), ppm (`fy2-8:33`), osapaine (`fy3-7:98`).
- `fy3-10:10` käyttää sanoja moolimassa ja mol ennen määritelmää (rivi 24). Tutki-vaihe esittelee ne ennen teoriaa, joten haitta on pieni, mutta teorian pitäisi sääntöjen mukaan olla luettavissa yksinään.

---

# Kurssikohtainen arvio: mikä toimii ja pitää säilyttää

## FY1

Kurssin selkäranka on yksi ajatus, joka toistuu neljässä luvussa: suora $y = kx + b$ opitaan luvussa *Graafinen esitys*, ja sen jälkeen tasainen liike ($s = s_0 + vt$), putoaminen ($v = gt$) ja tiheys ($m = \rho V$) esitellään nimenomaan samana mallina, jossa kulmakertoimella on fysikaalinen merkitys. Tämä on kurssin paras ominaisuus, ja luvut viittaavat toisiinsa nimeltä. Mittausvirheen käsittely on rehellistä ja tarkkaa: virhearvio ei ole ehdoton raja, keskiarvo ei poista systemaattista virhettä, poikkeavaa pistettä ei poisteta hiljaa. Ennusta–Tutki-rakenne toimii, koska väärät ennusteet kumotaan mallin luvuilla eikä pelkällä "väärin"-palautteella (esimerkiksi paikka 14 m eikä 20 m). Esimerkkien Järkevyys-vaihe tarkistaa tuloksen aidosti toisella tavalla. Luku *Oma kokeellinen tutkimus* vaatii oikeasti oman suunnitelman ja kokeen. Yksikkömuunnos "sijoita yksikön paikalle sen arvo" on yksi menetelmä, jota käytetään joka kerta samoin. Heikoin kohta on merkintöjen kurinalaisuus (Δ, keskivauhti), ei sisältö.

## FY2

Kurssi pysyy tasolla, jolla hatara opiskelija pärjää: jokainen luku on yksi suure ja yksi kertolasku, ja luvut ovat oikeita (Tilastokeskus, IPCC, TVO) lähteineen. Energiavirtakuviot on piirretty mittakaavaan ja tekstissä sanotaan se, joten kuvasta voi lukea hyötysuhteen. Ajatus "energia ei katoa, se muuttuu muotoon, josta ei ole hyötyä" kulkee jokaisen luvun läpi samoin sanoin. Hyötysuhde määritellään laitteen tarkoituksesta, mikä estää tavallisimman väärinkäsityksen ennen kuin se syntyy. Lämmön ja lämpöenergian ero tehdään heti ensimmäisessä luvussa. Biomassan päästökertoimen laskentaoletus sanotaan suoraan, eikä sitä piiloteta. Kilowattitunti johdetaan eikä anneta. Säilytettävä erityisesti: esimerkkien arkisuus (televisio, banaani, takka) ja se, että jokaisessa esimerkissä tarkistetaan summa. Aukko on sähkön peruskäsitteissä luvussa *Energian siirtäminen*.

## FY3

Mikromalli on kurssin kantava rakenne: paine, lämpötila, lämpölaajeneminen, olomuodon muutos ja kaasulait selitetään kaikki samoilla törmäävillä hiukkasilla, ja mallin rajat sanotaan ääneen (luku *Termodynaaminen systeemi*, kohta Mallin rajat). Tasapainolaskut alkavat aina perusyhtälöstä $Q_\text{luovutettu} = Q_\text{vastaanotettu}$ ja yhdistetty kaava johdetaan rivi riviltä; tämä kannattaa pitää täsmälleen näin. Luku *Lämpötasapaino olomuodon muuttuessa* pakottaa ensin päättämään lopputilan ja vasta sitten laskemaan, ja *Soveltava tunti* kokoaa kurssin yhdeksi energiakirjanpidoksi viiden vaiheen menetelmällä. Kokeelliset esimerkit vertaavat tulosta taulukkoarvoon ja selittävät poikkeaman suunnan (höyrystymislämpö, kalorimetri). Viittaukset FY1:n lineaariseen malliin ovat paikallaan. Kurssin ongelma on merkintä, ei fysiikka: $T$ ja $\theta$, hyötysuhteen alaindeksit ja $W$:n etumerkki vaihtuvat lukujen välillä, ja luvussa *Lämpötasapaino* se johtaa väärään tulokseen.

## FY4

Voimakuvion kuri on kurssin vahvin asia: jokaisella voimalla on aiheuttaja, tilannekuva ja voimakuvio ovat eri kuvia, värit ovat samat joka luvussa, ja esimerkeissä on oma Voimakuvio-vaihe ennen yhtälöä. Kahdeksan vaiheen ohje ja lause "pelkkä liike ei aiheuta voimaa" torjuvat mekaniikan sitkeimmän virhekäsityksen. Luvut rakentuvat näkyvästi toistensa päälle (impulssiperiaate Newtonin toisesta laista, liikemäärän säilyminen kolmannesta, jarrutusmatka $(t,v)$-kuvaajan pinta-alasta), ja lähes jokainen luku alkaa virkkeellä "Luvussa … opit, että". *Kahden kappaleen liikkeiden vertailu* selittää pinta-aloilla, miksi ohitus tulee vasta kaksinkertaisella nopeudella, ja *Soveltava tunti* opettaa valitsemaan työkalun kysymyksen mukaan. Lepokitkan käsittely (mukautuu, ei aina liikettä vastaan) on poikkeuksellisen huolellista. Säilytettävä myös etumerkkien systemaattinen käsittely liikemäärässä. Korjattavaa on kahdessa kohdassa, joissa päättely nojaa näyttämättömään askeleeseen (kohdat 1 ja 4), ja siirtymässä FY1:n merkinnöistä.
