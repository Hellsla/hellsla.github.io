# Uudet suomenkieliset tekstit englannin rinnalla


## tsc-lesson-5: Engineering Toolkit / Insinöörin työkalupakki

| # | English | suomi |
|---|---|---|
| 1 | TSC · Lesson 5 | TSC · oppitunti 5 |
| 1 | Build a small **system** | Rakenna pieni **järjestelmä** |
| 1 | **Input, process, output** | **Syöte, käsittely, ulostulo** |
| 1 | Find and fix a **fault** | Etsi ja korjaa **vika** |
| 2 | How do engineers turn ideas into working systems? | Miten insinöörit tekevät ideoista toimivia järjestelmiä? |
| 2 | A thermostat, a car’s parking sensor and a satellite’s camera: what do they have in common? | Termostaatti, auton pysäköintitutka ja satelliitin kamera: mitä yhteistä niillä on? |
| 2 | **A sensor measures, a program decides, an output shows the result.** | **Anturi mittaa, ohjelma päättää, ulostulo näyttää tuloksen.** |
| 3 | Choose one build | Valitse yksi rakennustyö |
| 3 | One working build is enough. C teaches the same ideas without hardware. | Yksi toimiva rakennelma riittää. C opettaa samat asiat ilman elektroniikkaa. |
| 4 | Predict first | Ennusta ensin |
| 4 | Write: “I predict that when [input], my system will [output], because [reason].” | Kirjoita: ”I predict that when [input], my system will [output], because [reason].” |
| 4 | A: a warm fingertip. B: a hand over the light sensor. C: a cloud in the example data. | A: lämmin sormenpää. B: käsi valoanturin päällä. C: pilvi esimerkkiaineistossa. |
| 5 | Safety first | Turvallisuus ensin |
| 5 | Use only the supply your teacher gives: USB or batteries, at most $5\,\text{V}$. Never the mains. | Käytä vain opettajan antamaa virtalähdettä: USB tai paristot, enintään $5\,\text{V}$. Ei koskaan verkkovirtaa. |
| 5 | Disconnect the power before you change a wire. Your partner checks the wiring. | Irrota virta ennen kuin vaihdat johtoa. Pari tarkistaa kytkennän. |
| 5 | Check the pin order. A part that feels warm: unplug and tell your teacher. | Tarkista nastojen järjestys. Jos osa tuntuu lämpimältä, irrota virta ja kerro opettajalle. |
| 5 | An LED always has a resistor in series. | LEDin kanssa sarjassa on aina vastus. |
| 6 | From a sensor to a voltage | Anturista jännitteeksi |
| 6 | Your board cannot measure resistance, only **voltage**. A sensor and a fixed resistor in series divide the supply. | Kortti ei voi mitata resistanssia, vain **jännitettä**. Sarjaan kytketyt anturi ja kiinteä vastus jakavat syöttöjännitteen. |
| 7 | The voltage divider | Jännitteenjakaja |
| 7 | $R_1$ is connected to the supply, $R_2$ to ground. | $R_1$ on kytketty syöttöön, $R_2$ maahan. |
| 7 | $R_2$ much larger than $R_1$: output close to $U$. Much smaller: close to $0\,\text{V}$. | Jos $R_2$ on paljon suurempi kuin $R_1$, ulostulo on lähellä jännitettä $U$. Jos paljon pienempi, lähellä $0\,\text{V}$. |
| 8 | From a voltage to a number | Jännitteestä luvuksi |
| 8 | $$\text{reading}=\frac{U}{U_\text{ref}}\cdot 1023$$ | $$\text{lukema}=\frac{U}{U_\text{ref}}\cdot 1023$$ |
| 8 | With $U_\text{ref}=5.00\,\text{V}$, one step is $4.89\,\text{mV}$. Your teacher tells you whether your board works this way. | Kun $U_\text{ref}=5{,}00\,\text{V}$, yksi askel on $4{,}89\,\text{mV}$. Opettaja kertoo, toimiiko korttisi näin. |
| 9 | Light and dark | Valossa ja pimeässä |
| 9 | $U=5.0\,\text{V}$, $R_2=10\,\text{k}\Omega$, LED on below $2.5\,\text{V}$. Find the voltage at A0 in light and in the dark. When does the LED light? | $U=5{,}0\,\text{V}$, $R_2=10\,\text{k}\Omega$, LED syttyy alle $2{,}5\,\text{V}$:n jännitteellä. Määritä jännite nastassa A0 valossa ja pimeässä. Milloin LED palaa? |
| 9 | $$U_\text{light}=U\,\frac{R_2}{R_1+R_2}=4.2\,\text{V}$$ | $$U_\text{valo}=U\,\frac{R_2}{R_1+R_2}=4{,}2\,\text{V}$$ |
| 9 | $$U_\text{dark}=U\,\frac{R_2}{R_1+R_2}=0.45\,\text{V}$$ | $$U_\text{pimeä}=U\,\frac{R_2}{R_1+R_2}=0{,}45\,\text{V}$$ |
| 9 | Only $0.45\,\text{V}$ is below $2.5\,\text{V}$: the LED lights **in the dark**. | Vain $0{,}45\,\text{V}$ on alle $2{,}5\,\text{V}$: LED palaa **pimeässä**. |
| 10 | Wire it | Kytke |
| 10 | **A:** sensor to $5\,\text{V}$, A0 and GND. | **A:** anturi nastoihin $5\,\text{V}$, A0 ja GND. |
| 10 | **B:** light sensor and fixed resistor to A0; the LED and its resistor to pin 9. | **B:** valoanturi ja kiinteä vastus nastaan A0, LED ja sen etuvastus nastaan 9. |
| 10 | Schematics: check the pin order of your own sensor. | Kaaviot ovat periaatteellisia: tarkista oman anturisi nastojen järjestys. |
| 11 | Where is the limit? | Mihin raja asetetaan? |
| 11 | The light is on when the reading is below the **threshold**. How many times does it switch with $400$, and with $300$? | Valo palaa, kun lukema on alle **kynnysarvon**. Montako kertaa se vaihtaa tilaa rajalla $400$ entä rajalla $300$? |
| 11 | $400$: **three** times; the cloud at 15:00 causes two extra switches. $300$: **once**. | $400$: **kolme** kertaa; klo 15 pilvi aiheuttaa kaksi ylimääräistä vaihtoa. $300$: **kerran**. |
| 12 | Find the fault | Etsi vika |
| 12 | Change **one thing**, test again and write it in the test log. | Muuta **yhtä asiaa**, testaa uudelleen ja kirjaa se testilokiin. |
| 12 | “I expected [A] but I got [B]. I checked [C].” | ”I expected [A] but I got [B]. I checked [C].” |
| 13 | The reading is stuck | Lukema on jumissa |
| 13 | Build B reads $1023$ in light and in the dark, and the LED never lights. Name two faults that could cause this. | Rakennelma B näyttää $1023$ sekä valossa että pimeässä, eikä LED syty. Mitkä kaksi vikaa voisivat aiheuttaa tämän? |
| 13 | The fixed resistor is not connected to GND, or A0 is joined straight to $5\,\text{V}$. Check the GND wire first. | Kiinteää vastusta ei ole kytketty nastaan GND, tai A0 on kytketty suoraan $5\,\text{V}$:iin. Tarkista GND-johto ensin. |
| 14 | Engineering challenge: pass the test | Insinöörihaaste: läpäise testi |
| 14 | Run the test five times and record every try. Then your partner causes one fault and you find it. | Aja testi viisi kertaa ja kirjaa jokainen yritys. Sitten pari aiheuttaa yhden vian ja sinä etsit sen. |
| 14 | Disconnect the power before a wire is pulled out, and again before you put it back. | Irrota virta ennen kuin johto vedetään irti, ja uudelleen ennen kuin laitat sen takaisin. |
| 15 | Check yourself | Testaa itsesi |
| 15 | Name the input, the process and the output of build B. | Nimeä rakennelman B syöte, käsittely ja ulostulo. |
| 15 | $R_1=R_2=10\,\text{k}\Omega$ on $5.0\,\text{V}$. What is the voltage between them? | $R_1=R_2=10\,\text{k}\Omega$ jännitteellä $5{,}0\,\text{V}$. Mikä on jännite vastusten välissä? |
| 15 | Why change only one thing at a time? | Miksi muutetaan vain yhtä asiaa kerrallaan? |
| 15 | Light sensor; the program compares with the threshold; the LED. $2.5\,\text{V}$. One change gives one clear cause. | Valoanturi; ohjelma vertaa kynnysarvoon; LED. $2{,}5\,\text{V}$. Yksi muutos kertoo yhden selvän syyn. |
| 16 | Mission Log entry | Tehtäväpäiväkirjan merkintä |
| 16 | What did you build, and did it pass? Two sentences with numbers and units. | Mitä rakensit, ja läpäisikö se testin? Kaksi virkettä lukuineen ja yksiköineen. |
| 16 | The hardest fault: how did you find it? Use “because”. | Vaikein vika: miten löysit sen? Käytä sanaa ”because”. |
| 16 | What would you change, and where could your Mission Project use this system? | Mitä muuttaisit, ja missä tehtäväprojektisi voisi käyttää tällaista järjestelmää? |

