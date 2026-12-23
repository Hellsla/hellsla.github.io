VERDICT: FAIL
CONTENT-HASH: 2c2c6c93e3811d80

## Blocking
- lesson.md:384 — **B** (unstated condition). “Soittimen spektrissä piikit ovat harmonisen sarjan taajuuksilla, joten vierekkäisten piikkien väli on perustaajuus” is stated for every instrument, but it holds only when all members of the series are present. A pipe closed at one end has only f₁, 3f₁, 5f₁ (previous chapter), so its spacing is 2f₁. This chapter's own clarinet task (L3-03: 147, 441, 735, 1029 Hz) breaks the rule: the spacing 294 Hz is not the fundamental 147 Hz. — Fix: “Kielen ja molemmista päistä avoimen putken spektrissä …, joten vierekkäisten piikkien väli on perustaajuus. Toisesta päästä suljetussa putkessa väli on $2f_1$.”
- lesson.md:561 — **B**, the same claim in the third misconception: the fundamental is given as the lowest frequency “and the spacing of the peaks” without the condition. — Fix: drop “ja piikkien väli” or add “kun sarjan kaikki jäsenet näkyvät”.

## Polish
- lesson.md:468 — only the source's speed is limited; the receding-listener formula also needs v_H < v — “nopeudet ovat pienempiä kuin äänen nopeus”.
- inquiry.json:296 — the reasonableness check says “neljä kapenevaa kohtaa”, while the task now speaks of the area's height — “four matalaa” points.

## Checked
- Own script: moving source 444.4 and 571.4 Hz, λ 0.765 and 0.595 m; moving listener 440 and 520 Hz, λ 0.85 m; f_B 363.6, 307.7, 360 and 280 Hz.
- Train 341.10, 285.78, 55.3 Hz; violin 437 Hz; moped 586 and 659 Hz; buzzer 2077 Hz with mistakes 1929 and 2012 Hz; microphones 343 m/s; siren 0.49 m.
- sim.js (read): the arrival equations are right for both cases, no Doppler formula is used; my own numerical root search gives the same frequencies. Each experiment locks the case and f₀.
- Doppler picture: spacings about 66 px in front and 153 px behind give 0.40 v, as described; the lower fronts are concentric and even.
- Other figures: pressure maxima at the compressions, equal T, two extra vibrations in two beat periods, scale positions, spectrum and beat graphs match their tasks.
- One correct option in each choice; feedback, hints and model answers agree with the theory.
- Exit ticket, sound-speed table, 17 m–1.7 cm and FFT resolution 10 Hz are right.
- Hash unchanged at the end.
