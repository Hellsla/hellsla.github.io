# FY7: katselmoijien Polish-huomiot (ei tehty)

Koordinaattori 2026-12-23: erillinen pieni erä junan 7 jälkeen. Koottu koneellisesti tämän kierroksen raporttien Polish-osista (NYT/UUSI raporttien omin sanoin); päällekkäisyyksiä ei ole poistettu.
B 970 (hyväksytty, EI tehty: peruttu junasta 7, koordinaattori 2026-12-23; Sovella katselmoidaan kerralla tässä erässä):

- sovella s4 e, tasks.json (fi, fi-easy): NYT "levyn spektrin huipun" -> UUSI "aihion spektrin huipun"
- sovella s5 b, solutions.md (en): NYT "The grating constant is" -> UUSI "The grating spacing is"

## en/FY7/fy7-12/exercises/review/visual.md

- [Minor] lessons/FY7/fy7-12/figures.py `kuitu` (12-24) — the label $R+a$ lies across the inner core and cladding lines, which strike through the "+". Move it to the upper left of line OP's midpoint (anchor end).
- [Minor] solutions.md 12-23, Answer — the prose starts in lower case ("the acceptance angle of fibre B …"). Capitalise it.

## en/FY7/fy7-15/review/pedagogy.md

- `inquiry.json:45` (ennuste-kierto) — the option graphs use I : I_1, which is not yet defined. NYT: "How does the intensity of the light passing through the analyser change?" -> UUSI: add "In the graphs $I_1$ is the intensity after the first film."
- `lesson.md:153` — "In the figure" follows the two-film picture but means the next one. NYT: "In the figure the middle film is tilted" -> UUSI: "In the next figure, with three films, the middle film is tilted"
- `inquiry.json:148` (koe-1) — the inert P2 slider stays active. NYT: locked ["n","theta1"] -> UUSI: ["n","theta1","theta2"]
- `inquiry.json:548` (tarkistus-3) — the criterion scores the source of the value. NYT: "I read from the table of Experiment 1 that at an angle of $60^\circ$ $12.5\,\%$ gets through." -> UUSI: "I say that at an angle of $60^\circ$ $12.5\,\%$ gets through."
- `lesson.md`, `inquiry.json` — the same person is "a fisher" and "an angler". NYT: "A fisher looks at a lake" -> UUSI: "An angler looks at a lake" (also esimerkki-lasit's "A fisher").

## en/FY7/fy7-15/review/science.md

- inquiry.json, `ennuste-kierto` (correct option), `johtopaatos` (criterion 3) and lesson.md, Malus's law — NYT "slowly at first and then faster" -> UUSI "slowly at first, then faster, and slowly again near $90^\circ$": the graph and the `johtopaatos` model answer (12.5, 25, 12.5 percentage points) show it.
- inquiry.json, `tarkistus-3`, last criterion — NYT "I read from the table of Experiment 1 that …" -> UUSI "I say, from the table of Experiment 1 or by calculation, that …": the prompt does not ask for the table.
- lesson.md, Summary — NYT "the surface of an insulator" -> UUSI "a surface other than metal", the theory's wording. (Repeated.)

## en/FY7/fy7-15/review/visual.md

- [Minor] lesson.md, figure polarisaattorit: the purple dotted projection lines are unexplained, and purple is the palette's momentum colour; make them muted grey (#6b7480), dotted.
- [Minor] lesson.md, figure polarisaattorit: the field after each film is blue (the velocity colour), while the simulation's legend uses brown for the oscillation direction; use the same brown.

## en/FY7/fy7-16/review/pedagogy.md

- content/en/FY7/fy7-16/lesson.md:140 — the charger voltage formula sits under "Formula: Attenuation in decibels". NYT: "### Voltage of a wireless charger" there -> UUSI: move the subsection under Key idea, after "Losses in wireless charging".
- lesson.md:18 — one paragraph of about 170 words. NYT: "...only a few millimetres. A thin ferrite sheet is placed behind the coils." -> UUSI: start a new paragraph at "A thin ferrite sheet".
- inquiry.json:271 — the conclusion, a core task, is folded in "More to investigate". NYT: "id": "johtopaatos" without a flag -> UUSI: add "core": true.
- inquiry.json:108 — workload: four predictions, and the prior-knowledge card already says that a changing field drives eddy currents which heat metal. NYT: "ennuste-kattila" core -> UUSI: add "optional": true.
- inquiry.json:441 — check 2 repeats the calculation of the worked example. NYT: "What percentage of the transmitted power reaches the house?" -> UUSI: give that 25 % arrives after 30 km and ask for the attenuation coefficient (answer 0.20 dB/km; update hints, mistakes and solution).

## en/FY7/fy7-16/review/science.md

- inquiry.json:175 (howto) — at 30 mm (koe-1) and R₁ = 10 mm (koe-2) no line passes through the receiver although e₀ is 0.445 V and 0.285 V. NYT: "so the number of lines passing through the receiver tells the size of the flux." -> UUSI: "so the number of lines passing through the receiver tells roughly the size of the flux. If no line passes through, the flux is small but not zero."
- inquiry.json:63 — the same feedback says half is lost by 9 mm. NYT: "The field weakens steeply once the distance becomes as large as the radius of the coil." -> UUSI: "The flux through the receiver falls steeply even at distances smaller than the radius of the coil."
- lesson.md, Summary, third item — the theory says the glass warms from the pan. NYT: "and glass, which does not conduct electricity, not at all." -> UUSI: "and glass, which does not conduct electricity, does not heat up by itself at all."

## en/FY7/fy7-16/review/visual.md

- [Minor] inquiry.json, koe-1 solution, Reasonableness (carried): NYT "In the picture on each side of the centre line six field lines pass through the receiver at 3 mm and only one at 20 mm" -> UUSI "In the picture, six field lines on each side of the centre line pass through the receiver at $3\,\text{mm}$ and only one at $20\,\text{mm}$".

## en/FY7/fy7-2/review/pedagogy.md

- inquiry.json:407 (check 2) — same situation as the right panel of figure force-dir (field into page, particle moving right, force down). NYT: fy7-2/track-sign with field into the page -> UUSI: field out of the page, so the downward curve means positive (figure, prompt, answer, feedback).
- inquiry.json:269 — the conclusion, a core task, is folded in "More to investigate". NYT: "id": "johtopaatos" without a flag -> UUSI: add "core": true.
- lesson.md:123 — dangling sentence. NYT: "The time of one revolution is the length of the orbit divided by the speed." -> UUSI: "The time of one revolution is the circumference divided by the speed: $T = 2\pi r : v$."
- lesson.md:209 — only the photo caption says the cyclotron field is constant, just after the text says a ring accelerator's field grows. NYT: "...the particles stay in the ring." -> UUSI: "...the particles stay in the ring. In a cyclotron, by contrast, the field is constant and the radius grows."

## en/FY7/fy7-2/review/science.md

- inquiry.json:328 (virhe, correct option's feedback) — with the factor 1.41 the product is 6.44, not 6.46. NYT: "$4.57\,\text{cm} \cdot 1.41 = 6.46\,\text{cm}$" -> UUSI: "$4.57\,\text{cm} \cdot \sqrt{2} = 6.46\,\text{cm}$".
- lesson.md:56 — read literally, this drops the field from the electric force (F = |q|E). NYT: "The magnitude of the force depends only on the magnitude of the charge $|q|$, not on its sign." -> UUSI: "The magnitude of the force, $|q|E$, does not depend on the sign of the charge."

## en/FY7/koe/review/pedagogy.md

- tasks.json k7 a: "Fit to the points a straight line according to Wien's displacement law." names the model -> "Present the data so that a straight line can be fitted to them, and fit it."
- tasks.json k6 b: "Determine the number of turns on the $20\,\text{kV}$ side and the current." -> "Determine the number of turns and the current on the $20\,\text{kV}$ side." The current is already found in a.
- k6 closely repeats Sovella fy7-s3.
- solutions.md k2 "Hyväksytään myös": accept extreme lines through the origin, about (1.76 ± 0.02)·10¹¹ C/kg.

## en/FY7/koe/review/science.md

- solutions.md, k2 d Principle (class B; the Finnish has the same): the force is perpendicular to velocity and field at every angle, so the "when" clause belongs to the circular path. NYT: "is perpendicular to both the velocity and the field, when the velocity is perpendicular to the field." -> UUSI: "is always perpendicular to both the velocity and the field. Here the velocity is also perpendicular to the field, so $\sin\alpha = 1$."
- solutions.md, k7 d Reasonableness: skin is at 33 °C. NYT: "as it should be for an object at room temperature" -> UUSI: "as it should be for an object near room temperature"

## en/FY7/koe/review/visual.md

- [Minor] content/en/FY7/koe/tasks.json intro — NYT: "A calculator and a spreadsheet are allowed." -> UUSI: "A calculator, a data booklet, a spreadsheet and graphing software are allowed."
- [Minor] content/en/FY7/koe/tasks.json fy7-k7 a — NYT: "Fit to the points a straight line according to Wien's displacement law." -> UUSI: "Fit a straight line to the points in accordance with Wien's displacement law."
- [Minor] fy7-k4-sin — the origin has no "0" label. NYT: (none) -> UUSI: $0$ at the origin.
- [Minor] shared template, part subtitles — NYT: "answer every item, at most 20 p." -> UUSI: "Answer every item, at most 20 p."

## en/FY7/sovella/review/pedagogy.md

- solutions.md s2 c: "$v_\text{min} \approx 3.2\,\text{m/s} \approx 12\,\text{km/h}$" (3.2 m/s is 11.5 km/h; same in the tasks.json detail) -> "$v_\text{min} \approx 11.4\,\text{km/h}$, so at least $12\,\text{km/h}$".
- solutions.md s2 c: "The exact limit is" -> "The calculated limit is"; the estimate is rough.
- fy7-s4 c still names total internal reflection and the critical angle in the prompt.
- docs/coverage/FY7.md: thin evidence for making a graph from data (only fy7-s5 a).

## en/FY7/sovella/review/science.md

- solutions.md, s5 b Answer (new in the delta): the same quantity has another name everywhere else. NYT: "The grating constant is $d" -> UUSI: "The grating spacing is $d"
- Left from the earlier round: tasks.json, s4 b criterion 3 "billet" -> "slab"; solutions.md, s2 e "the same power requires a larger force" holds only if the light still takes the same power at the lower speed; s5 d: the second order exists only up to about 850 lines/mm for the yellow lines.

## en/FY7/sovella/review/visual.md

- [Minor] for science: solutions.md s2 c Answer (boxed) — 3.2 m/s is 11.5 km/h, so the chain reads as a wrong conversion. NYT: "$v_\text{min} \approx 3.2\,\text{m/s} \approx 12\,\text{km/h}$" -> UUSI: "The speed must be at least about $12\,\text{km/h}$ ($3.2\,\text{m/s}$ before rounding up to kilometres per hour)".
- [Minor] solutions.md s1 d Answer — NYT: "The field must be $B \approx 0.207\,\text{T}$ and $\Delta x" -> UUSI: "The field must be $B \approx 0.207\,\text{T}$, and the distance is $\Delta x".
- [Minor] tasks.json s4 b criterion — NYT: "radiated power of the billet" -> UUSI: "radiated power of the slab".
- [Minor] fy7-s5 graph — the reading ring at (1300; 0.780) sits on the measured point (1313; 0.788). NYT: (1300; 0.780) -> UUSI: (1200; 0.720), also in the text and criterion.

## fi-easy/FY7/fy7-12/exercises/review/visual.md

- [Minor] exercises.json 12-24 — "…jonka säde on $R$. Säde mitataan kuidun keskiviivalle." "Säde" also means the light ray in this task. Write "Säde $R$ on mitattu kuidun keskiviivaan asti."
- [Minor] lessons/FY7/fy7-12/figures.py `kuitu` (12-24) — the label $R+a$ lies across the inner core and cladding lines, which strike through the "+". Move it to the upper left of line OP's midpoint (anchor end).
- [Minor] solutions.md 12-23, "Viiveluvut" — at 390 px the stacked fractions of lines B and C nearly touch. Put A, B and C on their own lines.
- [Minor] solutions.md 12-23, Vastaus — the prose starts in lower case ("kuidun B …"). Write "Kuidun B …".

## fi-easy/FY7/fy7-15/review/pedagogy.md

- content/fi-easy/FY7/fy7-15/inquiry.json:60: NYT: "jäljellä olisi kaksi kolmasosaa eli $33{,}3\\,\\%$ lampun valosta" -> UUSI: "analysaattorin läpi pääsisi kaksi kolmasosaa ensimmäisen kalvon läpi tulleesta valosta. Se on $33{,}3\\,\\%$ lampun valosta" (2/3 näyttää nyt olevan 33,3 %).
- content/fi-easy/FY7/fy7-15/inquiry.json:50: vastauskuvaajien akselia $I : I_1$ ei selitetä ennustusvaiheessa. NYT: "...intensiteetti muuttuu?" -> UUSI: "...intensiteetti muuttuu? Kuvaajissa $I_1$ on intensiteetti ensimmäisen kalvon jälkeen."
- content/fi-easy/FY7/fy7-15/lesson.md:163: "Kuvassa" on heti kahden kalvon kuvan jälkeen, jossa ei ole keskimmäistä kalvoa. NYT: "Kuvassa keskimmäinen kalvo on vinossa." -> UUSI: "Seuraavassa kuvassa on kolme kalvoa. Keskimmäinen kalvo on vinossa."
- content/fi-easy/FY7/fy7-15/inquiry.json:558: myös Malusin lailla laskeva vastaa oikein. NYT: "Luen kokeen 1 taulukosta, että kulmalla $60^\\circ$ läpi pääsee $12{,}5\\,\\%$." -> UUSI: "Kerron (kokeen 1 taulukosta tai laskemalla), että kulmalla $60^\\circ$ läpi pääsee $12{,}5\\,\\%$."
- content/fi-easy/FY7/fy7-15/inquiry.json (esimerkki-lasit): ydintehtävä toistaa teorian ja sen pysähdyskysymyksen, joten se on muistamista eikä soveltamista. NYT: "Sitten hän kallistaa päänsä olkapäätä vasten, ja häikäisy palaa. Selitä kumpikin havainto." -> UUSI: lisää uusi kohta: "Miksi samat lasit eivät poista pystysuorasta ikkunasta sivulle heijastuvaa häikäisyä yhtä hyvin?" (mallivastaus ja kriteeri mukaan).

## fi-easy/FY7/fy7-15/review/science.md

- lesson.md (Malusin laki) — the decrease slows down again after 45°, as the graph and the conclusion's model answer (12,5 / 25 / 12,5 percentage points) show. NYT: "Kuvaajasta näkyy, että intensiteetti pienenee aluksi hitaasti ja vasta sitten nopeammin." -> UUSI: "Kuvaajasta näkyy, että intensiteetti pienenee aluksi hitaasti, nopeimmin $45^\circ$:n kohdalla ja lähellä $90^\circ$:ta taas hitaasti."

## fi-easy/FY7/fy7-15/review/visual.md

- [Minor] lesson.md, figure polarisaattorit: the purple dotted projection lines are unexplained, and purple is the palette's momentum colour; make them muted grey (#6b7480), dotted.
- [Minor] lesson.md, figure polarisaattorit: the field after each film is blue (the velocity colour), while the simulation's legend uses brown for the oscillation direction; use the same brown.

## fi-easy/FY7/fy7-16/exercises/review/science.md

- solutions.md:240 (L2-09, Järkevyys): the simulation values $4{,}40\,\text{V}$ and $2{,}95\,\text{V}$ are given without their setting (equal coils of radius $20\,\text{mm}$, at $3\,\text{mm}$ and $6\,\text{mm}$). Open from the previous report; same gap in Finnish.
- solutions.md (L3-05, Kaava): "$\sim \dfrac{f^2}{R}$" means "is proportional to"; use $\propto$ or "verrannollinen". Open from the previous report.

## fi-easy/FY7/fy7-16/review/pedagogy.md

- content/fi-easy/FY7/fy7-16/inquiry.json (simulaatio, howto): kokeessa 1 lukemia on nyt kaksi. NYT: "Lukemissa näet kolme asiaa." -> UUSI: "Lukemissa näet seuraavat asiat (kokeessa 1 lasket prosenttiosuuden itse)."
- content/fi-easy/FY7/fy7-16/lesson.md:56: NYT: "Pohjaan ei kuitenkaan synny yhtä tavallisen käämin kierrosta. Muuttuva magneettikenttä synnyttää pohjaan monta pyörrevirtojen reittiä." -> UUSI: "Pohja ei kuitenkaan ole tavallinen käämi, jossa on selvät kierrokset. Pyörrevirrat voivat kulkea pohjassa monta reittiä."
- content/fi-easy/FY7/fy7-16/lesson.md:24: NYT: "...piirretty tummemmin. Siksi laturin ja puhelimen väli on vain muutamia millimetrejä." -> UUSI: siirrä "Siksi"-lause edellisen kappaleen loppuun.
- content/fi-easy/FY7/fy7-16/lesson.md:80: NYT: "nopeasti samalla kelan virralla" -> UUSI: "nopeasti, vaikka kelan virta on sama".
- content/fi-easy/FY7/fy7-16/inquiry.json (ennuste-kuitu): neljä ennustetta on paljon yhteen tuntiin. NYT: pakollinen -> UUSI: "optional": true.

## fi-easy/FY7/fy7-16/review/science.md

- inquiry.json:175 (howto) — B-tyyppinen tarkennus: 30 mm:n päässä (koe 1) ja säteellä 10 mm (koe 2) yhtään viivaa ei kulje vastaanottimen läpi, vaikka e₀ on 0,445 V ja 0,285 V. NYT: "Siksi vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden." -> UUSI: "Siksi vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden likimain. Jos yhtään viivaa ei kulje läpi, vuo on pieni mutta ei nolla."
- inquiry.json:63 — sama palaute sanoo puolet hävinneen jo 9 mm:ssä, alle puolessa säteestä. NYT: "Kenttä heikkenee jyrkästi, kun etäisyys tulee käämin säteen suuruiseksi." -> UUSI: "Vuo vastaanottimen läpi pienenee jyrkästi jo käämin sädettä pienemmillä etäisyyksillä."
- inquiry.json:321 — NYT: "Lisäys verrataan" -> UUSI: "Lisäystä verrataan" (kieli).
- exit-ticket.json:8 — NYT: "ja kaksi kertaa kymmenesosaan on sadasosa." -> UUSI: "ja kymmenesosan kymmenesosa on sadasosa."

## fi-easy/FY7/fy7-16/review/visual.md

- [Minor] inquiry.json, koe-1 solution, Järkevyys (carried): NYT "vain yksi (keskilinjan kummallakin puolella)" -> UUSI "Kuvassa keskilinjan kummallakin puolella vastaanottimen läpi kulkee $3\,\text{mm}$:n päässä kuusi kenttäviivaa ja $20\,\text{mm}$:n päässä vain yksi".

## fi-easy/FY7/fy7-2/review/pedagogy.md

- lesson.md:217 — NYT "laite, joka antaa hiukkasille hyvin suuren vauhdin" -> UUSI "laite, joka antaa hiukkasille hyvin suuren energian" (glossary wording; near light speed the energy grows, the speed hardly).
- inquiry.json:403 — check 2 repeats the right panel of figure force-dir — NYT "paperiin sisään" -> UUSI "paperista ulos" (figure and feedback too, answer "Positiivinen").
- lesson.md:223 (figure syklotroni; approved drawing) — path in the force colour red, B grey — NYT red spiral -> UUSI blue or neutral path, green ⊙.
- sim readout — NYT "aukon alapuolella" (if the easy strings share it) -> UUSI "raon alapuolella".
- inquiry.json:332 — NYT "voltteina: $$…$$. Opiskelija" -> UUSI "voltteina ($2{,}0\,\text{kV} = 2000\,\text{V}$). Opiskelija".

## fi-easy/FY7/fy7-2/review/science.md

- inquiry.json (simulaatio, `model`; the same sentence is in content/fi) — the stated limit holds for launch speeds only: with E = 300 kV/m and B = 0 a proton launched at 2,0 · 10⁶ m/s reaches 4,1 · 10⁶ m/s, 1,4 % of c. The conclusion (classical mechanics is enough) stands. NYT: "Vauhdit ovat alle $1\\,\\%$ valon nopeudesta, joten klassinen mekaniikka riittää." -> UUSI: "Vauhdit ovat enintään noin $1{,}4\\,\\%$ valon nopeudesta, joten klassinen mekaniikka riittää."
- lesson.md (Massaspektrometri) — reads as a definition, but isotopes also differ in neutron number and stability (the hook calls carbon-14 radioactive). NYT: "Isotoopit ovat saman alkuaineen atomeja, jotka eroavat toisistaan vain massaltaan." -> UUSI: "Isotoopit ovat saman alkuaineen atomeja, joiden ytimissä on eri määrä neutroneja. Siksi niiden massat ovat erilaiset."

## fi-easy/FY7/koe/review/pedagogy.md

- fy7-k5 b solution/rubric: the conclusion detail adds "kertalukujen 2 ja 3 ero ... muitakin virheitä", which the question does not ask. NYT: "Anna hilavakio parhaana arviona." -> UUSI: "Anna hilavakio parhaana arviona. Ovatko tulokset yhtäpitäviä lukemaepävarmuuden rajoissa?"
- fy7-k7 c: the rubric requires the direction of the error. NYT: "Nimeä yksi mahdollinen virhelähde." -> UUSI: "Nimeä yksi mahdollinen virhelähde ja kerro, suurentaako vai pienentääkö se tulosta."
- intro: asks a sanity check in every calculation, but only k3 c and k6 a score it. NYT: "Arvioi laskutehtävissä lyhyesti myös, onko tulos järkevä." -> UUSI: "Arvioi tulosta, kun tehtävä tai pisteytys pyytää sitä."
- fy7-k1 g and fy7-k4 d / k6 a test the same I² argument; g partly gives k4 d away. Replace g.
- k1 e, f, j: the correct option is clearly the longest; shorten it or lengthen distractors.
- k4 figure: 17,5 V falls midway between 5 V gridlines; add 2,5 V gridlines.
- k4 d criterion 4 "Kirjoitin, että muuntaja nostaa ja laskee vaihtovirran jännitettä." -> "Kirjoitin, että vaihtojännitettä voi muuntajalla nostaa siirtoa varten ja laskea käyttäjää varten."
- k7 a names Wienin siirtymälaki, so the model choice is partly given.

## fi-easy/FY7/koe/review/science.md

- k1 e): NYT "ja nopeus pysyy vakiona" -> UUSI "ja nopeus on lyhyen alun jälkeen lähes vakio".
- k2 d) Periaate: the magnetic force is perpendicular to the velocity and the field at every angle. Delete ", kun nopeus on kohtisuorassa kenttään".
- k3 a) Järkevyys: NYT "noin kymmenesosa voltista" -> UUSI "muutama kymmenesosa volttia" (the result is 0,30 V).
- k3 d): the rubric asks for "tekee negatiivista työtä", which the model answer never says. NYT "Oikeassa tilanteessa magneettinen voima vastustaa liikettä." -> UUSI "Oikeassa tilanteessa magneettinen voima vastustaa liikettä ja tekee negatiivista työtä."

