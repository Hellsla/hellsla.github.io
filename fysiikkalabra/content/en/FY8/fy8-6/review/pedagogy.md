VERDICT: PASS
CONTENT-HASH: 565f5925b05dbbe2

## Blocking
(none)

## Polish
- exit-ticket.json — the answer says the measured threshold voltage is "slightly smaller" than 3.06 V; the lesson table gives 2.95 V for violet, so one could add "for example 2.95 V in the table" so the student can compare. Optional.

## Checked
- Delta: lesson-answers.py exit-1 changed from the 470 nm blue LED to 405 nm; the exit ticket (exit-ticket.json) already asks for the violet laser diode at 405 nm, so the answer now matches the question: hc/(e lambda) = 3.06 V.
- The substitution in the written solution (hc = 1.9865e-25 J m, e*lambda = 6.488e-26 C m, 3.06 V) is stepwise and consistent with the answer value.
- The exit ticket still tests the core idea (U_k from lambda via eU_k ~ hf); the 405 nm violet value is the table's extreme point, so it needs no extrapolation.
- The remark that data set values run slightly below hc/(e lambda) is true of the table (2.95 V vs 3.06 V) and keeps the model honest.
- The rest of the lesson is unchanged from the version I passed.
