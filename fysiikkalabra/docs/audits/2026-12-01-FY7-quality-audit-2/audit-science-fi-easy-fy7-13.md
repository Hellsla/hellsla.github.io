VERDICT: PASS
CONTENT-HASH: 6f578396d4a7153d

## Blocking
(none)

## Polish
- lesson.md:196 (figure `white`, fy7-13-white.webp) — the second-order strip ends in yellow and goes straight on into violet and blue (third order), so the second order's orange–red end (to 46 cm) seems missing. The overlap region should show both orders mixed, or a short note should say the colours mix there — Minor, C.
- exit-ticket.json:3 — $250$ lines per mm gives $4{,}0\,\mu\text{m}$ (2 s.f.), but the lesson and L1-01 treat 300 lines per mm as three figures ($3{,}33\,\mu\text{m}$). Write $4{,}00\,\mu\text{m}$ — Minor.
- lesson.md:120 — "Kun rakoa kavennetaan, … keskialue levenee" stands without a condition in its own sentence. The condition is in the sentence before it and in Yleinen virhekäsitys and check-1. Repeating "kun rako on jo kapea" there would close the wide-aperture reading — Minor, C.

## Checked
- One script recomputed every lesson and inquiry number with my own formulas: worked example 647 nm (with tan, 660 nm); pysähdy 14,5°; d/λ = 2,56 → five maxima; setup figure 18,6° / 33,7 cm; white-light angles 6,9° and 12,1°. All agree.
- Koe 1 and koe 2 values (11,24°, 22,95°, 40,54°; 19,9, 42,4, 85,5 cm; 15,66°, 18,61°): agree. The numeric answers 650 nm and 18,61° and the tan mistakes 705,9 nm and 17,70° agree too.
- Mittaus: 532,7 nm, the min–max range 530–536 nm and the k=1 range 526–536 nm agree; the three mistake values (1065, 932, 562 nm) also agree. The example data are consistent with 532 nm (2x₁ 48,5 cm, 2x₂ 101,0 cm).
- Siirto (DVD): 61,45°; the CD distractor 23,97° and the tan distractor 41,30° agree, and k = 2 gives sin 1,76 > 1. Tarkistus-2: 36,09° and 17,13° agree.
- Predictions: exactly one correct option each, and every feedback's numbers and mechanism are right (d versus number of slits; λ versus prism dispersion). The retrieval item (1,5λ is destructive) is correct, and so are etsi-virhe and check-1.
- Experiments: each varies one parameter and locks the other two. The slider steps reach every value asked for. simState gives theta1, x1 and x2 at those values, and every recorded maximum hits the 1,80 m screen.
- sim.js implements d = 1 mm : N, d sin θ = kλ with strict kλ < d (the integer case is handled) and x = L tan θ. The model box states its limits: brightness is only illustrative, and slit width is ignored.
- Figures: `pattern` really is to scale (cos² curve; the 8-slit secondary maxima are about 0,05, as theory gives). On `setup` and `white` I measured from the pictures: ray slopes 0,338, 0,21 and 0,118, and the strip positions match. The construction in `geometry` (Δs = d sin θ) is correct, and so are P and the bright and dark labels in `young`.
- Coherence, Young and CD/DVD track pitches (1,6 µm and 0,74 µm, with their standards): correct. The CD model answer names the mechanism.
- Scope: within the FY7 content "valon interferenssi ja diffraktio", plus the required grating experiment. Thin films are left to their own chapter in the plan.

## Scores
- 1 Physics and mathematical correctness: 5. Every number recomputes correctly, conditions (normal incidence, perpendicular screen, small-angle limits) are stated where they are used, and there is no wrong mechanism.
- 6 Experimental reasoning (physics): 5. Bracketing the uncertainty from Δx and ΔL, the further maximum giving a smaller relative error, and calling model values model values are all correct.