## fi-easy/FY7/koe/review/visual.md

- [Minor] tasks.json, fy7-k1 d. NYT: "magneettivuon $\Phi$ muutos ajan funktiona näkyy kuvassa" -> UUSI: "magneettivuo $\Phi$ ajan funktiona näkyy kuvassa".
- [Minor] tasks.json, rubric details k6 a, k7 b, k7 d. NYT: "Muuntaa …" -> UUSI: "Muunsin …".
- [Minor] tasks.json, fy7-k7 c rubric. NYT: "kaikki pisteet ovat samalla puolella" -> UUSI: "kaikki tulot $\lambda_\text{max} T$ ovat kirjallisuuden arvoa pienempiä".
- [Minor] Shared fi-easy strings. NYT: "vastaa kaikkiin kohtiin." -> UUSI: "Vastaa kaikkiin kohtiin." (likewise "valitse …").

## fi-easy/FY7/sovella/review/pedagogy.md

- fy7-s5 d, criterion 3 is hard to parse. NYT: "Ehdotin parannuksen, joka erottaa maksimit: toisen kertaluvun ja lisäksi tarkemman goniometrin tai tiheämmän hilan, goniometrin, jonka tarkkuus on $0{,}01^\circ$, tai selvästi tiheämmän hilan. Kirjoitin kulmaeron näkyviin." -> UUSI: "Ehdotin parannuksen, joka erottaa maksimit. Sellainen on tarkempi goniometri (esimerkiksi $0{,}01^\circ$) tai selvästi tiheämpi hila. Myös toinen kertaluku auttaa, mutta se ei yksin riitä. Kirjoitin viivojen kulmaeron näkyviin."
- fy7-s4 e calls the slab "levy". NYT: "levyn spektrin huipun aallonpituudella (a-kohta)" -> UUSI: "aihion spektrin huipun aallonpituudella (a-kohta)".
- fy7-s3 e: the rubric expects a comparison with the weight. NYT: "Onko voimalla merkitystä?" -> UUSI: "Onko voimalla merkitystä? Vertaa sitä johonkin sopivaan voimaan."
- fy7-s2: the statement already explains "14 jaksoa jokaista pyörän kierrosta kohti", so part b needs less modelling. Consider leaving that sentence for the student to infer from the 28 poles.
- fy7-s1 d: "Oletetaan, että valitsimen läpi pääsisi samalla nopeudella myös boori-10-ioneja" hints at the verdict of e.
- Coverage (scripts/coverage.py FY7): graph construction from data is thin, carried by fy7-s5 a alone.

