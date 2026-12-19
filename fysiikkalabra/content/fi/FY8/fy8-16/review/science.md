VERDICT: FAIL
CONTENT-HASH: 86d1f9a6940cf4e2

## Blocking
- lesson.md:125, exit-ticket.json:4 — (B) The text says helium-4's binding energy per nucleon is "kevyistä ytimistä suurin" (exit ticket: "kevyistä ytimistä tiiviimmin sidottu"). That holds only for the lightest nuclei, from hydrogen to lithium/beryllium. C-12 (7,68 MeV) and O-16 (7,98 MeV) are more tightly bound, and the lesson's own figure `alkuaineet` puts those points above He-4 (He-4 at y=139 is 7,07 MeV; C-12 at y=122,5 is 7,69 MeV). So the reason given does not explain why the neutrons stopped at helium. — Fix: add the condition in a few words, e.g. "on kevyimmistä ytimistä (vedystä litiumiin) selvästi suurin", and the same in the exit ticket. Optionally add that no stable nuclei exist with mass number 5 or 8, so heavier nuclei had no time to form.

## Polish
- lesson.md:440 (summary) and the arrow in figure `alkuaineet` — "raskaammat syntyvät neutronisieppauksessa supernovissa ja neutronitähtien törmäyksissä" leaves out the slow neutron capture in giant stars, which makes about half of the heavier nuclei. The body text (says "pääosin" and "nopeaa") is correct. Something like "muun muassa supernovissa…" would match it.
- lesson-answers.py comment on `fit-H0` — the comment says "69,7", but the least-squares fit through the origin gives 69,83. That matches 69,8 in sim-spec.md and in the koe-1 solution. The comment is the only wrong copy.
- exit-ticket.json:4 — "noin minuuteista 3 minuuttiin 20" reads garbled ("noin 3 minuutista 20 minuuttiin").

## Checked
- I recomputed all numbers in one script: hook, `spektri` figure, pysähdy boxes, Wien 966 nm / 1,28 eV and 1,06 mm, 1100-fold stretch, 1/H0 = 1,40·10¹⁰ a, worked example (70,0), siirto 86 Mpc and its mistakes, tarkistus-2 72, virhe, helium 25 %, Planck 4,9/26,2/68,9 %. All agree.
- Sim: v = 70·d + own motion, z = v/c, λ = λ0(1+z). The `hubble` figure points match to ±20 km/s, and so do the Ennuste-1 feedback values. The least-squares fit gives 69,8. koe-1 changes only the galaxy. simState gives d, dlam, z and v. The model's limits are stated.
- Exactly one correct option, with sound feedback, in kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1.
- Figures: `laajeneminen` (1,5×), `alkuaineet`, `koostumus` and `aikajana` match their numbers. The tarkistus-2 line passes through (250, 18 000).
- Explanations: CMB decoupling, v = cz with its z < 0,1 condition, 1/H0 as an order of magnitude only, and expansion without a centre.
