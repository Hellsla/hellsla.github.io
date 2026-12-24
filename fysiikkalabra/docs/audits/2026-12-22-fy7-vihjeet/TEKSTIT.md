# 86.10: FY7:n numerotehtävien virhevihjeet, ehdotus opettajalle (2026-12-22, vaihe 1, vain docs)

**274 virhearvoa 202 numerotehtävään, 167 eri vihjetekstiä (fi, en, fi-easy).** Mitään sisältöä, sivua tai yhteistä tiedostoa ei ole muutettu. Vasta hyväksytyt vihjeet viedään tehtävien `mistakes`-kenttiin (sama muoto kuin PR #1750:ssä FY4:lle; toimii ilman virhemoottoria #1736).

## Näin luet

- Taulukko 1: tekstit. Sama teksti toistuu monessa tehtävässä, joten sen voi hyväksyä kerran.
- Taulukko 2: tehtävä, oikea vastaus, virhearvo ja tekstin tunnus. Vihje näkyy, kun opiskelija kirjoittaa virhearvon (tehtävän toleranssilla, yleensä ±2 %).

## Miten arvot on laskettu ja tarkistettu

- Virhearvot laskettiin koodilla tehtävän lähtöarvoista (kuvaajatehtävissä vastauksesta johtamalla, esim. unohtunut g). Samalla koodilla laskettu oikea arvo täsmää jokaisessa tehtävässä vastaukseen (toleranssin sisällä).
- Jokainen virhearvo ajettiin sivun oman tarkistuksen (`templates/virhe.js`, `flJudge`, ratkaisun näyttötarkkuus mukana) läpi: se hylätään, ei ”Oikein” eikä ”Lähellä”. Saman tehtävän eri tekstien hyväksymisalueet eivät mene päällekkäin.
- Poikkeus reunoilla: tehtävissä fy7-4-L1-08, fy7-10-L2-06, fy7-11-L1-01, fy7-11-L1-03 ja fy7-13-L2-03 virhearvo itse hylätään, mutta sen ±2 %:n alueen oikeaa vastausta lähin reuna antaa ”Lähellä” eikä vihjettä.
- Mukana vain virheet, joissa arvo syntyy yhdellä tunnistettavalla tavalla, tai teksti kattaa molemmat tavat. Vaihtoehtoisia laskureittejä ei voi käydä läpi tyhjentävästi.
- Ei mukana: laskin radiaaneilla, pelkät kymmenpotenssivirheet (sivun yleinen vihje tunnistaa ne), useimmat taulukko- ja kuvaajaluvut, joiden virhe olisi ollut arvaus, sekä koe- ja Sovella-tehtävät (ei katsottu; rajaus on oppituntien tehtäväsarjat).
- PR #1339 (FY7:n kuvavaihtoehdot) tarkistettu haarasta `claude/61-7-kuvavaihtoehdot-fy7`: se lisää monivalintoihin kuvat ja muuttaa kahta ratkaisutekstiä, ei tehtävien lukuja.
- Ei katselmointiagentteja eikä selaintestiä (vaihe 1).

## Taulukko 1: vihjetekstit

| Tunnus | fi | en | fi-easy |
|---|---|---|---|
| T001 | Käytit väärää komponenttia. Piirrä kolmio ja merkitse annettu kulma: onko kysytty sivu kulman viereinen vai vastainen? | You used the wrong component. Draw the triangle and mark the given angle: is the side asked for next to the angle or opposite it? | Käytit väärää komponenttia. Piirrä kolmio ja merkitse kulma. Onko kysytty sivu kulman vieressä vai vastapäätä? |
| T002 | Laskit suuruudet suoraan yhteen. Kentät ovat kohtisuorassa toisiaan vastaan: miten kohtisuorat vektorit lasketaan yhteen? | You added the magnitudes directly. The fields are perpendicular: how do you add perpendicular vectors? | Laskit luvut suoraan yhteen. Kentät ovat kohtisuorassa. Miten kohtisuorat vektorit lasketaan yhteen? |
| T003 | Jaoit kateetit väärin päin. Piirrä kolmio ja merkitse kysytty kulma: kumpi kenttä on sen vastainen kateetti? | You divided the legs the wrong way round. Draw the triangle and mark the angle asked for: which field is opposite to it? | Jaoit sivut väärin päin. Piirrä kolmio ja merkitse kysytty kulma. Kumpi kenttä on kulmaa vastapäätä? |
| T004 | Jätit yhden komponentin pois. Kenttävektorilla on kolme komponenttia. | You left out one component. The field vector has three components. | Unohdit yhden osan. Kentällä on kolme komponenttia. |
| T005 | Tämä on tehtävässä annettu virheellinen ratkaisu. Piirrä kolmio: kumpi kenttä on kulman vastainen kateetti? | This is the faulty solution given in the task. Draw the triangle: which field is opposite to the angle? | Tämä on tehtävän väärä ratkaisu. Piirrä kolmio. Kumpi kenttä on kulmaa vastapäätä? |
| T006 | Laskit kentät yhteen samansuuntaisina. Piirrä kenttäviivat: mihin suuntaan magneetin kenttä osoittaa sen sivulla? | You added the fields as if they pointed the same way. Draw the field lines: which way does the magnet's field point beside the magnet? | Laskit kentät yhteen samansuuntaisina. Piirrä kenttäviivat. Mihin magneetin kenttä osoittaa magneetin sivulla? |
| T007 | Käytit alkeisvarausta. Tarkista, kuinka suuri varaus alfahiukkasella on. | You used the elementary charge. Check how large the charge of an alpha particle is. | Käytit alkeisvarausta. Tarkista alfahiukkasen varaus. |
| T008 | Jätit kulman huomiotta. Voima riippuu siitä, missä kulmassa virta tai nopeus on kenttään nähden. | You left out the angle. The force depends on the angle between the current or velocity and the field. | Unohdit kulman. Voima riippuu siitä, missä kulmassa virta tai nopeus on kenttään nähden. |
| T009 | Käytit kosinia. Mieti, millä kulman arvolla voima on suurin ja millä nolla, ja valitse funktio sen mukaan. | You used the cosine. Think about the angle at which the force is largest and at which it is zero, and pick the function to match. | Käytit kosinia. Mieti, millä kulmalla voima on suurin ja millä nolla. Valitse funktio sen mukaan. |
| T010 | Laskit ajan, josta puuttuu 2π. Mikä matka elektronin on kuljettava yhden kierroksen aikana? | A factor of 2π is missing. What distance does the electron travel in one revolution? | Laskusta puuttuu 2π. Kuinka pitkän matkan elektroni kulkee yhdellä kierroksella? |
| T011 | Tarkista vauhti: kiihdytyksessä saatu liike-energia sisältää tekijän 1/2. | Check the speed: the kinetic energy gained in the acceleration contains the factor 1/2. | Tarkista nopeus. Liike-energian kaavassa on 1/2. |
| T012 | Käytit jännitettä sähkökentän voimakkuuden paikalla. Miten levyjen välinen sähkökenttä saadaan jännitteestä? | You used the voltage in place of the electric field strength. How do you get the field between the plates from the voltage? | Käytit jännitettä sähkökentän tilalla. Miten sähkökenttä saadaan jännitteestä? |
| T013 | Tarkista levyjen välimatkan yksikkö. | Check the unit of the distance between the plates. | Tarkista levyjen välimatkan yksikkö. |
| T014 | Et ottanut putoamiskiihtyvyyttä huomioon. Massa ei ole voima: miten paino lasketaan? | You did not use the acceleration due to gravity. Mass is not a force: how is weight calculated? | Unohdit putoamiskiihtyvyyden g. Massa ei ole voima. Miten paino lasketaan? |
| T015 | Tämä on säteiden erotus. Ionit kulkevat puoliympyrän: kuinka kaukana raosta osumakohta on? | This is the difference of the radii. The ions travel a semicircle: how far from the slit do they hit? | Tämä on säteiden ero. Ionit kulkevat puoliympyrän. Kuinka kaukana raosta ne osuvat? |
| T016 | Oletit, että ioneilla on sama vauhti. Ne kiihdytetään samalla jännitteellä: mikä niillä on silloin sama? | You assumed the ions have the same speed. They are accelerated through the same voltage: what is then the same for them? | Oletit saman nopeuden. Ionit kiihdytetään samalla jännitteellä. Mikä niillä on silloin sama? |
| T017 | Tarkista tekijä 2π. Kierrostaajuus ja kulmataajuus ovat eri suureita. | Check the factor 2π. The rotation frequency and the angular frequency are different quantities. | Tarkista 2π. Kierrostaajuus ja kulmataajuus ovat eri asioita. |
| T018 | Tarkista kierrosten määrä. Kuinka monta kertaa protoni ylittää raon yhden kierroksen aikana? | Check the number of revolutions. How many times does the proton cross the gap in one revolution? | Tarkista kierrosten määrä. Montako kertaa protoni ylittää raon yhdellä kierroksella? |
| T019 | Lausekkeesta puuttuu tekijä π. Tarkista suoran johtimen kentän kaava kaavakokoelmasta. | A factor of π is missing. Check the formula for the field of a straight wire in your formula book. | Laskusta puuttuu π. Tarkista suoran johtimen kentän kaava kaavakirjasta. |
| T020 | Et ottanut käämin pituutta huomioon. Käämin kenttä riippuu siitä, kuinka tiheässä kierrokset ovat. | You did not use the length of the coil. The field of a coil depends on how closely the turns are packed. | Et käyttänyt käämin pituutta. Käämin kenttä riippuu siitä, kuinka tiheässä kierrokset ovat. |
| T021 | Lausekkeesta puuttuu osa. Kirjoita suoran johtimen kentän kaava kokonaan ja ratkaise siitä etäisyys. | Part of the expression is missing. Write the whole formula for the field of a straight wire and solve it for the distance. | Kaavasta puuttuu osa. Kirjoita suoran johtimen kentän kaava kokonaan. Ratkaise siitä etäisyys. |
| T022 | Tarkista yhden kierroksen pituus. Se on ympyrän kehä: erota toisistaan säde ja halkaisija. | Check the length of one turn. It is the circumference of a circle: keep radius and diameter apart. | Tarkista yhden kierroksen pituus. Se on ympyrän kehä. Älä sekoita sädettä ja halkaisijaa. |
| T023 | Vähensit kentät toisistaan. Määritä oikean käden säännöllä kummankin johtimen kentän suunta puolivälissä: virrat ovat vastakkaiset. | You subtracted the fields. Use the right-hand rule to find the direction of each wire's field at the midpoint: the currents are opposite. | Vähensit kentät. Katso oikean käden säännöllä kummankin kentän suunta keskellä. Virrat ovat vastakkaiset. |
| T024 | Tarkista kaksi asiaa: kuinka kaukana puoliväli on kummastakin johtimesta ja että molempien johtimien kentät ovat mukana. | Check two things: how far the midpoint is from each wire, and that the fields of both wires are included. | Tarkista kaksi asiaa. Kuinka kaukana keskikohta on johtimesta? Ovatko molemmat kentät mukana? |
| T025 | Käytit johtimen kenttänä Maan kenttää sellaisenaan. Neula kääntyy vain 30°: mitä se kertoo kenttien suuruuksista? | You used the Earth's field as the field of the wire. The needle turns only 30°: what does that say about the sizes of the two fields? | Käytit Maan kenttää johtimen kenttänä. Neula kääntyy vain 30°. Mitä se kertoo kenttien koosta? |
| T026 | Tarkista trigonometrinen funktio. Kumpikin tunnettu ja kysytty kenttä on kolmion kateetti. | Check the trigonometric function. Both the known field and the unknown field are legs of the triangle. | Tarkista funktio. Molemmat kentät ovat suorakulmaisen kolmion kateetteja. |
| T027 | Tarkista yhden kierroksen pituus. Halkaisija ei ole sama kuin ympyrän kehä. | Check the length of one turn. The diameter is not the same as the circumference. | Tarkista yhden kierroksen pituus. Halkaisija ei ole kehän pituus. |
| T028 | Tarkista, kummasta johtimesta etäisyys on mitattu ja kumman johtimen lähellä nollakohdan pitäisi olla. | Check which wire the distance is measured from, and which wire the zero point should be closer to. | Tarkista, kummasta johtimesta mittasit. Kumman johtimen lähellä nollakohta on? |
| T029 | Puolivälissä kentät olisivat yhtä suuret vain, jos virrat olisivat yhtä suuret. | At the midpoint the fields would be equal only if the currents were equal. | Keskellä kentät ovat yhtä suuret vain, jos virrat ovat yhtä suuret. |
| T030 | Tarkista poikkipinta-ala. Virta kulkee vain metallissa, ei eristeessä. | Check the cross-sectional area. The current flows only in the metal, not in the insulation. | Tarkista poikkipinta-ala. Virta kulkee vain metallissa, ei eristeessä. |
| T031 | Tarkista käämin pituus. Mikä langan halkaisija määrää, kuinka paljon tilaa yksi kierros vie? | Check the length of the coil. Which diameter of the wire decides how much room one turn takes? | Tarkista käämin pituus. Kumpi halkaisija kertoo, kuinka paljon tilaa kierros vie? |
| T032 | Tarkista poikkipinta-ala: käytitkö säteen paikalla halkaisijaa? | Check the cross-sectional area: did you use the diameter in place of the radius? | Tarkista poikkipinta-ala. Käytitkö halkaisijaa säteen tilalla? |
| T033 | Voima ei pienene etäisyyden neliössä. Tarkista, miten suoran johtimen kenttä riippuu etäisyydestä. | The force does not fall off with the square of the distance. Check how the field of a straight wire depends on distance. | Voima ei riipu etäisyyden neliöstä. Tarkista, miten johtimen kenttä riippuu etäisyydestä. |
| T034 | Voima kasvoi, vaikka johtimet ovat nyt kauempana toisistaan. Tarkista riippuvuuden suunta. | Your force grew although the wires are now farther apart. Check which way the dependence goes. | Voima kasvoi, vaikka johtimet ovat kauempana. Tarkista, kumpaan suuntaan voima muuttuu. |
| T035 | Oletit, että voima on suoraan verrannollinen kulmaan. Millä tavalla voima riippuu kulmasta? | You assumed the force is proportional to the angle. How does the force depend on the angle? | Oletit, että voima kasvaa samassa suhteessa kulman kanssa. Miten voima riippuu kulmasta? |
| T036 | Tämä on voima. Kysytään kiihtyvyyttä: mikä laki yhdistää ne? | This is the force. The question asks for the acceleration: which law connects the two? | Tämä on voima. Kysytään kiihtyvyyttä. Mikä laki yhdistää ne? |
| T037 | Tämä on tehtävässä annettu virheellinen tulos. Kuinka pitkä osa johtimesta on magneettikentässä? | This is the faulty result given in the task. How long a part of the wire is inside the magnetic field? | Tämä on tehtävän väärä tulos. Kuinka pitkä osa johtimesta on kentässä? |
| T038 | Tarkista etumerkki. Mitä vastakkaissuuntaiset virrat tekevät toisilleen, ja miten tehtävä pyysi ilmoittamaan sen? | Check the sign. What do opposite currents do to each other, and how did the task ask you to show it? | Tarkista etumerkki. Mitä vastakkaiset virrat tekevät toisilleen? Miten tehtävä pyysi merkitsemään sen? |
| T039 | Tarkista, mikä Maan kentän komponentti aiheuttaa lankaan pystysuoran voiman. | Check which component of the Earth's field gives a vertical force on the wire. | Tarkista, mikä Maan kentän osa aiheuttaa lankaan pystysuoran voiman. |
| T040 | Johtimissa kulkee sama virta, joten virta esiintyy yhtälössä kahdesti. Mitä vielä pitää tehdä? | The same current flows in both wires, so it appears twice in the equation. What is still left to do? | Virta on kaavassa kaksi kertaa. Mitä pitää vielä tehdä? |
| T041 | Käytit sivun pituutta. Magneettivuossa tarvitaan silmukan pinta-ala. | You used the side length. Magnetic flux needs the area of the loop. | Käytit sivun pituutta. Magneettivuohon tarvitaan pinta-ala. |
| T042 | Laskit vain yhden kierroksen jännitteen. Käämissä kierrokset ovat sarjassa. | You found the voltage of one turn only. The turns of a coil are connected in series. | Laskit vain yhden kierroksen jännitteen. Käämissä kierrokset ovat sarjassa. |
| T043 | Tämä on vuon muutos koko käämille yhteensä. Kysytään yhden kierroksen vuon muutosta. | This is the flux change for the whole coil together. The question asks for one turn. | Tämä on koko käämin vuon muutos. Kysytään yhden kierroksen muutosta. |
| T044 | Suhde on väärin päin. Kasvaako vai pieneneekö jännite, kun kierroksia on enemmän? | The ratio is upside down. Does the voltage grow or shrink when there are more turns? | Suhde on väärin päin. Kasvaako jännite, kun kierroksia on enemmän? |
| T045 | Käytit vain yhtä pinta-alan arvoa. Induktiolaissa tarvitaan vuon muutos. | You used only one value of the area. The law of induction needs the change in flux. | Käytit vain yhtä pinta-alaa. Tarvitset vuon muutoksen. |
| T046 | Tämä on induktiojännite. Kysytään virtaa: mitä vielä tarvitaan? | This is the induced voltage. The question asks for the current: what else do you need? | Tämä on jännite. Kysytään virtaa. Mitä vielä tarvitaan? |
| T047 | Tarkista vauhdin yksikkö. | Check the unit of the speed. | Tarkista nopeuden yksikkö. |
| T048 | Tarkista vuon muutos. Puolen kierroksen jälkeen vuo ei ole nolla vaan sen suunta käämin läpi on kääntynyt. | Check the change in flux. After half a turn the flux is not zero: its direction through the coil has reversed. | Tarkista vuon muutos. Puolen kierroksen jälkeen vuo ei ole nolla. Sen suunta on kääntynyt. |
| T049 | Laskit pulssin alan suorakulmiona. Minkä muotoinen pulssi on? | You took the area of the pulse as a rectangle. What shape is the pulse? | Laskit alan suorakulmiona. Minkä muotoinen pulssi on? |
| T050 | Et ottanut kierrosten määrää huomioon. Kysytään yhden kierroksen läpi kulkevaa vuota. | You did not use the number of turns. The question asks for the flux through one turn. | Unohdit kierrosten määrän. Kysytään yhden kierroksen vuota. |
| T051 | Vähensit nopeudet ennen neliöön korottamista. Liike-energia riippuu nopeuden neliöstä: laske energiat erikseen. | You subtracted the speeds before squaring. Kinetic energy depends on speed squared: find the two energies separately. | Vähensit nopeudet ensin. Laske liike-energia alussa ja lopussa erikseen. |
| T052 | Tämä on vaunun liike-energia alussa. Onko vaunulla liike-energiaa vielä lopussa? | This is the car's kinetic energy at the start. Does the car still have kinetic energy at the end? | Tämä on liike-energia alussa. Liikkuuko vaunu vielä lopussa? |
| T053 | Tämä on induktiojännite. Kysytään virtaa: mitä resistanssista seuraa? | This is the induced voltage. The question asks for the current: how does the resistance come in? | Tämä on jännite. Kysytään virtaa. Mihin tarvitset resistanssia? |
| T054 | Tämä on lämpötilan nousu yhden pudotuksen jälkeen. Kuinka monta kertaa magneetti pudotetaan? | This is the temperature rise after one drop. How many times is the magnet dropped? | Tämä on yhden pudotuksen lämpeneminen. Montako kertaa magneetti pudotetaan? |
| T055 | Tämä on tehollisarvo. Kysytään huippuarvoa. | This is the rms value. The question asks for the peak value. | Tämä on tehollisarvo. Kysytään huippuarvoa. |
| T056 | Muunsit väärään suuntaan. Kumpi on sinimuotoisella vaihtojännitteellä ja -virralla suurempi, huippuarvo vai tehollisarvo? | You converted the wrong way. For a sinusoidal voltage or current, which is larger: the peak value or the rms value? | Muunsit väärään suuntaan. Kumpi on suurempi, huippuarvo vai tehollisarvo? |
| T057 | Kerroit jännitteen ja virran huippuarvot. Keskimääräinen teho lasketaan tehollisarvoista, ja ne on jo annettu. | You multiplied the peak values of voltage and current. The average power uses rms values, and those are already given. | Käytit huippuarvoja. Keskiteho lasketaan tehollisarvoista. Ne on jo annettu. |
| T058 | Tarkista pyörimistaajuuden yksikkö. Taajuus annettiin kierroksina minuutissa. | Check the unit of the rotation frequency. It was given in revolutions per minute. | Tarkista taajuuden yksikkö. Se annettiin kierroksina minuutissa. |
| T059 | Käytit tehollisarvoa huippuarvona. Induktiojännitteen kaava NBAω antaa huippuarvon. | You used the rms value as the peak value. The formula NBAω gives the peak value. | Käytit tehollisarvoa huippuarvona. Kaava NBAω antaa huippuarvon. |
| T060 | Tämä on huippuarvo. Kysytään tehollisarvoa. | This is the peak value. The question asks for the rms value. | Tämä on huippuarvo. Kysytään tehollisarvoa. |
| T061 | Tämä on tehtävässä annettu virheellinen ratkaisu. Onko verkkojännitteen 230 V huippuarvo vai tehollisarvo? | This is the faulty solution given in the task. Is the mains voltage 230 V a peak value or an rms value? | Tämä on tehtävän väärä ratkaisu. Onko 230 V huippuarvo vai tehollisarvo? |
| T062 | Tarkista sekä työnnön kesto että kierrosten määrä: kysytään koko käämin jännitettä, kun työntö kestää 0,50 s. | Check both the duration of the push and the number of turns: the question asks for the voltage of the whole coil when the push lasts 0.50 s. | Tarkista aika ja kierrosten määrä. Kysytään koko käämin jännitettä, kun työntö kestää 0,50 s. |
| T063 | Tarkista, mikä jännite on hetkellä t = 0, kun käämin taso on kohtisuorassa kenttää vastaan. Valitse funktio sen mukaan. | Check the voltage at t = 0, when the plane of the coil is perpendicular to the field. Choose the function to match. | Mikä jännite on alussa, kun käämi on kohtisuorassa kenttää vastaan? Valitse funktio sen mukaan. |
| T064 | Tämä on huippuarvo tai käyttää sitä sellaisenaan. Kysytty suure lasketaan tehollisarvoista. | This is the peak value, or uses it as it is. The quantity asked for is found from rms (effective) values. | Käytit huippuarvoa. Tässä tarvitaan tehollisarvoa. |
| T065 | Suhde on väärin päin. Kasvaako vai pieneneekö jännite, kun roottori hidastuu? | The ratio is upside down. Does the voltage grow or shrink when the rotor slows down? | Suhde on väärin päin. Kasvaako jännite, kun roottori hidastuu? |
| T066 | Tämä on teho pienemmällä pyörimistaajuudella. Vastauskenttään pyydettiin suuremman taajuuden tehoa. | This is the power at the lower rotation frequency. The answer box asks for the higher frequency. | Tämä on teho pienemmällä taajuudella. Kysytään suuremman taajuuden tehoa. |
| T067 | Muuntosuhde on väärin päin. Kummalla käämillä on enemmän kierroksia, ja kumpaan suuntaan jännite silloin muuttuu? | The turns ratio is upside down. Which coil has more turns, and which way does the voltage then change? | Muuntosuhde on väärin päin. Kummassa käämissä on enemmän kierroksia? Kumpi jännite on suurempi? |
| T068 | Virtojen suhde on väärin päin. Ideaalisessa muuntajassa teho säilyy: kummalla puolella virta on suurempi? | The current ratio is upside down. An ideal transformer conserves power: on which side is the current larger? | Virtojen suhde on väärin päin. Teho säilyy. Kummalla puolella virta on suurempi? |
| T069 | Laskit jännitehäviön johdossa. Kysytään tehoa: mitä vielä puuttuu? | You found the voltage drop along the line. The question asks for power: what is still missing? | Laskit jännitehäviön. Kysytään tehoa. Mitä vielä puuttuu? |
| T070 | Tämä on kolmivaiheinen johto. Tarkista, miten teho lasketaan pääjännitteestä ja vaiheen virrasta. | This is a three-phase line. Check how the power is found from the line voltage and the phase current. | Tämä on kolmivaiheinen johto. Tarkista tehon kaava. |
| T071 | Jännite 400 kV on pääjännite, ei vaihejännite. Tarkista kolmivaihetehon kaava. | The voltage 400 kV is the line voltage, not the phase voltage. Check the three-phase power formula. | 400 kV on pääjännite. Tarkista kolmivaihetehon kaava. |
| T072 | Häviöteho ei ole kääntäen verrannollinen jännitteeseen. Miten häviöteho riippuu virrasta? | The power loss is not inversely proportional to the voltage. How does the loss depend on the current? | Häviöteho ei puolitu. Miten häviöteho riippuu virrasta? |
| T073 | Häviö kasvoi, vaikka jännite nostettiin. Kasvaako vai pieneneekö virta, kun sama teho siirretään suuremmalla jännitteellä? | The loss grew although the voltage was raised. Does the current grow or shrink when the same power is sent at a higher voltage? | Häviö kasvoi. Kasvaako vai pieneneekö virta, kun jännite nousee? |
| T074 | Käytit siirtojännitettä johtimien jännitehäviönä. Mikä suure on sama koko johdossa? | You used the transmission voltage as the voltage drop over the wires. Which quantity is the same all along the line? | Käytit siirtojännitettä väärin. Se ei ole johdon jännitehäviö. Mikä on sama koko johdossa? |
| T075 | Tämä on tehtävässä annettu virheellinen päätelmä. Voiko muuntajasta saada enemmän tehoa kuin siihen syötetään? | This is the faulty reasoning given in the task. Can a transformer give out more power than is fed into it? | Tämä on tehtävän väärä päätelmä. Voiko muuntaja antaa enemmän tehoa kuin se saa? |
| T076 | Tarkista virta. Kolmivaiheisen johdon teho lasketaan annetulla yhtälöllä. | Check the current. The power of a three-phase line is given by the equation in the task. | Tarkista virta. Käytä tehtävän tehon kaavaa. |
| T077 | Laskit häviön yhdessä johtimessa. Kuinka monta vaihejohdinta johdossa on? | You found the loss in one conductor. How many phase conductors does the line have? | Laskit yhden johtimen häviön. Montako vaihejohdinta on? |
| T078 | Käytit generaattorin jännitettä. Millä jännitteellä sähkö kulkee johdossa? | You used the generator voltage. At what voltage does the electricity travel along the line? | Käytit generaattorin jännitettä. Millä jännitteellä sähkö kulkee johdossa? |
| T079 | Oletit, että siirrettävä teho on suoraan verrannollinen jännitteeseen. Miten häviön osuus riippuu tehosta ja jännitteestä? | You assumed the transmitted power is proportional to the voltage. How does the fraction lost depend on power and voltage? | Oletit, että teho kasvaa samassa suhteessa jännitteen kanssa. Miten häviön osuus riippuu tehosta ja jännitteestä? |
| T080 | Tämä on yhden vaihtoehdon häviöenergian arvo. Kysytään säästöä vaihtoehtojen välillä. | This is the value of the lost energy for one option. The question asks for the saving between the options. | Tämä on yhden vaihtoehdon häviön hinta. Kysytään säästöä. |
| T081 | Jaoit väärin päin. Kirjoita aaltoliikkeen perusyhtälö ja ratkaise siitä aallonpituus. | You divided the wrong way round. Write the wave equation and solve it for the wavelength. | Jaoit väärin päin. Kirjoita aaltoliikkeen perusyhtälö. Ratkaise aallonpituus. |
| T082 | Laskit edestakaisen matkan. Signaali kulkee vain yhteen suuntaan. | You used the there-and-back distance. The signal travels one way only. | Laskit matkan kahteen kertaan. Signaali kulkee vain yhteen suuntaan. |
| T083 | Sijoitit lämpötilan celsiusasteina. Wienin siirtymälaissa lämpötila on absoluuttinen lämpötila. | You put the temperature in degrees Celsius. Wien's displacement law uses the absolute temperature. | Käytit celsiusasteita. Wienin laissa lämpötila pitää antaa kelvineinä. |
| T084 | Laske huipun aallonpituus erikseen kummassakin lämpötilassa ja vertaa niitä. | Find the peak wavelength at each temperature separately and compare them. | Laske aallonpituus molemmissa lämpötiloissa erikseen. Vertaa niitä. |
| T085 | Tämä on tehtävässä annettu virheellinen ratkaisu. Missä yksikössä lämpötilan pitää olla Wienin laissa? | This is the faulty solution given in the task. In which unit must the temperature be in Wien's law? | Tämä on tehtävän väärä ratkaisu. Missä yksikössä lämpötilan pitää olla? |
| T086 | Käytit välin väärää päätä. Kumpi aallonpituus vastaa korkeinta lämpötilaa? | You used the wrong end of the range. Which wavelength corresponds to the highest temperature? | Käytit välin väärää päätä. Kumpi aallonpituus vastaa kuumempaa kappaletta? |
| T087 | Aika kattaa koko edestakaisen matkan. Kysytään etäisyyttä yhteen suuntaan. | The time covers the whole trip there and back. The question asks for the one-way distance. | Aika on edestakaisen matkan aika. Kysytään matkaa yhteen suuntaan. |
| T088 | Tarkista tuloksen suuruus. Valo etenee aineessa hitaammin kuin tyhjiössä, ja aineen taitekerroin on vähintään 1. | Check the size of your result. Light travels more slowly in a material than in a vacuum, and a refractive index is at least 1. | Tarkista tulos. Valo kulkee aineessa hitaammin kuin tyhjiössä. Taitekerroin on vähintään 1. |
| T089 | Kerroit taitekertoimella. Kulkeeko valo aineessa nopeammin vai hitaammin kuin tyhjiössä? | You multiplied by the refractive index. Does light travel faster or slower in a material than in a vacuum? | Kerroit taitekertoimella. Kulkeeko valo aineessa nopeammin vai hitaammin kuin tyhjiössä? |
| T090 | Tämä on säteiden välinen kulma. Mistä viivasta tulokulma mitataan, ja miten heijastuskulma liittyy siihen? | This is the angle between the two rays. From which line is the angle of incidence measured, and how does the angle of reflection relate to it? | Tämä on säteiden välinen kulma. Mistä tulokulma mitataan? |
| T091 | Käytit kulmaa, joka on mitattu pinnasta. Taittumis- ja heijastuslaissa kulmat mitataan pinnan normaalista. | You used an angle measured from the surface. In the laws of reflection and refraction, angles are measured from the normal. | Käytit pinnasta mitattua kulmaa. Kulma mitataan pinnan normaalista eli kohtisuorasta viivasta. |
| T092 | Laskit taitekertoimella suoraan kulmista. Taittumislaissa verrannolliset ovat kulmien sinit, eivät itse kulmat. | You used the refractive index directly on the angles. In the law of refraction it is the sines of the angles that are proportional, not the angles. | Laskit suoraan kulmilla. Taittumislaissa käytetään kulmien sinejä, ei itse kulmia. |
| T093 | Taitekerroin on suhteessa väärin päin. Tarkista, kumpi aine on optisesti tiheämpää ja kääntyykö säde normaaliin päin vai siitä poispäin. | The ratio of refractive indices is the wrong way round. Check which material is optically denser and whether the ray bends towards the normal or away from it. | Taitekertoimet ovat väärin päin. Kumpi aine on optisesti tiheämpää? Taittuuko säde normaalia kohti vai siitä poispäin? |
| T094 | Kerroit taitekertoimella. Taajuus ei muutu rajapinnassa, mutta nopeus pienenee: miten aallonpituuden käy? | You multiplied by the refractive index. The frequency does not change at the boundary but the speed drops: what happens to the wavelength? | Kerroit taitekertoimella. Taajuus ei muutu, mutta nopeus pienenee. Mitä aallonpituudelle tapahtuu? |
| T095 | Ilmoitit kulman pinnasta mitattuna. Tehtävä kysyy kulmaa normaaliin nähden. | You gave the angle measured from the surface. The task asks for the angle to the normal. | Annoit kulman pinnasta. Kysytään kulmaa normaalista. |
| T096 | Tämä on muovin taitekerroin. Kysytään valon nopeutta muovissa. | This is the refractive index of the plastic. The question asks for the speed of light in it. | Tämä on taitekerroin. Kysytään valon nopeutta muovissa. |
| T097 | Tämä on koko kulkuaika lasissa. Kysytään, kuinka paljon kauemmin kuin ilmassa. | This is the whole travel time in the glass. The question asks how much longer than in air. | Tämä on koko aika lasissa. Kysytään, kuinka paljon kauemmin kuin ilmassa. |
| T098 | Tämä on tehtävässä annettu virheellinen ratkaisu. Mitkä suureet taittumislaissa ovat verrannollisia? | This is the faulty solution given in the task. Which quantities are proportional in the law of refraction? | Tämä on tehtävän väärä ratkaisu. Mitä suureita taittumislaissa verrataan? |
| T099 | Tämä on suurimman ja pienimmän arvon koko erotus. Miten tehtävä pyytää arvioimaan epävarmuuden? | This is the whole difference between the largest and smallest values. How does the task ask you to estimate the uncertainty? | Tämä on koko erotus. Miten tehtävä pyytää laskemaan epävarmuuden? |
| T100 | Toisen peilin normaali on eri suuntaan kuin ensimmäisen. Piirrä säde ja molemmat normaalit. | The normal of the second mirror points in a different direction from the first. Draw the ray and both normals. | Toisen peilin normaali on eri suuntaan. Piirrä säde ja molemmat normaalit. |
| T101 | Tämä on säteen kulma vedessä. Mitä säteelle tapahtuu pinnassa? | This is the angle of the ray in the water. What happens to the ray at the surface? | Tämä on kulma vedessä. Mitä säteelle tapahtuu pinnassa? |
| T102 | Nopeudet ovat taittumislaissa väärin päin. Taittuuko hidastuva säde normaaliin päin vai siitä poispäin? | The speeds are the wrong way round in the law of refraction. Does a ray that slows down bend towards the normal or away from it? | Nopeudet ovat väärin päin. Taittuuko hidastuva säde normaalia kohti vai poispäin? |
| T103 | Säde siirtyy sivusuunnassa myös lasilevyssä. | The ray also moves sideways inside the glass plate. | Säde siirtyy sivulle myös lasilevyssä. |
| T104 | Säde taittuu rajapinnoissa. Käytä kummassakin kerroksessa sen omaa kulmaa. | The ray refracts at the boundaries. Use each layer's own angle. | Säde taittuu rajapinnoissa. Käytä kummassakin kerroksessa sen omaa kulmaa. |
| T105 | Laskit kulmat yhteen, mutta yksi vaihe puuttuu: miten prisman huippukulma vaikuttaa poikkeamaan? | You added the angles, but one step is missing: how does the apex angle of the prism affect the deviation? | Yksi vaihe puuttuu. Miten prisman huippukulma vaikuttaa poikkeamaan? |
| T106 | Tämä on säteen kääntymiskulma. Kysytään kulmaa vastapisteen suunnasta. | This is the angle through which the ray has turned. The question asks for the angle from the antisolar point. | Tämä on säteen kääntymiskulma. Kysytään kulmaa vastapisteestä. |
| T107 | Piirrä tilanne: vastapiste on horisontin alapuolella. Lisätäänkö vai vähennetäänkö sen syvyys? | Draw the situation: the antisolar point is below the horizon. Is its depth added or subtracted? | Piirrä kuva. Vastapiste on horisontin alapuolella. Lisätäänkö vai vähennetäänkö tämä kulma? |
| T108 | Tämä on yhden värin koko kulkuaika. Kysytään värien saapumisaikojen eroa. | This is the whole travel time of one colour. The question asks for the difference between the arrival times. | Tämä on yhden värin koko aika. Kysytään aikojen eroa. |
| T109 | Tämä on taitekulma ensimmäisessä pinnassa. Toisen pinnan normaali on eri suuntaan: piirrä prisma ja normaalit. | This is the angle of refraction at the first face. The normal of the second face points elsewhere: draw the prism and the normals. | Tämä on ensimmäisen pinnan taitekulma. Toisen pinnan normaali on eri suuntaan. Piirrä kuva. |
| T110 | Tämä on kaaren kulma vastapisteestä. Missä vastapiste on, kun Aurinko on horisontin yläpuolella? | This is the angle of the bow from the antisolar point. Where is the antisolar point when the Sun is above the horizon? | Tämä on kaaren kulma vastapisteestä. Missä vastapiste on? |
| T111 | Piirrä tilanne: onko vastapiste horisontin ylä- vai alapuolella? | Draw the situation: is the antisolar point above or below the horizon? | Piirrä kuva. Onko vastapiste horisontin yllä vai alla? |
| T112 | Saamasi kulma on mitattu pinnasta tai laskettu väärällä funktiolla. Kirjoita taittumislaki rajatilanteessa: mikä on silloin taitekulma? | Your angle is measured from the surface or found with the wrong function. Write the law of refraction for the limiting case: what is the angle of refraction then? | Kulma on mitattu pinnasta tai funktio on väärä. Kirjoita taittumislaki rajakulmalle. Mikä taitekulma on silloin? |
| T113 | Käytit toisena aineena ilmaa. Mihin aineeseen valo on tässä menossa? | You used air as the second material. Which material is the light entering here? | Käytit ilmaa. Mihin aineeseen valo tässä menee? |
| T114 | Käytit valon nopeutta tyhjiössä. Kuidun lasissa valo etenee hitaammin. | You used the speed of light in a vacuum. Light travels more slowly in the glass of the fibre. | Käytit valon nopeutta tyhjiössä. Lasissa valo kulkee hitaammin. |
| T115 | Käytit kosinia. Kirjoita taittumislaki rajakulmalle: mitkä kulmat siinä esiintyvät? | You used the cosine. Write the law of refraction at the critical angle: which angles appear in it? | Käytit kosinia. Kirjoita taittumislaki rajakulmalle. Mitä kulmia siinä on? |
| T116 | Tulos on suurempi kuin valon nopeus tyhjiössä. Tarkista, miten rajakulma ja taitekerroin liittyvät toisiinsa. | Your result is faster than light in a vacuum. Check how the critical angle and the refractive index are related. | Tulos on suurempi kuin valon nopeus tyhjiössä. Tarkista, miten rajakulma ja taitekerroin liittyvät. |
| T117 | Tarkista trigonometrinen funktio. Syvyys ja ympyrän säde ovat kolmion kateetit. | Check the trigonometric function. The depth and the radius of the circle are the legs of the triangle. | Tarkista funktio. Syvyys ja säde ovat kolmion kateetit. |
| T118 | Tämä on ympyrän halkaisija. Kysytään sädettä. | This is the diameter of the circle. The question asks for the radius. | Tämä on halkaisija. Kysytään sädettä. |
| T119 | Tämä on siksak-valon koko kulkuaika. Kysytään eroa akselin suuntaiseen valoon. | This is the whole travel time of the zigzag light. The question asks for the difference from the light along the axis. | Tämä on siksak-valon koko aika. Kysytään eroa suoraan kulkevaan valoon. |
| T120 | Tarkista ytimen säde a. Tehtävässä annetaan halkaisija. | Check the core radius a. The task gives the diameter. | Tarkista ytimen säde a. Tehtävässä on annettu halkaisija. |
| T121 | Käytit väärää funktiota. Hilayhtälössä kulma mitataan keskimaksimin suunnasta: mikä funktio siinä on? | You used the wrong function. In the grating equation the angle is measured from the central maximum: which function does it contain? | Käytit väärää funktiota. Mikä funktio hilayhtälössä on? |
| T122 | Tarkista kertaluku k. Se kuuluu hilayhtälöön mukaan. | Check the order k. It belongs in the grating equation. | Tarkista kertaluku k. Se kuuluu hilayhtälöön. |
| T123 | Käytit kosinia. Tarkista hilayhtälö. | You used the cosine. Check the grating equation. | Käytit kosinia. Tarkista hilayhtälö. |
| T124 | Ratkaisit hilavakion väärin. Tässä kulmassa hilavakion on oltava suurempi kuin aallonpituus. | You solved for the grating spacing wrongly. At this angle the spacing must be larger than the wavelength. | Ratkaisit hilavakion väärin. Hilavakio on suurempi kuin aallonpituus. |
| T125 | Kertaluku on kokonaisluku, ja sinin arvo voi olla enintään 1. Kumpaan suuntaan pyöristetään? | The order is a whole number and a sine is at most 1. Which way must you round? | Kertaluku on kokonaisluku. Sini on enintään 1. Kumpaan suuntaan pyöristät? |
| T126 | Tämä on kaikkien maksimien lukumäärä. Kysytään suurinta kertalukua. | This is the number of all the maxima. The question asks for the highest order. | Tämä on kaikkien maksimien määrä. Kysytään suurinta kertalukua. |
| T127 | Tämä on suurin kertaluku. Maksimeja on keskimaksimin molemmin puolin. | This is the highest order. There are maxima on both sides of the central one. | Tämä on suurin kertaluku. Pisteitä on keskikohdan molemmin puolin. |
| T128 | Tarkista etäisyys x. Annettu väli on maksimista k = −1 maksimiin k = 1. | Check the distance x. The given distance runs from the maximum k = −1 to the maximum k = 1. | Tarkista etäisyys x. Annettu väli on kahden sivumaksimin välinen. |
| T129 | Käytit sinin paikalla tangenttia. Laske ensin kulma etäisyyksistä. | You used the tangent in place of the sine. Find the angle from the distances first. | Käytit tangenttia sinin tilalla. Laske ensin kulma. |
| T130 | Tämä on spektrin yhden reunan etäisyys keskimaksimista. Kysytään spektrin leveyttä. | This is the distance of one edge of the spectrum from the central maximum. The question asks for the width of the spectrum. | Tämä on yhden reunan etäisyys keskeltä. Kysytään spektrin leveyttä. |
| T131 | Suhde on väärin päin. Kummalla kertaluvulla aallonpituuden on oltava pienempi, jotta suunta on sama? | The ratio is upside down. For which order must the wavelength be smaller so that the direction is the same? | Suhde on väärin päin. Kummalla kertaluvulla aallonpituus on pienempi? |
| T132 | Tarkista etäisyys x. Annettu väli on maksimista toiseen reiän yli. | Check the distance x. The given distance runs from one maximum to the other across the hole. | Tarkista etäisyys x. Annettu väli on maksimista toiseen. |
| T133 | Et ottanut kalvon taitekerrointa huomioon. Aallon aallonpituus ja optinen matka ovat aineessa erilaiset kuin ilmassa. | You did not use the refractive index of the film. The wavelength and the optical path differ inside a material from those in air. | Unohdit kalvon taitekertoimen. Aineessa aallonpituus ja optinen matka ovat erilaiset kuin ilmassa. |
| T134 | Aalto, joka heijastuu takapinnasta, kulkee kalvon läpi kahdesti. | The wave reflected from the back surface crosses the film twice. | Takapinnasta heijastuva aalto kulkee kalvon läpi kaksi kertaa. |
| T135 | Tarkista interferenssiehto. Mieti, kummassa pinnassa heijastuva aalto kääntyy ja kuinka monta aallonpituuden osaa matkaeron pitää olla. | Check the interference condition. Think about at which surface the reflected wave is inverted and what fraction of a wavelength the path difference must be. | Tarkista interferenssiehto. Missä pinnassa heijastuva aalto kääntyy? Kuinka suuri matkaero tarvitaan? |
| T136 | Tämä on ohuin mahdollinen pinnoite. Kysytään toiseksi ohuinta. | This is the thinnest possible coating. The question asks for the second thinnest. | Tämä on ohuin pinnoite. Kysytään toiseksi ohuinta. |
| T137 | Tämä on oppilaan päättelyn arvo. Kääntyykö aalto heijastuessaan jommassakummassa pinnassa? | This is the value from the student's reasoning. Is the wave inverted on reflection at either surface? | Tämä on oppilaan arvo. Kääntyykö aalto jommassakummassa pinnassa? |
| T138 | Tämä on ensimmäisen tumman raidan kohta. Ylintä mustaa aluetta ei lasketa raidaksi. | This is where the first dark stripe is. The black region at the top does not count as a stripe. | Tämä on ensimmäinen tumma raita. Ylintä mustaa aluetta ei lasketa. |
| T139 | Tämä on kirkkaan raidan kohta. Tarkista tumman raidan ehto. | This is where a bright stripe is. Check the condition for a dark stripe. | Tämä on kirkas raita. Tarkista tumman raidan ehto. |
| T140 | Tarkista, kuinka paljon ilmakerros paksunee raidasta seuraavaan. Valo kulkee kerroksen läpi kahdesti. | Check how much the air layer thickens from one stripe to the next. The light crosses the layer twice. | Tarkista, kuinka paljon ilmakerros paksunee raitojen välillä. Valo kulkee kerroksen läpi kaksi kertaa. |
| T141 | Polarisoimaton valo heikkenee jo ensimmäisessä polarisaattorissa. Paljonko siitä pääsee läpi? | Unpolarised light is already weakened by the first polariser. How much of it gets through? | Polarisoimaton valo heikkenee jo ensimmäisessä polarisaattorissa. Kuinka paljon siitä pääsee läpi? |
| T142 | Kosinia ei ole korotettu toiseen potenssiin. Malusin laki koskee intensiteettiä, ei sähkökentän amplitudia. | The cosine is not squared. Malus's law is about intensity, not the amplitude of the electric field. | Kosinia ei ole korotettu toiseen. Malusin laki koskee intensiteettiä. |
| T143 | Käytit siniä. Mieti, paljonko valoa pääsee läpi, kun suunnat ovat samat: millä funktiolla se toteutuu? | You used the sine. Think about how much light gets through when the directions coincide: which function gives that? | Käytit siniä. Mieti, mitä tapahtuu, kun suunnat ovat samat. Millä funktiolla valo pääsee silloin läpi? |
| T144 | Tämä kulma on mitattu pinnasta tai suhde on väärin päin. Kirjoita Brewsterin laki ja tarkista, mistä aineesta valo tulee. | This angle is measured from the surface, or the ratio is inverted. Write Brewster's law and check which material the light comes from. | Kulma on mitattu pinnasta tai suhde on väärin päin. Kirjoita Brewsterin laki. Mistä aineesta valo tulee? |
| T145 | Tämä on laskettu kokonaisheijastuksen rajakulman kaavalla. Brewsterin kulma on eri ilmiö: mikä trigonometrinen funktio sen laissa on? | This was found with the formula for the critical angle of total internal reflection. Brewster's angle is a different effect: which trigonometric function is in its law? | Tämä on laskettu rajakulman kaavalla. Brewsterin kulma on eri asia. Mikä funktio Brewsterin laissa on? |
| T146 | Malusin laissa kosini on toisessa potenssissa. Mitä siitä seuraa kulmaa ratkaistaessa? | In Malus's law the cosine is squared. What does that mean when you solve for the angle? | Malusin laissa kosini on toisessa potenssissa. Mitä pitää tehdä, kun ratkaiset kulman? |
| T147 | Tarkista Brewsterin lain funktio. Aineen taitekerroin on vähintään 1. | Check the function in Brewster's law. A refractive index is at least 1. | Tarkista Brewsterin lain funktio. Taitekerroin on vähintään 1. |
| T148 | Tämä on Brewsterin kulma eli tulokulma. Kysytään taittuneen säteen kulmaa lasissa. | This is Brewster's angle, the angle of incidence. The question asks for the angle of the refracted ray in the glass. | Tämä on tulokulma. Kysytään taittuneen säteen kulmaa lasissa. |
| T149 | Tämä on opiskelijan virheellinen tulos. Kumpi taitekerroin kuuluu Brewsterin laissa osoittajaan? | This is the student's faulty result. Which refractive index goes in the numerator in Brewster's law? | Tämä on opiskelijan väärä tulos. Kumpi taitekerroin on jaettavana? |
| T150 | Tarkista, kummasta aineesta valo tulee pintaan. | Check which material the light comes from when it meets the surface. | Tarkista, kummasta aineesta valo tulee pintaan. |
| T151 | Taustavalo ei kulje kalvon läpi samalla tavalla. Erota se ennen Malusin lakia. | The background light does not follow Malus's law. Separate it out before using the law. | Taustavalo ei muutu kalvon mukana. Erota se ensin. |
| T152 | Vertaa läpi päässyttä valoa alkuperäiseen polarisoimattomaan intensiteettiin, ei ensimmäisen polarisaattorin jälkeiseen. | Compare the transmitted light with the original unpolarised intensity, not with the intensity after the first polariser. | Vertaa alkuperäiseen polarisoimattomaan valoon. |
| T153 | Tarkista kulma. Missä suunnassa vedestä heijastunut valo on polarisoitunut, ja mikä on sen ja lasien läpäisysuunnan välinen kulma? | Check the angle. In which direction is light reflected from water polarised, and what angle does it make with the transmission axis of the glasses? | Tarkista kulma. Mihin suuntaan heijastunut valo on polarisoitunut? |
| T154 | Käytit desibelikaavassa kerrointa 20. Se koskee amplitudeja: mikä kerroin kuuluu tehojen suhteelle? | You used the factor 20 in the decibel formula. It applies to amplitudes: which factor goes with a ratio of powers? | Käytit desibelikaavassa lukua 20. Mikä luku kuuluu, kun verrataan tehoja? |
| T155 | Käytit luonnollista logaritmia. Desibeliasteikko käyttää kymmenkantaista logaritmia. | You used the natural logarithm. The decibel scale uses the base-10 logarithm. | Käytit luonnollista logaritmia. Desibeleissä käytetään 10-kantaista. |
| T156 | Laskit jännitteen silmukassa. Kysytään tehoa: miten teho riippuu virrasta? | You found the voltage around the loop. The question asks for power: how does power depend on current? | Laskit jännitteen. Kysytään tehoa. Miten teho riippuu virrasta? |
| T157 | Suhde on väärin päin. Voiko hyötysuhde olla yli 100 %? | The ratio is upside down. Can an efficiency be more than 100%? | Suhde on väärin päin. Voiko hyötysuhde olla yli 100 %? |
| T158 | Tämä on häviöiden osuus. Kysytään hyötysuhdetta. | This is the share that is lost. The question asks for the efficiency. | Tämä on häviön osuus. Kysytään hyötysuhdetta. |
| T159 | Kaikki sähköteho ei siirry veteen. | Not all of the electrical power goes into the water. | Kaikki teho ei mene veteen. |
| T160 | Hyötysuhde on väärin päin. Pidentääkö vai lyhentääkö hukkateho lämmitysaikaa? | The efficiency is used the wrong way round. Does the lost power make the heating take longer or shorter? | Hyötysuhde on väärin päin. Kestääkö lämmitys häviöiden takia kauemmin? |
| T161 | Tämä on yhden päivän ero. Kysytään koko vuotta kilowattitunteina. | This is the difference for one day. The question asks for a whole year in kilowatt-hours. | Tämä on yhden päivän ero. Kysytään koko vuoden eroa kilowattitunteina. |
| T162 | Tämä on tehtävässä annettu virheellinen päätelmä. Desibeli on logaritminen asteikko. | This is the faulty reasoning given in the task. The decibel is a logarithmic scale. | Tämä on väärä päätelmä. Desibeli on logaritminen asteikko. |
| T163 | Myös liitokset vaimentavat valoa. Paljonko vaimennusta jää itse kuidulle? | The joints attenuate the light too. How much attenuation is left for the fibre itself? | Liitokset vaimentavat myös. Paljonko vaimennusta jää kuidulle? |
| T164 | Oletit, että teho on suoraan verrannollinen taajuuteen. Miten induktiojännite ja teho riippuvat taajuudesta? | You assumed the power is proportional to the frequency. How do the induced voltage and the power depend on frequency? | Oletit, että teho kasvaa samassa suhteessa taajuuden kanssa. Miten jännite ja teho riippuvat taajuudesta? |
| T165 | Jaoit kateetit väärin päin. Piirrä kolmio ja merkitse kysytty kulma: kumpi etäisyys on sen vastainen kateetti? | You divided the legs the wrong way round. Draw the triangle and mark the angle asked for: which distance is opposite to it? | Jaoit sivut väärin päin. Piirrä kolmio ja merkitse kysytty kulma. Kumpi etäisyys on kulmaa vastapäätä? |
| T166 | Kateettien suhde on väärin päin. Piirrä kolmio ja merkitse annettu kulma: kumpi kenttä on sen vastainen kateetti? | The ratio of the legs is the wrong way round. Draw the triangle and mark the given angle: which field is opposite to it? | Sivujen suhde on väärin päin. Piirrä kolmio ja merkitse annettu kulma. Kumpi kenttä on kulmaa vastapäätä? |
| T167 | Käytit väärää trigonometrista funktiota. Piirrä kolmio ja merkitse annettu kulma: mikä kolmion sivu on pystykomponentti ja mikä kysytty kenttä? | You used the wrong trigonometric function. Draw the triangle and mark the given angle: which side is the vertical component and which is the field asked for? | Käytit väärää funktiota. Piirrä kolmio ja merkitse kulma. Mikä sivu on pystykomponentti ja mikä on kysytty kenttä? |

## Taulukko 2: tehtävät ja virhearvot


### fy7-1

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-1-L1-02 | Kuinka suuri on kentän vaakakomponentti mikrotesloina? | 13,7 µT | 51,19 µT → T001 |
| fy7-1-L1-03 | Kuinka suuri on vaakasuora kokonaiskenttä mikrotesloina? | 50 µT | 62 µT → T002 |
| fy7-1-L1-08 | Kuinka suuri on kentän pystykomponentti mikrotesloina? | 51,4 µT | 12,82 µT → T001 |
| fy7-1-L2-01 | Kuinka monta astetta pohjoisesta itään kompassin neula kääntyy? | 60,8° | 29,25° → T003 |
| fy7-1-L2-02 | Kuinka suuri on Maan magneettikentän magneettivuon tiheys mikrotesloina? | 49,7 µT | 65 µT → T002<br>13 µT → T004 |
| fy7-1-L2-03 | Kuinka suuri on kentän magneettivuon tiheys mikrotesloina? | 53,4 µT | 231,2 µT → T167 |
| fy7-1-L2-07 | Opiskelija laskee neulan kääntymiskulman kateetit väärin päin. Laske oikea kulma. | 65° | 25,02° → T005 |
| fy7-1-L2-08 | Anna vastauskenttään neulan kääntymiskulma asteina. | 53,1° | 36,87° → T003 |
| fy7-1-L3-01 | Mihin suuntaan kompassin neulan pohjoispää osoittaa? | −11 µT | 39 µT → T006 |

### fy7-2

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-2-L1-04 | Kuinka suuren liike-energian se saa? | 4,8 10⁻¹⁶ J | 2,403 10⁻¹⁶ J → T007 |
| fy7-2-L1-05 | Kuinka suuri magneettinen voima protoniin vaikuttaa? | 1,6 10⁻¹³ N | 3,204 10⁻¹³ N → T008<br>2,775 10⁻¹³ N → T009 |
| fy7-2-L1-08 | Kuinka kauan elektronilta kuluu yhteen täyteen kierrokseen? | 1,8 ns | 0,2843 ns → T010 |
| fy7-2-L2-01 | Kuinka suuri on protonin ympyräradan säde? | 6,5 cm | 4,57 cm → T011 |
| fy7-2-L2-03 | Millä vauhdilla ionit kulkevat valitsimen läpi suoraan? | 200 km/s | 4 km/s → T012<br>2 km/s → T013 |
| fy7-2-L2-04 | Kuinka suurella vauhdilla protonin pitäisi liikkua kohtisuoraan Maan kenttää vastaan, jotta siihen vaikuttava magneettinen voima olisi yhtä suuri kuin sen paino? | 2 mm/s | 0,2089 mm/s → T014 |
| fy7-2-L3-01 | Kuinka kaukana toisistaan ovat hiili-12- ja hiili-14-ionien osumakohdat ilmaisimella? | 4 cm | 2,003 cm → T015<br>8,333 cm → T016 |
| fy7-2-L3-02 | Anna vastaus megahertseinä. | 22,9 MHz | 143,6 MHz → T017 |
| fy7-2-L3-05 | b) Montako kertaa protoni on ylittänyt raon ja montako kierrosta se on kiertänyt? | 1,05 µs | 2,094 µs → T018 |