## fi-easy/FY7/sovella/review/science.md

- s1 d) Järkevyys: the slit size is not given. NYT "Ero on paljon suurempi kuin raon koko, joten magneetti erottaa isotoopit varmasti." -> UUSI "Ero on useita senttimetrejä, joten kapea rako erottaa isotoopit."
- s4 e, tasks.json: the source of the spectrum is called "aihio" everywhere else, and "levyn" can be read as the window glass. NYT "mahdollisimman vähän levyn spektrin huipun aallonpituudella (a-kohta)" -> UUSI "mahdollisimman vähän aihion spektrin huipun aallonpituudella (a-kohta)".

## fi-easy/FY7/sovella/review/visual.md

- [Minor] tasks.json, fy7-s4 e (new wording) — the object is called "aihio" elsewhere. NYT: "mahdollisimman vähän levyn spektrin huipun aallonpituudella" -> UUSI: "mahdollisimman vähän aihion spektrin huipun aallonpituudella".
- [Minor] fy7-s2 signal figure. NYT: "u (V)" -> UUSI: "e (V)", as the solution uses $e_0$.
- [Minor] fy7-s4 spectrum — "näkyvä" is tiny grey on pink at 390 px; enlarge it and use ink colour.
- [Minor] fy7-s4-fibre — angle labels are about 10 px on a phone; enlarge them.
- [Minor] tasks.json, fy7-s2 c. NYT: "kuin tyhjäkäynnillä mitattiin" -> UUSI: "kuin mitattiin, kun valo oli pois päältä".

