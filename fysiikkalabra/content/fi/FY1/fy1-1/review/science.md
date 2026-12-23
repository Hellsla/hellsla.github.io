VERDICT: PASS
CONTENT-HASH: 02e2b07b429756df

## Blocking
None.

## Polish
- The heliosphere is drawn as a sphere (`helio`) and the Oort cloud as a full shell with comets from 0,18 R outwards. The real heliosphere is comet-shaped, and the inner Oort cloud starts at a few thousand AU. The sim's model box says "Piirrokset ovat havainnollistuksia" but does not name either simplification. Class C, optional.
- The lesson says the strong and weak interactions reach "vain ytimen mittakaavaan". The weak interaction's range is about 10^-18 m, far shorter than the nucleus. This is a harmless simplification at this level.
- The black-hole misconception box and the Tunnista item say stellar black holes are "noin kolme kertaa Auringon massaisia tai raskaampia". The lower mass limit is not sharp (about 2,5–5 Auringon massaa). Class C.
- For orbit objects the sim readout shows the radius (Neptunus 4,5·10^12 m, n = 13), while other objects show the diameter. The labels say "radan säde", so this is not an error. Exp 2's intro already says "säde".

## Checked
- Recomputed in one script:
  - 1,1e-10 / 1,7e-15 = 6,47e4.
  - 1,39e9 / 2,4e4 = 57 917, so check-2's answer and mistakes are right.
  - Eratosthenes: 360/7,2·800/π = 12 732 km; the mistakes 40 000, 6 366 and 111 are right.
  - The midpoint (−35+27)/2 = −4, and 4,4e26 is the mistake for taking the mean of the sizes.
  - 42 and 62 orders of magnitude in reflect.
  - 4 ly = 3,78e16 m.
  - Sgr A* horizon diameter 4GM/c² for 4,3e6 solar masses = 2,5e10 m.
  - Both orders-of-magnitude differences (5 and 8), in pred-1 and pred-2 and in their feedback.
- Order-of-magnitude rule (coefficient above about 3 rounds up) is applied consistently: Proxima 10^17, Neptunus 10^13, hius 10^-4, Linnunrata 10^21.
- Figure `scale-axis`: the tick spacing puts every object at its stated exponent (±0,05). The `cosmic-address` values (10^9 to 10^27 m) are right. The `interactions` picture shows the force on Earth toward the Sun, attraction between opposite charges, quarks inside the nucleon, and neutron → proton + e⁻ + antineutrino.
- Sim: I parsed OBJ and ran `mainObj` in Python.
  - The experiments' initial states give water (L = −9), Earth (L = 7,7) and the universe (L = 27,5) as the nearest objects.
  - Each "Siirry kohteeseen" jump makes the chosen object the nearest one.
  - `kohdeExp` gives n = −10 (atomi), −15 (proton), −18 (kvarkki), 7 (Maa), 9 (Aurinko), 13 (Neptunus), 21 (Linnunrata) and −4 (hius). These match exp-1, exp-2 and exp-3 and their solutions. The experiments isolate the varied object and fix nothing else.
- All object sizes in the sim match literature (LMC, Andromeda, Orion nebula, group, Virgo, Laniakea, planet orbits in AU, Kármán line). The values are labelled model values, and the limits are stated: nucleus too large, electron cloud, Planck grid symbolic, Sgr A* shown as its horizon.
- Predictions, feedback, `explain` model answer, exit ticket, Tunnista (a neutron star, correct) and "Mikä vuorovaikutus?" (exactly one correct option; 10^36 ratio right) are physically right and consistent with the lesson text, summary and goals.
- Scope: stays inside the teacher's brief of 2026-10-27/28 (qualitative structure of matter, astronomical structures, four interactions; no QM, no cosmology equations).

CONTENT-HASH at the end of the review: unchanged.
