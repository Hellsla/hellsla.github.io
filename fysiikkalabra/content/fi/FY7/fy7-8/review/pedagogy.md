VERDICT: PASS
CONTENT-HASH: 7344e92dd886ac4c

## Blocking
(none)

## Polish
1. inquiry.json:103 (simulation, *Näkymä: muuntaja*) — no activity uses the transformer view, so the first two learning goals are only read, not investigated — add one short optional question, e.g. "Aseta $N_1 = 500$ ja $N_2 = 100$. Ennusta, mitä $I_1$:lle ja $I_2$:lle tapahtuu, kun $R$ puolitetaan, ja tarkista."
2. inquiry.json:104 (sim intro) — in the transformer view the text under the simulation still asks to choose transmission voltage, power and length — add "Näkymässä *muuntaja* säädät kierroksia ja kuormaa."
3. inquiry.json:88 (Ennuste 2) — the correct option alone has no "koska" reason, which cues the answer — "Se pienenee neljäsosaan, koska häviö riippuu virran neliöstä."
4. lesson.md:46 (grid figure) — the text steps down via $110\,\text{kV}$, but the figure goes from $400\,\text{kV}$ to $20\,\text{kV}$ — add a $110\,\text{kV}$ stage or label.
5. inquiry.json:246 (siirto, mistake 2.4) — "jännitehäviö volteissa jaettuna tuhannella" is roundabout — "Laskit $R I = 2400\,\text{V}$. Se on johdon jännitehäviö, ei teho: $P_\text{h} = R I^2$."

## Checked
- Path: opening question answered (induction, DC case, $R I^2$); slot goals met; one lesson of work.
- Predictions precede evidence; koe-1 (view, P, l locked) can refute each wrong option of Ennuste 2; theory resolves Ennuste 1.
- Feedback repairs the $U^2 : R$ and "transformer adds power" misconceptions; no early disclosure.
- Transformer view run at 390 and 1280 px: legible, unclipped, readout consistent ($N_1 = 500$, $N_2 = 100$, $50\,\Omega$).
- Line view, figures and staged example legible in captures; loss shown by labelled bars, not colour alone.
- Checks and exit ticket test the core ideas; Finnish reads correctly.
