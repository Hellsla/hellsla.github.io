VERDICT: PASS WITH FIXES (no P0; 4 P1; several P2)

Scope: the "Space industry cases" section (intro, 5 cases, source list) in jaksot/transatlantic/jakso.json. Judged for 16-19-year-olds, English as a second language, reading on a phone. No logos, money, contact details or promises found; tone is mostly neutral and claims are mostly attributed ("ICEYE says", "Varda says").

## P1

1. SpaceX: the formula uses undefined symbols and a logarithm.
   Quote: "the change of speed is $\Delta v = v_e \ln(m_0/m_f)$. If a stage must keep some propellant ... what happens to $m_f$"
   Problem: v_e, m_0 and m_f are not defined, and many upper-secondary students have not met ln in physics. The question is not answerable from what they know.
   Fix: drop the formula. Ask qualitatively: "A rocket speeds up by throwing mass backwards. If the stage keeps propellant for landing, it is heavier at burnout. Does it reach the same speed with the same payload? Why is reuse a trade-off?" If you keep the formula, define the symbols and say "ln grows slowly".

2. ICEYE: the physics question is really three questions, and one needs Doppler.
   Quote: "Why can microwaves give a picture through clouds and in the dark, and what would happen to the frequency of the echo ... flies towards it and then away from it?"
   Problem: this breaks "one physics question". The cloud part needs wavelength against droplet size. The Doppler part may not have been taught. The cloud answer is also not unique.
   Fix: keep one question, the Doppler one: "The satellite moves at about 7 km/s. How does the frequency of the echo from one ground point change as the satellite flies towards it and then away?" Put the clouds into the text as a stated fact ("radar uses microwaves, which pass through clouds").

3. SpinLaunch: the only source is a company homepage, with no date or page, for time-sensitive and promotional claims.
   Quote: "has completed 10 suborbital flight tests. In 2026 SpinLaunch separated from Meridian Space and says it now focuses on defence, hypersonic testing and lunar applications." / "Source: SpinLaunch, company website (spinlaunch.com)."
   Problem: it is the weakest case against "Status checked <date>". "Meridian Space" and "defence" are irrelevant to the physics and distract an ESL reader. "develops a way to accelerate a payload" reads as company self-description.
   Fix: cite a dated, independent source (news or NASA/ESA). Remove the Meridian sentence. Write "SpinLaunch says it is developing ...". Give the test count as "SpinLaunch reports ...".

4. Varda: the units are mixed and the physics model is misleading.
   Quote: "18,000 miles per hour (Mach 25 or more)" / "Estimate the kinetic energy per kilogram of a capsule at $8\,\text{km/s}$ and compare it with the energy needed to heat 1 kg of water"
   Problem: the text gives mph and the question gives km/s, with no conversion (18,000 mph is about 8 km/s). The specific heat of water is not given. The comparison implies the capsule absorbs all its kinetic energy, but most goes into the shocked air. Students will take that away as a misconception.
   Fix: write "about 8 km/s (18,000 mph)". Give c = 4.2 kJ/(kg K). Add: "Only a small part of this energy enters the capsule. Why is even a small part a problem?" Explain "ablative" in one clause. Cut "C-PICA".

## P2

- Every case has three or four questions in one paragraph (the physics question has several "?"). Split the questions or number them (a, b). On a phone, case 1 starts with an 80-word block. Each case is about 150-190 words, which is acceptable. Isar's paragraph is dense with numbers (28 m, 2 m, ten engines, 1000 kg, 30 s, six CubeSats). Cut "28 m tall and 2 m in diameter" and "ten engines".
- Isar physics question: good and answerable (about 30 MJ/kg against 3.6 MJ/kg). Say "g is about 9 m/s²; the value really falls with height" and say where "launcher mostly gives speed" should lead. Without an expected answer, a teacher cannot check this.
- "In your project" questions are generic ("what would break first", "how would you test a small version") and assume a project that is reused, accelerated or heat-loaded. The ICEYE and SpinLaunch ones are conditional on a hypothetical. Fix: tie each one to the real project deliverable on this page (name the test or the data table), or give a sentence-starter such as "Write one line in your test plan: ...".
- Isar "In your project": "the second reached orbit" reduces failure to a success story. Fine, but ask for a concrete record: "What three things do you write down after a failed test?"
- The intro says "facts are checked on the date shown", but all five cases show the same date (2026-12-12) and the historical ones (2015, 2017, 2018) cannot "change". Say "Status checked" for the current-status claims only. Source lines name headlines, not the URL; the link list is separate, so keep it but order it to match.
- Two of five cases (SpaceX, Varda) involve SpaceX launches or SpaceX landings. Both are US cases. Only ICEYE and Isar are European. For a transatlantic course the balance is acceptable but not stated.
- The intro does not say what the student should hand in (answers in notes?). Add one sentence: "Answer in your project notes; 5 minutes per case."

## Missing

- Expected answers or a teacher key for the five physics questions (the SpaceX and SpinLaunch ones especially: SpinLaunch needs v about 630 m/s at 1000 g, r = 40 m).
- A neutral public-agency case (ESA or NASA) so the set is not all companies; a debris or sustainability case.
- A one-line learning aim per case ("Doppler", "rocket equation", "centripetal acceleration", "energy to orbit", "re-entry heating") so students see the link to their course topics.
- Glosses for ESL readers: SAR, suborbital, hypersonic, ablative, payload, CubeSat.

Checked: all 5 cases and the intro read from the diff only; numbers recomputed (SpinLaunch v about 626 m/s; Isar KE 30.4 MJ/kg vs 3.6 MJ/kg; Varda KE 32 MJ/kg vs 0.34 MJ/kg for water to 100 C). Source facts were not re-verified online.
