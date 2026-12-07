VERDICT: PASS

## Blocking
(none)

## Polish
- [Minor] s11 (sum line, 3 pieces) and s13 (sum line `\sum I_i\Delta m_i`) in fi, en and fi-easy: at 360 px the `aligned` blocks are 296-364 px wide in a 271 px box. They scroll sideways (overflow-x:auto) and the last term is cut off at the edge (e.g. "1,40 · 0,58 +" ends mid-number). Break after every second term, so that the result line and each line fit without scrolling. s11 has three such blocks (345, 296 and 315 px), s13 has two (364 and 342 px).
- [Minor] The tables of s11 and s13 are narrow (140 and 123 px) in a 299 px container. They render correctly with a unit in each header and a decimal comma, but a little more column spacing would help.

## Checked
- Built fy9-magnetismi-valo (fi, en, fi-easy) and used Playwright with Chrome at 360 and 1280 px. Opened task-closed cards and all hints and solutions for s10-s16.
- Page overflow: none in any language or width (scrollWidth equals innerWidth).
- Opened as images: s11 table, s11 sum line, s13 sum line, s13 table (fi) and the first and middle parts of the s16 card at 360 px.
- The other captures (s10, s12, s14, s15; en, fi-easy; 1280 px) were measured only. I did not read each one.
- Overflow measurement: all display equations other than those above fit in 271 px. No equation is cut off by anything other than the sideways scroll.
- Plain-number-with-unit scan of the new tasks' text: no unit written outside LaTeX. Units are upright with a thin space, and fi uses a decimal comma in the sampled equations.
- Structure (Annettu/Kysytty/Periaate/Kaava/Muunnokset/Sijoitus/Vastaus/Järkevyys, hints 1-2, answer field) matches the s1-s9 pattern in the s16 card.
- I did not run a full proofreading pass over the Finnish text.
