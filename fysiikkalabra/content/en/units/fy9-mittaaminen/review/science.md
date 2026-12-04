VERDICT: PASS
CONTENT-HASH: 63bbcdac556a018a

Full review, round 6 (work queue 44.3 a): en unit (unit.md, unit.json, inquiry.json, teacher.md) together with the Sovella task set s1–s10. Since my round-5 PASS (e9b7168c14a6f2c9, commit c183fe06e) only commit 1c35310f2e changed the en unit. It touched three files: inquiry.json, sovella/tasks.json and sovella/solutions.md, 10 insertions and 6 deletions. All of it is math layout: inline chains were re-cut into `aligned` display rows.

## Blocking
None.

## Polish
1. s10 c (solutions.md) and the reasonableness step of the inquiry task on the work done by a spring force: the first aligned row is a bare expression (`&15.0\,\text{m/s}`, `&\tfrac{1}{2}\cdot 75\ldots`), with the quantity named only in the preceding prose ("the speed", "the change in the energy of the spring"). This is the same as before the change and is physically correct. The house rule "every chain shows what it computes" would prefer $v(8\,\text{s}) =$ and $\Delta E_\text{p} =$ as the row openers. This is presentation only.
2. s8 c and s2 c (carried over from round 5): $3.6$ vs $3.7$, and about $\pm 20\,\text{kg/m}^3$.

## Checked (word diff c183fe06e..HEAD, every changed chain)
- Inquiry, the work done by a spring force, Reasonableness: $\tfrac{1}{2}\cdot 75\,\tfrac{\text{N}}{\text{m}}\big((0.120\,\text{m})^2-(0.040\,\text{m})^2\big)$ became $\tfrac{1}{2}\cdot 75\,\text{N/m}\cdot(0.120\,\text{m})^2 - \tfrac{1}{2}\cdot 75\,\text{N/m}\cdot(0.040\,\text{m})^2 = 0.48\,\text{J}$.
  - The factor is distributed correctly: $0.54 - 0.06 = 0.48\,\text{J}$.
  - The sign is unchanged (the minus now opens row 2).
  - The unit $\tfrac{\text{N}}{\text{m}}$ became $\text{N/m}$, the same unit.
  - The remaining text ($k = 75\,\text{N/m}$, $0.54\,\text{J}$ over $0$–$12\,\text{cm}$) is unchanged.
- Inquiry, writing an exam answer, model check: $s = \tfrac{1}{2}at^2 = \tfrac{1}{2}\cdot 2.0\,\text{m/s}^2\cdot(6.0\,\text{s})^2 = 36\,\text{m}$. Only the row breaks changed; this is still $36\,\text{m}$.
- s9 c:
  - Criterion (tasks.json): $T^2 \approx 4.04\,\text{s}^2/\text{m}\cdot 1.50\,\text{m} \approx 6.06\,\text{s}^2$, then "so $T \approx 2.5\,\text{s}$", which moved to its own paragraph. The numbers are unchanged.
  - Model answer (solutions.md): $T^2 = 4.04\,\text{s}^2/\text{m}\cdot 1.50\,\text{m} - 0.003\,\text{s}^2 \approx 6.06\,\text{s}^2$, which recomputes to $6.057$. The minus sign and $0.003\,\text{s}^2$ are kept. $T = \sqrt{6.06\,\text{s}^2} \approx 2.5\,\text{s}$ is unchanged.
- s10:
  - Criterion `detail`: $s = 15.0\,\text{m/s}\cdot 2.0\,\text{s} + \tfrac{1}{2}\cdot 15.0\,\text{m/s}\cdot 5.0\,\text{s} = 30.0\,\text{m} + 37.5\,\text{m} = 67.5\,\text{m}$. The numbers, the plus sign and the units are unchanged.
  - c, model answer: $15.0\,\text{m/s} - 2.99\,\text{m/s}^2\cdot 6\,\text{s} \approx -2.9\,\text{m/s}$, which recomputes to $-2.94$. The negative result and its sign are kept. The sentence goes on after the display with "that is the car would reverse", so the meaning is unchanged.
- No other text, figure, answers.py or figures.py changed in en since c183fe06e (`git diff --stat`). The numeric checks of s1–s10 from round 5 stand.
- `practice.py check`: OK in fi, en and fi-easy, 10 tasks, 140 points.
- `units.py hash fy9-mittaaminen --lang en` gave 63bbcdac556a018a, the hash in the packet.
