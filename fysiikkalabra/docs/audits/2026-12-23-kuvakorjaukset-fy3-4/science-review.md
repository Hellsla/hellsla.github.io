# Science review: FY3 and FY4 figure drafts (2026-12-23)

VERDICT: FAIL (4 items on physics, scale or a wrong basis for a decision; 6 items where TEKSTIT.md hides an alt text change). Everything else passes.

Class A = error, B = true only under a condition that is not stated.

## Must fix

1. **fy3-13 KUVA 5, new alt text: FAIL (A).** The rounded line contradicts the answer key. With s1 = 100,1 + 0,387·θ the pressure at 10 °C is 103,97 kPa, but the bar starts at 104, so a screen-reader student finds that s1 misses a bar and that neither line is acceptable. The drawn line goes exactly through the bar ends (10; 104) and (85; 133).
   Fix: "Suora s1 kulkee pisteiden (10 °C; 104,0 kPa) ja (85 °C; 133,0 kPa) kautta. Suora s2 kulkee pisteiden (10 °C; 103,1 kPa) ja (100 °C; 140,9 kPa) kautta." Checked: s1 passes all 7 bars; s2 misses at 10, 70, 85 and 100 °C.

2. **fy4-3 KUVAT 29-30 (cart and horse): FAIL (A).** The text says one horizontal scale, but F_k = 40 N and F_h = 30 N are drawn equally long. The arrowhead alone is 18 units; at 0,45 units/N, F_h should be 13,5. Both look like loose triangles without a shaft.
   Fix: shorten the head on short arrows (at most about 60 % of the arrow: 10,8 and 8,1 units), so that the total lengths are 18 and 13,5 and a shaft shows. Otherwise state the exception visibly and in the alt text.
   Correct: T, F_r and F_t lengths, all directions, G and N, both balances (450 = 410 + 40; 480 = 450 + 30), resistance tips on the front face, and the new sentence in the solution.

3. **fy3-11 KUVA 2 (piston): FAIL (drawing).** Direction and tip on the gas side are right. But the label box "F = pA" covers the lower half of the arrow, and a red remnant of the old arrow is left on the outer face of the piston (webp x 1131-1132, y 363-374), exactly where the force must not be.
   Fix: move the label clear of the arrow (or the arrow up, between ΔV and the label) and start the erased box at x = 1131, not 1133, without cutting the piston outline.

4. **fy4-14 KUVAT 23 and 35, A or B: FAIL (the basis given to the teacher is reversed).** TEKSTIT.md says that choosing A means going through KUVAT 10, 11 and 41 and the simulation. According to the original audit those already draw F_v from the top face (A). So do the theory figure *varjo*, the worked example ("vaikuttaa pääosin varjoon, joten se lähtee yläpinnasta ylös") and the model answer in inquiry.json (line 513).
   - Choosing **A** changes only these two figures and their solution sentences (solutions.md lines 225 and 285: "alhaalta ylös alapintaan asti" -> "yläpinnasta ylös", "Hyppääjä" -> "Hyppääjä varjoineen").
   - Choosing **B** means changing KUVAT 10, 11 and 41, the simulation, the model text and lesson.md line 184.
   - The stated reason for B does not separate the options: the worked example also takes the jumper with the parachute as the body, and still draws A.
   - Physics: both are acceptable; directions and lengths are right (1500 : 588,6 = 2,55; 2239 : 804,4 = 2,78). B follows the letter of B 820; A matches the rest of the chapter. The teacher decides, with these facts corrected.

5. **TEKSTIT.md says "Vaihtoteksti: ei muutu", but apply.py changes it (6 figures): FAIL for the text list.** The teacher would approve something other than what is applied. Write the NYT/UUSI texts out. The new texts themselves are correct physics:
   - fy4-17 KUVA 2: "puukappaletta pienempi alumiinikappale"
   - fy4-3 KUVA 13: thrusts "tulevat takaa, ja niiden kärjet ovat rungon takareunassa"
   - fy3-1 KUVA 2: G on the left, 2G on the right (this text is the whole correction)
   - fy3-4 KUVA 3: Δp = G/A = ρgh
   - fy3-7 KUVA 11: the old text says the flat parts are **not** to scale, so leaving it would contradict the new figure
   - fy3-9 KUVA 3: added sentence on Q from outside

## Per figure

