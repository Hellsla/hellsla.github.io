VERDICT: PASS
CONTENT-HASH: e006801dde2c2cb9

## Blocking
None.

## Polish
- inquiry.json:189, prompt "Sort each statement from the sources": two statements are not in Sources A-E. The invasion of Czechoslovakia is not in unit.md at all, and Source B gives physical objections, not distrust of a rival country. Both are fair history and the key is unaffected. Suggested: "Sort each statement."

## Checked
- Delta review (diff against origin/main), plus the whole sorting task `fx-ic-sort`, which had not been visible before. The rest of the unit was not judged again.
- The task's embedded JSON now parses (checked with Python, not in a browser): seven items, every answer is one of the two options.
- Evidence: about 1 keV from scattered laser light (Source D); agreement with other methods where comparable (D); energy held for more than 10 ms (Source A), rightly marked as the Soviet team's own measurement. All three are measurements of the plasma.
- Circumstance: invasion of August 1968, the accompanying rule and being watched (Source C), distrust, the Soviet co-author Sannikov (D). None measures the plasma. Exactly one right option for each item, and the feedback fits.
- keV task recomputed: T = 1.160·10^7 K. 12 is 3.4 % off, outside the 2 % tolerance, and the solution no longer offers it.
- Magnetic method measures the plasma's total energy, ions included: right, the same in unit.md:33 and the feedback; the runaway-electron argument still follows.
