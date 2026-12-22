# Science review: TSC Lesson 16 · Transatlantic Space Summit

VERDICT: FAIL

Reviewed from `packet.md`, `jaksot/transatlantic/lessons/lesson-16.json` and both SVG sources. I opened all 18 tiles at 390 px and all 16 at 1280 px. I recomputed every number in one script (results below), and I checked the cross-references against Lessons 8, 9, 11 and 12.

## Major

- **ex3**: in the task text, "Version 2 is 20 % faster." is a plain number with a unit; it is not LaTeX (`lesson-16.json` line 533). The solution and the exit ticket write it as `$20\,\%$` and `$30\,\%$`, so this is the only plain unit on the page. Fix: `$20\,\%$`.

## Minor

- **ex3**: "faster" is strictly a claim about speed. The solution judges it only by the time change (−9.1 %, "20 % of 9.68 s ≈ 1.9 s"). The conclusion is right either way, and ex4 and the exit ticket cover the speed reading (+10.0 %). One clause in ex3 such as "(as a change in time)" would make the two readings explicit.
- **step2 / pitch-parts / objectives**: the allowed pitch is 3–5 min, but each room slot holds a pitch of 4 min (4 + 2 + 1 = 7 min, and 4 × 7 = 28 min). A 5-minute pitch would overrun the slot. A sentence saying "aim for about 4 min" would make the two agree; Fig 2's 3 min 50 s already fits.
- **sol-check, item 3**: "10.0/9.0 = 1.11" gives three figures from data of two (9.0 s). Write "≈ 1.1", or say the figures follow 10.0 s. "About 11 %" is fine.
- **sol-ex5**: `14:30-7:00` in math mode puts relation spacing around the colons; it renders as "14 : 30 − 7 : 00". The chain also mixes `7\,\text{h}` with `7:00`. Use `14{:}30` (or plain text), and keep one form for the 7 h.
- **step1–step5 headings**: "(5 min)", "(28 min)" and the others are plain text. Headings are probably exempt, but they differ from the LaTeX used in the body text.
- **sol-ex1**: the first chain has no "(a)" label, though (b) and (c) are labelled in the text.

## Checked and correct

- **fig-plan**: the bar is drawn at 8 px/min, so its widths of 80/40/224/64/48/64/80 px are 10/5/28/8/6/8/10 min, a total of 75 min. The list, alt text and caption agree with this.
- **fig-pitch**: drawn at 2 px/s, the parts are 40/60/60/40/30 s and end at x = 480 px, which is 3 min 50 s. The dashed band covers 3–5 min. The axis, alt text and caption agree.
- **Timings**: input 6 + 4 = 10 min; work 5 + 28 + 8 + 6 + 8 = 55 min; wrap-up 5 + 2 + 3 = 10 min; total 75 min. Careers is 4 + 4 = 8 min.
- **ex1**: 230 s = 3 min 50 s; 180 s < 230 s < 300 s with 70 s to spare; 2 words/s × 40 s = 80 words. The challenge's 30 s at about 60 words is consistent with 120 words per minute, which is Lesson 11's rule of thumb (verified).
- **ex3**: the sums are 48.4 s and 44.0 s and the means 9.68 s and 8.80 s. The change is −9.09 %, written −9.1 %. The ranges are 0.5 s and 0.4 s and the difference is 0.88 s. The data are identical to Lesson 12's example, and so is the "change smaller than the range" rule.
- **ex4**: 0.2066 m/s is given as 0.207 m/s and 0.2273 m/s as 0.227 m/s. q = t₁/t₂ − 1 = 10.0 %. Three significant figures are justified by the data. The symbols come first and the explanation is correct.
- **ex5**: A's 14:30–15:45 is 07:30–08:45 at B. The overlap with B's day from 08:00 is 45 min (15:00–15:45 at A). A start at 09:30 leaves no overlap, so the recorded route is right.
- **sol-check**: −10 %, about 11 % in speed, so the 30 % slide is wrong. Item 1, cutting at least 30 s, is right.
- **ex2 and ex6**: "the five that Lesson 8 asked for" matches Lesson 8. Lesson 9 does include mean, range and graphing. Lesson 12 has the feedback kinds.
- **Safety**: USB or batteries of at most 5 V, never the mains, and warm water only. These are sound.
- **Unsupported claims**: the page makes no outside science or career claims. The careers table holds only questions, and the ex6 model answer marks its guesses as guesses.
- **Screenshots**: every formula renders at both widths, and none is clipped.
