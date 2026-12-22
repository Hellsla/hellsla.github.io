VERDICT: PASS
CONTENT-HASH: 921e3596eea4bebe

## Blocking

## Polish
- exit-ticket.json:2 — "Ilmakivääri on levossa" with the external impulse called negligible; a shooter's shoulder can push on the rifle during the shot — say the rifle is free (e.g. hanging on strings or lying loose) or that the shoulder's impulse during the short shot is neglected.
- inquiry.json check-1 (correct option) — "Se siirtyi Maahan" is the usual school answer (C). For the pallo+Maa system the Earth already gained the opposite momentum through gravity during the fall, so its total stays zero all along. If you want, add half a sentence to the feedback; not required.
- lesson.md "Törmäysten lajit" — "Kappaleet muuttavat silloin muotoaan" could suggest that elastic bodies do not deform. They do too, but only for a moment. Optional wording: "muuttavat muotoaan pysyvästi tai lämpenevät".

## Checked
- Recomputed with my own formulas in one script: retrieval 0,30 kg·m/s (12 000 mistake); pred-1 0,30 m/s and the distractor v/√2 = 0,424; elastic 0,20/0,80, 0/0,60 and −0,12/0,48 m/s; explosion ∓0,253 kg·m/s → 0,632/1,265 m/s; sticking 0,40/0,30/0,24 m/s with E_k 0,048/0,036/0,029 J; worked example 1,14 m/s with 38,25 → 32,49 kJ (15 %); virhe 0,025 (wrong 0,475); siirto 1,0 (mistakes 2,4, 5,76, and 0,706 = the relative-velocity case, so that feedback is right); check-2 0,15 (0,60, 0,20). All agree with the text and lesson-answers.py.
- I ran model.js in node for every experiment row: the "after" values match the analytic ones. Momentum drift is under 1e-15 and the energy-sum drift under 1e-6 J. Conservation comes out of equal and opposite forces, as the calc box says.
- The sim's energy bookkeeping is consistent: the damper's power c·v_r², the relaxing spring's −k·d·v_r when F = 0, and the crushed bumper's E_p goes to E_sis when the velcro holds. Critical damping does reach zero relative velocity, so the velcro case really sticks.
- Experiments: each one locks type, m₁, v₁ and v₂ and varies only m₂. The explosion's sliders are disabled and v is forced to 0. simState gives u1, u2, pJ and EkJ.
- The conditions of the conservation law are stated in the theory, glossary, summary, every solution and the exit ticket. The causal step from Newton's third law to equal impulses is explicit, also for a force that varies.
- The billiard derivation (v₁'v₂' = 0, no passing through) and the hook's keilapallo bounce-back are correct.
- Figures: "tarra" is to scale (p equal, ½v); "tyypit" has equal momenta and equal opposite ones for the explosion; "vuorovaikutus" has −F on 1 and F on 2; the option figures fit their texts.
- Exactly one correct option in every choice item, and every distractor's feedback is physically right.
- No "lämmöksi" or "liikekitka"; energy goes to sisäenergia. Scope is 1D only, inside FY4.
