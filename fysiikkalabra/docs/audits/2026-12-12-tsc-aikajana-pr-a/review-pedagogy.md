VERDICT: PASS

Scope: model.js, sim.js behaviour (read), lesson-01 blocks timeline-intro, sim-timeline, eras, 360 px start and playing captures. I did not run the sim in a browser.

## Major
None blocking. (M1 below is the one I would fix before publishing.)

- M1 (borderline): the sim has no prompt that makes students think. Play and filters are browsing. The lesson lead says only "press Play... pick a theme". Without a question the clock is entertainment. Suggested prompt, in the lead or the intro (the General UI line needs the teacher's permission for new interface text): "Before you press Play: in which decade do you think most of these events happened? Then use the scale bar to check." Or: "Pick Mars and deep space. Which events have a person on board? Which do not? Why might that be?" Another: "Press Moon: why is there a gap between 1972 and 2022?" These need no new controls.

## Minor
1. Language: mostly B1-B2, short sentences, good. Hard spots: "uncrewed", "interstellar space", "touched down", "fly-by", "truss" (alt text only), "outer Solar System". Voyager and Huygens texts rely on prior knowledge; a gloss for "interstellar" would help. The lesson block `calc` section mixes light-days (2.59e13 m) with year gaps without introduction; it looks out of place in a history timeline.
2. Clock/filter value: the clock adds something a still cannot (the uneven rhythm: 1957-72 burst, quiet period, return). The scale bar with equal-spaced list is explained twice (intro, model); one mention is enough. The 40 s run of 25 events opens a picture each time: ~1.6 s per event is too short to read the text at Normal; Slow should be the default for reading, or Play should pause on each opening. Tell students Play is for the rhythm and Next for reading.
3. Controls: Play, Pause, Previous, Next, Restart, Slow/Normal/Fast and chips are self-explanatory on the 360 px start capture. The "+" row marker is clear. The banner title is truncated badly in the playing shot ("Shuttle / s, sta- / tions and probes" breaks mid-word in a narrow column) and "25 events" wastes space; widen that column or shorten the era names on phones.
4. The sticky banner covers the list's top rows on a phone while playing (1998 row half hidden). Acceptable but cramped.
5. Themes: "People" overlaps with the others (an event can be in several), which is correct but unexplained; the count "n events shown of 25" helps. "Companies" shows only one event (Demo-2): a one-item filter looks odd.
6. Source/credit line: useful for scientific authenticity and appropriate for this age (teaches that dates come from a source), but the full line under every drawing ("Drawing made for this course, not a photo. Facts and date (...): NASA, "...", checked 12 December 2026.") is long and repeated 25 times. Suggest a shorter caption with the link and the checked date; keep the "drawing, not a photo" note, since it prevents students mistaking drawings for real images. Reused drawings (the same lander for Pathfinder and Huygens, capsule for four missions) may suggest the pictures show the real craft; the caption covers that.
7. Eras block: "Which era would you have liked to see?" is an opinion question; better "Which era changed most in who or what travelled?" Table is fine and readable.
8. Accessibility: reduced motion without a clock is handled; Play is pausable; no data collected; aria-live announcements exist. Good.
