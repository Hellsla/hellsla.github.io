VERDICT: PASS
CONTENT-HASH: 1c5432d0afe46711
Mode: audit (full)

## Blocking
(none)

## Polish
- [Minor] example-390-2, stages 4 and 6 — the page breaks the sentences "vesi jäähtyy [display] ja jää lämpenee [display]" and "Koska [three-row display] kaikki jää sulaa" into fragments; a one-word lead ("jäähtyy", "Koska") hangs above a block and the sentence is hard to follow on a phone — fix: write each as a colon sentence ("Vesi jäähtyy ja jää lämpenee:" then the chains, or put $Q_\text{v} > Q_\text{j}$ in a short inline form) so the shared layout has no mid-sentence block.
- [Minor] lesson.md Yleinen virhekäsitys — one paragraph of about 190 words holding three ideas (the missed latent heat, ice and water together, the very cold ice exception) — split into the three bullets used in fy3-9.
- [Minor] lesson.md Kaava — "Veden jäähtyessään sulamispisteeseen luovuttama lämpömäärä" is ungrammatical (possessive suffix without a subject) — "Veden jäähtyessä sulamispisteeseen luovuttama lämpömäärä"; plain unit brackets "(J/(kg·K))", "(K)", "(J/kg)" — put them in maths.
- [Minor] fig-3 energy-balance aria-label — "25.1 kJ", "2.1 kJ", "33.4 kJ" with decimal points in a Finnish text read aloud — use the decimal comma. The figure's ice is −10 °C while fig-2 and the graph use 0 °C ice and the example −8 °C; a one-clause note in the description ("toinen esimerkki kuin yllä") avoids confusion.
- [Minor] sim-390 — the "Sekoita" button shares a row with the first slider, whose label sits above-right while the other three sliders have label above and slider full width, so the first row looks misaligned — shared sim component: put the button on its own row. Also fig-4: the "26,6 °C" label touches the 40 gridline. Note: the packet's deterministic "answer positions" check is FAIL (not a visual matter).

## Checked
fig-1…fig-4-390 (hero, before-after, energy-balance, T(Tv) graph), sim-390, theory-1280-2, example-390-2. Figures are to the stated scale, units and ticks present, the dashed bracket "jäätä jää" and legend explain the colours (heat orange, temperature red, cold blue), the graph marks the 20 °C case with a point and the 26,6 °C limit; nothing clipped. Not opened: intro, lab, tarkista, exercises and their opened states (relied on the deterministic layout checks).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
