# Physics review: 10 draft theory figures, 2026-12-23

A = error, B = true only under an unstated condition or likely to be misread. All drawn numbers were recomputed independently and agree with the drawing code and the solutions; the findings below are about what the pictures show or leave out.

| Figure | Verdict |
|---|---|
| FY4-1 noste | FIX, minor |
| FY4-2 ohitus | PASS |
| FY4-3 heitto | FIX, minor |
| FY4-4 rinne | PASS |
| FY4-5 pulkat | FIX, medium |
| FY5-1 tikkaat | FIX, medium |
| FY5-2 huojunta | PASS (optional note) |
| FY5-3 matkaero | FIX, minor |
| FY5-4 tsunami-ranta | FIX, medium (3 points) |
| FY5-5 pulssit | FIX, medium |

## Medium
**FY5-5 pulssit (A).** "kaiku 1" is drawn to the right of "pulssi 2" on a to-scale time axis, so echo 1 appears to return about 10 µs after pulse 2 is sent. That contradicts the condition being illustrated. Fix: draw kaiku 1 immediately to the left of pulssi 2, or at the same instant. Minor: axis labels 260 and 519 look inconsistent (2 · 260 = 520); the unrounded value is 519.5 and the data have two figures. Use 520 in picture and alt text.

**FY5-4 tsunami-ranta.**
1. (B) The depths are written inside the sand with no dimension arrows: "4000 m" sits in the thinnest sand and "50 m" in the thickest, so they read as sand thickness. Fix: vertical dimension arrows from the still-water level to the bottom, labelled h = ... in all three parts.
2. (B) "198 m/s", "99 m/s" lie in the water without a symbol and can be read as the speed of the water. Fix: "v = 198 m/s" etc., with an arrow towards the shore and the words "aallon nopeus".
3. (Assessment) h = 50 m with 22 m/s is the full answer to an fy5-17 exercise ("mannerjalusta, 50 m syvä"), shown on the theory page. Fix: use 40 m: v = 19.8 m/s, wavelength 20 km with the same T. Update picture, alt text and code.

**FY5-1 tikkaat (B).** The figure shows only part b (s = 4.58 m, limit of sliding), but the task's part a asks for the diagram with the person at the midpoint. With no caption, a student will check part a against the wrong diagram: at the midpoint G_h starts at the same point as G_t, and friction and N_s are 199 N, not 341 N. Fix: visible sentence "Kuvassa on b-kohdan tilanne: tikkaat ovat liukumisen rajalla. a-kohdassa henkilön paino alkaa tikkaiden keskeltä, ja kitka ja seinän tukivoima ovat lyhyemmät." Also unify f and F_mu when attaching (already noted in TEKSTIT.md). Forces, lengths and lever arms are right.

**FY4-5 pulkat (B).** No friction is drawn, and neither picture, sentence nor alt text says it is neglected; the sentence says only "vaakapinnalla". Fix: "Sama menetelmä toimii, kun molemmat kappaleet ovat vaakapinnalla. Kuvassa kitka ja ilmanvastus jätetään huomiotta: vetävä voima ..." and "kitka jätetään huomiotta" in the alt text. Forces and proportions are right (T = 6.0 N, F = 16 N).

## Minor
**FY4-1 noste.** (B) Length proportional to depth holds only for hydrostatic pressure; the water also transmits air pressure. This is said only in the internal note. Fix: "Kuvassa näkyvät hydrostaattisen paineen aiheuttamat voimat upotettuun kuutioon." Also, three arrows act on each face but the net arrow equals the difference of ONE pair (54 units, not 162). Fix the alt text: "yhden alapinnan nuolen ja yhden yläpinnan nuolen erotus", or make the net arrow the sum; also say three arrows per face.

**FY4-3 heitto.** (B) The graphs need "ylöspäin positiivinen", stated nowhere in the picture, sentence or alt text, while the text beside it says g = 9,81 alaspäin and the graph −9,81. Fix: add "Kuvaajissa suunta ylös on positiivinen." to the sentence and alt text.

**FY5-3 matkaero.** (B) The x values depend on the path being 4.0 m from the speakers, visible only in the alt text. Fix: add the already proposed sentence, plus "hiljaisten kohtien lukumäärä ei riipu etäisyydestä". Crossings ±0.72, ±2.43, ±6.16 m are right.

## PASS
- **FY4-2 ohitus**: t = 6.0 s, 27, 147, 120 and 267 m, both scales right.
- **FY4-4 rinne**: friction directions right, N = G cos 20°, a = 5.66 and 1.05 m/s², ratio 5.4.
- **FY5-2 huojunta**: right. Optional (C, not a finding): a 10 Hz rise from 436 Hz would also give 6 Hz; the task's "hieman" excludes it.

## Outside the figures
fy5-2-L3-04: s = 4.575 m is an "at most" value; the house rule rounds it down to 4,5 m, but the solution gives 4,6 m. Existing text, for the coordinator to decide.
