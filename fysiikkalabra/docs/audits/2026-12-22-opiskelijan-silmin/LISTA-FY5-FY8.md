# FY5–FY8 opiskelijan silmin: 15 kohtaa, joissa putoaa kyydistä

Lukija: 17–18-vuotias, opiskelee yksin puhelimella, FY1–FY4 kohtalaisesti.
Lähde: `content/fi/FY5…FY8` (tilanne 2026-12-22). Rivinumerot ovat tiedoston `lesson.md` rivejä, ellei toisin sanota.

## Mitä luettiin ja mitä ei

- **Luettu kokonaan (teoria, esimerkki, virhekäsitykset):** FY5 luvut 1, 2, 4, 6, 7, 9, 12, 13; FY6 luvut 5 ja 8.
- **Luettu teoria- ja kaavaosat:** FY5 luku 14 (huojunta, Doppler); FY6 luvut 9, 12, 13; FY7 luvut 2, 5, 7, 13, 14, 15; FY8 luvut 4, 9, 10.
- **Kaikista 65 luvusta verrattu koneellisesti ja luettu:** esimerkin tehtävänanto, Esimerkit-vaiheen siirtotehtävä ja sen toinen vihje. FY5:n luvuista 1–7 ja FY8:n luvuista 1–8 lisäksi kolme ensimmäistä perustehtävää. Kaikista luvuista otsikkorakenne ja ristiviittaukset.
- **Luettu kokonaan tehtävälistat:** FY5 luku 6 ja FY8 luku 9.
- **Ei luettu:** muiden lukujen teoriateksti rivi riviltä, kuvien SVG-sisältö (vain `aria-label`-kuvaukset), simulaatiot, `exit-ticket.json`, `sovella/` ja `koe/` yhdestäkään kurssista, tehtävien `solutions.md` yhtä tehtävää lukuun ottamatta.

Lista ei siis ole tyhjentävä. Erityisesti luokat ”ratkaisu sanoo mitä mutta ei miksi” ja ”kuva, jota teksti ei selitä” jäivät lähes tutkimatta, ja Sovella- ja koeaineistosta ei ole yhtään havaintoa.

Jokainen fysiikkaväite ja lukuarvo ehdotetuissa teksteissä on laskettu erikseen (tarkistukset kunkin kohdan lopussa). Ehdotukset noudattavat talon sääntöjä: luvut nimillä, luvut yksiköineen LaTeX-muodossa, symbolit ensin, ei uusia käyttöliittymän osia, ei uusia synonyymeja sanastoon.

---

## 1. FY5 Satelliitit ja planeetat ympyräradalla: säde kiertoajasta puuttuu tekstistä

**Missä:** `FY5/fy5-6/lesson.md:121–125` ja `:134`; `inquiry.json:397` (siirto), tarkistus 2; tehtävät L2-05, L3-01, L3-04.

**Mitä opiskelija ajattelee:** ”Esimerkissä laskettiin nopeus säteestä ja sitten kiertoaika. Nyt Hubblesta annetaan vain kiertoaika. Minulla on kaksi yhtälöä ja kaksi tuntematonta, enkä tiedä, miten tästä pääsee eteenpäin. Ja mistä tuo kuutiojuuri tuli?”

**Miksi haittaa:** Teksti opettaa suunnan $r \to v \to T$. Heti esimerkin jälkeen siirtotehtävä, Testaa ja arvioi -vaiheen laskutehtävä (Marsin massa) ja geostationaarinen rata vaativat vastakkaisen suunnan, jossa nopeus eliminoidaan ja ratkaistaan $r^3$. Tekstissä siitä on vain lauseet ”samasta yhtälöstä voidaan ratkaista myös keskuskappaleen massa” ja ”kiertoaika määrää radan säteen”. Johto on olemassa vain vihjeessä 2 ja ratkaisussa, eli opiskelija näkee sen vasta epäonnistuttuaan.

**Korjaus:** uusi alaotsikko rivin 125 jälkeen, ennen pysähdyslaatikkoa.

> ### Kiertoaika ja radan säde
> Usein tunnetaan kiertoaika mutta ei nopeutta. Silloin nopeus poistetaan yhtälöistä: sijoitetaan $v = \tfrac{2\pi r}{T}$ yhtälöön $v^2 = \tfrac{\gamma M}{r}$.
> ```latex
> \begin{aligned}
> \frac{4\pi^2 r^2}{T^2} &= \frac{\gamma M}{r} \\
> r^3 &= \frac{\gamma M T^2}{4\pi^2}
> \end{aligned}
> ```
> missä $r$ on radan säde ($\text{m}$), $T$ kiertoaika ($\text{s}$), $M$ keskuskappaleen massa ($\text{kg}$) ja $\gamma$ gravitaatiovakio. Säde saadaan kuutiojuurella, ja samasta yhtälöstä ratkeaa keskuskappaleen massa: $M = \tfrac{4\pi^2 r^3}{\gamma T^2}$. Kiertoaika siis määrää radan säteen. Kun $T = 23\,\text{h}\;56\,\text{min} = 86\,160\,\text{s}$, saadaan $r \approx 4{,}22 \cdot 10^{7}\,\text{m}$, eli rata on noin $35\,800\,\text{km}$ maanpinnan yläpuolella.

Rivin 134 lause ”Koska kiertoaika määrää radan säteen” saa näin perustelunsa.

**Tarkistus:** $\gamma M = 3{,}98438 \cdot 10^{14}\,\text{m}^3/\text{s}^2$; $r^3 = 3{,}98438 \cdot 10^{14} \cdot 86\,160^2 / 4\pi^2 = 7{,}492 \cdot 10^{22}\,\text{m}^3$; $r = 4{,}216 \cdot 10^{7}\,\text{m}$; $h = 42\,164\,\text{km} - 6371\,\text{km} = 35\,793\,\text{km}$.

