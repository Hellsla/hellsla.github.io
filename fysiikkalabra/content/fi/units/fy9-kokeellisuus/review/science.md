VERDICT: PASS
CONTENT-HASH: 7ab2622e60aa4fde

Round 4 delta review of `git diff bc14b869a2..HEAD` in fi, en and fi-easy (unit.md, inquiry.json, sovella/tasks.json, sovella/solutions.md), checked against the task texts the packet quotes.

## Blocking
- None. The round 3 item is fixed. In s9 a, the series criterion is back to 1 p. A new 1 p criterion asks for "volttimittari muuttuvan vastuksen rinnalla, ei sarjaan, ja ampeerimittari pariston puolella volttimittarin liitoskohtaa". It matches the task text, the a model answer and the c principle ($U = E - (R_\text{s}+R_\text{A})I$). A voltmeter drawn in series or across the battery can no longer score 3/3. Part a still totals 3 p, and en and fi-easy have the same change.

## Polish
- None.

## Checked
- **s9 d model answer:** the voltmeter reading is now said to drop by $R_\text{A} I$, "sama, kun virta on sama". That is correct: the reading is $E - (R_\text{s}+R_\text{A})I$, against the terminal voltage $E - R_\text{s}I$. Because the error depends on the current, it changes the slope and not the intercept, which matches the c and d numbers. Recomputed: $E = 4{,}52\,\text{V}$, $U(0{,}50\,\text{A}) = 3{,}62\,\text{V}$ with the voltmeter across the battery, error $27{,}8\,\% \approx 28\,\%$.
- **Inquiry `virhe-ja-muutos`, ammeter distractor:** the feedback now states its condition (the voltmeter also measures across the ammeter). This is no longer a claim that is true only under an unstated condition (B). The distractor is still wrong for the right reason: the line still passes through the origin. The only correct option is still the voltmeter's zero offset. en and fi-easy are the same.
- **s10 c wording:** the percentage is now clearly that of the change in $\sin\alpha_1$. Recomputed: $\cos\alpha\,\Delta\alpha/\sin\alpha$ gives $2{,}40\,\%$ at $20^\circ$ and $0{,}318\,\%$ at $70^\circ$. The finite difference gives $2{,}39\,\%$ and $0{,}314\,\%$, which agree to the precision asked. The hints and the answer are unchanged and consistent.
- **Reliability table (worked example):** the columns are merged and the content is unchanged. The table still gives systematic heat loss (12 %, $2{,}2\,\text{kJ}$ of $18{,}0\,\text{kJ}$), thermometer resolution (random, about 1,1 %) and hand timing (random, about 0,07 %). The kinds and directions are unchanged and correct.
- **Drawings list:** this is a table turned into a list. The physics is word for word the same in all three languages: voltmeter in parallel, ammeter in series, field lines that do not cross, angles from the normal, absorption up and emission down. "Liikevoima" stays only as a named flaw.
- `practice.py check fy9-kokeellisuus`: exit 0.
- Unit hash (`units.py hash`): 7ab2622e60aa4fde at both the start and the end. `practice.py hash` gives the empty-input hash for a unit id, so I used `units.py hash` as in round 3. My round 3 checks of everything outside this diff still hold.
