VERDICT: PASS
CONTENT-HASH: dda1fc1a2d37acfa

## Blocking

## Polish
- inquiry.json tarkistus-3 model — "jännitehäviö $U = RI$ johdossa on suuri samalla virralla": correct as stated (the condition "samalla virralla" is there); a stricter wording would add that the device's voltage is the source voltage minus that drop, but this is a C-level simplification and needs no change.
- My earlier Polish items (inquiry.json:120 "Lanka on piirretty mittakaavassa"; lesson.md:76 label "jännitehäviö johtimessa"; tarkistus-2 "0,86 V : 0,040 A ≈ 22 Ω" = 21,5 Ω) are outside this diff and still stand as suggestions.

## Checked
- Diff only: tarkistus-3 criterion 3 and model answer (inquiry.json ~477–481), read in context with the prompt (thicker copper wire in a long extension cord).
- Physics of the new reasoning: a larger wire resistance gives a larger voltage drop U = RI at a given current, so less voltage is left for the device. The mechanism is right and it uses only this lesson's Ohm's law.
- The removed claim ("johdin ei saa lämmetä vaarallisesti") brought in Joule heating, which comes in a later chapter. Taking it out removes a forward reference and leaves no gap, because the prompt asks only about resistance and resistivity.
- Criterion 3 and the model answer now say the same thing, so a student who follows the model meets every criterion.
- Unchanged numbers in the model: twice the length gives twice R (R ∝ l); scaling A by the same factor as l keeps R the same; copper ρ = 1,7·10⁻⁸ Ω·m matches the handbook and the lesson's table. "metallien pienimpiä" (among the smallest) is right; silver's ρ is smaller.
- Content hash dda1fc1a2d37acfa, the same at start and end.
