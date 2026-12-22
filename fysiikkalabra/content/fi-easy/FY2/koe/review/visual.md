VERDICT: PASS
CONTENT-HASH: 8078a7a84b1e0a43

## Blocking

## Polish
- [Minor] solutions.md fy2-k3 Mallivastaus (line 145) — about 118 words in one paragraph, and "Pellettien poltossa vapautuu energiaa kohti enemmän hiilidioksidia" is hard for S2 readers — write "energiayksikköä kohti" and split the paragraph before "Tarkastelujakso eli tarkasteltava aika ratkaisee".
- [Minor] fy2-k1 b) Perustelu — "pallon ja lattian lämpöenergiaksi" is MAOL's FY2 term and is kept, but "lämpöenergia" is not explained for S2 readers — add "eli sisäenergiaksi" or a short gloss, if the teacher allows.
- [Minor] Method limit: the screenshot tool captures Finnish only. The fi-easy page was judged from the source files, preview/FY2-koe.html (Finnish) and a script comparison against the Finnish exam.

- [Minor] solutions.md fy2-k5 d Mallivastaus (line 310) — the last sentence repeats the life-cycle list just given ("valmistus ... rakentaminen") — drop it or turn it into one example.

## Checked
- Delta (task 88.4b, B 535): git diff origin/main and HEAD show only fy2-k6 d Vastaus ("vaihtelee voimakkaasti vuorokauden aikana") and the fy2-k5 b rubric ("Osa lämmöstä karkaa ..."); no numbers, units or LaTeX changed; no other mention contradicts them (k5 solution line 289 already says "Osa lämmöstä"); practice.py check FY2/koe OK.
- Round 2: re-ran the fragment comparison against the Finnish exam (tasks.json and solutions.md, 421 lines): no differences. The three changed passages (k1 e hukkalämpö definition in line 97, k1 j efektiivinen säteilylämpötila in line 31, k5 d "koko elinkaaren ajalta") read as plain, correct Selkeä suomi, and the explanation comes at the first use.
- tasks.json: every `$…$` fragment in every text, choice and part is identical to the approved Finnish exam (script walk, no differences). The keys and the list lengths match.
- solutions.md: line count 421 and headings are identical to the Finnish file. Every `$…$` fragment on every line is identical, so there are no changes to numbers, units, `\cdot`, decimal commas or colon division.
- Script scan of tasks.json and solutions.md for plain number+unit, ×, ÷ and sentences over 32 words: none (the two hits were table rows). The only paragraph over 110 words is the k3 Mallivastaus above.
- figures.json: both aria-labels (the bar chart of solar production) are present and say what is shown and the peak value. The Finnish page preview/FY2-koe.html has 0 katex-error.
- Task texts k2–k7 read as situation first, question last. Difficult words (dynamo, hyötysuhde, lämpöarvo, epävarmuus, voimansiirto, kaukolämpöverkko) are explained where they first appear.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
