VERDICT: PASS
CONTENT-HASH: ae4e4a1fa0ecd0b8

## Blocking

## Polish
- lesson.md:310 — "Kirkkaana kesäpäivänä aurinko paistaa kohtisuoraan kennoon, ja silloin $G$ on noin $1000\,\text{W/m}^2$." turns the fi condition "kun aurinko paistaa kohtisuoraan kennoon" into a claim about every clear summer day — "Kun aurinko paistaa kirkkaana kesäpäivänä kohtisuoraan kennoon, $G$ on noin $1000\,\text{W/m}^2$."

## Checked
- Hash the same at the start and the end.
- Every paragraph of lesson.md, every string of inquiry.json and the exit ticket compared with the fi text by script: numbers and formulas identical; all changed wording read side by side.
- Recomputed from the sim's model constants (own bisection): red LED, 330 Ω: 1,85 V / 3,5 mA at 3,0 V and 1,91 V / 12,4 mA at 6,0 V; 0,7 mA at 2,0 V, 21,4 mA at 9,0 V.
- Panel: 0,92 W at 27 Ω, 0,12 W at 300 Ω, 0 W at 0 Ω; U_t = 5,7 V at 500 W/m²; efficiency 15 %.
- Worked example 200 Ω, 0,080 W, 18 mA with 220 Ω; numeric task 24,76 W and 75 %.
- Added glosses (breakdown voltage, threshold voltage, irradiance, constant-voltage and constant-current source, bisection) are right.
- Each choice has one correct option, the same as in fi; the feedback gives the right reason.
- The model part of sim.js was read (both models and their assumptions match the lesson's text); the page and its captures were not opened in this review.
