# Science review: fy9-mittaaminen, English slides
VERDICT: PASS (no blocking items; 2 optional polish items)

## Recomputed
- tap: mean 8.4 s; half range 0.3 s; Q = 0.17857 -> 0.179 l/s; dQ = 0.006386 -> 0.006 l/s; relative 3.6 % (time), 3.4 % (Q): "about 4 %" is acceptable (one figure: 3.6 % -> 4 %).
- growth: 108 cm at 5 y + 6 cm/y * 35 y = 318 cm at 40: "over three metres" correct, matches the figure.
- errors figure: means of the plotted dots 2.406 s and 2.592 s; labels 2.41, 2.59, shift 0.19 s correct.
- slope figure: (5-2)/(8-2) = 0.5, b = 1. Linearisation: a = 0.50 m/s^2, k = 0.25 m/s^2, s(3 s) = 2.25 m. Correct.
- slope-points: least squares of the dots k = 0.79, b = 1.07; drawn line 0.8x + 1.0. Good.
- tangent figure: s = t^2/4 at t = 2, slope 1; drawn line slope 1. Correct.

## Checked
All 16 slides in the screenshots, notes, figure labels, the Finnish original, the FY1-4 simulation code and its English strings.
Meaning is unchanged in translation; decimal points, units and terms are right. The sim offers a hand-set line (sliders k, b) and a checkbox for the calculated best-fit line, so title and notes match it.

## List
1. POLISH, virhe-akselit: "The **scale of the time axis is not evenly spaced**: the interval $3$–$10$ is as long as the interval $1$–$2$."
   -> "The **scale of the time axis is not uniform**: the interval $3$–$10$ is as long as the interval $1$–$2$."
   (The marks are evenly spaced in the picture, and the figure's alt text says so; the scale is what is non-uniform. The accepted unit.md uses "not evenly spaced" too.)
2. POLISH, simulaatio (notes): "Only then show the computed best line." -> "Only then show the calculated best-fit line."
   (Matches the checkbox "Show the calculated best-fit line".)
