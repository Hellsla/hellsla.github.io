# Science review: content/en/units/fy9-moderni/kalvot.json

VERDICT: PASS (no blocking findings; 4 optional polish items)

Recomputed: A(15 h) = 88.39 -> 88 MBq; lambda = 3.209e-5 -> 3.21e-5 1/s; N = 1.558e13 -> 1.6e13 (same with 3.21e-5);
2.5 half-lives, 125 and 62.5 MBq; hc/W = 1240/4.3 = 288 -> 290 nm; E3-E2 = 1.89 eV; 60 keV/1.9 eV = 31 600 > 30 000;
16 -> 8 -> 4; doubled distance -> 1/4; w_R 20/1/1. All correct. Figures' numbers, curves and marked points agree.

Meaning against the Finnish: the same. "For this UV, hf > W" is a sound clarification.
Terms agree with the English unit (E_u, E_l, charge number, dose rate, work function 4.3 eV).
Sim fy8-9: offers N0 20/100/400/1600, T1/2 10-40 s, time 0-120 s and draws "series 1-5". Two half-lives always fit in the
time range, so title and notes match (code read, start view seen in the screenshot; sim not run).

## Changes proposed (all polish)
1. virhe-etaisyys
   current: because the radiation spreads over four times the area of a sphere.
   proposed: because the radiation spreads over a sphere with four times the surface area.
   why: the current text can be read as an area 4 times that of a sphere, i.e. 4 x 4 pi r^2 with no reference sphere.
2. virhe-puoli (title)
   current: Mistake 2: two half-lives do not decay everything
   proposed: Mistake 2: not everything has decayed after two half-lives
   why: nuclei decay; a half-life does not decay them.
3. ennuste (option B; layout)
   current: Shine it for longer
   proposed: Longer exposure
   why: wraps to three lines and the last one crosses the box border in fy9-moderni-en-02.png.
4. sateily (symbols; layout)
   current: "dose rate ($\\text{Sv/h}$)"
   proposed: "dose rate $(\\text{Sv/h})$"
   why: the line breaks between "(" and "Sv/h)" in the English render, not in the Finnish one.