### fy7-3

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-3-L1-01 | Kuinka suuri on magneettivuon tiheys $3{,}0\,\text{cm}$:n etäisyydellä johtimesta? | 80 µT | 251,3 µT → T019 |
| fy7-3-L1-02 | Kuinka suuri on magneettivuon tiheys käämin keskellä? | 3 mT | 0,754 mT → T020 |
| fy7-3-L1-03 | Kuinka suuri on tämän johtimen magneettivuon tiheys maanpinnalla $16\,\text{m}$ johtimen alapuolella? | 10 µT | 31,42 µT → T019 |
| fy7-3-L1-04 | Kuinka suuri on tämän johtimen magneettivuon tiheys $5{,}0\,\text{mm}$:n etäisyydellä siitä, kun toisen johtimen vaikutusta ei oteta huomioon? | 0,1 mT | 0,3142 mT → T019 |
| fy7-3-L1-05 | Kuinka suuri on magneettivuon tiheys käämin keskellä? | 1 mT | 0,1508 mT → T020 |
| fy7-3-L2-01 | Kuinka suuri virta käämissä on kuljettava? | 4 A | 13,26 A → T020 |
| fy7-3-L2-02 | Kuinka kaukana johtimesta sen magneettivuon tiheys on yhtä suuri kuin Maan magneettikentän vaakakomponentti $14\,\mu\text{T}$? | 8,6 cm | 53,86 cm → T021 |
| fy7-3-L2-03 | Kuinka suuri on magneettivuon tiheys käämin keskellä, kun siinä kulkee virta $2{,}0\,\text{A}$? | 2,5 mT | 1,25 mT → T022<br>5 mT → T022 |
| fy7-3-L2-04 | Kuinka suuri on magneettivuon tiheys johtimien puolivälissä? | 80 µT | 0 µT → T023<br>40 µT → T024 |
| fy7-3-L3-01 | Kuinka suuri virta johtimessa kulkee? | 2 A | 6,062 A → T166<br>3,5 A → T025<br>1,75 A → T026 |
| fy7-3-L3-02 | Magneettikuvauslaitteen suprajohtava käämi tuottaa sisälleen magneettikentän $1{,}5\,\text{T}$. | 15 km | 4,775 km → T027<br>30 km → T022 |
| fy7-3-L3-03 | Missä kohdassa johtimien välissä niiden yhteinen magneettikenttä on nolla? | 4 cm | 6 cm → T028<br>5 cm → T029 |
| fy7-3-L3-05 | Kasvaako kenttä, pieneneekö se vai pysyykö se ennallaan? | 5,3 mT | 6,386 mT → T030<br>5,806 mT → T031<br>21,11 mT → T032 |

