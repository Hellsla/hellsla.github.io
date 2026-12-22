# Science review, round 2: TSC Lesson 10 · Apollo 13 (transatlantic-lesson-10)

VERDICT: PASS

Reviewer: science (Opus), 2026-12-10. Sources: packet.md (current page text) and round1/science.md. Opened: 3 figures (`l10-failure-chain.svg`, `l10-energy-budget.svg`, `l10-adapter.svg`) and all 31 screenshots (19 × `after-390-NN.png`, 12 × `after-1280-NN.png`).

## Round-1 findings

1. **sol-ex5** (mechanism): fixed. The text now reads "the switches, made for the lower voltage, started to open at $65\,\text{V}$ and were probably welded shut, so the heater could not be cut off". This matches NASA Mission Details.
2. **weight-3**: fixed. The page now gives $0.100\,\text{kg}\cdot9.81\,\text{m/s}^2=0.981\,\text{N}$, with three significant figures. The prose "about $1\,\text{N}$" stays.
3. **sol-budget**: fixed. The event card now says "the fault comes at the start of the trip", and so does the Go further card. The check is now $E_\text{used}=0.480\,\text{kW}\cdot45\,\text{h}=21.6\,\text{kWh}=0.90\cdot24\,\text{kWh}$, which belongs to the event. The 60 h plan check no longer appears here.
4. **Sources**: this was a note only. The page still uses the Mission Details values throughout, so nothing has to change.

## Major

None.

## Minor

1. **sol-budget / further** (consistency of order, not physics): the event card is now posed in "Go further", but on the page that card comes after the "Show a model budget and the answer to the event card" box. A student meets the answer before the question. Both texts agree: $36-12=24\,\text{kWh}$, at the start of the trip. Suggestion: move the event card's answer into its own box under the Go further item, or say in the box title that the event card is in Go further.
2. **budget-table at 390 px** (for the visual reviewer): the header labels render as raw "Full power in $\text{W}$", "Minimum in $\text{W}$" and "Chosen power in $\text{W}$" (tiles 390-09 to 390-11). The unit is readable but the LaTeX is literal. At 1280 px they render correctly.
3. **Figure 2 placement** (for the visual and pedagogy reviewers): in the source, Figure 2 follows the "An energy budget" paragraph, but on the page it shows after the model-solution box, at both widths. Its numbers are still correct.

## Checked

- I recomputed every number in one script, and all of them agree.
  - Distance: $200\,000\cdot1.609=321\,800\,\text{km}$, given as $3.2\cdot10^5\,\text{km}$.
  - Budget: $36\,000/60=600\,\text{W}$, then $540\,\text{W}$ with the reserve. The minimums sum to $480\,\text{W}$ and the full powers to $1400\,\text{W}$. The model plan ($130\,\text{W}$ heater, $80\,\text{W}$ food heater) sums to $540\,\text{W}$ and uses $32.4\,\text{kWh}$, so the reserve is $3.6\,\text{kWh}=10\,\%$.
  - Event: $24/60=400\,\text{W}$, so the budget is $360\,\text{W}<480\,\text{W}$. The longest trip is $0.9\cdot24/0.48=45\,\text{h}$.
  - Exercises: Ex1 gives $5.4\,\text{kWh}$, and both 15 % checks hold. Ex3 gives $720\,\text{W}$ and $240\,\text{W}$ spare. Ex4 gives $4.29$, rounded to $4.3\,\text{A}$. Ex5: $(65/28)^2=5.39$ and $646.7\,\text{W}$, given as $6.5\cdot10^2\,\text{W}$.
  - Weight and fan: $0.981\,\text{N}$ and $1.5\,\text{kWh}$.
- Time budget: input $7+6+6+6=25$, work $15+20=35$, wrap-up $8+4+3=15$ (75 min in all). The challenge steps add up to $5+10+3+2=20$.
- Ex5 hint: $P=U^2/R$ is stated with its condition (fixed resistance) and derived from $P=UI$ and Ohm's law. The heater is labelled as an example. The solution works with the ratio first.
- Wrap-up and exit ticket: the answers are correct and agree with the theory (CO₂ removal, $E=Pt$, the reserve).
- Figure 2 is to scale at 0.4 px/W: the 1400 W bar is 560 px, the 480 W bar 192 px, the 540 W line at x = 256 and the 600 W line at x = 280. Figure 1 matches the facts table. Figure 3 claims no scale, and its labels a and d match the text.
- Safety framing is intact: the page says the model is for shape only and that nobody breathes through it. The example data is labelled as made-up.
