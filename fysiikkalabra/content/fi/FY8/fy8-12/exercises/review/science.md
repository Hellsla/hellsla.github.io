VERDICT: FAIL
CONTENT-HASH: 18a3f13383542c48

## Blocking
- exercises.json:544–550 (L3-06, table row 5,0 MeV; same table as the diff) — **A**, wrong sourced values. The caption says the shares are rounded from NIST XCOM without coherent scattering. XCOM gives for lead photoelectric 3,0 %, Compton 46,4 %, pair 50,6 %, but the table has 6 / 47 / 47: the photoelectric share is double, and pair production looks tied with Compton although it is the largest. Water is 91,6 % / 8,4 %, but the table has 91 / 9. — Change the row to water 0 / 92 / 8 and lead 3 / 46 / 51. No answer or solution text uses these values.

## Polish
- solutions.md:434 (L2-08) — "suuruusluokkaa 10 eV … on aivan eri suuruusluokkaa" repeats the word — for example "on noin miljoona kertaa suurempi", as the answer above says.

## Checked
- Delta review: only the diff and the table it changes were judged; unchanged tasks stand on the earlier PASS.
- The table was compared with NIST XCOM (queried for H2O and Pb, shares of the total without coherent scattering).
- Changed row right: water at 0,05 MeV photoelectric 13,1 %, Compton 86,8 %, so 13 / 87; the solution's 87 % agrees.
- The other rows (0,1; 0,5; 1,0; 20 MeV) and lead at 0,05 MeV agree with XCOM when rounded.
- L3-06 conclusions (Compton, photoelectric, Compton, pair) and 5,0 − 1,022 = 3,978 MeV hold with the corrected values too.
- L2-08: photon energy 14,48 µeV recomputed; 10 eV is 6,9 · 10⁵ times larger. "Suuruusluokkaa 10 eV" is right, since some atoms ionise below 10 eV.
- Hash the same at start and end.
