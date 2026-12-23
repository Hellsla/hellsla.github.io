# TSC (Transatlantic Space Camp): loppuluku opiskelijan silmin (2026-12-23)

Riippumaton luku `main`ista (`c430d1ad`), kuusi rinnakkaista lukijaa ja koonti. Vain raportti: sivuja tai sisältöä ei ole muutettu.
Polut ovat hakemiston `fysiikkalabra/jaksot/transatlantic/` alla, polut `assets/…` hakemiston `fysiikkalabra/` alla. Kurssi on
englanniksi, joten UUSI on englanniksi. Lainaukset ovat JSON-lähteen muodossa (kenoviivat kahdennettuina).

## Opettajalle (yksi sivu)

- **Laskuvirheitä ei löytynyt tehtävien vastauksista.** Kaikki 16 oppitunnin ja 12 projektisivun luvut laskettiin uudelleen. Kaksi poikkeamaa:
  yksi väärä yksikkö (kohta 1) ja yksi välipyöristys (kohta 56).
- **Löydöksiä on 95:** virheitä 8, epäselviä 44, pieniä 41 ja epävarmoja 2.
- **Vastausruutuja ei ole.** Kurssissa ei ole automaattisesti tarkistettavia tehtäviä, joten hyväksymisrajoja ei voi olla väärin.

**Tärkeimmät korjattavat**

1. Oppitunti 5, haaste (kohta 3): pari siirtää salaa johdon. Se voi oikosulkea 5 V:n, ja saman sivun turvaohje kieltää sen.
2. Projekti A2 (kohta 41): puhaltimen kytkentää ei neuvota, ja opiskelija voi kytkeä sen suoraan kortin nastaan.
3. Projekti A3, kuva (kohta 6): kennosta lähtee vain yksi johto, joten kuvan kytkentä ei toimi.
4. Projekti B1, kuva (kohta 7): korkeusnuoli ei osoita antureiden korkeuseroa.
5. Oppitunti 15, kuva 2 (kohta 5): kuvan teksti näkyy muodossa "extminextinK,axisstartsat0".
6. Oppitunti 2, simulaation laskuesimerkki (kohta 1): yksikön pitää olla W·m/K, ei W/K.
7. Oppitunti 6, tehtävä 2 (kohta 4): malliksi annettu "parempi" kysymys rikkoo oman sääntönsä.
8. Projekti D3 (kohta 8): "No method is best on every measure" on väärin sivun omassa esimerkissä.
9. Oppitunti 5, rakennelma B (kohdat 17 ja 18): tulostusohje ei toimi, eikä vastusten arvoja anneta.
10. Projekti C2 (kohdat 46 ja 47): estesääntö jumittaa kiinteät reitit, ja kuvan reitti kulkee esteen läpi.

**Opettajan päätettävä**

- **Testin aika** (kohdat 2 ja 27): oppitunti 6 lupaa testille 55 min, oppitunti 8 antaa ajamiseen 25 min. Suositus: raja 40 min
  oppituntiin 6 ja lupa testata monta kuppia rinnakkain oppituntiin 8.
- **Book Club** (kohdat 52 ja 31): mitä muut tekevät, kun puhuja on 8 min sekaryhmässä? Sama aukko kahdella sivulla, valitse yksi tehtävä.
- **Oppitunti 16** (kohta 37): kahdeksan kohdan "The big question" ilman aikaa. Suositus: kotitehtäväksi.
- **Oppitunti 1** (kohta 59): mainitaanko Artemis II (huhtikuu 2026)?
- **Simulaation desimaalimerkki** (kohta 93): englanninkielisellä sivulla näkyy pilkku. Päätös B 607 jätti sen ennalleen FY2:ssa ja FY3:ssa; sama linja vai piste?

## Koko luettelo

Järjestys: virheet, epäselvät, pienet, epävarmat; luokan sisällä oppitunnit 1–16, sitten muut sivut.

| Luokka | Merkitys |
|---|---|
| virhe | fysiikka, yksikkö, kuva tai väite on väärin, tai ohje on ristiriidassa turvaohjeen tai aikataulun kanssa |
| epäselvä | opiskelija voi jäädä jumiin, tai ohje ja malli ovat ristiriidassa |
| pieni | epätarkkuus, joka ei muuta tulosta |
| epävarma | ei voitu varmistaa; tarkistettava ennen muutosta |

## Virheet (8)

### 1. Väärä yksikkö: kA ei ole W/K

- Paikka: `lessons/lesson-02.json:398`
- NYT: "Then $kA = 6.60\\cdot10^{-4}\\,\\text{W/K}$ and $Cd = 8.38\\,\\text{J}\\,\\text{m/K}$."
- UUSI: "Then $kA = 6.60\\cdot10^{-4}\\,\\text{W}\\,\\text{m/K}$ and $Cd = 8.38\\,\\text{J}\\,\\text{m/K}$."
- Miksi: W/(m·K) · m² = W·m/K. Nykyisillä yksiköillä Cd/(kA) antaisi s·m eikä sekunteja, joten yksikkötarkistus ei täsmää. Lukuarvot (6,60·10⁻⁴; 8,38; 1,27·10⁴ s; 212 min) ovat oikein.

### 2. L6:n aikaraja 55 min ei ole aika, jonka L8 antaa testin ajamiseen

- Paikka: `lessons/lesson-06.json:285` (sama raja riveillä 145, 372, 557, 586, 648, 769, 790, 817, 898); vrt. `lessons/lesson-08.json:280-283`
- NYT: "The test of lesson 8 has about $55\\,\\text{min}$." … "the time is $3\\cdot 13\\,\\text{min}=39\\,\\text{min}$. That fits."
- UUSI (rivin 285 ensimmäinen virke): "The work part of lesson 8 is $55\\,\\text{min}$, and it also holds the test plan, one change with a new test and the update. The plan gives about $25\\,\\text{min}$ to running the test. A longer test, up to about $40\\,\\text{min}$, works only if you write the update while the cups cool." Lisäksi rajat "about $55\\,\\text{min}$" → "about $40\\,\\text{min}$" muilla riveillä.
- Miksi: L8 jakaa 55 min: suunnitelma 10, testin ajo 25, muutos ja uusi testi 10, päivitys 10. L6:n malliehdotus (39 min) ja jopa 55 min:n suunnitelma läpäisevät L6:n tarkistuksen, mutta eivät mahdu L8:n 25 minuuttiin. Luku 40 on ehdotus, opettaja päättää; vaihtoehto on muuttaa L8:n aikajakoa. Tehtävän 4 vastaukset (90 min ei, 30 min kyllä) säilyvät rajalla 40.

### 3. Haasteessa pari siirtää salaa minkä tahansa johdon: ristiriita turvaohjeen kanssa

- Paikka: `lessons/lesson-05.json:652` (myös rivi 613)
- NYT: "Your partner moves one wire (or changes one number in the sheet) without telling you. Find the fault with the checklist and write what you checked, in order."
- UUSI: "Disconnect the power. Your partner pulls out one end of one wire and leaves it free, without telling you which one (or changes one number in the sheet). Your partner never moves a wire to another pin. Then connect the power, find the fault with the checklist and write what you checked, in order. Disconnect the power again before you put the wire back."
- Miksi: Siirretty johto voi oikosulkea 5 V:n ja GND:n tai vaihtaa anturin syötön ja maan. Saman sivun turvaohje (rivit 293–294) varoittaa juuri tästä ja vaatii parin tarkistuksen ennen virran kytkemistä. Irrotettu johto antaa saman vianetsintäharjoituksen turvallisesti.

### 4. "Parempi" tutkimuskysymys ei nimeä mitään muutettavaa, vaikka vastaus väittää niin

- Paikka: `lessons/lesson-06.json:728`
- NYT: "A better version: “How many obstacles does a slow rover avoid in $10$ runs?” Check: each better version has one change and one measurement."
- UUSI: "A better version: “How many collisions does a slow rover have in $10$ runs for each of three distance thresholds?” Check: each better version has one change and one measurement."
- Miksi: Mallikysymyksessä on vain mittaus, ei muutettavaa suuretta, joten se rikkoo ratkaisun oman periaatteen (rivi 722). Korvaava kysymys on sama kuin saman sivun taulukossa (rivi 183).

### 5. Kuvan 2 toinen kuvatekstirivi on rikki: LaTeX-komennon tilalla on sarkain

- Paikka: `kuvat/l15-caption-parts.svg:18` (oppitunti 15, `fig-caption`, `lessons/lesson-15.json:281`)
- NYT: "$\text{drop in }20\,<SARKAIN>ext{min}<SARKAIN>ext{ in K, axis starts at 0}$"
- UUSI: "$\text{drop in }20\,\text{min}\text{ in K, axis starts at 0}$"
- Miksi: Tiedostossa on kahdesti sarkainmerkki merkkien `\t` tilalla. Repon KaTeXilla ajettuna riviksi tulee "drop in 20extminextinK,axisstartsat0". Juuri tämä rivi on kuvatekstin osan 2 ("what it shows with units") malli, jota Step 3 ja tehtävä 4 käyttävät.

### 6. A3:n kytkentäkuvassa virtapiiri on auki: kennosta lähtee vain yksi johto

- Paikka: `kuvat/a3-panel-angle.svg:15` (viimeinen `path`), alt `jakso.json:1950`
- NYT: "M300 166H340V198H378M340 198V246H378M430 246H440V198H430"
- UUSI: lisää paluujohto vastuksen ja mittarin oikeasta yhteisestä solmusta kennon toiseen napaan, esim. lisäpolku `M440 246V262H180V252` (renderöity: johto kulkee juuri maaviivan yläpuolella ja erottuu). Alt: "Two wires from the panel, one from each end, run to a resistor box and a round voltmeter dial, which are connected side by side (in parallel) at the right."
- Miksi: Vastuksen ja volttimittarin oikea puoli on yhdistetty vain toisiinsa, ei kennoon. Kuvan mukaan kytkettynä virta ei kulje ja U = 0 V, vaikka ohje (rivi 1938) käskee kytkeä kennon vastukseen.

### 7. B1:n kuvan kaksoisnuoli ei mittaa antureiden korkeuseroa

- Paikka: `kuvat/b1-hill-sensor.svg:7`, alt `jakso.json:2280`, kuvateksti `jakso.json:2281`
- NYT: "M350 150V250M338 160l12-12 12 12M338 240l12 12 12-12" ja kuvateksti "The double arrow marks the height between them, which you measure."
- UUSI: `M350 110V207M338 122l12-12 12 12M338 195l12 12 12-12` ja ohuet vaakasuorat katkoviivat antureiden jalkojen tasoilta: `M300 110H350` ja `M120 207H350`
- Miksi: Alempi anturi seisoo rinteessä tasolla y = 207 ja ylempi huipulla y = 110, mutta nuoli kulkee maan tasosta y = 250 tasolle y = 150. Se alkaa anturin alapuolelta ja päättyy huipun alapuolelle, joten opiskelija voi mitata Δh:n väärästä kohdasta (maasta eikä alemmasta mittauspisteestä).

### 8. D3: "No method is best on every measure" ei pidä paikkaansa sivun omilla mittareilla

- Paikka: `jakso.json:4607`
- NYT: "No method is best on every measure. Giving each user its demand in order, or what is left if that is less, wastes nothing, but the last users may get nothing."
- UUSI: "These two simple rules are good at different things. Giving each user its demand in order, or what is left if that is less, wastes nothing, but the last users may get nothing."
- Miksi: Sivun omassa esimerkissä (tarjonta 12, tarpeet 5, 4, 3, 2) jako 4, 3, 3, 2 antaa käyttämättä 0, täyttämättä 2 ja pienimmän osuuden 3/4 = 0,75, eli se on paras kaikilla kolmella mittarilla (kaikki kokonaislukujaot käyty läpi). Murtoluvuilla tarpeen suhteessa jakaminen antaa kaikille 12/14 = 0,86 ja käyttämättä 0. Opiskelija, joka löytää tämän haulla, on sivun mukaan väärässä. Rivin 4683 "Neither rule is best on all three measures" on oikein, koska se koskee vain kahta sääntöä.


