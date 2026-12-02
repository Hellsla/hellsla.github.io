VERDICT: PASS
CONTENT-HASH: a3dea478ae5c304c

Quality audit (full, round 1), lesson and exercise set. Hash at start and end: lesson `a3dea478ae5c304c`, exercises `7a46917d3f0bf707` (unchanged).

## Blocking

## Polish
- exercises/solutions.md:470 (L2-09) — Minor, A (rounding reason): "kolme merkitsevää numeroa kuten vakiossa $c$ ja kuvaajan luetussa arvossa". The value read off the figure, $f = 5{,}8 \cdot 10^{14}\,\text{Hz}$, has two significant figures. tarkistus-2 reads the same `fy8-6/ryhma` figure and keeps two. Recomputed $c/f = 516{,}9\,\text{nm}$. Fix: answer "noin $520\,\text{nm}$, kaksi merkitsevää numeroa kuten luettu taajuus". The stored 517 with 3 % tolerance already accepts 520.
- exit-ticket.json:4; exercises/solutions.md:119 (L2-01) — Minor, B: "mitattu kynnysjännite on yleensä hieman tätä pienempi" is said of a violet laser diode and of blue LEDs in general. It holds for this chapter's data (model differences −0,06 to −0,12 V). For GaN blue and violet devices, though, the extrapolated threshold often lands at or above $hc/(e\lambda)$. The theory section avoids this claim ("ei yleispätevä"). Fix: "tämän luvun aineistoissa mitattu kynnysjännite on hieman tätä pienempi".
- inquiry.json:19 (hook), same scene in the hero alt text — Minor, B: "LED kytketään rinnan … vaikka niiden jännite on joka hetki sama". This holds only for an ideal source and no series resistors. The chapter's own measurement section requires a protective resistor, and with one the LED voltages differ. Fix: say each LED has its own series resistor and that "jännite on sama" is about the supply voltage, or add "(suojavastukset jätetty pois kuvasta)".
- exercises/solutions.md:72 (L1-04) — Minor: "punaisen valon fotonin energia, noin $1{,}8\,\text{eV}$" does not match L1-02 and the lesson, which give about $2{,}0\,\text{eV}$ for red (630 nm gives 1,97 eV). $1{,}8\,\text{eV}$ is the energy at the red edge, about 700 nm. Fix: "näkyvän valon punaisen reunan fotonin energia, noin $1{,}8\,\text{eV}$".

## Checked
- I recomputed all 20 numeric exercise answers in one script with my own formulas, including least-squares fits for L2-05, L3-01 and L3-04. All are within 0,3 % of the stored values.
- L2-08: a fit of the data gives $k = 3{,}98 \cdot 10^{-15}$, $b = -0{,}074\,\text{V}$ and $\Delta k$ (least squares) $= 0{,}21 \cdot 10^{-15}\,\text{V}\,\text{s}$. The data matches the task text. Exactly one option is correct, and each distractor's feedback is right.
- Simulation: sim.js uses $I = (s/R)\ln(1+e^{(U-U_k)/s})$, as sim-spec and the calc box say. The koe-1 currents (17,8 / 13,9 / 11,1 / 0,11 mA), the koe-2 table, $U_k = 1{,}879\,\text{V}$ and the hint slope of 55,5 mA/V all match. The setups lock U and λ correctly.
- aineisto: $k = 4{,}054 \cdot 10^{-15}\,\text{V}\,\text{s}$, $b = -0{,}050\,\text{V}$, $h = 6{,}49 \cdot 10^{-34}\,\text{J}\,\text{s}$ ($-2{,}0\,\%$). The two mistake values are correct.
- Worked example 6,515 → 6,52 (−1,7 %). Checked siirto 954 nm, tarkistus-2 6,7·10⁻³⁴ J s, the exit ticket's 3,06 V, and the pysähdy items (1,4; 2,5 V; 6,7·10⁻³⁴).
- Figures to scale: the `iu` intercepts are at 1,88 / 2,30 / 2,52 V with slope 1/18 Ω. The `sovitus` points and slope triangle give 4,05·10⁻¹⁵ V s. `ryhma` has its line through (4,6; 1,80) and (7,0; 2,80), intercept −0,12 V. The `spektrit` widths are 20 nm and about 1,8 nm (the figure says it is not to scale).
- Guardrails: excess energy "muuttuu sisäenergiaksi"; the colour is set by $E_\text{g}$, not by U. Using an energy argument for the onset of conduction is a simplification that suits the level (C).
- Scope: band gap and threshold voltage fall within "fotoni kvanttina" and "kvanttirakenteet". There is no Schrödinger equation or de Broglie.

## Scores
- Dimension 1 (physics correctness): 5. Every number recomputes, the models are stated with their limits, and the simulation implements the model the text describes.
- Dimension 6, physics consistency: 4. Two generalisations ("yleensä pienempi") and one 1,8 eV vs 2,0 eV mismatch; everything else agrees across theory, inquiry, exercises and the exit ticket.
- Severities: there are no Critical or Major findings; the four findings above are Minor.