## tsc-lesson-6: Mission Design / Tehtävän suunnittelu

| # | English | suomi |
|---|---|---|
| 1 | TSC · Lesson 6 | TSC · oppitunti 6 |
| 1 | Choose a **Mission Project** | Valitse **tehtäväprojekti** |
| 1 | Shrink it to one **question** | Rajaa se yhteen **kysymykseen** |
| 1 | Write the **proposal** | Kirjoita **projektisuunnitelma** |
| 2 | How do we turn a real-world problem into a research project? | Miten todellisesta ongelmasta tehdään tutkimusprojekti? |
| 2 | Start with a person who has a problem, not with a gadget. | Aloita ihmisestä, jolla on ongelma, älä laitteesta. |
| 3 | From a problem to a question | Ongelmasta kysymykseen |
| 3 | The **user** has the problem; the **need** is what would help. Here: a Moon habitat crew needs warm rooms for little energy. | **Käyttäjällä** on ongelma; **tarve** on se, mikä auttaisi. Esimerkiksi Kuu-asuinmoduulin miehistö tarvitsee lämpimät huoneet vähällä energialla. |
| 3 | That is still too big to test. A **research question** makes it small. | Se on vielä liian laaja testattavaksi. **Tutkimuskysymys** rajaa sen pieneksi. |
| 4 | Which can a measurement answer? | Mihin mittaus voi vastata? |
| 4 | How can we make a good habitat? | Miten teemme hyvän asuinmoduulin? |
| 4 | How does the wall material change how fast a cup of warm water cools in $10\,\text{min}$? | Miten seinämateriaali vaikuttaa lämpimän vesikupin jäähtymiseen $10\,\text{min}$:ssa? |
| 4 | Does AI make mission control better? | Parantaako tekoäly lennonjohtoa? |
| 4 | **B.** One thing changes, one thing is measured. A: no measurement, no user. C: “better” has no number. | **B.** Yhtä asiaa muutetaan, yhtä mitataan. A: ei mittausta eikä käyttäjää. C: ”paremmalla” ei ole lukuarvoa. |
| 5 | Variables and a fair test | Muuttujat ja vertailukelpoinen koe |
| 5 | Change one thing (**independent variable**), measure one (**dependent variable**) and keep the rest the same (**controlled variables**). | Muuta yhtä asiaa (**muutettava muuttuja**), mittaa yhtä (**mitattava muuttuja**) ja pidä muut samoina (**vakioitavat muuttujat**). |
| 6 | A hypothesis has a reason | Hypoteesilla on perustelu |
| 6 | “If I [change], then [measurement] will [rise, fall or stay the same], because [reason].” | ”If I [change], then [measurement] will [rise, fall or stay the same], because [reason].” |
| 6 | $$P=\frac{kA\,\Delta T}{d}$$ | $$P=\frac{kA\,\Delta T}{d}$$ |
| 6 | A smaller $k$ or a larger $d$ gives a smaller heat power $P$. A wrong hypothesis still teaches you something. | Pienempi $k$ tai suurempi $d$ antaa pienemmän lämpötehon $P$. Väärästäkin hypoteesista oppii jotain. |
| 7 | Is it small enough? | Onko se riittävän pieni? |
| 7 | Runs = settings × repeats | Mittauskerrat = asetukset × toistot |
| 7 | Rounds = runs ÷ runs at once | Kierrokset = mittauskerrat ÷ yhtäaikaiset mittauskerrat |
| 7 | Time = rounds × minutes of one round | Aika = kierrokset × yhden kierroksen minuutit |
| 8 | Count before you start | Laske ennen kuin aloitat |
| 8 | Six materials, four thicknesses, five repeats. Three cups at once, $13\,\text{min}$ a round. How long? | Kuusi materiaalia, neljä paksuutta, viisi toistoa. Kolme kuppia yhtä aikaa, $13\,\text{min}$ kierrosta kohti. Kauanko kestää? |
| 8 | $120$ runs, $40$ rounds, $520\,\text{min}$: it does not fit. Three materials and three repeats: $9$ runs, $39\,\text{min}$. | $120$ mittauskertaa, $40$ kierrosta, $520\,\text{min}$: ei mahdu. Kolme materiaalia ja kolme toistoa: $9$ mittauskertaa, $39\,\text{min}$. |
| 9 | A proposal that is too big | Liian laaja projektisuunnitelma |
| 9 | “A model Mars base with heating, power, air recycling and plants.” What is wrong? | ”Mars-tukikohdan malli, jossa on lämmitys, sähkö, ilmankierto ja kasvit.” Mikä siinä on vikana? |
| 9 | No measurable question and four systems at once. **Smaller:** one need, keeping heat in. | Siinä ei ole mitattavaa kysymystä, ja neljä järjestelmää muuttuu yhtä aikaa. **Pienempi:** yksi tarve, lämmön säilyttäminen. |
| 10 | How to shrink a project | Näin rajaat projektin |
| 10 | Keep one user and one need. | Pidä yksi käyttäjä ja yksi tarve. |
| 10 | Change one thing and measure one thing. | Muuta yhtä asiaa ja mittaa yhtä. |
| 10 | Use a model or a simulation where you cannot make the real conditions. | Käytä mallia tai simulaatiota, jos oikeita olosuhteita ei voi järjestää. |
| 10 | Count the runs and minutes; cut until they fit in about $40\,\text{min}$. | Laske mittauskerrat ja minuutit ja karsi, kunnes ne mahtuvat noin $40\,\text{min}$:iin. |
| 11 | Choose a Mission Project | Valitse tehtäväprojekti |
| 11 | Which project makes you most curious? Start from its smallest first version. | Mikä projekti herättää eniten uteliaisuutta? Aloita sen pienimmästä ensimmäisestä versiosta. |
| 12 | Plan it safely | Suunnittele turvallisesti |
| 12 | Water is warm, never above $50\,{}^\circ\text{C}$ and never boiling. No kettle at the table. | Vesi on lämmintä, ei koskaan yli $50\,{}^\circ\text{C}$ eikä kiehuvaa. Pöydälle ei tuoda vedenkeitintä. |
| 12 | Electric parts: batteries or USB, at most $5\,\text{V}$. No mains, no soldering. | Sähköosat toimivat paristoilla tai USB:llä, enintään $5\,\text{V}$. Ei verkkovirtaa eikä juottamista. |
| 12 | Tests stay on the table or floor. Nothing is thrown or dropped from a height. | Kokeet tehdään pöydällä tai lattialla. Mitään ei heitetä eikä pudoteta korkealta. |
| 12 | Not sure? Change the plan or ask your teacher. | Epävarma? Muuta suunnitelmaa tai kysy opettajalta. |
| 13 | The Mission Proposal: eight parts | Projektisuunnitelma: kahdeksan osaa |
| 13 | One page. Lesson 7 builds from your sketch and list; lesson 8 runs your test plan. | Yksi sivu. Oppitunnilla 7 rakennetaan luonnoksen ja luettelon mukaan, oppitunnilla 8 tehdään testaussuunnitelman koe. |
| 14 | Be the review panel | Arvioi toisen ryhmän projektisuunnitelma |
| 14 | Does the question name one thing to change and one to measure, with a unit? | Nimeääkö kysymys yhden muutettavan ja yhden mitattavan asian yksikköineen? |
| 14 | Do the runs and minutes fit in about $40\,\text{min}$? | Mahtuvatko mittauskerrat ja minuutit noin $40\,\text{min}$:iin? |
| 14 | Does everybody have a task in lessons 7 and 8? | Onko jokaisella tehtävä oppitunneilla 7 ja 8? |
| 14 | “I like [part]. I do not understand [part]. Could you [change]?” | ”I like [part]. I do not understand [part]. Could you [change]?” |
| 15 | Check yourself | Testaa itsesi |
| 15 | How does the length of a pendulum change its period? Name the independent, the dependent and one controlled variable. | Miten heilurin pituus vaikuttaa jaksonaikaan? Nimeä muutettava, mitattava ja yksi vakioitava muuttuja. |
| 15 | $2$ settings, $3$ repeats, $5\,\text{min}$ a run, one at a time: how long? | $2$ asetusta, $3$ toistoa, $5\,\text{min}$ mittauskertaa kohti, yksi kerrallaan: kauanko? |
| 15 | Length; period; the mass of the bob or the release angle. $6\cdot 5\,\text{min}=30\,\text{min}$. | Pituus; jaksonaika; punnuksen massa tai lähtökulma. $6\cdot 5\,\text{min}=30\,\text{min}$. |
| 16 | Mission Log entry | Tehtäväpäiväkirjan merkintä |
| 16 | Which project did you choose, and why? | Minkä projektin valitsit, ja miksi? |
| 16 | Your research question, and what you cut to make it smaller. | Tutkimuskysymyksesi ja mitä karsit sen rajaamiseksi. |
| 16 | The feedback you got and what you changed. Use “because”. | Saamasi palaute ja mitä muutit. Käytä sanaa ”because”. |
| 16 | What must you bring for lesson 7? | Mitä sinun pitää tuoda oppitunnille 7? |

