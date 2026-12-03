VERDICT: PASS
CONTENT-HASH: fa2a1aac62cab77e

## Blocking

None.

## Polish

- Step 3 is now one long paragraph (about 200 words: rule, worked limits, hand drawing, three scale modes, zero, zoom). A short list of the program settings would be easier to scan on a phone.
- The good plot's y-axis in the figure ends at 3 although the step 3 rule suggests an upper limit just above the largest value; check that the top point sits near the top (cosmetic, not a teaching error).

## Checked (full review, audit follow-up)

- Audit Major 1 (error-bar size source) resolved: step 5 says the bar is not a guess but comes from measurement, with the source by case (half the range of repeated measurements; reading precision or an estimate for a single one), says to compute first and then enter it, and says how (same value for all points, or its own column). The link to tvt-epavarmuus is kept for the slope uncertainty, and the program path (Sarakkeen ominaisuudet, Näytä virhepalkit, per column) is given.
- Audit Major 2 (scale choice not justified) resolved: step 3 now gives the reason (equal divisions, points fill the plot), a worked choice from the data (max l 0,78 m gives limit 0,8 m, divisions 0,1 m; max T² 3,1 gives 3,5 and 0,5), the cost of too large and too small limits, the hand-drawn case, when to show zero (does the line pass through the origin) and when not (60 to 80 C temperatures), and the zoom recovery.
- Nothing new broke: the screenshot-versus-text dataset difference (earlier Minor) is now stated in step 1; the good/bad figure matches its text and alt text (missing labels, polyline, scale to 20 versus filled scale with bars); the mistakes list and checklist agree with the steps; links are references, not copies.
- Hash checked at start and end with scripts/guides.py hash (matches fa2a1aac62cab77e). Remaining audit Minors (no exercise, checklist line on axes per model) are outside this guide's scope.
