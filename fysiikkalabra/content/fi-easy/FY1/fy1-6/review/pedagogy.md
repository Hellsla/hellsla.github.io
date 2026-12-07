VERDICT: PASS
CONTENT-HASH: 3086061e517b7a1a

## Blocking
(none)

## Polish
- inquiry.json exp-1 / exp-2 / pred-2 — in vacuum the sim only evaluates v = gt, and mass is not in it, so "massa ei vaikuta" is assumed, not found (the model answer and exp-2 feedback admit this honestly). The slot goal "kokeellisesti: eri massaisten kappaleiden putoaminen" gets its real evidence only from the Apollo story. Add one sentence to the Pohdinta or Teoria naming the Apollo 15 recording (or a real vacuum-tube experiment) as that evidence, and reword "koetulos, jonka tutkit itse" in lesson.md "Massa ei vaikuta putoamiseen" to "mallin tulos".
- inquiry.json pred-1 — the prompt already gives "noin 10 m/s 1,0 s:n kuluttua" and the correct option states the rule in words ("kasvaa joka sekunti saman verran"); the choice is easy to pick by phrase. Rephrase options as numbers only (10 / 20 / 30 / 90 m/s) and leave the reasons to the justification box.
- inquiry.json exp-3 — the best experiment (emergent drag result) is not marked as the key one while exp-1 and exp-2 repeat the formula; consider letting exp-1/exp-2 share one table so exp-3 gets the student's time.
- inquiry.json check-c2, option 4 feedback — "Siksi ... Siksi" repeats; write "Siksi nopeus kasvaa joka sekunti yhtä paljon ja kuvaaja on suora."
- lesson.md Esimerkki, Yksikkömuunnokset — the stage mixes "no conversion needed" with the m/s to km/h derivation; split the km/h part into the next stage or shorten.

## Checked
- Opening Apollo question is answered (reflect, check-3); prerequisite retrieval (s : t, Kuun vasara) fits; goals v = gt, slope g, mass in vacuum vs air covered, no forces or energy.
- Predictions can be argued before evidence; each wrong option's feedback repairs a specific misconception (constant speed, slowing, growing increments, heavier faster).
- Exp-3 (air) gives a result that emerges from the drag model (0,1 kg about 10,5 m/s vs 10 kg about 37,5 m/s) and can contradict the "massa ei vaikuta ilmassakaan" belief.
- Model values are labelled as model values throughout; model assumptions stated.
- Worked example: seven stages, km/h conversion derived by substitution, 2 s.f. reasoning; reasonableness check uses the graph.
- Etsi virhe (g taken as speed), planet-g transfer and km/h to s check have real mistake feedback and complete solutions.
- Exit ticket tests v = gt with a new g and proportionality.
- Figures: free-fall figure at 390 px legible, s-scale and arrows to scale; option figures in the checks need the graph to answer.
- 390 px sim capture: controls, graph and readout understandable.
- Finnish clear; units LaTeX. Hash matched packet.