### fy7-4

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-4-L1-02 | Kuinka suuri voima johdinosaan kohdistuu? | 0,19 N | 0,3 N → T008<br>0,2298 N → T009 |
| fy7-4-L1-04 | Kuinka suuri voima Maan magneettikenttä kohdistaa johdinosaan? | 1 N | 0,2922 N → T009 |
| fy7-4-L1-07 | Kuinka suuri voima samaan osaan kohdistuu, kun johtimien etäisyys kasvatetaan $8{,}0\,\text{cm}$:iin ja virrat pysyvät samoina? | 0,3 N | 0,15 N → T033<br>1,2 N → T034 |
| fy7-4-L1-08 | Kuinka suuri voima johdinosaan kohdistuu nyt? | 0,094 N | 0,1 N → T035 |
| fy7-4-L2-01 | Kuinka suuri voima johtimeen kohdistuu toisen johtimen magneettikentässä? | 3,2 mN | 10,05 mN → T019 |
| fy7-4-L2-02 | Määritä magneettivuon tiheys napojen välissä. | 0,074 T | 0,007543 T → T014 |
| fy7-4-L2-03 | Kuinka suuri on johtimen ja kentän välinen kulma? | 30° | 60° → T009 |
| fy7-4-L2-04 | Kuinka suuri on tangon kiihtyvyys, kun kitka jätetään huomiotta? | 18 m/s² | 0,36 m/s² → T036 |
| fy7-4-L2-05 | Opiskelijat mittasivat virtavaa'alla magneetin napojen välisen magneettivuon tiheyden. | 0,085 T | 0,008665 T → T014 |
| fy7-4-L2-06 | Opiskelija mittasi virtavaa'alla magneetin napojen välisen magneettivuon tiheyden. | 0,041 T | 0,0169 T → T037<br>0,004133 T → T014 |
| fy7-4-L3-01 | Kuinka suuri virran on oltava, jotta langat jäävät löysiksi eli magneettinen voima kannattelee koko tangon painon? | 2,4 A | 0,24 A → T014 |
| fy7-4-L3-02 | Kuinka suuri voima kohdistuu kiskon $1{,}0\,\text{m}$:n pituiseen osaan, ja vetävätkö kiskot toisiaan puoleensa vai hylkivätkö ne toisiaan? | −270 N | 266,7 N → T038 |
| fy7-4-L3-03 | Kuinka suuri virta langassa pitäisi kulkea, jotta Maan magneettikenttä kannattelisi langan painon? | 1,8 kA | 0,5199 kA → T039<br>0,4998 kA → T039 |
| fy7-4-L3-05 | b) Perustele, onko leijuminen vakaata pystysuunnassa: mitä tapahtuu, jos ylempi johdin siirtyy hieman ylemmäs tai alemmas? | 54 A | 2943 A → T040<br>30,61 A → T019 |

