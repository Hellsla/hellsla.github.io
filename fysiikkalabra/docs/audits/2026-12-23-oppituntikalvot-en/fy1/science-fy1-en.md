# Science and faithfulness review: FY1 English slide decks (fy1-1 … fy1-8)

Reviewed at commit 8bffb7b2: every string of the English `kalvot.json` against the Finnish one, every entry of
`kalvot_figures.json`, and terminology against the English lesson pages. Paths are relative to `fysiikkalabra/`.

| Chapter | Verdict | Findings |
|---|---|---|
| fy1-1 | PASS | 1 minor |
| fy1-2 | PASS | 3 minor |
| fy1-3 | **FAIL** | 1 error (terminology), 1 minor |
| fy1-4 | PASS | 1 minor |
| fy1-5 | **FAIL** | 1 meaning differs (4 places), 1 error (unit), 1 minor |
| fy1-6 | PASS | 1 minor |
| fy1-7 | PASS | 2 minor |
| fy1-8 | PASS | 1 minor |

No wrong numerical value, sign, formula or decimal separator was found.

## Must fix

### 3.1 Gross error is called "blunder" in the figure (error, terminology)
`content/en/FY1/fy1-3/kalvot_figures.json`, slide `karkea` (figure `outlier`). Slide, title slide and lesson page say
"gross error"; the visible label beside the definition says "blunder?".
- FI `karkea virhe?` · EN now `blunder?` · suggested `gross error?` (check the label's fit)
- FI (alt) `… yksi on selvästi kauempana: karkea virhe.` · EN now `… one is clearly further away: a blunder.` · suggested `… one is clearly further away: a gross error.`

### 5.1 "Speed" is used both for signed v and for |v| (meaning differs)
`content/en/FY1/fy1-5/kalvot.json`. Finnish separates *nopeus* (signed v) from *vauhti* (|v|). The English slide `malli`
says "Speed is the magnitude of the velocity, |v|", and `pysahdy-suunta` has slope −2.0 m/s and speed 2.0 m/s, but the
next notes slides say that v and the slope *are* the speed. That is false for a falling line. The lesson page also
writes "speed" here, but adds that the quotient "gives the velocity with its sign"; the deck has no such sentence.

| Slide | Finnish | English now | Suggested |
|---|---|---|---|
| `kaava` (symbol v) | nopeus (m/s) | speed (m/s) | velocity (m/s) |
| `kuvaaja` (title) | Nopeus kuvaajasta | Speed from a graph | Velocity from a graph |
| `kuvaaja` | Sen **kulmakerroin** on nopeus: | Its **slope** is the speed: | Its **slope** is the velocity: |
| `pysahdy-suorat` | koska kulmakerroin eli nopeus on sama | because the slope, which is the speed, is the same | because the slope, which is the velocity, is the same |

The other uses of "speed" in this deck describe motion in the positive direction and can stay.

### 5.2 Two symbols for the day in one equation (error, unit)
`content/en/FY1/fy1-5/kalvot.json`, slide `ratk1`. The numerator has s/d and the result AU/day, so the units do not
visibly cancel. The lesson page has s/day.
- FI `86\,400\,\text{s/vrk}` · EN now `86\,400\,\text{s/d}` · suggested `86\,400\,\text{s/day}`

## Minor

"Alt" means the figure's text alternative, not visible on the slide.

| # | File, slide | Finnish | English now | Suggested |
|---|---|---|---|---|
| 1.1 | fy1-1 `kalvot_figures.json`, `valovuosi` (label, alt) | valovuotta; neljän valovuoden päässä | light years; four light years | light-years; four light-years (as on the slide and lesson page) |
| 2.1 | fy1-2 `kalvot_figures.json`, `mittakaavat` (label, alt) | valovuosi | light year | light-year |
| 2.2 | fy1-2 `kalvot_figures.json`, `muunnos` (label); `suure` (alt) | lukuarvo kerrotaan; lukuarvo kertaa yksikkö | multiply the number; a number times a unit | multiply the numerical value (check fit); a numerical value times a unit |
| 2.3 | fy1-2 `kalvot_figures.json`, `tarkkuus` (alt) | 384 400 km | 384,400 km | 384 400 km (the slide's thousands separator) |
| 3.2 | fy1-3 `kalvot_figures.json`, `esim1` (alt) | kaltevaa kourua pitkin | an inclined groove | an inclined channel (title-slide notes and lesson page) |
| 4.1 | fy1-4 `kalvot_figures.json`, `herate` (alt) | Kärryn matka s | The distance s of a cart | The distance s of a trolley (as on the slide) |
| 5.3 | fy1-5 `kalvot_figures.json`, `tasainen`, `pysahdy-verr`, `kaava`, `virhekasitys` (alt) | kärry | cart | trolley (as on the slides) |
| 6.1 | fy1-6 `kalvot_figures.json`, `pysahdy-nopeus`, `kiihtyvyys` (alt) | nopeusnuoli | speed arrow | velocity arrow (an arrow has a direction; lesson page term) |
| 7.1 | fy1-7 `kalvot_figures.json`, `esim1`, `ratk1` (alt) | Rautapalkki | An iron bar | An iron beam (as on the slides) |
| 7.2 | fy1-7 `kalvot_figures.json`, `siirtyma` (label) | periaatekuva | principle sketch | schematic diagram ("principle sketch" is not an English term) |
| 8.1 | fy1-8 `kalvot_figures.json`, `poytakirja` (alt) | Mittauspöytäkirjan taulukko | A table of the measurement record | A table from the lab record (as on the slide) |

## Checked
- Structure: same slides, order, item counts and `calc` expressions in both languages in all eight chapters. The only
  layout difference is fy1-8 `raportti` (`cols` c46 in Finnish, c55 in English), which changes no content.
- Recomputed: 6.5·10⁴ and 5 powers of ten; 3.8·10¹⁶ m; 4.503·10⁹ km and 4.17 h; mean 3.1817 s, ±0.12 s, 3.8 %;
  8.0 °C/min and 2.5 min; 0.0088602 AU/day, 144.9 AU, 2.17·10¹⁰ km, 142.6 AU on 15 February 2026; 14.715 m/s and
  52.97 km/h; 15.1 kg; 1.68 m, 1.2 s and 17 %. All agree with the slides.
- Numbers in the figure texts agree between the languages apart from the separator in 2.3.
- "(2.0 s; 3.0 m)" with a semicolon is the lesson page's own notation, so it is not a finding. The same holds for
  "Acceleration: the change in speed per unit of time".
- The contact sheets in this folder were viewed for all chapters. The fy1-3 slide 7 and fy1-8 slide 14 images are older
  than the last commit and still show the shortened wording, so the fit of the new texts there was not seen.
- The simulations were seen only in their opening views; they were not run.
