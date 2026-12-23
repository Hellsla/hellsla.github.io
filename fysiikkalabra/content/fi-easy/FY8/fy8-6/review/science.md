VERDICT: PASS
CONTENT-HASH: aa505a53e103d67a

## Blocking

## Polish
- lesson.md, Kynnysjännitteen määrittäminen — "sillä tavalla tulos ei toistu" is stronger than the reason given (the eye's sensitivity varies); the Finnish text says the line method is "toistettavampi" — "tulos toistuu huonommin".
- inquiry.json `virhe`, the right option's feedback — "Tämän luvun mittauksissa" and "kaikilla LEDeillä noin 0,1 V": the table is the simulation's data, as its source note says, and the differences are 0,06–0,12 V — "Tämän luvun aineistossa … 0,06–0,12 V pienempi".
- inquiry.json `simulaatio` `model` and the `koe-2` solution — "kuten oikeissa LEDeissä" is unconditional — "kuten monissa oikeissa LEDeissä".

## Checked
- Read in full (Selkeä suomi): lesson.md (each figure as its alt text and labels, not looked at as a picture), inquiry.json, exit-ticket.json, meta.json; the git diff since the passed version. sim.js and lesson-answers.py, shared by all languages, were read with the Finnish lesson. This replaces my earlier report of today, written from the diff alone.
- The change: 1.602e-19 C x 1.22 V / 3.00e14 Hz = 6.5148e-34 J s, so 6,51e-34 J s and -1,7 % are right; 6,52 was a double rounding. No old value is left.
- Six-LED line: my fit gives 4.054e-15 V s, -0.050 V, h = 6.494e-34 J s; the redrawn dashed line now cuts the axis below zero, as the alt text says.
- Theory numbers, model currents, U_k = 1,880 V, transfer 953,8 nm, check 2 6,675e-34 J s and exit ticket 3,06 V recomputed: all agree with this text.
- The shorter sentences keep each cause: photon energy from the energy gap, brightness from the current, internal energy transferred as heat, slope of many LEDs and not one.
- Every choice has exactly one right option; feedback, hints, mistakes and model answers are right. "Siksi mittaus epäonnistui" keeps the same error to find.
- The five new prior-knowledge lines and the four key concepts are right.
