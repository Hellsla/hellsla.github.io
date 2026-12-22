VERDICT: FAIL
CONTENT-HASH: 338669a8c02f8792

## Blocking
- **A.** Error model: `ympyra`/`ei-neliota` = 4/r, so near r = 4 m the two values coincide. In 5 of 300 rows (#0007, #0164, #0180, #0186, #0211; r = 3.99–4.06 m) they lie within the ±2 % match width of the page. `rutiini.js` takes the first match, so a student who forgot the square (e.g. #0007: 2.74 against 2.72) is told that they used the area of a circle. The generator compares the two with 2 % of the *answer*, so it does not drop these rows. Fix: r from 4.20 m (hand test 3 then needs a new r).

## Polish
- Step 4 says no conversion is needed, but step 5 gives W/m² and step 6 mW/m². Name the change W → mW in step 4.

## Checked
- Recomputed with own code from the task data: all 4 hand tests, all 300 rows (answer, 3 or 2 significant figures as stated) and every error value; no deviation.
- Texts of all three languages: principle, formula, substitution, units, feedback.
- I = P/4πr² with a point source and even spreading stated; intensities 0.02–39 mW/m² are realistic. Picture: A, 4A, 9A and I, I/4, I/9 at r, 2r, 3r are right.
