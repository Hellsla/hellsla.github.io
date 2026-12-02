VERDICT: PASS
CONTENT-HASH: d7acdebb55f4ac42

## Blocking

## Polish
- assets/sims/fy8/fy8-1/sim.js:977 — at intensity $0\,\%$ the readout still shows "Suurin liike-energia $E_\text{k,max} = 0{,}78\,\text{eV}$" (and the panel draws it) although no light falls on the plate and $n = 0$; it could suggest that electrons have energy without light — show the $E_\text{k,max}$ line only when $I > 0$, or add "(kun valoa tulee)".
- lesson.md:294 — "vain, jos fotonin energia on suurempi kuin sinkin irrotustyö" here, but ":223" and the summary say $hf \geq W$ — write "vähintään yhtä suuri" so all three say the same.
- lesson.md:223 — $E_\text{k,max}$ is explained only by energy lost on the way out from deeper in the metal; that is a fair simplification (C) at this level. Optional: add "tai elektroni on alun perin sidottu lujemmin".
- inquiry.json virhe, fourth option feedback — "noin $3 \cdot 10^{-19}$–$5 \cdot 10^{-19}\,\text{J}$": visible light is $2{,}8$–$5{,}0 \cdot 10^{-19}\,\text{J}$ ($1{,}77$–$3{,}10\,\text{eV}$). With "noin" this is acceptable, but "$3$" could be written as "$2{,}8$".

## Checked
- I recomputed every number in one script with my own formulas: pysähdy 1 ($6{,}9 \cdot 10^3\,\text{s} \approx 1{,}9\,\text{h}$), pysähdy 3 ($0{,}7 \to 3{,}7\,\text{eV}$), eV conversions, $hc = 1240\,\text{eV}\,\text{nm}$, $\lambda_0$ for Na ($543{,}9\,\text{nm}$) and Zn ($287{,}7\,\text{nm}$), and the worked example ($0{,}782\,\text{eV}$). All agree with the text and with lesson-answers.py.
- inquiry numbers: retrieval frequencies, the $1{,}91\,\text{eV}$ and $0{,}78\,\text{eV}$ values in ennuste-1 and ennuste-2, the $8 \to 16$ electrons per second, koe-3 at 540 nm ($E_\text{k,max} = 0{,}016\,\text{eV}$) and 545 nm (none), answer $544\,\text{nm}$ and its $f_0$ mistake value, and the conclusion values ($2{,}48 \to 3{,}10\,\text{eV}$, $0{,}20 \to 0{,}82\,\text{eV}$). All correct.
- Transfer task $652{,}6 \to 653\,\text{nm}$ and both mistake values; tarkistus-1 ($4{,}88$ and $1{,}91\,\text{eV}$); tarkistus-2 ($2{,}756 \to 2{,}76\,\text{eV}$); exit ticket ($6{,}6 \cdot 10^{-19}\,\text{J}$ or $4{,}1\,\text{eV}$, and $2{,}10$ and $2{,}64\,\text{eV}$). All correct. Every solution is symbolic first and gives its sig-fig reason.
- Graph "kuvaaja" (labelled to scale): I recomputed the pixel positions. Na $f_0$ at x = 207.6, Zn at x = 307.0, the end points at $f = 16 \cdot 10^{14}\,\text{Hz}$ and the slope triangle all match $h/e$.
- Figure "energia" (labelled to scale): measured from the picture, the arrows are $1{,}90$, $2{,}28$ and $3{,}06\,\text{eV}$ and the bracket is $0{,}79\,\text{eV}$. To scale. Figure "ilmio" is correct for zinc (labelled not to scale).
- Sim code: $E = hc/\lambda$, emission when $E \geq W$, $E_\text{k,max} = E - W$, $n = 0{,}4\,I$. simState carries E, Ek and n. The slider's $5\,\text{nm}$ steps reach 540 and 545 nm. The 1280 px readout matches 405 nm on Na.
- Experiments: koe-1 and koe-2 lock λ and the metal and vary I; koe-3 locks I and the metal and varies λ. Each isolates its parameter. The equal photon rate across λ is stated in koe-3 and in the model box.
- Each choice item has exactly one correct option, and every distractor's feedback names the right reason.
- Model limits are stated: low quantum efficiency, spread of energies, typical work functions, model values. "Tavallisessa valossa" correctly limits the claim that one photon gives energy to one electron.
- Scope: $E = hf$, eV by substitution, photoelectric effect; no de Broglie. Inside FY8.