**Työmäärä:** keskikokoinen (teksti, `lesson-answers.py`, katselmoinnit).

---

## 2. FY8 Hajoamislaki ja puoliintumisaika: aikaa ei ratkaista kertaakaan numeroilla, eikä ohjatussa vaiheessa lasketa mitään

**Missä:** `FY8/fy8-9/lesson.md:127–131` ja `:141–150`; `inquiry.json` (Esimerkit-vaiheessa vain *Etsi virhe* ja *Sovita eksponenttifunktio*, ei numeerista siirtotehtävää); perustehtävä `fy8-9-L1-08`.

**Mitä opiskelija ajattelee:** ”Luin johdon, jossa otetaan ln molemmilta puolilta, ja se näytti selvältä. Sitten perustehtävässä kysytään, milloin aktiivisuus on $10\,\%$, enkä saa laskimesta mitään järkevää. Ja mikä tuo $e$ on, alkeisvarausko?”

**Miksi haittaa:** Kolme aukkoa samassa kohdassa. (a) $e$ esitellään sanoilla ”luonnollisen eksponenttifunktion avulla” kertomatta, mikä luku se on; FY6–FY8:ssa $e$ on ollut alkeisvaraus ja FY7:ssä induktiojännite. (b) Ei näytetä, miksi $\left(\tfrac{1}{2}\right)^{t/T_{1/2}}$ ja $e^{-\lambda t}$ ovat sama laki. (c) Ajan ratkaisu logaritmilla on luvun vaikein laskutaito, mutta siitä on vain symbolinen johto: esimerkki laskee eteenpäin, eikä Esimerkit-vaiheessa ole yhtään numeerista tehtävää. Tämä on ainoa FY8:n luku, jossa siirtotehtävä puuttuu. Opiskelija luulee osaavansa, koska johto on luettavissa.

**Korjaus (a) ja (b):** rivin 127 lauseen ”Hajoamislaki voidaan kirjoittaa myös luonnollisen eksponenttifunktion avulla:” ja kaavan jälkeen, ennen riviä 131:

> Luku $e \approx 2{,}718$ on luonnollisen logaritmin kantaluku (laskimessa $e^x$); se ei ole tässä alkeisvaraus. Kumpikin muoto on sama laki: koska $\tfrac{1}{2} = e^{-\ln 2}$, on $\left(\tfrac{1}{2}\right)^{t/T_{1/2}} = e^{-\ln 2 \cdot t/T_{1/2}}$, ja tämä on $e^{-\lambda t}$, kun $\lambda = \tfrac{\ln 2}{T_{1/2}}$.

**Korjaus (c1):** pysähdyslaatikko rivin 150 jälkeen:

> ```pysahdy
> Jodi-131-kapselin aktiivisuus on alussa $550\,\text{MBq}$, ja puoliintumisaika on $8{,}02\,\text{d}$. Kuinka pian aktiivisuus on $100\,\text{MBq}$?
> ---
> $t = T_{1/2}\,\tfrac{\ln(A_0/A)}{\ln 2} = 8{,}02\,\text{d} \cdot \tfrac{\ln 5{,}50}{\ln 2} \approx 8{,}02\,\text{d} \cdot 2{,}46 \approx 19{,}7\,\text{d}$. Aikaa kuluu noin kaksi ja puoli puoliintumisaikaa, mikä sopii siihen, että jäljellä on vajaa viidesosa.
> ```

**Korjaus (c2):** numeerinen siirtotehtävä Esimerkit-vaiheeseen (`inquiry.json`, `siirto`, tyyppi `numeric`, vastaus `15.5`, yksikkö `h`):

> Sairaalaan tuodun teknetium-$99\text{m}$-valmisteen aktiivisuus on $1{,}20\,\text{GBq}$. Valmistetta voi käyttää kuvauksiin, kunnes sen aktiivisuus on laskenut arvoon $200\,\text{MBq}$. Teknetium-$99\text{m}$:n puoliintumisaika on $6{,}01\,\text{h}$. Kuinka kauan valmiste on käyttökelpoinen? Vastaa tunteina.
>
> Vihje 1: Nyt tunnetaan alku- ja loppuaktiivisuus ja kysytään aikaa. Missä kohdassa hajoamislakia aika on?
> Vihje 2: Aika on eksponentissa, joten jaa ensin $A_0$:lla ja ota sitten luonnollinen logaritmi: $t = T_{1/2}\,\tfrac{\ln(A_0/A)}{\ln 2}$.
> Vihje 3: $\tfrac{A_0}{A} = \tfrac{1200\,\text{MBq}}{200\,\text{MBq}} = 6{,}00$. Tarkista suuruusluokka: $4 < 6 < 8$, joten aikaa kuluu kahden ja kolmen puoliintumisajan väliltä.

**Tarkistus:** $\ln 5{,}5/\ln 2 = 2{,}459$, $8{,}02 \cdot 2{,}459 = 19{,}7$; $0{,}5^{2{,}459} = 0{,}182$. $\ln 6/\ln 2 = 2{,}585$, $6{,}01 \cdot 2{,}585 = 15{,}5$.

**Työmäärä:** keskikokoinen.

---

## 3. FY8 Valo ja elektroni aaltoina ja hiukkasina: siirtotehtävä kysyy valon voimaa, jota luku ei opeta

**Missä:** `FY8/fy8-4/inquiry.json:334` (aurinkopurje); `lesson.md:90–95`.

**Mitä opiskelija ajattelee:** ”Luvussa laskettiin fotonin liikemäärä ja fotonien määrä sekunnissa. Nyt pitäisi laskea voima purjeeseen. Missä kohdassa voimasta puhuttiin?”

