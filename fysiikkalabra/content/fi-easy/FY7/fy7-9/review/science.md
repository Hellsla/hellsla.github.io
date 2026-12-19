VERDICT: FAIL
CONTENT-HASH: 8706ca2ad5d93f2d

## Blocking
- inquiry.json:90 (ennuste-huone, feedback of "Kivi ei säteile lainkaan") — A: "Kivi säteilee vain infrapunaa." states that the stone emits only infrared. This contradicts the continuous spectrum ("Säteilyssä on mukana kaikkia aallonpituuksia", lesson.md:171), the correct option of the same item ("pääosin infrapunaa"), the theory ("lähes vain infrapunaa", lesson.md:178) and the standard text ("kivi vain säteilee infrapunaa" = "it just radiates infrared"). A feedback meant to repair a misconception should not plant a new one. — Write "Kivi säteilee lähes pelkästään infrapunaa."

## Polish
- inquiry.json:20 (hook `question`): the hook text does not mention the thermal camera, but the question asks what it sees. — Optionally add half a sentence about the thermal camera to the hook.
- exit-ticket.json:4: "koska $c = f\lambda$ on kaikille sama" says that the equation is the same, but what is the same is the speed $c$. — Write "koska $c$ on kaikille sama ja $c = f\lambda$".

## Checked
- I recomputed every number in one script with my own formulas, and the fi-easy text agrees: 3,0 m; 12 cm; 4,3 and 7,5 · 10¹⁴ Hz; 9,7, 9,4, 3,6 and 1,0 µm; 502 nm; 5773 K; 2,47 vs 3,22 µm; 2,61 m; 1072 nm (mistakes 1193 and 1,072); 1106,85 °C (mistakes 1380 and 1653,15). The model peaks are 966, 644, 483 and 9659 nm.
- A script comparison shows that the correct options, answers, tolerances, mistakes, initial states, locked `alue` and measured `lmax` are identical to the standard version. Every item has exactly one correct option.
- The figure SVG is identical to the standard version, which I checked at the pixel level. The alt texts give the same numbers.
- Simplified wordings: "kelvinasteikon nollakohta on kaikkein kylmin mahdollinen lämpötila" is a fair simplification (C). "nopeus tai suunta muuttuu" is correct. "suurin osa sen säteilystä on silti infrapunaa" in the submarine-lava caption is correct.
- The sim.js change is drawing only. The 5800 K capture shows 500 nm and 43,9 %, which agrees with my values.
- The worked example solves symbolically first and gives three significant figures. The model answer (factor ≈ 19, 9,4 µm) and the exit ticket's 1/3 agree with the theory.
- The hash was the same at the start and at the end.
