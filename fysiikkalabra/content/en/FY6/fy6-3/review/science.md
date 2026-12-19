VERDICT: FAIL
CONTENT-HASH: 89cef1ea23e7b8ad

## Blocking
- inquiry.json:471–482 (tarkistus-3, criterion 3 and model answer) — A (causality). The task asks why a *long* cord needs thicker conductors than a short one carrying the same appliance current. The model answer and criterion 3 give "so the conductor does not heat up dangerously" as a reason, and the criterion's "or" lets heating alone earn the point. Heating does not depend on length here: the power released per metre of conductor is $I^2\rho : A$, the same in a long cord and a short one, so the conductor's temperature is the same. What grows with length is the total resistance, and with it the voltage drop $IR$ in the cord, which takes voltage away from the appliance. — Fix: make the voltage drop (the voltage left for the appliance) the reason the long cord is thicker, and require it in criterion 3. If heating stays, say it only as a general reason why every conductor's resistance must be small, not as the effect of length. Make the same change in fi and fi-easy.

## Polish
- inquiry.json:63/69/323 — the meter shows $I = 0.182\,\text{A}$, so a student gets $1.50\,\text{V} : 0.182\,\text{A} = 8.2\,\Omega$, but the feedback and the model answer say $8.3\,\Omega$ (the unrounded model value is 8.26). Write "about $8.2\,\Omega$", or note that it comes from the unrounded current.
- inquiry.json:120 (sim howto) — "the wire is drawn to scale" is true of the length only. The drawn thickness is $3 + 12A$, linear in the area, not in $\sqrt{A}$. Say "its length is drawn to scale".

## Checked
- Recomputed every number in one script and compared them side by side: koe-1 10 Ω (0.1 mistake); lamp 8.26 Ω / 0.1817 A at 1.5 V and 12.0 Ω / 0.250 A at 3.0 V, current ratio 1.38; tangent 26.7 Ω and U : I 12 Ω for virhe; koe-3 and koe-4 values; worked example 4.8 m (2.5 Ω per m); siirto 0.408 Ω, its mistakes 0.204 and 4.08·10⁻⁴, and the 4.1 V drop; tarkistus-2 least-squares slope through the origin 22.0 Ω (single-point ratios 21.5–23.5); kertaus 40 C; exit ticket 150 Ω and a quarter; nichrome : copper = 65 (the text says "more than 60").
- The curves figure's pixels match the model: the resistor passes (0.30 A; 3.0 V), the lamp curve passes (0.150 A; 1.0 V) and (0.25 A; 3.0 V).
- Option figures in Prediction 1: double 0.10→0.20 A, less 0.11→0.17 A (steepening), more 0.06→0.17 A (flattening), same at 0.12 A. Exactly one is consistent with the correct option.
- sim.js implements the stated models. simState carries comp, U, I, L and A. The slider steps reach every value the experiments ask for, and each experiment locks every parameter except the one it varies. The graph range covers the largest current (4.8 A in wire mode).
- Ohm's law is stated with its constant-temperature condition. The filament lamp and the diode are named as exceptions. Resistance is U : I at the operating point, not the slope of the tangent, and theory, virhe and the summary agree on this.
- The resistivity table matches standard values. The microscopic mechanism, the direction of electron drift against the current, and "current is not used up" are correct.
- The exit ticket and the tarkistus-1 and tarkistus-2 feedback agree with the theory.
