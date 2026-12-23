# B 952 / B 954: tehdyt muutokset (NYT = rivi '-', UUSI = rivi '+')

Kuvat: k7-ennen-jalkeen-{360,1280}.png, sauva-ennen-jalkeen-{360,1280}.png (sauva: kuva vaihdettu rutiinisivun korttiin näyttöä varten, koska pohja ei näy sivulla ennen katselmointia).

```diff
diff --git a/fysiikkalabra/assets/pics/fy7/fy7-rutiini-sauva.png b/fysiikkalabra/assets/pics/fy7/fy7-rutiini-sauva.png
diff --git a/fysiikkalabra/assets/sims/fy7/fy7-16/sim.js b/fysiikkalabra/assets/sims/fy7/fy7-16/sim.js
--- a/fysiikkalabra/assets/sims/fy7/fy7-16/sim.js
+++ b/fysiikkalabra/assets/sims/fy7/fy7-16/sim.js
-    readout.html(__('lukemat', { phi: tx(s.phi0, 3), e: tx(s.e0, 3), o: tx(s.osuus, 1) }));
+    let text = __('lukemat', { phi: tx(s.phi0, 3), e: tx(s.e0, 3), o: tx(s.osuus, 1) });
+    if (slR.elt.disabled) text = text.slice(0, text.lastIndexOf('<br>'));   // koe-1 locks R1 and asks for this share: the student works it out
+    readout.html(text);
diff --git a/fysiikkalabra/content/en/FY7/fy7-16/inquiry.json b/fysiikkalabra/content/en/FY7/fy7-16/inquiry.json
--- a/fysiikkalabra/content/en/FY7/fy7-16/inquiry.json
+++ b/fysiikkalabra/content/en/FY7/fy7-16/inquiry.json
-        },
-        {
-          "key": "osuus",
-          "label": "share (%)"
-        "solution": "**Given:** simulation readouts with a transmitter coil of radius $R_1 = 20\\,\\text{mm}$: $e_0 = 4.404\\,\\text{V}$ at a distance of $3\\,\\text{mm}$ and $e_0 = 0.8692\\,\\text{V}$ at a distance of $20\\,\\text{mm}$\n\n**Find:** the share of the voltage that is left, as a percentage\n\n**Principle:** The current in the transmitter coil stays the same, so the ratio of the voltages tells how much the flux through the receiver has decreased. The voltage is proportional to the flux, because $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ and $N_2$ and $f$ stay the same.\n\n**Formula:** share $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Conversions:** Not needed: both voltages are in volts, and the unit cancels.\n\n**Substitution:** share $= \\dfrac{0.8692\\,\\text{V}}{4.404\\,\\text{V}} \\cdot 100\\,\\% = 19.74\\,\\%$\n\n**Answer:** about $19.7
+        "solution": "**Given:** simulation readouts with a transmitter coil of radius $R_1 = 20\\,\\text{mm}$: $e_0 = 4.404\\,\\text{V}$ at a distance of $3\\,\\text{mm}$ and $e_0 = 0.8692\\,\\text{V}$ at a distance of $20\\,\\text{mm}$\n\n**Find:** the share of the voltage that is left, as a percentage\n\n**Principle:** The current in the transmitter coil stays the same, so the ratio of the voltages tells how much the flux through the receiver has decreased. The voltage is proportional to the flux, because $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ and $N_2$ and $f$ stay the same.\n\n**Formula:** share $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Conversions:** Not needed: both voltages are in volts, and the unit cancels.\n\n**Substitution:** share $= \\dfrac{0.8692\\,\\text{V}}{4.404\\,\\text{V}} \\cdot 100\\,\\% = 19.74\\,\\%$\n\n**Answer:** about $19.7
diff --git a/fysiikkalabra/content/en/FY7/fy7-2/inquiry.json b/fysiikkalabra/content/en/FY7/fy7-2/inquiry.json
--- a/fysiikkalabra/content/en/FY7/fy7-2/inquiry.json
+++ b/fysiikkalabra/content/en/FY7/fy7-2/inquiry.json
-    "explain why the magnetic force turns the path of a charged particle but does not change its speed.",
+    "explain how a magnetic field affects the motion of a charged particle and why.",
diff --git a/fysiikkalabra/content/en/FY7/koe/figures.json b/fysiikkalabra/content/en/FY7/koe/figures.json
--- a/fysiikkalabra/content/en/FY7/koe/figures.json
+++ b/fysiikkalabra/content/en/FY7/koe/figures.json
- "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen, huippuarvo on 17,5 volttia ja jakso 25 millisekuntia. Kuvassa on kaksi jaksoa ajanhetkestä nolla hetkeen 50 millisekuntia.": "Graph: voltage $e$ of a generator coil in volts as a function of time $t$ in milliseconds. The voltage is sinusoidal, its peak value is 17.5 volts and its period 25 milliseconds. The figure shows two periods, from the moment zero to 50 milliseconds.",
+ "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen. Se alkaa nollasta, saavuttaa 17,5 V hetkellä 6,25 ms, on nolla hetkellä 12,5 ms, saavuttaa −17,5 V hetkellä 18,75 ms ja on taas nolla hetkellä 25 ms. Sama jatkuu 50 ms:iin.": "Graph: voltage $e$ of a generator coil in volts as a function of time $t$ in milliseconds. The voltage is sinusoidal. It starts from zero, reaches 17.5 V at 6.25 ms, is zero at 12.5 ms, reaches −17.5 V at 18.75 ms and is zero again at 25 ms. It continues in the same way to 50 ms.",
diff --git a/fysiikkalabra/content/en/FY7/koe/tasks.json b/fysiikkalabra/content/en/FY7/koe/tasks.json
--- a/fysiikkalabra/content/en/FY7/koe/tasks.json
+++ b/fysiikkalabra/content/en/FY7/koe/tasks.json
-   "text": "Two horizontal conducting rails are $0.30\\,\\text{m}$ apart, and a resistor with resistance $0.60\\,\\Omega$ is connected to their left end. On the rails there is a conducting rod that slides to the right without friction at a constant speed of $2.5\\,\\text{m/s}$ and stays perpendicular to the rails all the time. A uniform magnetic field with magnetic flux density $0.40\\,\\text{T}$ points perpendicularly into the plane of the paper. The resistances of the rails and the rod are negligibly small compared with the resistor.",
+   "text": "Two parallel conducting rails lie in the plane of the paper $0.30\\,\\text{m}$ apart, one above the other. The rails run sideways, and a resistor with resistance $0.60\\,\\Omega$ is connected to their left end. On the rails there is a conducting rod that slides to the right without friction at a constant speed of $2.5\\,\\text{m/s}$ and stays perpendicular to the rails all the time. A uniform magnetic field with magnetic flux density $0.40\\,\\text{T}$ points perpendicularly into the plane of the paper. The resistances of the rails and the rod are negligibly small compared with the resistor.",
diff --git a/fysiikkalabra/content/en/FY7/rutiinit/fy7-r-sauva.json b/fysiikkalabra/content/en/FY7/rutiinit/fy7-r-sauva.json
--- a/fysiikkalabra/content/en/FY7/rutiinit/fy7-r-sauva.json
+++ b/fysiikkalabra/content/en/FY7/rutiinit/fy7-r-sauva.json
-   "kuva_alt": "A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A meter is connected between the rails, and the segment on the right marks their separation."
+   "kuva_alt": "A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A voltmeter is connected between the rails, and the segment l on the right marks their separation. On an electron in the rod the magnetic force points downwards and the electric force upwards. In the rod the electric field points from top to bottom; the upper end is positive and the lower end negative."
-   "kuva_alt": "A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A meter is connected between the rails, and the segment on the right marks their separation."
+   "kuva_alt": "A conducting rod moves to the right on two rails in a magnetic field pointing into the picture. A voltmeter is connected between the rails, and the segment l on the right marks their separation. On an electron in the rod the magnetic force points downwards and the electric force upwards. In the rod the electric field points from top to bottom; the upper end is positive and the lower end negative."
diff --git a/fysiikkalabra/content/en/FY7/sovella/tasks.json b/fysiikkalabra/content/en/FY7/sovella/tasks.json
--- a/fysiikkalabra/content/en/FY7/sovella/tasks.json
+++ b/fysiikkalabra/content/en/FY7/sovella/tasks.json
-            "value": 11.4,
+            "value": 12,
-            "tolerance": 0.03
+            "tolerance": 0.05
-              "detail": "$v_\\text{min} \\approx 3.2\\,\\text{m/s} \\approx 11\\,\\text{km/h}$"
+              "detail": "$v_\\text{min} \\approx 3.2\\,\\text{m/s} \\approx 12\\,\\text{km/h}$"
-      "text": "A mining company opens a new mine $25\\,\\text{km}$ from the nearest substation. The substation continuously feeds an electric power of $6.0\\,\\text{MW}$ into the line to the mine. Part of this power becomes heat in the transmission line, so the power received by the mine depends on the transmission loss.\n\nFrom the substation it is possible to build either a $20\\,\\text{kV}$ line straight to the mine or a $110\\,\\text{kV}$ line, at the end of which a transformer is built at the mine. The transformer steps the voltage down to $20\\,\\text{kV}$ for the mine's own network.\n\nIn both options the line has two aluminium conductors with a cross-sectional area of $150\\,\\text{mm}^2$. The resistivity of aluminium is $2.82 \\cdot 10^{-8}\\,\\Omega\\,\\text{m}$ and its density is $2700\\,\\text{kg/m}^3$.\n\nReal power lines are three-phase, but the simplified two-wire model i
+      "text": "A mining company opens a new mine $25\\,\\text{km}$ from the nearest substation. The substation continuously feeds an electric power of $6.0\\,\\text{MW}$ into the line to the mine. Part of this power is changed into internal energy in the transmission line, so the power received by the mine depends on the transmission loss.\n\nFrom the substation it is possible to build either a $20\\,\\text{kV}$ line straight to the mine or a $110\\,\\text{kV}$ line, at the end of which a transformer is built at the mine. The transformer steps the voltage down to $20\\,\\text{kV}$ for the mine's own network.\n\nIn both options the line has two aluminium conductors with a cross-sectional area of $150\\,\\text{mm}^2$. The resistivity of aluminium is $2.82 \\cdot 10^{-8}\\,\\Omega\\,\\text{m}$ and its density is $2700\\,\\text{kg/m}^3$.\n\nReal power lines are three-phase, but the simplifi
-          "text": "How much power is converted into heat in the line if the $20\\,\\text{kV}$ line is used? What percentage of the power fed into the line is that?",
+          "text": "How much power is changed into internal energy in the line if the $20\\,\\text{kV}$ line is used? What percentage of the power fed into the line is that?",
-          "text": "The film of the protective window is designed so that the window reflects as little as possible at the wavelength of the peak of the spectrum, $2.0\\,\\mu\\text{m}$, when the light arrives perpendicularly. How thick is the thinnest film that works in this way? An installer notices that greenish light is reflected from the window in daylight and suspects that the film is wrong. Evaluate the suspicion.",
+          "text": "The film of the protective window is designed so that the window reflects as little as possible at the wavelength of the peak of the slab's spectrum (part a), when the light arrives perpendicularly. How thick is the thinnest film that works in this way? An installer notices that greenish light is reflected from the window in daylight and suspects that the film is wrong. Evaluate the suspicion.",
diff --git a/fysiikkalabra/content/fi-easy/FY7/fy7-16/inquiry.json b/fysiikkalabra/content/fi-easy/FY7/fy7-16/inquiry.json
--- a/fysiikkalabra/content/fi-easy/FY7/fy7-16/inquiry.json
+++ b/fysiikkalabra/content/fi-easy/FY7/fy7-16/inquiry.json
-        },
-        {
-          "key": "osuus",
-          "label": "osuus (%)"
-        "solution": "**Annettu:** simulaation lukemat lähetinkäämin säteellä $R_1 = 20\\,\\text{mm}$: $e_0 = 4{,}404\\,\\text{V}$ etäisyydellä $3\\,\\text{mm}$ ja $e_0 = 0{,}8692\\,\\text{V}$ etäisyydellä $20\\,\\text{mm}$\n\n**Kysytty:** jäljellä oleva osuus jännitteestä prosentteina\n\n**Periaate:** Lähetinkäämin virta pysyy samana, joten jännitteiden suhde kertoo, kuinka paljon vuo vastaanottimen läpi on pienentynyt. Jännite on verrannollinen vuohon, koska $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ ja $N_2$ ja $f$ pysyvät samoina.\n\n**Kaava:** osuus $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Muunnokset:** Ei tarvita: kumpikin jännite on voltteina, ja yksikkö supistuu.\n\n**Sijoitus:** osuus $= \\dfrac{0{,}8692\\,\\text{V}}{4{,}404\\,\\text{V}} \\cdot 100\\,\\% = 19{,}74\\,\\%$\n\n**Vastaus:** noin $19{,}7\\,\\%$ eli noin viideso
+        "solution": "**Annettu:** simulaation lukemat lähetinkäämin säteellä $R_1 = 20\\,\\text{mm}$: $e_0 = 4{,}404\\,\\text{V}$ etäisyydellä $3\\,\\text{mm}$ ja $e_0 = 0{,}8692\\,\\text{V}$ etäisyydellä $20\\,\\text{mm}$\n\n**Kysytty:** jäljellä oleva osuus jännitteestä prosentteina\n\n**Periaate:** Lähetinkäämin virta pysyy samana, joten jännitteiden suhde kertoo, kuinka paljon vuo vastaanottimen läpi on pienentynyt. Jännite on verrannollinen vuohon, koska $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ ja $N_2$ ja $f$ pysyvät samoina.\n\n**Kaava:** osuus $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Muunnokset:** Ei tarvita: kumpikin jännite on voltteina, ja yksikkö supistuu.\n\n**Sijoitus:** osuus $= \\dfrac{0{,}8692\\,\\text{V}}{4{,}404\\,\\text{V}} \\cdot 100\\,\\% = 19{,}74\\,\\%$\n\n**Vastaus:** noin $19{,}7\\,\\%$ eli noin viideso
diff --git a/fysiikkalabra/content/fi-easy/FY7/fy7-2/inquiry.json b/fysiikkalabra/content/fi-easy/FY7/fy7-2/inquiry.json
--- a/fysiikkalabra/content/fi-easy/FY7/fy7-2/inquiry.json
+++ b/fysiikkalabra/content/fi-easy/FY7/fy7-2/inquiry.json
-    "selittämään, miksi magneettinen voima kääntää varatun hiukkasen rataa mutta ei muuta sen vauhtia.",
+    "selittämään, miten magneettikenttä vaikuttaa varatun hiukkasen liikkeeseen. Selität myös, miksi.",
diff --git a/fysiikkalabra/content/fi-easy/FY7/koe/figures.json b/fysiikkalabra/content/fi-easy/FY7/koe/figures.json
--- a/fysiikkalabra/content/fi-easy/FY7/koe/figures.json
+++ b/fysiikkalabra/content/fi-easy/FY7/koe/figures.json
- "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen, huippuarvo on 17,5 volttia ja jakso 25 millisekuntia. Kuvassa on kaksi jaksoa ajanhetkestä nolla hetkeen 50 millisekuntia.": "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen. Huippuarvo on 17,5 volttia ja jakso on 25 millisekuntia. Kuvassa on kaksi jaksoa ajanhetkestä nolla hetkeen 50 millisekuntia.",
+ "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen. Se alkaa nollasta, saavuttaa 17,5 V hetkellä 6,25 ms, on nolla hetkellä 12,5 ms, saavuttaa −17,5 V hetkellä 18,75 ms ja on taas nolla hetkellä 25 ms. Sama jatkuu 50 ms:iin.": "Kuvaaja: generaattorin käämin jännite $e$ voltteina ajan $t$ funktiona millisekunteina. Jännite on sinimuotoinen. Huippuarvo on 17,5 volttia ja jakso on 25 millisekuntia. Kuvassa on kaksi jaksoa ajanhetkestä nolla hetkeen 50 millisekuntia.",
diff --git a/fysiikkalabra/content/fi-easy/FY7/koe/tasks.json b/fysiikkalabra/content/fi-easy/FY7/koe/tasks.json
--- a/fysiikkalabra/content/fi-easy/FY7/koe/tasks.json
+++ b/fysiikkalabra/content/fi-easy/FY7/koe/tasks.json
-   "text": "Kaksi vaakasuoraa johdekiskoa on $0{,}30\\,\\text{m}$:n päässä toisistaan. Kiskojen vasempaan päähän on kytketty vastus, jonka resistanssi on $0{,}60\\,\\Omega$. Kiskojen päällä on johdesauva. Se liukuu kitkatta oikealle vakionopeudella $2{,}5\\,\\text{m/s}$. Sauva pysyy koko ajan kohtisuorassa kiskoja vastaan. Tasainen magneettikenttä osoittaa kohtisuoraan paperin tasoon sisään. Kentän magneettivuon tiheys on $0{,}40\\,\\text{T}$. Kiskojen ja sauvan resistanssit ovat niin pieniä vastukseen verrattuna, ettei niillä ole merkitystä.",
+   "text": "Kaksi yhdensuuntaista johdekiskoa on paperin tasossa $0{,}30\\,\\text{m}$:n päässä toisistaan, toinen ylempänä ja toinen alempana. Kiskot kulkevat sivusuunnassa. Kiskojen vasempaan päähän on kytketty vastus, jonka resistanssi on $0{,}60\\,\\Omega$. Kiskojen päällä on johdesauva. Se liukuu kitkatta oikealle vakionopeudella $2{,}5\\,\\text{m/s}$. Sauva pysyy koko ajan kohtisuorassa kiskoja vastaan. Tasainen magneettikenttä osoittaa kohtisuoraan paperin tasoon sisään. Kentän magneettivuon tiheys on $0{,}40\\,\\text{T}$. Kiskojen ja sauvan resistanssit ovat niin pieniä vastukseen verrattuna, ettei niillä ole merkitystä.",
diff --git a/fysiikkalabra/content/fi-easy/FY7/rutiinit/fy7-r-sauva.json b/fysiikkalabra/content/fi-easy/FY7/rutiinit/fy7-r-sauva.json
--- a/fysiikkalabra/content/fi-easy/FY7/rutiinit/fy7-r-sauva.json
+++ b/fysiikkalabra/content/fi-easy/FY7/rutiinit/fy7-r-sauva.json
-   "kuva_alt": "Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on mittari. Oikea viiva näyttää kiskojen välin."
+   "kuva_alt": "Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on jännitemittari. Oikealla oleva jana l näyttää kiskojen välin. Sauvassa on elektroni. Magneettinen voima osoittaa alaspäin ja sähköinen voima ylöspäin. Sähkökenttä osoittaa ylhäältä alas. Sauvan yläpää on positiivinen ja alapää negatiivinen."
-   "kuva_alt": "Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on mittari. Oikea viiva näyttää kiskojen välin."
+   "kuva_alt": "Sauva liikkuu oikealle kahden kiskon päällä. Magneettikenttä osoittaa kuvaan sisään. Kiskojen välissä on jännitemittari. Oikealla oleva jana l näyttää kiskojen välin. Sauvassa on elektroni. Magneettinen voima osoittaa alaspäin ja sähköinen voima ylöspäin. Sähkökenttä osoittaa ylhäältä alas. Sauvan yläpää on positiivinen ja alapää negatiivinen."
diff --git a/fysiikkalabra/content/fi-easy/FY7/sovella/tasks.json b/fysiikkalabra/content/fi-easy/FY7/sovella/tasks.json
--- a/fysiikkalabra/content/fi-easy/FY7/sovella/tasks.json
+++ b/fysiikkalabra/content/fi-easy/FY7/sovella/tasks.json
-            "value": 11.4,
+            "value": 12,
-            "tolerance": 0.03
+            "tolerance": 0.05
-              "detail": "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 11\\,\\text{km/h}$"
+              "detail": "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 12\\,\\text{km/h}$"
-          "text": "Suojaikkunan kalvo on suunniteltu niin, että ikkuna heijastaa mahdollisimman vähän spektrin huipun aallonpituudella $2{,}0\\,\\mu\\text{m}$, kun valo tulee kohtisuoraan. Kuinka paksu on ohuin kalvo, joka toimii näin? Asentaja huomaa, että ikkunasta heijastuu päivänvalossa vihertävää valoa. Hän epäilee, että kalvo on väärä. Arvioi epäilyä.",
+          "text": "Suojaikkunan kalvo on suunniteltu niin, että ikkuna heijastaa mahdollisimman vähän levyn spektrin huipun aallonpituudella (a-kohta), kun valo tulee kohtisuoraan. Kuinka paksu on ohuin kalvo, joka toimii näin? Asentaja huomaa, että ikkunasta heijastuu päivänvalossa vihertävää valoa. Hän epäilee, että kalvo on väärä. Arvioi epäilyä.",
diff --git a/fysiikkalabra/content/fi/FY7/fy7-16/inquiry.json b/fysiikkalabra/content/fi/FY7/fy7-16/inquiry.json
--- a/fysiikkalabra/content/fi/FY7/fy7-16/inquiry.json
+++ b/fysiikkalabra/content/fi/FY7/fy7-16/inquiry.json
-        },
-        {
-          "key": "osuus",
-          "label": "osuus (%)"
-        "solution": "**Annettu:** simulaation lukemat lähetinkäämin säteellä $R_1 = 20\\,\\text{mm}$: $e_0 = 4{,}404\\,\\text{V}$ etäisyydellä $3\\,\\text{mm}$ ja $e_0 = 0{,}8692\\,\\text{V}$ etäisyydellä $20\\,\\text{mm}$\n\n**Kysytty:** jäljellä oleva osuus jännitteestä prosentteina\n\n**Periaate:** Lähetinkäämin virta pysyy samana, joten jännitteiden suhde kertoo, kuinka paljon vuo vastaanottimen läpi on pienentynyt. Jännite on verrannollinen vuohon, koska $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ ja $N_2$ ja $f$ pysyvät samoina.\n\n**Kaava:** osuus $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Muunnokset:** Ei tarvita: kumpikin jännite on voltteina, ja yksikkö supistuu.\n\n**Sijoitus:** osuus $= \\dfrac{0{,}8692\\,\\text{V}}{4{,}404\\,\\text{V}} \\cdot 100\\,\\% = 19{,}74\\,\\%$\n\n**Vastaus:** noin $19{,}7\\,\\%$ eli noin viideso
+        "solution": "**Annettu:** simulaation lukemat lähetinkäämin säteellä $R_1 = 20\\,\\text{mm}$: $e_0 = 4{,}404\\,\\text{V}$ etäisyydellä $3\\,\\text{mm}$ ja $e_0 = 0{,}8692\\,\\text{V}$ etäisyydellä $20\\,\\text{mm}$\n\n**Kysytty:** jäljellä oleva osuus jännitteestä prosentteina\n\n**Periaate:** Lähetinkäämin virta pysyy samana, joten jännitteiden suhde kertoo, kuinka paljon vuo vastaanottimen läpi on pienentynyt. Jännite on verrannollinen vuohon, koska $e_0 = N_2 \\cdot 2\\pi f \\cdot \\Phi_0$ ja $N_2$ ja $f$ pysyvät samoina.\n\n**Kaava:** osuus $= \\dfrac{e_0(20\\,\\text{mm})}{e_0(3\\,\\text{mm})} \\cdot 100\\,\\%$\n\n**Muunnokset:** Ei tarvita: kumpikin jännite on voltteina, ja yksikkö supistuu.\n\n**Sijoitus:** osuus $= \\dfrac{0{,}8692\\,\\text{V}}{4{,}404\\,\\text{V}} \\cdot 100\\,\\% = 19{,}74\\,\\%$\n\n**Vastaus:** noin $19{,}7\\,\\%$ eli noin viideso
diff --git a/fysiikkalabra/content/fi/FY7/fy7-2/inquiry.json b/fysiikkalabra/content/fi/FY7/fy7-2/inquiry.json
--- a/fysiikkalabra/content/fi/FY7/fy7-2/inquiry.json
+++ b/fysiikkalabra/content/fi/FY7/fy7-2/inquiry.json
-    "selittämään, miksi magneettinen voima kääntää varatun hiukkasen rataa mutta ei muuta sen vauhtia.",
+    "selittämään, miten magneettikenttä vaikuttaa varatun hiukkasen liikkeeseen ja miksi.",
diff --git a/fysiikkalabra/content/fi/FY7/koe/tasks.json b/fysiikkalabra/content/fi/FY7/koe/tasks.json
--- a/fysiikkalabra/content/fi/FY7/koe/tasks.json
+++ b/fysiikkalabra/content/fi/FY7/koe/tasks.json
-   "text": "Kaksi vaakasuoraa johdekiskoa on $0{,}30\\,\\text{m}$:n päässä toisistaan, ja niiden vasempaan päähän on kytketty vastus, jonka resistanssi on $0{,}60\\,\\Omega$. Kiskojen päällä on johdesauva, joka liukuu kitkatta oikealle vakionopeudella $2{,}5\\,\\text{m/s}$ ja pysyy koko ajan kohtisuorassa kiskoja vastaan. Homogeeninen magneettikenttä, jonka magneettivuon tiheys on $0{,}40\\,\\text{T}$, osoittaa kohtisuoraan paperin tasoon sisään. Kiskojen ja sauvan resistanssit ovat vastukseen verrattuna merkityksettömän pieniä.",
+   "text": "Kaksi yhdensuuntaista johdekiskoa on paperin tasossa $0{,}30\\,\\text{m}$:n päässä toisistaan, toinen ylempänä ja toinen alempana. Kiskot kulkevat sivusuunnassa, ja niiden vasempaan päähän on kytketty vastus, jonka resistanssi on $0{,}60\\,\\Omega$. Kiskojen päällä on johdesauva, joka liukuu kitkatta oikealle vakionopeudella $2{,}5\\,\\text{m/s}$ ja pysyy koko ajan kohtisuorassa kiskoja vastaan. Homogeeninen magneettikenttä, jonka magneettivuon tiheys on $0{,}40\\,\\text{T}$, osoittaa kohtisuoraan paperin tasoon sisään. Kiskojen ja sauvan resistanssit ovat vastukseen verrattuna merkityksettömän pieniä.",
diff --git a/fysiikkalabra/content/fi/FY7/rutiinit/fy7-r-sauva.json b/fysiikkalabra/content/fi/FY7/rutiinit/fy7-r-sauva.json
--- a/fysiikkalabra/content/fi/FY7/rutiinit/fy7-r-sauva.json
+++ b/fysiikkalabra/content/fi/FY7/rutiinit/fy7-r-sauva.json
-   "kuva_alt": "Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty mittari, ja oikealla oleva jana merkitsee kiskojen väliä."
+   "kuva_alt": "Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty jännitemittari, ja oikealla oleva jana l merkitsee kiskojen väliä. Sauvan elektroniin magneettinen voima osoittaa alaspäin ja sähköinen voima ylöspäin. Sähkökenttä osoittaa sauvassa ylhäältä alas; yläpää on positiivinen ja alapää negatiivinen."
-   "kuva_alt": "Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty mittari, ja oikealla oleva jana merkitsee kiskojen väliä."
+   "kuva_alt": "Johdinsauva liikkuu oikealle kahden kiskon päällä magneettikentässä, joka osoittaa kuvaan sisään. Kiskojen väliin on kytketty jännitemittari, ja oikealla oleva jana l merkitsee kiskojen väliä. Sauvan elektroniin magneettinen voima osoittaa alaspäin ja sähköinen voima ylöspäin. Sähkökenttä osoittaa sauvassa ylhäältä alas; yläpää on positiivinen ja alapää negatiivinen."
diff --git a/fysiikkalabra/content/fi/FY7/sovella/tasks.json b/fysiikkalabra/content/fi/FY7/sovella/tasks.json
--- a/fysiikkalabra/content/fi/FY7/sovella/tasks.json
+++ b/fysiikkalabra/content/fi/FY7/sovella/tasks.json
-            "value": 11.4,
+            "value": 12,
-            "tolerance": 0.03
+            "tolerance": 0.05
-              "detail": "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 11\\,\\text{km/h}$"
+              "detail": "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 12\\,\\text{km/h}$"
-          "text": "Suojaikkunan kalvo on suunniteltu niin, että ikkuna heijastaa mahdollisimman vähän spektrin huipun aallonpituudella $2{,}0\\,\\mu\\text{m}$, kun valo tulee kohtisuoraan. Kuinka paksu on ohuin kalvo, joka toimii näin? Asentaja huomaa, että ikkunasta heijastuu päivänvalossa vihertävää valoa, ja epäilee kalvon olevan väärä. Arvioi epäilyä.",
+          "text": "Suojaikkunan kalvo on suunniteltu niin, että ikkuna heijastaa mahdollisimman vähän levyn spektrin huipun aallonpituudella (a-kohta), kun valo tulee kohtisuoraan. Kuinka paksu on ohuin kalvo, joka toimii näin? Asentaja huomaa, että ikkunasta heijastuu päivänvalossa vihertävää valoa, ja epäilee kalvon olevan väärä. Arvioi epäilyä.",
diff --git a/fysiikkalabra/lessons/FY7/koe/figures.py b/fysiikkalabra/lessons/FY7/koe/figures.py
--- a/fysiikkalabra/lessons/FY7/koe/figures.py
+++ b/fysiikkalabra/lessons/FY7/koe/figures.py
-            "Jännite on sinimuotoinen, huippuarvo on 17,5 volttia ja jakso 25 millisekuntia. Kuvassa on kaksi jaksoa ajanhetkestä nolla hetkeen 50 millisekuntia.")
+            "Jännite on sinimuotoinen. Se alkaa nollasta, saavuttaa 17,5 V hetkellä 6,25 ms, on nolla hetkellä 12,5 ms, saavuttaa −17,5 V hetkellä 18,75 ms ja on taas nolla hetkellä 25 ms. Sama jatkuu 50 ms:iin.")
-    f.tex(ax.X(2.0) + 10, ax.Y(S7 * 2.0) - 22, r"(2{,}0;\ 550)", "start", INK, bg=True)
+    f.tex(ax.X(2.0) + 10, ax.Y(S7 * 2.0) + 14, r"(2{,}0;\ 550)", "start", INK, bg=True)
diff --git a/fysiikkalabra/content/en/FY7/koe/solutions.md b/fysiikkalabra/content/en/FY7/koe/solutions.md
--- a/fysiikkalabra/content/en/FY7/koe/solutions.md
+++ b/fysiikkalabra/content/en/FY7/koe/solutions.md
-**Justification:** The field caused by one conductor at the location of the other is $B = \tfrac{\mu_0 I_1}{2\pi r}$, and the force per unit length is $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. The force is directly proportional to the current $I_1$ and inversely proportional to the distance $r$ (not to its square), so a doubled current and a doubled distance cancel each other: the force stays $F$.
+**Justification:** A conductor carrying the current $I_1$ causes, at the location of the other conductor (current $I_2$) at the distance $r$, the field $B = \tfrac{\mu_0 I_1}{2\pi r}$, and the force per unit length is $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. The force is directly proportional to the current $I_1$ and inversely proportional to the distance $r$ (not to its square), so a doubled current and a doubled distance cancel each other: the force stays $F$.
-Plastic is an insulator, so no eddy currents arise in it and the magnet falls almost freely. Copper is not ferromagnetic: the magnet does not attract it, and the air resistance is the same in both tubes. The magnet does not become charged either.
+Plastic is an insulator, so no eddy currents arise in it and the magnet falls almost freely. Copper is not ferromagnetic: the magnet does not attract it. The air resistance on a slowly falling magnet is small, so it does not explain the difference. The magnet does not become charged either.
-**Reasonableness:** The value is close to the known $1.76 \cdot 10^{11}\,\text{C/kg}$. The unit $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ is the same as $\text{C/kg}$. A path radius of $\approx 6\,\text{cm}$ at the voltage $240\,\text{V}$ is a usual laboratory size.
+**Reasonableness:** The value is close to the known $1.76 \cdot 10^{11}\,\text{C/kg}$. The unit $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ is the same as $\text{C/kg}$. A path radius of about $6.6\,\text{cm}$ at the voltage $240\,\text{V}$ is a usual laboratory size.
-**Principle:** The condition for a maximum is that the path difference $d\sin\theta = k\lambda$ is a whole number of wavelengths, and the direction angle depends on the wavelength.
+**Principle:** A maximum arises when the path difference $d\sin\theta$ is a whole number of wavelengths, $d\sin\theta = k\lambda$, and the direction angle depends on the wavelength.
-  <foreignObject x="230" y="215.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2.0;\ 550)$</span></div></foreignObject>
+  <foreignObject x="230" y="251.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2.0;\ 550)$</span></div></foreignObject>
diff --git a/fysiikkalabra/content/en/FY7/sovella/solutions.md b/fysiikkalabra/content/en/FY7/sovella/solutions.md
--- a/fysiikkalabra/content/en/FY7/sovella/solutions.md
+++ b/fysiikkalabra/content/en/FY7/sovella/solutions.md
+
-**Answer:** $B \approx 0.207\,\text{T}$ and $\Delta x \approx 7.2\,\text{cm}$: the boron-10 ions would hit the wall about $7\,\text{cm}$ closer to the point of entry of the ions than the slit. The field has three significant figures like the data; the distance is the difference of two almost equal numbers, so it is left with two.
+**Answer:** The field must be $B \approx 0.207\,\text{T}$ and $\Delta x \approx 7.2\,\text{cm}$: the boron-10 ions would hit the wall about $7\,\text{cm}$ closer to the point of entry of the ions than the slit. The field has three significant figures like the data; the distance is the difference of two almost equal numbers, so it is left with two.
-**Answer:** $f \approx 33\,\text{Hz}$ and $U \approx 9.9\,\text{V}$, two significant figures like the values read from the graph.
+**Answer:** The frequency is $f \approx 33\,\text{Hz}$ and the effective voltage $U \approx 9.9\,\text{V}$, two significant figures like the values read from the graph.
-**Answer:** $v_\text{min} \approx 3.2\,\text{m/s} \approx 11\,\text{km/h}$, two significant figures like the data.
+The exact limit is $11.4\,\text{km/h}$; $11\,\text{km/h}$ is not enough, so the value is rounded up.
+**Answer:** $v_\text{min} \approx 3.2\,\text{m/s} \approx 12\,\text{km/h}$, two significant figures like the data.
-- The answers to parts b and c can be given in metres per second; in part c, $11$–$12\,\text{km/h}$ is accepted. Earns the tick *I wrote the unit in the …* in both parts.
+- The answers to parts b and c can be given in metres per second; in part c, $11.4$–$12\,\text{km/h}$ is accepted. Earns the tick *I wrote the unit in the …* in both parts.
-The transmitted power is the product of the voltage and the current, so the current is the power divided by the voltage. The power converted into heat in the resistance of the line is the product of the resistance and the square of the current.
+The transmitted power is the product of the voltage and the current, so the current is the power divided by the voltage. The power changed into internal energy in the resistance of the line is the product of the resistance and the square of the current.
-**Answer:** $P_\text{h} \approx 850\,\text{kW}$, that is, about $14\,\%$ of the power fed into the line, two significant figures like the power and the voltage.
+**Answer:** The power loss is $P_\text{h} \approx 850\,\text{kW}$, that is, about $14\,\%$ of the power fed into the line, two significant figures like the power and the voltage.
-**Answer:** $P_\text{h} \approx 28\,\text{kW}$, that is, about $0.5\,\%$, two significant figures like the power.
+**Answer:** The power loss is $P_\text{h} \approx 28\,\text{kW}$, that is, about $0.5\,\%$, two significant figures like the power.
-**Answer:** $U_\text{mine} \approx 17.2\,\text{kV}$, which is about $14\,\%$ below the rated value. It is not acceptable, because the deviation is more than $10\,\%$. Three significant figures, so that the deviation can be compared with the limit.
+**Answer:** The mine is left with the voltage $U_\text{mine} \approx 17.2\,\text{kV}$, which is about $14\,\%$ below the rated value. It is not acceptable, because the deviation is more than $10\,\%$. Three significant figures, so that the deviation can be compared with the limit.
-**Answer:** $T \approx 1450\,\text{K}$, that is, $t \approx 1180\,{}^\circ\text{C}$, three significant figures because the peak is on a grid line; the effect of the reading accuracy is estimated in part d.
+**Answer:** The temperature of the slab is $T \approx 1450\,\text{K}$, that is, $t \approx 1180\,{}^\circ\text{C}$, three significant figures because the peak is on a grid line; the effect of the reading accuracy is estimated in part d.
-**Answer:** $\alpha_\text{r} \approx 80.4^\circ$ and $\theta \approx 13.8^\circ$, three significant figures like the refractive indices.
+**Answer:** The critical angle is $\alpha_\text{r} \approx 80.4^\circ$ and the largest angle of incidence $\theta \approx 13.8^\circ$, three significant figures like the refractive indices.
-**Given:** refractive index of the film $n = 1.38$, of the glass $1.50$, of air $1.00$ and wavelength $\lambda = 2.0\,\mu\text{m}$; the light arrives perpendicularly
+**Given:** refractive index of the film $n = 1.38$, of the glass $1.50$, of air $1.00$ and wavelength $\lambda = 2.0\,\mu\text{m}$ from part a; the light arrives perpendicularly
-**Answer:** $d \approx 1.67\,\mu\text{m}$, so the grating has about $600$ lines per millimetre, three significant figures like the point read from the graph.
+**Answer:** The grating constant is $d \approx 1.67\,\mu\text{m}$, so the grating has about $600$ lines per millimetre, three significant figures like the point read from the graph.
diff --git a/fysiikkalabra/content/fi-easy/FY7/koe/solutions.md b/fysiikkalabra/content/fi-easy/FY7/koe/solutions.md
--- a/fysiikkalabra/content/fi-easy/FY7/koe/solutions.md
+++ b/fysiikkalabra/content/fi-easy/FY7/koe/solutions.md
-**Perustelu:** Johdin aiheuttaa toisen johtimen kohdalle kentän $B = \tfrac{\mu_0 I_1}{2\pi r}$. Voima johtimen pituusyksikköä kohti on $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. Voima on suoraan verrannollinen virtaan $I_1$ ja kääntäen verrannollinen etäisyyteen $r$. Etäisyyden neliöstä se ei riipu. Kaksinkertainen virta ja kaksinkertainen etäisyys kumoavat siis toisensa. Voima pysyy arvossa $F$.
+**Perustelu:** Johdin, jossa kulkee virta $I_1$, aiheuttaa etäisyydellä $r$ olevan toisen johtimen (virta $I_2$) kohdalle kentän $B = \tfrac{\mu_0 I_1}{2\pi r}$. Voima johtimen pituusyksikköä kohti on $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. Voima on suoraan verrannollinen virtaan $I_1$ ja kääntäen verrannollinen etäisyyteen $r$. Etäisyyden neliöstä se ei riipu. Kaksinkertainen virta ja kaksinkertainen etäisyys kumoavat siis toisensa. Voima pysyy arvossa $F$.
-Muovi on eriste, joten siinä ei synny pyörrevirtoja. Magneetti putoaa siinä lähes vapaasti. Kupari ei ole ferromagneettista, joten magneetti ei vedä sitä puoleensa. Ilmanvastus on kummassakin putkessa sama. Magneetti ei myöskään varaudu.
+Muovi on eriste, joten siinä ei synny pyörrevirtoja. Magneetti putoaa siinä lähes vapaasti. Kupari ei ole ferromagneettista, joten magneetti ei vedä sitä puoleensa. Hitaasti putoavaan magneettiin vaikuttava ilmanvastus on pieni, joten se ei selitä eroa. Magneetti ei myöskään varaudu.
-**Järkevyys:** Arvo on lähellä tunnettua arvoa $1{,}76 \cdot 10^{11}\,\text{C/kg}$. Yksikkö $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ on sama kuin $\text{C/kg}$. Ratasäde on $\approx 6\,\text{cm}$, kun jännite on $240\,\text{V}$. Se on tavallinen koko laboratoriossa.
+**Järkevyys:** Arvo on lähellä tunnettua arvoa $1{,}76 \cdot 10^{11}\,\text{C/kg}$. Yksikkö $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ on sama kuin $\text{C/kg}$. Ratasäde on noin $6{,}6\,\text{cm}$, kun jännite on $240\,\text{V}$. Se on tavallinen koko laboratoriossa.
-**Periaate:** Maksimi syntyy, kun matkaero $d\sin\theta = k\lambda$ on kokonaisluku aallonpituuksia. Suuntakulma riippuu aallonpituudesta.
+**Periaate:** Maksimi syntyy, kun matkaero $d\sin\theta$ on kokonaisluku aallonpituuksia, $d\sin\theta = k\lambda$. Suuntakulma riippuu aallonpituudesta.
-**Mallivastaus:** Malli oletti, että siirto on tasavirtamainen ja että teho, jännite ja kaapelin resistanssi ovat vakioita. Oikeasti tuotanto vaihtelee tuulen mukaan. Häviö riippuu virran neliöstä, joten pieni teho vähentää häviöitä enemmän kuin tasaisesti. Kaapelin resistanssi kasvaa lämpötilan mukana. Kolmivaiheisessa vaihtovirrassa tehokerroin ja kapasitiivisuus vaikuttavat tulokseen. Muuntajillakin on omat häviönsä (noin $0{,}5\,\%$), joita ei otettu huomioon. Sähkön hinta voi muuttua. Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja vaihtoehdossa B alle prosentin.
+**Mallivastaus:** Malli oletti, että siirto on tasavirtamainen ja että teho, jännite ja kaapelin resistanssi ovat vakioita. Oikeasti tuotanto vaihtelee tuulen mukaan. Häviö riippuu virran neliöstä. Kun teho pienenee samalla jännitteellä, häviö pienenee suhteessa vielä enemmän: puolella teholla häviö on vain neljäsosa. Kaapelin resistanssi kasvaa lämpötilan mukana. Kolmivaiheisessa vaihtovirrassa tehokerroin ja kapasitiivisuus vaikuttavat tulokseen. Muuntajillakin on omat häviönsä (noin $0{,}5\,\%$), joita ei otettu huomioon. Sähkön hinta voi muuttua. Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja vaihtoehdossa B alle prosentin.
-  <foreignObject x="230" y="215.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2{,}0;\ 550)$</span></div></foreignObject>
+  <foreignObject x="230" y="251.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2{,}0;\ 550)$</span></div></foreignObject>
diff --git a/fysiikkalabra/content/fi-easy/FY7/sovella/solutions.md b/fysiikkalabra/content/fi-easy/FY7/sovella/solutions.md
--- a/fysiikkalabra/content/fi-easy/FY7/sovella/solutions.md
+++ b/fysiikkalabra/content/fi-easy/FY7/sovella/solutions.md
+
-**Vastaus:** $B \approx 0{,}207\,\text{T}$ ja $\Delta x \approx 7{,}2\,\text{cm}$. Boori-10-ionit osuisivat seinään noin $7\,\text{cm}$ lähemmäs tulokohtaa kuin rako. Kentässä on kolme merkitsevää numeroa, kuten lähtötiedoissa. Etäisyys on kahden lähes yhtä suuren luvun erotus, joten siinä on kaksi merkitsevää numeroa.
+**Vastaus:** Kentän on oltava $B \approx 0{,}207\,\text{T}$ ja $\Delta x \approx 7{,}2\,\text{cm}$. Boori-10-ionit osuisivat seinään noin $7\,\text{cm}$ lähemmäs tulokohtaa kuin rako. Kentässä on kolme merkitsevää numeroa, kuten lähtötiedoissa. Etäisyys on kahden lähes yhtä suuren luvun erotus, joten siinä on kaksi merkitsevää numeroa.
-**Vastaus:** $f \approx 33\,\text{Hz}$ ja $U \approx 9{,}9\,\text{V}$. Vastauksissa on kaksi merkitsevää numeroa, kuten kuvaajalta luetuissa arvoissa.
+**Vastaus:** Taajuus on $f \approx 33\,\text{Hz}$ ja tehollinen jännite $U \approx 9{,}9\,\text{V}$. Vastauksissa on kaksi merkitsevää numeroa, kuten kuvaajalta luetuissa arvoissa.
-**Vastaus:** $v_\text{min} \approx 3{,}2\,\text{m/s} \approx 11\,\text{km/h}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa.
+Tarkka raja on $11{,}4\,\text{km/h}$; $11\,\text{km/h}$ ei riitä, joten pyöristetään ylöspäin.
+**Vastaus:** $v_\text{min} \approx 3{,}2\,\text{m/s} \approx 12\,\text{km/h}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa.
-- b- ja c-kohdan vastaukset voi antaa metreinä sekunnissa. c-kohdassa hyväksytään $11$–$12\,\text{km/h}$. Täyttää kummankin kohdan rastin *Kirjoitin vastaukseen yksikön ja pyöristin vastauksen …*.
+- b- ja c-kohdan vastaukset voi antaa metreinä sekunnissa. c-kohdassa hyväksytään $11{,}4$–$12\,\text{km/h}$. Täyttää kummankin kohdan rastin *Kirjoitin vastaukseen yksikön ja pyöristin vastauksen …*.
-**Vastaus:** $P_\text{h} \approx 850\,\text{kW}$ eli noin $14\,\%$ johtoon syötetystä tehosta. Vastauksessa on kaksi merkitsevää numeroa, kuten tehossa ja jännitteessä.
+**Vastaus:** Häviöteho on $P_\text{h} \approx 850\,\text{kW}$ eli noin $14\,\%$ johtoon syötetystä tehosta. Vastauksessa on kaksi merkitsevää numeroa, kuten tehossa ja jännitteessä.
-**Vastaus:** $P_\text{h} \approx 28\,\text{kW}$ eli noin $0{,}5\,\%$. Vastauksessa on kaksi merkitsevää numeroa, kuten tehossa.
+**Vastaus:** Häviöteho on $P_\text{h} \approx 28\,\text{kW}$ eli noin $0{,}5\,\%$. Vastauksessa on kaksi merkitsevää numeroa, kuten tehossa.
-**Vastaus:** $U_\text{k} \approx 17{,}2\,\text{kV}$. Se on noin $14\,\%$ nimellisarvoa pienempi. Se ei kelpaa, koska poikkeama on yli $10\,\%$. Vastauksessa on kolme merkitsevää numeroa, jotta poikkeaman voi verrata rajaan.
+**Vastaus:** Kaivokselle jää jännite $U_\text{k} \approx 17{,}2\,\text{kV}$. Se on noin $14\,\%$ nimellisarvoa pienempi. Se ei kelpaa, koska poikkeama on yli $10\,\%$. Vastauksessa on kolme merkitsevää numeroa, jotta poikkeaman voi verrata rajaan.
-Voima on siis noin $710$-kertainen: $8{,}53 : 3{,}97 \approx 2{,}1$ kertaa johtimen paino. Pylväiden välillä roikkuvat johtimet heilahtavat silloin erilleen. Ne voivat heilahtaa takaisin ja lyödä yhteen.
+Voima on siis noin $710$-kertainen normaalikäyttöön verrattuna. Oikosulussa voima on $8{,}53 : 3{,}97 \approx 2{,}1$ kertaa johtimen paino. Pylväiden välillä roikkuvat johtimet heilahtavat silloin erilleen. Ne voivat heilahtaa takaisin ja lyödä yhteen.
-**Vastaus:** $T \approx 1450\,\text{K}$ eli $t \approx 1180\,{}^\circ\text{C}$. Vastauksessa on kolme merkitsevää numeroa, koska huippu on ruudukon viivalla. Lukutarkkuuden vaikutus arvioidaan d-kohdassa.
+**Vastaus:** Aihion lämpötila on $T \approx 1450\,\text{K}$ eli $t \approx 1180\,{}^\circ\text{C}$. Vastauksessa on kolme merkitsevää numeroa, koska huippu on ruudukon viivalla. Lukutarkkuuden vaikutus arvioidaan d-kohdassa.
-**Vastaus:** $\alpha_\text{r} \approx 80{,}4^\circ$ ja $\theta \approx 13{,}8^\circ$. Vastauksessa on kolme merkitsevää numeroa, kuten taitekertoimissa.
+**Vastaus:** Rajakulma on $\alpha_\text{r} \approx 80{,}4^\circ$ ja suurin tulokulma $\theta \approx 13{,}8^\circ$. Vastauksessa on kolme merkitsevää numeroa, kuten taitekertoimissa.
-**Annettu:** kalvon taitekerroin $n = 1{,}38$, lasin taitekerroin $1{,}50$, ilman $1{,}00$ ja aallonpituus $\lambda = 2{,}0\,\mu\text{m}$; valo tulee kohtisuoraan
+**Annettu:** kalvon taitekerroin $n = 1{,}38$, lasin taitekerroin $1{,}50$, ilman $1{,}00$ ja aallonpituus $\lambda = 2{,}0\,\mu\text{m}$ (a-kohdasta); valo tulee kohtisuoraan
-**Vastaus:** $d \approx 1{,}67\,\mu\text{m}$, joten hilassa on noin $600$ viivaa millimetrillä. Vastauksessa on kolme merkitsevää numeroa, kuten kuvaajalta luetussa pisteessä.
+**Vastaus:** Hilavakio on $d \approx 1{,}67\,\mu\text{m}$, joten hilassa on noin $600$ viivaa millimetrillä. Vastauksessa on kolme merkitsevää numeroa, kuten kuvaajalta luetussa pisteessä.
diff --git a/fysiikkalabra/content/fi/FY7/koe/solutions.md b/fysiikkalabra/content/fi/FY7/koe/solutions.md
--- a/fysiikkalabra/content/fi/FY7/koe/solutions.md
+++ b/fysiikkalabra/content/fi/FY7/koe/solutions.md
-**Perustelu:** Johtimen toisen johtimen kohdalla aiheuttama kenttä on $B = \tfrac{\mu_0 I_1}{2\pi r}$, ja voima johdinpituutta kohti on $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. Voima on verrannollinen virtaan $I_1$ ja kääntäen verrannollinen etäisyyteen $r$ (ei sen neliöön), joten kaksinkertainen virta ja kaksinkertainen etäisyys kumoavat toisensa: voima pysyy $F$:nä.
+**Perustelu:** Johdin, jossa kulkee virta $I_1$, aiheuttaa etäisyydellä $r$ olevan toisen johtimen (virta $I_2$) kohdalle kentän $B = \tfrac{\mu_0 I_1}{2\pi r}$, ja voima johdinpituutta kohti on $\tfrac{F}{l} = I_2 B = \tfrac{\mu_0 I_1 I_2}{2\pi r}$. Voima on verrannollinen virtaan $I_1$ ja kääntäen verrannollinen etäisyyteen $r$ (ei sen neliöön), joten kaksinkertainen virta ja kaksinkertainen etäisyys kumoavat toisensa: voima pysyy $F$:nä.
-Muovi on eriste, joten siinä pyörrevirtoja ei synny ja magneetti putoaa lähes vapaasti. Kupari ei ole ferromagneettista: magneetti ei vedä sitä puoleensa, ja ilmanvastus on kummassakin putkessa sama. Magneetti ei myöskään varaudu.
+Muovi on eriste, joten siinä pyörrevirtoja ei synny ja magneetti putoaa lähes vapaasti. Kupari ei ole ferromagneettista: magneetti ei vedä sitä puoleensa. Hitaasti putoavaan magneettiin vaikuttava ilmanvastus on pieni, joten se ei selitä eroa. Magneetti ei myöskään varaudu.
-**Järkevyys:** Arvo on lähellä tunnettua $1{,}76 \cdot 10^{11}\,\text{C/kg}$. Yksikkö $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ on sama kuin $\text{C/kg}$. Ratasäde $\approx 6\,\text{cm}$ jännitteellä $240\,\text{V}$ on tavallinen laboratoriokokoluokka.
+**Järkevyys:** Arvo on lähellä tunnettua $1{,}76 \cdot 10^{11}\,\text{C/kg}$. Yksikkö $\tfrac{1}{\text{T}^2 \cdot \text{m}^2/\text{V}} = \tfrac{\text{V}}{\text{T}^2\text{m}^2}$ on sama kuin $\text{C/kg}$. Ratasäde on noin $6{,}6\,\text{cm}$, kun jännite on $240\,\text{V}$. Se on tavallinen laboratoriokokoluokka.
-**Periaate:** Maksimin ehto on matkaeron $d\sin\theta = k\lambda$ oltava kokonaisluku aallonpituuksia, ja suuntakulma riippuu aallonpituudesta.
+**Periaate:** Maksimi syntyy, kun matkaero $d\sin\theta$ on kokonaisluku aallonpituuksia, $d\sin\theta = k\lambda$, ja suuntakulma riippuu aallonpituudesta.
-**Mallivastaus:** Malli oletti, että siirto on tasavirtamainen, teho ja jännite ovat vakioita ja kaapelin resistanssi on vakio. Todellisuudessa tuotanto vaihtelee tuulen mukaan, ja häviö riippuu virran neliöstä, joten pienempi teho vähentää häviöitä enemmän kuin tasaisesti; kaapelin resistanssi kasvaa lämpötilan mukana; kolmivaiheisessa vaihtovirrassa tehokerroin ja kapasitiivisuus vaikuttavat; muuntajillakin on omat häviönsä (noin $0{,}5\,\%$), joita ei otettu huomioon; sähkön hinta voi muuttua. Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä alle prosentin.
+**Mallivastaus:** Malli oletti, että siirto tapahtuu tasavirralla, teho ja jännite ovat vakioita ja kaapelin resistanssi on vakio. Todellisuudessa tuotanto vaihtelee tuulen mukaan, ja häviö riippuu virran neliöstä, joten tehon pienentyessä häviöteho pienenee suhteellisesti enemmän kuin teho; kaapelin resistanssi kasvaa lämpötilan mukana; kolmivaiheisessa vaihtovirrassa tehokerroin ja kapasitiivisuus vaikuttavat; muuntajillakin on omat häviönsä (noin $0{,}5\,\%$), joita ei otettu huomioon; sähkön hinta voi muuttua. Nämä eivät kuitenkaan muuta suuruusluokkaa: vaihtoehdossa A häviö on $14\,\%$ ja B:ssä alle prosentin.
-  <foreignObject x="230" y="215.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2{,}0;\ 550)$</span></div></foreignObject>
+  <foreignObject x="230" y="251.5" width="124" height="29" overflow="visible"><div xmlns="http://www.w3.org/1999/xhtml" class="fig-tex" style="display:flex;align-items:center;justify-content:flex-start;height:100%;font-size:24px"><span style="background:#ffffff;padding:0 5px;border-radius:3px">$(2{,}0;\ 550)$</span></div></foreignObject>
diff --git a/fysiikkalabra/content/fi/FY7/sovella/solutions.md b/fysiikkalabra/content/fi/FY7/sovella/solutions.md
--- a/fysiikkalabra/content/fi/FY7/sovella/solutions.md
+++ b/fysiikkalabra/content/fi/FY7/sovella/solutions.md
+
-**Vastaus:** $B \approx 0{,}207\,\text{T}$ ja $\Delta x \approx 7{,}2\,\text{cm}$: boori-10-ionit osuisivat seinään noin $7\,\text{cm}$ lähemmäs ionien tulokohtaa kuin rako. Kentässä kolme merkitsevää numeroa kuten lähtötiedoissa; etäisyys on kahden lähes yhtä suuren luvun erotus, joten siihen jää kaksi.
+**Vastaus:** Kentän on oltava $B \approx 0{,}207\,\text{T}$ ja $\Delta x \approx 7{,}2\,\text{cm}$: boori-10-ionit osuisivat seinään noin $7\,\text{cm}$ lähemmäs ionien tulokohtaa kuin rako. Kentässä kolme merkitsevää numeroa kuten lähtötiedoissa; etäisyys on kahden lähes yhtä suuren luvun erotus, joten siihen jää kaksi.
-**Vastaus:** $f \approx 33\,\text{Hz}$ ja $U \approx 9{,}9\,\text{V}$, kaksi merkitsevää numeroa kuten kuvaajalta luetuissa arvoissa.
+**Vastaus:** Taajuus on $f \approx 33\,\text{Hz}$ ja tehollinen arvo $U \approx 9{,}9\,\text{V}$, kaksi merkitsevää numeroa kuten kuvaajalta luetuissa arvoissa.
-**Vastaus:** $v_\text{min} \approx 3{,}2\,\text{m/s} \approx 11\,\text{km/h}$, kaksi merkitsevää numeroa kuten lähtötiedoissa.
+Tarkka raja on $11{,}4\,\text{km/h}$; $11\,\text{km/h}$ ei riitä, joten pyöristetään ylöspäin.
+**Vastaus:** $v_\text{min} \approx 3{,}2\,\text{m/s} \approx 12\,\text{km/h}$, kaksi merkitsevää numeroa kuten lähtötiedoissa.
-- b- ja c-kohdan vastaukset voi antaa metreinä sekunnissa; c-kohdassa hyväksytään $11$–$12\,\text{km/h}$. Täyttää kummankin kohdan rastin *Kirjoitin vastaukseen yksikön ja pyöristin vastauksen …*.
+- b- ja c-kohdan vastaukset voi antaa metreinä sekunnissa; c-kohdassa hyväksytään $11{,}4$–$12\,\text{km/h}$. Täyttää kummankin kohdan rastin *Kirjoitin vastaukseen yksikön ja pyöristin vastauksen …*.
-**Vastaus:** $P_\text{h} \approx 850\,\text{kW}$ eli noin $14\,\%$ johtoon syötetystä tehosta, kaksi merkitsevää numeroa kuten tehossa ja jännitteessä.
+**Vastaus:** Häviöteho on $P_\text{h} \approx 850\,\text{kW}$ eli noin $14\,\%$ johtoon syötetystä tehosta, kaksi merkitsevää numeroa kuten tehossa ja jännitteessä.
-**Vastaus:** $P_\text{h} \approx 28\,\text{kW}$ eli noin $0{,}5\,\%$, kaksi merkitsevää numeroa kuten tehossa.
+**Vastaus:** Häviöteho on $P_\text{h} \approx 28\,\text{kW}$ eli noin $0{,}5\,\%$, kaksi merkitsevää numeroa kuten tehossa.
-**Vastaus:** $U_\text{k} \approx 17{,}2\,\text{kV}$, mikä on noin $14\,\%$ nimellisarvoa pienempi. Se ei kelpaa, koska poikkeama on yli $10\,\%$. Kolme merkitsevää numeroa, jotta poikkeaman voi verrata rajaan.
+**Vastaus:** Kaivokselle jää jännite $U_\text{k} \approx 17{,}2\,\text{kV}$, mikä on noin $14\,\%$ nimellisarvoa pienempi. Se ei kelpaa, koska poikkeama on yli $10\,\%$. Kolme merkitsevää numeroa, jotta poikkeaman voi verrata rajaan.
-**Vastaus:** $T \approx 1450\,\text{K}$ eli $t \approx 1180\,{}^\circ\text{C}$, kolme merkitsevää numeroa, koska huippu on ruudukon viivalla; lukutarkkuuden vaikutus arvioidaan d-kohdassa.
+**Vastaus:** Aihion lämpötila on $T \approx 1450\,\text{K}$ eli $t \approx 1180\,{}^\circ\text{C}$, kolme merkitsevää numeroa, koska huippu on ruudukon viivalla; lukutarkkuuden vaikutus arvioidaan d-kohdassa.
-**Vastaus:** $\alpha_\text{r} \approx 80{,}4^\circ$ ja $\theta \approx 13{,}8^\circ$, kolme merkitsevää numeroa kuten taitekertoimissa.
+**Vastaus:** Rajakulma on $\alpha_\text{r} \approx 80{,}4^\circ$ ja suurin tulokulma $\theta \approx 13{,}8^\circ$, kolme merkitsevää numeroa kuten taitekertoimissa.
-**Annettu:** kalvon taitekerroin $n = 1{,}38$, lasin taitekerroin $1{,}50$, ilman $1{,}00$ ja aallonpituus $\lambda = 2{,}0\,\mu\text{m}$; valo tulee kohtisuoraan
+**Annettu:** kalvon taitekerroin $n = 1{,}38$, lasin taitekerroin $1{,}50$, ilman $1{,}00$ ja aallonpituus $\lambda = 2{,}0\,\mu\text{m}$ (a-kohdasta); valo tulee kohtisuoraan
-**Vastaus:** $d \approx 1{,}67\,\mu\text{m}$, joten hilassa on noin $600$ viivaa millimetrillä, kolme merkitsevää numeroa kuten kuvaajalta luetussa pisteessä.
+**Vastaus:** Hilavakio on $d \approx 1{,}67\,\mu\text{m}$, joten hilassa on noin $600$ viivaa millimetrillä, kolme merkitsevää numeroa kuten kuvaajalta luetussa pisteessä.
```

## B 970: kaksi sanamuotoa (peruttu junasta 7, siirretty Polish-erään)

- sovella s4 e (fi, fi-easy): NYT "levyn spektrin huipun" -> UUSI "aihion spektrin huipun"
- sovella s5 b (en): NYT "The grating constant is" -> UUSI "The grating spacing is"
