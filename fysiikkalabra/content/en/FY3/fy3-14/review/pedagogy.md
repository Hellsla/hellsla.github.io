VERDICT: PASS
CONTENT-HASH: f8ba304aa91721e9

## Blocking

## Polish
- inquiry.json (koe-1 `question`) — the numeric answer 26.6 is asked as "calculate", while the model answer to ennuste-1 already names 26.6 °C in its feedback. This is shown only after the student has committed and run the experiment, so it is not disclosure before action; still, consider dropping the number from that feedback so the experiment's question stays open.
- Simulation (extra-8, hot water) — the water is tinted greenish-olive at 39 °C. The colour carries the temperature, but the temperature is also written in text, so it is not colour alone. A plainer warm tint would read more naturally.
- Simulation (extra-4/5) — when the bars are rescaled to 0–250 kJ the water bar is very small (16.8 and 2.1 kJ). The value labels keep it readable.

## Checked
- Read the whole packet: lesson text, inquiry.json, exit ticket, sim-spec. The change is drawing code only, so the learning path, activities and exercises are unchanged from the previously passed form.
- Hash at start and end: f8ba304aa91721e9 (unchanged).
- Opened all eight 390 px extra captures (start, melting, all melted, ice left, cold ice at start, water freezing, all frozen, hot water) and the 1280 px final-state capture.
- The picture and bars agree with the readouts in every state: cubes shrink as ice melts, arrows show heat flow, and the faded bar part and dashed line show what the water cannot supply.
- The legend (releases, warming, melting) is by colour and by position and is labelled. Only labels and values are on the canvas; the explanations sit behind the closed boxes.
- At 390 px nothing is clipped and the bars and thermometers are legible. At 1280 px the sim and its readout are clear.
- The four end states (all melts, ice left, water partly freezes, all water freezes) are each visibly distinct in the pictures.
