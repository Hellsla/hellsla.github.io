VERDICT: PASS
CONTENT-HASH: 2594c60d5ab9214c

## Blocking

## Polish
- lesson.md:239 — Minor (guardrail wording, not an error). The simplification shortens the efficiency guardrail sentence to "osa otetusta energiasta ei päädy hyötykäyttöön". The Finnish source and docs/physics-guardrails.md say "ei päädy määriteltyyn hyödylliseen käyttötarkoitukseen". The meaning is kept and the next sentence names the cause (the current heats R and R_s). — Fix: keep the guardrail wording, for example "ei päädy siihen käyttöön, jota pidetään hyödyllisenä", or say explicitly that the teacher accepts the S2 wording.
- lesson.md:84 (photo caption) — Minor. "Jännite on noin $3{,}7\,\text{V}$" drops the "nimellis-" of the Finnish source, but the product $3{,}7\,\text{V} \cdot 60\,\text{Ah}$ is the energy only when the voltage is the nominal voltage (lesson.md "Varaus ei yksin kerro energiaa"). — Fix: "Nimellisjännite on noin $3{,}7\,\text{V}$."

## Checked
- Compared fi-easy with content/fi/FY6/fy6-9: the lesson text, summary, worked example, inquiry.json (every option, feedback and model answer) and the exit ticket. Shorter sentences only. No physics claim, number, sign, condition or causal step was changed or dropped, and the "sisäenergiaksi, joka siirtyy lämpönä ympäristöön" wording is kept everywhere.
- Recomputed in one script: potential walk 2,2 A / 0,88 / 0,22 / 3,62 V; full charge 9,0 / 7,6 Wh, R 1,12 and R_s 0,28 Wh, η 84 %; worked example 2,0 A, 3,90 V, 16,8 A (8,4×); virhe 35 → 4,0 A, R_s omitted +14 %; siirto 1,68 (mistakes 2,5 / 2,40 / 1,75); tarkistus-2 6,0 A (48 / 7,2), U 12,9 V; kertaus 10 W; 19,25 Wh; 37 / 45,6 Wh.
- Koe 1 model values (t 0 / 0,5 / 1,0 / 1,5 h): I 2,2 / 1,48 / 0,99 / 0,66 A, E 3,40 / 3,76 / 4,01 / 4,17 V. These match the feedback of ennuste-1 and the johtopäätös model. Koe 2: E 4,04 V, I −0,88 / −0,08 / 0,32 / 1,12 A. Koe 3: η 86 / 83 / 76 %, and t_full is under 4 h at every allowed U_lat.
- sim.js implements the lesson model: the exact solution x(t) = x₀e^(−kt/R_t), the cut-off at full or empty, W_akku = ∫E dQ. simState holds I, E, soc, tFull, Wlat and eta. Every experiment locks all parameters except its varied one. Its limits are stated in the model box (E linear in charge, no diode, CC-CV in real chargers).
- Figures: the capacity graph (0,50 A × 4,0 h) and the potential graph are to scale. The arrow widths of the energy-flow picture are in proportion (196 : 232 px ≈ 7,6 : 9,0). In purku-lataus the current inside the battery points the right way in both circuits.
- The hook's "last 10 % ≈ the whole first part" describes a real CC-CV phone, not the linear model (the model gives 90→100 % in 0,30 h against 1,23 h for 10→90 %). lesson.md "Miksi lataus hidastuu lopussa" names the electronics that cause it, so this is acceptable (C). The Finnish source has the same hook.
- Exactly one correct option in each of kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1, and the feedback of every distractor is right.
- Scope: Ah, Wh and the charging circuit match the LOPS content "akut ja akun latauspiiri". No exponential function in the text (it appears only in the code).

## Scores
- 1 Physics and mathematical correctness: 5. Every number recomputes, the model's conditions are stated, and no error was found.
- 6 Experimental reasoning (physics of models): 5. The experiments isolate their variables, and the model values are labelled as model values and checked against the sim code.
- Severities: both findings are Minor, and neither is A or B.
