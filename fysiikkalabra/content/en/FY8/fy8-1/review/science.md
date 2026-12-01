VERDICT: PASS
CONTENT-HASH: 8c1f55adf5e15dd6

## Blocking

## Polish
- inquiry.json:472 (simulaatio `howto`) — "the right one is the work function $W$ of the electron": the work function belongs to the metal — "the work function $W$ of the metal".
- inquiry.json:738 (siirto reasonableness) — "detects the visible light up to the beginning of the red end" sits oddly beside "red light starts at about $620\,\text{nm}$" with $\lambda_0 = 653\,\text{nm}$ — say "it also detects the shorter-wavelength part of red light, up to about $653\,\text{nm}$; deep red, such as $700\,\text{nm}$, it does not".

## Checked
- I recomputed every number in one script with my own formulas: hc = 1240 eV·nm; 500 nm gives 3.97e-19 J and 2.48 eV; the wave-model time is 6.9e3 s ≈ 1.9 h; the worked example gives 4.905, 3.653 and 1.252e-19 J and 0.782 eV; the jump from 3.0 to 6.0 eV takes E_k,max up 5.3 times. All agree with lesson-answers.py.
- λ0 and f0: Na 543.9 nm and 5.51e14 Hz, Zn 287.7 nm and 1.04e15 Hz. The 365 nm lamp gives 3.40 eV < 4.31 eV and 254 nm gives 4.88 eV. At 540 nm E_k,max = 0.016 eV; at 545 nm nothing is released.
- Inquiry numerics: koe-3 is 544 nm and its mistake 5.51e14 Hz. siirto is 652.6 nm, with mistakes 4.59e14 Hz and 1.05e-16. tarkistus-2 is 2.756 eV, with mistake 4.41e-19 J. Retrieval: 1.18e15 and 4.61e14 Hz. Error-spotting: 3.97e-28 J vs 3.97e-19 J. Exit ticket: 6.6e-19 J and 4.1 eV; 2.10 and 2.64 eV.
- Conclusion model answer: 400 nm gives 3.10 and 0.82 eV, 500 nm gives 2.48 and 0.20 eV, so E_k,max grows exactly as much as hf. The sim's n = 0.4·I gives 8 and 16 per second at 20 % and 40 %.
- Figure "kuvaaja" is to scale. Threshold pixels are 207.6 for Na and 307.0 for Zn; the line ends at 4.34 and 2.31 eV at 16e14 Hz (y 93.6 and 209). The two lines are parallel with slope h.
- Figure "energia" is to scale as measured from the capture: W ≈ 74 px; red ≈ 1.9 eV, violet ≈ 3.1 eV.
- Model statements and their conditions:
  - one photon to one electron "in ordinary light", so the multiphoton caveat is implied;
  - E_k,max is a maximum because of energy losses on the way to the surface;
  - intensity means photon rate "for light of one colour";
  - the sim's model box states the quantum-yield, per-photon and equal-photon-rate limits.
- Every prediction has exactly one correct option, and each distractor's feedback names the right mechanism. tarkistus-1 has one correct option.
- Experiments:
  - koe-1 and koe-2 lock λ and the metal and vary I; koe-3 locks I and the metal and varies λ.
  - simState carries E, Ek and n at those values.
  - The 5 nm slider step reaches 540 and 545 nm.
- sim.js implements E = hc/λ, emission when E ≥ W, E_k,max = E − W and n = 0.4·I. The speed setting affects only the animation, and the 0–7 eV energy panel holds 200 nm (6.2 eV).
- Scope: E = hf and eV conversion by substitution are inside FY8; nothing from later chapters is taught. The UV-C safety note is present.
