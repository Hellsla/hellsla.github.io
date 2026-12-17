VERDICT: PASS
CONTENT-HASH: 72050bcdae1493f7

## Blocking
(none)

## Polish
- inquiry.json `check-2` solution — the answer line says "$2\,\%$" while the checked answer is 2,08 with tolerance 0,1 and the mistake list holds 4,2 and 0,021 — a student who types 2,08 or 2 both pass, which is fine, but say "noin $2{,}1\,\%$ (kaksi merkitsevää numeroa riittää myös: $2\,\%$)" or keep one convention across the example (two figures, because the leading digit is 1) and this task (one figure) so the rounding rule is not seen to flip.
- inquiry.json `exp-3` (optional) — answer 6,2 with tolerance 0,03 depends on reading 0,085 and 0,525 from the table. A student reading 0,09 and 0,53 gets 5,9 and is marked wrong. Widen the tolerance to about 0,3 and let the solution say that 6 is also the idea.
- lesson.md "Yleinen virhekäsitys" — the third misconception (averaging numbers in different units) is not part of this lesson's idea and arrives without any earlier task. Drop it or give it one line in an exercise.
- lesson.md "Toistettavuus ja oikeellisuus" — *oikeellisuus* is used as a term but is not in the glossary. Add it, because the checks and the exit ticket rely on it. "Virhearvio" and "mittausepävarmuus" both name Δx, so give the course one name for it on the first use.
- Workload: the theory carries range half, rounding, reading uncertainty, relative uncertainty and zero correction, and the Tutki and Sovella stages carry about 14 activities (two of them optional), then the exercises. This is at the upper limit of one lesson. `data`, `virhe` and `check-1` test the same "repeats well, still wrong" idea. Keep `virhe` optional.

## Checked
- Learning path: the hook's two questions (how to get a reliable result; how to know the clock is wrong for everyone) are answered in `johtopaatos` and `reflect`, after the student acts. The hook's values (2,18, 2,45, 2,68, 2,67, 2,40) match the simulation's fixed series (n=3 mean 2,437; n=5 mean 2,476).
- Slot goals are covered (random and systematic error sources, repeatability, reliability), and the prior-knowledge item about significant figures fits the earlier lesson.
- Predictions can be refuted. Exp-1 varies only n, with sat and sys locked, and shows the mean converging while the half-range stays near 0,25 s. Exp-2 shows the offset of 0,30 s staying. Each wrong option's feedback names the evidence and repairs the misconception.
- The simulation (captures 390 and 1280 px) is understandable. Model values are labelled as such, and the true time T and the mean are drawn and labelled in LaTeX. Controls fit the phone, the lead text is short and the usage notes are in closed boxes.
- The figures are legible. `error-types` is the best (random above, systematic below, T and Δt_sys marked) and its description gives the data to a reader who cannot see it. The figures sit next to their paragraphs.
- The worked example has seven stages, one step each. It does not repeat the exercises. The solutions follow the symbolic-first rule. The `karkea` task's numbers check out (shift 0,19 s; half-range 0,09 s becomes 0,62 s).
- The distractors in `karkea`, `siirto` (5,6; 27,2; 4,8; 28) and `check-c2` come from real misconceptions. The three hints are progressive. The exit ticket tests the core idea (zero correction, why averaging fails, relative uncertainty).
- Finnish: grammar and cases after number and unit are fine. The glossary terms are used correctly, and the reading level suits fi-easy because difficult words are explained on first use.
- Hash unchanged at the end of the review.
