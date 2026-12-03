VERDICT: PASS
CONTENT-HASH: none (built pages; visual review only)

AUDIT (report only), English minikoe pages m30-aihe-4 and m30-osa1-1, 390 and 1280 px, before and after "Start the exam". Counts: Blocking 0, Minor 4 (all inherited from fi audit, English forms noted).

## Blocking
(none)

## Polish
- [Minor] (inherited from fi audit) intro line "Time 30 min, at most 10 points." is plain text (`en-m30-aihe-4-390-before`); interface string, not a content rule. No change needed unless the teacher wants it LaTeX.
- [Minor] (inherited from fi audit) title "Mini exam 30 min: Part I (1)" (`en-m30-osa1-1-390-before`) does not say what the set contains; aihe-4's title is a topic, osa1-1's is not. Fix: a content name, e.g. "Mini exam 30 min: mixed Part I".
- [Minor] (inherited from fi audit) aihe-4 has no instruction line, osa1-1 says "Answer 5 of the 6 items: choose them before you answer." (`en-m30-osa1-1-1280-after-top`); a one-line rule on aihe-4 ("answer all") would match.
- [Minor] (inherited from fi audit) task tags "FY5 · 3/3 · Two loudspeakers" (`en-m30-aihe-4-390-after-top`) are not explained; also "Oscillations and Waves" differs from the unit's English title "Oscillation, waves and sound".

## Checked
en-m30-aihe-4-390-before, -390-after-top; en-m30-osa1-1-390-before, -1280-after-top. The other four captures (aihe-4 1280, osa1-1 390-after-top, 1280-before) not opened at full size. Seen: no horizontal overflow, sticky timer bar (30:00 left, Pause, End the exam) does not cover text at 390, controls readable, KaTeX units (70 dB, 73 dB) and decimal point fine, English fluent; the page before starting is a short text with one button (no clipping). Dimmed cards before choosing at 1280 are the intended locked state.

## Scores
typography 4 · Finnish(English) 4 · accessibility 4
