VERDICT: PASS
CONTENT-HASH: 778f901e109e3037

## Blocking

## Polish
- lesson.md:13: tungsten's K lines are at about $59$ and $67\,\text{keV}$, not $59$ alone.
- lesson.md:224: "$150\,000$ times a visible photon" holds only for violet light ($3.3\,\text{eV}$). Tarkistus-2 uses $2\,\text{eV}$ and gets $2.6\cdot10^5$. Say "violet" or give a range.
- inquiry.json tarkistus-3 model and criteria: "the dose rate decreases with the square of the distance". Add "approximately, far from the patient" (inverse square).
- exit-ticket.json:4: "The difference in arrival times narrows the source…" reads as if every scanner measures it. Match the lesson: "a time-of-flight scanner also measures…".
- sim-spec.md, lesson-answers.py comment: I ran seeds 1–100. The median is $3.6\,\text{cm}$ at $N = 10$ (not $4.2$), and $33$ runs are already within $1.5\,\text{cm}$. At $N = 10$ and $20$ the brightest pixel is a tie of $5$ and $8$ pixels, and the readout takes the first in raster order. That gives seed 73's $(14, 19)\,\text{cm}$, outside the body. The calc box could say so.

## Checked
- I ported sim.js's event generator and back-projection to node. With seed 73, $N$ = 10/20/50/200/1000 gives $18.4/4.0/1.4/0/0\,\text{cm}$ and $10/5/26/25.5/27.8\,\%$. These match lesson-answers.py and the inquiry. The distance is $1.4\,\text{cm}$ from $N = 30$ to $70$ and $0$ from $80$, so the correct option "tens" holds.
- koe-1: the locks (patient, detection) isolate $N$. simState gives virhe and osuus. Reset sets one tumour and coincidence mode. The model box states its limits. Tumour/body concentration is about $30$ within $1\,\text{cm}$, so "tens of times" holds.
- Round-1 fixes: siirto $300\cdot2^{150/110} = 772.0\,\text{MBq}$, answer 772. The three-figure reason is right by P7. The mistakes $116.6$, $600$ and $304.8$ and the "$386$ after one half-life" check are right. The gamma naming now includes annihilation.
- NIST XCOM HVLs: water $1.85/3.37/4.06\,\text{cm}$, bone $0.271/1.147/1.946\,\text{cm}$. Through $20\,\text{cm}$: $0.055/1.6/3.3\,\%$.
- Worked example: symbolic first, then $2^{4.198-2.353} = 3.59 \to 3.6$. Virhe: $0.36\cdot0.15 = 0.054$.
- $m_ec^2 = 8.187\cdot10^{-14}\,\text{J} = 511\,\text{keV}$. Tarkistus-2 gives $f = 1.235\cdot10^{20}\,\text{Hz}$, and the mistakes $1.24\cdot10^{17}$ and $7.71\cdot10^{38}$ are right.
- Lead HVL is $0.255$ and $3.90\,\text{mm}$, ratio $15$. Tc after $24\,\text{h}$: $6.3\,\%$. Am-241 loses $1.6\,\%$ in ten years. $25\,\text{kGy}$ warms water by $6.0\,\text{K}$. TOF: $4.5\,\text{cm}$ and $6.0\,\text{cm}$.
- The kontrasti graph is to scale. Radiotherapy: $5\cdot0.40 = 2.0\,\text{Gy}$, $30\cdot2 = 60\,\text{Gy}$, and the simplifications are stated.
- Every choice item has exactly one correct option, and each distractor's feedback is right. The Radiation Act principles and the $20\,\text{mSv}$ worker limit are right.
