# Science review: TSC 98.4 "For teachers" box

VERDICT: FAIL

## Blocking

1. **A2, fallback (B).** "A thermometer and a paper log sheet" is given with no limit, unlike A3, C1 and C3. It records temperature only: no light level, and no rule switches anything. The page uses it only for the beginner version ("No rule"). Suggested: "A thermometer and a paper log sheet: it shows the temperature only and does not test the rule".
2. **A2, You need (B).** "a fan or an LED" presents them as equal. The project page says an LED "cannot change the temperature" and tests only the logic of the program. With an LED, Run 2 cannot show whether the rule keeps the box in range. Suggested: "a fan (an LED tests only the program)".
3. **A3, fallback (B).** "it shows how the light changes with angle" holds only for the direction of the change. An LDR's resistance falls as light increases and is not proportional to it, so its readings cannot be compared with $\cos\theta$, which the project page asks for. Suggested: "it shows only whether the light gets stronger or weaker with angle, not how much, and not the electric power".

## Polish

- A2: say the sensors are separate from the board. The page keeps the board outside a hot box.
- A3: "a small load resistor (a few ohms)"; the page's $\cos\theta$ and $\cos^2\theta$ predictions need it. A 10-bit, 5 V Arduino input steps about 5 mV: 4 % of the page's 0.12 V example, 8 % in power.
- B1: the phone also needs to show 0.1 hPa or finer. Ready data cannot show how small a change the team's own sensor detects.
- C2: on paper, a random route normally stops at the 70-step limit, so missed cells are compared, not steps.
- C3: add that the hand-pushed cart does not test the effect of the load, the variable the project changes.
- C3: a timer and a scale are missing; run time is measured. A1: a measuring jug and a ruler are missing. C1: obstacles and a tape measure are missing.
- D1: the data set needs its faults marked.

## Checked

- All 12 rows against the project pages a1–d3: measured quantity, changed variable, equipment, beginner version.
- Sound as written: A1, B2, B3, C1, D1, D2, D3 fallbacks.
- B1: 1.2 · 9.81 · 10 = 118 Pa ≈ 1.2 hPa, so the 0.1 hPa requirement is right.
- C2: simulated random walk, empty 6 × 6 grid, 3000 runs: none finished in 70 steps (mean about 350).
- Not checked: makers' data sheets; no device was tested.

# Delta 2

VERDICT: PASS

## Blocking findings of the first review

1. **A2, fallback: resolved.** "temperature only, and no rule is tested" states both limits and agrees with the page's beginner version.
2. **A2, You need: resolved.** "a fan (an LED tests only the program)" agrees with the page: the fan is the real test.
3. **A3, fallback: resolved.** The light-dependent resistor is limited to stronger or weaker, "not how much, and not the electric power", so no $\cos\theta$ comparison is suggested.

## Blocking

None. The changed cells introduce no error and no contradiction with the project pages.

## Polish

- B1, fallback: "it cannot show…" is meant for the ready data, but can be read as covering the phone too. A phone used as the team's sensor can show what it detects. Suggested: "ready data …, which cannot show what the team's sensor detects".

## Checked

- The packet's table against the block `for-teachers` in jakso.json: same text.
- Changed cells of A1, A2, A3, B1, C1, C2, C3 and D1 against the equipment, limits and beginner versions of their project pages. The earlier polish points are all taken in.
- A3: a load of a few ohms is the page's condition for the current to follow $\cos\theta$.
- B1: 0.1 hPa against about 1.2 hPa for 10 m; same requirement as the page.
- C2: missed cells for the random route on paper; the page says the same.
- Not checked: the new screenshots, makers' data sheets; no device was tested.
