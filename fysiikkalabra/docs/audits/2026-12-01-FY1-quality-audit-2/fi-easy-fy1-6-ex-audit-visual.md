VERDICT: PASS
CONTENT-HASH: bbb119c55d2a3d4c

## Blocking
- none

## Findings (audit)
- [Minor] `exercises/solutions.md` Kaava rows, e.g. 6-2 and 6-3 (open-exercises-1280-1, -2) — the chain `g = \dfrac{\Delta v}{\Delta t} = \dfrac{v}{t}` followed by `v = g t` in one aligned block puts two different `=` columns together (6-3: the `v = g_Kuu t` row is not aligned with the rows above). Fix: place the rearranged formula in a separate block or align on the `=` with `&`.
- [Minor] 6-2 and 6-3 Kaava block — fraction rows crowd each other (see audit of the lesson). Shared component.
- [Minor] 6-20 task text — "Vapaassa pudotuksessa ilman ilmanvastusta pallon nopeus olisi suurempi" repeats "ilman ... ilmanvastus"; suggest "Jos ilmanvastusta ei olisi, pallon nopeus olisi suurempi."

## Checked
- open-exercises-1280-1, -2 (L1, apple figure), L2-1280-3 (6-13 etc.), L3-1280-1 and -3 (6-3, 6-18, 6-20) at 1280 px with every solution open.
- Not opened: `two-planets` and `light-gates` figure captures, remaining exercise parts; layout checks cover them per the packet.

## Notes
Answers use units in LaTeX, significant-figure justifications stated, task text reads situation then question, the apple figure matches its alt text and gives no answer.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
