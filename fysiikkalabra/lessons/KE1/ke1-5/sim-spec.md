# ke1-5 Jäähtymiskäyrä

Controls: salt 0-6 g per 100 g water (step 0,5, default 0), time 0-30 min (step 0,5, default 0), run/pause, reset,
speed (hidas 0,75, normaali 1,5, nopea 3 model minutes per second).
State: suola (g), aika (min), T (°C), tAlku (°C, where freezing starts), jaa (% of the water frozen), running.
Model: bath -20 °C, start 10 °C, heat flow proportional to the temperature difference, no supercooling, dilute solution
(NaCl gives two ions, ideal), salt stays in the liquid so the freezing temperature of the rest is -dT0/(1-f).
Particle picture: water circles freeze into the top, salt squares stay in the liquid; not to scale; moves only while
running. The canvas is a model, the readout gives T, the start of freezing and the frozen share.