## fi/FY7/fy7-12/exercises/review/visual.md

- [Minor] lessons/FY7/fy7-12/figures.py `kuitu` (12-24) — the label $R+a$ lies across the inner core and cladding lines, which strike through the "+". Move it to the upper left of line OP's midpoint (anchor end).
- [Minor] solutions.md 12-23, "Viiveluvut" — at 390 px the stacked fractions of lines B and C nearly touch. Put A, B and C on their own lines.
- [Minor] solutions.md 12-23, Vastaus — the prose starts in lower case ("kuidun B …"). Write "Kuidun B …".

## fi/FY7/fy7-15/review/pedagogy.md

- `inquiry.json:45` (ennuste-kierto) — the option graphs use I : I_1, which is not yet defined. NYT: "Miten analysaattorin läpi tulevan valon intensiteetti muuttuu?" -> UUSI: add "Kuvaajissa $I_1$ on intensiteetti ensimmäisen kalvon jälkeen."
- `lesson.md:153` — "Kuvassa" follows the two-film picture but means the next one. NYT: "Kuvassa keskimmäinen kalvo on vinossa" -> UUSI: "Seuraavassa kolmen kalvon kuvassa keskimmäinen kalvo on vinossa"
- `inquiry.json:148` (koe-1) — the inert P2 slider stays active. NYT: locked ["n","theta1"] -> UUSI: ["n","theta1","theta2"]
- `inquiry.json:548` (tarkistus-3) — the criterion scores the source of the value. NYT: "Luen kokeen 1 taulukosta, että $60^\circ$:n kulmalla läpi pääsee $12{,}5\,\%$." -> UUSI: "Kerron, että $60^\circ$:n kulmalla läpi pääsee $12{,}5\,\%$."
- `lesson.md` second pysähdy and `inquiry.json:427` (esimerkki-lasit) — the same head-tilt question, so the Sovella task is mostly recall. UUSI: change the pysähdy to glare from a shop window (vertical surface).