**Miksi haittaa:** Tehtävä vaatii kolme askelta, joista yhtäkään ei ole luvussa: voima on liikemäärän muutos aikayksikössä (FY4), sekunnissa saapuva liikemäärä on $\tfrac{P}{c}$, ja heijastus kaksinkertaistaa muutoksen. Sanoja voima, heijastuminen ja impulssi ei ole luvun tekstissä tässä merkityksessä lainkaan. Esimerkki laskee fotonien lukumäärää, joten hyppy esimerkistä siirtoon on kurssin suurin.

**Korjaus:** uusi alaotsikko rivin 95 jälkeen, ennen pysähdyslaatikkoa:

> ### Valo työntää pintaa
> Koska fotonilla on liikemäärä, valo kohdistaa voiman pintaan, johon se osuu. Voima on liikemäärän muutos aikayksikössä (luku *Liikemäärä ja impulssi*). Jos pintaan osuvan valon teho on $P$, pintaan tulee sekunnissa energia $P$ ja sen mukana liikemäärä $\tfrac{P}{c}$, koska jokaiselle fotonille $p = \tfrac{E}{c}$. Pinta, joka absorboi valon, ottaa tämän liikemäärän vastaan, joten valon voima on
> ```latex
> F = \frac{P}{c}
> ```
> missä $F$ on valon pintaan kohdistama voima ($\text{N}$), $P$ pintaan osuvan valon teho ($\text{W}$) ja $c$ valon nopeus. Peilistä fotoni heijastuu takaisin: sen liikemäärä muuttuu arvosta $p$ arvoon $-p$, joten muutos on $2p$ ja voima kaksinkertainen, $F = \tfrac{2P}{c}$. Voima on pieni: $1{,}0\,\text{W}$:n lasersäde työntää mustaa pintaa voimalla $\tfrac{1{,}0\,\text{W}}{2{,}998 \cdot 10^8\,\text{m/s}} \approx 3{,}3 \cdot 10^{-9}\,\text{N}$.

**Tarkistus:** $\text{W}/(\text{m/s}) = \text{J/m} = \text{N}$; $1/2{,}998 \cdot 10^8 = 3{,}34 \cdot 10^{-9}$; tehtävän vastaus $2 \cdot 1361 \cdot 32 / 2{,}998 \cdot 10^8 = 2{,}905 \cdot 10^{-4}\,\text{N}$ pysyy samana.

**Työmäärä:** pieni.

---

## 4. FY5 Ääni aaltona ja FY7 Valon polarisaatio: Esimerkit-vaihe on kokonaan syventävä

**Missä:** `FY5/fy5-14/inquiry.json:331–368` (otsikot ”Syventävä: esimerkki”, ”Syventävä: etsi virhe”, ”Syventävä: sovella uuteen tilanteeseen”); `FY7/fy7-15/lesson.md:180` ja `:281` (”Syventävä esimerkki”).

**Mitä opiskelija ajattelee:** ”Nämä on merkitty syventäviksi, eli voin ohittaa ne. Luin teorian, kaikki tuntui selvältä, siirryn tehtäviin.”

**Miksi haittaa:** Ydinpolkua kulkeva opiskelija ei näe yhtään vaiheistettua esimerkkiä eikä tuota mitään ennen tehtäviä. Äänen luvussa ydinsisällössä on kuitenkin laskettavaa (huojunta $f_\text{H} = |f_1 - f_2|$, äänen nopeuden määritys, FFT-spektrin luku), ja polarisaatiossa selitettävää. Juuri tässä vaiheessa syntyy tunne osaamisesta ilman näyttöä.

**Korjaus, FY5:** ydinesimerkki Esimerkit-vaiheen alkuun (`example-names.json`: *Viulun virittäminen huojunnan avulla*); nykyinen Doppler-esimerkki jää sen jälkeen syventäväksi. Tehtävänanto ja ratkaisun runko:

> Viulun A-kieltä viritetään ääniraudalla, jonka taajuus on $440\,\text{Hz}$. Kun kieli ja äänirauta soivat yhtä aikaa, kuuluu $3$ voimakasta hetkeä sekunnissa. Kun kieltä kiristetään hieman, huojunta hidastuu. Mikä oli kielen taajuus ennen kiristämistä?
>
> **Periaate.** Huojuntataajuus on taajuuksien erotuksen suuruus, $f_\text{H} = |f_1 - f_2|$. Se ei kerro, kumpi taajuus on suurempi, joten tarvitaan toinen havainto.
> **Kaava ratkaistuna.** $f_\text{kieli} = f_\text{rauta} - f_\text{H}$ tai $f_\text{kieli} = f_\text{rauta} + f_\text{H}$.
> **Sijoitus.** $440\,\text{Hz} - 3\,\text{Hz} = 437\,\text{Hz}$ tai $440\,\text{Hz} + 3\,\text{Hz} = 443\,\text{Hz}$.
> **Tulos.** Kiristäminen kasvattaa aallon nopeutta kielessä ja nostaa taajuutta (luku *Seisova aalto: solmut, kuvut ja ominaistaajuudet*). Huojunta hidastui, joten ero pieneni, eli kieli oli ääniraudan alapuolella: $437\,\text{Hz}$.
> **Järkevyys.** Jos kieli olisi ollut $443\,\text{Hz}$, kiristäminen olisi kasvattanut eroa ja huojunta olisi nopeutunut.

**Korjaus, FY7:** ydinesimerkki sanalliseen selittämiseen (`example-names.json`: *Polaroidut lasit ja järven heijastus*):

> Kalastaja katsoo tyyntä järveä polaroiduilla aurinkolaseilla, ja pinnan häikäisy himmenee selvästi. Kun hän kallistaa päänsä olkapäätä vasten, häikäisy palaa. Selitä kumpikin havainto.
>
> **Malliratkaisu.** Vaakasuorasta vedenpinnasta heijastunut valo on osittain polarisoitunutta, ja sen sähkökenttä värähtelee enimmäkseen vaakasuunnassa. Lasien läpäisysuunta on pystysuora, joten ne absorboivat vaakasuuntaisen värähtelyn ja heijastus himmenee. Kun pää kallistuu $90^\circ$, läpäisysuunta kääntyy vaakasuoraksi eli samaksi kuin heijastuneen valon polarisaatiosuunta, ja heijastus pääsee läpi.

