VERDICT: FAIL
CONTENT-HASH: ed96b58821a8411a

## Blocking
- content/fi/FY2/fy2-3/inquiry.json:458 (`tarkistus-2`, mistake 13.2) — "tunteina annetun energian" names the wrong unit (energy given in hours); it is wrong and misleading, and answer 13 now shows it too. en and fi-easy say watt-hours. Replace "Jaoit tunteina annetun energian minuuteilla" with "Jaoit wattitunteina annetun energian minuuteilla".

## Polish
- inquiry.json `tarkistus-2` hint 1 — "jotta tulos on wateissa" — "jotta tulos on watteina".
- inquiry.json `simulaatio` model — "luvun taulukon" powers include the 10 W lamp and 1000 W toaster, which the lesson table lacks — say "tyypillisiä pyöristettyjä arvoja" or add the rows.
- inquiry.json `tarkistus-1` option 3 — "tulo on 1500" holds for neither device pair; an arithmetic slip, not a misconception.

## Checked
- B 888 change: 13.2 with 2 % tolerance catches 13, 13.3 and 13.33.
- Path: hook, committed prediction, koe-1 (can refute it: below, above, equal), graph/table reading, conclusion; slot scope kept (no work, force, efficiency).
- Worked example staged, one step per stage, not repeated elsewhere; exit ticket tests power times time.
- Option and mistake feedback names distinct errors; checks are conceptual, explain criteria observable; workload one lesson.
- test_inquiry (114 passed) and test_sims (fi, en, fi-easy) pass when rerun; the packet's FAIL lines are a stale checks.txt.
- No page captures exist (packet: none yet); judged from source. Figures' legibility and the simulation at 390/1280 px were not re-viewed.