### fy7-5

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-5-L1-01 | Kuinka suuri magneettivuo silmukan läpi kulkee? | 5 mWb | 42 mWb → T041 |
| fy7-5-L1-02 | Kuinka suuri induktiojännite käämiin syntyy? | 3 V | 0,0075 V → T042 |
| fy7-5-L1-04 | Kuinka paljon yhden kierroksen läpi kulkeva magneettivuo muuttui? | 0,36 mWb | 54 mWb → T043 |
| fy7-5-L1-07 | Kuinka suuri induktiojännite toisen käämin päiden välille syntyy? | 2,3 V | 0,36 V → T044 |
| fy7-5-L2-01 | Kuinka suuri induktiojännite silmukkaan syntyy? | 48 mV | 16 mV → T045<br>64 mV → T045 |
| fy7-5-L2-03 | Kuinka suuri virta vastuksen läpi kulkee? | 0,3 A | 0,6 A → T046 |
| fy7-5-L2-04 | Kuinka suuri induktiojännite käämiin syntyy sinä aikana, kun käämi on tulossa kenttään? | 75 mV | 3,75 mV → T042 |
| fy7-5-L3-01 | Kuinka suuri induktiojännite syntyy akselin päiden välille kiskojen kohdalla? | 4,2 mV | 15,24 mV → T047 |
| fy7-5-L3-02 | Kuinka suuri on Maan magneettikentän magneettivuon tiheys? | 50 µT | 100 µT → T048 |
| fy7-5-L3-03 | Kuinka suuri magneettivuo kulkee keskimäärin yhden kierroksen läpi silloin, kun pulssi on päättynyt ja magneetti on käämin keskellä? | 0,06 mWb | 0,12 mWb → T049<br>18 mWb → T050 |

