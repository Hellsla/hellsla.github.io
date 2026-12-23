VERDICT: FAIL
CONTENT-HASH: 46d2b151c166aab0

## Blocking
- content/fi-easy/FY7/fy7-16/inquiry.json:218 (koe-1 question): the answer is shown before the student acts. The table has the column "osuus (%)" (line 211) and the sim readout says "Osuus 3 mm:n arvosta 19,7 %", so "Laske taulukkosi jännitteistä" is only copying. NYT: "Kuinka monta prosenttia $3\\,\\text{mm}$:n etäisyyden jännitteestä on jäljellä, kun etäisyys on $20\\,\\text{mm}$? Laske taulukkosi jännitteistä." -> UUSI: "Kuinka moninkertainen jännite on $10\\,\\text{mm}$:n etäisyydellä verrattuna jännitteeseen $30\\,\\text{mm}$:n etäisyydellä? Laske taulukkosi jännitteistä." Answer 4.40 (1,957 V : 0,4447 V), unit empty; update hints, mistakes (reversed ratio 0.227) and solution. The same change is probably needed in the other language versions.

## Polish
- content/fi-easy/FY7/fy7-16/lesson.md:56: NYT: "Pohjaan ei kuitenkaan synny yhtä tavallisen käämin kierrosta. Muuttuva magneettikenttä synnyttää pohjaan monta pyörrevirtojen reittiä." -> UUSI: "Pohja ei kuitenkaan ole tavallinen käämi, jossa on selvät kierrokset. Pyörrevirrat voivat kulkea pohjassa monta reittiä."
- content/fi-easy/FY7/fy7-16/lesson.md:24: "Siksi" seuraa kuvan väritietoja eikä syytä. NYT: "...piirretty tummemmin. Siksi laturin ja puhelimen väli on vain muutamia millimetrejä." -> UUSI: siirrä lause edellisen kappaleen loppuun lauseen "Silloin vuo ja jännite pienenevät jyrkästi." jälkeen.
- content/fi-easy/FY7/fy7-16/lesson.md:166: aliotsikko on kaavaotsikon "Vaimennus desibeleinä" alla. NYT: "## Kaava: Vaimennus desibeleinä" -> UUSI: "## Kaava: Vaimennus desibeleinä ja laturin jännite".
- content/fi-easy/FY7/fy7-16/lesson.md:80: NYT: "nopeasti samalla kelan virralla" -> UUSI: "nopeasti, vaikka kelan virta on sama".
- content/fi-easy/FY7/fy7-16/inquiry.json:108,140: neljä ennustetta on paljon yhteen tuntiin, ja ennusteiden 3 ja 4 palaute tulee vain lukemalla. NYT: "id": "ennuste-kuitu" (pakollinen) -> UUSI: "optional": true.

## Checked
- Read in full (packet): lesson.md text, all of inquiry.json including solutions, exit ticket, sim-spec, slot and glossary.
- Figures: own 390 px captures of the lesson's figures; simulation at 390 and 1280 px, and at z = 20 mm; hero at 390.
- Computed with own code: e0 (elliptic integrals) at z = 3, 9, 10, 20, 30 mm and R1 = 10...40 mm; all quoted values agree.
- Computed: koe-1 19,7 %; mittaus-lataus 47,3 % and 80 %; siirto 0,775 mT; tarkistus-2 25,1 %; worked example 50 µW; 50 km pysahdy 13 %; graph values; 1,6 % at 100 km; 4,9 µs/km; listed mistake values.
- Not read: exercises, old reports, figure SVG source.
