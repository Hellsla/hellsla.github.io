VERDICT: PASS

Round 2. Scope: commit f69960fc ("Lesson 5 round-1 review fixes") to `jaksot/transatlantic/lessons/lesson-05.json`, checked against each round-1 finding, plus every line the commit touches. I recomputed each new number myself.

## Major

None.

## Minor

- **sol-ex3** (left over from round 1, partly fixed): the new reason says (b) has two significant figures "because the slope $10\,\text{mV}$ has two". But (a) uses the same slope and is still given as $28.2\,{}^\circ\text{C}$, which is three figures. The text should be consistent in one of two ways:
  - treat the slope as the sensor's exact nominal value, so (b) may be $0.489\,\text{K}$; or
  - give (a) as $28\,{}^\circ\text{C}$.

  The size of the difference is negligible, so this is not blocking.

## Round-1 findings

- **sol-ex3 significant figures**: fixed. The rounding reason now names the reading, the reference and the slope. See the Minor note above.
- **challenge-criteria (A)**: fixed. The limit is now $2\,\text{K}$ between two readings. That is about 4 converter steps of $0.489\,\text{K}$, so ordinary noise or the first fingertip warming no longer fails a working build.
- **troubleshoot vs sol-ex6**: fixed.
  - The "stuck at $0$ or $1023$" row now says that in build B a fixed resistor with no wire to GND gives $1023$. This is correct: with the light sensor on top, A0 is pulled to $5\,\text{V}$ through the sensor, and it matches sol-ex6.
  - "Jumps about" now points to a loose wire at A0. This is correct for a floating input.
  - The two rows no longer send the student to the same wire for two different symptoms.
- **number-2 / number-f** ($1023$ vs $1024$): this was C level. It is unchanged and needs no change.

## New text checked

- **b-code-2**: $400\cdot5/1023=1.955\to1.96\,\text{V}$, which is correct. $2.5\,\text{V}\cdot1023/5=511.5\to512$, which is correct. Ex4 does use a threshold of $2.5\,\text{V}$, and the exit check gives $2.5\,\text{V}$, so the text is consistent.
- **Glossary**:
  - "reading" ($0$ to $1023$, and $512$ at about $2.5\,\text{V}$) agrees with the convention used in number-2 and ex3.
  - "stuck" ($1023$ in light and in the dark) agrees with ex6.
- **Activity timings**: the work phases add up to $4+22+19+5=50\,\text{min}$, the same total as before. The journal now takes $7\,\text{min}$ and the exit check $3\,\text{min}$. Neither change involves physics.
- **Safety**: the series resistor is still required for the LED, and the warning about a swapped supply and ground is kept (the troubleshooting row now names the build A sensor). Removing the hand-washing line removes no physics.
- **Build C table header**: changing "threshold" to "limit" changes no values. The counts are still 3 switches at 400 and 1 at 300.
- The `sol-ex6` paragraph split changes no content.

Everything listed under "Checked" in round 1 (divider, code A and code B, answers to ex1–ex6, exit check, hysteresis) was not affected by the commit. Those results still hold.
