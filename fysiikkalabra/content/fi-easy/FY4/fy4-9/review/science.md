VERDICT: PASS
CONTENT-HASH: ad0d50bf6f63c969

## Blocking

## Polish
- content/fi-easy/FY4/fy4-9/inquiry.json:177 — "Voima pienenee yhtä paljon kuin aika kasvaa" is not literally true: the relation is a ratio (time × 4, force ÷ 4). The preceding "nelinkertaiseksi" lets it be read correctly, so not blocking, but it was already reported in the previous review — "Voima pienenee samassa suhteessa kuin aika kasvaa", as in the fi version.
- content/fi-easy/FY4/fy4-9/lesson.md:12 — "Raskaan kappaleen nopeuden muuttaminen vaatii suuremman voiman kuin kevyen" holds only for the same change in the same time. The next subsection says a small force over a long time does the same, so no wrong picture stays — add "yhtä paljon samassa ajassa" (the fi version has the same gap).

## Checked
- Judged the current files, not only the packet: its hash (cbe87880ed65dfa4) was older. Since then one sentence of the sim's model text changed (kinetic energy "kuluu puskurin pysyvään muodonmuutokseen ja muuttuu sisäenergiaksi"): correct. The packet's sim.js differs only by interface strings.
- Own script: 6.0 m/s; 870 N, 0.57 N, ratio 1529, 145 N; 80 N (mistakes 4.0, 0.2, 800; stiff hand 400 N); 12 m/s (mistakes 24, 5.4, 12 000; mean 450 N); ±120 kg·m/s; −4.0 kg·m/s. All agree.
- model.js in node, eight cases: I = Δp, and the area under the recorded curve agrees within 0.0004 N·s.
- Preview page run live: 80.0/40.0/20.0 N, 0.0393/0.0785/0.157 s, −2.00 N·s; bounce −4.00 N·s, v = −2.00 m/s; masses 0.50 and 2.0 kg give −1.00 and −4.00 N·s.
- Experiments: one varied parameter, the others locked; simState gives every measured key.
- Every choice task has exactly one right option; the wrong options are wrong.
- Net-force impulse and the surface's force (larger by the weight) are kept apart in theory, misconception and model answer.
- Conditions are stated: constant force, signed area, neglected forces, mean against largest force.
- Figures: momentum arrows equal for 9.0 and half for −4.5; both stopping curves have area 2.00 N·s; mean 0.64 of the peak; Δp is twice p₀; the triangle reads 900 N, 12 ms.
- Exit ticket, summary and scope agree with the theory and FY4.