**Työmäärä:** keskikokoinen kummassakin luvussa (seitsemän vaihetta, nimi, katselmoinnit).

---

## 5. FY5 Värähtelyn suureet: radiaani käytössä ilman selitystä

**Missä:** `FY5/fy5-7/lesson.md:201` ja `:204`; sama oletus `FY5/fy5-9/lesson.md:112`.

**Mitä opiskelija ajattelee:** ”Laskin radiaanitilaan? Sain $\sin(2{,}618)$:sta $0{,}046$ ja vastaukseksi $0{,}18\,\text{cm}$. Mikä radiaani on, ja mistä tilan vaihtaa?”

**Miksi haittaa:** Sana radiaani ei esiinny FY1–FY4:n teksteissä eikä FY5:n aiemmissa luvuissa. Teksti sanoo vain ”koko kierros on $2\pi$ radiaania” ja käskee vaihtamaan tilan. Lyhyen matematiikan lukija ei ole kohdannut radiaania lainkaan, ja pitkän matematiikan lukijakin vasta samoihin aikoihin. Virhe on hiljainen: laskin antaa luvun, joka näyttää uskottavalta.

**Korjaus:** korvaa rivin 201 viimeinen virke ”Sinin argumentti on radiaaneina, joten laskin on asetettava radiaanitilaan.” tekstillä

> Sinin argumentti $\tfrac{2\pi t}{T}$ on kulma radiaaneina. Radiaani on kulman yksikkö, jossa täysi kierros on $2\pi \approx 6{,}28$ eli $360^\circ$, joten yksi radiaani on noin $57{,}3^\circ$. Laskin on siksi asetettava radiaanitilaan (RAD). Jos laskin on astetilassa (DEG), sama kulma kirjoitetaan asteina: $360^\circ \cdot \tfrac{t}{T}$.

**Tarkistus:** esimerkin kulma $360^\circ \cdot 0{,}25/0{,}60 = 150^\circ$, $\sin 150^\circ = 0{,}500$, sama kuin $\sin 2{,}618$.

**Työmäärä:** pieni.

---

## 6. FY8 Hajoamislaki: kolme tunnusta vaihtaa merkitystä edellisestä luvusta

**Missä:** `FY8/fy8-9/lesson.md:63–70` ja `:123–129`; vertaa `FY8/fy8-8/lesson.md:14` ($A$ massaluku, $N$ neutroniluku) ja `:262` ($\lambda$ aallonpituus).

**Mitä opiskelija ajattelee:** ”$A = \lambda N$: massaluku on aallonpituus kertaa neutroniluku?”

**Miksi haittaa:** Edellisessä luvussa $A$ oli massaluku, $N$ neutroniluku ja $\lambda$ gammafotonin aallonpituus. Seuraavan luvun pääkaavassa kaikki kolme tarkoittavat muuta. Symbolit on kyllä nimetty kaavan alla, mutta yksin lukeva lukee kaavan ensin. Lukemistani luvuista löysin tunnuksen vaihtumisesta huomautuksen vain kahdesta kohdasta (jännitysvoima $S$ heiluriluvussa, energia $W$ kondensaattoriluvussa), ja ne toimivat hyvin.

**Korjaus:** ensimmäiseksi kappaleeksi otsikon ”## Kaava: Hajoamislaki” alle (rivi 63):

> Kolme tunnusta tarkoittaa tässä luvussa muuta kuin luvussa *Atomiydin ja radioaktiivinen hajoaminen*. Siellä $A$ oli massaluku, $N$ neutroniluku ja $\lambda$ aallonpituus. Hajoamislaissa $A$ on aktiivisuus, $N$ hajoamattomien ytimien määrä ja $\lambda$ hajoamisvakio. Yksikkö kertoo, kummasta on kyse: aktiivisuus on becquereleinä ja hajoamisvakio yksikössä $\tfrac{1}{\text{s}}$, aallonpituus metreinä.

**Työmäärä:** pieni.

---

## 7. FY7 Generaattori ja vaihtovirta: miksi tehollisarvossa on $\sqrt{2}$ eikä $2$

**Missä:** `FY7/fy7-7/lesson.md:164–169`.

**Mitä opiskelija ajattelee:** ”Tehon keskiarvo on puolet huippuarvosta. Miksi jännite sitten jaetaan luvulla $\sqrt{2}$ eikä kahdella?”

**Miksi haittaa:** Teksti toteaa, että keskimääräinen teho on puolet huipputehosta, ja antaa heti kaavat $U = \tfrac{U_0}{\sqrt{2}}$ ja $I = \tfrac{I_0}{\sqrt{2}}$. Väliaskel puuttuu, ja ilman sitä kaava on ulkoa opeteltava. Lisäksi huippuarvo on kaavaosan alussa $e_0$ ja tässä $U_0$ ilman mainintaa, että ne ovat sama suure.

**Korjaus:** rivillä 164 virkkeen ”…ja sen keskiarvo on puolet huippuarvosta.” jälkeen:

> Keskimääräinen teho on siis $P = \tfrac{1}{2} U_0 I_0$. Puolikas jaetaan tasan jännitteelle ja virralle: $\tfrac{1}{2} U_0 I_0 = \tfrac{U_0}{\sqrt{2}} \cdot \tfrac{I_0}{\sqrt{2}}$. Siksi jakajana on $\sqrt{2}$ eikä $2$: näin määriteltyjen arvojen tulo on suoraan keskimääräinen teho. Generaattorin jännitteen huippuarvo $e_0$ on sama suure kuin tässä $U_0$.