## Epäselvät (44)

### 9. Loppukoonti kysyy tehtävää, joka on määrätty kotiin

- Paikka: `lessons/lesson-03.json:894` (myös rivi 890; vertaa riviin 27)
- NYT: "Which orbit did I choose for My Satellite Mission, and why? One sentence with “because”."
- UUSI: "Which orbit would I choose for a satellite mission of my own, and why? One sentence with “because”. (You plan the mission at home.)"
- Miksi: Rivi 27 sanoo "The mission challenge and the seven exercises are the take-home part", eikä 35 min:n työosassa (rivit 330–334) ole haasteelle aikaa. Opiskelija ei ole tunnin lopussa vielä valinnut rataa. Rivillä 890 "your mission plan" kannattaa samalla muuttaa: "Keep your table and your counts, and later your mission plan, with it".

### 10. Mallivastauksen tarkistus kumoaa oman korjauksensa

- Paikka: `lessons/lesson-03.json:845`
- NYT: "Check: after the fixes, the claim would say the same about a change between the same seasons, with the numbers and a limit, for example “$30\\,\\%$ fewer green pixels, but the winter image has snow”."
- UUSI: "Check: after the fixes, the claim compares two images from the same season and gives a number and a limit, for example “From summer to summer the number of green pixels fell by $5\\,\\%$, but this is only one pair of images”."
- Miksi: Korjaus on verrata kahta kesäkuvaa, mutta esimerkkiväitteessä on yhä talvikuva ja alkuperäinen 30 %. Esimerkki näyttää siis juuri sen vertailun, jonka ratkaisu hylkää. (5 % on keksitty esimerkkiluku.)

### 11. Asuntokonseptin viimeistelylle ei ole aikaa eikä vaihetta

- Paikka: `lessons/lesson-02.json:456` (vertaa riveihin 450, 703, 733 ja 749)
- NYT: "Essential · Draw the graph, answer the two reading questions and write your claim. Time: $10\\,\\text{min}$."
- UUSI: "Essential · Draw the graph, answer the two reading questions, write your claim and add one sentence to your sketch that justifies a decision with your result. Time: $10\\,\\text{min}$."
- Miksi: Työosan tehtävä on "use the result in a habitat concept", ja kriteeri vaatii mittaustulokseen perustuvan päätöksen. Luonnos vain aloitetaan jäähtymisen aikana, jolloin tulosta ei vielä ole, eikä mikään myöhempi vaihe käske täydentää sitä. Opettaja voi haluta ottaa ajan muualta, sillä 10 min on jo tiukka.

### 12. Haaste määrää Kuun, ohje antaa valita Marsin

- Paikka: `lessons/lesson-02.json:747` (vertaa riveihin 702 ja 744)
- NYT: "Choose the Moon or Mars. Write the value of gravity, air pressure and temperature that your base must handle (table at the start of the page)."
- UUSI: "Use the Moon, or choose Mars if your teacher agrees (then plan for a Mars night of about $12\\,\\text{h}$). Write the value of gravity, air pressure and temperature that your base must handle (table at the start of the page)."
- Miksi: Tehtävänanto on "one lunar night, about 14 days of darkness, at the equator of the Moon". Marsin valitseva ei tiedä, mitä yötä suunnitella. Marsin vuorokausi on 24,7 h, joten yö on noin 12 h.

### 13. Myös taulukon "vahva" D1-kysymys rikkoo oman määritelmänsä

- Paikka: `lessons/lesson-06.json:178`
- NYT: "How many of $10$ injected faults in a given data set does a fixed threshold find?"
- UUSI: "How many of $10$ injected faults in a given data set does a fixed threshold find, for each of three thresholds?"
- Miksi: Rivi 156 määrittelee, että kysymys nimeää yhden muutettavan ja yhden mitattavan asian; tässä ei muuteta mitään. Tehtävän 5 mallivastaus (rivi 817) käyttää jo täydellistä muotoa.

### 14. Malliehdotus "A proposal that fits" ei läpäise sivun omia tarkistuksia

- Paikka: `lessons/lesson-06.json:325` ja `:329`; vaatimukset riveillä 511, 561–562, 652 ja 656
- NYT (325): "It passes if the three repeats of one material differ by less than $1\\,\\text{K}$."
- UUSI (325): "It passes if the three repeats of one material differ by less than $1\\,\\text{K}$. Safety: the water is warm, never above $50\\,{}^\\circ\\text{C}$, and the cups stand on a tray."
- NYT (329): "One person prepares the cups, one keeps the time and one records the readings."
- UUSI (329): "In lesson 7 one person cuts the layers, one wraps the cups and one checks the thickness and takes photos. In lesson 8 one person prepares the cups, one keeps the time and one records the readings."
- Miksi: Kriteerit vaativat turvallisuuden suunnitelmaan ja tehtävän jokaiselle sekä oppitunnille 7 että 8. Mallissa ei ole kumpaakaan, joten mallin mukaan kirjoittanut ryhmä saa arvioinnissa hylkäyksen.

### 15. Ehdotuksen osan 7 ohje ei pyydä turvallisuutta

- Paikka: `lessons/lesson-06.json:556`
- NYT: "The three kinds of variable, settings, repeats, what you record and in which unit, the time and what counts as a pass."
- UUSI: "The three kinds of variable, settings, repeats, what you record and in which unit, the time, what counts as a pass and how the test stays safe."
- Miksi: Opiskelija kopioi tämän taulukon vihkoonsa. Turvallisuus vaaditaan vain toisen lohkon johdannossa (rivi 511) ja arviointitaulukossa (rivi 652).

### 16. Turvasääntö "table or the floor" kieltää projektin B1

- Paikka: `lessons/lesson-06.json:508`
- NYT: "Keep every test on the table or the floor. Nothing is thrown or dropped from a height."
- UUSI: "Keep every test on the table or the floor. Only project B1 uses stairs or a hill path, with a teacher or an adult, and you walk, never run. Nothing is thrown or dropped from a height."
- Miksi: Saman sivun B1 (rivi 456) lukee anturia kahdella korkeudella, ja B1-projektisivu (`jakso.json:2240`, `:2252`) käyttää portaikkoa tai mäkeä. B1-ryhmä ei voi noudattaa molempia.

### 17. Rakennelma B: "add one line" ei riitä lukeman tulostamiseen

- Paikka: `lessons/lesson-05.json:363` (ohjelma rivillä 370; myös vianetsintä rivi 519)
- NYT: "If the LED does not follow the light, add one line that prints the reading, find the reading in light and in the dark and set the threshold between them."
- UUSI: "If the LED does not follow the light, print the reading: add $\\texttt{Serial.begin(9600);}$ inside $\\texttt{setup()}$ and $\\texttt{Serial.println(light);}$ after the line that reads A0, upload again and open the serial monitor (the window of the software that shows what the board prints). Find the reading in light and in the dark and set the threshold between them."
- Miksi: B:n ohjelman `setup()` ei avaa sarjayhteyttä, joten pelkkä tulostusrivi ei näytä mitään. Komennot näkyvät vain rakennelman A ohjelmassa, jota B-ryhmä ei tee.

### 18. Rakennelma B: kahden vastuksen arvoja ei anneta ohjeessa

- Paikka: `lessons/lesson-05.json:360-361` (myös tarvikkeet rivi 217)
- NYT: "the light sensor from $5\\,\\text{V}$ to A0 and the fixed resistor from A0 to GND." … "pin 9 through the resistor to the long leg of the LED, and the short leg to GND."
- UUSI: "the light sensor from $5\\,\\text{V}$ to A0 and the fixed resistor (for example $10\\,\\text{k}\\Omega$) from A0 to GND." … "pin 9 through the small resistor (for example $330\\,\\Omega$) to the long leg of the LED, and the short leg to GND."
- Miksi: Ryhmällä on kaksi vastusta, ja arvot löytyvät vasta tehtävistä 1 ja 4. Jos ne vaihtuvat, jännite valossa on noin $5\cdot 330/2330=0{,}71$ V eli lukema noin 145 < 400: LED palaa aina, eikä vianetsintälista kerro syytä.

### 19. "second and third line" osoittaa ohjelman vääriin riveihin

- Paikka: `lessons/lesson-05.json:337`
- NYT: "If your board is not a $5\\,\\text{V}$ board, your teacher gives you the right numbers for the second and third line."
- UUSI: "If your board is not a $5\\,\\text{V}$ board, your teacher gives you the right numbers for the lines that start with $\\texttt{float v}$ and $\\texttt{float t}$."
- Miksi: Ohjelman toinen rivi on `Serial.begin(9600);` ja kolmas `}`. Tarkoitetut rivit ovat `loop()`-osan toinen ja kolmas; opiskelija muuttaa helposti luvun 9600.

### 20. Kumpi etsii vian: ohje on ristiriitainen

- Paikka: `lessons/lesson-05.json:613`, vrt. `:652`
- NYT: "Then you cause one fault on purpose, for example by moving one wire, and let your partner find it with the checklist."
- UUSI: "Then your partner causes one fault on purpose, with the power off, by pulling out one end of one wire, and you find it with the checklist."
- Miksi: Rivillä 613 opiskelija tekee vian ja pari etsii; rivillä 652 pari tekee vian ja opiskelija etsii.

### 21. Lohkokaaviota vaaditaan, mutta A ja B eivät koskaan pyydä piirtämään sitä

- Paikka: `lessons/lesson-05.json:592`; viittaukset riveillä 29, 886, 931 ja 939
- NYT: "Write two or three sentences. Start with what worked, then the evidence from your log, then what you would improve."
- UUSI: "Draw the block diagram of your system: input, process, output (as in Figure 1). Then write two or three sentences. Start with what worked, then the evidence from your log, then what you would improve."
- Miksi: Tavoite, Mission Log ("Keep your test log and the block diagram with it") ja seuraavan tunnin ohje ("Bring your block diagram") olettavat kaavion. Piirtämisohje on vain rakennelman C vaiheessa 4 (rivi 481).

### 22. "steps 3 to 5" sekoittuu haasteen omiin vaiheisiin

- Paikka: `lessons/lesson-04.json:543`
- NYT: "Do the challenge as the result of steps 3 to 5; finish it before the next lesson if you need more time ($10\\,\\text{min}$)."
- UUSI: "The challenge puts together what you did in Today's work: your team, your research question and your roles. Finish it before the next lesson if you need more time ($10\\,\\text{min}$)."
- Miksi: Lause tarkoittaa Today's work -listan kohtia 3–5 (rivit 257–259), mutta heti sen alla on numeroitu lista "Steps" 1–5 (rivit 585–589). Opiskelija voi jättää haasteen vaiheet 1–2 (kysymys ja menetelmä) tekemättä.

### 23. L7 käskee ottaa "seuraavan" lukuroolin, mutta L4 ei anna ensimmäistä

- Paikka: `lessons/lesson-07.json:312`; L4:n kohta `lessons/lesson-04.json:525`
- NYT (L7): "Use your role from the list of your group. Take the next role, so that nobody has the same role twice in a row."
- UUSI (L7): "Take a reading role from the list on the Book Club page. If you had a role in Lesson 4, take the next one, so that nobody has the same role twice in a row."
- UUSI (L4, lisäys rivin 525 alkuun): "Each of you takes one reading role from the Book Club page. "
- Miksi: Lukuroolit ovat vain Book Club -sivulla (`jakso.json`, `roles`). L4 puhuu vain toimitusryhmän rooleista, joten "your role" näyttää viittaavan väärään rooliin.

