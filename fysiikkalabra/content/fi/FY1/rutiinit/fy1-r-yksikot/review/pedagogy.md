VERDICT: PASS
CONTENT-HASH: 89175d5ba770d851

## Blocking
- none (the earlier block is closed: `kmh-ms-jaettu-1000` is now `v * 1000`, matching its feedback "kilometrit metreiksi, tunnit mukana", which gives 1 h = 3600 s as the repair).

## Polish
- fi-easy feedback words ("kuutioitu", "neliöidään") are still hard; easy wordings would help.
- Directions: only km/h and m/s go both ways; the other variants go one way (accepted, queued 46.5).

## Checked
Read rutiinit/FY1/fy1-r-yksikot.json (variants, error formulas, ranges), the fi content JSON (solutions, feedbacks) and the regenerated packet changes. Verified: (1) the jaettu-1000 formula and feedback agree; (2) min-s is "tavallinen" and the jaettu-60 error is gone, leaving `t*100` and no-conversion errors; (3) the Sijoitus step is `{{v}}·k unit`, number first and then the factor with the new unit, in line with the lesson's "4,2·1000 m"; (4) the gcm3-kgm3 'lineaarinen' feedback now says to convert the mass too, so a student who fixes the volume only is not stranded; (5) the min-s contexts "Ajanotto näyttää ajaksi …" read naturally. Seven solution steps stay intact; the feedback is blame-free and does not give the answer. Phone captures not reopened; no mechanics changed.