## tsc-lesson-7: Engineering Lab I: Build / Insinöörilabra I: rakentaminen

| # | English | suomi |
|---|---|---|
| 1 | TSC · Lesson 7 | TSC · oppitunti 7 |
| 1 | Find your **MVP** | Löydä **MVP** |
| 1 | Build one piece, **test** it | Rakenna osa ja **testaa** se |
| 1 | **Document** the build | **Dokumentoi** rakennelma |
| 2 | How can we turn our design into reality? | Miten teemme suunnitelmasta totta? |
| 2 | One small thing that works is worth more than a big plan that does not. | Yksi pieni toimiva asia on arvokkaampi kuin suuri suunnitelma, joka ei toimi. |
| 3 | The minimum viable prototype | Pienin toimiva prototyyppi |
| 3 | A **minimum viable prototype** (MVP) is the smallest version that does the one main job, so that you can test it. | **Pienin toimiva prototyyppi** (MVP) on pienin versio, joka tekee yhden päätehtävänsä, jotta sitä voi testata. |
| 3 | Build one piece, test it, then add the next. | Rakenna yksi osa, testaa se ja lisää vasta sitten seuraava. |
| 4 | Three questions to find your MVP | Kolme kysymystä MVP:n löytämiseen |
| 4 | One job (one verb). What can you leave for later? How will you know it works: a result with its unit? | Yksi tehtävä (yksi verbi). Minkä voit jättää myöhemmäksi? Mistä tiedät, että se toimii: tulos yksikköineen? |
| 4 | Write one sentence for each, before you build. | Kirjoita jokaiseen yksi virke ennen rakentamista. |
| 5 | First version, later version | Ensimmäinen versio ja myöhempi |
| 5 | **A1:** two wrapped containers, one thermometer. **C1:** one distance threshold, one course. **D1:** one fixed threshold on a data set. | **A1:** kaksi käärittyä astiaa ja yksi lämpömittari. **C1:** yksi etäisyysraja ja yksi rata. **D1:** yksi kiinteä kynnysarvo yhdelle aineistolle. |
| 5 | A simulation or a spreadsheet model counts if it answers your research question. | Myös simulaatio tai taulukkolaskentamalli käy, jos se vastaa tutkimuskysymykseen. |
| 6 | Book Club II: engineering under constraints | Kirjapiiri II: insinöörityö rajoitusten alla |
| 6 | Which limit makes the problem in your book section hard: resources, time, energy or knowledge? | Mikä rajoitus tekee kirjasi osion ongelmasta vaikean: resurssit, aika, energia vai tieto? |
| 6 | Find one trade-off: “X gives …, but it costs …”. | Etsi yksi kompromissi: ”X gives …, but it costs …”. |
| 7 | Plan the work time | Suunnittele työaika |
| 7 | $55\,\text{min}$ in all. Which part is the longest, and why? | Yhteensä $55\,\text{min}$. Mikä osa on pisin, ja miksi? |
| 7 | Building, $30\,\text{min}$: you build one piece at a time and test each. | Rakentaminen, $30\,\text{min}$: rakennat osa kerrallaan ja testaat jokaisen. |
| 8 | Predict first | Ennusta ensin |
| 8 | “I predict that when [I do this], my prototype will [do that], because [reason]. The part most likely to fail is [part].” | ”I predict that when [I do this], my prototype will [do that], because [reason]. The part most likely to fail is [part].” |
| 8 | A wrong prediction that you can explain is good engineering. | Väärä ennuste, jonka osaat selittää, on hyvää insinöörityötä. |
| 9 | Safety first | Turvallisuus ensin |
| 9 | USB or batteries, at most $5\,\text{V}$. Never the mains. Disconnect before you change a wire. | USB tai paristot, enintään $5\,\text{V}$. Ei verkkovirtaa. Irrota virta ennen johtojen vaihtamista. |
| 9 | A part feels warm: unplug it and tell your teacher. | Jos osa tuntuu lämpimältä, irrota virta ja kerro opettajalle. |
| 9 | No soldering or heating. Water for a test is warm, not hot. | Ei juottamista eikä kuumentamista. Koevesi on lämmintä, ei kuumaa. |
| 9 | Sharp or hot tools only if your teacher has shown you and allows them. | Teräviä tai kuumia työkaluja vain, jos opettaja on näyttänyt käytön ja antaa luvan. |
| 10 | Build the MVP, step by step | Rakenna MVP vaihe vaiheelta |
| 10 | Gather only the parts for the MVP. Build a piece, test it, take a photo. Change one thing at a time. | Kerää vain MVP:n osat. Rakenna osa, testaa se ja ota valokuva. Muuta yhtä asiaa kerrallaan. |
| 10 | First check: write the expected result before you build, run it once and record what happened. Then stop adding. | Ensimmäinen tarkistus: kirjoita odotettu tulos ennen rakentamista, aja se kerran ja kirjaa, mitä tapahtui. Älä sitten lisää enää mitään. |
| 11 | When it does not work | Kun se ei toimi |
| 11 | Nothing happens. It works, then stops. The numbers are wrong. What do you check first? | Mitään ei tapahdu. Se toimii ja sitten lakkaa. Luvut ovat väärin. Mitä tarkistat ensin? |
| 11 | Power and joints; a fresh battery; one result by hand. Change one thing and test again. | Virta ja liitokset; uusi paristo; yksi tulos käsin laskettuna. Muuta yhtä asiaa ja testaa uudelleen. |
| 12 | Document your build | Dokumentoi rakennelma |
| 12 | **Photo** of the whole and the key part: the build, not people. | **Valokuva** kokonaisuudesta ja tärkeimmästä osasta: rakennelmasta, ei ihmisistä. |
| 12 | **Sketch** with labels and sizes with units. | **Luonnos**, jossa on nimet ja mitat yksiköineen. |
| 12 | **Code or calculation** that works, with a line saying what it does. | Toimiva **koodi tai laskelma** ja rivi, joka kertoo, mitä se tekee. |
| 12 | **Notes:** what works, what fails, what is next. | **Muistiinpanot:** mikä toimii, mikä ei ja mitä seuraavaksi. |
| 13 | Show it, don’t tell it | Näytä, älä selitä |
| 13 | Your partner reads your photo, sketch and notes for $3\,\text{min}$. Do not explain. | Pari tutkii valokuvaasi, luonnostasi ja muistiinpanojasi $3\,\text{min}$. Älä selitä. |
| 13 | They say what the prototype does, what does not work yet and what to test next. | Hän kertoo, mitä prototyyppi tekee, mikä ei vielä toimi ja mitä seuraavaksi testataan. |
| 14 | Your Prototype 1 card | Prototyypin 1 kortti |
| 14 | Original design: a sketch or photo and what it is for. | Alkuperäinen suunnitelma: luonnos tai valokuva ja käyttötarkoitus. |
| 14 | Prediction: what you expected, and why. | Ennuste: mitä odotit, ja miksi. |
| 14 | Test result with its unit. | Testin tulos yksikköineen. |
| 14 | Main problem: what most needs to change. | Suurin ongelma: mikä kaipaa eniten muutosta. |
| 14 | A failed test that you write down well can teach you more than a lucky pass. | Hyvin kirjattu epäonnistunut testi voi opettaa enemmän kuin onnekas läpimeno. |
| 15 | Check yourself | Testaa itsesi |
| 15 | A logger takes $30\,\text{mA}$. How long does a $1.5\,\text{Ah}$ battery pack run it? | Tallennin ottaa $30\,\text{mA}$:n virran. Kauanko se toimii $1{,}5\,\text{Ah}$:n akulla? |
| 15 | $$t=\frac{Q}{I}=\frac{1.5\,\text{Ah}}{0.030\,\text{A}}=50\,\text{h}$$ | $$t=\frac{Q}{I}=\frac{1{,}5\,\text{Ah}}{0{,}030\,\text{A}}=50\,\text{h}$$ |
| 16 | Mission Log entry | Tehtäväpäiväkirjan merkintä |
| 16 | Your project and the one job of your MVP. | Projektisi ja MVP:si yksi tehtävä. |
| 16 | What works and what does not, with a result and its unit. | Mikä toimii ja mikä ei: tulos yksikköineen. |
| 16 | Which limit shaped your build most? Use “because”. | Mikä rajoitus vaikutti rakennelmaasi eniten? Käytä sanaa ”because”. |
| 16 | The first test you will run next. | Ensimmäinen testi, jonka teet seuraavaksi. |

