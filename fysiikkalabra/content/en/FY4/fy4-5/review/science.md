VERDICT: PASS
CONTENT-HASH: 20674d9862819ae4

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js, `p.draw` — the run now stops at 12 m/s, but pressing *Start* again then does nothing (v stays 12, `running` falls back to false in the same frame) until *Reset* or a changed setting. Let *Start* restart from rest there, and say in `model` that the run ends at $12\,\text{m/s}$.
- inquiry.json pred-1 — the option figures show no friction, but the prompt does not say it is ignored (pred-2 does). The answer does not depend on it.

## Checked
- sim.js diff: at the 12 m/s cap the run now ends, so the picture no longer shows constant velocity beside $a \ne 0$. Confirmed in the browser: v = 12, running false. Forces, controls and adapter are unchanged.
- Sim model: N = G ∓ F sin α, a = F cos α/m; F sin α ≤ 148 N < 196 N, so the sled never lifts. Browser at 30°: N 146.2 N, a 4.33 m/s².
- One script, own formulas beside lesson-answers.py: 2.96 m/s², 71.8 N; 50 N; 5.0 and 2.5 m/s²; 4.89 N; 22.62 N; 51.22 N (mistakes 39.24, 61.05, 102.4); 52 N and 148 N. All agree.
- Each choice has exactly one correct option; the distractors' feedback is right.
- exp-1 and exp-2 vary only α, and simState gives N, Fx and a.
- Rendered option figures, "virhe", the four elevator figures, theory figures and solution diagrams: directions, lengths and names right; each wrong one shows the error its feedback names.
- Theory, summary, criteria and exit ticket agree; components are never double-counted.
- Not opened: the check-3 model figure (unchanged); its text and equations were checked.
