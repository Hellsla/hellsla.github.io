# Science review: exercise figures, batch 2 (16 drafts)

Result: 10 PASS, 6 FAIL. No figure or alt text reveals an answer, and no number is changed or invented.
All six FAILs are small drawing or alt-text errors. Coordinates are those of `figures.py`.
Judged from the four sheets, the 1280 px captures, `figures.py`, and the task data and solutions. The 360 px captures were not checked.

## FAIL

**fy1-4-L1-08** (`jousi`): the weight is not attached to the spring. The spring ends at y = 232 and the weight starts at y = 236, so a gap shows.
Fix: start the weight at `bot` (y = 232), or draw a hook between them. Keep the lower end of l at the end of the spring.

**fy2-1-L2-06** (`vesilaite`): the pump's suction pipe ends at y = 310, above the water surface of the lower basin (y = 320), so the pump cannot take in water.
Fix: extend the pipe to about y = 342 and give the pipes an edge line, because pipe and water have the same colour.
Also: the bottom line of the upper basin runs across the left pipe and closes the outlet. Start that pipe at about y = 60, like the right one.

**fy2-2-L3-02** (`voimala`): the alt text says "jäähdyttimen", but the figure says "lauhdutin". These are different devices. The alt also omits the steam path.
Fix, alt: "… Höyry kulkee reaktorista turbiiniin ja sieltä lauhduttimeen. Merivesi virtaa lauhduttimen läpi ja takaisin mereen."
Recommended: add a return arrow "vesi" from the condenser to the reactor. Now the steam circuit looks open.

**fy2-7-L3-04** (`talo`): the "yläpohja" arrow starts in the attic (y = 96) and crosses only the roof ridge. Yläpohja is the structure at the ceiling line (y = 150), so the figure points to the wrong part, and the alt ("yläpohjan läpi") does not match.
Fix: start the arrow inside the room (about y = 175) so that it crosses the ceiling line, and put the label beside that line.
Recommended:
- The district heating pipe ends under what looks like the front door. Move the door, or make the box a labelled "lämmönjakokeskus".
- Make the three heat arrows equally long. The window arrow is now the longest although the walls lose most.
- The pipe's loss arrow ends below the ground area (y = 354, ground to 348). Shorten it.

**fy3-5-L3-01** (`pumppu`): the drawn displacement s is impossible. The handle (x = 512) is taller than the bore and meets the cylinder's open end (x = 460) after 52 units, but s is 90 units.
Fix: end the cylinder walls at about x = 412, or lengthen the rod by at least 40 units.
Also:
- The nozzle is white, as if it held no air. Fill x = 72–110, y = 150–180 with the air colour.
- The alt says "käsi painaa", but no hand is drawn. Write "mäntää painetaan kohti suuaukkoa voimalla F".

**fy3-5-L3-02** (`joule`): the paddles are not attached to the shaft (gaps of 12 units on both sides), so the turning shaft would not move them.
Fix: make the blades touch the shaft (x = 131–171 and 179–219), or add cross-arms.
Also:
- The caption "siipipyörä vedessä" is cut at the bottom edge. Increase the figure height by about 12.
- The alt says h is "merkitty kysytyksi", but the figure only shows h. Write "Laskeutumiskorkeus on merkitty kirjaimella h".

## PASS

- **fy1-4-L1-02**: h runs from the bottom to the surface; no value is shown.
- **fy1-4-L3-03**: the points (1; 2), (4; 8), (4,5; 9) and (9; 18) are on y = 2,0x; the ratio 16 is not shown.
- **fy1-8-L3-05**: equal vessels and water amounts, as the task says; the controlled variables are not named.
- **fy2-4-L1-09**: flow and return directions are right; no heating value or loss is given.
- **fy3-2-L2-06**: 18 risers counted; 0,17 m marks one riser; the total height is not given. Optional: by the stairs' scale the student is only about 1,1 m tall; draw a larger figure.
- **fy3-3-L1-06**: closed cylinder and tight piston; neither "suljettu" nor "avoin" appears.
- **fy8-2-L2-08**: order of the parts is right; no lines or spectrum shown. Recommended: three arrows go in and one comes out, all orange, which can suggest that the gas absorbs most of the light or that the light has one colour. Draw equally many arrows on both sides in a neutral colour.
- **fy8-6-L2-05**: the LED is forward-biased (long line = positive terminal), A is in series and V is across the LED only, which matches the table's U.
- **fy8-8-L3-02**: levels are to scale (0,40 at 40 % of the height); no transitions drawn, so the answer is not revealed.
- **fy8-8-L2-07**: signal path is right; the peak has no channel number or energy. Optional: the alt's "monikanava-analysaattoriin" is in neither the figure nor the task; write "pulssit lajitellaan kanaviin".

## Korjaukset katselmoinnin jälkeen (työntekijä; ei uutta katselmointia)

Kuusi FAIL-kohtaa korjattiin `figures.py`:ssä: punnus kiinni jouseen; imuputki veden alle ja putkille reunat; lauhdutin
vaihtotekstissä ja paluuvesi; yläpohjan nuoli välipohjan läpi ja lämmönsiirrin talossa; männän matka mahdolliseksi ja
suuaukossa ilmaa; siivet kiinni akselissa, otsikko näkyviin ja vaihtoteksti. Lisäksi fy8-2-L2-08:n nuolet (kolme ja
kolme, neutraali väri) ja fy8-8-L2-07:n vaihtoteksti. Tekemättä suosituksista: fy2-7 lämpönuolten pituudet (ne ovat jo
samanpituisia ulkoseinällä ja yläpohjalla, ikkunalla 72 yksikköä) ja fy3-2 suurempi oppilashahmo.
