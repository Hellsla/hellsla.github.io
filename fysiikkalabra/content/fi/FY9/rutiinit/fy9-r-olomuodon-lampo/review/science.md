VERDICT: PASS
CONTENT-HASH: a3cd740fdbd9d436

## Blocking
None.

## Polish
- `jaatikko` "Jäälohkare" for 0.30–0.90 kg: "lohkare" suggests something much bigger. "Jääpala" or "jäänpala" would fit better. The physics is right.
- `pyykki`: evaporation at the boiling point is a stated assumption (C).

## Checked
- Round 3 delta. The earlier Blocking item is fixed. The `olomuoto-sulaminen-m` / `jaakaappi` context is now plural in all three languages: fi and fi-easy say "Jääpaloihin siirtyy …, ja jää sulaa", and en says "transferred to ice cubes". The melted mass is 120–749 g, which is realistic for several ice cubes (a tray of them). The wording matches `jaapala` in sulaminen-q.
- Diff since round 2 (`git diff HEAD`): these three context lines are the only change. The template `rutiinit/FY9/fy9-r-olomuodon-lampo.json` is unchanged, so the numbers, ranges and error values are as in the round-2 packet (/tmp/claude-0/s/239950393910/scratchpad/pk2/olomuodon-lampo.txt). That packet had 1200 rows, all recomputed, with 0 mismatches, and it still applies.
- The changed text has no new defects. Numbers and units are in LaTeX, the situation comes first, and "jää sulaa" still agrees in number with the plural subject.
- The round-2 fixes are still in place: the hoyrystyminen-mj step 7, `$6{,}8$`, "Jääpallo", "Jäähän" and the fi-easy heading.
