# Science review (delta): TSC lesson 1, 25-event timeline

Scope: `git diff origin/main -- assets jaksot`. The card facts were not checked again (passed 2026-12-12).
Not counted, already with the teacher: the eras note "The timeline stops in 2022" and the row label "Years on the timeline".

## Blocking

1. **B, `timeline-intro`, paragraph 3: the answer cannot be read from the bar.** The bar is labelled only 1957 and 2026, with no decade marks, and close events merge: Curiosity and Voyager 1 (2012) are 0.7 px apart on a 1000 px bar, Perseverance and Ingenuity 0.7 px on a 300 px bar. The list does give the answer: 1950s 1, 1960s 3, 1970s 3, 1980s 1, 1990s 3, 2000s 3, 2010s 4, **2020s 7** (25 in all). The events are also a selection, so the count is not about all space events.
   - NOW: "in which decade do you think the most events happened? Write it down. Then check your guess with the bar at the top of the timeline."
   - NEW: "which decade do you think has the most events on this timeline? Write it down. Then check your guess: count the years in the list. The timeline is a selection, not every space event."
   - Alternative: decade marks on the bar. Merged ticks would still hide events.

2. **A, `eras` against the bar (`ERAS` in model.js): two different sets of three eras.** The bar shows "Racing to the Moon" (to 1975), "Shuttles, stations and probes" (1976 to 2011) and "Robots, companies and the Moon again" (from 2012). The table shows "People on the Moon" (1969 to 1972), "Stations and telescopes" (1990 to today) and "The Moon and Mars again" (2021 and 2022). The station today is in era 3 on the bar and era 2 in the table. The first objective asks for "three eras", so the student cannot tell which.
   - NOW (`eras` lead): "Which era would you have liked to see? Compare them. The buttons show or hide an era."
   - NEW: "Which era would you have liked to see? Compare them. The buttons show or hide an era. The bar on the timeline divides the years by date; this table groups events by goal, so its eras can overlap."

3. **B, `eras`, "Who or what travelled", third column: true only for the two events in the table.** The timeline now has Artemis II, with four people, in the same era.
   - NOW: "A robot helicopter and an uncrewed spacecraft"
   - NEW: "A robot helicopter and an uncrewed spacecraft; in 2026, four people on Artemis II"

## Polish

- `eras`, "Where", second column says "Earth orbit". The timeline now also has the Webb telescope, which orbits the Sun, not Earth. The cell is right for its own main events (Hubble and the station).

## Checked

- `jakso.json` and lessons 2 to 13, by a search for years, missions and spacecraft: no contradiction found. Voyager 1 (1977, first in interstellar space), Apollo 13 (11 to 17 April 1970, lesson 10), Curiosity's 2012 landing (lesson 12) and Perseverance agree with the cards.
- Rest of lesson 1: objectives, concepts, vocabulary, exercises 1 to 6 and check answers still hold. The Figure 2 caption and alt text describe the seven-event fallback correctly.
- Numbers: 25 events in date order; 24 steps of 1.6 s = 38 s ("about 40 seconds"); 2026 − 1957 = 69; one light-day = 2.59·10^13 m = 25.9 billion km.
- Read from code and the saved screenshots; the page was not run in a browser.

FAIL

## Round 2 (delta, commit 3b1308ebc)

Judged only the changes since round 1, from the diff; the page was not run.

- Finding 1, closed: the guess is now checked "with the years in the list". The list gives the answer: 2020s, 7 of 25 events (2010s: 4). Polish only: the text does not say that the timeline is a selection of events.
- Finding 2, closed: the era names are gone from the bar, `model.js` and `sim.js`. The table's three eras are now the only set on the page.
- Finding 3, closed: "A robot helicopter, an uncrewed spacecraft and, in 2026, four people on Artemis II" and "2021 to 2026" agree with the Artemis II card (1 to 10 April 2026, four people on board).
- Philae: the new drawing shows a lander on grey ground with no parachute, which is right for a comet with no atmosphere to slow a lander. The alt text matches. Huygens and Mars Pathfinder keep the drawing with a parachute, which both used.
- Still open as polish: "Where: Earth orbit" does not cover the Webb telescope.

PASS
