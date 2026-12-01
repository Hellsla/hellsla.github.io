VERDICT: PASS
CONTENT-HASH: ef4ec6636fa301c8

## Blocking

## Polish
- exercises/solutions.md:123 fy8-6-L1-05 — "In the data sets of this chapter" now appears in two sentences in a row. Merge them: "In the data sets of this chapter the measured threshold voltage is about $0.1\,\text{V}$ smaller than this estimate."
- exercises.json fy8-6-L2-09 `answer` 517 and the answers.py comment "-> 517 nm" still give three figures, while the solution now answers $520\,\text{nm}$ with two. This is harmless, because 520 is 0.6 % from 516.9, inside the 3 % tolerance. Align the comment, or keep 517 as the unrounded check value and say so.

## Checked
- Hash ef4ec6636fa301c8 (`--lang en --exercises`) at the start and at the end, the same as the packet's.
- L1-04: the photon energy at the red edge is $\tfrac{hc}{\lambda} = 1.77\,\text{eV}$ at $700\,\text{nm}$ ("about $1.8\,\text{eV}$"), and the GaAs gap of $1.42\,\text{eV}$ is below it. 873 nm is infrared. The new wording "at the red edge of visible light" is more exact than "red light" (630 nm would be 1.97 eV).
- L1-05: $\tfrac{hc}{e\lambda} = 2.64\,\text{V}$ at $470\,\text{nm}$. The changed claim (measured slightly smaller in this chapter's data, by about 0.1 V) matches the lesson data (−0.06 to −0.12 V) and L2-08 ($b = -0.10\,\text{V}$).
- L2-09: on the line through (4.6; 1.80) and (7.0; 2.80), $U_\text{k} = 2.30\,\text{V}$ is reached at $f = 5.8 \cdot 10^{14}\,\text{Hz}$, so $\lambda = 516.9\,\text{nm}$. Rounding to 2 significant figures by the graph reading is justified (C), and a student's 520 or 517 is accepted within the tolerance.
- L2-06: the added sentences (justify by the definition of the threshold voltage, not by closeness to the accepted value; the deviation shows only the size of the error) are correct physics. Eero's line extrapolation is the defined method, and Salla's +3.65 % lies close to the accepted value by accident. Numbers unchanged: 5.858, 6.329, 6.868e-34 J s.
- figures.json: only the teacher-approved hero description was added; no exercise figure changed.
