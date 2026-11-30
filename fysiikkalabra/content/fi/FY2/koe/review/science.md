VERDICT: PASS
CONTENT-HASH: 4f07fd1d0bebfc5e

## Blocking

## Polish
- [Minor] fy2-k3 c) The `calculation` criterion still names the fuel energies "$76\,200\,\text{MJ}$ ja $72\,000\,\text{MJ}$". The solution now substitutes into $m = eE_\text{hyöty}/\eta$ and never shows them. They are correct ($76\,235$ and $72\,000\,\text{MJ}$) and both routes are valid, but the criterion could say "(e.g.)" or the solution could name them in Järkevyys.
- [Minor] fy2-k4: the uniform $\pm 20\,\text{kWh}$ on December's $15\,\text{kWh}$ allows a negative value. This is harmless for e). Carried.
- Carried, unchanged: in fy2-k7 c) the `math` criterion says $400\,\text{Wh}$, which Sijoitus does not show. fy2-k2 a) has a number in its Kaava row.

## Checked
- Round 2. I read the diff 8047bcc131..bc0af0d3d2 (tasks.json, solutions.md) and judged the parts it touches against the full packet.
- The k5 a) blocker is fixed. Vastaus is now $1{,}8 \cdot 10^{2}\,\text{GWh}$, with two significant figures because of $20\,\text{MW}$, and the year is exact. Later parts use the computed $175{,}2\,\text{GWh}$. The rubric accepts both. The tolerance is now $0{,}03$, and $180$ is $2{,}7\,\%$ from $175{,}2$, inside it.
- k5 c) is now consistent with a). $0{,}70 \cdot 175{,}2 \cdot 10^{6}\,\text{kWh} / 15\,000\,\text{kWh} = 8176 \to 8{,}2 \cdot 10^{3}$. The route from $180\,\text{GWh}$ gives $126\,\text{GWh}$ and $8400$, which is $2{,}4\,\%$ from $8200$, inside $0{,}03$. A propagated rounding therefore loses nothing.
- Järkevyys: $14\,\text{MW}$ of heat, and about $11\,700 \approx 12\,000$ homes' electricity. Both correct.
- k3 c) now substitutes into the last symbolic form. $112 \cdot 64\,800 / 0{,}85 = 8538\,\text{g/MJ} \cdot \text{MJ} \to 8538\,\text{kg}$ and $74 \cdot 64\,800 / 0{,}90 = 5328\,\text{kg}$. The rounding reason (the factor $74$ has two figures) is right. The ratio $1{,}60 = 1{,}51 \cdot 1{,}06$, as Järkevyys says.
- k4 e): the differences are $20$ and $440\,\text{kWh}$, against at most $40\,\text{kWh}$ for a difference ($11\times$). The intervals $860\ldots900$ and $840\ldots880$ are right, and the conclusions and criteria match.
- I recomputed k3 a) and b) ($4484$ and $1686\,\text{kg}$, heating-value ratio $2{,}5$, efficiency effect $6\,\%$) and k4 b) and c) ($5325\,\text{kWh}$, $35{,}5\,\%$, $0{,}61\,\text{kW}$, $10{,}1\,\%$). All agree with answers.py.
- Points: k3 5+3+3+4, k4 3+3+3+3+3, k5 4+4+4+3. Each task is 15 p, and every part's criteria add up to its points. Everything stays in FY2 scope.
- The hash was the same at the start and at the end.
