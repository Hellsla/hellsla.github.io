VERDICT: PASS
CONTENT-HASH: eb2252bae132d172

## Blocking

None.

## Polish

- akt-f18, `tutkimus`: 10.5-35.1 GBq is high for a research laboratory sample; a smaller range would be more natural.

## Checked

- Round 1 blocking item 1 fixed: the `pet` context is a production batch for PET scans; 3.5-35 GBq is a realistic batch (fi, en, fi-easy).
- Round 1 blocking item 2 fixed: the `sairaala` context is a sample delivered to a hospital department, no longer a treatment dose; 4.6-46 MBq is plausible for that.
- Stated numbers of nuclei recomputed: I-131 4.6e12 to 4.6e13 and Tc-99m 6.1e12 to 3.0e13 (text 10^12-10^14), F-18 3.3e13 to 3.3e14 (text 10^13-10^15): all right.
- The reason for three figures now names mass, half-life and molar mass: right.
- The aligned block N, lambda, A = lambda N and its last line are right in all three languages.
- 12 hand tests and all 900 rows recomputed with my own code: answers and every error value match, none within 3 % of the answer.
