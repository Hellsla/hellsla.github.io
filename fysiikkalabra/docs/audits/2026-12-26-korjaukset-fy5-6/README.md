# FY5–FY6: tarkistusraportin FY5-6 korjaukset (työjono 117.3, 2026-12-26)

Raportti: haara `claude/tarkistus-fy5-6` (PR #2157), `docs/audits/2026-12-26-tarkistus/FY5-6.md`.

## Muutetut tekstit

Taulukossa vain muuttuneet virkkeet (fy5-16-L3-01: vain toleranssi).

| Tehtävä | Kieli | NYT | UUSI |
|---|---|---|---|
| fy5-8-L3-04 | fi | Ne eivät ole vakioita: suurin ja pienin eroavat yli $40\,\%$, mikä on paljon enemmän kuin mittausepävarmuus selittäisi. | Ne eivät ole vakioita: suurin on noin $60\,\%$ suurempi kuin pienin, mikä on paljon enemmän kuin mittausepävarmuus selittäisi. |
| fy5-8-L3-04 | en | They are not constant: the largest and the smallest differ by more than $40\,\%$, which is much more than measurement uncertainty would explain. | They are not constant: the largest is about $60\,\%$ greater than the smallest, which is much more than measurement uncertainty would explain. |
| fy5-8-L3-04 | fi-easy | Ne eivät ole vakioita: suurin ja pienin eroavat yli $40\,\%$. | Ne eivät ole vakioita: suurin on noin $60\,\%$ suurempi kuin pienin. |
| fy5-12-L3-04 | fi | **Mallivastaus:** c) Matkaero $1{,}00\,\text{m}$ on puolikas aallonpituus vain taajuudella $170\,\text{Hz}$ ja sen paritonta monikertaa vastaavilla taajuuksilla, kuten $510\,\text{Hz}$. | **Mallivastaus:** c) Matkaero $1{,}00\,\text{m}$ on puolikas aallonpituus vain taajuudella $170\,\text{Hz}$.<br>Ääni heikkenee myös taajuuden $170\,\text{Hz}$ parittomilla monikerroilla, kuten taajuudella $510\,\text{Hz}$, jolla matkaero on puolitoista aallonpituutta. |
| fy5-12-L3-04 | en | **Model answer:** c) The path difference $1.00\,\text{m}$ is half a wavelength only at the frequency $170\,\text{Hz}$ and at frequencies corresponding to odd multiples of it, such as $510\,\text{Hz}$. | **Model answer:** c) The path difference $1.00\,\text{m}$ is half a wavelength only at the frequency $170\,\text{Hz}$.<br>The sound is also weakened at the odd multiples of $170\,\text{Hz}$, such as $510\,\text{Hz}$, where the path difference is one and a half wavelengths. |
| fy5-12-L3-04 | fi-easy | **Mallivastaus:** c) Matkaero $1{,}00\,\text{m}$ on puolikas aallonpituus vain taajuudella $170\,\text{Hz}$ ja taajuuksilla, jotka ovat sen parittomia monikertoja, kuten $510\,\text{Hz}$. | **Mallivastaus:** c) Matkaero $1{,}00\,\text{m}$ on puolikas aallonpituus vain taajuudella $170\,\text{Hz}$.<br>Ääni heikkenee myös taajuuksilla, jotka ovat taajuuden $170\,\text{Hz}$ parittomia monikertoja.<br>Esimerkiksi taajuudella $510\,\text{Hz}$ matkaero on puolitoista aallonpituutta. |
| fy5-16-L3-01 | fi | "tolerance": 0.02 | "tolerance": 0.05 |
| fy5-16-L3-01 | en | "tolerance": 0.02 | "tolerance": 0.05 |
| fy5-16-L3-01 | fi-easy | "tolerance": 0.02 | "tolerance": 0.05 |
| fy6-3-L3-05 | fi | **Vastaus:** Resistanssi on kasvanut noin $38\,\%$ (laskettu $38{,}1\,\%$), kaksi merkitsevää numeroa, koska kasvu on kahden lähes yhtä suuren resistanssin erotus suhteessa arvoon $R_{20}$. | **Vastaus:** Resistanssi on kasvanut noin $38\,\%$ (laskettu $38{,}1\,\%$), kaksi merkitsevää numeroa, koska kasvu lasketaan kahden mitatun resistanssin erotuksesta, jossa mittausepävarmuuden osuus on suurempi kuin yksittäisessä resistanssissa. |
| fy6-3-L3-05 | en | **Answer:** The resistance has increased by about $38\,\%$ (calculated $38.1\,\%$), two significant figures, because the increase is the difference of two almost equal resistances relative to the value $R_{20}$. | **Answer:** The resistance has increased by about $38\,\%$ (calculated $38.1\,\%$), two significant figures, because the increase is calculated from the difference of two measured resistances, in which the share of the measurement uncertainty is larger than in a single resistance. |
| fy6-3-L3-05 | fi-easy | **Vastaus:** Resistanssi on kasvanut noin $38\,\%$ (laskettu $38{,}1\,\%$), kaksi merkitsevää numeroa, koska kasvu on kahden lähes yhtä suuren resistanssin erotus suhteessa arvoon $R_{20}$. | **Vastaus:** Resistanssi on kasvanut noin $38\,\%$ (laskettu $38{,}1\,\%$), kaksi merkitsevää numeroa, koska kasvu lasketaan kahden mitatun resistanssin erotuksesta, jossa mittausepävarmuuden osuus on suurempi kuin yksittäisessä resistanssissa. |
| fy6-4-L2-07 | fi | Niiden summa on $120{,}7\,\Omega$, joten keskiarvo on $R_\text{ka} = \dfrac{120{,}7\,\Omega}{5} = 24{,}13\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24{,}13\,\Omega} - \dfrac{1}{60\,\Omega} = 0{,}02477\,\dfrac{1}{\Omega}$, joten $R_x = 40{,}4\,\Omega$. | Niiden summa on $120{,}7\,\Omega$, joten keskiarvo on $R_\text{ka} = \dfrac{120{,}7\,\Omega}{5} = 24{,}14\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24{,}14\,\Omega} - \dfrac{1}{60\,\Omega} = 0{,}02476\,\dfrac{1}{\Omega}$, joten $R_x = 40{,}4\,\Omega$. |
| fy6-4-L2-07 | en | Their sum is $120.7\,\Omega$, so the mean is $R_\text{avg} = \dfrac{120.7\,\Omega}{5} = 24.13\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24.13\,\Omega} - \dfrac{1}{60\,\Omega} = 0.02477\,\dfrac{1}{\Omega}$, so $R_x = 40.4\,\Omega$. | Their sum is $120.7\,\Omega$, so the mean is $R_\text{avg} = \dfrac{120.7\,\Omega}{5} = 24.14\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24.14\,\Omega} - \dfrac{1}{60\,\Omega} = 0.02476\,\dfrac{1}{\Omega}$, so $R_x = 40.4\,\Omega$. |
| fy6-4-L2-07 | fi-easy | Niiden summa on $120{,}7\,\Omega$, joten keskiarvo on $R_\text{ka} = \dfrac{120{,}7\,\Omega}{5} = 24{,}13\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24{,}13\,\Omega} - \dfrac{1}{60\,\Omega} = 0{,}02477\,\dfrac{1}{\Omega}$, joten $R_x = 40{,}4\,\Omega$. | Niiden summa on $120{,}7\,\Omega$, joten keskiarvo on $R_\text{ka} = \dfrac{120{,}7\,\Omega}{5} = 24{,}14\,\Omega$. b) $\dfrac{1}{R_x} = \dfrac{1}{24{,}14\,\Omega} - \dfrac{1}{60\,\Omega} = 0{,}02476\,\dfrac{1}{\Omega}$, joten $R_x = 40{,}4\,\Omega$. |
| fy6-7-L1-09 | fi | Suuruusluokka on siis sadasosia kilowattitunnista. | Energia on siis kuusi sadasosaa kilowattitunnista. |
| fy6-7-L1-09 | en | The order of magnitude is thus hundredths of a kilowatt-hour. | The energy is thus six hundredths of a kilowatt-hour. |
| fy6-7-L1-09 | fi-easy | Suuruusluokka on siis sadasosia kilowattitunnista. | Energia on siis kuusi sadasosaa kilowattitunnista. |
| fy6-8-L3-04 | fi | Osuus on $\dfrac{0{,}264\,\text{W}}{0{,}745\,\text{W}} = \dfrac{1{,}10\,\Omega}{3{,}10\,\Omega} = 0{,}355$. | Osuus on $\dfrac{0{,}264\,\text{W}}{0{,}745\,\text{W}} = \dfrac{1{,}10\,\Omega}{3{,}10\,\Omega} = 0{,}3548$. |
| fy6-8-L3-04 | en | The share is $\dfrac{0.264\,\text{W}}{0.745\,\text{W}} = \dfrac{1.10\,\Omega}{3.10\,\Omega} = 0.355$. | The share is $\dfrac{0.264\,\text{W}}{0.745\,\text{W}} = \dfrac{1.10\,\Omega}{3.10\,\Omega} = 0.3548$. |
| fy6-8-L3-04 | fi-easy | Osuus on $\dfrac{0{,}264\,\text{W}}{0{,}745\,\text{W}} = \dfrac{1{,}10\,\Omega}{3{,}10\,\Omega} = 0{,}355$. | Osuus on $\dfrac{0{,}264\,\text{W}}{0{,}745\,\text{W}} = \dfrac{1{,}10\,\Omega}{3{,}10\,\Omega} = 0{,}3548$. |
| fy6-9-L3-03 | fi | Akkuun kulkee latauksessa noin $4\,\text{V} \cdot 3{,}0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$, joten häviö on muutamia prosentteja. | Akkuun kulkee latauksessa noin $4\,\text{V} \cdot 3{,}0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$, joten häviö on alle kymmenesosa siitä. |
| fy6-9-L3-03 | en | In charging, about $4\,\text{V} \cdot 3.0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$ passes into the battery, so the loss is a few percent. | In charging, about $4\,\text{V} \cdot 3.0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$ passes into the battery, so the loss is less than a tenth of it. |
| fy6-9-L3-03 | fi-easy | Akkuun kulkee latauksessa noin $4\,\text{V} \cdot 3{,}0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$, joten häviö on muutamia prosentteja. | Akkuun kulkee latauksessa noin $4\,\text{V} \cdot 3{,}0\,\text{Ah} = 12\,\text{Wh} \approx 43\,\text{kJ}$, joten häviö on alle kymmenesosa siitä. |
| fy6-13-L2-05 | fi | **Vastaus:** $3{,}4\,\text{mJ}$, kaksi merkitsevää numeroa kuten jännitteessä ja kulmakertoimessa. | **Vastaus:** $3{,}4\,\text{mJ}$, kaksi merkitsevää numeroa kuten jännitteessä $12\,\text{V}$. |
| fy6-13-L2-05 | en | **Answer:** $3.4\,\text{mJ}$, two significant figures like the voltage and the slope. | **Answer:** $3.4\,\text{mJ}$, two significant figures like the voltage $12\,\text{V}$. |
| fy6-13-L2-05 | fi-easy | Vastauksessa on kaksi merkitsevää numeroa, kuten jännitteessä ja kulmakertoimessa. | Vastauksessa on kaksi merkitsevää numeroa, kuten jännitteessä $12\,\text{V}$. |
| fy6-13-L3-05 | fi | Lasin suhteellinen permittiivisyys on teflonia $\tfrac{5{,}6}{2{,}1} = 2{,}7$-kertainen, mutta teflonin läpilyöntilujuus on lasia $\tfrac{60}{14} = 4{,}3$-kertainen ja se tulee kaavaan neliönä: $4{,}3^2 = 18{,}4$.<br>Suhde on $\tfrac{18{,}4}{2{,}7} \approx 6{,}9$: teflon kestää paljon suuremman jännitteen ja varastoi siksi enemmän energiaa, vaikka lasin kapasitanssi on suurempi. | Lasin suhteellinen permittiivisyys on teflonia $\tfrac{5{,}6}{2{,}1} \approx 2{,}67$-kertainen, mutta teflonin läpilyöntilujuus on lasia $\tfrac{60}{14} = 4{,}3$-kertainen ja se tulee kaavaan neliönä: $\left(\tfrac{60}{14}\right)^2 \approx 18{,}4$.<br>Suhde on $\tfrac{18{,}4}{2{,}67} \approx 6{,}9$: teflon kestää paljon suuremman jännitteen ja varastoi siksi enemmän energiaa, vaikka lasin kapasitanssi on suurempi. |
| fy6-13-L3-05 | en | The relative permittivity of glass is $\tfrac{5.6}{2.1} = 2.7$ times that of Teflon, but the dielectric strength of Teflon is $\tfrac{60}{14} = 4.3$ times that of glass, and it enters the formula as a square: $4.3^2 = 18.4$.<br>The ratio is $\tfrac{18.4}{2.7} \approx 6.9$: Teflon withstands a much greater voltage and therefore stores more energy, even though the capacitance of glass is greater. | The relative permittivity of glass is $\tfrac{5.6}{2.1} \approx 2.67$ times that of Teflon, but the dielectric strength of Teflon is $\tfrac{60}{14} = 4.3$ times that of glass, and it enters the formula as a square: $\left(\tfrac{60}{14}\right)^2 \approx 18.4$.<br>The ratio is $\tfrac{18.4}{2.67} \approx 6.9$: Teflon withstands a much greater voltage and therefore stores more energy, even though the capacitance of glass is greater. |
| fy6-13-L3-05 | fi-easy | Lasin suhteellinen permittiivisyys on teflonia $\tfrac{5{,}6}{2{,}1} = 2{,}7$-kertainen.<br>Teflonin läpilyöntilujuus on kuitenkin lasia $\tfrac{60}{14} = 4{,}3$-kertainen, ja se tulee kaavaan neliönä: $4{,}3^2 = 18{,}4$.<br>Suhde on $\tfrac{18{,}4}{2{,}7} \approx 6{,}9$. | Lasin suhteellinen permittiivisyys on teflonia $\tfrac{5{,}6}{2{,}1} \approx 2{,}67$-kertainen.<br>Teflonin läpilyöntilujuus on kuitenkin lasia $\tfrac{60}{14} = 4{,}3$-kertainen, ja se tulee kaavaan neliönä: $\left(\tfrac{60}{14}\right)^2 \approx 18{,}4$.<br>Suhde on $\tfrac{18{,}4}{2{,}67} \approx 6{,}9$. |

