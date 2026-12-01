VERDICT: PASS
CONTENT-HASH: 43c4f222b894a3db

## Blocking
(none)

## Polish
- lesson.md "Stars make the heavier elements", figure `alkuaineet` and Summary — elements heavier than iron are attributed only to supernovae and neutron-star collisions; about half of them (e.g. Ba, Pb) come from slow neutron capture in late-stage (AGB) stars. Gold (tarkistus-3) is right as written. Fix: add "and slow neutron capture in ageing giant stars" once in the text (C/B borderline, not blocking).
- inquiry.json virhe, third option feedback — "365 · 24 · 3600 s ≈ 3.156 · 10^7 s": the product is 3.154 · 10^7 s; 3.156 · 10^7 s is the 365.25-day year. Fix: write 365.25 · 24 · 3600 s.
- lesson-answers.py:944 — the comment says 69,7 km/s/Mpc; the computed value (and sim-spec, koe-1 solution) is 69,8. Fix the comment.
- exit-ticket.json item 1 — explains only why fusion stopped; a short "before minute 3 it was so hot that photons broke deuterium apart" would give the start its cause too.

## Checked
- Hash 43c4f222b894a3db (`--lang en`) at the start and the end, same as the packet.
- One script recomputed: hook lines (669.4, 495.8 nm), the eight model galaxies' v, z, λ(Hα), the least-squares H0 69.8, koe-1 hints and mistake 1/70, worked example (z 0.035045, v 10 506 km/s, H0 70.0), Hubble time 4.41e17 s = 1.40e10 a, virhe (4.4e20 s, 1.4e13 a), siirto 86.0 Mpc and its mistakes 84.3 / 86 000 / 6020, tarkistus-2 72 and 13.6 Ga, CMB peak 966 nm ≈ 1.3 eV → 1.2e-3 eV, 1.06 mm, stretch 1100, Y = 25 %. All agree.
- Figures to scale: spektri line positions (all eight within 0.2 px), hubble points equal the sim's model values, binding-energy curve (He-4 7.07, peak 8.8 MeV at A≈56), composition bar 4.9/26.3/68.8 %, laajeneminen spacing ×1.5 with shifts v, 2v, 3v; hubble-t's line passes (250, 18 000) and its points' LSQ slope is 72.4.
- Models and conditions: v = cz stated for z < 0.1; 1/H0 stated as constant-rate estimate; Doppler analogy limited to the size of the shift; peculiar motion explained; Mpc = 3.26 Mly.
- Causality: recombination (too few ≥13.6 eV photons, then free-electron scattering stops), BBN end (too cold and thin), fusion limit at the iron/nickel peak, dark-matter evidence, accelerating expansion.
- Predictions: exactly one correct option in kertaus, ennuste-1, ennuste-2, virhe, tarkistus-1; every distractor's feedback right.
- koe-1: varies only the galaxy, H0 free to fit; simState gives d, dlam, z, v; sim implements λ = λ0(1+z), z = v/c, v = 70d + own motion; model box states invented values, exaggerated stretch, model values not measurements.
- Explain model answers and exit ticket agree with the theory; scope inside FY8 "maailmankaikkeuden kehitys".
