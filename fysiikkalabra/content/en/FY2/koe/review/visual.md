VERDICT: PASS
CONTENT-HASH: 05b279ee6a53ec00

## Blocking
(none)

## Polish
- [Minor] solutions.md fy2-k4 bar chart — the axis title `$\text{month}$` box runs x 522–592, so it sits 8 px from the figure edge (house margin 12 px; the Finnish `kk` box is 33 px wide) — shorten the box width to about 62.
- [Minor] tasks.json fy2-k7 text — "his muscles" and "the cyclist ... his food" assume a male cyclist; the Finnish text is neutral — write "the muscles" / "the cyclist's food".
- [Minor] tasks.json fy2-k2 text — "$12$ cents per kilowatt-hour" is a quantity with unit written half in words; consider "$12\,\text{c/kWh}$", as the solution does.
- [Minor] bar chart colour — the bars are velocity-blue `#1971c2`. This is the same as the approved Finnish figure, so it is not a translation matter. For science: none.

## Checked
- Delta 88.4b (B 535): `git diff origin/main` shows only fy2-k6 part d "varies strongly during the day" (solutions.md) and fy2-k5 b rubric "Part of the heat escapes" (tasks.json); numbers, LaTeX units and formatting untouched; no other mention (hourly, small part) or figure contradicts them; `practice.py check FY2/koe` OK. No screenshots.
- No screenshots (the tool only captures Finnish). Judged the translation from the source files, the Finnish preview and the figure source (the SVG's geometry in `solutions.md`).
- Figure fy2-k4-bars: bar heights match the table at 0.3 px/kWh, ticks and axes follow the graph rules, every label is LaTeX, and the aria-label is translated through figures.json.
- Numbers and formulas compared with the Finnish text, token by token: they match except for decimal punctuation (decimal point in English, as it should be).
- Units: `\,\text{}` throughout, `\cdot` only, no ×/÷, no plain quantities except the one in the Polish list.
- The headings "Yleisiä virheitä" and "Hyväksytään myös" are left in Finnish, as in the FY1 English reference (they are structural keys).
- Language: fluent, consistent terms (efficiency, heating value, base load, regulating power), one instructional voice.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
