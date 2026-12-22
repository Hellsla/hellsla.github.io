VERDICT: FAIL
CONTENT-HASH: 1f600ea7f4c566bd

## Blocking
- exercises/solutions.md:255 (L3-02, Answer) — A: "three significant figures, because the conversion factor 931.5 is a rounded value" is a wrong reason. A value rounded to four figures supports four, and the mass difference 0.007809 u has four too. fy8-10 gives four figures "like the conversion factor 931.5" — keep 7.27 and write "three significant figures are enough; the data would allow four", or restore 7.274 MeV with its old reason.

## Polish
- exercises/solutions.md:535 (L3-06) — "4.2 · 10² Mpc, about 416 Mpc" gives two precisions side by side — keep 416 only as the intermediate result (carried over).

## Checked
- L3-02: Q = 0.007809 · 931.5 = 7.2741 MeV → 7.27 MeV; 7.27/12 = 0.61 MeV matches 7.68 − 7.07. The stored answer 7.27 is fine, and its tolerance still accepts 7.274; only the stated reason is wrong.
- figures.json: the added description is right (peak about 8.8 MeV at iron and nickel; heavier nuclei by neutron capture).
- Hash the same at start and end.
