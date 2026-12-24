VERDICT: PASS
CONTENT-HASH: b3db483436e6b31c

## Blocking

## Polish
- lesson.md:14, pics/fy4/fy4-13-tilanne.webp — (carried) the arrow G₂ is still too long: G₁ : G₂ : T is about 64 : 45 : 24, so the diagrams give different accelerations. The order of lengths is right — shorten G₂.
- inquiry.json:113 (sim howto) — before the start the cart is still held and by the lesson T = m₂g, but the visible diagrams and readings show T < m₂g — say that they describe the motion after release.
- inquiry.json:428 (check-1, option g) — "kokonaisvoima on paino miinus jännitysvoima" fits only the heavier body; the lighter one's net force is T − G₁, upwards — name both.
- inquiry.json:414 (check-1, right option) and lesson.md (Tiivistelmä) — "Kiihtyvyydet ovat yhtä suuret", "saman kiihtyvyyden" — for opposite directions "kiihtyvyyksien suuruus on sama", as in the feedback, is exact.
- inquiry.json (exp-2 solution, Vastaus) — (carried) "koska tulos on lukemien erotus" is half the reason — add that the readings are to 0,01 N.

## Checked
- Mode: full. Lesson, inquiry and exit ticket read in full; every formula and number compared by script with the Finnish version: the same.
- Recomputed with own equations: example 2.80 m/s², 4.20 N; exp-1 T 2.45, 3.27, 3.68 N; exp-2 3.68 N, net 0.736 N; data 3.27 N; siirto 0.307 kg; check-2 3.36 N; check-3 3.27 m/s², 5.23 N; every mistake value.
- Simulation run in this language's preview: all 32 combinations of situation and masses give my a, T and net forces; three runs end at 0.60 m with v² = 2as; equal masses stay at rest. Code read.
- Experiments lock the situation and m₂, vary only m₁, and simState gives the measured keys.
- Figures viewed as rendered in the preview: only forces on the body, T₁ = T₂, N = G₁, v and a beside the bodies. Other lengths agree with their forces.
- "Etsi virhe" figure: the one error is G₂ drawn on the cart.
- Light inextensible string, light frictionless pulley, no friction or air resistance: stated; equal tensions follow from these, not the third law.
- Each choice has one right option and correct feedback; the exit ticket is right (a falls, T rises towards m₂g).
- Not opened: the packet's captures (the preview was used instead).
- Hash the same at the start and the end.
