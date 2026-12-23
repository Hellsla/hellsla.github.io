VERDICT: PASS
CONTENT-HASH: 424a3e4ec47c7b06

## Blocking
None.

## Polish
- isotopes.js, `decayNote`, codes ending in "?" (within the sliders: H-6, H-7, Be-13, B-16, N-10, F-14, Mg-37): "its half-life is … Its decay has not been observed" looks contradictory, because a measured half-life comes from the decay. What is unconfirmed is the decay mode: "How it decays has not been confirmed; it is expected that …".
- Be-8: "the nucleus emits an alpha particle" is right, but what is left is also an alpha particle; "splits into two alpha particles" is clearer.

## Checked
Delta f811d9ee..HEAD.
- Decay data: Wikipedia's isotope tables were read by script for Z ≤ 26 and compared with the "decay" table: no conflict in the main mode among the rows that could be read. Hydrogen was read by hand: H-4 n, H-5 2n; H-6 and H-7 "not experimentally observed". Be-7 EC, Be-8 α, He-5 n are right.
- The model test passes (10478 checks), but its reference has the same origin (mendeleev) as the data. NUBASE2020 itself could not be read. Heavier nuclides were checked only against that reference.
- Nuclides outside the table no longer get a beta sentence. "More/fewer neutrons than any stable isotope" is computed correctly.
- Two protons: pp and nn are unbound, pn is bound (deuteron); "a little more strongly" agrees with "almost equally" in the prediction feedback.
- Diameter ratio: hydrogen 1/60 000 (105.8 pm / 1.72 fm = 61 700), uranium 156 pm / 7.44 fm = 21 000 with R = 1.2 fm·A^(1/3). "About 1/60 000 to 1/20 000" is right and agrees with gold in the atom unit.
- Builder run in node, not in a browser.
- Outside the delta, still open from the audit: A5 ("This is why light stable nuclei have N ≈ Z").
- Merge delta (3f43e997) against the version passed above (4733e9ad29352460): only "your notes" became "your notebook" in the reflection line of one inquiry.json prompt; no physics, number, option or answer changes.
