VERDICT: PASS
CONTENT-HASH: 221c50d4f3afe932

## Blocking
None.

## Polish
- Outside the delta, still open: "fades within about 100 years" does not name low-activation materials as its condition (audit D7), and spent fuel's long-lived part is named only as fission products, not actinides (audit D8).
- Worked example, substitution: the line now reads 2.820 · 10^-12 / 8.355 · 10^-27 = 3.3747 · 10^14, but the shown rounded values give 3.3752. The result is right from unrounded values and leads to the right 3.37; a short note "(from unrounded values)" would explain the difference. Replaces the earlier item on 3.375.

## Checked
- Delta review of commit 902f2b15 (WEST record, ITER figures). Changed: one feedback on the meaning of $Q$, and a source.
- CEA release of 11 December 2026: 2,322 s on 10 December 2026, nearly 75 % longer than WEST's February 2025 record; 4.6 GJ injected at 2 MW, "a new world record for the total energy injected into a tokamak plasma". It does not call the duration a world record.
- "In December 2026 the tokamak WEST held a plasma for more than 38 minutes": 2322 s = 38.7 min, right, and it claims no record. The option is still wrong for the reason given (a ratio of powers, not of times).
- The sorting item with 1337 s (12 February 2025) is dated, and its feedback already says that a record stays a result "even if a later machine beats it". Its answer holds.
- Fix review (working tree after commit 2206b2a3): `unit.json` source title now ties the world record to the 4.6 GJ, not to the duration, as CEA's release does (page opened again). The earlier Polish item on it is resolved.
- Merge delta (3f43e997) against the version passed above (f902faab27f2435f): only "your notes" became "your notebook" in the reflection line of one inquiry.json prompt; no physics, number, option or answer changes.
- Delta 42feddc1..HEAD (C3). 2.820e-12 / 8.355e-27 = 3.3752e14, shown as 3.375e14: right. Ratio 3.375e14 / 4.64e7 = 7.27e6: right.
- From the given data without rounding, 17.6 x 1.602e-13 / (5.030 x 1.661e-27) = 3.3747e14, so the final 3.37e14 is right.
- Delta cd2200dd (3.375 → 3.3747 in two places). 17.6 x 1.602e-13 = 2.81952e-12 J; 5.030 x 1.661e-27 = 8.35483e-27 kg; quotient 3.37472e14 J/kg: right, and it now rounds to the answer 3.37e14. Ratio / 4.64e7 = 7.27e6: right.
