VERDICT: FAIL
CONTENT-HASH: 6d70e35d2a0b2f8a

## Blocking
- **B** lesson.md:14 — "A radioactive nucleus decays and becomes another nucleus" holds only for alpha and beta decay. The chapter's main examples, technetium-99m and barium-137m, decay by gamma emission, and the previous chapter says the nucleus then stays the same nuclide. — "A radioactive nucleus decays: in alpha and beta decay it becomes another nuclide, in gamma decay its energy state changes (chapter …), but the moment of decay cannot be predicted." The Finnish and fi-easy texts have the same sentence.
- **A** inquiry.json:378 (`sovitus`, solution, Answer) — "three significant figures; that is enough, because owing to the randomness of decay the result of the fit can differ from the true value by a percent or two" gives too small an uncertainty. I refitted 8000 simulated data sets of this model (400 pulses at the start, background 5, 21 points): the standard deviation of T½ is about 7 %, and only 23 % of the fits lie within 2 %. — "… three significant figures. The last figures are not certain: owing to the randomness of decay the result of such a fit can differ from the true value by several per cent." The Finnish and fi-easy texts have the same claim.

## Polish
- none

## Checked
- Full review, Round 1. Example 97.6 MBq, 19.7 d, transfer 15.5 h, λ(Tc-99m) 3.20·10⁻⁵ 1/s, 6.2·10¹⁰ nuclei, ratios 44 000 and 1460 recomputed.
- Protactinium fit redone: A 376.6, C 0.01013 1/s, B 5.54, T½ 68.4 s; barium 152 s.
- Simulation run in the browser: experiment 1 792/399/208; experiments 2 and 3 and the whole table of the open investigation match the text.
- The simulation's lifetimes follow the memoryless law; its assumptions are stated.
- Figure of 100 nuclei counted: 100, 52 and 28, and no decayed nucleus returns.
- Decay curve, fit and activity graph seen: values as in the text.
- Predictions, find-the-error and concept check: one correct option each.
- Hash the same at start and end.
