VERDICT: PASS
CONTENT-HASH: 8fe89f76d0aefc29

AUDIT (report only), pedagogy, English version of fy9-aallot (unit + 8 Sovella tasks), main 9267d3b5. Counts: Critical 0, Major 0, Minor 9 (6 inherited from fi audit, 3 English-specific).

## Blocking
None. The English teaches as well as the Finnish: hints, mistake feedback and rubrics are correct and unambiguous. I recomputed the checkable numbers (tube B 342.6 m/s and its mistake values 170.4 and 85.2; train 27.46 m/s; concert 178.3 m; bungee x = 21.59 m, depth 39.6 m, a = 26.17 m/s², T = 4.87 s; s5 mean 0.48 s and 354.2 m/s; s7 and s8 values; the rubric points total 120). All agree.

## Polish
1. Minor (inherited from fi audit), target `inquiry.json` `tarkistus-3`. Quote: "The period of one grows, the period of the other does not change. Explain ... whose period grows". The prompt gives away the contrast the student should explain. Fix: ask which period changes and why.
2. Minor (inherited), `jousitus` solution, Reasonableness. Quote: "bobs up and down a little more than once a second", but f = 1.472 Hz. Fix: "about one and a half times a second".
3. Minor (inherited), `aineisto` (tube data). The prompt says "work out which tube stood against the table", but the only graded question is the speed from tube B. Fix: add a choice, or put the open/closed identification in the question.
4. Minor (inherited), s1. Quote: part a "110.0 Hz" played open against part c "before ... 108.5 Hz". Fix: one clause saying the string is detuned in part c.
5. Minor (inherited), s4 b and s4 a. A "2 m" fence is irrelevant to houses 400 m away. The hint's examples (100 Hz, 2 kHz) differ from the rubric's (60 Hz, 4 kHz). Fix: use the same pair in both.
6. Minor (inherited), s3 against fy9-koe-s2. The same pendulum task appears in both units (fi Major 4, which I count under koe); here the set is otherwise varied. Fix: replace one of the two.
7. Minor (inherited), s7 and s8. Both are light: most parts are one step of v = fλ.
8. Minor (English-specific), Doppler and beat symbols. The English keeps the Finnish subscripts without explaining them: `v_\text{L}` for "the speed of the source" (L = lähde), `v_\text{H}` for the observer (H = havaitsija). The text mixes "observer" and "listener". s1 c uses `f_\text{h}` for the beat frequency while the Formula section has `f_\text{H}`. A student reads L and H as arbitrary letters. Fix: one clause in "where ..." ("the subscripts L and H come from the Finnish MAFY tables: source and observer"), or consistent "listener". Keep the MAFY symbols (FY9 rule).
9. Minor (English-specific), `inquiry.json` `lt-5` option 1 feedback. Quote: "The intensities are added, and $$ ... $$. Review if needed". A display equation sits mid-sentence with the full stop on a new line (same pattern as the fi visual finding on orphan punctuation, now in a feedback text). Fix: end the sentence before the display block or use inline math.

## Scores (EDITORIAL_QUALITY_STANDARD)
- 2 Conceptual clarity: 4 (the mechanism is explained; the task descriptions are clear).
- 3 Pedagogical effectiveness: 4 (the hook and Key idea are fine. The Tutki tube data can refute a prediction about the ratios).
- 4 Exercise quality and variety: 4 (the fi audit gave 3; English is the same set. The duplicated task and the repeated decibel items are minor).
- 5 YO readiness: 4.
- 6 Experimental reasoning: 5 (s3 and s5: uncertainty, systematic error, planning).

## Checked
English idiom and glossary terms (diffraction, interference, intensity level, beat frequency) are consistent. "Conversions", "Reading the graph" and "Justifies that ..." read as house style, not errors. `### Yleisiä virheitä` and `### Hyväksytään myös` are structure keys translated at render (`practice.py` EXTRA, `practice.mistakes`), so they are not a language error. Hints and mistake feedback are correct and name the error. Figures (`fy5-10`, `fy5-12`, `fy5-13`, `s3` graphs) were omitted from the packet and I did not judge them (visual report). Not run: the browser, and the 360 px captures (none in the packet).