### 24. Haasteen "run it five times" ei sovi rakennelmaan C, ja testiä ei voi valita

- Paikka: `lessons/lesson-05.json:613` ja `:651`
- NYT (613): "You choose the test from the table, run it five times and record every try."
- UUSI (613): "Find the test of your build in the table. For builds A and B, run it five times and record every try. For build C, one partner does it once and you compare every row."
- NYT (651): "Run the test five times and write what you got each time."
- UUSI (651): "Builds A and B: run the test five times (for B, one cover and one uncover is one run) and write what you got each time. Build C: compare your partner's decisions with yours, row by row."
- Miksi: Taulukossa on yksi testi kutakin rakennelmaa kohti. C:n testi (pari täyttää saman taulukon) ei muutu toistamalla, ja B:n "five times each" viidesti ajettuna olisi 25 peittoa.

### 25. L8: päivityksen pituus on kolmessa kohdassa eri, eikä malli mahdu siihen

- Paikka: `lessons/lesson-08.json:435` ja `lessons/lesson-08.json:576`
- NYT: "Three to five sentences, one picture and one question" (rivi 576); rivillä 435 "Write four to six sentences and add one picture of your prototype."
- UUSI: rivi 576: "Six to eight short sentences, one picture and one question"; rivi 435: "Write six to eight short sentences and add one picture of your prototype."
- Miksi: Työohje sanoo 4–6 ja arviointitaulukko 3–5 virkettä samasta tuotoksesta. Rivin 435 oma virkerunko on kuusi virkettä ja lisäkysymys "What did you notice about our test?" tekee niistä seitsemän, joten ohjeen täyttävä päivitys ylittää molemmat rajat.

### 26. L8: harjoituksen 6 mallipäivityksestä puuttuu pakollinen rivi

- Paikka: `lessons/lesson-08.json:792` (tehtävänanto rivi 765)
- NYT: "One reading was low, and we think the lamp moved. How do you keep your light the same each time?”"
- UUSI: "One reading was low, and we think the lamp moved. What we cannot conclude: that the cell gives $1.9\\,\\text{V}$ in sunlight, because we tested it only under one lamp. How do you keep your light the same each time?”" ja riville 765 "three to five sentences" → "six to eight short sentences"
- Miksi: Rivi 426 sanoo, että "What we cannot conclude" on jokaisessa kurssin raportissa, ja rivin 435 päivitysrungossa se on mukana. Mallivastaus jättää sen pois, joten opiskelija saa kaksi eri mallia samasta tekstistä.

### 27. L8: viisi toistoa ei mahdu 25 minuuttiin jäähtymiskokeessa

- Paikka: `lessons/lesson-08.json:281` ja `lessons/lesson-08.json:376`
- NYT: "Essential · Run the test at least five times and fill the test record ($25\\,\\text{min}$)."
- UUSI: riville 376 lisäys alkuun: "If one try takes longer than about $4\\,\\text{min}$ (for example a cooling test), test several identical cups side by side at the same time, or do as many tries as you can and write how many you did."
- Miksi: 25 min / 5 = 5 min yritystä kohti valmisteluineen. Projektin A1 prototyyppi (L7:n taulukko) on lämpimän veden jäähtyminen "after a set time", ja kurssin kuppikokeissa aika on 10 tai 20 min, eli viisi peräkkäistä yritystä veisi 50–100 min. L9 (rivi 314) sallii 3–4 lukemaa, mutta L8 ei kerro sitä.

### 28. L9: harjoituksen 5 malliteksti ei täytä oppitunnin omia vaatimuksia

- Paikka: `lessons/lesson-09.json:827`
- NYT: "One possible source of error is that the thermometer was read by eye. Further testing is needed because only two materials were tested.”"
- UUSI: "One possible source of error is that the thermometer was read by eye, which spreads the readings by about half a step. What we cannot conclude: that wool is the best material, because only two materials were tested in one set-up. Further testing is needed with other materials.”" (tehtävänanto rivi 809: "five or six sentences" → "six or seven sentences")
- Miksi: Vaihe 5 (rivit 579–580) ja kriteerit (rivit 633 ja 637) vaativat virheen suunnan ja virkkeen "What we cannot conclude" perusteluineen. Mallista puuttuvat molemmat, vaikka tehtävä pyytää "better paragraph".

### 29. L9: vaiheen 5 virkemäärä ei riitä luetelluille osille

- Paikka: `lessons/lesson-09.json:582`
- NYT: "Write five or six sentences, one for each part."
- UUSI: "Write six to eight sentences; every part needs at least one."
- Miksi: Osia on viisi, mutta viides osa sisältää kaksi virkettä (raja ja jatkotestaus). Sivun oma esimerkkikappale (rivi 445) on seitsemän virkettä, joten esimerkki rikkoo annetun rajan.

### 30. L10: 100 g massan ripustusohjeet ovat ristiriidassa

- Paikka: `lessons/lesson-10.json:717` ja `lessons/lesson-10.json:704`
- NYT: "Hang the $100\\,\\text{g}$ mass low over a table, and keep feet and faces clear of it."
- UUSI: "Hang the $100\\,\\text{g}$ mass low, only a few centimetres above the table or the floor, and keep feet and faces clear of it."
- Miksi: Rivi 704 käskee teipata neliökehyksen pöydän reunaan, jolloin massa roikkuu lattian eikä pöydän yllä. Turvaohjetta ei voi noudattaa sillä kiinnitystavalla.

### 31. L10: sekaryhmäosuudessa muilla kuin puhujilla ei ole tehtävää

- Paikka: `lessons/lesson-10.json:382` (sama rakenne rivillä 337 ja `lessons/lesson-13.json:438`)
- NYT: "In the mixed group the speakers have $8\\,\\text{min}$: each gives one answer and the group compares them."
- UUSI: "In the mixed group the speakers have $8\\,\\text{min}$: each gives one answer and the group compares them. If you are not a speaker, stay in your reading group and answer the project question and question 6 in your Mission Log."
- Miksi: Lukuryhmästä lähtee yksi puhuja (jakso.json:5081 "each reading group sends one speaker"), ryhmässä on enintään viisi. Jopa neljä viidestä jää 8 minuutiksi ilman ohjetta. Opettaja voi valita toisen järjestelyn, mutta ohje puuttuu.

### 32. L10: harjoituksen 6 kysymykseen 4 ei voi vastata tehtävän tiedoilla

- Paikka: `lessons/lesson-10.json:951` ja `lessons/lesson-10.json:967`
- NYT: "The team had used the batteries in an earlier test and did not measure them before this one. Write the five answers."
- UUSI: "The team had used the batteries in an earlier test and did not measure them before this one. It kept the three hours of data and wrote down when the logger stopped. Write the five answers."
- Miksi: Mallivastaus 4 nojaa tietoon "a note of the time when it stopped", jota tehtävä ei anna eikä mainitse, mitä ryhmä teki.

### 33. Päätössääntö ei kata tapausta, jossa muutos on vaihteluvälien välissä

- Paikka: `lessons/lesson-12.json:186`
- NYT: "If the change in the mean is larger than both ranges, as in panel A, the change probably helped. If it is smaller than either range, as in panel B, the readings of the two versions usually overlap and you cannot say."
- UUSI: "If the change in the mean is larger than both ranges, as in panel A, and in the direction you want, the change probably helped. If it is smaller than one or both of the ranges, you cannot say: in panel B it is smaller than both, and the readings of the two versions overlap."
- Miksi: "smaller than either range" voi tarkoittaa "pienempi kuin kumpikin" tai "pienempi kuin jompikumpi". Esimerkiksi muutos 0,5 s ja vaihteluvälit 0,4 s ja 0,7 s jää ensimmäisellä lukutavalla ilman ohjetta. Lisäksi suuri muutos väärään suuntaan täyttää nykyisen ehdon "helped".

### 34. Taulukko käskee käyttää oppitunnin 8 lukuja, vaikka versio 1 olisi testattu uudelleen

- Paikka: `lessons/lesson-12.json:397` (vrt. `lessons/lesson-12.json:369` ja kuvateksti `:436`)
- NYT: "From your Lesson 8 record"
- UUSI: "From your Lesson 8 record, or from today's repeat of version 1 if you did one in Step 3"
- Miksi: Step 3 käskee testata version 1 uudelleen, jos huone, paristo tai vesi on eri, jotta olosuhteet ovat samat. Taulukko ja sen kuvateksti ("Fill the first column of numbers from Lesson 8 before you test") ohjaavat silti vanhoihin lukuihin, jolloin uusintatesti jää käyttämättä. Kuvatekstiin sama lisäys: "from Lesson 8, or from today's repeat,".

### 35. "Write the Results part first" ei onnistu, kun jokainen kirjoittaa vain yhden osan

- Paikka: `lessons/lesson-13.json:528`
- NYT: "Write the Results part first if you can: the other parts follow from it."
- UUSI: "Before anyone starts, agree in the team on the numbers of the Results: the other parts use the same numbers."
- Miksi: Step 1 jakaa osat A–E eri opiskelijoille ja kaikki kirjoittavat samat 28 min. Discussionin tai Methodsin kirjoittaja ei voi kirjoittaa Results-osaa ensin.

### 36. 30 sekunnin vastaus pitää lukea ääneen, mutta ei saa lukea sanasta sanaan

- Paikka: `lessons/lesson-16.json:525` (vrt. `:499` ja `:537`)
- NYT: "About $30\\,\\text{s}$ when read aloud, with no reading word for word"
- UUSI: "About $30\\,\\text{s}$ when read aloud"
- Miksi: Kriteeri on ristiriidassa itsensä ja ohjeiden kanssa: haaste sanoo "Read it to another team" ja vaihe 2 "Read it aloud with a timer". Opiskelija ei voi täyttää molempia.

### 37. Kahdeksan kohdan "The big question" ilman aikaa ja paikkaa

- Paikka: `lessons/lesson-16.json:779`
- NYT: "Use your Mission Log, your before-and-after table, your article and your story. Choose one example from your own work for each point."
- UUSI: "Do this at home with your final Mission Log entry; it is not part of the $75\\,\\text{min}$. Use your Mission Log, your before-and-after table, your article and your story. Choose one example from your own work for each point and write it in your notebook."
- Miksi: Lopetuksen 10 min on jo kokonaan jaettu (`:759`: 5 + 2 + 3 min), ja kahdeksan esimerkin tehtävä on keskellä sitä ilman aikaa. Myöskään ei sanota, kirjoitetaanko vastaukset. Kotitehtäväksi siirtäminen on ehdotus, jonka opettaja päättää.

### 38. Tehtävä lainaa "esimerkkiartikkelia" tekstillä, jota artikkelissa ei ole

- Paikka: `lessons/lesson-15.json:606` (vrt. `lessons/lesson-13.json:304` ja `:308`)
- NYT: "The example article says: “The bare cup cooled from"
- UUSI: "A draft of the example article, changed for this exercise, says: “The bare cup cooled from"
- Miksi: Oppitunnin 13 artikkelissa lukee jo "about $42\\,\\%$ less", ei "about $50\\,\\%$ less". Faktantarkistusta harjoitteleva opiskelija, joka avaa lähteen, huomaa lainauksen vääräksi eikä tiedä, kumpaa tekstiä tarkistaa.

### 39. B1:n alt-teksti kuvaa taulukon ja viivat, joita kuvassa ei ole

