VERDICT: PASS
CONTENT-HASH: 22fe0a249b83aca9

## Blocking
(none)

## Polish
- exit-ticket.json:7 — the half-value thickness 5,5 mm of lead is given for "gammasäteily" in general; it holds for caesium-137 — "cesium-137:n gammasäteilylle".

## Checked
- Diff since the last PASS: new hero (radiation drawn only up to the first plate, alt text agrees), new theory figure `vuorovaikutukset` with its lead sentence, new Geiger tube picture. No number in the text changed.
- `vuorovaikutukset` viewed: photoelectric absorption (electron out, no photon), Compton scattering (longer wavelength, electron out), pair production near a nucleus with E ≥ 1,022 MeV: right.
- Geiger tube viewed: wire to (+), wall to (−), ion towards the wall, electrons towards the wire: right.
- Recomputed: 60 keV/12,6 eV = 4762; 5,49 MeV/34 eV = 1,61·10⁵; 4,0 MeV/34 eV = 1,18·10⁵; example 5,5·log₂20 = 23,8 mm; siirto 5,57 % and its mistakes 84,7 and 12,0; check 2 12 mm.
- Choices: one right option each, feedback physics read.
- Simulation run in the browser: 5 s counts through paper 5/550/577 and 5 mm aluminium 9/4/535 (alpha/beta/gamma), lead 0–20 mm 590/332/175/89/57; the same as the text's values, and they follow the halving law within counting scatter plus background.
- Conditions stated: narrow beam, one photon energy, background subtracted.
- Hash the same at the start and the end.
- Not run: the lesson's own tests; attenuation data not looked up in the NIST tables.
