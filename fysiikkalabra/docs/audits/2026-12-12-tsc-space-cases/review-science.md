# Science review: "Space industry cases" (jaksot/transatlantic/jakso.json)

Severity: P0 = a factual or physics error, fix before merge; P1 = true only under an unstated condition, or likely to leave students with a wrong picture; P2 = wording or citation precision.

## P0

1. **SpinLaunch, wrong chamber size.** The text says: "Its A33 Suborbital Accelerator, a test facility with a steel vacuum chamber 100 metres in diameter, has completed 10 suborbital flight tests."
   The source (spin-home.txt) mentions "a 100-meter diameter steel vacuum chamber" in a separate, broken sentence ("Powered by electricity rather than traditional within a 100-meter diameter steel vacuum chamber. By doing so, up to 70 percent of the fuel …"). That sentence describes the planned system. It does not describe the A33. The A33 is the 33 m test accelerator (its name refers to the 33 m size); 100 m is the planned orbital-scale machine. Nothing in the source links 100 m to the A33, and public information contradicts that link.
   Fix: "Its A33 Suborbital Accelerator, a first-of-its-kind test facility, has completed 10 suborbital flight tests." Alternatively, add as a separate claim: "The company describes spinning the payload inside a steel vacuum chamber 100 m in diameter."

## P1

2. **Varda, heat-shield physics.** The text says: "An ablative heat shield burns away slowly and carries energy with it." It then asks students to compare 32 MJ/kg with heating water.
   (a) "Burns" suggests combustion. An ablator pyrolyses, chars and erodes. Its decomposition absorbs heat, the gases it gives off block part of the heating, and the char radiates heat away.
   (b) The comparison invites a wrong picture: that the capsule must absorb all of its kinetic energy. In fact most of that energy goes into the shock-heated air, and only a small fraction reaches the shield.
   Fix: "An ablative heat shield slowly chars and wears away; the material that breaks down carries heat away with it. … Most of this energy goes into the air around the capsule. Even if only a few per cent reached the capsule, how would it compare with heating water?"

3. **Varda, "to boiling" is ambiguous.** The text says: "heat 1 kg of water from 20 °C to boiling".
   Heating to 100 °C takes 0.335 MJ, a ratio of about 96. Heating and boiling the water away takes 2.59 MJ, a ratio of about 12. Students will get answers that differ by a factor of 8.
   Fix: "from 20 °C to 100 °C (c = 4.19 kJ/(kg·°C))".

4. **SpaceX, Tsiolkovsky's equation without its conditions or symbols.** The text says: "the change of speed is $\Delta v = v_e \ln(m_0/m_f)$. If a stage must keep some propellant to slow down and land, what happens to $m_f$ …"
   The equation is never told to apply only without gravity and air drag, and $v_e$, $m_0$ and $m_f$ are never defined. The question only works if $m_f$ means the mass when the ascent burn ends, including the propellant kept for landing. A 16–19-year-old cannot answer it unambiguously without that definition.
   Fix: "…$\Delta v = v_e\ln(m_0/m_f)$, where $v_e$ is the exhaust speed, $m_0$ the mass at the start of the burn and $m_f$ the mass when the burn ends (ignoring gravity and air resistance). If a stage keeps propellant for landing, what happens to $m_f$ at the end of the climb, and so to the $\Delta v$ or the payload?"

## P2

5. **ICEYE, misleading physics cue.** The text says: "Why can microwaves give a picture through clouds and in the dark".
   Radar works in the dark because it is active: it sends its own pulses. It sees through clouds because its wavelength (centimetres) is much longer than cloud droplets. Microwaves do not "see in the dark" as such. Suggested: "Why can a radar, which sends out its own microwaves, give a picture in the dark, and why do clouds hardly block them?" The Doppler part is correct and well-posed: the echo frequency is higher on approach, unshifted at closest approach and lower on recession.
6. **ICEYE, citation.** "ICEYE says its data can be collected day or night, and even through cloud cover" comes from the current "About ICEYE" boilerplate on that page, not from the 2018 release text. That is acceptable because it is attributed. For precision, cite it as "ICEYE (company description, 2026)".
7. **Isar, wording.** The text says: "ESA says this was the first European company to reach orbit with its own launch vehicle."
   "This" refers to the flight, not the company. The source is also a quote from ESA's Director of Space Transportation. Fix: "ESA's Director of Space Transportation called Isar Aerospace 'the first European company to reach orbit with their own launch vehicle'."
8. **SpaceX, timing and date.** The text says: "after a mission that put 11 satellites in orbit".
   The landing happened during the mission, not after it. Fix: "on a mission that also put 11 satellites in orbit". The Space.com article shows "Published 22 December 2015", while the citation says 21 December. The landing date of 21 December (EST) is correct.
9. **SpinLaunch, focus areas.** The text says the company "now focuses on defence, hypersonic testing and lunar applications". The source also lists "space launch" ("defense, hypersonic testing, lunar transportation, and space launch"). Add space launch, or the reader may think SpinLaunch has given up launching.
10. **Varda, speed and Mach number.** The text says: "18,000 miles per hour (Mach 25 or more)".
    The source gives two separate statements ("enters … at 18,000 miles per hour and hits Mach 25+"), and the parentheses make them look equivalent. Mach number depends on the local speed of sound. Suggested: "18,000 miles per hour (about 8 km/s), which it says is Mach 25 or more".
11. **SpinLaunch, radius.** The text says "the arm is 40 m long". Better: "the payload moves on a circle of radius 40 m".

## Checked: correct
- The 1000 g question with r = 40 m gives v = √(1000·9.81·40) ≈ 626 m/s (about 150 rpm). The question is well-posed, and the vacuum question has a clear answer (drag and heating).
- The 7.8 km/s question gives KE/m = 30.4 MJ/kg against g·h = 9·4×10⁵ = 3.6 MJ/kg, a ratio of about 8.5. With the exact potential-energy formula the lift energy is 3.69 MJ/kg, so g ≈ 9 m/s² is a good average. The conclusion (a launcher mostly provides horizontal speed) is right.
- At 8 km/s, KE/m = 32 MJ/kg. 18,000 mph = 8.05 km/s, which matches.
- These claims match their sources, and none is stronger than the source: ICEYE-X1 (12 Jan 2018, PSLV-C40, first SAR microsatellite, first SAR satellite under 100 kg); ESA's SAR geometry (looks sideways, microwaves); the first orbital-launch landing at LZ-1 with 11 satellites; SES-10 on 30 March 2017 with a flown stage; SpinLaunch's 10 tests, use of electricity and the 2026 separation from Meridian; Isar's 28 m, 2 m, ten engines, up to 1000 kg, 30 s first flight in 2025, 5 Sep 2026 Andøya launch reaching orbit, and six CubeSats plus an experiment; Varda's self-description, W-5 dates, Transporter-15, Koonibba, C-PICA ablative shield and US Navy re-entry payload.
