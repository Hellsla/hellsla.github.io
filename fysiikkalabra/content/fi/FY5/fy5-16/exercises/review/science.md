VERDICT: FAIL
CONTENT-HASH: ffe63794957bee9d

## Blocking
- exercises.json:12 and exercises.json:13 (L1-01, values 4 and 7,473) — **A**, definition and internal consistency: "puolittaa sallitun ajan" calls the reference time an allowed time. The lesson's Kaava says the opposite: "Vertailuaika ei ole sallittu eikä turvallinen aika, vaan laskennallinen vertailuarvo", and the task asks for the time of an equal energy dose. The hint gives a safety meaning the quantity does not have — write "Jokainen $3\,\text{dB}$:n lisäys puolittaa vertailuajan. Kuinka monta tällaista askelta tasojen välillä on?" in both.

## Polish

## Checked
- Scope (coordinator): only the added `mistakes` hints were judged. The other changes in the packet's diff were not reviewed here; another session reviews them.
- 13 hints in 11 tasks. Every wrong value recomputed from the task data in one script; all agree.
- L1-01: one halving (4 h) and 8·85/91 (7,473 h). The values and the question are right; only the term is wrong.
- L1-02, L1-03, L1-04: levels added (140), level halved (44), attenuation added (129).
- L2-01 (8 h): second machine ignored. L2-02 (18,75 %): level ignored. L2-03: factor 10 instead of 20 (126,2 m), direct proportion (2,6 m). L2-04 (0,225 s): inverse ratio 30/60.
- L2-07 (60 min): the student's own result. L3-01 (100 %): the mean of the levels, 85 dB. L3-05 (0,25 h): 100 dB without the earplugs, n = 5.
- Apart from L1-01, the feedback is physically right. No hint gives the answer.
- The wrong values are more than 5 % from the answer, and their tolerance bands do not overlap the answer's.
- Hash ffe63794957bee9d at the start and at the end.
