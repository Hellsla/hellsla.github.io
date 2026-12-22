VERDICT: PASS
CONTENT-HASH: d775efb1d1a2d3b0

## Blocking

## Polish
- figures.json: the four new keys end "Vaihtoehto: puolet alkuperäisestä …" but figures.py's labels say "Vaihtoehto: huippu on puolet alkuperäisestä …" (all four differ), so `figcat.py render … --lang en` gives a Finnish aria-label for every opt-peak figure. Copy the exact Finnish labels into the keys. The translations themselves are physically right.
- opt-peak figures: that the line's height is not to scale is said only in the aria-label (C; the question is about wavelength only).

## Checked
- batch delta review: 2.898·10⁻³ m·K : T gives 966 nm and 483 nm, as in the feedback. Markers at λ₀/2, 2λ₀, λ₀ and λ₀/4; one correct option. Exit ticket: "the speed c = fλ is the same for all" is right (vacuum).