| Figure | Verdict | Note |
| --- | --- | --- |
| fy4-17 KUVA 2 | PASS (alt: item 5) | (36/50)³ = 0,373; buoyancy 37 : 100 and weights 100 : 60 fit |
| fy4-13 KUVAT 31-32 | PASS | 27 : 15 : 6 to scale, pairs equal. The solution already says the vertical arrows are shortened. Optional: draw G as 24 : 18 : 12 (e.g. 96, 72, 48), now 90, 78, 68 |
| fy4-3 KUVAT 29-30 | **FAIL** | item 2 |
| fy4-6 KUVAT 14-17 | PASS | all four fills measured the same (246, 241, 231); alt texts do not reveal the answer |
| fy4-2 KUVA 1 | PASS | arrows 1 : 2 : 3 : 4; ratio gone from the alt text |
| fy3-13 KUVA 5 | **FAIL** | item 1 |
| fy4-3 KUVA 13 | PASS (alt: item 5) | F1 + F2 = F_v; matches "kaasut työntävät moottoria eteenpäin" |
| fy3-1 KUVA 2 | PASS (alt: item 5) | |
| fy3-1 simulation text | PASS | the 3 px floor applies below about 68 N |
| fy3-3 KUVA 10 text | PASS | |
| fy3-4 KUVA 3 | PASS (alt: item 5) | agrees with Δp = p − p₀ in the formula section |
| fy3-4 simulation | PASS | four arrows at 20 m. Optional: 8 + 20p/360 -> 28p/360 makes lengths proportional |
| fy3-6 KUVA 4 | PASS | optional: the water level should rise about 7 % |
| fy3-7 KUVA 11 | PASS (alt: item 5) | widths 7,6; 40,7; 51,1; 275,6; 4,9 recomputed. "jää" now sits above the melting part; move it beside the first rising part if it fits |
| fy3-9 KUVA 3 | PASS (alt: item 5) | recommended: put Q under the **first** (T₁) vessel, since that gas is being heated; this also matches the reason used in fy3-6. Then change "kuuman astian" in the alt text |
| fy3-10 KUVA 1 | PASS | the balloon touches the ceiling |
| fy3-11 KUVA 2 | **FAIL** | item 3 |
| fy3-12 KUVA 9 | PASS | recommended: arrow as thick as in the other options (4, not 7), so that thickness gives no hint; drop "paksu". In the Periaate, "Lämpösäteilyä lähtee kuitenkin molemmista" is right but could say "molemmista pinnoista" |
| fy3-13 KUVA 1 | PASS | about 9 % of the ice above the surface |
| fy3-14 KUVA 3 | PASS | bracket 2,1-35,5 kJ = 33,4 kJ |
| fy3-14 simulation | PASS | Qend > 0 is right in all four cases |
| fy4-3 KUVA 11 | PASS | 90 : 142 on one scale |
| fy4-4 simulation | PASS | 6,0 m/s² -> 72, 4,5 m/s -> 81 units |
| fy4-6 KUVA 19 | PASS | friction 31,8 = 73·sin 25,8°, N 65,7 = 73·cos 25,8°. Update `../kuvat/` at the same time |
| fy4-12 simulation | PASS | 2 : 1 at the start |
| fy4-13 simulation | PASS | same factor for both bodies |
| fy4-16 KUVA 28 | PASS | friction 17,5 and 45; the alt text is right without the "pienet voimat" sentence |
| fy4-14 KUVAT 23, 35 | teacher decides | item 4 |

## Checked

Numbers were recomputed from task data and drawing code. Both contact sheets, the parachute sheet, all 1280 px pairs and selected 360 px captures were viewed. The simulations were judged from the code and the captures, not run. The en and fi-easy versions were not reviewed (not drafted).

## Delta (2026-12-23, commit 9dd98c28)

Only the three figures marked FAIL above were looked at again. The verdict line at the top is from the first round.

- **fy3-13 KUVA 5, alt text: PASS.** Both lines are now given by two points. Recomputed: s1 through (10; 104,0) and (85; 133,0) passes all seven ±1 kPa bars; s2 through (10; 103,1) and (100; 140,9) misses at 10, 70, 85 and 100 °C. This agrees with the answer key, and the text does not state the conclusion. TEKSTIT.md and apply.py have the same text.
- **fy4-3 KUVAT 29-30: PASS.** F_k is 18 units and F_h 13,5 units (40 : 30 at 0,45 units/N), both with a visible shaft and the tip on the front face. The other arrows are unchanged and right.
- **fy3-11 KUVA 2: PASS.** The whole arrow is visible at 360 and 1280 px, its tip is on the gas side of the piston, the label is below it, and no red pixels are left on the outer face.
