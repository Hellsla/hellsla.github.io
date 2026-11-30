VERDICT: PASS
CONTENT-HASH: 1a6ffa99e17742b6

## Blocking

## Polish
- inquiry.json exp-2 question (correct option feedback) and johtopaatos model — "$200\,\text{N} \cdot 45{,}9\,\text{m} = 9{,}19\,\text{kJ}$" and "täsmälleen $200\,\text{N} \cdot 45{,}9\,\text{m}$": the product of the rounded values is $9{,}18\,\text{kJ}$ (the model's $s = 45{,}94\,\text{m}$ gives $9{,}19\,\text{kJ}$) — Minor (A, rounding) — "$200\,\text{N} \cdot 45{,}94\,\text{m} \approx 9{,}19\,\text{kJ}$" or "noin"; same in fi and en.
- lesson.md Ydinajatus, first paragraph — "Potentiaalienergia on energiaa, joka kappaleella on, koska se on korkealla": E_p is measured from a chosen zero level (the lesson says so later) — Minor (B) — "koska se on korkeammalla kuin valittu nollataso".
- lesson.md Tiivistelmä, first item — "säilyy, kun vain paino tekee työtä. Silloin kitkan ja ilmanvastuksen voi jättää huomiotta" reads as if ignoring friction followed from the condition; the Finnish says "eli kun" (the condition restated) — Minor — "Näin on, kun kitkan ja ilmanvastuksen voi jättää huomiotta eikä mikään vedä tai työnnä kappaletta."
- inquiry.json pred-1 correct feedback — "Sen liikuttamiseen tarvitaan myös kaksinkertainen liike-energia" leaves out "samaan nopeuteen" — Minor — add it.

## Checked
- Recomputed in one script with my own formulas and lesson-answers.py side by side: worked example (924,16 J, 1569,6 J, −645,44 J → −6,5·10² J, 9,90 m/s, 41 %, 27 N vs 314 N), cart 36 J / 6,0 m/s, swing 4,852 m/s and mistakes, error task (73,6 J, 43,6 J, 4,2/6,4/5,4 m/s), check-2 14,69 m/s and mistakes, hook 28,0 m/s.
- Sim model rerun: v_pohja 14,0 m/s for every mass and both tracks; h2 = 10,0 m at F = 0; 100 N: −4,74 kJ; 200 N: s 45,94 m, h2 7,66 m, ΔE −9,19 kJ, 39,2 → 30,1 kJ; W = −Fs = ΔE_mek.
- sim.js integrates Newton's second law; simState gives vpohja, h2, s, dEm; experiments isolate the varied parameter; model assumptions stated in the boxes.
- Every number in lesson.md, inquiry.json and exit-ticket.json equals the Finnish (script); the S2 rewrite keeps every condition, mechanism and sign of the Finnish (only/weight condition, ⊥ normal force, internal energy, conservative force definition, displacement vs distance).
- Added S2 explanations (sisäenergia = hiukkasten energia, siirtymä) are fair simplifications (C).
- Exactly one correct option per choice; feedback right.
- No "lämmöksi"; scope inside FY4.

## Scores
- Dimension 1 (physics accuracy): 5 — same correct physics and numbers as the Finnish.
- Dimension 6, physics consistency: 4 — agrees with the Finnish and itself; small wording slips in the summary and one rounding "täsmälleen".
- Findings: all Minor (no Critical or Major).
