VERDICT: PASS
CONTENT-HASH: 7e315e390e900f6e

## Blocking
- None.

## Polish
- fi-easy situation (carried over, text unchanged): "nuolen paksuus kertoo, kuinka paljon energiaa on" leaves out the proportionality that fi and en state and the solution uses. Suggest: "Kun nuoli on kaksi kertaa niin paksu, energiaa on kaksi kertaa niin paljon."

## Checked
Delta review: since the passed version (3d0d245f5a627f28) only the fi-easy text has changed, with "energia, jonka haluamme saada" added to "hyötyenergia". Checked in each place: the `hyoty` question and the `otto` situations of the toy car, fan and pump. All are physically right: the words mean the motor's useful output E_a (green arrow), not the input E_o, and agree with "Häviö tarkoittaa energiaa, josta ei ole hyötyä" and E_o = E_a + E_h in the solutions. Given values, units and what is asked are unchanged. Recomputed the answers of all 900 rows with own formulas: no difference. Error values, hand tests and the picture were not rechecked; they have not changed.
