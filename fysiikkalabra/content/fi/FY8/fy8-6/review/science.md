VERDICT: PASS
CONTENT-HASH: 3d49e3d5e2d5499c

## Blocking

## Polish
- inquiry.json `.activities[7].model` — the clarified prompt asks which LEDs lit up, but the model answer lists only currents and never says it. Write: "Jännitteellä $2{,}20\,\text{V}$ syttyivät punainen, oranssi ja keltainen LED: punaisen virta oli $17{,}8\,\text{mA}$, oranssin $13{,}9\,\text{mA}$ ja keltaisen $11{,}1\,\text{mA}$. Vihreän virta oli vain $0{,}11\,\text{mA}$, eivätkä sininen ja violetti johtaneet käytännössä lainkaan."

## Checked
- batch delta review: every changed row read; instruction of koe-1 and johtopaatos read against model answer, criteria and the simulation's code (visible glow needs over 0.2 mA); currents unchanged.