## fi/FY7/fy7-15/review/science.md

- inquiry.json, `ennuste-kierto` (correct option), `johtopaatos` (criterion 3) and lesson.md, Malusin laki — NYT "aluksi hitaasti ja sitten nopeammin" -> UUSI "aluksi hitaasti, sitten nopeammin ja lopussa taas hitaammin": the graph and the `johtopaatos` model answer (12,5; 25; 12,5 percentage points) show the slowing near 90°. (Repeated.)
- inquiry.json, `tarkistus-3`, last criterion — NYT "Luen kokeen 1 taulukosta, että …" -> UUSI "Kerron kokeen 1 taulukon tai laskun perusteella, että …": the prompt does not ask for the table, and a calculated 12,5 % is also right. (Repeated.)

## fi/FY7/fy7-15/review/visual.md

- [Minor] lesson.md, figure polarisaattorit: the purple dotted projection lines are unexplained, and purple is the palette's momentum colour; make them muted grey (#6b7480), dotted.
- [Minor] lesson.md, figure polarisaattorit: the field after each film is blue (the velocity colour), while the simulation's legend uses brown for the oscillation direction; use the same brown.

## fi/FY7/fy7-16/exercises/review/visual.md

- [Minor] solutions.md 16-17, Kuvaajan lukeminen — "oikealla ($6\,\text{mm}$) $4$ käämin keskilinjan…" reads at first as "4 coils". Write "Käämin keskilinjan kummallakin puolella niitä on vasemmalla ($3\,\text{mm}$) $6$ ja oikealla ($6\,\text{mm}$) $4$."
- [Minor] solutions.md 16-17, Järkevyys — "pienenee" and "kolmanneksella" repeat, and the model values lack their distances. Write "mallin mukaan jännite on $3\,\text{mm}$:n etäisyydellä $4{,}40\,\text{V}$ ja $6\,\text{mm}$:n etäisyydellä $2{,}95\,\text{V}$."
- [Minor] exercises.json 16-11, mistake 4.452 — "Kaikki sähköteho ei siirry veteen." can read as "none transfers". Write "Koko sähköteho ei siirry veteen."
- [Minor] exercises.json 16-12, mistake 6.75 — "Kysytään koko vuotta kilowattitunteina." is elliptical. Write "Kysytään koko vuoden eroa kilowattitunteina."
- [Minor] fy7-16-charger-points figure (16-17) — its labels are very small at 390 px. Enlarge them in a later redraw (teacher-approved figure).

## fi/FY7/fy7-16/review/pedagogy.md

- inquiry.json:108, :140 — four predictions on the core path (the rule is 1–2); the two answered by reading add workload — NYT "ennuste-kattila", "ennuste-kuitu" required -> UUSI add "optional": true.
- inquiry.json, simulaatio howto — at z = 20 mm both R1 = 20 mm and 40 mm show one line per side although e0 is 0,87 V and 1,23 V — NYT "viivojen määrä kertoo vuon suuruuden" -> UUSI "viivojen määrä kertoo vuon suuruuden karkeasti; pienet erot näet lukemista".
- lesson.md:18 — one paragraph holds distance, figure key and ferrite plate — NYT one paragraph -> UUSI new paragraph at "Käämien taakse asetetaan".
- lesson.md:62 — long steel and aluminium paragraph — NYT one paragraph -> UUSI split before "Alumiini ja kupari eivät".

## fi/FY7/fy7-16/review/science.md

- inquiry.json:175 (howto) — B-tyyppinen tarkennus: 30 mm:n päässä (koe 1) ja säteellä 10 mm (koe 2) yhtään viivaa ei kulje vastaanottimen läpi, vaikka e₀ on 0,445 V ja 0,285 V. NYT: "joten vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden." -> UUSI: "joten vastaanottimen läpi kulkevien viivojen määrä kertoo vuon suuruuden likimain. Jos yhtään viivaa ei kulje läpi, vuo on pieni mutta ei nolla."
- inquiry.json:63 — sama palaute sanoo puolet hävinneen jo 9 mm:ssä, alle puolessa säteestä. NYT: "Kenttä heikkenee jyrkästi, kun etäisyys tulee käämin säteen suuruiseksi." -> UUSI: "Vuo vastaanottimen läpi pienenee jyrkästi jo käämin sädettä pienemmillä etäisyyksillä."
- inquiry.json:321 — NYT: "Lisäys verrataan" -> UUSI: "Lisäystä verrataan" (kieli).
- exit-ticket.json:8 — NYT: "ja kaksi kertaa kymmenesosaan on sadasosa." -> UUSI: "ja kymmenesosan kymmenesosa on sadasosa."
- lesson.md:198 — teorian mukaan lasi lämpenee kattilasta. NYT: "eikä sähköä johtamaton lasi lainkaan." -> UUSI: "eikä sähköä johtamaton lasi kuumene itsestään lainkaan."

## fi/FY7/fy7-16/review/visual.md

- [Minor] inquiry.json, koe-1 solution, Järkevyys (carried): NYT "vain yksi (keskilinjan kummallakin puolella)" -> UUSI "Kuvassa keskilinjan kummallakin puolella vastaanottimen läpi kulkee $3\,\text{mm}$:n päässä kuusi kenttäviivaa ja $20\,\text{mm}$:n päässä vain yksi".

## fi/FY7/fy7-2/review/pedagogy.md

- lesson.md:123 — "Kierrosaika on radan pituus …" still follows the r-graph lead-in and separates it from the figure — NYT "… ei halkaisijaa … Kierrosaika on radan pituus jaettuna vauhdilla." -> UUSI move the sentence before "Alla oleva kuvaaja näyttää säteen $r$".
- inquiry.json:403 — check 2 has the same geometry as the right panel of figure force-dir (B in, v right, force down), so it can be answered from memory — NYT "magneettikenttä osoittaa paperiin sisään" -> UUSI use "paperista ulos" (figure and feedback too, answer "Positiivinen").
- lesson.md:215 (figure syklotroni; approved drawing) — the path is red, the course's force colour, and B is grey, not its field colour — NYT red spiral, grey ⊙ -> UUSI path blue or neutral, ⊙ green (when the figure is next opened).
- sim readout (assets/sims/fy7/fy7-2, string "alapuolella") — NYT "aukon alapuolella" -> UUSI "raon alapuolella", the lesson's term.
- inquiry.json:332 — a display block splits the sentence in the Etsi virhe feedback — NYT "volteissa, $$…$$, ja opiskelija" -> UUSI "volteissa ($2{,}0\,\text{kV} = 2000\,\text{V}$), ja opiskelija".

## fi/FY7/fy7-2/review/science.md