- Paikka: `jakso.json:2280`
- NYT: "Below the hill a small table with two rows shows a reading at each height and a dotted line leads out from each sensor toward it."
- UUSI: "A short dashed horizontal line leads out from each sensor to the right. Below the hill is an empty box divided into two cells, one for each reading."
- Miksi: Kuvassa on yksi rivi ja kaksi tyhjää ruutua, ja viivat kulkevat vaakasuoraan eivätkä taulukkoon päin. Ruudunlukijan käyttäjä saa väärän kuvan.

### 40. A2:n kuvasta puuttuu johto ohjaimesta puhaltimeen

- Paikka: `kuvat/a2-greenhouse-build.svg:17`, alt `jakso.json:1675`
- NYT: "Dotted wires from the sensors and the fan run to a controller box on the right with a pink LED."
- UUSI: lisää kuvaan pisteviiva ohjaimesta puhaltimeen, esim. `M422 198V282H130V236` samalla tyylillä; alt voi silloin jäädä ennalleen
- Miksi: Kuvan molemmat ohjaimeen menevät viivat lähtevät antureista (pisteet 320,140 ja 196,146); puhaltimesta (130,214) ei lähde mitään. Juuri ohjaimen ja lähdön välinen yhteys on projektin ydin, ja alt sekä kuvateksti ("The controller switches the fan") sanovat sen olevan olemassa.

### 41. "Driver" jää selittämättä, eikä puhaltimen kytkentää kerrota missään

- Paikka: `jakso.json:1634` (opettajan taulukossa sama sana rivillä 1151)
- NYT: "For the rule: a small fan and a driver for it, or an LED as a stand-in that tests only the logic of your program (an LED cannot change the temperature)."
- UUSI: "For the rule: a small fan and a driver for it (a small circuit, for example a transistor or motor-driver module, that lets the board switch the fan on and off; never connect a fan straight to a board pin, because it takes more current than the pin can give), or an LED as a stand-in that tests only the logic of your program (an LED cannot change the temperature). Ask your teacher to check the wiring before you connect power."
- Miksi: Sanaa ei selitetä sivulla eikä millään oppitunnilla (haku koko kurssista), ja oppitunti 5 opettaa vain LEDin kytkemisen nastaan vastuksen kautta. Opiskelija kytkee puhaltimen todennäköisesti samoin; sivun oma esimerkki on 0,10 A, mikä on liikaa tavalliselle ohjainkortin nastalle.

### 42. Rocket Lab: "together" ja "ei kerrota, yhteensä vai kumpikin" ovat ristiriidassa

- Paikka: `jakso.json:939`
- NYT: "Each engine has two small motors that together generate $37\\,\\text{kW}$ (the source does not say whether this is per motor or for both)."
- UUSI: "Each engine has two small motors, and the source gives their power as $37\\,\\text{kW}$ (it does not say whether this is for each motor or for both together)."
- Miksi: "Together" sanoo tehon olevan yhteensä 37 kW, mutta sulut sanovat, ettei sitä tiedetä, ja kysymys (a) (rivi 940) olettaa 37 kW kummallekin. Tulos on kaksinkertainen luennan mukaan: 13,3 MJ = 3,7 kWh ja 18,5 kg tai 6,7 MJ = 1,85 kWh ja 9,3 kg.

### 43. Astroscale: kuvateksti sanoo 15 m "confirmed", sivun oma taulukko sanoo ettei sitä ole tarkistettu

- Paikka: `jakso.json:1008`
- NYT: "The two confirmed distances of the ADRAS-J approach (schematic): about $50\\,\\text{m}$ on 23 May 2024 and later $15\\,\\text{m}$."
- UUSI: "Two distances reported for the ADRAS-J approach (schematic): about $50\\,\\text{m}$ on 23 May 2024 (JAXA) and later $15\\,\\text{m}$ (Wikipedia, not checked independently here)."
- Miksi: Taulukko "Who says it?" ja tapauksen lähderivi sanovat, että 15 m on vain Wikipediasta, jonka sivulla on eturistiriitahuomautus. Koko taulukon tarkoitus on opettaa tätä eroa, ja kuvateksti kumoaa sen.

### 44. D3: satunnaisen jaon tekeminen nopalla puuttuu

- Paikka: `jakso.json:4652`
- NYT: "make a random allocation (whole units that add up to the supply), score it by the one measure you chose first and keep the best of your tries"
- UUSI: "make a random allocation: give out the supply one unit at a time, and for each unit roll a die to choose the user (with four users, 1 to 4 is the user and on 5 or 6 you roll again); score it by the one measure you chose first and keep the best of your tries"
- Miksi: Tarvikkeissa on "Dice or a random number for the search method", mutta missään ei sanota, miten nopasta saadaan jako, jonka summa on tarjonta. Paperiversion tekijä jää tähän jumiin (C2:ssa vastaava nopan sääntö on kirjoitettu auki).

### 45. C1: 6,0 cm on yläraja, mutta sen alla luvataan varma törmäys

- Paikka: `jakso.json:3222`
- NYT: "A threshold below $6.0\,\text{cm}$ would then give a crash even if the sensor were perfect. This is an upper estimate, because it assumes full speed until the rover stops."
- UUSI: "With a threshold below $6.0\,\text{cm}$ the rover could then crash even if the sensor were perfect. This is an upper estimate, because it assumes full speed until the rover stops: a rover that slows down evenly covers less."
- Miksi: Lauseet ovat ristiriidassa. Tasaisella jarrutuksella samat luvut antavat 0,20·0,10 + ½·0,20·0,20 = 0,040 m, joten esimerkin 5 cm:n kynnys ei aiheuttaisi törmäystä. Opiskelija käyttää lukua ennusteessaan.

### 46. C2: "sama estesääntö kaikille reiteille" jumittaa kiinteät reitit

- Paikka: `jakso.json:3468`
- NYT: "Write what the robot does when the next cell is an obstacle, and use the same rule for every route. For the random route, roll a die:"
- UUSI: "Write what the robot does when the next cell is an obstacle. For the fixed routes (row by row and spiral) use one rule, for example: go round the obstacle through free neighbouring cells, count every step and then continue the route. For the random route, roll a die:"
- Miksi: Ainoa annettu sääntö on satunnaisreitin "a step with no move". Jos sitä käytetään ohjeen mukaan kaikille, riveittäin kulkeva reitti jää esteen eteen askelrajaan asti.

### 47. C2-kuva: reitti kulkee esteruudun läpi ja spiraali jättää kaksi ruutua käymättä

- Paikka: `kuvat/c2-grid-routes.svg` (polut `M45 75…` ja `M285 75…`), kuvateksti `jakso.json:3479`
- NYT: "M45 75H195V105H45V135H105Q135 105 165 135H195V165H45V195H195V225H45" ja "M285 75H435V225H285V105H405V195H315V135H345"
- UUSI: vasen "M45 75H195V105H45V135H105V105H165V135H195V165H45V195H195V225H45"; oikea "M285 75H435V225H285V105H405V195H315V135H345V165H375"
- Miksi: Vasen viiva kaartuu esteruudun (x 120–150, y 120–150) yläosan yli, vaikka askel vie vain vapaaseen naapuriruutuun. Oikea spiraali päättyy ruutuun (345, 135), ja ruudut (345, 165) ja (375, 165) jäävät käymättä, vaikka kuvateksti sanoo vain "Two routes on the same map". Kuvasta askelia laskeva opiskelija saa väärän vertailun. Alt-teksti pysyy oikeana.

### 48. B3: kuorma M määritellään kahdella tavalla

- Paikka: `jakso.json:2817` ja `jakso.json:2925`
- NYT: "the mass $M$ it carries before it gives way in $\text{kg}$" ja "Stop when the frame has given way by your rule. Write down the load $M$ in $\text{kg}$, with the plate, and where it failed"
- UUSI (rivi 2925): "Stop when the frame has given way by your rule. Write down $M$, the last load in $\text{kg}$ that the frame carried before it gave way, with the plate, and where it failed"
- Miksi: Kehys pettää vasta lisäyksen jälkeen, joten opiskelija ei tiedä, kirjaako hän pettämishetken kuorman vai edellisen. Ero on yksi kuormitusaskel, esimerkiksi 0,2 kg / 2,0 kg = 10 %, ja ryhmät vertailevat lukuja keskenään.

### 49. B2: sama jakso molemmille, mutta lumi ja hurrikaanikausi osuvat eri aikaan

- Paikka: `jakso.json:2597` (vrt. 2555)
- NYT: "Choose a period, for example one month, and the same period for both places."
- UUSI: "Choose a period, for example one month, and the same period for both places. In a winter month there is snow in Finland, and the sea temperature near Florida can be measured in any month; a hurricane month (June to November) is mostly without snow in Finland."
- Miksi: Taustateksti sanoo hurrikaanikauden (June–November) vaikuttavan Floridan ajan valintaan, mutta jakson on oltava sama kuin Suomessa. Kesä- tai syyskuun valitseva saa Suomesta pelkkää nollaa.

### 50. Book Club: A, B, C, D tarkoittavat yhtäkkiä missioita eivätkä kirjoja

- Paikka: `jakso.json:5011`
- NYT: "(A: customers and needs; B: seeing a place from far away; C: people in danger; D: a decision made from data.)"
- UUSI: "(Mission A: customers and needs; Mission B: seeing a place from far away; Mission C: people in danger; Mission D: a decision made from data.)"
- Miksi: Samalla sivulla A, B ja C ovat kirjat, ja juuri edellisissä korteissa "A: … B: … C: …" tarkoittaa kirjan osia. The Martianin lukija tulkitsee kohdan C kirjansa vihjeeksi.

### 51. Book Club: virstanpylväs IV ei kerro, mitä luetaan

- Paikka: `jakso.json:4999`
- NYT: "A: Verne's predictions compared with later technology. B: lessons learned for future missions. C: the book's technology compared with real proposals."
- UUSI: "Read the last section of your book, or, if you have finished it, the pages your teacher names again. Then think about: A: Verne's predictions compared with later technology. B: lessons learned for future missions. C: the book's technology compared with real proposals."
- Miksi: Sivu lupaa, että lukuosat "are described by what happens in the story", mutta nämä ovat keskustelun aiheita. Lesson 13 (rivi 395) pyytää lukemaan "the last section of your book". Vernen kirjassa laukaisu ja sen seuraukset (virstanpylväs III) ovat jo kirjan loppu, joten A-lukijalle ei jää osaa.

### 52. Book Club: mitä muut tekevät, kun puhuja on sekaryhmässä

- Paikka: `jakso.json:5081` (sama aukko `lessons/lesson-10.json:382`, `lessons/lesson-13.json:438`)
- NYT: "each reading group sends one speaker to a mixed group with readers of the other two books; the mixed group has about 8 minutes."
- UUSI: "each reading group sends one speaker to a mixed group with readers of the other two books; the mixed group has about 8 minutes. The others listen to a mixed group and write down one difference between the books."
- Miksi: Lukuryhmässä on enintään viisi opiskelijaa, joten jopa neljä viidestä jää 8 minuutiksi ilman ohjetta. Ehdotettu tehtävä on opettajan päätettävä.


## Pienet (41)

### 53. Sana radiation kahdessa merkityksessä ilman erottelua

- Paikka: `lessons/lesson-02.json:66` (vertaa riviin 64)
- NYT: "Heat moves from hot to cold by conduction, convection or radiation."
- UUSI: "Heat moves from hot to cold by conduction, convection or thermal radiation (light and infrared, not the fast particles that harm cells)."
- Miksi: Kaksi riviä ylempänä "Radiation can harm cells". Sanastossa (rivit 80–126) ei ole kumpaakaan säteilyä, joten vieraskielinen lukija voi pitää niitä samana ilmiönä. Myös kuvan 4 otsikko `kuvat/heat-transfer.svg` on pelkkä "radiation", vaikka alt-teksti sanoo "Thermal radiation".