**Tarkistus:** $\sin^2$:n keskiarvo jakson yli on $\tfrac{1}{2}$; $\tfrac{1}{\sqrt{2}} \cdot \tfrac{1}{\sqrt{2}} = \tfrac{1}{2}$.

**Työmäärä:** pieni.

---

## 8. FY7 Magnetismin luvut: kaksi eri sääntöä samalla nimellä, ja rinnakkaisten johtimien päättely ohitetaan

**Missä:** `FY7/fy7-2/lesson.md:95`, `FY7/fy7-3/lesson.md:29`, `FY7/fy7-4/lesson.md:31` ja `:114`.

**Mitä opiskelija ajattelee:** ”Oikean käden sääntö: peukalo virran suuntaan ja sormet… kiertävät vai osoittavat kenttään? Ja miten siitä seuraa, että samansuuntaiset virrat vetävät toisiaan?”

**Miksi haittaa:** Nimi ”oikean käden sääntö” tarkoittaa hiukkasluvussa ja voimaluvussa ojennetun käden sääntöä (voiman suunta) ja kenttäluvussa koukistettujen sormien sääntöä (kentän kiertosuunta). Voimaluku sanoo säännön olevan sama kuin hiukkaselle, mutta ei sano, että se on eri kuin edellisen luvun sääntö. Rivillä 114 tulos ”Oikean käden säännöstä seuraa, että…” vaatii molempia sääntöjä peräkkäin, eikä päättelyä näytetä.

**Korjaus 1:** rivillä 31 virkkeen ”Se on sama sääntö kuin positiiviselle varatulle hiukkaselle, sillä…” jälkeen:

> Se on eri sääntö kuin luvussa *Virtajohtimen ja käämin magneettikenttä*: siellä koukistetut sormet näyttivät johtimen oman kentän kiertosuunnan, tässä ojennettu käsi näyttää voiman suunnan, kun kentän suunta jo tunnetaan.

**Korjaus 2:** korvaa rivillä 114 virke ”Oikean käden säännöstä seuraa, että **samansuuntaiset virrat vetävät toisiaan puoleensa ja vastakkaissuuntaiset hylkivät**.” tekstillä

> Voiman suunta saadaan kahdessa vaiheessa. Ensin koukistettujen sormien sääntö antaa johtimen $1$ kentän suunnan johtimen $2$ kohdalla. Sitten ojennetun käden sääntö antaa voiman, jonka tämä kenttä kohdistaa johtimen $2$ virtaan. Kun virrat ovat samansuuntaiset, voima osoittaa kohti johdinta $1$, ja kun toinen virta käännetään, voima kääntyy. **Samansuuntaiset virrat vetävät siis toisiaan puoleensa ja vastakkaissuuntaiset hylkivät.**

**Tarkistus:** virta $+y$ kummassakin, johdin 2 johtimen 1 oikealla puolella: kenttä johtimen 2 kohdalla $-z$ (paperin sisään), voima $\overline{I} \times \overline{B}$ suuntaan $-x$ eli kohti johdinta 1.

**Työmäärä:** pieni.

---

## 9. FY5 Kappaleen tasapaino: $r$ tarkoittaa eri pituutta kuin edellisessä luvussa

**Missä:** `FY5/fy5-2/lesson.md:61` ja `:64`; vertaa `FY5/fy5-1/lesson.md:103` ja `:137`.

**Mitä opiskelija ajattelee:** ”Edellisessä luvussa $M = Fd\sin\alpha$ ja $r = d\sin\alpha$. Nyt $M = F\sin\alpha \cdot r$. Onko sini mukana kahdesti, vai onko $r$ nyt eri asia?”

**Miksi haittaa:** Momenttiluvussa $d$ on vaikutuskohdan etäisyys akselista ja $r$ koko voiman varsi. Tasapainoluvun rivillä 61 $r$ on yhä voiman varsi, mutta kolme riviä myöhemmin $r$ on vaikutuskohdan etäisyys saranasta (kohtisuoran komponentin varsi). Kumpikin on oikein, mutta sama kirjain vaihtaa merkitystä kappaleen sisällä juuri siinä kohdassa, jossa opiskelija oppii komponenttitavan.

**Korjaus:** rivin 64 loppuun, lausekkeen $M = F\sin\alpha \cdot r$ jälkeen:

> Tässä $r$ on kohtisuoran komponentin varsi eli vaikutuskohdan etäisyys saranasta, sama pituus, jota luvussa *Momentti: voiman kiertävä vaikutus* merkittiin $d$:llä. Tapa antaa saman tuloksen kuin koko voiman varsi: koko voiman varsi on $r\sin\alpha$, ja $M = F \cdot r\sin\alpha$.

**Työmäärä:** pieni.

---

## 10. FY7 Valon interferenssi ja diffraktio: luku ei nojaa FY5:n interferenssiehtoon

**Missä:** `FY7/fy7-13/lesson.md:119–123`; vertaa `FY5/fy5-12/lesson.md:84–88`.

**Mitä opiskelija ajattelee:** ”Matkaero ja kokonainen määrä aallonpituuksia, tämä oli jo ääniaalloissa. Mutta siellä oli $n$, täällä $k$. Onko tämä eri sääntö?”

**Miksi haittaa:** Luku viittaa FY5:stä vain lukuun *Aalto kohtaa esteen tai raon*. Ehto $\Delta s = n\lambda$ ja $\left(n + \tfrac{1}{2}\right)\lambda$ opetettiin luvussa *Aaltojen yhteisvaikutus: superpositio ja interferenssi*, mutta siihen ei viitata, joten opiskelija rakentaa saman asian uudelleen eikä tunnista sitä tutuksi. Kirjain vaihtuu ($n \to k$) hyvästä syystä, mutta syytä ei kerrota.

