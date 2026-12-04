VERDICT: PASS
CONTENT-HASH: c5f8538a8d5e5601

## Blocking

## Polish
- inquiry.json:540 (simulation `model`) — the earlier item still stands: "as in real LEDs" is stated as general, while the theory and now the exit ticket say "usually" or "in the data sets of this chapter". Write "as in many real LEDs".

## Checked
- Hash c5f8538a8d5e5601 (`--lang en`) at the start and at the end, the same as the packet's.
- exit-ticket.json: $U_\text{k} \approx \tfrac{hc}{e\lambda} = 3.06\,\text{V}$ at $405\,\text{nm}$ (recomputed 3.062 V). The new claim "in the data sets of this chapter the measured threshold voltage is slightly smaller" is true for every data set in the chapter: the six model LEDs differ by $-0.06$ to $-0.12\,\text{V}$ (violet $2.95$ against $3.06\,\text{V}$), and both worked-example points lie below $\tfrac{hf}{e}$ (1.74 against 1.86 V, 2.96 against 3.10 V). The claim is now scoped to the chapter's data, which fixes the general "usually".
- Hook (inquiry.json:19) and hero aria-label: "the voltage of the source is the same for all of them (the protective resistors are left out of the picture)" is now physically right. With a series resistor, the voltage across each LED is not the source voltage. This settles my earlier hook Polish item. The image description matches it, and the figures.json entry is teacher-approved.
- koe-1 and prediction 1 `min` 3 → 5: there are six LEDs, so the experiment can supply five rows. With five recorded LEDs, at least one of the dark ones (green 0.11 mA, blue, violet about 0) is among them, so the evidence the prediction needs is there before the reveal. The setup is unchanged: U is locked at 2.20 V and λ is varied.
- No number, formula or simulation code changed in the diff.
