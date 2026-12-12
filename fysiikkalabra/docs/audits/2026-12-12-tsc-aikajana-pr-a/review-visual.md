PASS

Delta re-review after the fixes. Captures reopened: 360 start, moon-filter and playing; 1280 playing.

## Major
None. Both earlier Majors are closed.
1. Dimmed rows (sim.css:52-53): opacity .8 with a white dot. The subline is about 4.9:1 and the year is well above 4.5:1. The dimmed rows now read as dimmed through the open dot, and the text stays legible (1280 playing).
2. 360 px bar (sim.css:60): two-row grid with year and Play on the first row, and era and count on one line below. There is no mid-word break. The bar is about 108-130 px tall (was about 200). The counts are "25 events" and "6 of 25 events". The era and count fit on one line in all three 360 captures.

## Minor, carried over
- The p-*.svg fills (#f0b27a, #f2b84b, #e9b88f, #2f74b5, #bcdcf3, #c9ccd6) go beyond navy/pink/blue. The orange doubles as the FY4 acceleration colour. A stray `<rect fill="none">` is in p-shuttle.svg.
- The year-scale labels (.tl-y0/.tl-y1, 13 px) are slightly small, and their white-on-navy contrast is fine.
- sim.js:16 reads reduced motion at setup; the Play button is not toggled if the setting changes later.
- sim.css:39 the navy focus shadow is invisible on the navy bar; the white ring still shows.

No regressions seen: no overlap or overflow, the rows and the ISS caption are intact, and the 1280 bar is unchanged.