**Korjaus:** rivin 119 alkuun, ennen virkettä ”Kun valo tulee kohtisuoraan hilaan…”:

> Luvussa *Aaltojen yhteisvaikutus: superpositio ja interferenssi* kahden samassa vaiheessa olevan lähteen aallot vahvistivat toisiaan, kun matkaero oli $\Delta s = n\lambda$, ja heikensivät, kun se oli $\left(n + \tfrac{1}{2}\right)\lambda$. Hilan raot ovat tällaisia lähteitä, joten ehto on sama. Kokonaislukua merkitään nyt $k$:lla, koska $n$ on optiikassa taitekerroin.

**Työmäärä:** pieni.

---

## 11. FY7 Generaattori: ”vuo vaihtelee kosinin tavoin” ilman perustetta

**Missä:** `FY7/fy7-7/lesson.md:12`, `:36` ja `:137`; vertaa `FY7/fy7-5/lesson.md:45`.

**Mitä opiskelija ajattelee:** ”Vuo on $BA$, sitten nolla, sitten $-BA$. Miksi juuri kosini eikä vaikka sahalaita?”

**Miksi haittaa:** Induktioluvussa vuo on $\Phi = BA$ vain kohtisuoralle silmukalle; vinosta silmukasta sanotaan, että vuo pienenee. Generaattoriluvussa annetaan $\Phi = BA\cos(2\pi f t)$ ja koko jännitteen sinimuoto perustellaan sillä, mutta välivaihetta kulmasta kosiniin ei ole.

**Korjaus:** rivin 12 loppuun:

> Väliasennoissa vuo saadaan näin. Kun käämi on kääntynyt kulman $\varphi$ asennosta, jossa sen taso on kohtisuorassa kenttää vastaan, käämi näyttää kentän suunnasta katsottuna kaventuneen: kenttäviivoja kulkee sen läpi vain pinta-alan $A\cos\varphi$ verran, joten $\Phi = BA\cos\varphi$. Tasaisessa pyörimisessä kulma kasvaa tasaisesti, $\varphi = 2\pi f t$, ja siksi vuo vaihtelee kosinin tavoin.

**Tarkistus:** $\varphi = 0$: $BA$; $90^\circ$: $0$; $180^\circ$: $-BA$, kuten rivin 12 teksti.

**Työmäärä:** pieni (uusi symboli $\varphi$ nimettävä; kuvaan ei kosketa).

---

## 12. FY8 Hajoamislaki, tehtävä L2-11: ytimien määrä massasta vaatii Avogadron vakion, jota FY8 ei mainitse

**Missä:** `FY8/fy8-9/exercises/exercises.json:399`; ratkaisu `solutions.md:464–471`.

**Mitä opiskelija ajattelee:** ”Annetaan grammat ja moolimassa. Miten niistä tulee ytimien määrä? Ja tämä pitäisi arvioida päässä.”

**Miksi haittaa:** Ratkaisu käyttää $N = \tfrac{m}{M} N_\text{A}$ ja hakee Avogadron vakion taulukosta. Sanat moolimassa, ainemäärä ja Avogadron vakio eivät esiinny yhdessäkään FY8:n luvun tekstissä. Kemiaa vähän lukenut jää jumiin ennen kuin pääsee tehtävän varsinaiseen ajatukseen (suuruusluokka-arvio aktiivisuudesta).

**Korjaus 1:** tehtävän tekstiin virkkeen ”Kaliumin moolimassa on $39{,}1\,\text{g/mol}$.” jälkeen:

> Atomien lukumäärä saadaan massasta kuten kemiassa: $N = \tfrac{m}{M} N_\text{A}$, missä $M$ on moolimassa ja $N_\text{A} = 6{,}022 \cdot 10^{23}\,\tfrac{1}{\text{mol}}$ Avogadron vakio.

**Korjaus 2:** `lesson.md` rivin 135 loppuun (Hajoamisvakio ja aktiivisuus):

> Jos näytteestä tunnetaan massa eikä ytimien määrää, $N$ lasketaan ainemäärän kautta: $N = \tfrac{m}{M} N_\text{A}$, missä $m$ on isotoopin massa, $M$ sen moolimassa ja $N_\text{A} = 6{,}022 \cdot 10^{23}\,\tfrac{1}{\text{mol}}$ Avogadron vakio. Esimerkiksi $1{,}0\,\text{g}$:ssa koboltti-60:tä on $\tfrac{1{,}0\,\text{g}}{60\,\text{g/mol}} \cdot 6{,}022 \cdot 10^{23}\,\tfrac{1}{\text{mol}} \approx 1{,}0 \cdot 10^{22}$ ydintä.

**Tarkistus:** tehtävän luvut: $140/39{,}1 = 3{,}58\,\text{mol}$, $\cdot\, 6{,}022 \cdot 10^{23} \cdot 1{,}17 \cdot 10^{-4} = 2{,}5 \cdot 10^{20}$; $\lambda = 0{,}693/3{,}945 \cdot 10^{16}\,\text{s} = 1{,}76 \cdot 10^{-17}\,\tfrac{1}{\text{s}}$; $A = 4{,}4 \cdot 10^{3}\,\text{Bq}$. Tehtävän vastaus on oikein.

**Työmäärä:** pieni.

---

## 13. FY5 Jousivärähtelijä ja heiluri: jaksonajan perustelussa kaksi askelta hypätään yli

**Missä:** `FY5/fy5-9/lesson.md:82` ja `:112`.

**Mitä opiskelija ajattelee:** ”Mistä $a_\text{n} = \tfrac{4\pi^2 A}{T^2}$ tuli? Minä opin $\tfrac{v^2}{r}$. Ja miksi varjon kiihtyvyys on verrannollinen $x$:ään?”

