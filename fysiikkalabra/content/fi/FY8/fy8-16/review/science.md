VERDICT: PASS
CONTENT-HASH: 08d9df1f43dcd78b

## Blocking

## Polish
- content/fi/FY8/fy8-16/lesson.md:440 (and figure "alkuaineet" arrow label, lesson.md:336 text is fine) — the summary and the figure attribute every element heavier than iron to supernovae and neutron-star mergers; about half of them (s-process: Ba, Pb, part of others) form by slow neutron capture in ageing giant stars. The body text ("pääosin", "Nopeaa neutronisieppausta …") is right — e.g. "raskaammat syntyvät pääosin neutronisieppauksessa, esimerkiksi supernovissa ja neutronitähtien törmäyksissä".
- content/fi/FY8/fy8-16/lesson.md:125 — "sidosenergia nukleonia kohti on kevyistä ytimistä suurin": C-12 and O-16 have a larger value than He-4; say "kevyimmistä ytimistä" or "vedystä litiumiin".
- content/fi/FY8/fy8-16/inquiry.json:40 — "Ionisoiva fotoni voi olla minkä energinen tahansa" → "minkä energinen tahansa, kunhan energia on vähintään $13{,}6\,\text{eV}$".
- lessons/FY8/fy8-16/lesson-answers.py:29 — comment says 69,7; the code gives 69,83, which the inquiry and sim-spec correctly state as 69,8.

## Checked
- One script (python -I) recomputed every number from the task text with my own formulas: hook lines 669,4/495,8 nm; galaxies' v and z (1800…19 030 km/s, z 0,0060 and 0,0635); least-squares fit 69,8; worked example z = 0,035045, v = 10 506 km/s, H0 = 70,0; 1/H0 = 4,41·10¹⁷ s = 1,4·10¹⁰ a; 1 Mpc = 3,26 Mly; CMB stretch 1101, Wien peak 1,06 mm, 3000 K photon 966 nm/1,28 eV → 1,2·10⁻³ eV; Y = 25 %; siirto 86,0 Mpc and mistakes 84,3, 8,6·10⁴, 6020; virhe 4,4·10²⁰ s, 1,4·10¹³ a; tarkistus-2 72 (figure data LSQ 72,4), 13,6·10⁹ a; Planck 4,9/26,2/68,9 %. All agree with the text and lesson-answers.py.
- Figures to scale: spektri line positions (both strips, Δλ 5,0 %), hubble points and the 200 Mpc/14 000 km/s read-off, binding-energy points (Fe-56 8,79 MeV, He-4 7,07), composition bar widths; aikajana ages (9,2·10⁹ a = 13,8 − 4,6).
- v = cz stated with its condition (z < 0,1), model galaxies all below; 1/H0 stated as an order-of-magnitude estimate with the reason (deceleration, then acceleration).
- Causality: CMB release via recombination and end of Thomson scattering; redshift as stretching of space, Doppler only as an analogy; helium fraction from n:p = 1:7.
- Sim implements λ = λ0(1+z), z = v/c, v = 70d + own motion; exaggerated wave stretch and model values stated in `model`; simState gives d, dlam, z, v; koe-1 varies only galaksi, H0 slider affects only the fitted line.
- Predictions: exactly one correct option in ennuste-1, ennuste-2, kertaus, virhe, tarkistus-1; every distractor's feedback correct.
- koe-1 numeric 70 ± 7 % with mistakes 50 and 1/70 sound; galaxies 1,3,5,7 above / 2,4,6,8 below the 70 line as stated.
- Exit ticket, explain model answers and summary agree with the theory; scope inside "maailmankaikkeuden kehitys".
- Hash the same at start and end.
