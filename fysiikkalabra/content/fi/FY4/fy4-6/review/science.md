VERDICT: FAIL
CONTENT-HASH: fbcb4e4c9ce2f11f

## Blocking
- inquiry.json, activity `aineisto` ("Mittaus jousivaa'alla"), solution step "Voimakuvio" — **B** — the step names the object "Palikka" but draws the row m = 1,00 kg, where the block has weights on it (the task: "He lisäävät palikan päälle punnuksia"). The four forces, with G = N = 9,81 N, are right only for the block and the weights taken as one body. For the block alone, G is smaller and the force of the weights pressing on it is missing. A student who chooses the object correctly would find the model diagram wrong. Fix the words, not the figure: "Palikka ja sen päällä olevat punnukset yhtenä suorakulmiona, $x$ vedon suuntaan ja $y$ ylös." Same change in every language version.

## Polish
- inquiry.json, same task — the table's m is not defined; "palikan ja punnusten yhteinen massa m" in the prompt would support the fix above.

## Checked
batch delta review: diagram rendered and its coordinates read: G from the centre, N from the surface, F right, F_μ left from the bottom corner, each pair equal (zero net force, constant velocity); the separate horizontal scale is stated in the figure and in its text alternative; 1,00 kg gives G = 9,81 N and F = 3,5 N as in the table; μ recomputed 0,347, 0,357, 0,347, 0,352, mean 0,350; equations match the diagram.