### fy7-6

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-6-L1-01 | Kuinka suuri jarruttava voima pyörrevirroista magneettiin kohdistuu? | 0,39 N | 0,04 N → T014 |
| fy7-6-L1-03 | Kuinka paljon energiaa jarrun kuparilevyjen sisäenergiaksi muuttuu? | 100 kJ | 57,6 kJ → T051<br>108,9 kJ → T052 |
| fy7-6-L1-04 | Kuinka suurella teholla putken sisäenergia kasvaa? | 74 mW | 7,5 mW → T014 |
| fy7-6-L1-08 | Kuinka suuri induktiojännite käämiin syntyy? | 6 V | 0,05 V → T042 |
| fy7-6-L2-01 | Kuinka suurella teholla putken sisäenergia kasvaa putoamisen aikana? | 29 mW | 3 mW → T014 |
| fy7-6-L2-02 | Kuinka suuri induktiovirta käämissä kulkee? | 0,2 A | 3 A → T053<br>0,001 A → T042 |
| fy7-6-L2-03 | Kuinka suureksi magneetin vauhti lopulta asettuu? | 0,15 m/s | 0,01538 m/s → T014 |
| fy7-6-L2-04 | Kuinka suurella teholla jarru muuttaa junan liike-energiaa jarrun ja kiskon sisäenergiaksi tällä hetkellä? | 4,2 MW | 15 MW → T047 |
| fy7-6-L3-01 | Kuinka paljon putken lämpötila nousee, jos lämpöä ei siirry ympäristöön? | 0,073 K | 0,001454 K → T054 |