## tsc-lesson-8: Engineering Lab II: Test / Insinöörilabra II: testaus

| # | English | suomi |
|---|---|---|
| 1 | TSC · Lesson 8 | TSC · oppitunti 8 |
| 1 | A **fair test** | **Vertailukelpoinen koe** |
| 1 | **Mean** and **range** | **Keskiarvo** ja **vaihteluväli** |
| 1 | Record every **failure** | Kirjaa jokainen **epäonnistuminen** |
| 2 | Does our solution actually work? | Toimiiko ratkaisumme oikeasti? |
| 2 | A test that fails is not a bad result: it tells you what to improve. | Epäonnistunut testi ei ole huono tulos: se kertoo, mitä pitää parantaa. |
| 3 | What makes a test fair? | Milloin testi on vertailukelpoinen? |
| 3 | Change one thing, the **variable**, and watch one result. Keep everything else the same. | Muuta yhtä asiaa, **muuttujaa**, ja seuraa yhtä tulosta. Pidä kaikki muu samana. |
| 3 | Two ramps and two batteries: which one caused the difference? | Kaksi luiskaa ja kaksi paristoa: kumpi aiheutti eron? |
| 4 | Why repeat, and what to report | Miksi toistaa ja mitä ilmoittaa |
| 4 | Repeat at least five times. Give the **mean** and the **range**. | Toista vähintään viisi kertaa. Ilmoita **keskiarvo** ja **vaihteluväli**. |
| 4 | $$x_\text{mean}=\frac{x_1+x_2+\dots+x_n}{n}$$ | $$x_\text{ka}=\frac{x_1+x_2+\dots+x_n}{n}$$ |
| 4 | $$\text{range}=x_\text{max}-x_\text{min}$$ | $$\text{vaihteluväli}=x_\text{max}-x_\text{min}$$ |
| 4 | Five readings: mean $21.7\,{}^\circ\text{C}$, range $1.5\,\text{K}$. | Viisi lukemaa: keskiarvo $21{,}7\,{}^\circ\text{C}$, vaihteluväli $1{,}5\,\text{K}$. |
| 5 | Can your tool see the change? | Näkeekö mittarisi muutoksen? |
| 5 | A thermometer has marks every $1\,\text{K}$. One design is $0.2\,\text{K}$ warmer. Can the test tell? | Lämpömittarissa on merkit $1\,\text{K}$ välein. Yksi ratkaisu on $0{,}2\,\text{K}$ lämpimämpi. Näyttääkö testi sen? |
| 5 | No. The change must be larger than the **resolution** and the range. Make it bigger or use a better tool. | Ei näytä. Muutoksen on oltava **resoluutiota** ja vaihteluväliä suurempi. Suurenna muutosta tai käytä parempaa mittaria. |
| 6 | A parachute for Mars | Laskuvarjo Marsiin |
| 6 | NASA tested it over Earth, on a sounding rocket. 7 September 2018: opened at $38\,\text{km}$, Mach $1.8$, in about $0.4\,\text{s}$. | NASA testasi sitä Maan yllä luotausraketilla. 7.9.2018 varjo avautui $38\,\text{km}$ korkeudella Mach-luvulla $1{,}8$ noin $0{,}4\,\text{s}$:ssa. |
| 6 | It survived about $85\,\%$ more load than expected at Mars. A harder test gives a **margin**. | Se kesti noin $85\,\%$ suuremman kuorman kuin Marsissa odotettiin. Vaativampi testi antaa **turvamarginaalin**. |
| 7 | Predict first | Ennusta ensin |
| 7 | “I predict that the prototype will [result], because [reason].” Add the number you expect. | ”I predict that the prototype will [result], because [reason].” Lisää odottamasi luku. |
| 7 | Write the **pass criterion** now, before you test. | Kirjoita **hyväksymisraja** nyt, ennen testiä. |
| 8 | Safety first | Turvallisuus ensin |
| 8 | Only the parts and supply your teacher gave: at most $5\,\text{V}$. Never the mains. | Vain opettajan antamat osat ja virtalähde: enintään $5\,\text{V}$. Ei verkkovirtaa. |
| 8 | Water: warm only, never boiling. Wipe up spills. | Vesi: vain lämmintä, ei kiehuvaa. Pyyhi roiskeet. |
| 8 | Moving, dropping or launching tests where your teacher says, others standing clear. | Liikkuvat, putoavat ja laukaistavat testit opettajan osoittamassa paikassa, muut syrjässä. |
| 8 | Hot part, smell or smoke: unplug and tell your teacher. | Kuuma osa, haju tai savu: irrota virta ja kerro opettajalle. |
| 9 | Step 1: write the plan | Vaihe 1: kirjoita suunnitelma |
| 9 | Question | Kysymys |
| 9 | What we change (one thing) | Mitä muutamme (yksi asia) |
| 9 | What we keep the same (three things) | Mitä pidämme samana (kolme asiaa) |
| 9 | What we measure: tool, unit, resolution | Mitä mittaamme: väline, yksikkö, resoluutio |
| 9 | Repeats (at least $5$) and pass criterion | Toistot (vähintään $5$) ja hyväksymisraja |
| 9 | Fill in every row except the result before you start. | Täytä ennen aloittamista kaikki kohdat paitsi tulos. |
| 10 | A failure is data | Epäonnistuminen on tietoa |
| 10 | The readings jump about. Nothing changes in any try. The first try differs. What do you change? | Lukemat hyppivät. Mikään ei muutu missään yrityksessä. Ensimmäinen yritys poikkeaa. Mitä muutat? |
| 10 | A loose wire: fix it. The tool cannot see it: finer resolution. Set-up not ready: wait. **One change**, then repeat and write it down. | Löysä johto: korjaa. Mittari ei näe eroa: tarkempi resoluutio. Laitteisto ei valmis: odota. **Yksi muutos**, sitten toisto ja kirjaus. |
| 11 | What does the result show? | Mitä tulos näyttää? |
| 11 | Answer, evidence, next change. Then one line: “What we cannot conclude: [claim], because [reason].” | Vastaus, näyttö, seuraava muutos. Sitten yksi rivi: ”What we cannot conclude: [claim], because [reason].” |
| 11 | Both means are $8.30\,\text{s}$: you cannot say which design is faster. | Kumpikin keskiarvo on $8{,}30\,\text{s}$: et voi sanoa, kumpi ratkaisu on nopeampi. |
| 12 | Update for your partner team | Tilannekatsaus kumppaniryhmälle |
| 12 | Six to eight short sentences and one picture of the prototype. | Kuudesta kahdeksaan lyhyttä virkettä ja yksi kuva prototyypistä. |
| 12 | What you built, tested, found and what failed. | Mitä rakensitte, testasitte ja huomasitte ja mikä epäonnistui. |
| 12 | Ask one question, and: “What did you notice about our test?” | Esittäkää yksi kysymys ja lisäksi: ”What did you notice about our test?” |
| 13 | Method or phenomenon? | Menetelmä vai ilmiö? |
| 13 | Made-up data. The felt-wrapped cup stays warmer for both teams, but the gap is $5.5\,\text{K}$ and $3.5\,\text{K}$. Why could that be? | Keksittyä aineistoa. Huopaan kääritty kuppi pysyy molemmilla lämpimämpänä, mutta ero on $5{,}5\,\text{K}$ ja $3{,}5\,\text{K}$. Mistä se voisi johtua? |
| 13 | The rooms were $20.5$ and $25.0\,{}^\circ\text{C}$. Check thickness, lid and thermometer too. | Huoneet olivat $20{,}5$ ja $25{,}0\,{}^\circ\text{C}$. Tarkista myös paksuus, kansi ja mittari. |
| 14 | A test another team can repeat | Testi, jonka toinen ryhmä voi toistaa |
| 14 | Another team runs your test from your table only. Compare your mean and range. | Toinen ryhmä tekee testinne pelkän taulukon perusteella. Verratkaa keskiarvoa ja vaihteluväliä. |
| 14 | If they differ, what did your plan leave out? | Jos ne eroavat, mitä suunnitelmasta puuttui? |
| 15 | Check yourself | Testaa itsesi |
| 15 | Name two things to keep the same in a fair test. | Nimeä kaksi asiaa, jotka pidetään samoina. |
| 15 | Readings $5.0$, $5.4$, $5.2$, $5.4\,\text{s}$: mean and range? | Lukemat $5{,}0$, $5{,}4$, $5{,}2$, $5{,}4\,\text{s}$: keskiarvo ja vaihteluväli? |
| 15 | Why write the pass criterion first? | Miksi hyväksymisraja kirjoitetaan ensin? |
| 15 | Mean $5.3\,\text{s}$, range $0.4\,\text{s}$. Set first, the result cannot change it. | Keskiarvo $5{,}3\,\text{s}$, vaihteluväli $0{,}4\,\text{s}$. Ensin asetettua rajaa tulos ei voi muuttaa. |
| 16 | Mission Log entry | Tehtäväpäiväkirjan merkintä |
| 16 | What did you test, and did it pass? Mean, range and units. | Mitä testasitte, ja menikö se läpi? Keskiarvo, vaihteluväli ja yksiköt. |
| 16 | The biggest failure, what you changed and your part. Use “because”. | Suurin epäonnistuminen, mitä muutitte ja mikä oli osuutesi. Käytä sanaa ”because”. |
| 16 | What did you ask your partners, and what do you test next? | Mitä kysyitte kumppaneilta, ja mitä testaatte seuraavaksi? |

