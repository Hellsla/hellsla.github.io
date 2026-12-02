VERDICT: PASS
CONTENT-HASH: 0ba2a10bd5c39ac9

## Blocking

## Polish
- lesson.md:205 — "Haaran oikea jännite on pienempi, koska osa lähteen jännitteestä jää vastukselle $R_1$" now reads as a general rule, but it holds only for a circuit like the lesson's, with a resistor in series before the branches. Now that the numbers are gone, $R_1$ has no figure to point to. Fix: add "kuvan piirissä" or "kun ennen haarautumista on vastus".
- Previous polish items (the stray "." in exit-ticket.json:7, the siirto tolerance, the wire-resistance clause) are outside this diff and are not re-judged.

## Checked
- Hash at start and end with `--lang fi-easy`: 0ba2a10bd5c39ac9, the same as the packet.
- lesson.md:70: "Molemmat haarat kytkeytyvät samojen kahden pisteen välille, joten rinnakkaisten haarojen yli on sama jännite" gives the right reason (same two end points, so the same potential difference). The numbers 9,0 = 3,0 + 6,0 V still agree with fig. 5 and the sim state.
- lesson.md:94: the added sign rule "virtaa vastaan $\Delta V = +RI$" is correct and agrees with $\sum \Delta V = 0$ and with the worked example. The single-loop equation $U - R_1 I - R_2 I = 0$ is unchanged.
- lesson.md:205: removing the 0,30 / 0,20 / 0,10 A numbers removes no claim that other parts depend on. The remaining statements are correct: the branch current comes from the branch's own voltage, and the sum of the branch currents equals the source current (the current law). These values are still in the theory and the figures.
- Summary (Tiivistelmä): "Yhden lähteen silmukassa lähteen jännite jakautuu silmukan vastuksille" now states the condition the earlier wording left out (B-type risk removed). It agrees with the glossary entry for Kirchhoffin jännitelaki and with lesson.md:94.
- Internal consistency: the theory, the summary and the glossary give the same sign convention and the same law. No number in the diff conflicts with lesson-answers.py; the diff adds no new number.
