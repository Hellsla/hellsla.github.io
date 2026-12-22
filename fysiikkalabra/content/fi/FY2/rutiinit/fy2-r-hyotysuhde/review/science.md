VERDICT: PASS
CONTENT-HASH: b74a67ef4721de80

## Blocking
- None.

## Polish
- `eta-energia` hand test ea = 460 kJ is above the largest context value 450 kJ; the arithmetic is right (carried over from the previous review).

## Checked
Delta review: since the passed version (1f5b5d710f688634) the sentence "Tämä on hyötyenergiaa (energiaa, jonka haluamme saada)." has been added to fi-easy `otettu`, kettle and LED. Both are physically right: the heat that goes into the water and the light the LED gives are the output E_a, not the input or the losses. They agree with the solution (given E_a, E_o = E_a/η), with the `eta-energia` kettle sentence and with the feedback. Given values, units and what is asked are unchanged. This closes the earlier polish note on these two contexts. Nothing was recomputed in this round, as no number or formula changed; the previous review recomputed the answers of all 1200 rows with own formulas and found no difference.