## tsc-lesson-9: Data Lab / Datalabra

| # | English | suomi |
|---|---|---|
| 1 | TSC · Lesson 9 | TSC · oppitunti 9 |
| 1 | **Table** and **graph** | **Taulukko** ja **kuvaaja** |
| 1 | **Mean**, **range**, **uncertainty** | **Keskiarvo**, **vaihteluväli**, **epävarmuus** |
| 1 | Claim only what the **evidence** shows | Väitä vain se, minkä **näyttö** osoittaa |
| 2 | What does our evidence actually tell us? | Mitä näyttömme oikeasti kertoo? |
| 2 | Data is not the answer by itself. What does it show, how sure are you, and what does it not show? | Aineisto ei yksinään ole vastaus. Mitä se näyttää, kuinka varma olet, ja mitä se ei näytä? |
| 3 | Table first | Ensin taulukko |
| 3 | One row for each try, one column for each quantity, the unit in the heading. Keep every reading, even a strange one. | Yksi rivi yritystä kohti, yksi sarake suuretta kohti, yksikkö otsikossa. Säilytä jokainen lukema, outokin. |
| 4 | A graph that can be read alone | Kuvaaja, jonka voi lukea yksinään |
| 4 | The changed quantity goes on the horizontal axis, the measured one on the vertical axis. What must each axis have? | Muutettava suure on vaaka-akselilla, mitattava pystyakselilla. Mitä kummallakin akselilla pitää olla? |
| 4 | A quantity and a unit, and an even scale. Mark every reading with a dot. | Suure ja yksikkö sekä tasavälinen asteikko. Merkitse jokainen lukema pisteellä. |
| 5 | Two cups, two conditions | Kaksi kuppia, kaksi koetta |
| 5 | The drop in temperature after $10\,\text{min}$, five tries each. Why are the dots not joined by a line? | Lämpötilan lasku $10\,\text{min}$:ssa, viisi yritystä kummallakin. Miksei pisteitä yhdistetä viivalla? |
| 5 | There is nothing between “foil” and “wool”. Show the mean and the range. | ”Folion” ja ”villan” välillä ei ole mitään. Näytä keskiarvo ja vaihteluväli. |
| 6 | Mean, range and uncertainty | Keskiarvo, vaihteluväli ja epävarmuus |
| 6 | Half the range is a simple **uncertainty**. | Puolet vaihteluvälistä on yksinkertainen **epävarmuus**. |
| 6 | $$\Delta x\approx\frac{x_\text{max}-x_\text{min}}{2}$$ | $$\Delta x\approx\frac{x_\text{max}-x_\text{min}}{2}$$ |
| 6 | $$x=x_\text{mean}\pm\Delta x$$ | $$x=x_\text{ka}\pm\Delta x$$ |
| 6 | A simple rule of this course, for about five readings. | Tämän kurssin yksinkertainen sääntö, noin viidelle lukemalle. |
| 7 | The foil cup | Folioon kääritty kuppi |
| 7 | Readings $9.5$, $10.0$, $9.0$, $10.5$, $9.5\,\text{K}$. Give the result. | Lukemat $9{,}5$, $10{,}0$, $9{,}0$, $10{,}5$, $9{,}5\,\text{K}$. Ilmoita tulos. |
| 7 | $$x_\text{mean}=\frac{48.5\,\text{K}}{5}=9.7\,\text{K}$$ | $$x_\text{ka}=\frac{48{,}5\,\text{K}}{5}=9{,}7\,\text{K}$$ |
| 7 | $$\Delta x\approx\frac{1.5\,\text{K}}{2}=0.75\,\text{K}$$ | $$\Delta x\approx\frac{1{,}5\,\text{K}}{2}=0{,}75\,\text{K}$$ |
| 7 | Result: $9.7\pm0.8\,\text{K}$. Uncertainty to one significant figure. | Tulos: $9{,}7\pm0{,}8\,\text{K}$. Epävarmuus yhdellä merkitsevällä numerolla. |
| 8 | Do the two results differ? | Eroavatko tulokset? |
| 8 | Foil $9.7\pm0.8\,\text{K}$, wool $7.2\pm0.8\,\text{K}$. Do the intervals overlap? | Folio $9{,}7\pm0{,}8\,\text{K}$, villa $7{,}2\pm0{,}8\,\text{K}$. Menevätkö välit päällekkäin? |
| 8 | No: $8.9$–$10.5$ and $6.4$–$8.0\,\text{K}$. The data **suggests** a real difference. It is not a proof. | Eivät: $8{,}9$–$10{,}5$ ja $6{,}4$–$8{,}0\,\text{K}$. Aineisto **viittaa** todelliseen eroon. Se ei ole todistus. |
| 9 | Sources of error | Virhelähteet |
| 9 | **Random error** spreads the readings: repeat. **Systematic error** moves them all the same way: check the tool. | **Satunnaisvirhe** hajottaa lukemia: toista. **Systemaattinen virhe** siirtää kaikkia samaan suuntaan: tarkista mittari. |
| 9 | A mistake is a slip: check as you write. Do not delete an outlier: find its cause. | Huolimattomuusvirhe on lipsahdus: tarkista kirjatessasi. Älä poista poikkeavaa tulosta: etsi syy. |
| 10 | A thermometer that reads too high | Lämpömittari, joka näyttää liikaa |
| 10 | It reads $1.5\,\text{K}$ too high at the start and at the end. Is the drop in temperature wrong? | Se näyttää $1{,}5\,\text{K}$ liikaa alussa ja lopussa. Onko lämpötilan lasku väärä? |
| 10 | No: the same error acts on both readings and cancels in the drop. A draught on one cup would not. | Ei: sama virhe on kummassakin lukemassa ja kumoutuu erotuksessa. Vain toiseen kuppiin osuva veto ei kumoutuisi. |
| 11 | Predict before you calculate | Ennusta ennen laskemista |
| 11 | “I expect that the ranges of our results will [overlap / not overlap], so we [can / cannot] tell whether …” | ”I expect that the ranges of our results will [overlap / not overlap], so we [can / cannot] tell whether …” |
| 11 | Check your sentence when the graph is done. | Tarkista ennusteesi, kun kuvaaja on valmis. |
| 12 | Suggests, not proves | Viittaa, ei todista |
| 12 | “Our results suggest that …” “The evidence supports … because …” | ”Our results suggest that …” ”The evidence supports … because …” |
| 12 | “What we cannot conclude: … , because …” | ”What we cannot conclude: … , because …” |
| 13 | Your results paragraph | Tuloskappaleesi |
| 13 | The question: what did you test and why? | Kysymys: mitä testasitte ja miksi? |
| 13 | The data: mean, range or uncertainty, unit, figure. | Aineisto: keskiarvo, vaihteluväli tai epävarmuus, yksikkö ja kuva. |
| 13 | The claim: what the evidence suggests. | Väite: mihin näyttö viittaa. |
| 13 | One source of error and which way it pushes the result. | Yksi virhelähde ja mihin suuntaan se vaikuttaa. |
| 13 | What we cannot conclude, why, and what to test next. | Mitä emme voi päätellä, miksi ja mitä testataan seuraavaksi. |
| 14 | A graph that says it alone | Kuvaaja, joka puhuu puolestaan |
| 14 | Another team sees only your graph. They write: “Our results suggest that …” | Toinen ryhmä näkee vain kuvaajanne ja kirjoittaa: ”Our results suggest that …” |
| 14 | If their sentence differs from yours, what is missing from the graph? | Jos heidän virkkeensä eroaa omastasi, mitä kuvaajasta puuttuu? |
| 15 | Check yourself | Testaa itsesi |
| 15 | Readings $3.1$, $3.3$, $3.2$, $3.2\,\text{s}$: the result? | Lukemat $3{,}1$, $3{,}3$, $3{,}2$, $3{,}2\,\text{s}$: mikä on tulos? |
| 15 | $12.1\pm0.5\,\text{s}$ and $12.4\pm0.5\,\text{s}$: do they differ? | $12{,}1\pm0{,}5\,\text{s}$ ja $12{,}4\pm0{,}5\,\text{s}$: eroavatko ne? |
| 15 | “Proves” or “suggests”? | ”Todistaa” vai ”viittaa”? |
| 15 | $3.2\pm0.1\,\text{s}$. No, they overlap. “Suggests”: a few tries cannot prove. | $3{,}2\pm0{,}1\,\text{s}$. Eivät, välit menevät päällekkäin. ”Viittaa”: muutama yritys ei todista. |
| 16 | Mission Log entry | Tehtäväpäiväkirjan merkintä |
| 16 | What does your data show? Mean $\pm$ uncertainty with units, then “What we cannot conclude”. | Mitä aineistonne näyttää? Keskiarvo $\pm$ epävarmuus yksiköineen ja sitten ”What we cannot conclude”. |
| 16 | Your biggest source of error, and which way it pushes the result. | Suurin virhelähde ja mihin suuntaan se vaikuttaa tulokseen. |
| 16 | What will you test next, and what do you ask your partners? | Mitä testaatte seuraavaksi, ja mitä kysytte kumppaneilta? |
