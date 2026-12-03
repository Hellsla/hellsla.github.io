VERDICT: PASS
CONTENT-HASH: ffa061c1a007bddf

## Blocking

## Polish
- inquiry.json:105 (sim model box) — "kuten oikeissa LEDeissä" still reads as universal (carried over from the last round) — write "kuten oikeissa LEDeissä yleensä", as the theory says.

## Checked
- Hash ffa061c1a007bddf at the start and at the end. This was a delta review of the diff only.
- exit-ticket.json: the new wording, "tämän luvun aineistoissa mitattu kynnysjännite on hieman tätä pienempi", is true. In the chapter's data the violet point is 2,95 V and hc/(eλ) = 3,062 V at 405 nm, a gap of 0,11 V. It no longer claims a general rule for GaN laser diodes, which fixes my earlier Polish item.
- inquiry.json hook: "jännitelähteen jännite on kaikille sama (suojavastukset on jätetty pois kuvasta)" is now correct. With series resistors, the LEDs' own voltages differ and only the source voltage is common. The old "niiden jännite on joka hetki sama" was the inexact one.
- lesson.md hero aria-label: "samassa syöttöjännitteessä (suojavastukset …)" agrees with the hook.
- koe-1: min raised to 5, and the intro now asks for "ainakin viidellä". The six values (630–405 nm) are available, U stays locked at 2,20 V and λ is still the varied parameter. The ennuste-1 reveal (after koe-1, min 5) matches the experiment's min.
- No number, formula, model or sim code changed in the diff.
