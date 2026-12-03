VERDICT: PASS
CONTENT-HASH: 9565066f8405cb0d

## Blocking

## Polish
- content/fi/FY5/fy5-14/lesson.md:378 — (carried over from earlier rounds) "mikä sen äänenkorkeus?" asks for a value, but the answer only says what pitch depends on. Fix: ask "mikä määrää sen äänenkorkeuden?" or answer "sama kuin $250\,\text{Hz}$:n äänen".

## Checked
- Scope: only the diff, inquiry.json activity "Tee itse FFT-kuvaaja": step text "kolmen seuraavan piikin" became "muiden näkyvien piikkien taajuudet (enintään kolme)", and the first self-assessment criterion changed the same way. No numbers, symbols or formulas changed.
- Physics: the new wording fixes a real contradiction. A tuning fork's spectrum has essentially one peak (the model answer says so), so the old criterion "ainakin kolmen muun piikin" could not be met for one of the two required sounds. "Enintään kolme" fits both the fork (0 further peaks) and the sung vowel (880, 1320, 1760 Hz = 2f, 3f, 4f of 440 Hz, recomputed).
- Assessment (item 7): the criterion now asks only for what the prompt asks and what the model answer shows; the second criterion ("ovatko piikit perustaajuuden monikertoja") still applies to the sung vowel's peaks.
- Unchanged context still consistent: Nyquist statement (20 000 samples/s shows up to 10 kHz, well above 1760 Hz), resolution 1/0,1 s = 10 Hz in the model answer.
- Language versions: fi-easy and en carry the same criterion ("up to three"), so they agree with the Finnish text.
- Earlier Polish on the "harvennus" figure label: no longer present in lesson.md or figures.py; resolved.
- Hash run at the start and at the end: 9565066f8405cb0d, unchanged.
