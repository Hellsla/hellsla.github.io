VERDICT: PASS
CONTENT-HASH: d15ab4b683dca6af

(Audit, full, round 1, fi-easy, also judged against NOTES.md §12.)

## Blocking
- none

## Polish
- [Minor] sovella/solutions.md, s2 (task "Matkustajan turvavyö", capture stage-sovella-390-8, "Muunnokset"): the line "ja lopuksi $1\,\text{N} = 0{,}001\,\text{kN}$" is an unexplained fragment for an S2 reader. Fix: "Muunna lopuksi newtonit kilonewtoneiksi: $1\,\text{N} = 0{,}001\,\text{kN}$."
- [Minor] unit.md "Liikemäärä ja impulssi": the sentence "Kun ulkoisten voimien impulssi on niin pieni, ettei sillä ole merkitystä," ends with a comma before the display formula and does not say what follows (capture selita-1280-3). Fix: "…merkitystä, liikemäärä säilyy:" before the formula.
- [Minor] solutions and hints (stage-sovella-390-5, -8; tarkista-390-1): units in chains alternate between flat "$\text{m/s}$" and stacked "$\tfrac{\text{m}}{\text{s}}$" (e.g. "$(20\,\tfrac{\text{m}}{\text{s}})^2$", "$11{,}11\,\tfrac{\text{m}}{\text{s}}$" beside "$11{,}1\,\text{m/s}$"). The stacked form is small on a phone. Fix: one form in a chain.
- [Minor] figures "pysahtyminen", "tuuli" and the force–time graph (selita-390-4, -7; sovella-390-5): labels at 17–24 px of the viewBox render at about 10–14 px on a phone, and the tick numbers of the force–time graph are the smallest. Within the house rule, but borderline; the graph's axis labels could be 24 px or more.
- [Minor] stage "Teoria", the Johda itse boxes: the shared row "Mikä vaihe oli sinusta vaikein?" appears below a derivation, which has no solution steps like Sovella. This is a shared component, so for the template owner, not the unit.

## Checked
- Opened: intro-390, intro-1280, selita-390-1…7, selita-1280-3, ennusta-390-1, tutki-390-1, sovella-390-1, -2, -5, -8, sovella-1280-4, exercises-390, tarkista-390-1. I did not open the contact sheets, the teacher captures or the other 1280 parts. This is a full-scope sample, not every capture.
- Figures seen in context: hero, kartta, tormays, pysahtyminen, tuuli, the force–time graph. No clipping or overlap, units on the axes, palette consistent (velocity blue, energy bars, section colours).
- The built page (preview/fi-easy) has no decimal point in the text (a regex found only task numbers like 3.3-1), no katex-error, and numbers with units are in LaTeX. Plain units appear only in aria-labels.
- Source read: unit.md, the formulas, the derivations, the Yleisiä virheitä list.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
