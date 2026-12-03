# Visual audit: fy9-kaasut (unit, fi), round 1, mode audit (full)
CONTENT-HASH: c4d5780e8f5b63b7 (start and end)

## Critical
- none.

## Major
- [Major, verification gap, not a defect] `sovella/solutions.md` figures `fy9-kaasut-s3-graph`, `fy9-kaasut-s3-extra`, `fy9-kaasut-s6-vaaka`, `fy9-kaasut-s6-pysty` — evidence: the figure inventory lists them (lines 131–285, 422–459), but the packet's captures (`review/shots/*`, built from the unit page) contain none of them, and `reviews.py hash units/fy9-kaasut-sovella` reports "no lesson folder". I could not open them, so axes, error bars, the dashed extrapolation, the "−279 °C" label box and the force arrows (`\overline{G}`, `\overline{F}_\text{p}`, `\overline{N}`, `\overline{F}_{\mu 0}`; force and acceleration colours) are unjudged. Proposed fix: capture the Sovella solution page (all solutions open, 390 and 1280 px) and review those four figures. No error is assumed.

## Minor
- [Minor] `unit.md` Kaava section, units without numbers written plain: "paine (Pa)", "voima (N)", "pinta-ala (m²)", "tilavuus (m³)", "ainemäärä (mol)", "(kg/m³)", "(J)", while the same section has `($\text{J}$)` for $Q_1$, $W$, $Q_2$ — evidence: selita-390-3 and selita-1280-3 show "(m³)", "(J)" in sans type next to roman-maths "(J)". Fix: write `$\text{Pa}$`, `$\text{N}$`, `$\text{m}^2$` … consistently (not a number-with-unit case, hence Minor).
- [Minor] `unit.md` "Lämpövoimakone voisi…" paragraph and the Pysähdy box: the box asks "aina alle $100\,\%$" and the paragraph repeats "Osa lämmöstä on aina luovutettava kylmempään, joten … jää selvästi alle $100\,\%$:n." — repetition; "selvästi" is not backed by anything. Fix: drop the repeated sentence's first half and "selvästi", e.g. "Mitä pienempi lämpötilaero $T_1 - T_2$ on suhteessa lämpötilaan $T_1$, sitä pienemmän osan lämmöstä kone voi muuttaa työksi."
- [Minor] Ydinajatus: "Tämän tunnin tehtävät kiertyvät yhden suureen ympärille" — "kiertyvät" is unidiomatic. Fix: "keskittyvät yhden suureen ympärille". Also "kaasulait ovat verrannollisuuksia, jotka alkavat absoluuttisesta nollapisteestä" is stiff; "kaasulaeissa suureet ovat verrannollisia vain kelvinlämpötilaan" is clearer.
- [Minor] Figure `kartta` at 1280 px (selita-1280-1): 380×956 figure sits in a narrow centred column with a large empty area to its right, and "Alun kysymys ratkeaa…" starts only after it; at 390 px it is legible but its serif labels are small (about 11 px). Figure `kone` at 1280 also stands alone with empty right side; `rengas` labels ($p_0$, $\Delta p$) are about 9–10 px at 390 px. Fix: shared figure layout/size, not per figure; consider larger label type in `rengas`.
- [Minor] `kone` heat labels in orange text (about 4:1 on white, 12 px) and "2,0 l" with `\textsf{l}` reads like "2,0 I" in tutki-390-1; slightly weak contrast/legibility. Fix: darker orange for label text; keep project convention for the litre.

## Checked
contact-1…5; top/intro-1280, intro-390 (hero); selita-390-2, -3, -4; selita-1280-1 (kartta), -3, -4 (kone, johda); tutki-390-1 (graph, hints); contact sheets for ennusta, sovella, exercises, tarkista, teacher (judged at sheet resolution only). Figures opened: hero, kartta, rengas, kone, tutki graph, "Lue kuvaaja" graph. Not opened: s3/s6 figures (see Major).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4 (aria-label descriptions present on all figures; the s3/s6 figures unverified)
