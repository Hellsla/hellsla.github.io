VERDICT: PASS
CONTENT-HASH: d78b6cbe1b7dfc96

## Blocking
None

## Polish
None

## Checked
- Checked against fi (the Finnish lesson was reviewed in full in this round; this language's packet was not read whole).
- lesson.md, inquiry.json and exit-ticket.json: outside the figures every number occurs as often as in the Finnish text, after decimal and thousands separators are unified.
- inquiry.json: same structure, correct options, numeric answers, tolerances, mistake values and initial states as fi.
- Text changes since this language's last PASS: positions of figure labels and one figure description (one scale interval = a hundredfold size), which is right.
- Simulation object names in lang/en.json that touch the change (lead nucleus, blue whale, Large Magellanic Cloud, radius of the Oort cloud) match the Finnish ones.
- Simulation change since the last PASS (8 hunks): only drawings changed; sizes, positions, controls and simState are untouched.
- Lead nucleus: exactly 82 of 208 nucleons are red, helium 2 of 4, by a seeded shuffle; the old rule gave only roughly that share.
- DNA: depth sign reversed, so the helix is now right-handed like B-DNA (derived from the parametrisation and seen in the capture).
- Large Magellanic Cloud: bar and irregular star clouds instead of a two-armed spiral, right for the galaxy; drawn at 1,3·10²⁰ m between the Orion Arm and the Milky Way. The blue whale is now under the water surface.
- The simulation code is shared; it was run in the browser on the Finnish page only.