### fy7-7

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-7-L1-01 | Kuinka suuri on käämiin syntyvän jännitteen huippuarvo? | 8,482 V | 1,35 V → T017<br>5,998 V → T055 |
| fy7-7-L1-02 | Kuinka suuri on jännitteen huippuarvo? | 162,6 V | 81,32 V → T056 |
| fy7-7-L1-03 | Kuinka suuri on virran tehollinen arvo? | 6,01 A | 12,02 A → T056 |
| fy7-7-L1-05 | Kuinka suuri on lämmittimen keskimääräinen teho? | 1 kW | 2,001 kW → T057 |
| fy7-7-L1-08 | Kuinka suuren jännitteen yleismittari näyttää, kun sillä mitataan samaa jännitettä? | 12,02 V | 24,04 V → T056 |
| fy7-7-L2-01 | Kuinka suuri on käämiin syntyvän jännitteen huippuarvo? | 22,62 V | 1357 V → T058<br>3,6 V → T017 |
| fy7-7-L2-02 | Kuinka suuri on magneettivuon tiheys? | 0,1273 T | 0,8 T → T017 |
| fy7-7-L2-03 | Millä pyörimistaajuudella käämin on pyörittävä? | 9,003 Hz | 6,366 Hz → T059<br>56,57 Hz → T017 |
| fy7-7-L2-05 | Oskilloskooppi mittasi pienen generaattorin jännitettä $e$ ajan $t$ funktiona, ja mittaustulokset ovat taulukossa (esimerkkiaineisto). | 5,94 V | 8,4 V → T060 |
| fy7-7-L2-07 | Oppilas ratkaisi tehtävän seuraavasti: ”Hehkulampun teho on $60\,\text{W}$, ja se on kytketty verkkojännitteeseen $230\,\text{V}$. | 0,2609 A | 0,3689 A → T061 |
| fy7-7-L2-08 | Aineisto: PhET – Faraday's Law (luettu 16. marraskuuta 2026)  Miten sähköä tuotetaan magneetin avulla? | 2 mV | 0,5 mV → T062 |
| fy7-7-L3-01 | Kuinka suuri on käämin jännite, kun käämi on kääntynyt tästä asennosta $30^\circ$? | 10 V | 17,32 V → T063 |
| fy7-7-L3-02 | Kuinka suuri on vastuksen keskimääräinen teho? | 20 W | 40 W → T064 |
| fy7-7-L3-03 | Kuinka suuri on generaattorin jännitteen tehollinen arvo nyt? | 414 V | 1150 V → T065 |
| fy7-7-L3-05 | Opetuslaboratorion generaattorin käämissä on $120$ kierrosta ja sen pinta-ala on $0{,}0050\,\text{m}^2$. | 56,85 W | 113,7 W → T064<br>22,21 W → T066 |

