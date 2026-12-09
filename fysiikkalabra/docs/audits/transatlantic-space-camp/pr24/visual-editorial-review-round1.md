# Visual and editorial review: TSC lesson 2 "Living Beyond Earth", first half

Opened: s-worlds, s-compare (and moon-off state), s-fig-weight, s-fig-pressure, s-fig-heat, s-weight, s-radiation, s-vocabulary, s-language (360 px) and the SVG sources. Not opened: s-needs, s-certainty, the 1280 px crops (judged from source and the 360 px layout).

## Major
1. **fig-heat (heat-transfer.svg)**: hot and cold are shown by colour alone (red-tinted block, blue-tinted block, pale-orange/blue arrows). No text says "hot"/"cold", and orange means both "heat flow" (conduction) and "rising hot air" (convection) while the blue arrow means "sinking cold air". House rule: colour never alone. Fix: add LaTeX labels `$\text{hot}$` and `$\text{cold}$` under the blocks and the floor/radiating body (and "warm air rises", "cool air sinks" or H/C markers); in the radiation panel label the Sun-like disc "hot" and the blue block "cold". Also give the three panel titles a larger size: at 328 px they render at about 15 px, which is the minimum.

## Minor
1. **Scientific notation**: `3\times10^{-10}\,\text{Pa}` (compare table) and `1.0\times10^{5}\,\text{N}`, `1.0\times10^{4}\,\text{kg}`, `1.7\times10^{2}\,\text{kg}` (equations, Fig. 3 caption) use ×. House rule is `\cdot` for multiplication; if × is deliberate for powers of ten, state it as an exception, otherwise use `\cdot 10^{5}`.
2. **Unit substitution rows** (pressure and radiation sections): `101\,\text{kPa}\cdot 1\,\text{m}^2` gives `N` or `kg` with no conversion shown. Write `101\,000\,\text{Pa}` in the substituted row, or add one line "$101\,\text{kPa} = 101\,000\,\text{Pa}$", so the unit chain visibly closes.
3. **Language table, frame row Compare**: frame says `[fraction]` but the example uses `38 %`. Change to `[fraction / percentage]`.
4. **radiation text**: "tested on paper and in models" is odd. Suggest: "This is a technological possibility: it has been studied in plans and models, but not yet built on the Moon."
5. **Compare table**: the Moon cell "equator: −178 °C to 117 °C" breaks between "117" and "°C" on a phone. Use `\,{}^\circ\text{C}` inside one non-breaking group or put the range on two lines on purpose. The off-state of a world button (dashed outline, no fill) is subtle; add a clear on/off cue besides the fill, for example a tick on the active ones.

## Checked and fine
- Fig. 1: radii checked in the SVG (85 : 23.2 : 45.2 equals 6371 : 1737 : 3390); caption states the scale and radii; labels LaTeX.
- Fig. 2: bar lengths proportional (288.4 : 109.1 : 47.6 = 687 : 260 : 113), axis from zero, values with units; order differs from Fig. 1 (sorted by size), acceptable.
- Fig. 3: clear schematic, labelled "schematic", force and pressure values match the text.
- Compare table: bars, stacked rows on a phone, readable; note explains the mixed dose sources. Bars for rows without a clean ratio are omitted, which is right.
- Worked example rows aligned, units upright with thin space, decimal point used, no paragraph over about 120 words, heading hierarchy consistent. English is plain and suitable for second-language readers; vocabulary table hyphenates at syllables.

VERDICT: FAIL