**Miksi haittaa:** Perustelu on kaavan ainoa ”miksi”, ja siinä on kaksi näkymätöntä askelta: ratanopeuden sijoitus normaalikiihtyvyyteen ja komponentin suhde $\tfrac{x}{A}$. Rivillä 112 käytetään lisäksi radiaania (”$\sin\alpha$ on likimain kulma radiaaneina”, $s = l\alpha$) ilman lukuesimerkkiä. Perustelu on niin tiivis, että sen voi vain uskoa.

**Korjaus:** korvaa rivin 82 kaksi ensimmäistä virkettä (”Kaavan voi perustella… verrannollinen poikkeamaan.”) tekstillä

> Kaavan voi perustella ympyräliikkeen avulla. Kun kappale kiertää tasaisesti ympyrää, jonka säde on $A$, kierrosajalla $T$, sen ratanopeus on $v = \tfrac{2\pi A}{T}$ ja normaalikiihtyvyys $a_\text{n} = \tfrac{v^2}{A} = \tfrac{4\pi^2 A}{T^2}$ kohti keskipistettä (luku *Normaalikiihtyvyys ja ympyräliikkeen liikeyhtälö*). Kappaleen varjo halkaisijan suuntaisella seinällä liikkuu edestakaisin kuten värähtelijä. Kun varjon poikkeama keskikohdasta on $x$, seinän suuntainen osa kiihtyvyydestä on osuus $\tfrac{x}{A}$ koko normaalikiihtyvyydestä ja osoittaa kohti keskikohtaa. Varjon kiihtyvyys on siis $a = -\tfrac{4\pi^2}{T^2}x$ eli verrannollinen poikkeamaan.

Ja rivillä 112 virkkeen ”Pienillä kulmilla $\sin\alpha$ on likimain kulma radiaaneina” perään sulkeisiin:

> (esimerkiksi $10^\circ = 0{,}1745\,\text{rad}$ ja $\sin 10^\circ = 0{,}1736$)

**Tarkistus:** $10^\circ \cdot \pi/180 = 0{,}17453$; $\sin 10^\circ = 0{,}17365$.

**Työmäärä:** pieni.

---

## 14. FY5 Jousivärähtelijä ja heiluri: kuvaaja alkaa ääriasennosta, edellisen luvun malli nollasta

**Missä:** `FY5/fy5-9/lesson.md:36–38`; vertaa `FY5/fy5-7/lesson.md:197–199`.

**Mitä opiskelija ajattelee:** ”Edellisessä luvussa $x = A\sin\left(\tfrac{2\pi t}{T}\right)$ ja käyrä lähti nollasta. Tässä sanotaan siniaallon muotoinen, mutta käyrä lähtee huipulta. Hetkellä $0$ sinin pitäisi olla nolla.”

**Miksi haittaa:** Edellinen luku sitoi sinimallin ajanoton alkuun (”tämän luvun laskutehtävissä ajanotto alkaa aina niin”). Seuraavan luvun ensimmäinen kuvaaja rikkoo oletuksen selittämättä, ja opiskelija epäilee joko kaavaa tai kuvaa.

**Korjaus:** rivin 36 loppuun:

> Kuvan käyrä alkaa ääriasennosta, koska kappale päästetään irti sivuun vedettynä hetkellä $t = 0$. Luvun *Värähtelyn suureet: jaksonaika, taajuus ja amplitudi* yhtälö $x = A\sin\left(\tfrac{2\pi t}{T}\right)$ kuvaa samaa liikettä, kun ajanotto aloitetaan tasapainoaseman ohituksesta: käyrä on sama, mutta neljännesjakson verran siirtynyt.

**Työmäärä:** pieni.

---

## 15. FY6 Lähdejännite ja sisäinen resistanssi: $E$ oli juuri energia

**Missä:** `FY6/fy6-8/lesson.md:12`; vertaa `FY6/fy6-6/lesson.md:132` ja `FY6/fy6-7/lesson.md:91` ($E$ energia) sekä `FY6/fy6-11/lesson.md` kaavaosa ($E$ sähkökentän voimakkuus).

**Mitä opiskelija ajattelee:** ”$U = E - R_\text{s} I$: jännite on energia miinus jännite?”

**Miksi haittaa:** Kahdessa edellisessä luvussa $E = Pt$ oli energia. Lähdejänniteluvussa $E$ on lähdejännite, ja kolme lukua myöhemmin sähkökentän voimakkuus. Vaihdos selitetään vasta kondensaattoriluvussa jälkikäteen (hyvä lause, mutta viisi lukua myöhässä). Teksti tosin sanoo lähdejännitteen kertovan energian varausyksikköä kohti, mikä lisää sekaannusta, kun kirjain on sama.

**Korjaus:** rivillä 12 virkkeen ”…lähdejännite $1{,}5\,\text{V}$ tarkoittaa energiaa $1{,}5\,\text{J}$ jokaista coulombia kohti.” jälkeen:

> Tunnus $E$ on tässä luvussa lähdejännite, ei energia kuten luvuissa *Sähköteho ja vastuksen lämpeneminen* ja *Sähköenergia kotona*. Yksikkö erottaa ne: lähdejännite on voltteina, energia jouleina.

Vastaava yksi virke luvun *Homogeeninen sähkökenttä* kaavaosaan: ”Tunnus $E$ on tästä luvusta alkaen sähkökentän voimakkuus ($\text{V/m}$), ei lähdejännite.”

**Työmäärä:** pieni.

---

# Kurssikohtaiset arviot: mikä toimii ja pitää säilyttää

Arviot perustuvat yllä lueteltuun otokseen, eivät jokaisen luvun läpilukuun.

## FY5

