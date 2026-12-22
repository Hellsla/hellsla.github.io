VERDICT: PASS
CONTENT-HASH: da09daa253975f43

## Blocking
None.

## Polish
- `pred-fuel`, correct option: "releases millions of electronvolts instead of a few" could also say "per atom", like the two changed feedbacks.
- Outside the delta: "fades within about 100 years" does not name low-activation materials as its condition (audit D7), and `pred-waste` names only fission products, not the actinides, as the long-lived part of spent fuel (audit D8). Both are open.

## Checked
- Delta since f811d9ee: feedback of `pred-fuel` (two options) and `check-1`, one sentence in unit.md.
- "A few electronvolts for each atom that takes part": petrol as octane, 46.4 MJ/kg, gives 55 eV per molecule, 2.1 eV per fuel atom and 1.1 eV per atom with the oxygen counted. The old "per molecule" was wrong; the new wording is right.
- "Millions of times" still follows: 17.6 MeV against a few eV, and 7.3e6 per kilogram in the worked example.
- Wrong options: 0.2 g / 0.21 mg = 950 (a thousand) and 20 g / 0.21 mg = 95 000 (a hundred thousand). Right.
- `check-1`: "extremely hot, over 100 million kelvin" is right; the false "hottest thing on Earth" is gone and no other text of the unit repeats it.