### fy7-8

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-8-L1-01 | Kuinka suuri on toisiojännite? | 11,5 V | 4600 V → T067 |
| fy7-8-L1-02 | Kuinka monta kierrosta ensiökäämissä on? | 1150 kierrosta | 1,391 kierrosta → T067 |
| fy7-8-L1-03 | Kuinka suuri virta kulkee muuntajan ensiökäämissä, kun muuntaja oletetaan ideaaliseksi? | 5 A | 12500 A → T068 |
| fy7-8-L1-04 | Kuinka suuri teho johdossa muuttuu sisäenergiaksi? | 36 kW | 0,3 kW → T069 |
| fy7-8-L1-05 | Kuinka suurta tehoa johto siirtää? | 554,3 MW | 320 MW → T070<br>960 MW → T071 |
| fy7-8-L1-07 | Kuinka suuri häviöteho on nyt? | 210 kW | 420 kW → T072<br>3360 kW → T073 |
| fy7-8-L2-01 | Kuinka suuri teho johdossa muuttuu sisäenergiaksi? | 826,4 kW | 3025000 kW → T074 |
| fy7-8-L2-02 | Kuinka suuri virta kulkee muuntajan ensiökäämissä? | 43,48 mA | 92000 mA → T068 |
| fy7-8-L2-07 | Anna vastauslaatikkoon kohdan b) toisiovirta ampeereina. | 0,2 A | 20 A → T068<br>2 A → T075 |
| fy7-8-L2-10 | Aineisto: Fingrid – Suomen sähköjärjestelmä (luettu 16. marraskuuta 2026)  Miksi sähköä siirretään suurella jännitteellä? | 13,22 MW | 39,67 MW → T076<br>4,408 MW → T077 |
| fy7-8-L3-01 | Kuinka monta prosenttia tehosta muuttuu johdossa sisäenergiaksi? | 0,75 % | 300 % → T078 |
| fy7-8-L3-03 | Kuinka moninkertainen teho samaa johtoa voidaan siirtää niin, että häviöteho on edelleen yhtä suuri osuus siirrettävästä tehosta kuin ennen? | 3,306 kertaa | 1,818 kertaa → T079 |
| fy7-8-L3-04 | Kuinka monta miljoonaa euroa vuodessa vaihtoehto B säästää häviöenergian arvossa verrattuna vaihtoehtoon A? | 1,515 milj. € | 2,172 milj. € → T080<br>0,657 milj. € → T080 |

### fy7-9

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-9-L1-01 | Kuinka suuri on radioaallon aallonpituus? | 3,192 m | 0,3133 m → T081 |
| fy7-9-L1-07 | Kuinka kauan satelliitin radiosignaalilla kestää kulkea suoraan vastaanottimen yläpuolella olevasta satelliitista vastaanottimeen? | 67,33 ms | 134,7 ms → T082 |
| fy7-9-L2-01 | Millä aallonpituudella holvin lähettämän säteilyn spektrin huippu on, kun holvi oletetaan mustaksi kappaleeksi? | 4,008 µm | 6,44 µm → T083 |
| fy7-9-L2-03 | Kuinka monta mikrometriä levyn lämpösäteilyn spektrin huippu siirtyy? | 4,826 µm | 98,47 µm → T083<br>9,66 µm → T084 |
| fy7-9-L2-06 | Valimossa teräsharkko kuumennetaan lämpötilaan $1500\,{}^\circ\text{C}$. | 1,634 µm | 1,932 µm → T085 |
| fy7-9-L3-02 | Mikä on korkein lämpötila, jossa mustan kappaleen spektrin huippu on vielä kameran aallonpituusvälillä? | 89,1°C | −66,15°C → T086 |
| fy7-9-L3-03 | Kuinka kaukana heijastin on Maasta? | 384000 km | 768000 km → T087 |

### fy7-10

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-10-L1-01 | Kuinka suuri on etanolin taitekerroin? | 1,364  | 0,7333 → T088 |
| fy7-10-L1-02 | Kuinka suurella nopeudella valo etenee timantissa? | 1,24 · 10⁸ m/s | 7,26 · 10⁸ m/s → T089 |
| fy7-10-L1-03 | Kuinka suuri on tulokulma? | 38° | 76° → T090<br>52° → T091 |
| fy7-10-L1-04 | Kuinka suuri on taitekulma? | 34,73° | 39,47° → T092<br>19,2° → T091 |
| fy7-10-L1-05 | Kuinka suuri on taitekulma ilmassa? | 58,75° | 28,9° → T093<br>53,2° → T092 |
| fy7-10-L1-07 | Kuinka suuri on valon aallonpituus lasissa? | 416,4 nm | 962,2 nm → T094 |
| fy7-10-L1-08 | Kuinka suuri on taitekulma timantissa? | 25,5° | 28,1° → T092 |
| fy7-10-L1-09 | Valonsäde tulee ilmasta veden pintaan tulokulmassa $52{,}0^\circ$. | 36,24° | 39,01° → T092 |
| fy7-10-L2-01 | Kuinka suuri on taitekulma lasissa normaalista mitattuna? | 36,6° | 16,14° → T091<br>53,4° → T095 |
| fy7-10-L2-02 | Kuinka suurella nopeudella valo etenee muovissa? | 2,002 · 10⁸ m/s | 1,499 · 10⁸ m/s → T096 |
| fy7-10-L2-03 | Kuinka paljon kauemmin valolta kuluu lasin läpi kulkemiseen kuin saman matkan kulkemiseen ilmassa? | 34,67 ps | 101,3 ps → T097 |
| fy7-10-L2-04 | Lue kulmat astelevyltä ja määritä lasin taitekerroin, kun ilman taitekerroin on $1{,}00$. | 1,532  | 0,6527 → T088 |
| fy7-10-L2-05 | Mikä on suoran kulmakerroin? | 1,498  | 0,6673 → T088 |
| fy7-10-L2-06 | Opiskelija ratkaisi tehtävän näin: ”Valo tulee ilmasta veteen tulokulmassa $50{,}0^\circ$. | 35,17° | 37,59° → T098 |
| fy7-10-L2-07 | Laske ensin akryylin taitekerroin $n$ mitatuilla kulmilla ja sen jälkeen pienin ja suurin taitekerroin, jotka sopivat kulmien epävarmuusrajoihin. | 0,0379  | 0,07575 → T099 |
| fy7-10-L3-01 | Kuinka suuri on tulokulma toisessa peilissä? | 60° | 30° → T100 |
| fy7-10-L3-02 | Kuinka suuren kulman säde muodostaa ilmassa pinnan normaalin kanssa? | 52,94° | 36,87° → T101 |
| fy7-10-L3-03 | Kuinka suuri on taitekulma? | 34,25° | 47,24° → T102 |
| fy7-10-L3-05 | c) Kuinka suuren vaakasuuntaisen matkan säde etenee kulkiessaan lasilevyn ja vesikerroksen läpi vesikerroksen alapinnalle? | 19,47 mm | 15,64 mm → T103<br>37,13 mm → T104 |

### fy7-11

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-11-L1-01 | Kuinka suuri on taitekulma vedessä? | 35,11° | 37,54° → T092 |
| fy7-11-L1-02 | Kuinka suurella nopeudella violetti valo etenee lasissa? | 196100 km/s | 459000 km/s → T089 |
| fy7-11-L1-03 | Kuinka suuri on lasin taitekerroin vihreälle valolle? | 1,516  | 1,619 → T092<br>0,6596 → T088 |
| fy7-11-L1-04 | Kuinka suuri on säteen poikkeamakulma? | 37° | 97° → T105 |
| fy7-11-L1-05 | Missä kulmassa vastapisteen suunnasta tämä valo näkyy? | 42° | 138° → T106 |
| fy7-11-L1-07 | Mikä on violetin valon aallonpituus lasissa? | 264,7 nm | 619,6 nm → T094 |
| fy7-11-L1-08 | Kuinka korkealla horisontin yläpuolella kaaren punaisen reunan huippu on? | 12,3° | 72,3° → T107 |
| fy7-11-L2-01 | Kuinka paljon myöhemmin violetti valo saapuu kuidun toiseen päähän kuin punainen? | 265 ns | 25240 ns → T108 |
| fy7-11-L2-02 | Kuinka suuressa tulokulmassa säde osuu lasin sisältä prisman toiseen pintaan? | 34,98° | 25,02° → T109 |
| fy7-11-L2-04 | Kuinka korkealla horisontin yläpuolella violetin kaaren huippu näkyy tasaisella maalla seisovalle katsojalle? | 15,65° | 40,65° → T110<br>65,65° → T111 |

### fy7-12

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-12-L1-01 | Kuinka suuri on veden ja ilman rajapinnan rajakulma? | 48,75° | 41,25° → T112 |
| fy7-12-L1-02 | Kuinka suuri on timantin ja ilman rajapinnan rajakulma? | 24,41° | 65,59° → T112 |
| fy7-12-L1-03 | Kuinka suuri on rajakulma, kun valo tulee lasista veteen? | 61,05° | 41,14° → T113<br>28,96° → T112 |
| fy7-12-L1-04 | Kuinka suuri on valon nopeus kuidun lasissa? | 204100 km/s | 441000 km/s → T089 |
| fy7-12-L1-07 | Kuinka suuri on rajakulma, kun valo tulee akryylistä veteen? | 63,2° | 42,16° → T113 |
| fy7-12-L1-08 | Kuinka pitkän matkan se kulkee kuidussa? | 103,4 km | 150 km → T114 |
| fy7-12-L2-01 | Kuinka suuri on kuoren taitekerroin? | 1,456  | 0,2046 → T115 |
| fy7-12-L2-02 | Kuinka suuri prisman lasin taitekertoimen on vähintään oltava? | 1,414  | 0,7071 → T088 |
| fy7-12-L2-03 | Kuinka suuri on valon nopeus muovissa? | 200700 km/s | 448300 km/s → T116 |
| fy7-12-L2-04 | Kuinka kauan kuidun akselin suuntaisesti kulkevalta valopulssilta kestää kulkea kaupungista toiseen? | 1,217 ms | 0,8333 ms → T114 |
| fy7-12-L2-07 | Anna vastauskenttään kohdan b) tulos. | 38,79° | 13,18° → T091<br>46,67° → T092 |
| fy7-12-L3-01 | Kuinka suuri on ympyrän säde? | 2,053 m | 1,353 m → T117<br>4,106 m → T118 |
| fy7-12-L3-02 | Kuinka paljon myöhemmin siksakkia kulkeva valo saapuu $1{,}00\,\text{km}$:n pituisen suoran kuidun päähän kuin akselin suuntainen valo? | 67,58 ns | 5001 ns → T119 |
| fy7-12-L3-03 | Kuinka suuressa kulmassa normaaliin nähden säde jatkaa vesipisarassa? | 77,61° | 50,16° → T093 |
| fy7-12-L3-05 | a) Mikä on säteen tulokulma ulkoreunan rajapintaan, kun se kulkee sisäreunan vierestä? | 16,06 mm | 32,11 mm → T120 |

