VERDICT: PASS
CONTENT-HASH: 328439f3092b5fb2

## Blocking

## Polish
- solutions.md:246 (L2-05 Vastaus): with the new $\sqrt{72} \approx 8{,}5$, the numbers give $\tfrac{8{,}5}{64} = 13{,}3\,\%$ and $13{,}3\,\% : 1{,}487 \approx 8{,}9\,\%$, which is "noin $\pm 9\,\%$" rather than "$\pm 8\,\%$". It is only an order-of-magnitude estimate, so this is not an error. Fix: write "noin $\pm 9\,\%$" (or "noin $\pm 10\,\%$").
- solutions.md (L2-05, L2-06, L3-02, L3-03): carried from the previous report. A display block is followed directly by ", missä …", so the comma opens a new line. This is layout, not physics.

## Checked
- The diff changes only two sentences in solutions.md. exercises.json, answers.py and the answers are unchanged.
- L2-05: the change is a correction. The Poisson scatter belongs to the measured count $72$ (gross), not to the net $64$: $\sqrt{72} = 8{,}49$. Taking it relative to the net value $64$ gives $13\,\%$, which is right because the background is subtracted as a fixed mean. The answer is still $T_{1/2} = 320\,\text{s} \cdot \ln 2 / \ln(283/64) = 149{,}2\,\text{s}$.
- L3-0x (component 2): "pysyy lähes samana" is correct. The third point pair gives $48\,\text{h} \cdot \ln 2 / \ln(55{,}9/32{,}8) = 62{,}4\,\text{h} = 2{,}60\,\text{d}$, against $64{,}4\,\text{h} = 2{,}68\,\text{d}$ from $t = 96$ and $168\,\text{h}$. The old "pysyy samana" overstated the agreement.
- I recomputed both numbers in one Python call. The hash was 328439f3092b5fb2 at the start and at the end.