Lisäksi kuvien sisäiset tekstit: fy6-14 ominaiskäyrän selitteet (fi `punainen`, `sininen`, `pii`; en `red`, `blue`, `silicon`, aiemmin `silicon diode`) ja fy6-16 pylväskaavion en-nimi `heater`.

## Kuvat (NYT | UUSI; ylempi 1280 px, alempi 390 px, deviceScaleFactor 2)

Kuvat on renderöity erillisellä testisivulla, joka käyttää sivuston CSS:ää ja KaTeXia, ei rakennetulla lukusivulla. Suomenkielinen kuva vastaa fi-easy-kuvaa; en näytetään, kun se eroaa.

| Kuva | Korjaus | Parit |
|---|---|---|
| `fy5-2/hirsi` | K1: turha + pois; B-merkki hieman vasemmalle (raportissa ei mittaa) | [fi](fy5-2_hirsi-fi.webp) · [en](fy5-2_hirsi-en.webp) |
| `fy5-3/karuselli` | K2: karuselli mahtuu kuvaan; myös WebP-kuva pienennetty 95 % (pelkkä figures.py ei olisi siirtänyt kuvaa) | [fi](fy5-3_karuselli-fi.webp) · [en](fy5-3_karuselli-en.webp) |
| `fy5-4/opt-zero` | K3 | [fi](fy5-4_opt-zero-fi.webp) |
| `fy5-6/opt-iss-zero` | K6 | [fi](fy5-6_opt-iss-zero-fi.webp) |
| `fy5-6/paino` | K5 | [fi](fy5-6_paino-fi.webp) |
| `fy5-6/radat` | K4 | [fi](fy5-6_radat-fi.webp) |
| `fy5-9/jousi` | P1-2: jousivoiman nuolet koskettavat kappaletta; WebP tehty uudelleen, ASETTELU.tsv-rivi päivitetty | [fi](fy5-9_jousi-fi.webp) |
| `fy5-9/xt` | K7 | [fi](fy5-9_xt-fi.webp) |
| `fy5-13/kuvio-tehtava` | K9; lisäksi viivain korkeammaksi, jotta luvut mahtuvat sen sisään (B 1107) | [fi](fy5-13_kuvio-tehtava-fi.webp) |
| `fy5-14/alueet` | K12 | [fi](fy5-14_alueet-fi.webp) |
| `fy5-14/huojunta` | K10 | [fi](fy5-14_huojunta-fi.webp) |
| `fy5-14/doppler` | K11 | [fi](fy5-14_doppler-fi.webp) |
| `fy6-4/parallel` | K13 (valkoinen laatikko pois; johtimet jatkettu levyihin, koska ilman laatikkoa piiri näytti katkenneelta) | [fi](fy6-4_parallel-fi.webp) |
| `fy6-5/potential-graph` | K14 | [fi](fy6-5_potential-graph-fi.webp) |
| `fy6-5/ex-graph` | K14 | [fi](fy6-5_ex-graph-fi.webp) |
| `fy6-8/potential` | K14 | [fi](fy6-8_potential-fi.webp) |
| `fy6-9/latauspiiri` | K13 | [fi](fy6-9_latauspiiri-fi.webp) |
| `fy6-9/potentiaali` | K14 | [fi](fy6-9_potentiaali-fi.webp) |
| `fy6-10/kuvaaja` | K16 | [fi](fy6-10_kuvaaja-fi.webp) |
| `fy6-11/opt-e-down-f-up` | K17 | [fi](fy6-11_opt-e-down-f-up-fi.webp) |
| `fy6-11/opt-both-down` | K17 | [fi](fy6-11_opt-both-down-fi.webp) |
| `fy6-11/opt-both-up` | K17 | [fi](fy6-11_opt-both-up-fi.webp) |
| `fy6-11/opt-no-force` | K17 | [fi](fy6-11_opt-no-force-fi.webp) |
| `fy6-14/ominaiskayra` | K19: punainen / sininen / pii (en red / blue / silicon) | [fi](fy6-14_ominaiskayra-fi.webp) · [en](fy6-14_ominaiskayra-en.webp) |
| `fy5-koe/fy5-k1-doppler` | K23 | [fi](fy5-koe_fy5-k1-doppler-fi.webp) |
| `fy5-koe/fy5-k5-modes` | K23 | [fi](fy5-koe_fy5-k5-modes-fi.webp) |
| `fy6-koe/fy6-k6-setup` | K23: x = 394 (ehdotus 400 kosketti telinettä) | [fi](fy6-koe_fy6-k6-setup-fi.webp) · [en](fy6-koe_fy6-k6-setup-en.webp) |
| `fy6-koe/fy6-k6-graph` | K23 | [fi](fy6-koe_fy6-k6-graph-fi.webp) |
| `fy6-9/lataus` | K15 (vain englanti) | [en](fy6-9_lataus-en.webp) |
| `fy6-15/maadoitus` | K21 (vain englanti) | [en](fy6-15_maadoitus-en.webp) |
| `fy6-16/vaiheet` | K22: pylväskaaviossa "heater"; piirikaaviossa edelleen "sauna heater" | [en](fy6-16_vaiheet-en.webp) |

## Ei muutettu

- K18: vaatii muutoksen yhteiseen `templates/site.css`-tiedostoon.
- K8, K20 ja K23:n ensimmäinen rivi: raportti merkitsi ne epävarmoiksi.
- Raportin ulkopuolella huomattua (ei muutettu): `lessons/FY6/fy6-13/figures.py`:n `source()` piirtää saman valkoisen laatikon kuin K13:ssa korjatut; fy6-1:n piirikaaviomerkeissä on myös valkoisia täyttöjä.
- Katselmoinnissa huomattua (ei muutettu): fy6-4:n viidessä piirikuvassa (WebP: series, mixed, task-parallel, task-mixed, siirto-mixed) johtimen ja pariston levyn väliin jää pieni rako. Rako oli jo ennen tätä haaraa, eikä se ole tarkistusraportissa.
