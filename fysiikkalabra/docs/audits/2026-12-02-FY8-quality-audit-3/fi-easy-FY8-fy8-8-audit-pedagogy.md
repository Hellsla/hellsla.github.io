# Pedagogy audit: fi-easy FY8 fy8-8 (full, lesson and exercise set)
CONTENT-HASH at start: 8809b63ca9adf858 (`reviews.py hash fy8-8 --lang fi-easy`; same at end).
Captures opened: contact-1.png (#1-#12), contact-2.png (#13-#24) only. Not opened: 1280 px captures, solution-open captures, level 2-3 exercise captures; layout and 360 px are not judged beyond what these two sheets show. Class legend (assumed): C = content/structure change, T = text/wording change.

## Critical
None.

## Major
1. **Dense side-topic paragraph, S2 §12.3/§12.5, workload.** `lesson.md`, "Ytimen energiatasot ja gammaspektri", paragraph 2: "Fotonienergioiden summa jää tasosta noin $0{,}1\,\text{keV}$. Suurin osa erosta on pyöristystä. Rekyyli eli ... on vain noin $0{,}03\,\text{keV}$. Myös alfahiukkasilla on vain tietyt energiat. Beetahiukkasten energiat sen sijaan jakautuvat jatkuvasti ..." The sentence about "jää tasosta" is opaque, and rounding, recoil, alpha energies and the beta continuum (about four ideas, six numbers) sit in one block beside the worked data. None serves the slot's goal. Fix: keep two lines on Co-60 levels; move recoil/rounding to a closed box or drop; split the beta/alpha remark into its own short paragraph with "eli" explanations. Class T.
2. **"tytärydin"/"emoydin" used before being explained.** `lesson.md`, first Pysähdy ("Mikä on tyttärytimen massaluku ja järjestysluku?") precedes the only definition: "Tässä X on emoydin, Y on tytärydin" (electron-capture paragraph), with no "eli". For an S2 reader the key word of the whole chapter is undefined at first use (§12.3). Fix: at the first use in "Alfa-, beeta- ja gammahajoaminen" write "ydin, joka hajoaa (emoydin), ja ydin, joka syntyy (tytärydin)". Class T.

## Minor
1. `lesson.md`, `inquiry.json`: "tyttärytimen" (5 places) is a spelling error; the other files use "tytärytimen". Fix: "tytärytimen".
2. `inquiry.json` ennuste-1: the prompt gives the alpha particle's make-up ("kaksi protonia ja kaksi neutronia"), so the answer follows by subtraction; koe-1 mostly confirms it. The interesting misconception (same element, lighter isotope) is the one worth arguing about. Fix: ask the prediction without the make-up, or ask "Pysyykö alkuaine samana?" first. Class C if done.
3. `inquiry.json` "sarja"/"hajoamissarja" is used in koe-1, the sim and ennuste feedback before any sentence says that a daughter nucleus can decay again. Fix: one sentence in the sim lead or koe-1 intro.
4. `inquiry.json` gammaspektri task: the figure labels both peaks and the hint says "laske energiat yhteen", so the demand is one addition. Acceptable as an opening; the task also precedes the theory on nuclear levels. Fix: drop the labels from the figure's variant or move the hint behind the second step.
5. `meta.json` key_concepts "isotooppi": "Saman alkuaineen ydin, jossa on eri määrä neutroneja." lacks "kuin toisessa saman alkuaineen ytimessä". Fix: "Saman alkuaineen ytimet, joissa on eri määrä neutroneja, ovat toistensa isotooppeja."
6. Unexplained words for S2: "sieppaa" (elektronisieppaus), "alaindeksien summa" (varausluku), "antineutriino/neutriino", "kalibroimalla" (L2-07). Fix: add "eli ..." the first time.
7. `exercises.json` L2-05 c: "β⁺-hajoaminen" is plain Unicode, not LaTeX (`$\beta^+$`).
8. `exercises.json` L1-08 has two parts including a justification inside a level 1 task ("one step"); acceptable as a concept task, but the justification is not auto-checked. Fix: mark b) as self-assessed or move to level 2.
9. `solutions.md` L2-03: the shown value "$293\,500$" is then rounded to "noin $293\,000$"; show "$2{,}935 \cdot 10^{5}$" or the unrounded ratio so the rounding is visible.
10. The hook's "Näyte toimii näin vuosikymmeniä" is never picked up; fine for this slot, but a one-line pointer to the next chapter (puoliintumisaika) would close it.

## What works
Hook through Pohdinta with an optional retrieval item; staged 7-step example; two clear predictions with option feedback that repairs the "electron was inside" misconception; the sim answers the prediction with real NNDC data; exit ticket tests the core rule; level 3 tasks (L3-04, L3-06) need real reasoning; key_concepts present (5, within 25 words). Figures in contact-1 are legible, labelled and sit by their paragraphs; the 390 px captures show no clipping.

## Scores
- 2 Activities fit the topic: 4
- 3 Lesson form (figures, text, staged example): 4
- 4 Exercises, solutions, exit ticket: 4
- 5 Finnish / S2 clarity: 3
- 6 Phone usability (from the two sheets seen): 4