### fy7-13

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-13-L1-02 | Kuinka suuressa kulmassa keskimaksimin suunnasta on ensimmäisen kertaluvun maksimi? | 18,97° | 71,03° → T121 |
| fy7-13-L1-03 | Kuinka suuri on valon aallonpituus? | 625 nm | 1250 nm → T122 |
| fy7-13-L1-04 | Kuinka suuressa kulmassa keskimaksimin suunnasta maksimi on? | 14,04° | 75,96° → T165 |
| fy7-13-L1-05 | Kuinka suuri on hilavakio? | 1,69 µm | 0,6827 µm → T123<br>0,2371 µm → T124 |
| fy7-13-L1-07 | Kuinka suuressa kulmassa keskimaksimin suunnasta toisen kertaluvun maksimi on uudella hilalla? | 32,14° | 15,43° → T122 |
| fy7-13-L1-08 | Mikä on suurin kertaluku $k$, jonka maksimi vielä syntyy? | 4  | 5 → T125<br>9 → T126 |
| fy7-13-L2-01 | Kuinka monta valopistettä varjostimella näkyy? | 7  | 3 → T127<br>9 → T125 |
| fy7-13-L2-03 | Kuinka monta viivaa hilassa on millimetrillä? | 595,5 1/mm | 1044 1/mm → T128<br>627,8 1/mm → T129 |
| fy7-13-L2-04 | Kuinka leveä ensimmäisen kertaluvun spektri on varjostimella eli kuinka kaukana toisistaan sen violetti ja punainen reuna ovat? | 9,392 cm | 21,48 cm → T130<br>12,09 cm → T130 |
| fy7-13-L3-01 | Kuinka suuri tämä aallonpituus on? | 466,7 nm | 1050 nm → T131 |
| fy7-13-L3-02 | Kuinka suuri on levyn vierekkäisten raitojen etäisyys? | 1,599 µm | 0,9777 µm → T132 |

### fy7-14

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-14-L1-01 | Kuinka suuri on kalvon kahdesta pinnasta heijastuneiden aaltojen matkaero? | 1117 nm | 840 nm → T133<br>558,6 nm → T134 |
| fy7-14-L1-02 | Kuinka suuri on valon aallonpituus magnesiumfluoridissa, jonka taitekerroin on $1{,}38$? | 458,7 nm | 873,5 nm → T094 |
| fy7-14-L1-03 | Kuinka paksu on ohuin tällainen pinnoite? | 90,58 nm | 125 nm → T133<br>181,2 nm → T135 |
| fy7-14-L1-04 | Kuinka paksu on ohuin kalvo, joka heijastaa aallonpituuden $600\,\text{nm}$ valoa voimakkaimmin? | 112,8 nm | 225,6 nm → T135<br>150 nm → T133 |
| fy7-14-L1-07 | Kuinka paksu on ohuin öljykalvo, joka heijastaa aallonpituuden $570\,\text{nm}$ valoa voimakkaimmin? | 96,94 nm | 193,9 nm → T135 |
| fy7-14-L1-08 | Montako aallonpituutta $\lambda$ mahtuu kalvon kahdesta pinnasta heijastuneiden aaltojen matkaeroon? | 1,5  | 1,128 → T133<br>0,75 → T134 |
| fy7-14-L2-01 | Mikä näkyvän valon ($400$–$700\,\text{nm}$) aallonpituus puuttuu heijastuneesta valosta? | 638,4 nm | 480 nm → T133 |
| fy7-14-L2-02 | Minkä näkyvän valon ($400$–$700\,\text{nm}$) aallonpituuden pinnoite heijastaa heikoimmin? | 607,2 nm | 440 nm → T133 |
| fy7-14-L2-03 | Kuinka paksu on toiseksi ohuin pinnoite, joka heijastaa tätä aallonpituutta heikoimmin? | 282,6 nm | 94,2 nm → T136<br>390 nm → T133 |
| fy7-14-L2-04 | Kuinka paksu on ohuin tällainen kerros? | 59,78 nm | 119,6 nm → T135 |
| fy7-14-L2-06 | Kalvo näyttää tässä kohdassa punaiselta.”  a) Mikä virhe oppilaan päättelyssä on? | 443,3 nm | 665 nm → T137 |
| fy7-14-L2-07 | Kuinka paksu pinnoite on? | 97,83 nm | 195,7 nm → T135 |
| fy7-14-L3-01 | Kuinka paksu kalvo on toisen tumman raidan kohdalla, kun ylintä mustaa aluetta ei lasketa raidaksi? | 442,9 nm | 221,4 nm → T138<br>332,1 nm → T139 |
| fy7-14-L3-03 | Kuinka paksu kalvo on? | 592,1 nm | 787,5 nm → T133 |
| fy7-14-L3-05 | Kuinka paljon ilmakerroksen paksuus kasvaa raidasta seuraavaan? | 12,42 µm | 24,85 µm → T140 |

### fy7-15

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-15-L1-01 | Kuinka suuri on valon intensiteetti polarisaattorin jälkeen? | 320 W/m² | 640 W/m² → T141 |
| fy7-15-L1-02 | Kuinka suuri on valon intensiteetti analysaattorin jälkeen? | 150 W/m² | 173,2 W/m² → T142<br>50 W/m² → T143 |
| fy7-15-L1-03 | Kuinka suuri on valon intensiteetti polarisaattorin jälkeen? | 9,358 W/m² | 27,36 W/m² → T142<br>70,64 W/m² → T143 |
| fy7-15-L1-04 | Millä tulokulmalla heijastunut valo on täysin polarisoitunutta? | 56,13° | 33,87° → T144<br>42,16° → T145 |
| fy7-15-L1-05 | Millä tulokulmalla ilmasta timantin pintaan tuleva valo heijastuu täysin polarisoituneena? | 67,55° | 22,45° → T144<br>24,41° → T145 |
| fy7-15-L1-07 | Kuinka suuri on valon intensiteetti kalvon jälkeen? | 98,7 W/m² | 172,1 W/m² → T142<br>201,3 W/m² → T143 |
| fy7-15-L1-08 | Millä tulokulmalla ilmasta kvartsilasin pintaan tuleva valo heijastuu täysin polarisoituneena? | 55,59° | 34,41° → T144<br>43,23° → T145 |
| fy7-15-L1-10 | Lue kuvaajasta, kuinka suuri osuus valosta pääsee läpi, ja laske polarisaattorin läpi tuleva intensiteetti. | 268,4 W/m² | 327,7 W/m² → T142 |
| fy7-15-L1-11 | Millä tulokulmalla heijastunut valo on täysin polarisoitunutta? | 56,66° | 33,34° → T144 |
| fy7-15-L2-01 | Kuinka suuri on valon intensiteetti toisen polarisaattorin jälkeen? | 264,1 W/m² | 528,1 W/m² → T141<br>344,7 W/m² → T142 |
| fy7-15-L2-02 | Kuinka suuri on valon polarisaatiosuunnan ja analysaattorin läpäisysuunnan välinen kulma, kun analysaattorin läpi pääsee $25{,}0\,\%$ siihen tulevan valon intensiteetistä? | 60° | 75,52° → T146<br>30° → T143 |
| fy7-15-L2-03 | Kuinka suuri on muovin taitekerroin? | 1,57  | 0,8434 → T147<br>1,186 → T145 |
| fy7-15-L2-04 | Kuinka suuressa kulmassa pinnan normaaliin nähden taittunut säde etenee lasissa? | 33,69° | 56,31° → T148 |
| fy7-15-L2-06 | Lue käyrältä kulma, jolla intensiteetti on $40\,\%$ tulevan valon intensiteetistä, ja tarkista tulos Malusin laista. | 50,8° | 66,42° → T146 |
| fy7-15-L2-07 | Millä tulokulmalla heijastunut valo on täysin polarisoitunutta?”  Hän kirjoittaa: ”Brewsterin laki on $\tan\alpha_\text{B} = n_1 : n_2$. | 53,7° | 36,33° → T149<br>47,33° → T145 |
| fy7-15-L3-01 | Kuinka suuri on viimeisen polarisaattorin läpi tulevan valon intensiteetti? | 75 W/m² | 150 W/m² → T141<br>173,2 W/m² → T142 |
| fy7-15-L3-02 | Millä tulokulmalla takaisin veteen heijastunut valo on täysin polarisoitunutta? | 36,94° | 53,06° → T150<br>48,75° → T145 |
| fy7-15-L3-03 | Mitä anturi näyttää, kun kalvoa on kierretty $60{,}0^\circ$ suurimman lukeman asennosta? | 117 lx | 105 lx → T151<br>218 lx → T142 |
| fy7-15-L3-04 | a) Millä kulmalla $\theta$ intensiteetti on suurin? | 12,5 % | 25 % → T152 |
| fy7-15-L3-05 | a) Kuinka korkealla Aurinko on horisontin yläpuolella? | 7,144 W/m² | 32,86 W/m² → T153 |

### fy7-16

| Tehtävä | Kysymys | Oikea vastaus | Virhearvo → teksti |
|---|---|---|---|
| fy7-16-L1-02 | Kuinka suuri on kuidun vaimennus desibeleinä? | 6,021 dB | 12,04 dB → T154<br>13,86 dB → T155 |
| fy7-16-L1-03 | Kuinka suurella teholla pyörrevirrat muuttavat sähköenergiaa pohjan sisäenergiaksi? | 1,6 kW | 0,004 kW → T156 |
| fy7-16-L1-05 | Kuinka suuri on latauksen hyötysuhde? | 72 % | 138,9 % → T157<br>28 % → T158 |
| fy7-16-L1-07 | Kuinka suuri teho on kuidun lopussa? | 0,5036 mW | 1,419 mW → T154 |
| fy7-16-L1-08 | Kuinka pitkän matkan kuluessa valon teho kuidussa puolittuu? | 15,05 km | 30,1 km → T154 |
| fy7-16-L2-01 | Kuinka suuri on käämiin indusoituvan jännitteen huippuarvo? | 3,519 V | 0,56 V → T017<br>0,3519 V → T042<br>2,488 V → T055 |
| fy7-16-L2-02 | Kuinka pitkä yhteys voi enintään olla ilman vahvistinta? | 150 km | 300 km → T154 |
| fy7-16-L2-03 | Kuinka kauan kestää lämmittää vesi kiehumispisteeseen $100\,{}^\circ\text{C}$? | 5,237 min | 4,452 min → T159<br>3,784 min → T160 |
| fy7-16-L2-04 | Kuinka paljon enemmän energiaa latausalusta kuluttaa vuodessa kuin johtolaturi? | 2,464 kWh | 6,75 kWh → T161 |
| fy7-16-L2-07 | b) Kuinka monta prosenttia lähetetystä tehosta saapuu perille, kun vaimennus on $20\,\text{dB}$? | 1 % | 80 % → T162<br>10 % → T154 |
| fy7-16-L3-02 | Kuinka suurella keskimääräisellä teholla pohja lämpenee? | 1,596 kW | 3,192 kW → T064 |
| fy7-16-L3-03 | Kuinka kauan valopulssilta kestää kulkea pisimmän mahdollisen yhteyden päästä päähän, kun pulssi kulkee kuidun akselin suuntaisesti? | 0,441 ms | 0,49 ms → T163<br>0,3 ms → T114 |
| fy7-16-L3-05 | b) Millä taajuudella kela saisi kattilan C pohjan lämpenemään samalla teholla kuin kattilan A pohja lämpenee taajuudella $30\,\text{kHz}$, kun vuon tiheyden huippuarvo pysyy samana? | 42,43 kHz | 60 kHz → T164 |
