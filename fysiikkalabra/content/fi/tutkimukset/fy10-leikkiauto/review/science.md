VERDICT: PASS
CONTENT-HASH: 9de349888d1f37fa

## Blocking
None.

## Polish
- Käsittele tulokset intro: "määritä siitä mallin ennustama tunnusluku" is correct but vague. The next lines ("sovita pisteisiin suora", questions on the slope and its unit) make clear that the quantity is the slope ($2g$ when no energy is lost). This is fine for the I mode, which should not be told the axes. Not a physics issue.

## Checked (full, 2026-12-02)
- Hash 9de349888d1f37fa at the start and at the end.
- **Changed text.**
  - Hypoteesista malliksi Q2 now asks which graph makes the model easy to test and why those axes. It no longer gives away that the graph is a straight line through the origin. It agrees with the tuki box ($v^2$ against $h$, slope $2g$).
  - Käsittele tulokset intro: the line fit still follows from the linearised model. "Kirjoita sovituksen yhtälö" and questions 1–4 (unit, intercept, energy share) stay consistent.
  - Johtopäätökset: "mallia, jonka johdit" is followed by the slope compared with the lossless model. This matches the theory section.
  - Raportoi: "miten valitsemasi akselit testaavat mallia" is correct and matches the Tulos bullet.
- **Model.**
  - $mgh=\tfrac12 mv^2$, so $v=\sqrt{2gh}$ and $v^2=2gh$. The stated conditions are present: start from rest, mechanical energy conserved, rotational energy of the wheels neglected, zero level at the gate.
  - The rotational energy is correctly described as mechanical energy that does not show in the car's speed.
  - $E_k/E_p=k/2g$ is correct, and so is the slope unit m/s².
- **Recomputed in a scratch script.**
  - On a fixed incline the work done by friction is $\mu mgh\cot\theta$, proportional to $h$. So $k$ is constant for a given incline: 0,887, 0,945 and 0,965 of $2g$ at 10°, 20° and 30° with μ = 0,02.
  - A constant fraction of rotational energy also keeps $k$ constant.
  - A constant loss on the horizontal track gives $v^2=kh-c$, an intercept on the positive $h$ axis. This matches the "Vakiotermi" box and teacher.md.
  - Air drag bends the highest points down. This is correct.
- **Uncertainty.**
  - $\Delta(k/2g)/(k/2g)=\Delta k/k$ holds while $g$ is exact.
  - An error in $L$ is systematic and enters twice: $+2\Delta L/L$, added linearly (conservative).
  - Overlapping intervals are worded as in the guardrails: the results agree, which does not prove they are equal.
- **Photogate.** It gives the mean speed over $L$, and the gate is on the horizontal part, so the speed hardly changes while the strip passes. This is a fair simplification at this level (C).
- **Extension.** The text says the speed does not depend on mass when no energy is lost, and that losses differ from car to car. It never says that energy turns into heat ("lämmöksi"): it says "sisäenergiaksi". The guardrail phrases hold.
- **teacher.md.** The misconceptions match the page.
