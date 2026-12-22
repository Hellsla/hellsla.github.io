VERDICT: PASS
CONTENT-HASH: b6de4470a0b79bc6

## Blocking

## Polish
- inquiry.json, `simulaatio` `model` — the run now stops by itself at 12 m/s while the readout still shows a > 0; the box does not say so — add "Simulaatio pysähtyy, kun nopeus on 12 m/s."
- Figures `opt-glide-*` and `opt-normal-*` — the option diagrams draw the ground under the rectangle, while the lesson says a voimakuvio holds only the rectangle and the forces — leave the ground out at the figures' next change.

## Checked
- Simulation change: the speed is no longer held at 12 m/s while the clock runs with ΣF_x > 0; the run ends there, and Käynnistä then starts again from rest. This removes a contradiction with ΣF = ma. Driven in the browser with the current code: stops at v = 12,0 m/s, restarts from 0 with a = 4,33 m/s²; N = 146 N, F_x = 87 N, vertical sum 0.
- Model: N = G ∓ F sin α, a = F cos α/m; F sin α ≤ 148 N < 196 N, so the sled never leaves the ice; assumptions stated.
- All numbers recomputed from the task texts: worked example 2,96 m/s² and 71,8 N; exp-1 146, 50, 87 N and 5,0/2,5 m/s²; interpret 4,9 N; siirto 22,6 N; check-2 51,2 N; check-3 52 and 148 N; every common mistake too.
- Predictions, exp-2, Etsi virhe, hissi, check-1: exactly one correct option each, feedback right.
- Experiments vary only α; the measured keys exist in simState.
- Force diagrams rendered and checked: suunnat (balloon: N down, F_noste = G + N), esimerkki to scale, virhe and hissi-b, -c, -d with one error each, malli-tyonto; solution diagrams balance.
- Hash the same at the start and the end of the re-check of the current code.
