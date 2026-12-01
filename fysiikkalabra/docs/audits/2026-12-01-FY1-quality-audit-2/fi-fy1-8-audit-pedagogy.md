VERDICT: PASS
CONTENT-HASH: 8ef566f4528f6157
## Blocking
(none)
## Polish
1. **Major** inquiry.json graafi / graafi-kysymys — the prompt gives the point $(5{,}0\,\text{s};\ 2{,}1\,\text{m})$ in words, so the figure is not needed: the student divides 2,1 by 5,0 and never reads a graph. Evidence: the same coordinates sit in the prompt, the hint and the figure's aria-label. Fix: ask "lue suoralta matka hetkellä $t = 5{,}0\,\text{s}$" and keep the coordinates out of the prompt and hints; the description gives the grid only.
2. **Minor** lesson.md:173-180 and the Tutki table — $\Delta t$ means two things: a fixed reaction-time estimate (0,2 s) in the formula, and half the range of three repeats (0,10–0,15 s) in the table. The 1,50 m row has $\varepsilon = 2{,}8\,\%$ at 3,6 s, which looks like it breaks the "at least 4 s" rule. Fix: one sentence in the table intro: "tässä $\Delta t$ on kolmen toiston vaihteluvälin puolikas; suunnittelussa käytetään kellon epävarmuutta 0,2 s".
3. **Minor** lesson.md:180 — "Epävarmuuden $\Delta t = 0{,}2\,\text{s}$ ja rajan $5\,\%$ yhdistelmällä aikaa pitää olla…" is clumsy Finnish. Fix: "Kun $\Delta t = 0{,}2\,\text{s}$ ja raja on $5\,\%$, aikaa pitää olla vähintään $4\,\text{s}$."
4. **Minor** exit-ticket.json question 1 repeats the Pysähdy item (0,2 s, 2,0 %, 10 s) with the same numbers, so it tests recall, not transfer. Fix: change the numbers or ask for a distance ($v$ given).
5. **Minor** inquiry.json — the core path (reflect and tarkistus-3 are optional) never closes the hook question with a written answer; correct options are mostly the longest (poytakirja, virhe, check-c2, reilu-koe), and the deterministic "answer positions" check fails. Fix: make `pohdi` core or give the hook a model answer; shorten the correct options or lengthen the distractors.
## Checked
- Path from hook to prediction to B's log to graph to fair-test check to theory to example to design task is coherent; prerequisites (fy1-3, fy1-4) suffice.
- Prediction is refutable: B's table refutes options 1 and 2, and each option's feedback repairs its misconception.
- Workload is about an hour without a simulation; a table, graph and design task suit the topic.
- Worked example has seven stages, one step each, and a sensible check (4,9 %).
- Figures (hero, setup, uncertainty graph) are legible at 390 px and sit by their paragraphs; one column at 1280 px.
- Etsi virhe, siirto and tarkistus-2 numbers verified (2,4 m; 14 m; 2,0 %).
- Finnish terms match the glossary.
## Scores
- 2 Activities/inquiry: 4 — refutable prediction, real data; the graph task needs the figure.
- 3 Lesson form: 4 — staged example, figures placed well; the two meanings of Δt are not separated.
- 4 Exercises/checks/exit ticket: 4 — good misconception feedback; the exit ticket duplicates the stop item.
- 5 Finnish: 4 — clear; one clumsy sentence.
- 6 Phone usability: 5 — nothing clipped in the captures.
