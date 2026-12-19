VERDICT: PASS
CONTENT-HASH: 59cff686a71c9d34

## Blocking
None.

## Polish
- lesson.md:204 — Tulos rounds 0,0095 V to 0,010 V. Under the stated rule (one significant figure, two if the first digit is 1), 0,0095 rounds to 0,01 V; 0,010 is a second step that keeps the reading's decimals. It is on the safe side, so not an error. — Add half a sentence: "0,0095 V ≈ 0,01 V, written 0,010 V to match the reading's three decimals".
- inquiry.json:260 (koe-3) — the varied parameter is `alue`, but the intro then moves the meter to the resistor while `kytkenta` stays unlocked. The table's rows then mix two connections. — Lock `kytkenta`, and make the resistor/OL step a separate question, or ask the student to record the connection.
- inquiry.json:125 (koe-1) — "Mitä mittarille tapahtuu?" for the ammeter across the lamp. On the 200 mA range the model gives 136,4 mA through the meter (fuse intact, lamp dark at 1,2 mW). The text says "sulake voi palaa", so a student may expect a blown fuse. — Optionally say the fuse holds here (across the resistor 272,7 mA blows it), or ask about the reading.

## Checked
- I recomputed every number in one script with my own formulas, and all agree with lesson-answers.py. The sim gives 97,8 mA, 0,10 A, 1,500 V, 3,000 V (OL on 2 V) and 4,50 V in series. With the ammeter across: the lamp 136,4 mA, the resistor 272,7 mA (fuse), the battery 4,5 A (fuse). Example: 0,0275 and 0,0095 V. siirto 152 %, mistakes 2 and 17. tarkistus-2 6,23 mV, mistakes 4,23 and 24,23. virhe 0,050 V. Exit ticket 0,035 V.
- sim.js: solve() is correct for every position, including the fuse opening the circuit. The red lead is on the + side in every position, and the current arrows run from + to −. The model box states its limits. simState has ImA, UV and lamppu.
- koe-1 and koe-2 lock alue and N and vary only kytkenta. Their values match the ennuste feedback and the johtopaatos model answer.
- Every choice item has exactly one correct option, and each distractor's feedback is right.
- The figures' topology and current directions are correct. error-bands is to scale.
- The text keeps the manufacturer's virheraja apart from the total uncertainty. Scope fits FY6.
