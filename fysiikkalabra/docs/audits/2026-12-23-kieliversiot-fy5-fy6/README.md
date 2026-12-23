# Kieliversiot FY5 ja FY6: englanti ja selkosuomi vastaan suomi (2026-12-23)

Vertailupohja on hyväksytty suomi. Luettu: FY5 ja FY6, luvut, tehtävät, ratkaisut, tutkimukset, exit ticket, kuvatekstit (figures.json), Sovella ja koe, kaikki kolme kieltä. `review/`-kansioita ei luettu. SVG-kuvioiden geometriarivit ja kielten kesken identtiset rivit karsittiin lukunäkymästä.

Rivinumerot viittaavat haaroihin `claude/5d-fy5` (PR #1756, c0d491f) ja `claude/5d-fy6` (PR #1766, c3b6f57). Polut alkavat hakemistosta `fysiikkalabra/content/`. **Korjauksia ei ole viety sisältöön**; ne odottavat koordinaattorin vuoroa.

Sivuhavainto rajauksen ulkopuolelta: "Formula figure" esiintyy myös tiedostoissa en/FY4/fy4-12 ja en/FY7/fy7-1.

| Ryhmä | Kohtia |
|---|---|
| A. Sisältölöydökset | 35 |
| B. Kielivirheet | 31 |
| C. Harkittavat lisäykset | 3 |
| D. FI-lista | 8 |

Sama virhe monella rivillä on yksi kohta.

## A. Sisältölöydökset

### 1. fi-easy/FY5/fy5-4/figures.json:27 [fi-easy]
- SUOMI: "Käyrälle on merkitty piste apuviivoin: nopeudella 15 normaalikiihtyvyys on 3." (fi-rivi: kuvan suomenkielinen alt, saman rivin 27 avain; kuvaan viittaa fi/FY5/fy5-4/exercises/exercises.json rivi 284)
- NYT: "Käyrällä on piste apuviivoineen: nopeudella 20 normaalikiihtyvyys on 5."
- UUSI: "Käyrällä on piste apuviivoineen: nopeudella 15 normaalikiihtyvyys on 3."
- SYY: Alt-tekstin pisteen arvot ovat väärät; suomen ja englannin mukaan piste on (15; 3).

### 2. fi-easy/FY5/fy5-9/lesson.md:10 [fi-easy]
- SUOMI: "se on suoraan verrannollinen poikkeamaan $x$ tasapainoasemasta ja osoittaa aina kohti tasapainoasemaa." (fi-rivi 10; suomessa ei ole tasapainoaseman määritelmää)
- NYT: Tasapainoasema on kohta, jossa kappale on levossa, kun jousi ei vedä eikä työnnä.
- UUSI: Tasapainoasema on kohta, jossa kappale voi pysyä levossa, koska siihen vaikuttavat voimat kumoavat toisensa.
- SYY: Selkosuomeen lisätty ehto "jousi ei vedä eikä työnnä" ei päde pystysuorassa jousessa, ja saman luvun mukaan siinä jousi on tasapainossa venynyt matkan x0.

### 3. fi-easy/FY5/fy5-9/lesson.md:251 [fi-easy]
- SUOMI: "Silloin amplitudi pysyy lähes samana, eikä kello edistä eikä jätätä." (fi-rivi 237)
- NYT: Silloin kello ei edistä eikä jätätä.
- UUSI: Silloin amplitudi pysyy lähes samana, eikä kello edistä eikä jätätä.
- SYY: Selkosuomesta puuttuu välivaihe, että amplitudi pysyy lähes samana (pieni puute, edeltävä virke mainitsee vaatimuksen).

### 4. en/FY5/fy5-10/exercises/exercises.json:336 [en]
- SUOMI: "Aallonpituus ei voi olla tuhansia metrejä huoneessa kuultavalla äänellä: kerrotulla tulolla ei ole aallonpituuden yksikköä." (fi-rivi 298)
- NYT: "A product like that does not have the unit of a wavelength, and a wavelength of thousands of metres is not an audible room sound."
- UUSI: "A product like that does not have the unit of a wavelength, and a sound heard in a room cannot have a wavelength of thousands of metres."
- SYY: Englannin virke väittää aallonpituuden olevan ääni, mikä on virheellinen ilmaus.

### 5. en/FY5/fy5-10/exercises/solutions.md:327 [en]
- SUOMI: "Pitkä aalto kiertää esteet, joten basso kuuluu esimerkiksi oven takaa, kun korkeat äänet vaimenevat." (fi-rivi 301)
- NYT: "which is why a small loudspeaker cannot make it."
- UUSI: "which is why a small loudspeaker cannot make it. A long wave bends around obstacles, so bass is heard, for example, from behind a door while high sounds are muffled."
- SYY: Järkevyys-kohdan viimeinen virke puuttuu.

### 6. fi-easy/FY5/fy5-10/lesson.md:12 [fi-easy]
- SUOMI: "esimerkiksi veden pinta-aallossa vesihiukkaset kiertävät lähes suljettua rataa, mutta kelluva esine ajautuu hitaasti aallon suuntaan." (fi-rivi 12)
- NYT: "Esimerkiksi veden pinta-aallossa kelluva esine ajautuu hitaasti aallon suuntaan."
- UUSI: "Esimerkiksi veden pinta-aallossa vesihiukkaset kiertävät lähes suljettua rataa, mutta kelluva esine ajautuu hitaasti aallon suuntaan."
- SYY: Selkotekstistä puuttuu tieto vesihiukkasten lähes suljetusta radasta.

### 7. fi-easy/FY5/fy5-10/lesson.md:71 [fi-easy]
- SUOMI: "Ideaalisessa narussa aallon nopeus määräytyy narun jännityksestä ja massasta pituusyksikköä kohti, joten se ei riipu taajuudesta eikä pienestä amplitudista; samoin ilmassa äänen nopeus ei käytännössä riipu taajuudesta." (fi-rivi 71)
- NYT: "Narun aallon ja ilman äänen nopeus ei myöskään riipu amplitudista, kun amplitudi on pieni."
- UUSI: "Ideaalisen narun aallon nopeus ei myöskään riipu amplitudista, kun amplitudi on pieni."
- SYY: Selkoteksti lisää ilman äänelle väitteen, jota suomessa ei ole, ja jättää narulta ehdon "ideaalinen" pois.

### 8. fi-easy/FY5/fy5-10/exercises/solutions.md:301 [fi-easy]
- SUOMI: "Pitkä aalto kiertää esteet, joten basso kuuluu esimerkiksi oven takaa, kun korkeat äänet vaimenevat." (fi-rivi 301)
- NYT: "Siksi pieni kaiutin ei pysty tuottamaan sitä."
- UUSI: "Siksi pieni kaiutin ei pysty tuottamaan sitä. Pitkä aalto kiertää esteet. Siksi basso kuuluu esimerkiksi oven takaa, kun korkeat äänet vaimenevat."
- SYY: Järkevyys-kohdan viimeinen virke puuttuu.

### 9. en/FY5/fy5-12/lesson.md:40 [en]
- SUOMI: "Toisissa harja kohtaa aina pohjan, ja vesi pysyy lähes levossa. Tällaiset paikat muodostavat kokonaisia viivoja, joita sanotaan **solmuviivoiksi**." (fi-rivi 40)
- NYT: "The water is at rest along whole lines, which are called **nodal lines**."
- UUSI: "Such points form whole lines, which are called **nodal lines**."
- SYY: Käännöksestä putoaa "lähes": vesi näyttäisi olevan solmuviivoilla täysin levossa.

### 10. fi-easy/FY5/fy5-12/lesson.md:40 [fi-easy]
- SUOMI: "Tällaiset paikat muodostavat kokonaisia viivoja, joita sanotaan **solmuviivoiksi**." (fi-rivi 40)
- NYT: "Vesi on levossa kokonaisina viivoina, joita sanotaan **solmuviivoiksi**."
- UUSI: "Tällaiset kohdat muodostavat kokonaisia viivoja, joita sanotaan **solmuviivoiksi**."
- SYY: "Lähes" putoaa pois, ja ilmaus "levossa kokonaisina viivoina" on virheellistä suomea.

### 11. fi-easy/FY5/fy5-12/lesson.md:117 [fi-easy]
- SUOMI: "Kuviossa erottuu alaspäin viuhkana leviäviä tasaisen harmaita viivoja, ja niiden välissä on voimakkaita vaaleita ja tummia juovia." (fi-rivi 117, alt-teksti)
- NYT: "Kuviossa näkyy alaspäin leviäviä harmaita viivoja."
- UUSI: "Kuviossa näkyy alaspäin viuhkana leviäviä tasaisen harmaita viivoja. Niiden välissä on voimakkaita vaaleita ja tummia juovia."
- SYY: Alt-tekstistä puuttuvat vahvistavan interferenssin vaaleat ja tummat juovat.

### 12. fi-easy/FY5/fy5-14/lesson.md:424 [fi-easy]
- SUOMI: "Ambulanssi liikkeessä Torontossa. Kamera kääntyi auton mukana, joten tausta on epäterävä." (fi-rivi 424)
- NYT: "Ambulanssi ajaa Torontossa. Kun ambulanssi tulee kohti, sireeni kuulostaa korkeammalta."
- UUSI: "Ambulanssi ajaa Torontossa. Kamera kääntyi auton mukana, joten tausta on epäterävä. Kun ambulanssi tulee kohti, sireeni kuulostaa korkeammalta."
- SYY: Kuvatekstistä puuttuu virke, joka selittää, miksi kuvan tausta on epäterävä.

### 13. en/FY5/fy5-16/lesson.md:269 [en]
- Rivit: en/FY5/fy5-16/lesson.md:269, en/FY5/fy5-16/lesson.md:262, en/FY5/fy5-16/lesson.md:274, en/FY5/fy5-16/figures.json:36
- SUOMI: "sähkö → liike → ääni" ja "ääni → liike → sähkö" (myös vaihtoteksti)
- NYT: "signal → motion → sound" ja "sound → motion → signal" (myös vaihtoteksti; figures.json-rivit 30 ja 36)
- UUSI: "electricity" sanan "signal" tilalle näissä energiaketjuissa (tarkista, että mahtuu kuvaan)
- SYY: Kuva kertoo energian muuttumisesta, ja sähkö on kadonnut käännöksestä.

### 14. en/FY5/koe/solutions.md:631 [en]
- Rivit: en/FY5/koe/solutions.md:631, en/FY5/fy5-16/exercises/solutions.md:275
- SUOMI: $t_\text{v}$, $I_\text{v}$ (v = vertailu)
- NYT: $t_\text{v}$, $I_\text{v}$ englanninkielisissä ratkaisuissa (koe rivit 631–693, fy5-16 rivit 275–291)
- UUSI: $t_\text{ref}$, $I_\text{ref}$ (myös $t_\text{ref,1}$, $t_\text{ref,2}$)
- SYY: Suomen alaindeksi on jäänyt; muu englanti käyttää merkintää ref.

### 15. fi-easy/FY5/sovella/solutions.md:112 [fi-easy]
- SUOMI: Momentit ajatellaan laskettaviksi tornin pystysuoran kääntöakselin suhteen, vaikka pystysuorat painot eivät kierrä puomia sen ympäri. (fi-rivi 112)
- NYT: Momentit lasketaan tornin pystysuoran kääntöakselin suhteen. Pystysuorat painot eivät kuitenkaan kierrä puomia sen ympäri.
- UUSI: Ajatellaan, että momentit lasketaan tornin pystysuoran kääntöakselin suhteen. Pystysuorat painot eivät kuitenkaan kierrä puomia sen ympäri.
- SYY: Kohta kuvaa tyypillistä virhettä, mutta selkotekstissä virhe esitetään oikeana ohjeena ja on ristiriidassa seuraavan virkkeen kanssa.

### 16. fi-easy/FY5/sovella/solutions.md:373 [fi-easy]
- SUOMI: saa kaksi pistettä, kun opiskelija kertoo jättävänsä jousen massan huomiotta ja perustelee oletuksen: energiaperiaatteen pisteen (ensimmäinen kriteeri ilman tehollista massaa) ja yhtälön pisteen (massana $m$). (fi-rivi 373)
- NYT: saa kaksi pistettä: energiaperiaatteen pisteen (ensimmäinen kriteeri ilman tehollista massaa) ja yhtälön pisteen (massana $m$). Tuloksen piste edellyttää tehtävän mukaista mallia.   (ja rivillä 375: Opiskelijan pitää kertoa, että hän jättää jousen massan huomiotta, ja perustella oletus.)
- UUSI: saa kaksi pistettä, kun opiskelija kertoo jättävänsä jousen massan huomiotta ja perustelee oletuksen: energiaperiaatteen pisteen (ensimmäinen kriteeri ilman tehollista massaa) ja yhtälön pisteen (massana $m$). Tuloksen piste edellyttää tehtävän mukaista mallia.   (ja rivin 375 virke "Opiskelijan pitää kertoa ... oletus." poistetaan)
- SYY: Kahden pisteen ehto on siirretty tulospistettä koskevan virkkeen perään, jolloin se näyttää kuuluvan tulospisteeseen.

### 17. fi-easy/FY6/fy6-1/exercises/exercises.json:222 [fi-easy]
- SUOMI: "Taulukossa on esimerkkiaineisto: kulahtaneen pariston lampun läpi kulkevan virran mittaus, kun virta hiipuu ajan kuluessa." (fi-rivi 222)
- NYT: "Lamppu on kulahtaneessa paristossa, ja virta heikkenee ajan kuluessa."
- UUSI: "Lamppu on kytketty kulahtaneeseen paristoon, ja virta heikkenee ajan kuluessa."
- SYY: Lamppu ei ole pariston sisällä, vaan se saa virtansa kulahtaneesta paristosta.

### 18. en/FY6/fy6-3/exercises/solutions.md:170 [en]
- SUOMI: "Suoralta luetaan kaukana toisistaan oleva piste: kun $I = 50{,}0\,\text{mA}$, suora on kohdassa $U = 7{,}5\,\text{V}$." (fi-rivi 152)
- NYT: "A point far from the others is read from the line"
- UUSI: "A point far from the origin is read from the line"
- SYY: Tarkoitus on lukea piste kaukaa origosta (kuten seuraava virke ja selkosuomi sanovat), ei "muista kaukana olevaa" pistettä.

### 19. fi-easy/FY6/fy6-6/exercises/solutions.md:151 [fi-easy]
- SUOMI: "asettuvat suoralle, jonka molemmille puolille jää pisteitä" (fi-rivi 151)
- NYT: "Pisteet $(P;\ \Delta T)$ ovat suoralla. Suoran molemmille puolille jää pisteitä."
- UUSI: "Pisteet $(P;\ \Delta T)$ ovat likimain suoralla. Suoran molemmille puolille jää pisteitä."
- SYY: Nykyinen teksti väittää pisteiden olevan suoralla ja heti perään sen molemmilla puolilla; suomi tarkoittaa sovitettua suoraa, jonka ympärille pisteet hajoavat.

### 20. fi-easy/FY6/fy6-6/exercises/solutions.md:173 [fi-easy]
- SUOMI: "eikä virta kulu lampussa" (fi-rivi 177)
- NYT: "eikä virta kulu lampussa loppuun"
- UUSI: "eikä virta kulu lampussa"
- SYY: Lisätty sana "loppuun" antaa ymmärtää, että virta kuluu lampussa osittain.

### 21. fi-easy/FY6/fy6-9/lesson.md:84 [fi-easy]
- SUOMI: "Kun nimellisjännite on noin $3{,}7\,\text{V}$, yksi kenno varastoi energiaa noin $3{,}7\,\text{V} \cdot 60\,\text{Ah} \approx 220\,\text{Wh}$." (fi-rivi 84)
- NYT: "Jännite on noin $3{,}7\,\text{V}$."
- UUSI: "Nimellisjännite on noin $3{,}7\,\text{V}$."
- SYY: Käännöksestä puuttuu, että kyse on nimellisjännitteestä, joka on luvun avaintermi (lievä).

### 22. en/FY6/fy6-12/inquiry.json:110 [en]
- SUOMI: Ohjelma ei käytä kaavaa $E_\\text{k} = |q|U$; se seuraa voimasta ja matkasta. (fi-rivi 110)
- NYT: The program does not use the formula $E_\\text{k} = |q|U$; it follows the force and the distance.
- UUSI: The program does not use the formula $E_\\text{k} = |q|U$; the formula follows from the force and the distance.
- SYY: Suomen "seuraa voimasta ja matkasta" tarkoittaa, että kaava on voiman ja matkan seuraus, mutta englanti sanoo, että ohjelma seuraa (tarkkailee) voimaa ja matkaa.

### 23. fi-easy/FY6/fy6-12/inquiry.json:110 [fi-easy]
- SUOMI: Ohjelma ei käytä kaavaa $E_\\text{k} = |q|U$; se seuraa voimasta ja matkasta. (fi-rivi 110)
- NYT: Ohjelma ei käytä kaavaa $E_\\text{k} = |q|U$. Se seuraa voimaa ja matkaa.
- UUSI: "Ohjelma ei käytä kaavaa $E_\text{k} = |q|U$. Kaava seuraa voimasta ja matkasta."
- SYY: Selkosuomessa sijamuoto on vaihtunut ("voimaa ja matkaa"), jolloin virke sanoo ohjelman tarkkailevan niitä eikä kaavan seuraavan niistä.

### 24. en/FY6/fy6-13/inquiry.json:5 [en]
- SUOMI: "laskemaan kondensaattorin varauksen, kapasitanssin ja levykondensaattorin kapasitanssin levyjen mitoista ja eristeestä." (fi-rivi 5)
- NYT: "calculate the charge and capacitance of a capacitor, and the capacitance of a parallel-plate capacitor from its dimensions."
- UUSI: "calculate the charge and capacitance of a capacitor, and the capacitance of a parallel-plate capacitor from its dimensions and dielectric."
- SYY: Käännöksestä puuttuu eriste.

### 25. fi-easy/FY6/fy6-13/exercises/exercises.json:171 [fi-easy]
- SUOMI: "Arvioi ensin päässä, minkä suuruusluokan energia kondensaattoriin varastoituu." (fi-rivi 171)
- NYT: "Jos luvun kerroin on alle $3$, suuruusluokka pyöristyy alaspäin, muuten ylöspäin (esimerkiksi $4{,}5$ antaa $10^{1}$)."
- UUSI: "Jos luvun kerroin on alle $3$, suuruusluokka pyöristyy alaspäin, muuten ylöspäin."
- SYY: Esimerkkiluku 4,5 on täsmälleen tehtävän laskettu energia (4,5 J), joten suomesta puuttuva esimerkki paljastaa oikean vastauksen.

### 26. en/FY6/fy6-14/inquiry.json:187 [en]
- SUOMI: "Missä lähteen jännite on estosuunnassa?" (fi-rivi 187)
- NYT: "In which direction does the whole voltage of the source appear across the LED?"
- UUSI: "Where is the voltage of the source in the reverse direction?"
- SYY: Käännös kysyy eri asiaa (kumpi suunta) ja paljastaa samalla vastauksen, että jännite on LEDin yli.

### 27. fi-easy/FY6/fy6-14/inquiry.json:187 [fi-easy]
- SUOMI: "Missä lähteen jännite on estosuunnassa?" (fi-rivi 187)
- NYT: "Kummassa suunnassa koko lähteen jännite on LEDin yli?"
- UUSI: "Missä lähteen jännite on estosuunnassa?"
- SYY: Käännös kysyy eri asiaa (kumpi suunta) ja paljastaa samalla vastauksen, että jännite on LEDin yli.

### 28. en/FY6/fy6-15/lesson.md:129 [en]
- SUOMI: "sekä sisustusvalaisimen liittäminen valaisinliittimellä." (fi-rivi 129)
- NYT: "connecting a light fitting with a lighting connector block"
- UUSI: "connecting an interior light fitting with a lighting connector block"
- SYY: Rajaus "sisustus-" puuttuu, joten maallikolle sallittu työ laajenee.

### 29. en/FY6/fy6-15/exercises/solutions.md:203 [en]
- Rivit: en/FY6/fy6-15/exercises/solutions.md:203, en/FY6/fy6-15/exercises/solutions.md:214, en/FY6/fy6-15/exercises/solutions.md:233
- SUOMI: $I_\text{s}$ (sulake), $I_\text{j}$ (johto)
- NYT: $I_\text{s} = 16\,\text{A}$ ja $I_\text{j} = I_\text{s} + I$ (rivit 203, 214, 233)
- UUSI: $I_\text{f}$ (fuse) ja $I_\text{c}$ (cable); tarkista samalla kaikki saman ratkaisun kaavarivit
- SYY: Suomen alaindeksit ovat jääneet; samassa tiedostossa sulake on muualla $I_\text{f}$.

### 30. fi-easy/FY6/fy6-15/exercises/exercises.json:116 [fi-easy]
- SUOMI: "Ihmisen jalkojen välistä jännitettä kutsutaan askeljännitteeksi" (fi-rivi lesson.md:117; tehtävän fi-tekstissä ei määritelmää)
- NYT: "Askeljännite on jännite, joka on maassa kahden askelen välillä."
- UUSI: "Askeljännite on jännite ihmisen kahden jalan välillä."
- SYY: Lisätty määritelmä on väärä; askeljännite on jalkojen välinen jännite.

### 31. fi-easy/FY6/fy6-15/exercises/exercises.json:215 [fi-easy]
- SUOMI: "Kuinka suuri virta ryhmäjohdossa silloin kulkee? Vastaa ampeereina." (fi-rivi 215)
- NYT: "Kuinka suuri virta ryhmäjohdossa silloin kulkee? Ylittääkö se sulakkeen nimellisvirran? Vastaa virta ampeereina."
- UUSI: "Kuinka suuri virta ryhmäjohdossa silloin kulkee? Vastaa virta ampeereina."
- SYY: Ylimääräinen kysymys, jota suomessa ei ole (ja pari on jo valittu niin, ettei raja ylity).

### 32. fi-easy/FY6/fy6-15/exit-ticket.json:7 [fi-easy]
- SUOMI: "Maallikko eli sähköalan koulutusta vailla oleva sähkönkäyttäjä" (fi-rivi lesson.md:129)
- NYT: "Maallikko on henkilö, jolla ei ole sähköalan ammattitutkintoa."
- UUSI: "Maallikko on henkilö, jolla ei ole sähköalan koulutusta."
- SYY: "Ammattitutkinto" on eri ehto kuin koulutus (ja ristiriidassa oppitunnin kanssa).

### 33. fi-easy/FY6/fy6-15/lesson.md:137 [fi-easy]
- SUOMI: "sekä sisustusvalaisimen liittäminen valaisinliittimellä." (fi-rivi 129)
- NYT: "sekä valaisimen liittäminen valaisinliittimellä eli sokeripalalla."
- UUSI: "sekä sisustusvalaisimen liittäminen valaisinliittimellä eli sokeripalalla."
- SYY: Rajaus "sisustus-" puuttuu, joten maallikolle sallittu työ laajenee.

### 34. en/FY6/fy6-16/meta.json:8 [en]
- SUOMI: "LOPS FY6: sähköturvallisuus: sulake, suojausluokitus ja läpilyöntilujuus" (fi-rivi 8)
- NYT: "LOPS FY6: electrical safety: fuse, enclosure rating (IP rating) and dielectric strength"
- UUSI: "LOPS FY6: electrical safety: fuse, protection class and dielectric strength"
- SYY: Suojausluokitus tarkoittaa suojausluokkia (I–III), ei IP-kotelointiluokkaa; fy6-15 käyttää samasta lauseesta "protection class".

### 35. en/FY6/sovella/solutions.md:217 [en]
- SUOMI: "- b-kohdassa lampun jännitteen saa laskea myös suoraan $U_\text{L} = R_\text{r} I = 4{,}0\,\Omega \cdot 2{,}5\,\text{A}$." (fi-rivi 200, Hyväksytään myös -listan viimeinen kohta)
- NYT: "- In part d the voltage of the lamps ($8.6\,\text{V}$) may also be calculated and it may be stated that the lamps shine dimmer than before."
- UUSI: (rivi poistetaan)
- SYY: Suomessa (ja selkosuomessa) ei ole tällaista d-kohdan hyväksymisperustetta.

## B. Kielivirheet

### 36. en/FY5/fy5-3/exercises/exercises.json:129 [en]
- Rivit: en/FY5/fy5-3/exercises/exercises.json:129, en/FY5/fy5-3/exercises/exercises.json:306, en/FY5/fy5-3/exercises/solutions.md:316, en/FY5/fy5-3/exercises/solutions.md:317, en/FY5/fy5-3/exercises/solutions.md:337, en/FY5/fy5-3/exercises/solutions.md:338, en/FY5/fy5-3/exercises/solutions.md:349
- SUOMI: "ratanopeus"
- NYT: "orbital speed" (karusellin piste, päiväntasaajalla seisova ihminen)
- UUSI: "speed" (monikossa "speeds"). Maan rataliikettä koskevat kohdat jätetään.
- SYY: "Orbital speed" tarkoittaa kiertoradan nopeutta; luvun oppitunti käyttää sanaa "speed".

### 37. en/FY5/fy5-3/lesson.md:15 [en]
- Rivit: en/FY5/fy5-3/lesson.md:15, en/FY5/fy5-3/lesson.md:35, en/FY5/fy5-3/lesson.md:45, en/FY5/fy5-3/lesson.md:78, en/FY5/fy5-3/figures.json:3, en/FY5/fy5-3/figures.json:4, en/FY5/fy5-3/figures.json:7, en/FY5/fy5-3/figures.json:8, en/FY5/fy5-3/figures.json:14
- SUOMI: "Kaavakuva:" / "Kaavakuva ylhäältä:"
- NYT: "Formula figure:" / "Formula figure from above:"
- UUSI: "Schematic figure:" / "Schematic figure from above:"
- SYY: "Kaavakuva" tarkoittaa kaaviokuvaa (schematic figure), ei kaavaa (formula).

### 38. en/FY5/fy5-5/exercises/solutions.md:208 [en]
- SUOMI: "kun hän käyttää etäisyytenä $r = 400\,\text{km}$ ja saa liian suuren voiman." (fi-rivi 200)
- NYT: "when they use the distance $r = 400\,\text{km}$ and gets too large a force."
- UUSI: "when they use the distance $r = 400\,\text{km}$ and get too large a force."
- SYY: Subjekti "they" vaatii verbimuodon "get".

### 39. en/FY5/fy5-5/exercises/solutions.md:294 [en]
- SUOMI: "Tunnetuilla arvoilla $\gamma M \approx 3{,}98 \cdot 10^{14}\,\text{m}^3/\text{s}^2$, mikä vastaa keskiarvoa." (fi-rivi 278)
- NYT: "With the known values $\gamma M \approx 3.98 \cdot 10^{14}\,\text{m}^3/\text{s}^2$, which corresponds to the mean."
- UUSI: "The known values give $\gamma M \approx 3.98 \cdot 10^{14}\,\text{m}^3/\text{s}^2$, which corresponds to the mean."
- SYY: Englannin virkkeestä puuttuu pääverbi.

### 40. en/FY5/fy5-6/exercises/solutions.md:112 [en]
- SUOMI: "Kilometrin tarkkuudella mitattujen korkeuksien erotuksessa $2\,\text{km}$ olisi vain yksi merkitsevä numero" (fi-rivi 108)
- NYT: "The difference $2\,\text{km}$ of altitudes measured to the nearest kilometre would have only one significant figure"
- UUSI: "The difference of $2\,\text{km}$ between altitudes measured to the nearest kilometre would have only one significant figure"
- SYY: Englannin rakenteesta puuttuu prepositio.

### 41. en/FY5/fy5-10/exercises/exercises.json:120 [en]
- SUOMI: "kevyt punainen nauha" (fi-rivi 113)
- NYT: "with a light red ribbon tied to its midpoint"
- UUSI: "with a lightweight red ribbon tied to its midpoint"
- SYY: "light red" tarkoittaa vaaleanpunaista, mutta suomessa nauha on kevyt ja punainen.

### 42. fi-easy/FY5/fy5-13/inquiry.json:399 [fi-easy]
- SUOMI: "Kielen pituus on puolet aallonpituudesta, ja kielen päät ovat kupuja." (fi-rivi 399)
- NYT: "Kielen pituus on puolet aallonpituudesta, ja kielen päät ovat kuvut."
- UUSI: "Kielen pituus on puolet aallonpituudesta, ja kielen päät ovat kupuja."
- SYY: Predikatiivin pitää olla monikon partitiivi "kupuja"; "päät ovat kuvut" on virheellistä suomea.

### 43. fi-easy/FY5/fy5-14/inquiry.json:258 [fi-easy]
- SUOMI: "mitä ero kertoo sointiväristä?" (fi-rivi 258)
- NYT: "mitä ero kertoo sointivärista?"
- UUSI: "mitä ero kertoo sointiväristä?"
- SYY: Kirjoitusvirhe (vokaalisointu: "sointiväristä").

### 44. fi-easy/FY5/fy5-15/exercises/solutions.md:234 [fi-easy]
- SUOMI: "Kolme desibeliä vastaisi kaksinkertaista intensiteettiä ja viisi desibeliä intensiteettiä $10^{0{,}5} = 3{,}2$-kertaiseksi" (fi-rivi 233)
- NYT: "Viisi desibeliä vastaisi intensiteettiä $10^{0{,}5} = 3{,}2$-kertaiseksi."
- UUSI: "Viisi desibeliä vastaisi $10^{0{,}5} = 3{,}2$-kertaista intensiteettiä."
- SYY: Lause on kieliopillisesti rikki (partitiivi ja translatiivi eivät sovi yhteen); sama rakennevirhe on myös suomen lähteessä, joka kannattaa korjata samalla.

### 45. en/FY5/koe/solutions.md:683 [en]
- SUOMI: annos pienenee noin $2^{4{,}33} \approx 20$-osaan b-kohdan $200\,\%$:sta, noin $10\,\%$:iin. (fi-rivi 683)
- NYT: the dose decreases to about $2^{4.33} \approx 20$ times smaller than the $200\,\%$ of part b, to about $10\,\%$.
- UUSI: the dose decreases to about one twentieth ($2^{4.33} \approx 20$) of the $200\,\%$ of part b, to about $10\,\%$.
- SYY: "decreases to about 20 times smaller than" on kieliopillisesti virheellinen.

### 46. fi-easy/FY5/koe/tasks.json:55 [fi-easy]
- SUOMI: Tasapaksu lankku lepää vaakasuorana kahden pukin varassa, jotka ovat lankun päiden alla. (fi-rivi 55)
- NYT: Pukki on tukijalka.
- UUSI: Pukki on tukiteline.
- SYY: Pukki on teline eikä tukijalka, joten sanaselitys on väärä.

### 47. fi-easy/FY6/fy6-1/figures.json:32 [fi-easy]
- SUOMI: "Kuvaaja akun latausvirrasta ajan funktiona. Vaaka-akselilla aika t sekunteina 0–120, pystyakselilla virta I ampeereina 0–0,6. Virta on 0,50 ampeeria ajan 0–40 sekuntia ja pienenee sitten tasaisesti nollaan ajanhetkeen 100 sekuntia mennessä. Sen jälkeen virta on nolla." (figures.json:n avain, rivi 32; fi:llä ei ole figures.jsonia)
- NYT: "A graph of the charging current of a battery as a function of time. On the horizontal axis the time t in seconds 0–120, on the vertical axis the current I in amperes 0–0.6. The current is 0.50 amperes for the time 0–40 seconds and then falls steadily to zero by the time 100 seconds. After that the current is zero."
- UUSI: "Kuvaaja akun latausvirrasta ajan funktiona. Vaaka-akselilla on aika t sekunteina 0–120. Pystyakselilla on virta I ampeereina 0–0,6. Virta on 0,50 ampeeria ajan 0–40 sekuntia. Sitten virta pienenee tasaisesti nollaan ajanhetkeen 100 sekuntia mennessä. Sen jälkeen virta on nolla."
- SYY: Selkosuomen kuvateksti on englanniksi.

### 48. fi-easy/FY6/fy6-1/exercises/solutions.md:90 [fi-easy]
- SUOMI: "Jos virta olisi ollut koko $50\,\text{s}$ suurempi arvo $0{,}40\,\text{A}$, varaus olisi $20\,\text{C}$" (fi-rivi 90)
- NYT: "Jos virta olisi ollut koko ajan $50\,\text{s}$ suurempi arvo $0{,}40\,\text{A}$"
- UUSI: "Jos virta olisi ollut koko ajan eli $50\,\text{s}$ suurempi arvo $0{,}40\,\text{A}$"
- SYY: Virke on kieliopillisesti rikki ("koko ajan 50 s").

### 49. en/FY6/fy6-2/lesson.md:40 [en]
- SUOMI: "Punainen johto kytketään jännitettä ja pieniä virtoja mitattaessa liittimeen $\text{V}\ \text{mA}$ ja suuria virtoja mitattaessa liittimeen $10\,\text{A}$." (fi-rivi 40)
- NYT: "and in the jack $10\,\text{A}$ when measuring large currents."
- UUSI: "and to the jack $10\,\text{A}$ when measuring large currents."
- SYY: Verbi "is connected" vaatii preposition "to".

### 50. fi-easy/FY6/fy6-2/lesson.md:42 [fi-easy]
- Rivit: fi-easy/FY6/fy6-2/lesson.md:42, fi-easy/FY6/fy6-2/figures.json:8
- SUOMI: "mittausalueet 2 V, 20 V, 200 mA ja 10 A; osoitin on alueella 2 V." (fi-rivi 42)
- NYT: "mittausalueet 2 V, 20 V, 200 mA ja 10 A. osoitin on alueella 2 V."
- UUSI: "mittausalueet 2 V, 20 V, 200 mA ja 10 A. Osoitin on alueella 2 V."
- SYY: Virke alkaa pienellä kirjaimella.

### 51. fi-easy/FY6/fy6-5/exercises/solutions.md:9 [fi-easy]
- SUOMI: "ovat yhteensä samat $3{,}0\,\text{A}$" (fi-rivi 9)
- NYT: "ovat yhteensä saman $3{,}0\,\text{A}$"
- UUSI: "ovat yhteensä samat $3{,}0\,\text{A}$"
- SYY: Kielivirhe: väärä sijamuoto (saman, pitää olla samat).

### 52. fi-easy/FY6/fy6-7/inquiry.json:5 [fi-easy]
- SUOMI: "laskemaan laitteen käyttämän sähköenergian tehosta ja käyttöajasta kilowattitunteina ja jouleina." (fi-rivi 5)
- NYT: "laskemaan, kuinka paljon sähköenergiaa laite käyttää. Laskeminen onnistuu laitteen tehosta ja käyttöajasta kilowattitunteina ja jouleina."
- UUSI: "laskemaan, kuinka paljon sähköenergiaa laite käyttää. Lasket sen laitteen tehosta ja käyttöajasta kilowattitunteina ja jouleina."
- SYY: "Laskeminen onnistuu tehosta ja käyttöajasta kilowattitunteina" on virheellinen rakenne (lievä).

### 53. fi-easy/FY6/fy6-8/exercises/exercises.json:346 [fi-easy]
- SUOMI: "Kuvaajassa on auton käynnistysakun napajännite virran funktiona viidellä käynnistysmoottorin kuormituksella (mallista lasketut pisteet) ja pisteiden kautta piirretty suora." (fi-rivi 346)
- NYT: "Mallista lasketut pisteet ovat viisi, ja jokainen vastaa eri kuormitusta käynnistysmoottorille."
- UUSI: "Mallista laskettuja pisteitä on viisi, ja jokainen vastaa käynnistysmoottorin eri kuormitusta."
- SYY: "Pisteet ovat viisi" on kielioppivirhe.

### 54. fi-easy/FY6/fy6-9/exercises/exercises.json:281 [fi-easy]
- SUOMI: "Lue arvot kuvaajasta, laske latauksessa akun läpi kulkenut varaus ja sen avulla akkuun varastoitunut energia." (fi-rivi 281)
- NYT: "Laske sitten varaus-tiedon avulla akkuun varastoitunut energia."
- UUSI: "Laske sitten varauksen avulla akkuun varastoitunut energia."
- SYY: "varaus-tiedon" on kirjoitusvirhe (turha yhdysmerkki ja kömpelö yhdyssana).

### 55. fi-easy/FY6/fy6-9/inquiry.json:63 [fi-easy]
- SUOMI: "Virtaa ei määrää laturin jännite yksin vaan laturin jännitteen ja kennon lähdejännitteen erotus" (fi-rivi 63)
- NYT: "Virran ei päätä pelkkä laturin jännite. Virran päättää laturin jännitteen ja kennon lähdejännitteen erotus."
- UUSI: "Pelkkä laturin jännite ei määrää virtaa. Virran määrää laturin jännitteen ja kennon lähdejännitteen erotus."
- SYY: Kieltolauseessa objektin on oltava partitiivissa ("virtaa"), ja "päättää virran" on väärä verbi tässä merkityksessä.

### 56. fi-easy/FY6/fy6-9/lesson.md:89 [fi-easy]
- SUOMI: "Erijännitteisiä akkuja voi verrata vain energian avulla" (fi-rivi 89)
- NYT: "Eri jännitteisiä akkuja voi verrata vain energian avulla."
- UUSI: "Erijännitteisiä akkuja voi verrata vain energian avulla."
- SYY: "Erijännitteinen" kirjoitetaan yhteen.

### 57. fi-easy/FY6/fy6-10/exercises/exercises.json:272 [fi-easy]
- SUOMI: Kun pallojen keskipisteiden etäisyys on $r$, palloon B kohdistuvan sähköisen voiman suuruus on $F$. (fi-rivi 272)
- NYT: Voima kohdistuu eli osuu palloon B.
- UUSI: (poistetaan virke)
- SYY: Voima ei "osu" kappaleeseen, joten selitys käyttää väärää sanaa, eikä suomessa ole tällaista virkettä.

### 58. en/FY6/fy6-12/exercises/exercises.json:59 [en]
- SUOMI: Kentän suuntaan negatiiviseen varaukseen kohdistuu voima vastakkaiseen suuntaan, joten kenttä tekee siihen negatiivisen työn ja sen potentiaalienergia kasvaa. (fi-rivi 59)
- NYT: In the direction of the field a force in the opposite direction acts on the negative charge, so the field does negative work on it and its potential energy increases.
- UUSI: The force on the negative charge points opposite to the field, so when the charge moves in the direction of the field, the field does negative work on it and its potential energy increases.
- SYY: Englannin virke on sekava ja näyttää ristiriitaiselta ("in the direction of the field a force in the opposite direction"); myös suomen virke on kömpelö.

### 59. fi-easy/FY6/fy6-13/exercises/solutions.md:116 [fi-easy]
- SUOMI: "Kun paksuus tunnetaan, levykondensaattorin kaavasta ratkaistaan pinta-ala, jolla kapasitanssi on haluttu." (fi-rivi 116)
- NYT: "Kun paksuus tunnetaan, levykondensaattorin kaavasta ratkaistaan pinta-ala. Sillä kapasitanssi on haluttu."
- UUSI: "Kun paksuus tunnetaan, levykondensaattorin kaavasta ratkaistaan pinta-ala, jolla kapasitanssi on haluttu."
- SYY: Erillinen "Sillä"-virke luetaan perustelukonjunktiona (koska), ja merkitys muuttuu.

### 60. fi-easy/FY6/fy6-14/figures.json:17 [fi-easy]
- SUOMI: "Kuvaaja mittakaavassa: vihreän LEDin virta I milliampeereina sen jännitteen U_D funktiona voltteina." (figures.json-avain, rivi 17)
- NYT: "Kuvaaja mittakaavassa. vihreän LEDin virta I milliampeereina sen jännitteen U_D funktiona voltteina."
- UUSI: "Kuvaaja mittakaavassa. Kuvassa on vihreän LEDin virta I milliampeereina sen jännitteen U_D funktiona voltteina."
- SYY: Virke alkaa pienellä kirjaimella ja siitä puuttuu predikaatti.

### 61. fi-easy/FY6/fy6-14/inquiry.json:114 [fi-easy]
- SUOMI: "missä $I_\\text{L}$ on valon synnyttämä virta" (fi-rivi 114)
- NYT: "\\right)$, Tässä $I_\\text{L}$ on valon synnyttämä virta."
- UUSI: "\\right)$. Tässä $I_\\text{L}$ on valon synnyttämä virta."
- SYY: Pilkun jälkeen alkaa uusi virke isolla kirjaimella, joten pilkun tilalle kuuluu piste.

### 62. fi-easy/FY6/fy6-14/lesson.md:40 [fi-easy]
- Rivit: fi-easy/FY6/fy6-14/lesson.md:40, fi-easy/FY6/fy6-14/figures.json:8
- SUOMI: "Kuvaaja mittakaavassa, laskettu luvun diodimallilla: diodin virta I milliampeereina" (fi-rivi 40)
- NYT: "Kuvaaja mittakaavassa. Se on laskettu luvun diodimallilla. diodin virta I milliampeereina"
- UUSI: "Kuvaaja mittakaavassa. Se on laskettu luvun diodimallilla. Kuvassa on diodin virta I milliampeereina"
- SYY: Virke alkaa pienellä kirjaimella ja siitä puuttuu predikaatti.

### 63. fi-easy/FY6/fy6-14/exercises/solutions.md:44 [fi-easy]
- SUOMI: "joten tarvitaan virtaa $10\,\text{mA}$ vastaava jännite." (fi-rivi 44)
- NYT: "Siksi tarvitaan se jännite, joka vastaa virtaa $10\,\text{mA}$ vastaava jännite."
- UUSI: "Siksi tarvitaan se jännite, joka vastaa virtaa $10\,\text{mA}$."
- SYY: Lopussa on ylimääräinen toisto "vastaava jännite".

### 64. en/FY6/fy6-15/exercises/solutions.md:296 [en]
- SUOMI: "(luku *Sähköteho ja vastuksen lämpeneminen*)" (fi-rivi 264)
- NYT: "(chapter *Electric power and heating of a resistor*)"
- UUSI: "(chapter *Electric power and the heating of a resistor*)"
- SYY: Luvun nimi ei vastaa luvun otsikkoa.

### 65. fi-easy/FY6/fy6-15/exercises/exercises.json:316 [fi-easy]
- Rivit: fi-easy/FY6/fy6-15/exercises/exercises.json:316, fi-easy/FY6/fy6-15/exercises/solutions.md:236
- SUOMI: "lämpötila on vakiintunut"
- NYT: "lämpötila oli pysähtynyt" / "lämpötila on pysähtynyt"
- UUSI: "lämpötila ei enää muuttunut" / "lämpötila ei enää muutu"
- SYY: Lämpötila ei "pysähdy".

### 66. fi-easy/FY6/fy6-15/lesson.md:28 [fi-easy]
- SUOMI: "eriste vaurioituu ja voi syttyä tulipalo. Sulake katkaisee virran ennen sitä." (fi-rivi 28)
- NYT: "Eriste on johtimen ympärillä oleva muovikuori, joka ei johda sähköä. Sulake katkaisee virran ennen sitä."
- UUSI: "Eriste on johtimen ympärillä oleva muovikuori, joka ei johda sähköä. Sulake katkaisee virran ennen kuin näin käy."
- SYY: Väliin lisätty määritelmä katkaisee viittauksen "ennen sitä", joka näyttää nyt tarkoittavan eristettä.

## C. Harkittavat lisäykset (voivat olla tahallisia)

### 67. fi-easy/FY5/fy5-3/exercises/exercises.json:150 [fi-easy]
- SUOMI: "Arvioi ensin päässä, minkä suuruusluokan nopeudella" (fi-rivi 150)
- NYT: "Valitse sopiva suuruusluokka. Suuruusluokka on kymmenpotenssi. Jos kerroin kymmenpotenssin edessä on yli $3$, valitse seuraava suurempi kymmenpotenssi."
- UUSI: "(poistetaan lisäys, jos se ei ole tarkoituksellinen)"
- SYY: Selkotehtävään on lisätty pyöristyssääntö (yli 3), jota suomen tehtävänanto ei anna; lisäys voi olla tahallinen selkotuki, joten opettajan tai kutsujan harkittava.

### 68. en/FY6/fy6-5/exercises/exercises.json:153 [en]
- Rivit: en/FY6/fy6-5/exercises/exercises.json:153, en/FY6/fy6-5/exercises/exercises.json:162, en/FY6/fy6-5/exercises/exercises.json:191, en/FY6/fy6-5/exercises/exercises.json:199, en/FY6/fy6-5/exercises/exercises.json:341
- SUOMI: Näissä kohdissa ei mainita esimerkkiaineistoa (yhdessä muussa kohdassa mainitaan).
- NYT: "Sample data: …" / "…, sample data"
- UUSI: Poistetaan lisäys, ellei se ole tahallinen.
- SYY: Käännös lisää maininnan, jota suomessa ja selkosuomessa ei näissä kohdissa ole.

### 69. fi-easy/FY6/koe/tasks.json:1109 [fi-easy]
- SUOMI: "Akuston nimellisjännite on noin $51\,\text{V}$, ja tasajännitteen suojajänniteraja on $120\,\text{V}$." (fi-rivi 1109)
- NYT: " Suojajänniteraja on jännite, jota pienempi jännite ei yleensä aiheuta vaarallista sähköiskua kuivissa oloissa."
- UUSI: Poistetaan lisätty virke, ellei selitys ole tahallinen.
- SYY: Selkoon lisätty käsitteen selitys, jota suomessa ei ole. Tehtävässä kysytään juuri, miksi raja ei riitä turvallisuuden arviointiin, joten harkitse poistoa.

## D. Suomen tekstin huomiot (FI-lista, suomeen ei ole koskettu)

### 70. fi/FY5/fy5-3/exercises/solutions.md:135 [FI]
- SUOMI: "Tulos annetaan kahdella merkitsevällä numerolla, kuten sen pyöristetyssä muodossa ilmoitetaan." (fi-rivi 135)
- NYT: "Tulos annetaan kahdella merkitsevällä numerolla, kuten sen pyöristetyssä muodossa ilmoitetaan."
- UUSI: "(virke poistetaan tai perustellaan merkitsevät numerot lähtöarvosta)"
- SYY: Virke on kehäpäätelmä eikä perustele merkitsevien numeroiden määrää.

### 71. fi/FY5/fy5-15/exercises/exercises.json:363 [FI]
- SUOMI: "muuttaa tuloksen yli kymmenesosaan, joten suuruusluokka vaihtuu." (fi-rivi 363)
- NYT: "muuttaa tuloksen yli kymmenesosaan"
- UUSI: "muuttaa tulosta yli kymmenkertaisesti"
- SYY: Kerroin 4π ≈ 12,6 muuttaa tulosta yli kymmenkertaisesti; "yli kymmenesosaan" on väärin (en ja fi-easy ovat oikein).

### 72. fi/FY5/fy5-15/exercises/solutions.md:233 [FI]
- SUOMI: "viisi desibeliä intensiteettiä $10^{0{,}5} = 3{,}2$-kertaiseksi"
- NYT: sama
- UUSI: "viisi desibeliä $10^{0{,}5} = 3{,}2$-kertaista intensiteettiä"
- SYY: Lauseen rakenne on rikki (sama kuin selkosuomen löydöksessä).

### 73. fi/FY6/fy6-3/exercises/solutions.md:152 [FI]
- SUOMI: "Suoralta luetaan kaukana toisistaan oleva piste"
- NYT: "Suoralta luetaan kaukana toisistaan oleva piste"
- UUSI: "Suoralta luetaan kaukana origosta oleva piste"
- SYY: Yksi piste ei voi olla "kaukana toisistaan"; tarkoitetaan pistettä kaukana origosta.

### 74. fi/FY6/fy6-5/lesson.md:5 [FI]
- SUOMI: "Kahden ristikkopylvään välissä riippuu johtimet" (fi-rivi 5)
- NYT: "Kahden ristikkopylvään välissä riippuu johtimet"
- UUSI: "Kahden ristikkopylvään välissä riippuu johtimia"
- SYY: Suomen alt-tekstin kongruenssivirhe (selkosuomessa jo oikein); sama teksti on myös en/FY6/fy6-5/figures.json-tiedoston avaimena, joten avain pitää päivittää samalla.

### 75. fi/FY6/fy6-15/inquiry.json:178 [FI]
- SUOMI: "ihmiselle vaarallinen virta on kymmeniä milliampeereja, sadasosa sulakkeen nimellisvirrasta." (fi-rivi 178)
- NYT: sama; fi-easy rivi 178 "eli sadasosa sulakkeen nimellisvirrasta"
- UUSI: "ihmiselle vaarallinen virta on kymmeniä milliampeereja, vain murto-osa sulakkeen nimellisvirrasta."
- SYY: 30 mA on 10–16 A:sta noin 1/300–1/500, ei sadasosa.

### 76. fi/FY6/fy6-15/exercises/solutions.md:153 [FI]
- SUOMI: "Sulake suojaa johtoa ylikuumenemiselta, ja sen nimellisvirta on kymmeniä ampeereita." (fi-rivi 153)
- NYT: "sen nimellisvirta on kymmeniä ampeereita" (käännökset samoin)
- UUSI: "sen nimellisvirta on kymmenen ampeerin suuruusluokkaa"
- SYY: Ryhmäjohdon sulake on tyypillisesti 10 tai 16 A, ei "kymmeniä ampeereita".

### 77. fi/FY6/fy6-16/inquiry.json:177 [FI]
- SUOMI: "Kuormanhallinta pienentää latausvirtaa noin $12\,\text{A}$:iin saunan ajaksi tai keskeyttää latauksen hetkeksi." (fi-rivi 177)
- NYT: sama (käännökset vastaavat)
- UUSI: "... noin 12 A:iin saunan ajaksi (kun vedenkeitin on päällä, vielä pienemmäksi, noin 3 A:iin) tai keskeyttää latauksen hetkeksi."
- SYY: Samassa kappaleessa keitin on vaiheessa L1, jolloin 13,0 + 8,7 + 12 = 33,7 A ylittää edelleen 25 A (pieni tarkennus).

