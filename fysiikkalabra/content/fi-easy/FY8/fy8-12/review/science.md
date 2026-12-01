VERDICT: FAIL
CONTENT-HASH: 11e76913f138962a

## Blocking
- lesson.md:59 (pysähdy task, solution) — A, quantitative: the solution says "enintään-arvo pyöristetään alas" and then gives "enintään 4761 molekyyliä eli noin 4,8·10³". The value 4,8·10³ is larger than the maximum, so it breaks the sentence's own rule and the house rule that an "enintään" value is rounded down. The four figures of "4761" also claim more precision than the data give: 6,0·10⁴ eV has two significant figures. — Fix: "$n = \tfrac{6{,}0\cdot10^{4}\,\text{eV}}{12{,}6\,\text{eV}} \approx 4762$. Enintään-arvo pyöristetään alas: fotoni voi ionisoida enintään noin $4{,}7\cdot10^{3}$ molekyyliä", which is what the version I passed said.
- lesson.md:63 — A, causality: the new clause "Osa jää myös irronneiden elektronien liike-energiaksi, ja se kuluu vasta myöhemmin uusiin ionisaatioihin" is given as the reason why W ≈ 34 eV is larger than the ionisation energy. If that kinetic energy went into new ionisations, those ion pairs would be counted too, and W would not grow. The real reason is different. The secondary electrons also excite molecules, and the slowest ones can no longer ionise, so their energy stays in the medium without making ion pairs. — Fix: "Osa jää irronneiden elektronien liike-energiaksi. Siitä osa kuluu myöhemmin uusiin ionisaatioihin, mutta hitaimmat elektronit eivät enää pysty ionisoimaan, vaan niiden energia jää aineen sisäenergiaksi."

## Polish
- exit-ticket.json:7 — "Lyijyn puoliintumispaksuus on gammasäteilylle 5,5 mm" holds for the 662 keV gamma rays of Cs-137, as the table says. Consider adding "cesium-137:n" so that the question does not suggest one value for every gamma energy.

## Checked
- I recomputed the numbers in one script. 60 000/12,6 = 4761,9 (rounded down, 4,7·10³). In the exit ticket, 11 mm / 5,5 mm = 2 half-value thicknesses, so (1/2)² = 25 %. Am-241: 5,49 MeV/34 eV = 1,6·10⁵ ion pairs.
- The exit ticket's alpha/gamma explanation is right: dense ionisation and a range of a few cm in air for alpha; a neutral photon, the same fraction removed by every layer, and no thickness that stops gamma completely. It agrees with the theory.
- inquiry.json ennuste-1, correct option: the sim's background is 4 pulses per 10 s (sim.js header), so "tausta on noin 4 pulssia" matches the model, and 9 next to 535 is correctly called negligible. This settles my earlier polish item.
- The new "Ilmassa = kantama" sentence agrees with the table: alpha a few cm, beta metres, and "ei kantamaa" for gamma and neutrons.
- Broad-beam buildup: "the difference grows with thickness and beam width" is right.
- Compton and lead–X-ray wording: photoelectric absorption dominates in Pb at X-ray energies and grows strongly with Z. This is consistent with the dominance ranges.
- Misconception: the condition "alle noin 10 MeV" is correct. Photonuclear thresholds of common nuclei lie above about 8 MeV, and 10 MeV is the sterilisation limit for electrons. This settles my earlier polish item.
- The definitions of activity (decays per second), radionuclide, thin GM window and scintillator are correct.
