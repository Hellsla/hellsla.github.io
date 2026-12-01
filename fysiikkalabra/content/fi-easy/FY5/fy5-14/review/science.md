VERDICT: PASS
CONTENT-HASH: 5d64f205c777a673

## Blocking

## Polish
- content/fi-easy/FY5/fy5-14/lesson.md:571 — (unchanged from earlier rounds) the Doppler answer gives a reason only for the front of the source.

## Checked
- Scope: the diff only. It changes the inquiry `explain` "Tee itse FFT-kuvaaja" (inquiry.json:258 prompt, :261 first criterion) and nothing else. The figures in figures.json and lesson.md carry the teacher's approval. No number, symbol or formula changed.
- Physics of the change: the old wording asked for "kolmen seuraavan piikin" or "ainakin kolmen muun piikin" for both sounds. That could not be done for a tuning fork, whose spectrum has practically one peak. The new wording, "muiden näkyvien piikkien taajuudet (enintään kolme)", fits a nearly pure tone and a voice with overtones. It removes an impossible demand.
- Consistency: the criterion now matches the prompt and the model answer. The fork gives one peak, and the sung note gives 440, 880, 1320 and 1760 Hz, which is three peaks beyond the fundamental.
- The unchanged numbers in the context are still right. 880, 1320 and 1760 Hz are 2, 3 and 4 × 440 Hz. A sampling rate of 20 000 samples/s shows frequencies up to 10 kHz (Nyquist). A 0,1 s measurement resolves frequencies about 1/0,1 s = 10 Hz apart.
- The criteria ask only what the prompt gives and asks.
- The fi-easy text is the same as the Finnish version (content/fi/FY5/fy5-14/inquiry.json:258, :261).
- Hash run at the start and at the end: 5d64f205c777a673, unchanged.
