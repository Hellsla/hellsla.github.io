VERDICT: PASS
CONTENT-HASH: 929dbb3d4531f855

## Blocking

## Polish
- lesson.md "Stars make the heavier elements" (figure `alkuaineet`, last summary bullet) — "the heavier ones form in neutron capture in supernovae and in neutron star collisions" leaves out slow neutron capture in giant stars, which makes about half of the nuclei heavier than iron — e.g. "mainly in neutron capture, for example in supernovae and neutron star collisions".
- inquiry.json virhe, third option feedback — $365 \cdot 24 \cdot 3600\,\text{s} = 3.154 \cdot 10^{7}\,\text{s}$, not $3.156 \cdot 10^{7}$ (that value is 365.25 d) — write $365.25 \cdot 24 \cdot 3600$ or "≈ 3.15·10⁷ s".

## Checked
- One script recomputed every number against lesson-answers.py: all eight galaxies (v, z, λ), LSQ fit 69.8 km/s/Mpc, 1/H0 = 1.397·10¹⁰ a, Mpc = 3.26·10⁶ ly, hook 669.4/495.8 nm, worked example z = 0.035045, v = 10 506 km/s, H0 = 70.04; siirto 86.0 Mpc and the 84.3 / 86 000 / 6020 mistakes; tarkistus-2 72 (13.6·10⁹ a); virhe 1.4·10¹³ a; all of them agree.
- CMB: Wien 966 nm and 1.28 eV at 3000 K, stretch 1101, now 1.17·10⁻³ eV, peak 1.06 mm; BBN n:p = 1:7 gives Y = 25 %; Planck 2018 gives 4.9/26.2/68.9 %.
- Figures to scale checked from the coordinates: spektri (lines within 0.1 nm, z = 0.050), laajeneminen (×1.5, shifts 1:2:3), hubble (the 8 points are the model values, slope 70, 200 Mpc gives 14 000), alkuaineet (peak 8.8 MeV at A ≈ 56), koostumus (bar widths 4.9/26.3/68.8 %), hubble-t (line through 250 Mpc and 18 000 km/s; LSQ of its points 72.4).
- Conditions stated: v = cz only for z < 0.1, 1/H0 assumes a constant expansion rate, peculiar motions, gravity-bound galaxies, the "Doppler" comparison limited to the size of the shift.
- Sim: the model matches lesson-answers (same GAL table), λ = λ0(1+z), the 8× exaggeration is said, simState has d, dlam, z, v; the readout at 1280 px is right for galaxy 1; the alternating signs of the peculiar motions match the koe-1 solution (odd galaxies above the line).
- koe-1: varies the galaxy only, H0 is the fit slider; tolerance 65–75 excludes the start value 50.
- Predictions 1–2, kertaus, virhe, tarkistus-1: exactly one correct option each; the distractor feedback is physically right.
- Exit ticket and tarkistus-3 model answer agree with the theory (BBN window 3–20 min, Ni-62, rapid neutron capture).
