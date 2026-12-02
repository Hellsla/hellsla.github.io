VERDICT: PASS
CONTENT-HASH: ca309097b118a6c4

## Blocking

## Polish
- lesson.md:132 — "paljon magneettinapoja" is given as the alternative to a gearbox, but the text never says why: more pole pairs give more voltage periods per revolution (f_jännite = napapareja · f_pyöriminen). The reader also has "Jännitteen taajuus on sama kuin pyörimistaajuus" (lesson.md:141) with no condition on it. Minor; C-level, but a half-sentence would remove the apparent clash. Fix: "…tai paljon magneettinapoja, jolloin jännite vaihtaa suuntaansa monta kertaa kierroksessa", and add "kaksinapaisessa generaattorissa" at :141 if wanted.
- exit-ticket.json:8 / lesson.md:132 — "ilman liukurenkaita ja harjoja": the rotating electromagnet's excitation current still needs slip rings, or a brushless exciter. The claim holds for the large load current, and the text says so ("suuri virta"). Minor; optionally add "(roottorin magnetointivirta on pieni)".

## Checked
- One script recomputed every number from the task data: pysähdy Φ = 2,0 mWb, T = 0,050 s, I = 1,4 A; worked example e₀ = 6,786 V, U = 4,798 V → 4,8 V (2 s.f. justified); koe-1/koe-2 model values 1,26/2,51/5,03 V and NBA·2π = 1,26 V·s; siirto 15,99 V plus all four mistake values (22,62; 959,66; 31,99; 2,546); kettle I₀ = 12,30 A plus 8,696 and 6,149; mains 325 V and 163 V; retrieval 0,20 Hz and 12 r/min. All agree.
- Derivation from e = vBl: v = πfb, two sides add, lb = A, θ (velocity–field) equals the sim's normal–field angle, so e = NBA·2πf·sinθ is consistent with Φ = BA cos θ and e = −N dΦ/dt.
- Sim: e comes from a central difference of Φ, not from the e₀ formula; e₀ is the max over 720 samples. ⊗/⊙ checked against v × B at θ = 90°, and it matches the derive figure. The rotation direction matches the velocity arrows. The ±20 V scale covers the 18,85 V maximum.
- Experiments: koe-1 locks N and B and varies f; koe-2 locks N and f and varies B. The slider steps reach 1/2/4 Hz and 0,10/0,20/0,30 T, and simState gives e0 and T.
- Figures: the Φ/e graph has the right phase (e max at T/4 where Φ = 0) and a correct sine shape. In the power graph the mean is at ½P₀ and the peaks are at T/4 and 3T/4. The poles and field direction are right in the generator figure and the sim.
- Predictions: exactly one option is correct in each, and each distractor's feedback names the real mechanism (rate of change, the same ΔΦ in half the time).
- Effective value is defined by average power. P = UI is limited to a resistive load, with the power factor mentioned. 230 V is stated as the effective value. The Fingrid band 49,9–50,1 Hz is correct.
- Scope: the generator, AC and effective values are FY7 central contents; there is no self-induction or reactance.
- Wind statistics carry a source; the 10–15 r/min rotor speed agrees with the hook's 5 s turn.

## Scores
- Dimension 1 (physics accuracy): 5 — the model, its derivation, the sim and every number are correct, and the conditions are stated (homogeneous field, uniform rotation, resistive load).
- Dimension 6 (internal consistency, physics): 4 — theory, summary, sim boxes, predictions and exit ticket agree. The pole-count remark is left unexplained beside "taajuus = pyörimistaajuus".
- Findings: both Polish items Minor (C, not A/B).
