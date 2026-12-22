VERDICT: PASS
CONTENT-HASH: 7c08baaf28819981

Delta review of the changed tasks under B 312; the rest not re-judged.
CONTENT-HASH: n/a (delta of criteria texts, no hash in packet check)

## Blocking
None.

## Polish
- [Minor] s4 graph_axes: "Vaaka-akselilla on ... ja pystyakselilla ..., ja asteikko on tasavälinen" is a little long for an easy-language text; optional split into two sentences.

## Checked
- s1 part c reasonableness criterion now reads "samaa suuruusluokkaa kuin epävarmuudet $0{,}16\,\text{s}$ ja $0{,}19\,\text{s}$. Siksi välien päällekkäisyys on odotettavaa." The false "yhtä suuri kuin" is gone. The model solution and the fi packet agree.
- Other changed criteria (s1 conclusion, s2 graph_read, assumptions, uncertainty, s3 graph_axes, calculation, assumptions): every number and unit is in LaTeX with a thin space, the decimal comma is used, the sentences are shorter, and the wording matches fi. No malformed formulas.

## Layout re-review (B 312, formulas moved into aligned blocks, no change to numbers or physics)

## Blocking
None.

## Polish
- Display block ends with a comma or full stop at line start of the following text; acceptable, same pattern as other units' sovella aligned blocks.

## Checked
Diff only (solutions.md 1 block, tasks.json 2 blocks): aligned blocks well-formed, `\\` row breaks, units upright with `\,`, numbers identical, sentence continues correctly after the block, the three languages consistent.