### 54. Selittämätön termi low-emissivity

- Paikka: `lessons/lesson-02.json:785`
- NYT: "it can reduce this with a shiny, low-emissivity or multilayer outer skin that reflects infrared."
- UUSI: "it can reduce this with a shiny outer skin, or several shiny layers, that sends out little infrared itself."
- Miksi: Emissiivisyyttä ei selitetä oppitunnilla. Heijastaminen ei myöskään ole syy: ulospäin säteilevän pinnan häviötä pienentää se, että pinta itse säteilee vähän.

### 55. "About the material alone" on ristiriidassa reilun kokeen ohjeen kanssa

- Paikka: `lessons/lesson-02.json:978` (vertaa riveihin 479 ja 674)
- NYT: "Check: after the fixes the claim would be about the material alone, and Mia can say which cup was warmer after $20\\,\\text{min}$ in a number and a unit."
- UUSI: "Check: after the fixes the claim would be about the wrapping alone (material and thickness together), and Mia can say how much warmer one cup was after $20\\,\\text{min}$, with a number and a unit."
- Miksi: Rivi 479 opettaa, että koe vertaa materiaalia ja paksuutta yhdessä, koska folio on huopaa ohuempi. Lisäksi "which cup was warmer … in a number and a unit" ei ole mielekäs: luku kertoo eron, ei kuppia.

### 56. Kierrosten määrä 1.73 syntyy välipyöristyksestä

- Paikka: `lessons/lesson-03.json:747`
- NYT: "Number of orbits: $\\dfrac{24\\,\\text{h}}{13.9\\,\\text{h}}=1.73$. Answer: $T=13.9\\,\\text{h}$, $1.73$ orbits a day, so fewer than two, three significant figures."
- UUSI: "Number of orbits: $\\dfrac{24\\,\\text{h}}{13.92\\,\\text{h}}=1.72$. Answer: $T=13.9\\,\\text{h}$, $1.72$ orbits a day, so fewer than two, three significant figures."
- Miksi: Pyöristämätön T = 50 105 s = 13,918 h, ja 24/13,918 = 1,724. Laskimella tarkoilla arvoilla laskeva saa 1,72 ja luulee vastaustaan vääräksi.

### 57. Uusi termi centripetal acceleration vasta ratkaisussa

- Paikka: `lessons/lesson-03.json:653` (vertaa riviin 156)
- NYT: "Principle: gravity gives the centripetal acceleration of the orbit, which leads to"
- UUSI: "Principle: gravity gives the satellite its acceleration towards the centre, which leads to"
- Miksi: Teoria käyttää ilmausta "acceleration towards the centre" ja tunnusta a_n. Sanaa "centripetal" ei ole selitetty oppitunnilla eikä sen sanastossa.

### 58. Alt-tekstin "black sky" ei vastaa kuvaa

