VERDICT: PASS
CONTENT-HASH: 8cbd2cf885e59b88

## Blocking

## Polish
- lesson.md:Esimerkki, Tulos — Minor (A, rounding). The text gives "noin $6{,}8\,\text{J}$ … kaksi merkitsevää numeroa" with no reason. $C = 150\,\mu\text{F}$ and $U = 300\,\text{V}$ have three figures, so $W = 6{,}75\,\text{J}$. Only $P$ is limited by $t = 1{,}0\,\text{ms}$. — Fix: "$W = 6{,}75\,\text{J}$ (kolme numeroa kuten $C$ ja $U$); $P \approx 6{,}8\,\text{kW}$, kaksi numeroa, koska aika $1{,}0\,\text{ms}$ on annettu kahdella".
- lesson.md:Esimerkki, Järkevyys — Minor (B). "Jos paristot antavat lataukseen noin $2\,\text{W}$, lataus kestää vähintään … $3{,}4\,\text{s}$". Under the lesson's own resistive-charging model (half is lost), batteries giving 2 W would need about 6,8 s. — Fix: "jos kondensaattoriin siirtyy noin $2\,\text{W}$" (or note the loss).
- inquiry.json:kertaus — Minor (consistency). The feedback writes the energy as "$E = Pt$", while the theory says "Energiaa merkitään $W$:llä, koska $E$ tarkoittaa tässä luvussa sähkökentän voimakkuutta". — Fix: use $W = Pt$.
- lessons/FY6/fy6-13/lesson-answers.py:81–83 — Minor. The keys `kertaus`, `kertaus-nomm` and `kertaus-mult` (150 kV/m from an older retrieval item) match no text, and line 68 (`air-1cm-kV`) is unused. — Fix: delete the stale keys so the file computes only the published numbers.
- lesson.md:Lataus ja purkautuminen — Minor (C/B). "Lataus päättyy, kun kondensaattorin jännite on yhtä suuri kuin lähteen jännite". The voltage only approaches $U_0$; the figure itself says "kohti". — Fix: "Lataus on käytännössä valmis, kun … on lähes yhtä suuri …".

## Checked
- Recomputed in one script: A = 200 cm², d = 2,0 mm, air gives C = 88,5 pF; Q = 44,3 and 88,5 nC; W = 11,1 and 44,3 µJ. So prediction 1 (×4) has exactly one correct option, and every distractor's feedback is right.
- Prediction 2 and koe 3 (glass, isolated): U = 0,179 kV, W = 7,9 µJ, Q unchanged. The table connected/isolated (U, Q, W) is right, with field work on the slab.
- koe 2: C ∝ 1/d (177, 88,5, 44,3, 22,1 pF); koe 5 breaks down at E > 3 MV/m, i.e. above 3,0 kV at 1,0 mm.
- Worked example: 6,75 J, Q = 0,045 C, 6750 W, 3,4 s. Virhe: 0,0338 J against 33 840 J; the distractors' 67 680 J and 2820 J are right. siirto: 190 µJ (380,7 and 42,3 mistakes). TV check 12,0 J; exit 1,2 mC; paper 160 V; pysähdy 2,0 mJ.
- The half-energy loss is stated with its condition (constant-voltage source, resistive circuit, "ei yleinen laki").
- The plate formula's conditions (small d, homogeneous field, dielectric fills the gap) are stated in the theory and the sim box. ε₀ is right. The table εr/E_max values are within the usual ranges and flagged approximate.
- sim.js: C, Q, U, E, W formulas match. The charge is held at disconnection. The adapter's initial order (lahde last) gives 88,5 nC in koe 3. Locks isolate U0, d or the dielectric, and simState gives every measured key (Q, W, C, E, U, lapilyonti).
- The sim names its breakdown values honestly as ideal-model values and states its limits.
- Charge, neutrality, conventional field direction and polarisation sign are consistent across the theory, figures, misconceptions and tarkistus 1–2.
- Charging and discharging stay qualitative (scope note respected); no capacitor connections.

## Scores
- Dimension 1 (physics accuracy): 5. Every model number recomputed agrees, and the conditions are stated; only the rounding in the worked example is off.
- Dimension 6, physics consistency: 4. There is a small symbol clash (E = Pt), and the reasonableness check ignores the lesson's own half-loss.
- Findings: Critical 0, Major 0, Minor 5.
