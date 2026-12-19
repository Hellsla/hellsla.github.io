VERDICT: PASS
CONTENT-HASH: 8513f35e18e13a9c

## Blocking

## Polish
- inquiry.json `keskustelu` (not optional), `siirto`, the error item and the Finnish-nuclear-power theory make Sovella long for one hour, and Teoria is nine phone screens; consider making `keskustelu` or `virhe` optional.
- inquiry.json tarkistus-2: the answer 210 MeV differs from the lesson's 173 and 200 MeV; the solution should say plainly that the graph gives only a rough estimate (read-off uncertainty 0,1 MeV per nucleon is about 24 MeV). The Esimerkki "Järkevyys" stage calls 210 "lähellä" 173; say "samaa kokoluokkaa".
- exit-ticket.json: neither question tests the core idea (k = 1 and control by rods); swap one for "Mitä k = 1 tarkoittaa ja miten säätösauvat vaikuttavat siihen?".
- fuusio and massat figure aria-labels contain raw braces ("17{,}6", "236{,}0526"), which a screen reader reads out; "Siinä on myös tritiumydin" should be "Siellä".
- koe-1 asks only s = 0, 25 and 50 %; k = 1 at 25 % is given away by the round value, so suggest also trying 20 or 30 % to see that the neighbours are not "tasainen".

## Checked
- Path: prior (massavaje, 931,5 MeV) in `prior`; the hook asks the energy-source and control questions; the slot goals (fissio, fuusio, ydinvoima, Suomen voimalat, Onkalo, keskustelu) are all met; the opening 2,8 t answer comes after the student commits.
- Predictions: two arguable ones with `justify`, reveal after 3 rows; wrong-option feedback repairs the misconception with the model's specific values; both can be refuted by the sim (k = 1, 1,04^30 growth).
- Experiments vary one parameter, lock the rest (390 and 1280 captures), model values named as such; the simulation shows picture, graph, controls and readout, with long text behind closed boxes; the wide layout puts sim beside the experiments.
- Figures: the sidosenergia graph (tarkistus-2) is legible at 360 px and needed to answer; its aria-label gives the data without the 210 answer.
- Example: seven stages, symbols before numbers, unit conversion, sanity check. Error item distractors are real misconceptions (forgotten neutron, electrons, c²).
- Tarkistus-1 distractors are misconceptions; explain criteria are observable and match the prompts; the transfer task has three hints and real mistake values.
- Finnish is clear; terms follow the glossary; hard words explained at first use.
- Exercises not judged here.
