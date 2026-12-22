# Science review: TSC Lesson 11 · Space Entrepreneurship (71.10k)

Reviewed: `jaksot/transatlantic/lessons/lesson-11.json` (md5 `6a75d5c512e8607b3855ab881dadd0ca`) and `jaksot/transatlantic/kuvat/l11-canvas.svg` (md5 `76b69b8790efea808f251d9cae8b08dd`).
I fully reviewed the committed version (HEAD, md5 `0ac23858…`). Between 17:56 and 18:00 UTC the file was edited while I was working on it. I waited until it had not changed for 90 s, then reviewed the whole diff from HEAD. The hashes above are from the end of the review.

## Blocking
None.

## Minor (not blocking)
1. **B (claim says more than the source).** Example 1 says: "Since the 1990s NASA's Johnson Space Center has paid companies…". The NASA page says: "Beginning in the 1990s, the company Pioneer Astronautics won multiple SBIR contracts from Johnson Space Center". That is one company, with contracts from that time, and nothing says they are still running. Suggested text: "In the 1990s NASA's Johnson Space Center paid a company to build…".
2. **Slight imprecision.** Example 2 says the method helped find "about 200 paintings in one ancient temple". The source says the Angkor Wat tower paintings were found "along with about 200 other paintings throughout the complex". The number is fine. "temple complex" or "more than 200" would match the source exactly.
3. **Captures are out of date.** All 52 captures date from 17:56, before the edit. At 390 px they show the cost-calculator labels as raw `$n$`, `$p$` and `$np$`. The edit removed the symbols from the headers, so the current page probably no longer has this, but no capture shows it. This is for the visual reviewer.

## Checked
- **Numbers.** I recomputed every number in one script (scratchpad `l11.py`); all agree with the page:
  - Cost table: 12.00 + 3.50 + 2.00 + 2.50 + 1.00 = 21.00 EUR. The new Total quantity 5 is correct.
  - Ex1: 19.50 EUR. The board's share is 0.503, so the "about half" check holds.
  - Ex2: 14 EUR and 9.5 EUR.
  - Ex3: 240 h, 3.6 kWh, 0.54 EUR. E = Pt and kW·h are used correctly, and the two significant figures are explained.
  - Ex4: 25 % and 1.5 EUR.
  - Ex6: 10 EUR/a and 75 g/a for A, 13 EUR/a and 80 g/a for B. "A better on both" is right.
  - Check question 2: 16.00 EUR.
  - Timing: 8+8+4 = 20, 8+12+8+12 = 40 and 8+4+3 = 15 min, total 75 min.
  - Pitch: 120 words in 60 s is a realistic speaking rate.
- **Solutions.** All of them solve in symbols before putting numbers in (Σnᵢpᵢ, c = F/n + V, E = Pt, (m₁−m₂)/m₁) and end with a reasonableness check. The edited Ex6 now gives which lifetime was measured and which is guessed, and its solution uses that. The edited Ex5 is consistent.
- **NASA claims.** I opened all three Source pages:
  - "more than 2,400 spinoffs since 1976" is word for word.
  - CO₂ + H₂ → water and methane; the systems were "compact, efficient, and automated"; the CO₂ is captured and purified for carbonation; the technology is used in breweries and other industries. All of this matches the page.
  - Decorrelation stretch was "first applied to satellite imagery" (JPL/ASTER) and is used to find faded paintings. This matches.
- **Made-up data.** All example data is labelled as made up. No MAFY constant is used. The canvas figure (7 boxes) matches the alt text, the caption and the table. No physics guardrail is broken.
- **Captures.** I opened all 52: after-390-01…33 and after-1280-01…19.

PASS