- lesson.md:56 — the force also depends on E, so "vain" is literally too strong (the formula below is right) — NYT: "Voiman suuruus riippuu vain varauksen suuruudesta $|q|$, ei sen etumerkistä." -> UUSI: "Voiman suuruus riippuu varauksen suuruudesta $|q|$ ja kentän voimakkuudesta, ei varauksen etumerkistä."
- inquiry.json:328 (virhe, correct option's feedback) — 4,57 · 1,41 = 6,44, not 6,46; the final 6,46 cm is right — NYT: "$4{,}57\\,\\text{cm} \\cdot 1{,}41 = 6{,}46\\,\\text{cm}$" -> UUSI: "$4{,}57\\,\\text{cm} \\cdot \\sqrt{2} = 6{,}46\\,\\text{cm}$"
- assets/sims/fy7/fy7-2/sim.js, `readout.html` — F_m is the launch-speed value but stands beside "Vauhti nyt". With both fields on and unbalanced (v = 1,5 Mm/s, B = 0,15 T, E = 150 kV/m) it stays at 3,60·10⁻¹⁴ N while the F_m arrow shrinks below F_s (2,40·10⁻¹⁴ N). Only the closed calc box says so; both guided experiments keep the speed constant and are unaffected — compute the shown F_m from `vNow`, or label it "lähtövauhdilla".
- lesson.md:332 — the summary omits the equal-charge condition the theory states — NYT: "erottaa samalla vauhdilla liikkuvat ionit massan mukaan" -> UUSI: "erottaa samalla vauhdilla liikkuvat, yhtä suuren varauksen ionit massan mukaan"

## fi/FY7/fy7-5/review/pedagogy.md

- `inquiry.json` check-1 (ambiguous). NYT: "Käämi liikkuu suoraviivaisesti kääntymättä kokonaan homogeenisen kentän sisällä." -> UUSI: "Käämi on kokonaan homogeenisen kentän sisällä ja liikkuu suoraviivaisesti, eikä se käänny."
- `exit-ticket.json` q2. NYT: "kasvaa, kääntyy tasaisesti kaartuen huippuunsa hetkellä $t_1$ ja alkaa sitten pienentyä" -> UUSI: "kasvaa, saavuttaa pyöreän huipun hetkellä $t_1$ ja alkaa sitten pienentyä"
- `inquiry.json` koe-2 readings table. NYT: kierroksia "5,00", "20,0" -> UUSI: "5", "20" (a turn count is exact).
- `lesson.md` Induktiolaki paragraph is one dense block. NYT: "... Kierrokset ovat sarjassa ..." in the same paragraph -> UUSI: start a new paragraph there (units and minus sign).
- `inquiry.json` tarkistus-3, fourth criterion asks for something the prompt does not. NYT: "Selitä, miksi tangon päiden välille syntyy jännite, ja miksi jännite ei kasva rajatta" -> UUSI: add "Mitä tapahtuu, jos tanko on paikallaan?"

## fi/FY7/koe/review/pedagogy.md

- k2 c (`tasks.json`, `solutions.md` Hyväksytään myös): origon kautta piirretyt ääriarvosuorat (malli $r^2=kU$, kuten k7:ssä vaaditaan) antavat $(1{,}76\pm0{,}02)\cdot10^{11}$. NYT: (ei mainintaa) -> UUSI: "Origon kautta virhepalkkien sisään piirretyt suorat ja niistä saatu pienempi epävarmuus hyväksytään."
- k4 teksti: NYT: "Käämi pyörii tasaisesti homogeenisessa magneettikentässä" -> UUSI: "... magneettikentässä, akseli kohtisuorassa kenttää vastaan".
- k4 a detail: NYT: "peräkkäisten nollakohtien väli on $12{,}5\,\text{ms}$" -> UUSI: "joka toisen nollakohdan väli on $25\,\text{ms}$".
- k5 b conclusion: detail vaatii kertalukujen 2 ja 3 eron pohdintaa, jota ei kysytä. UUSI (tehtävän loppuun): "Ovatko tulokset yhtäpitäviä epävarmuuksien rajoissa?"
- k6 a, k7 b ja d details: NYT: "Muuntaa ..." -> UUSI: "Muunnin ...".
- k6 b: virta $600\,\text{A}$ on jo a:ssa laskettu; kysy mieluummin $110\,\text{kV}$:n puolen kierrosluku toisin päin annettuna.
- k7 (Osa 3): a ja b nimeävät Wienin lain ja tehtävä pysyy yhdessä luvussa (ohje: mallia ei nimetä, useita lukuja). UUSI a: "Sovita pisteisiin fysikaalisen mallin mukainen suora."
- Osa 1: taittumislaki (fy7-10) puuttuu koko kokeesta rajakulmaa lukuun ottamatta; e-kohdan oikea vaihtoehto erottuu pituudellaan.

## fi/FY7/koe/review/science.md

1. solutions.md, fy7-k6 d: the same list names the transformers' own losses, and with them B loses 177 kW, about 1,5 % of 12 MW. NYT: "Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä alle prosentin." -> UUSI: "Nämä eivät kuitenkaan muuta johtopäätöstä: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä muuntajien häviötkin mukaan lukien vain noin $1{,}5\,\%$."
2. solutions.md, fy7-k2 d: the magnetic force is perpendicular to both vectors for every angle; the condition belongs to the circle. NYT: "on kohtisuorassa sekä nopeutta että kenttää vastaan, kun nopeus on kohtisuorassa kenttään." -> UUSI: "on aina kohtisuorassa sekä nopeutta että kenttää vastaan. Tässä myös nopeus on kohtisuorassa kenttää vastaan."

## fi/FY7/koe/review/visual.md

- [Minor] solutions.md k4 a. NYT: "Käyrän ylin kohta on viiden voltin ruudukon kohdalla $15$ V ja $20$ V välissä, keskellä" -> UUSI: "Käyrän huippu on ruudukon $15\,\text{V}$:n ja $20\,\text{V}$:n viivojen puolivälissä".
- [Minor] solutions.md k5 b. NYT: "parhaana arviona ja luotettavin kertaluku" -> UUSI: "sen paras arvio ja luotettavin kertaluku".
- [Minor] solutions.md k7 e. NYT: "malliin, joka on mitattu vain välillä" -> UUSI: "malliin, jota on testattu vain välillä".
- [Minor] solutions.md k2 c. NYT: "mikä sopii säteen lukemaan $\pm 1$ mm" -> UUSI: "mikä sopii säteen lukuepävarmuuteen $\pm 1\,\text{mm}$".
- [Minor] solutions.md k7 c Sijoitus: `\tfrac` terms are tiny at 390 px -> `\dfrac`.

## fi/FY7/rutiinit/fy7-r-sauva/review/pedagogy.md

- `content/fi/FY7/rutiinit/fy7-r-sauva.json:7` — NYT: "kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan" -> UUSI: "kohtisuoraan ${{B}}\,\text{T}$:n magneettikenttää vastaan"
- Same line (and en) — the picture marks l as the rail separation, and the rod is longer. NYT: "${{l}}\,\text{cm}$ pitkä sauva liikkuu kiskoilla" -> UUSI: "Kiskot ovat ${{l}}\,\text{cm}$:n päässä toisistaan. Niitä vastaan kohtisuora sauva liukuu kiskoja pitkin" (en: "The rails are ${{l}}\,\text{cm}$ apart. A rod perpendicular to them slides along them").
- `fy7-r-sauva.json:17` (fi, en) — no real reasonableness check, and "small" is doubtful near 9,5 V. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Yksiköt sopivat: m/s · T · m = V. Kun nopeus kaksinkertaistuu, jännitekin kaksinkertaistuu." (en: "The units agree: m/s · T · m = V. Doubling the speed doubles the voltage.")

## fi/FY7/rutiinit/fy7-r-sauva/review/science.md

1. content/fi/FY7/rutiinit/fy7-r-sauva.json:7 (same in fi-easy), `jannite` — e = vBl also needs the rod perpendicular to the field and to its motion; the picture shows it, the text does not (`nopeus` says it). NYT: "kohtisuorassa ${{B}}\\,\\text{T}$:n magneettikenttää vastaan." -> UUSI: "kohtisuorassa ${{B}}\\,\\text{T}$:n magneettikenttää vastaan. Sauva on kohtisuorassa kenttää ja liikesuuntaa vastaan." EN: add "The rod is perpendicular to the field and to its motion."
2. Same files:17 — answers reach 9.52 V and 118 of 300 exceed 1 V, so "pieni" is no check for every row. NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Jännite on alle kymmenen volttia, kuten näin lyhyellä sauvalla ja näillä nopeuksilla voi odottaa." EN: "The voltage is below ten volts, as expected for such a short rod at these speeds." fi-easy: "Jännite on alle kymmenen volttia. Se sopii lyhyelle sauvalle."
3. Picture — the rod reaches slightly past the rails while l marks the rail spacing; the text calls l the rod's length. No wrong answer follows.

## fi/FY7/rutiinit/fy7-r-sauva/review/visual.md

- [Minor] content/{fi,en}/…/fy7-r-sauva.json, jannite step 7 — NYT: "Jännite on pieni, mutta se kasvaa suoraan verrannollisesti nopeuteen." -> UUSI: "Jännite on alle $10\,\text{V}$, mikä on tällaiselle sauvalle järkevää. Se on suoraan verrannollinen nopeuteen."
- [Minor] fi, en, fi-easy, jannite step 5 — at 360 px the line can break between the length and 0,01 m. NYT: "\cdot{{l}}\cdot0{,}01\,\text{m}$" -> UUSI: "\cdot{ {{l}}\cdot0{,}01\,\text{m} }$"
- [Minor] for science: jannite tilanne does not say the rod is perpendicular to the field and its motion. NYT: "kohtisuorassa ${{B}}\,\text{T}$:n magneettikenttää vastaan." -> UUSI: "${{B}}\,\text{T}$:n magneettikentässä. Kenttä on kohtisuorassa sauvaa ja sen liikettä vastaan."

## fi/FY7/sovella/review/pedagogy.md

- fy7-s1 a: kuvan analysointimagneetin ylöspäin kaartuva rata (sama kentän suunta) paljastaa $\overline{F}_\text{m}$:n suunnan. Rata tarvitaan d-kohtaan, joten vaadi perustelu. `sovella/tasks.json` NYT: "osoittaa ylöspäin, sähköinen voima alaspäin." -> UUSI: "osoittaa oikean käden säännön mukaan ylöspäin, sähköinen voima alaspäin."
- fy7-s3 e: painoon vertaamista ei kysytä. `solutions.md` Hyväksytään myös, UUSI: "Myös muu perusteltu vertailukohta voiman suuruudelle hyväksytään."
- fy7-s4 c: kysymys nimeää mallin. NYT: "Kuinka suuri on tämän rajapinnan rajakulma? Kuinka suuri saa olla" -> UUSI: "Kuinka suuri saa olla" (rajakulma jää rubriikkiin).
- `docs/coverage/FY7.md`: ainoa raportoitu aukko (kuvaajan laatiminen, 2 p) on todellinen; vain s5 a paikkaa sitä. Lisäksi polarisaatio ei esiinny Sovella-tehtävissä.
- fy7-s1 d `solutions.md`: NYT: "Kentän on oltava $B \approx 0{,}207\,\text{T}$ ja $\Delta x \approx 7{,}2\,\text{cm}$: boori-10-ionit" -> UUSI: "Kentän on oltava $B \approx 0{,}207\,\text{T}$. Etäisyys on $\Delta x \approx 7{,}2\,\text{cm}$: boori-10-ionit".
- fy7-s4 e: NYT: "levyn spektrin huipun" -> UUSI: "aihion spektrin huipun".

## fi/FY7/sovella/review/science.md

1. solutions.md, fy7-s1 d (Järkevyys): the task gives no slit size. NYT: "Ero on paljon raon kokoa suurempi, joten magneetti erottaa isotoopit varmasti." -> UUSI: "Magneetti erottaa isotoopit, kun rako on selvästi tätä eroa kapeampi."
2. solutions.md, fy7-s5 d: the second order of 589 nm exists only below about 850 lines/mm. NYT: "Siksi tarvitaan lisäksi tiheämpi hila, jossa kulmat ovat suurempia, tai tarkempi goniometri." -> UUSI: "Siksi tarvitaan lisäksi tarkempi goniometri tai tiheämpi hila, jossa kulmat ovat suurempia (toinen kertaluku näkyy vain, kun viivoja on alle noin $850$ millimetrillä)."
3. solutions.md, fy7-s5 d: averaging the two sides removes the tilt error only to first order. NYT: "mikä poistaa hilan kallistuksen aiheuttaman virheen" -> UUSI: "mikä pienentää hilan kallistuksen aiheuttamaa virhettä"
4. solutions.md, fy7-s3 d: ρ is resistivity in part a. NYT: "$m = \rho l A = 2700" -> UUSI: "$m = \rho_\text{Al} l A = 2700"
5. tasks.json, fy7-s4 e (new): the spectrum in part a is the slab's, not the plate's. NYT: "vähän levyn spektrin huipun" -> UUSI: "vähän aihion spektrin huipun"
6. solutions.md, fy7-s4 a (new): part d separates surface and inside. NYT: "Aihion lämpötila on" -> UUSI: "Aihion pinnan lämpötila on"

## fi/FY7/sovella/review/visual.md

- [Minor] tasks.json s4 e (new text). NYT: "vähän levyn spektrin huipun aallonpituudella" -> UUSI: "vähän aihion spektrin huipun aallonpituudella" ("levy" can be taken for the window pane).
- [Minor] fy7-s1-implanter: the label $\overline{B}$ touches the chamber frame -> move it about 8 px inward.
- [Minor] s5 d. NYT: "Kulmina ero on vain $20{,}64^\circ$ ja $20{,}70^\circ$ eli noin $0{,}05^\circ$" -> UUSI: "Maksimit ovat kulmissa $20{,}64^\circ$ ja $20{,}70^\circ$, joten eroa on vain noin $0{,}05^\circ$".
- [Minor] s4 e. NYT: "kumpikin kääntää aallon" -> UUSI: "kumpikin kääntää aallon vaiheen".
- [Minor] s1 d Vastaus. NYT: "$B \approx 0{,}207\,\text{T}$ ja $\Delta x" -> UUSI: "$B \approx 0{,}207\,\text{T}$, ja $\Delta x".

## fi/tutkimukset/fy10-heiluri/review/visual.md

- [Minor] (still open) prerequisites list "Jousivärähtelijä ja heiluri" twice.

## fi/tutkimukset/fy10-hissi/review/visual.md

(none)

## fi/tutkimukset/fy10-hitausmomentti/review/pedagogy.md

- investigation.md line 263: "Pidä kiinni akselin kahvasta, kunnes naru kannattaa renkaan" comes after "havainnoi"; it would read in order before "Ripusta".

## fi/tutkimukset/fy10-hitausmomentti/review/visual.md

- [Minor] teacher.md, Valmistelu and Turvallisuus: the student page now lists string for the extension and has a rope check, the teacher note has neither. Teacher decides whether to add "tukevaa narua" and the check.
- [Minor] investigation.json, Kulmanopeus: "lyhyt selitys on tällä sivulla" appears twice in one entry; shorten `missing` to "ei FY5:n luvuissa".

## fi/tutkimukset/fy10-hyppy/review/visual.md

(none)

## fi/tutkimukset/fy10-jaahtyminen/review/pedagogy.md

- investigation.md line 155 (guided): the link between mixing to just over 60 °C and starting at about 55 °C is only implied by "odota hetki". NEW end of that sentence: "..., ennen kuin aloitat ajanoton noin $55\,{}^\circ\text{C}$:n lämpötilassa."

## fi/tutkimukset/fy10-jaahtyminen/review/visual.md

(none)

## fi/tutkimukset/fy10-jousivakio/review/visual.md

(none)

## fi/tutkimukset/fy10-kaasu/review/visual.md

- [Minor] (still open) hero webp: 1-2 px step at the laptop base seam, visible only enlarged.

## fi/tutkimukset/fy10-kondensaattori/review/visual.md

(none)

## fi/tutkimukset/fy10-mikroaaltouuni/review/visual.md

- [Minor] investigation.md line 17 sends the reader to "Suunnittele", whose Turvallisuus paragraph sends back to the top list. NEW "noudata sivun alun ja kohdan Suunnittele turvallisuusohjeita".

## fi/tutkimukset/fy10-muuntaja/review/visual.md

- [Minor] "true RMS -mittari" breaks after "RMS -" at 390 and 1280 px: use a non-breaking hyphen (U+2011).

## fi/tutkimukset/fy10-planck/review/visual.md

(none)

## fi/tutkimukset/fy10-taitekerroin/review/pedagogy.md

- Safety list (teacher's wording, teacher decides): "säteiden puolelle" does not say which side; NEW: "Aseta kappaleen ympärille varjostimet, joihin ...".

## fi/tutkimukset/fy10-taitekerroin/review/visual.md

- [Minor] investigation.json equipment: one long bullet holds two different screens; split before "pystyssä pysyviä" (NEW second bullet "pystyssä pysyviä himmeäpintaisia varjostimia, esimerkiksi pahvia, taittuneen ja heijastuneen säteen pysäyttämiseen").
- [Minor] safety item: "säteiden puolelle" is vague. NEW "Aseta varjostimet niin, että taittunut ja heijastunut säde pysähtyvät niihin kaikilla tulokulmilla."

## fi/tutkimukset/fy10-uppokuumennin/review/pedagogy.md

- investigation.md line 216: "hyötysuhde muuttuu ilman, että pisteet hajoavat" can read as the real efficiency changing. NEW: "tulos on väärä, vaikka pisteet eivät hajoa".

## fi/tutkimukset/fy10-uppokuumennin/review/visual.md

- [Minor] (still open) Laajennus: "Puhtaimmin eristyksen vaikutusta voit tutkia" is awkward.

## fi/tutkimukset/fy10-vesivoima/review/pedagogy.md

- teacher.md, losses bullet: "ja pieneltä osin ääneksi" reads as belonging to the resistance item. NEW: "sekä pieneltä osin ääneksi".

## fi/tutkimukset/fy10-vesivoima/review/visual.md

(none)

## fi/tvt/tvt-kuvaaja/review/science.md

- Still open from the previous report, not blocking: step 5 does not say that the uncertainty of a calculated quantity such as T² follows from ΔT, roughly 2T·ΔT; "riippuvuus on tasainen" (line 136) can be read as "constant".

## fi/tvt/tvt-kuvaaja/review/visual.md

(none)

## fi/tvt/tvt-taulukkolaskenta/review/visual.md

- [Minor] "Tarkista ennen kuin jatkat": the exception seems to cover the name too. NEW "Jokaisella sarakkeella on nimi ja yksikkö (yksiköttömällä suureella, kuten sinillä tai logaritmilla, vain nimi)."
- [Minor] (still open) step 6: column name `a` renders as a stray plain letter.

## Raportit ilman Polish-huomioita

en/FY7/fy7-2/review/visual.md, fi-easy/FY7/fy7-2/review/visual.md, fi/FY7/fy7-2/review/visual.md, fi/tutkimukset/fy10-heiluri/review/pedagogy.md, fi/tutkimukset/fy10-heiluri/review/science.md, fi/tutkimukset/fy10-hissi/review/pedagogy.md, fi/tutkimukset/fy10-hissi/review/science.md, fi/tutkimukset/fy10-hitausmomentti/review/science.md, fi/tutkimukset/fy10-hyppy/review/pedagogy.md, fi/tutkimukset/fy10-hyppy/review/science.md, fi/tutkimukset/fy10-jaahtyminen/review/science.md, fi/tutkimukset/fy10-jousivakio/review/pedagogy.md, fi/tutkimukset/fy10-jousivakio/review/science.md, fi/tutkimukset/fy10-kaasu/review/pedagogy.md, fi/tutkimukset/fy10-kaasu/review/science.md, fi/tutkimukset/fy10-kondensaattori/review/pedagogy.md, fi/tutkimukset/fy10-kondensaattori/review/science.md, fi/tutkimukset/fy10-mikroaaltouuni/review/pedagogy.md, fi/tutkimukset/fy10-mikroaaltouuni/review/science.md, fi/tutkimukset/fy10-muuntaja/review/pedagogy.md, fi/tutkimukset/fy10-muuntaja/review/science.md, fi/tutkimukset/fy10-planck/review/pedagogy.md, fi/tutkimukset/fy10-planck/review/science.md, fi/tutkimukset/fy10-taitekerroin/review/science.md, fi/tutkimukset/fy10-uppokuumennin/review/science.md, fi/tutkimukset/fy10-vesivoima/review/science.md, fi/tvt/tvt-kuvaaja/review/pedagogy.md, fi/tvt/tvt-taulukkolaskenta/review/pedagogy.md, fi/tvt/tvt-taulukkolaskenta/review/science.md

## TÄRKEÄ, vanha fysiikkavirhe (tiedekatselmoija, delta 2026-12-23; katselmoijan mukaan täydessä katselmoinnissa luokka A): fy7-2-harjoitukset, "magneettinen voima ei kiihdytä"

Magneettinen voima antaa normaalikiihtyvyyden; vain vauhti pysyy vakiona. Korjattava fi, en ja fi-easy yhtä aikaa (suomessa exercises.json:247, solutions.md:54 ja :152). Englannin ehdotukset:

- exercises.json:247 (L2-07): NYT "so it does no work and does not accelerate the particle" -> UUSI "so it does no work and does not change the speed of the particle; it only turns the direction of the velocity"
- solutions.md:158: NYT "Nor does the magnetic force accelerate the particle, because it is perpendicular to the velocity" -> UUSI "Nor does the magnetic force increase the speed of the particle, because it is perpendicular to the velocity"
- solutions.md:56: NYT "The field neither accelerates nor brakes the proton" -> UUSI "The field neither speeds up nor slows down the proton"

Lisäksi L2-05: suomen solutions.md:134 perustelee "joten"-sanalla, että 210 eV:n energian vuoksi suihku kulkee törmäyksittä; englannista perustelu on jo poistettu.

## B 983: tehty haarassa claude/fy7-voima (fi, en, fi-easy)

fy7-2: inquiry.json:68 (sama sanamuoto, "ei jarruta eikä kiihdytä" -> "ei kasvata eikä pienennä vauhtia"), harjoitusten L2-07-palaute, solutions.md:54 ja :152 (en :56, :158), L2-05:n "joten" pois.
Ei muutettu: fy7-4 exercises.json:69 (rajattu "kulkusuunnassa", oikein). Muita osumia FY7:n luvuissa, kokeessa ja rutiineissa ei ollut.