- Paikka: `assets/sims/transatlantic/space-timeline/sim.js`, img.alt-rivi (tiedosto apollo-11.svg); sama aria-label tiedostossa `img/apollo-11.svg`
- NYT: "A drawing of a lander standing on the grey Moon, with Earth in the black sky."
- UUSI: "A drawing of a lander standing on the Moon, with stars and Earth in the sky."
- Miksi: SVG:ssä ei ole taustaa: tähdet ovat tummansinisiä pisteitä paneelin vaalealla pohjalla (sim.css `--surface,#fff`). Maanpinta on beige (#d9d2c0), ei harmaa. Pääteltiin lähdekoodista, ei renderöity.

### 59. Artemis II puuttuu nykyajan aikakaudesta

- Paikka: `lessons/lesson-01.json:215` (taulukon rivit 179, 195 ja 203)
- NYT: "Values from NASA mission pages (see Sources). Apollo 13 was one of the seven Apollo missions and did not land; Lesson 10 is about it."
- UUSI: "Values from NASA mission pages (see Sources). Apollo 13 was one of the seven Apollo missions and did not land; Lesson 10 is about it. The timeline stops in 2022: in April 2026 Artemis II carried four people around the Moon, without landing."
- Miksi: Artemis II lensi 1.–10.4.2026 (uutislähteet, mm. PBS ja Space.com). Sivun lähteet on avattu 10.12.2026, mutta aikakaudessa "The Moon and Mars again" matkaajina ovat vain helikopteri ja miehittämätön alus. Mikään nykyinen lause ei ole väärä, mutta opiskelija voi päätellä, ettei ihmisiä ole lentänyt Kuun luo vuoden 1972 jälkeen. Lisättävä lähde kannattaa tarkistaa NASAn sivulta.

### 60. Aikavyöhykkeet: "toinen maa = eri aika" ei pidä paikkaansa

- Paikka: `lessons/lesson-04.json:187` (myös sanasto, rivi 104)
- NYT: "If your partner school is in another country, you are in different time zones."
- UUSI: "If your partner school is in another country, you may be in different time zones."
- NYT (104): "A partner school in another country is in a different time zone."
- UUSI (104): "New York is in a different time zone from Helsinki."
- Miksi: Esimerkiksi Viro, Latvia, Liettua ja Kreikka ovat samassa ajassa kuin Suomi.

### 61. Vertailukelpoisen testin esimerkki kuvaa yhtä ja samaa kuppia

- Paikka: `lessons/lesson-04.json:89`
- NYT: "We both measure the same cup with the same thermometer."
- UUSI: "Both schools use the same kind of cup and read the temperature every $5\\,\\text{min}$."
- Miksi: Käsite tarkoittaa samaa menetelmää kahdessa paikassa (rivi 61). Kaksi koulua ei voi mitata samaa kuppia, joten esimerkki opettaa käsitteen väärin.

### 62. Selkeän englannin tehtävässä on itsessään idiomi

- Paikka: `lessons/lesson-04.json:668`
- NYT: "Principle: a polite disagreement keeps the partner's face."
- UUSI: "Principle: a polite disagreement shows respect for the partner."
- Miksi: "keeps the partner's face" on idiomi, eikä vakiomuotoinen englanniksi ("saves face"). Tunti opettaa välttämään idiomeja, ja lukiolainen tulkitsee lauseen sanatarkasti.

### 63. Rakennelma C:lle ei ole mitään tarkistusvastausta

- Paikka: `lessons/lesson-05.json:478-480`
- NYT: "Do the same with the threshold $300$. Compare the two counts."
- UUSI: lisää vaiheiden jälkeen avattava "Show the counts for build C": "With the threshold $400$ the light switches three times: on at $15{:}00$, off at $16{:}00$ and on at $19{:}00$. With $300$ it switches once, on at $20{:}00$. The cloud at $15{:}00$ causes the two extra switches."
- Miksi: Laskettu taulukosta: 3 ja 1 vaihtoa. Ilman laitteita tekevä opiskelija ei voi mistään nähdä, onko laskenta oikein.

### 64. Tehtävä 5: "too few points" on liioiteltu

- Paikka: `lessons/lesson-05.json:836`
- NYT: "the $30\\,\\text{s}$ interval gives $41$ readings, which is enough to see a curve, and a longer interval would give too few points."
- UUSI: "the $30\\,\\text{s}$ interval gives $41$ readings and the $2\\,\\text{min}$ interval only $11$, so the $30\\,\\text{s}$ interval shows the shape of the curve better, and it still fits in the memory."
- Miksi: 2 min:n väli antaa 11 pistettä. Lesson 2 piirtää saman jäähtymiskäyrän 5 min:n välein eli viidestä pisteestä, joten perustelu on ristiriidassa sen kanssa.

### 65. "breadboard" ja "serial monitor" puuttuvat selityksistä

- Paikka: `lessons/lesson-05.json:216-217`, `:324` ja `:514`
- NYT (324): "Open the serial monitor. One temperature in ${}^\\circ\\text{C}$ appears every $10\\,\\text{s}$."
- UUSI (324): "Open the serial monitor, the window of the software that shows what the board prints. One temperature in ${}^\\circ\\text{C}$ appears every $10\\,\\text{s}$."
- NYT (514): "Press every wire at A0 into its hole."
- UUSI (514): "Press every wire at A0 into its hole on the board and on the breadboard (the plastic plate with holes that joins the parts)." Tarvikkeisiin (216–217) lisäys "a breadboard".
- Miksi: Kumpaakaan sanaa ei selitetä, eikä kytkentäalustaa mainita missään kurssin tekstissä, vaikka B:n jännitteenjakoa ei saa koottua ilman sellaista tai vastaavaa liitosta.

### 66. "MAFY" on selittämättä

- Paikka: `lessons/lesson-07.json:954`
- NYT: "The standard value $g=9.81\\,\\text{m/s}^2$ is MAFY's."
- UUSI: "The standard value $g=9.81\\,\\text{m/s}^2$ is from the MAFY tables (the national table book for physics)."
- Miksi: Lyhenne esiintyy kurssilla ensimmäisen kerran tässä. Selitys tulee vasta oppitunnilla 14 (`lesson-14.json:569`), josta sanamuoto on otettu.

### 67. L8: kahden ryhmän esimerkissä koko ero selitetään huoneella

- Paikka: `lessons/lesson-08.json:495` (kysymys myös rivillä 483)
- NYT: "The ranking is the same, so the felt works in both; the size of the gap changed with the room."
- UUSI: "The ranking is the same, so the felt works in both. A warmer room makes the gap smaller, but these numbers do not show that the room is the only reason: check the thickness, the lid and the thermometer too."
- Miksi: Jos huone olisi ainoa ero ja jäähtyminen noudattaisi samaa eksponenttimallia, T7:n paljas kuppi olisi 25.0 + 20.0·(12.5/24.5) = 35.2 °C (taulukossa 36.5) ja ero 4.5 K (taulukossa 3.5). Huone selittää siis noin puolet eron pienenemisestä 5.5 → 3.5 K. Taulukko opettaa juuri syyn erottamista, mutta tekee itse liian varman päätelmän, eikä rivin 483 kysymykseen vastata missään.

### 68. L8: keskiarvo kuvataan "keskimmäiseksi"

- Paikka: `lessons/lesson-08.json:22` ja `lessons/lesson-08.json:162`
- NYT: "The mean is the middle of the dots and the range is how far they spread."
- UUSI: "The mean is the average of the dots and the range is how far they spread." (rivi 162: "The mean tells you the average, and the range tells you how far the readings spread.")
- Miksi: Pisteiden keskimmäinen on mediaani 21.5 °C, keskiarvo on 21.7 °C. Vieraalla kielellä lukeva sekoittaa helposti mean/median.

### 69. L8: merkitsevien numeroiden sääntö vaihtuu harjoitusten 5 ja 6 välillä

- Paikka: `lessons/lesson-08.json:755` ja `lessons/lesson-08.json:791`
- NYT: "Answer: both means are $8.30\\,\\text{s}$, so the test does not show that one design is faster."
- UUSI: "Answer: both means are $8.30\\,\\text{s}$ (one extra decimal is kept to compare the means; as a final result write $8.3\\,\\text{s}$), so the test does not show that one design is faster."
- Miksi: Lukemissa on kaksi merkitsevää numeroa. Harjoitus 5 antaa kolme ilman selitystä, harjoitus 6 pyöristää kahteen "as the readings have".

### 70. L10: harjoituksen 6 tarkistusrivi ei pidä paikkaansa

- Paikka: `lessons/lesson-10.json:969`
- NYT: "Check: each answer is one sentence, names a cause and not a person, and the last answer would stop the same chain."
- UUSI: "Check: each answer is short, no answer blames a person, and the last answer would stop the same chain."
- Miksi: Vastaus 2 on kaksi virkettä, ja vain vastaus 2 nimeää syyn.

### 71. L10: "radio faster" on selittämättä

- Paikka: `lessons/lesson-10.json:675`
- NYT: "Find a plan that keeps the cabin warmer and the radio faster. Which system do you cut to pay for it?"
- UUSI: "Find a plan that gives both the cabin heater and the radio more power than in your first plan. Which system gets less power to pay for it?"
- Miksi: Sivulla radiolla on vain teho (30–90 W), ei nopeutta, joten opiskelija ei tiedä, mitä muuttaa. Leikata voi vain järjestelmää, joka on yli minimin.

### 72. L10: ennustus pyytää lukua ennen kuin yhtään lähtötietoa on annettu

- Paikka: `lessons/lesson-10.json:440`
- NYT: "Before you open the table, write two sentences in your notebook: which system will you cut first, and which one will you never cut? Add one number, for example how many watts you think will be left after the minimums."
- UUSI: "Read the names of the systems in the table below, but do not calculate yet. Write two sentences in your notebook: which system will you cut first, and which one will you never cut? Add one number: how many of the eight systems do you think must stay on?"
- Miksi: Järjestelmät, akun energia ja minimit tulevat vasta tämän jälkeen (rivi 448 ja taulukko), joten wattimäärä olisi pelkkä arvaus. Taulukko ei myöskään ole avattava, joten "open the table" on harhaanjohtava.

### 73. L11: esimerkkiloggerin paristo puuttuu kustannuslaskelmasta

- Paikka: `lessons/lesson-11.json:446` ja `lessons/lesson-11.json:477`–`510`
- NYT: "Uses a small battery; electronics must be recycled at the end."
- UUSI: "Needs a USB power supply in the greenhouse; electronics must be recycled at the end."
- Miksi: Ohje (rivi 461) käskee listata "every part", mutta esimerkin viidessä osassa on USB-kaapeli eikä paristoa. Muutos pitää summan 21.00 EUR oikeana (12.00 + 3.50 + 2.00 + 2.50 + 1.00).

### 74. L11: sulkulause väittää kysymysten antavan vastaukset

- Paikka: `lessons/lesson-11.json:404`
- NYT: "Copy the table below (the eight questions above give the answers) into your notebook and fill in the seven rows in order."
- UUSI: "Copy the first two columns of the table below into your notebook and fill in the seven rows in order. The table “Eight questions” in the Learn part tells you how to answer each box."
- Miksi: Kysymykset ohjaavat vastaamista, eivät anna vastauksia. Rivi 454 käskee kopioida vain kaksi ensimmäistä saraketta, tämä rivi koko taulukon.

### 75. L10: kuvan 2 teksti "with reserve: 540 W" osuu minimipalkin alareunaan

- Paikka: `kuvat/l10-energy-budget.svg` (foreignObject x=0, y=150; palkki y=118–154)
- NYT: "$\\text{with reserve: }540\\,\\text{W}$" kohdassa y="150"
- UUSI: siirrä tekstiä alaspäin, esimerkiksi y="156"
- Miksi: Tekstilaatikko alkaa 4 yksikköä palkin alareunan yläpuolelta. KaTeXilla renderöitynä palkin reuna kulkee tekstin yläosan läpi.

### 76. Väärä vertailu: "ero" ei näytä yli kaksinkertaiselta, vaan suhde

- Paikka: `lessons/lesson-13.json:818`
- NYT: "The chart makes the difference look more than twice as big as it is, because the axis does not start at $0$."
- UUSI: "The chart makes the ratio of the bars look more than twice as large as the real ratio, because the axis does not start at $0$."
- Miksi: Pylväiden korkeusero on kummassakin tapauksessa sama 7,5 − 1,8 = 13,5 − 7,8 = 5,7 K. Yli kaksinkertaistuva luku on suhde: 4,17/1,73 = 2,4.

### 77. Story Plannerin laatikot eivät vastaa viittä vaatimusta yksi yhteen

- Paikka: `lessons/lesson-14.json:265`
- NYT: "The Story Planner in Step 1 has one box for each."
- UUSI: "The Story Planner in Step 1 has boxes for all of them: box 5, Consequences, also holds the social, economic or ethical side, and box 1, World, sets the place and the time."
- Miksi: Vaatimukset ovat teknologia, ongelma, juoni, seuraukset ja yhteiskunnallinen tai eettinen puoli. Laatikot ovat World, Technology, Problem, Plot ja Consequences, joten eettiselle puolelle ei ole omaa laatikkoa ja World puuttuu vaatimuksista.

### 78. Tarkistusohje viittaa taulukkoon, jota ei nimetä

- Paikka: `lessons/lesson-13.json:566`
- NYT: "Do the numbers in Results, Discussion and Conclusion match the table?"
- UUSI: "Do the numbers in Results, Discussion and Conclusion match your test record from Lesson 8?"
- Miksi: Sivulla on kahdeksan taulukkoa (muun muassa kirjoitusrunko ja esimerkkiartikkeli), eikä yksikään sisällä tiimin mittauksia. Oikea vertailukohta on testipöytäkirja.

### 79. Pyydetään kolme virkettä, mutta malli antaa kaksi

- Paikka: `lessons/lesson-12.json:565`
- NYT: "Mark one claim the data supports and one it does not. Write your feedback in three sentences: “We noticed … . Could you tell us … ?”"
- UUSI: "Mark one claim the data supports and one it does not. Write your feedback in three sentences: “The data supports … . The data does not support … . Could you tell us … ?”"
- Miksi: Kehyksessä on vain kaksi virkettä, eikä kumpikaan pyydä juuri merkittyjä kahta väitettä.

### 80. Sama luonnos on kahdella nimellä

- Paikka: `lessons/lesson-16.json:340`
- NYT: "Your pitch plan from Lesson 15 and your Innovation Canvas from Lesson 11."
- UUSI: "Your pitch draft from Lesson 15 and your Innovation Canvas from Lesson 11."
- Miksi: Oppitunti 15 käyttää nimeä "pitch draft" (`lessons/lesson-15.json:810`: "Bring your pitch draft"). Oppitunnilla 16 "pitch plan" on kuvan 2 aikataulu, joten opiskelija voi etsiä väärää paperia.

### 81. C2-kortin kuvassa reitti kulkee esteen läpi

- Paikka: `kuvat/proj-c2.svg:5` ja `:7`, alt `jakso.json:697`
- NYT: "M127 76V224H202V76H277V224H352V76" ja este `x="252" y="122" width="52" height="42"`
- UUSI: `M127 76V224H202V76H352V150` (nuolenkärki `M352 76l-9-8…` on siirrettävä kohtaan 352,150 ja käännettävä alaspäin) ja este samaan ruutuun kokonaisena: `x="240" y="113" width="75" height="74"`
- Miksi: Reitin kolmas pystyosa (x = 277, y 76–224) kulkee suoraan esteen (x 252–304, y 122–164) yli. Projektin C2 sääntö on käydä vain vapaissa ruuduissa ("every free cell"), joten kuva näyttää kielletyn reitin.

### 82. A1-kortti lupaa materiaalin ja paksuuden, projektisivu muuttaa vain materiaalia

- Paikka: `jakso.json:604` (sama lause vertailussa korttien kautta)
- NYT: "How do material and thickness change how fast a warm container cools? Test it, then pitch the best insulation."
- UUSI: "How does the material of the wall layer change how much a warm container cools? Test it, then pitch the best insulation."
- Miksi: A1-sivun tutkimuskysymys koskee vain materiaalia, ja paksuus on sivulla vakiona pidettävä suure; paksuutta tutkitaan vasta parannuksessa ja lisäosassa. Kortin mukaan suunnitteleva opiskelija muuttaisi kahta asiaa yhtä aikaa.

### 83. A3:n taulukossa ei ole riviä lopun 0°-lukemalle, jota onnistumisen ehto vaatii

- Paikka: `jakso.json:2068` (90°, Run 2 -rivi; lisäys kummankin ajon loppuun), ohje `jakso.json:2000`, ehto `jakso.json:2084`
- NYT: "Do all your angles, and then go back to $0^\\circ$ to see whether the first reading has drifted."
- UUSI: lisää taulukkoon rivit "0 (end)", "1" ja "0 (end)", "2" kuten B1:n taulukossa
- Miksi: Ohje ja ehto "Your readings at $0^\\circ$ at the start and at the end agree" tarvitsevat luvun, jolle valmiissa taulukossa ei ole paikkaa. B1:n vastaavassa taulukossa rivi on.

### 84. A2 viittaa oppitunnin 5 Build C:hen, joka ei näytä projektin tekemistä ilman elektroniikkaa

- Paikka: `jakso.json:1630`
- NYT: "Build C of Lesson 5 shows how to do the project with no electronics."
- UUSI: "With no electronics, log the temperature by hand (see the Beginner version below). Build C of Lesson 5 shows how to apply a rule by hand to a list of readings."
- Miksi: Build C:ssä opiskelija soveltaa kahta kynnystä valmiisiin, keksittyihin valoisuuslukemiin; siinä ei mitata mitään eikä kirjata lämpötilaa. Paperiversion ohje on tämän sivun aloittelijaversiossa.

### 85. "Propellant" selittämättä kysymyksessä, jonka ratkaisu riippuu siitä

- Paikka: `jakso.json:921`
- NYT: "If the first stage must keep some propellant to slow down and land"
- UUSI: "If the first stage must keep some propellant (fuel and oxygen) to slow down and land"
- Miksi: Sana esiintyy ensimmäisen kerran tässä, eikä sitä selitetä kurssin tekstissä. Ilman sitä opiskelija ei tiedä, miksi m_f kasvaa.

### 86. C1 ja C3: "changes the share by 10 %" pitäisi olla prosenttiyksikköä

- Paikka: `jakso.json:3298` ja `jakso.json:3906`
- NYT: "Remember that with $10$ runs one run changes the share by $10\,\%$."
- UUSI: "Remember that with $10$ runs one run changes the share by $10$ percentage points (for example from $70\,\%$ to $80\,\%$)."
- Miksi: Muutos 7/10 → 8/10 on 10 prosenttiyksikköä mutta 14 %. Lukiossa ero opetetaan erikseen.

### 87. D1 ja Mission D: "accurate" tarkoittaa vain löydettyjen vikojen osuutta

- Paikka: `jakso.json:4198` ja `jakso.json:799`
- NYT: "how accurate it is (the share caught)" ja "how accurate it is (the share of faults caught)"
- UUSI: "how many faults it catches (the share caught)" ja "how many faults it catches (the share of faults caught)"
- Miksi: Sääntö, joka hälyttää joka lukemasta, saisi osuuden 1,00 ja olisi näin "täysin tarkka". Accuracy on kaikkien oikeiden päätösten osuus, sivun esimerkissä (8 + 184)/200 = 0,96 eikä 0,80.

### 88. B2-kuva: viivassa ei ole aukkoa, vaikka kuvateksti ja alt sanovat niin

- Paikka: `jakso.json:2608`, `jakso.json:2609`, `kuvat/b2-data-chain.svg`
- NYT: "The gap in the line stands for days without usable data." ja alt "A row of five steps joined by arrows … then to a line graph with a gap in the line."
- UUSI: korjaa kuva: kaksi erillistä yhtenäistä viivaa, joiden välissä on tyhjää, esim. "M360 250L385 232" ja "M405 242L425 214L440 206", ja poista katkoviivapätkä; lisää taulukosta nuoli kuvaajaan.
- Miksi: Kuvassa yhtenäinen viiva jatkuu pisteviivana loppuun, joten mittausväliä ei näy. Juuri aukon piirtäminen on projektin ohje ("gaps shown as gaps"). Taulukon ja kuvaajan välissä ei ole nuolta.

### 89. C1 ja C3: alt-tekstin pyörämäärä ei vastaa kuvaa

- Paikka: `jakso.json:3191` ja `jakso.json:3776`
- NYT: "A small rover with three wheels at the left." ja "A small cart with two wheels and a box on top seen from above"
- UUSI: "A small rover seen from the side, with two wheels showing, at the left." ja "A small cart with four wheels and a box on top seen from above"
- Miksi: `c1-rover-test.svg` sisältää kaksi pyörää ja `c3-cart-line.svg` neljä. Ruudunlukijan käyttäjä saa kuvasta väärän rakenteen.

### 90. D1: alt-teksti kuvaa pisteitä, joita kuvassa ei ole

- Paikka: `jakso.json:4087`
- NYT: "A wavy line of readings across the picture with small dots on it."
- UUSI: "A zigzag line of readings across the picture."
- Miksi: `d1-fault-threshold.svg` sisältää vain kolme merkittyä huippua, ei pisteitä muissa lukemissa.

### 91. Lämpösimulaatio: hiekan ajo Kuun yössä ei koskaan jää vertailuun

- Paikka: `lessons/lesson-02.json:382` (raja `assets/sims/transatlantic/thermal-insulation/sim.js`, `KEEP_AFTER = 600`)
- NYT: "A run that lasted at least $10\\,\\text{min}$ of simulated time stays (shorter ones are dropped) on the graph as a thin dashed line, so you can compare up to three earlier runs."
- UUSI: "A run that lasted at least $10\\,\\text{min}$ of simulated time stays (shorter ones are dropped) on the graph as a thin dashed line, so you can compare up to three earlier runs. In the lunar night a thin layer of sand reaches $0\\,{}^\\circ\\text{C}$ before that, so its line is not kept."
- Miksi: Ohje käskee kokeilla samaa paksuutta kaikilla materiaaleilla. Hiekalla ($k = 0{,}20$, $d = 10\,\text{mm}$, $-170\,{}^\circ\text{C}$) malli pysähtyy ajassa $34{,}9\,\text{min}\cdot\ln(215/170) = 8{,}2\,\text{min}$, joten ajo katoaa. Toinen korjaus on säilyttää myös loppuun asti kulkenut ajo (koodimuutos).

### 92. Pale Blue Dot -suurennos: alt-teksti mainitsee valojuovan, jota rajauksessa ei erota

- Paikka: `jakso.json:412`
- NYT: "Enlarged crop of the same picture: Earth is a small bluish-white blob of a few pixels on a pale streak of light."
- UUSI: "Enlarged crop of the same picture: Earth is a small bluish-white blob of a few pixels on a plain grey-blue background."
- Miksi: Tiedostossa `pale-blue-dot-zoom.webp` tausta on tasainen harmaansininen. Juova näkyy vain koko kuvassa.

### 93. Lämpösimulaatio näyttää desimaalipilkun, vaikka sivun teksti käyttää pistettä

- Paikka: `scripts/jaksot.py:515` (sivun `fl-strings`, `"format": {"decimal": ","}`); näkyy oppitunnilla 2 simulaatiossa
- NYT: simulaation lukema "T = 38,8 °C, P = 1,17 W, τ = 3,53 h"
- UUSI: "T = 38.8 °C, P = 1.17 W, τ = 3.53 h" (englanninkielisen jakson sivulle `"decimal": "."`)
- Miksi: Sama sivu kirjoittaa "0.033", "1.58 W" ja "τ = 212 min". Opiskelija vertaa simulaation lukemia laskuesimerkkiin. Opettaja päätti B 607:ssä, että FY2:n ja FY3:n englannin sivujen simulaatiot pitävät pilkun, joten tämäkin on opettajan päätettävä. Muutos koskisi jaettua koodia.


## Epävarmat (2)

### 94. Kuun yön energian vertailu pienen asunnon kulutukseen

- Paikka: `lessons/lesson-02.json:1024`
- NYT: "The energy is a large share of what a small flat without electric heating uses in a month, and it must come from batteries or a power plant in the night."
- UUSI: "The energy is more than a small flat without electric heating typically uses in a month, and it must come from batteries or a power plant in the night."
- Miksi: Tulos on 323 kWh. Haussa löytyneet arviot kaukolämpöyksiölle ovat noin 1200–2500 kWh vuodessa eli 100–210 kWh kuukaudessa, joten 323 kWh ylittää kuukausikulutuksen eikä ole osa siitä. Arviot ovat yritysten sivuilta ja vaihtelevat (isompi kahden hengen asunto voi yltää 300 kWh:iin). Siksi luokka on epävarma: vertailuluku on tarkistettava ennen muutosta.

### 95. Rakennelman A hyväksymisraja voi hylätä toimivan loggerin

- Paikka: `lessons/lesson-05.json:630`
- NYT: "The values rise, then fall, and nothing jumps by more than about $2\\,\\text{K}$ between two readings"
- UUSI: "The values rise while you warm the sensor and fall after you let go, and no single reading jumps up or down against that trend by more than about $2\\,\\text{K}$"
- Miksi: Lukemat ovat 10 s:n välein. Jos sormi on noin 10 K huonetta lämpimämpi ja anturin aikavakio 30 s, jo ensimmäinen väli on $10(1-e^{-10/30})\approx 2{,}8$ K. Anturin todellista aikavakiota ei voitu varmistaa (45 s:lla nousu olisi noin 2,0 K).

## Tarkistettu

### Koonti

- NYT-lainaukset verrattiin ohjelmallisesti lähdetiedostoihin; kuvien polut ja sarkainrivi tarkistettiin käsin.
- Kaikki 73 SVG-kuvaa katsottiin renderöityinä, kaavatekstit KaTeXilla. Oppituntien 1–16 kuvien tekstit mahtuvat, paitsi kohdassa 75.
- Ehdotetut kuvakorjaukset A2, A3, B1, C2 ja C2-kortti renderöitiin kokeeksi, ja ne toimivat (C2-kortin nuolenkärki on siirrettävä). B2-kuvan korjausta ei piirretty.
- Valokuvat (10 kurssisivujen webp-kuvaa ja 3 aikajanan kuvaa) katsottiin; kurssisivujen valokuvien alt-tekstit vastaavat kuvia, paitsi Pale Blue Dot -suurennoksessa (kohta 92).
- Kaikki 33 TSC-sivua avattiin selaimessa 360 ja 1280 px:n leveydellä laatikot auki: ei sivuttaisvieritystä, KaTeX-virheitä, näkyviä raakakoodeja, JavaScript-virheitä eikä rikkinäisiä sisäisiä linkkejä. Kohdat 5 ja 75 näkyvät myös valmiilla sivulla (390 px).
- Lämpösimulaation malli laskettiin uudelleen: kaikki neljä materiaalia kolmessa ympäristössä, 10 mm. Esimerkin luvut täsmäävät (τ = 212 min, P = 1,58 W).

### Oppitunnit 1–3

- L1 aikabudjetit: 8+4+8+5 = 25, 6+13+10+6 = 35, 10+5 = 15, yhteensä 75 min. Oikein.
- L1 tehtävät 1–4: 16; 8,045 → 8 km/s; 610,88 → 611 h; 21 d ja 49,94 a. Oikein. Vuosierot 3, 18 ja 50 oikein; Apollo 11–17 on seitsemän lentoa, kuusi laskeutui.
- L2 aikabudjetit: 8+5+4+3 = 20, 3+7+20+10 = 40, 15, yhteensä 75 min. Oikein.
- L2 teoria: painot 687/260/113 N, F ≈ 1,0·10⁵ N, ilmamassat 1,0·10⁴ ja 1,7·10² kg, vertailupalkkien suhteet (Maan annos 0,016/1,4 = 0,011, taulukossa 0,012: merkityksetön). Oikein.
- L2 simulaation esimerkki: C = 838 J/K, τ = 1,27·10⁴ s = 212 min, P = 1,58 W. Luvut oikein, yksikkö kA väärin (yllä).
- L2 tehtävät 1–3 ja 6: 32 W; 0,32 m; 13,5 K, 7,8 K, 0,68 ja 0,39 K/min, 1,7; 960 W, 1,16·10⁹ J, 323 kWh. Oikein. Mallivastauksen erotus 5,7 K oikein.
- L3 aikabudjetit: 8+8+5+4 = 25, 3+12+5+12+3 = 35, 15, yhteensä 75 min. Oikein.
- L3 ratataulukko (400, 1000, 2000, 20 200, 35 786 km) sekä 600, 700, 800 ja 23 000 km: kaikki v ja T oikein; T²/r³ = 9,91·10⁻¹⁴ s²/m³.
- L3 muut: g_h = 8,69 m/s² (89 %), pikselisuhde 89,5 ja 8004, tehtävät 4, 5 ja 7 (35 864 km, 0,2 %). Oikein, paitsi kierrosmäärä 1,73 (yllä).
- Järvikuva laskettu SVG:stä: 46 ja 24 vesipikseliä, ruudukko 12 × 8; alat 1,84 ja 0,960 km², muutos −0,88 km² eli −48 %. Oikein.
- Kuvat lähdekoodista: aikajana, kolme maailmaa (säteet mittakaavassa), painopylväät, jäähtymiskäyrät (paljaan kupin pisteet laskettu koordinaateista, samat kuin taulukossa), ratojen säteet mittakaavassa, paine, lämmön siirtyminen, sensorikuva, ympyrärata, tehtäväkuvakkeet. Ei muita ristiriitoja.
- Aikajanasimulaatio: vuodet, päivämäärät ja tekstit vastaavat oppitunnin taulukkoa ja kuvaa. Perseverancen kuva (11.3.2026, 61 kuvaa) varmistettu haulla.

### Oppitunnit 4–7

- L4: aikaerot ja kellonajat (7 h, 08:30, 19:00, 09:00), kellojen siirron 6 h:n jaksot (1–3 viikkoa): oikein.
- L4 teht. 6: pakonopeudet 11,18, 2,372 ja 5,015 km/s, välitulokset, ero NASAn arvoihin 0,05–0,32 %, suhde 4,7: oikein.
- L4–L7 aikabudjetit: 15+45+15, 15+50+10, 20+45+10 ja 10+55+10 = 75 min; osalistojen summat täsmäävät. L6:n raja L8:aan ei täsmää (ks. ensimmäinen löydös).
- L5: 300 Ω, 9,1 mA, 22 °C, 0,782 V, 28,2 °C, 4,89 mV, 0,49 K, 4,2 V, 0,45 V, 2,5 V, 400 → 1,96 V, 2,5 V → 512: oikein.
- L5 teht. 5: 241 lukemaa, 1446 tavua, 333 lukemaa, 9960 s = 2,8 h, 39 840 s = 11 h, 41 lukemaa: oikein.
- L5 ohjelmat: kaavat ja vertailun suunta vastaavat tekstiä ja kuvaa 3.
- L6: 9 ajoa / 39 min, 120 ajoa / 520 min, 36 / 9 / 90 min, 12 / 3 / 30 min, 3,0 ja 6,0 cm, 6,8 K, 0,6 K, 2,6 K (4,3-kertainen), 6 · 5 = 30 min: laskut oikein.
- L7: 0,20 W, 50 h, 2,9 Ah, 235 / 15 / 265 g, 6,0 %, 71 / 16 / 53 / 2 min, 4,8 / 4,2 d, 7,2 ja 2,07 → 2,0 L/d, 5,1 ja 4,9 d, 2,08·10⁵ m/s², 2,12·10⁴, 637 km, 50 h: oikein.
- Vastausten rajat: näillä oppitunneilla ei ole automaattisesti tarkistettavia vastauskenttiä; pyöristysohjeet (mm. "at most" alaspäin) ovat johdonmukaiset.
- Kuvat (9 SVG:n lähdekoodi: team-of-teams, time-gap, engineering-system, temperature-sensor-wiring, light-switch-wiring, l06-problem-to-plan, l06-variables, l07-mvp-loop, l07-time-budget): sisältö, alt-teksti ja kuvateksti. Aikajanojen paikat ja osuudet ovat mittakaavassa; ei löydöksiä.
- Viittaukset: Book Clubin jaksot L4/L7/L10/L13, Innovation Canvas L11, L2:n menetelmä ja kaava sekä projektisivujen B1-kohta.

### Oppitunnit 8–11

- L8: kuvan 1 summa 108.5, keskiarvo 21.7, vaihteluväli 1.5; harj. 1 (62.4; 12.48→12.5; 0.8), 2 (4.89 mV; 0.49 K), 4 (162→160 kN), 5 (41.5/5 = 8.30; 0.6 ja 0.9), 6 (1.96→2.0; 0.3), tarkistuskysymys (5.25→5.3; 0.4): oikein.
- L8: T3/T7-taulukon erotukset 3.5, 5.5 ja 3.5 K: oikein; fysiikan johdonmukaisuudesta löydös yllä.
- L9: taulukko 1 (48.5; 36.0; 9.7; 7.2; 1.5; 0.75→0.8), välit 8.9–10.5 ja 6.4–8.0, harj. 1–4 ja 6, tarkistuskysymykset: oikein. Taulukon 3 data toimii säännöllä (A 6.3 ± 0.3, B 5.6 ± 0.3, eivät mene päällekkäin).
- L10: täysi teho 1400 W, minimi 480 W, 600/540 W, 32.4 kWh, varalla 3.6 kWh, tapahtumakortti 400/360 W ja 45 h, harj. 1–5 (5.4 kWh; 321 800 km; 720/240 W; 4.3 A; 647→650 W), paino 0.981 N: oikein.
- L11: 21.00 EUR, harj. 1–4 ja 6 (19.50; 14 ja 9.5; 0.54; 25 % ja 1.5; 10/75 ja 13/80), tarkistuskysymys 16.00 EUR: oikein.
- Aikabudjetit: L8 10+55+10, L9 20+45+10, L10 29+31+15, L11 20+40+15, kaikki 75 min; osavaiheiden summat täsmäävät.
- Vastausten rajat: L9 harj. 6 (51–52 °C) hyväksyy oikean lukeman 51.5 eikä kumpaakaan naapurilukemaa (50.0 ja 53.0).
- NASA-faktat luettu sivuilta 23.12.2026: ASPIRE (7.9.2018, 38 km, Mach 1.8, 0.4 s, lähes 70 000 lbf, 85 % yli odotetun), Apollo 13 (200 000 mailia, 15 min, 45 h/90 h, 1/5, 20 %, 28→65 V, kytkimet, kanisterit, repliikki), spin-offit (2 400 vuodesta 1976), panimo (1990-luku, Johnson; "compact, efficient, and automated"), noin 200 maalausta: täsmäävät.
- Viittaukset L2-, L7-, L12-, L13- ja L15-oppitunteihin sekä taulukkoon "Who says it?": kohteet ovat olemassa.
- Kuvat: seitsemän SVG:n lähdekoodi, pisteiden paikat (l08, l09 ×2) ja palkkien pituudet (l10) laskettu; alt-tekstit, kuvatekstit ja leipäteksti vastaavat kuvia.

### Oppitunnit 12–16

- Oppitunti 12, laskut: paneeli A −2,0 s = −13 %, paneeli B −0,3 s; teht. 1: 9,68 ja 8,80 s, vaihteluvälit 0,5 ja 0,4 s, −0,88 s; teht. 2: 25 h, 40 h, 60 %; teht. 5: 12,6 ja 12,18 K, 1,1 ja 1,1 K, −0,42 K; loppukysymys −0,8 s. Oikein.
- Oppitunti 13, laskut: 13,5 K, 7,8 K, 5,7 K, 42 %; teht. 4: summat 39,5 ja 67,3 K, keskiarvot 7,9 ja 13,46 K, vaihteluvälit 0,9 K, väli 4,6 K; teht. 6: 7,5, 1,8, 4,2 ja 1,7; loppukysymys 25 % ja 33 %. Luvut oikein (sanamuoto kirjattu yllä).
- Oppitunti 14, laskut: 1,28 s, 2,56 s, 500 s = 8,3 min, 16,7 min, 25 min, 4,2 h, 1,0·10³ s = 17 min. Oikein.
- Oppitunti 15, laskut: 42 %; 480 sanaa; 360 ja 180 sanaa, 33 %; 2,5 K ja 25 %. Oikein.
- Oppitunti 16, laskut: 240 s, 60 sanaa, −9,1 %, 0,207 ja 0,227 m/s, 10,0 %, 07:30, 45 min, −10 % ja 11 %. Oikein.
- Aikabudjetit (75 min): L12 5+60+10, L13 20+45+10, L14 15+50+10, L15 15+50+10, L16 10+55+10; osavaiheiden summat täsmäävät. L16:n huone 4·7 = 28 min ja gallery walk 2·14 = 28 min täsmäävät.
- Esimerkkiartikkeli: noin 196 sanaa ("about 200" oikein); luvut samat kuin oppitunnin 2 harjoitusaineistossa ja 5 min lukuväli sama.
- Viittaukset toisiin oppitunteihin: L4 roolit, L7 Prototype 1 -kortti ja 5 V, L8 viisi toistoa ja erotuskyky, L9 kuva 2, L11 Canvas-laatikot ja 120 sanaa/60 s. Täsmäävät.
- Kuvat: kaikkien kymmenen SVG:n lähdekoodi luettu; pisteiden, pylväiden ja aikajanojen koordinaatit vastaavat lukuja, alt-tekstejä ja kuvatekstejä, paitsi yllä kirjattu l15-caption-parts.
- NASA-esimerkki (L12): verrattu NASAn sivuun; lennot, vuosi 2012, samankaltaiset mitat ja lokakuun 2018 päätös täsmäävät.

### Pääsivut ja projektit A1–B1

- A1: 4190·0,200·5,0 = 4190 J ≈ 4,2 kJ; /600 s = 6,98 ≈ 7,0 W; 12 ajoa, 3 kierrosta · 13 min = 39 min. Oikein.
- A2: 5,0 V · 0,10 A = 0,50 W; 2,0 Ah / 0,10 A = 20 h; 1/1,52² = 0,433. Oikein.
- A3: 0,12²/4,7 = 0,00306 W; 0,20·2,0·500 = 200 W; 10 000/200 = 50; cos θ virralle ja cos² θ teholle pienellä R:llä oikein.
- B1: 1,2·9,81·10 = 117,7 Pa ≈ 1,2 hPa; 120/98,1 = 1,22 kg/m³; ρg ≈ 0,12 hPa/m. Oikein.
- Yritystapaukset: 13,3 MJ / 3,7 kWh / 18,5 kg; 626 m/s; 30,4 ja 3,6 MJ/kg; 1500 s ja 9,4 cm/s; 400 MB; 32 MJ/kg; 0,336 MJ; 18 000 mph = 8,05 km/s. Sivun antamat luvut oikein, kysymykset ratkeavat.
- Astroscale-kuvan mittakaava: 292/50 = 5,84 ja 88/15 = 5,87 yksikköä/m. Oikein.
- Rakenne: 16 oppituntia ja vaiheet 1–5, 6–9, 10–12, 13–16; 12 projektia; projektisivujen kuusi näkyvää otsikkoa; Book Club -oppitunnit 4, 7, 10 ja 13 täsmäävät.
- Opettajan projektitaulukko: kaikki 12 riviä verrattu projektisivujen kysymyksiin ja "What you need" -listoihin (A1–B1 koko sivuun). Lukuarvot (0,1 hPa, "a few ohms") täsmäävät, ei ristiriitoja.
- Kuvat renderöity ja verrattu alt- ja kuvateksteihin: proj-a1…d3, case-* (8), a1-, a2-, a3-, b1-kuvat, mission-control, mission-pictograms, habitat, flight-plan sekä oppitunnin 5 kaksi kytkentäkuvaa.

### Projektit B2–D3, Book Club, Mission Log

- B2: 12/30 = 0,40; (0,25 km)² = 0,0625 km². Oikein.
- B3: 2,0·9,81 = 19,6 ≈ 20 N; 2,0/0,025 = 80. Oikein.
- C1: 343·2,9 ms/2 = 0,497 ≈ 0,50 m; 0,20·0,30 = 0,060 m. Laskut oikein (tulkinta, ks. löydös).
- C2: 36 − 1 = 35; 35·2,0/1,0 = 70 s. Oikein. Satunnaisreitin simulaatio (6×6, ei esteitä, 5000 ajoa): keskiarvo noin 350 askelta, suurin noin 1400, joten raja 2000 riittää; 70 askeleella jää keskimäärin noin 15 ruutua.
- C3: 3,0/10 = 0,30 m/s; 0,09/0,40 = 0,225 ≈ 0,23 m/s². Oikein.
- D1: 8/10 = 0,80; 6/190 = 0,032; TN = 200 − 10 − 6 = 184. Oikein.
- D2: 24,0/5 = 4,8 s; vaihteluväli 2,2 s ("about 2 s"). Oikein; järjestyksen tasapainotus toimii.
- D3: tasajako 11 käytetty, 1 käyttämättä, 3 täyttämättä, pienin 0,60; suurin ensin 12, 0, 2, 0. Oikein; kaava unmet = unused + (tarve − tarjonta) pitää.
- Projektisivut vs Mission projects (rivit 508–1230), Lesson 6:n valintataulukko ja Lesson 7:n MVP-taulukko: kysymykset, varusteet ja varavaihtoehdot yhtenevät, kuusi avointa otsikkoa joka sivulla.
- Book Club: ajat 10, 6, 12 ja 12 min sekä lukuosat I–IV vastaavat tunteja 4, 7, 10 ja 13; roolien kierto (4 viidestä) toimii.
- Mission Log: tuntien 7, 8, 12 ja 16 lopputehtävät ovat olemassa.
- Kuvat b2–d3 (`b2-data-chain` … `d3-allocation`) ja `book-club.svg`: lähdekoodi luettu tai renderöity ja verrattu alt- ja kuvatekstiin; d3:n palkit 5, 4, 3, 2 yksikköä ja täytöt 3, 3, 3, 2 vastaavat esimerkkiä.

## Ei tarkistettu

- Valmiit sivut käytiin läpi vain ohjelmallisesti (ks. Koonti); silmin katsottiin kolme kohtaa 390 px:n leveydellä. Simulaation säätimiä ei kokeiltu kaikilla asetuksilla, eikä aikajanaa klikattu.
- Ulkoisia lähteitä avattiin vain osin (oppituntien 8–11 ja 12 NASA-sivut). Yritystapausten päivämäärät, säteilyannokset, Marsin lukemat ja kirjojen sisältö ovat tarkistamatta.
- Linkkien toimivuutta ei kokeiltu, Arduino-ohjelmia ei ajettu laitteella, eikä työohjeita kokeiltu käytännössä.
- Aikajanan kolmen valokuvan ja Pale Blue Dot -pääkuvan alt-tekstejä ei verrattu kuviin.
- Lesson 10: ASPIRE-kuorman "85 % higher" ja panimojärjestelmän "small, efficient and automatic" eivät löytyneet lähdesivuilta automaattisella haulla.
- Opettajan oppaan ja projektitaulukon sisältö luettiin osana `jakso.json`ia, mutta sen ohjeita ei arvioitu opettajan näkökulmasta.