Kurssin vahvin piirre on, että jokainen uusi luku alkaa edellisen tuloksesta nimeltä mainiten: tasapaino momentista, normaalikiihtyvyys ratanopeudesta, satelliitti gravitaatiolaista ja ympyräliikkeestä, seisova aalto heijastuksesta ja superpositiosta. Lukija ei joudu arvaamaan, mihin uusi asia kiinnittyy. Kaavat eivät putoa taivaalta: $v^2$-riippuvuus perustellaan sanoin kahdella tekijällä, amplitudin riippumattomuus jaksonajasta päätellään voimasta ja matkasta, ja $2\pi\tfrac{t}{T}$ johdetaan pyörivästä pisteestä. Nämä sanalliset ”miksi juuri näin” -kappaleet ovat parasta, mitä yksin opiskeleva voi saada, ja ne pitää säilyttää lyhentämättä. Pysähdyslaatikot osuvat oikeisiin virhekäsityksiin (puolikas jakso, keskeisvoima omana nuolenaan, tukien kuormat), ja esimerkkien Järkevyys-vaihe tarkistaa tuloksen aidosti toista reittiä. Keskipakoisvoiman ja painottomuuden käsittely on täsmällistä ja rehellistä mallin rajoista (ympyrämallin pätevyys, heilurin suuret kulmat taulukkona). Siirtotehtävät ovat pääosin yhden askeleen päässä esimerkistä, ja vihjeet etenevät kysymyksestä kaavaan. Heikoin lenkki on matemaattinen esitieto (radiaani, kuutiojuuri), ei fysiikka.

## FY6

Luetuissa luvuissa (Kirchhoff, lähdejännite, akut, potentiaali, kondensaattori) kantava ajatus on potentiaali korkeutena, ja sitä käytetään johdonmukaisesti: silmukan kierros, napajännite, latauspiiri ja kondensaattorin energia kirjoitetaan kaikki potentiaalin nousuina ja laskuina, ja potentiaalikuvaaja toistuu samassa muodossa. Tämä yksi malli läpi kurssin on säilyttämisen arvoinen. Latauspiirin etumerkit perustellaan virran suunnalla akun sisällä eikä säännöllä. Negatiivisen varauksen potentiaalienergia, tavallinen kompastuskivi, on selitetty poikkeuksellisen selvästi (kumpikin varaus lähtee suuntaan, jossa sen potentiaalienergia pienenee). Kondensaattorin energian puolikas perustellaan keskimääräisellä jännitteellä ja kolmion pinta-alalla, ja teksti sanoo suoraan, että latauksessa ”puolet” on mallin tulos eikä yleinen laki. Arkiset avaukset (lintu johdolla, ajovalojen himmeneminen) palaavat tekstissä laskettuina, eivät jää koristeiksi. Siirtotehtävät pysyvät lähellä esimerkkiä, ja useat yhdistävät aiempaa kurssia nimeltä (lämpömäärä FY3:sta). Kondensaattoriluvun huomautus tunnuksesta $W$ on malli siitä, miten tunnusten vaihtuminen kannattaa kertoa; sama tapa puuttuu muualta.

## FY7

Magnetismin osassa uudet lait rakennetaan aiemmista: ympyrärata magneettikentässä FY5:n keskeisvoimasta, liikkuvan johtimen jännite hiukkaseen kohdistuvasta voimasta ja kentän ja jännitteen yhteydestä, generaattorin huippuarvo liikkuvan johtimen jännitteestä. Sama tulos näytetään usein kahta reittiä (tanko: voimien tasapaino ja induktiolaki), mikä on vahvaa. Induktiolaissa keskimääräinen ja hetkellinen jännite erotetaan selvästi ja sidotaan kuvaajan kulmakertoimeen ilman, että derivaattaa vaaditaan. Optiikassa ohuen kalvon luku on kurssin paras: optinen matkaero perustellaan aallonpituuden lyhenemisellä, kääntävä heijastus sidotaan FY5:n köysikokeeseen, ja musta kalvo sekä ikkunalasin värittömyys selitetään samalla mallilla. Lukuarvot ovat lähteistettyjä ja ajantasaisia (tuulivoima, LHC), mikä tekee tekstistä uskottavan. Syventävän aineksen merkitseminen (Malus, Brewster) on selkeää; ongelma on vain se, että merkintä vie mukanaan koko Esimerkit-vaiheen. Heikoin kohta on suuntasääntöjen nimeäminen, ei niiden sisältö.

## FY8

Kvanttiosan siirtotehtävät ovat aineiston kekseliäimpiä (valomonistin, fluoresenssi, ionisaatio viritystilasta, kuitulaserin pumppaus), ja useimmat ovat silti ratkaistavissa luvun omalla sisällöllä. Etsi virhe -tehtävät osuvat todellisiin virheisiin (nanometrit metreiksi, energiatason ja energiaeron sekoittaminen, hajoamisvakio ilman $\ln 2$:ta). Hajoamislaki esitetään ensin muodossa $\left(\tfrac{1}{2}\right)^{t/T_{1/2}}$, joka on ymmärrettävä ilman eksponenttifunktiota, ja satunnaisuus erotetaan suuren joukon säännöllisyydestä jo ennusteissa ja kokeissa; tämä järjestys kannattaa pitää. Massavajeluvun kirjanpito atomimassoilla (miksi vetyatomit eivätkä protonit, milloin elektronin massa lisätään) on tarkempaa kuin useimmissa oppikirjoissa. Tehtävälistoissa on aidosti erilaisia tehtävätyyppejä: mittausaineiston sovitus, taustan vähennys, kuvaajan luku, suuruusluokka-arvio. Kurssin riski on symbolikuorma: samat kirjaimet ($\lambda$, $A$, $N$, $e$, $E$) kantavat eri merkityksiä peräkkäisissä luvuissa, ja matemaattiset työkalut (logaritmi, $e$) oletetaan tutuiksi. Fysiikan selitykset itse ovat kunnossa.
