VERDICT: PASS
CONTENT-HASH: f2a9c4e680e2ecd6

## Blocking
(none)

## Polish
- assets/sims/fy8/fy8-9/sim.js:1069 — koe-2 and koe-3 lock $t$, but *Käynnistä* still runs the clock (unchanged from round 1). Disable the button when `t` is locked, or tell the student not to start the clock.
- inquiry.json sovitus.solution (Järkevyys) — the net half-count 188 is compared with raw counts that include background (unchanged). Compare with ≈ 193 instead; the result of about 70 s stays.
- lesson.md:250 — "suurempi kuin 1": at $t = 0$ the ratio is exactly 1, so write "vähintään 1" (unchanged).
- lessons/FY8/fy8-9/lesson-answers.py:926 — the comment says 0,17750; the value is 0,17754, as in the lesson (unchanged).

## Checked
- Delta: simulaatio.calc now says "jokainen vielä hajoamaton ydin hajoaa seuraavassa lyhyessä aikavälissä $\Delta t$ todennäköisyydellä $\lambda \Delta t$, oli se säilynyt kuinka kauan tahansa". This is right. With τ = −(T½/ln 2)·ln u, P(τ > t) = e^{−λt}, so P(t < τ ≤ t+Δt | τ > t) = 1 − e^{−λΔt} ≈ λΔt for small Δt, whatever t is (memoryless). This was my round-1 polish item, and it is fixed.
- It agrees with the model box (same λ for every nucleus at every moment, independent of age), with the glossary entry *hajoamisvakio*, and with the tarkistus-1 answer ½ (memorylessness).
- No numbers or symbols changed besides the added condition. The rest of the lesson is as I passed it in round 1 (hash 4f073a8bd2ebc8a4).
- Hash f2a9c4e680e2ecd6 at start and end.
