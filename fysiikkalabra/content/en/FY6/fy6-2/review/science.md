VERDICT: PASS
CONTENT-HASH: f918f52ae17e3576

## Blocking

## Polish
- inquiry.json simulaatio.model (sim.js:958): the fuse has no memory, so changing *Batteries* also renews a blown fuse. Example: meter across the resistor on 200 mA blows the fuse at N = 3 (272.7 mA) but reads 181.8 mA at N = 2. The model box names only the connection and the selector. Fix: add "or the number of batteries".
- lesson.md:300 and inquiry.json tarkistus-2 solution: the rounding of error limits is uneven. 0.0095 V is written 0.010 V (two figures although the first figure is 9), while 6.23 mV is rounded down to 6 mV, below the calculated bound. Fix: say that 0.010 V keeps the decimals of the reading 1.500 V, and round limits up (7 mV) or say why the FY1 rule is used.
- lesson.md:300: "relative error limits 2 % and 0.67 %" come from the rounded limits; unrounded they are 1.8 % and 0.63 %. Fix: say that the rounded limits are used.
- lesson.md:304: "cannot be less accurate … when the percentage part of the ranges is the same" also needs the same $n$. Fix: write "the same $p$ and $n$", as line 218 does.
- sim.js:999 `ImA` on the 10 A range: the display 0.10 A goes into the table as "100" mA, which suggests three significant figures. No guided experiment reaches this, because koe-1 locks 200 mA. Fix: keep the range's decimals.

## Checked
- Earlier blocking item fixed: `UV`/`ImA` now export the display string with the range's decimals (`shownAs(reading, R.dec)`). So koe-3 records 1.50 V on the 20 V range and 1.500 V on the 2 V range, as the lesson says.
- My own script reproduces every sim value: 97.8 mA, 1.500 V, 4.49998 V in series (0.45 µA, lamp dark). Ammeter across the lamp: 136.4 mA, lamp 1.24 mW < 4 mW, no fuse. Across the resistor 272.7 mA, fuse blows. Across the battery 4.5 A, fuse blows. 3.000 V on the 2 V range shows OL.
- My script also reproduces every calculated answer: worked example 0.0275/0.0095 V, about a third; siirto 152 % (mistakes 2 %, 17 %; 2.1 % on 200 mA); tarkistus-2 6.23 mV (mistakes 4.23, 24.23); virhe 0.050 V, 0.8 %; pysahdy at 0.100 V; exit ticket 0.035 V.
- ennuste-1, ennuste-2 and tarkistus-1 each have exactly one correct option, and every distractor's feedback states the right physics and model numbers.
- koe-1 and koe-2 lock the range and N and vary only the connection. koe-3 varies the range. `simState` gives ImA, UV and lamppu at the initial values.
- The error-bands figure is to scale (6000 px/V; ±0.03 V and ±0.010 V; ratio 1:3).
- The connection figures and the wrong-connection figures show the meters in the right places, with conventional current running + → −.
- The model box states the assumptions: ideal cells, constant lamp resistance (with a note on real filaments), the meter resistances, and model values that are not measurements.
- Theory, summary, glossary, conclusion model answer, tarkistus-3 (about 2 %) and the exit ticket say the same thing.
- Scope fits FY6. Resistance is only previewed and points ahead to Ohm's law.
