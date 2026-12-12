VERDICT: PASS
CONTENT-HASH: 9b67389777af0af5

## Blocking
- none

## Polish
- Every variant goes small unit to big unit, so the number always shrinks (accepted by design; reverse directions queued as 46.5).
- fi-easy feedback keeps hard words ("etuliitteiden kertoimet"); the feedback "Katso etuliitteiden kertoimet" could point to the lesson's prefix figure.

## Checked
Read rutiinit/FY1/fy1-r-etuliitteet.json (variants, ranges, errors), the fi content JSON (Sijoitus step, solutions) and the regenerated packet changes. Verified: the pen range is now 100–199 mm and the mg-g berry range 100–500 mg, both realistic; the Sijoitus step reads `s = {{s}}·10^-3 m` (number first, then the factor with the new unit), matching the lesson; the mg-g error ids exist (no conversion, wrong direction, sata, miljoona). The solution keeps seven steps and the feedback is blame-free and withholds the answer. Mechanics are unchanged.
