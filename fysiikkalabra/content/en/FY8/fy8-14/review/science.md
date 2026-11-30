VERDICT: FAIL
CONTENT-HASH: 266040237d4fb290

## Blocking
- inquiry.json:286, 308 (siirto) — A: the rounding reason contradicts itself and the house rule (P7). It says "two significant figures, because the dose $300\,\text{MBq}$ is given with two or three significant figures". By P7, $300\,\text{MBq}$ and $110\,\text{min}$ have three significant figures, and the clock times are exact. — Fix: answer $772\,\text{MBq}$ ("answer": 772), three significant figures like $300\,\text{MBq}$ and $110\,\text{min}$. The tolerance and the mistakes can stay as they are.

## Polish
- lesson.md:13 — tungsten's characteristic K lines are at about $59$ and $67\,\text{keV}$. "At about $59\,\text{keV}$" names only Kα.
- lesson.md (Kaava, annihilation) — "about $150\,000$ times that of a photon of visible light" holds for violet light ($3.3\,\text{eV}$). Tarkistus-2's check uses $2\,\text{eV}$ and gets $2.6\cdot10^5$. Say "violet" or "$(1.5$–$3)\cdot 10^5$ times".
- inquiry.json:370, 373 (tarkistus-3) — "the dose rate decreases with the square of the distance": add "approximately, at distances clearly larger than the patient". The patient is not a point source (B-type wording, minor).
- exit-ticket.json:4 — "The difference in arrival times narrows the source…" reads as if every scanner measures it. The lesson says "modern (time-of-flight) PET scanners also measure". Match that.
- inquiry.json:87 and sim-spec.md — "could fall on the tumour already at $20$": over seeds 1–100, about a third of runs are within $1.5\,\text{cm}$ already at $N = 10$, and a few only at $N = 110$–$120$. The sim-spec/lesson-answers comment gives a median of $4.2\,\text{cm}$ at $N = 10$; I get $3.6\,\text{cm}$ (seed = 1…100 used directly). Seed 73 at $N = 10$ ($18\,\text{cm}$) is not typical. The student-facing claim is not wrong.

## Checked
- I ported sim.js makeEvents and the back-projection to node. Case 1 at $N$ = 10/20/50/200/1000 gives $18.4/4.0/1.4/0/0\,\text{cm}$ and $10/5/26/25.5/27.8\,\%$. This equals lesson-answers.py and every number in ennuste-2, the conclusion and the experiment. simState gives virhe and osuus, the locked kohde/ilmaisu isolate N, and the slider step 10 reaches 10, 20, 50 and 200.
- The tumour's tracer concentration is about $44$ times that of the body ("tens of times" holds). The model box states the limits: no attenuation, scatter, positron range, randoms or TOF.
- HVLs from NIST μ/ρ: water $1.85/3.37/4.06\,\text{cm}$, cortical bone $0.271/1.147/1.946\,\text{cm}$. Through $20\,\text{cm}$: $0.055/1.6/3.3\,\%$. The ratios are $6.8$ and $2.1$.
- Worked example: $2^{1.845} = 3.59 \to 3.6$. It is symbolic first, and the check is independent. Virhe: $0.361 \cdot 0.151 = 0.054$.
- $m_ec^2 = 8.187\cdot10^{-14}\,\text{J} = 511\,\text{keV}$. $f = 1.235\cdot10^{20}\,\text{Hz}$, and the mistake values are right.
- Siirto: $300 \cdot 2^{150/110} = 772.0$. The mistake values $116.6$, $600$ and $304.8$ are right.
- Lead HVL at $140$ and $511\,\text{keV}$: $0.255$ and $3.90\,\text{mm}$ (×15). Tc-99m after $24\,\text{h}$: $6.3\,\%$. Am-241 over $10\,\text{a}$: $1.6\,\%$. $25\,\text{kGy} \to 6.0\,\text{K}$.
- TOF: $c \cdot 0.3\,\text{ns}/2 = 4.5\,\text{cm}$. The pysahdy example gives $x = 6.0\,\text{cm}$, on the side that detected first. CT: $8\,\text{mSv}$, ×80.
- The kontrasti graph is to scale: its markers and curve endpoints match $3.4$ and $1.1\,\text{cm}$. In the radiotherapy figure, $5 \cdot 0.40 = 2.0\,\text{Gy}$, and its simplifications are stated in the text.
- Every choice item has exactly one correct option, and each distractor's feedback is right. Radiation Act: the $20\,\text{mSv}$ limit, and patients are exempt from dose limits.
