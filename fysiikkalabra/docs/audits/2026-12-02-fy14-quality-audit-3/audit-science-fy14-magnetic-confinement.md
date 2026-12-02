VERDICT: FAIL
CONTENT-HASH: 0fb5ed28dd755d9a

## Blocking

**Major (B, sisäinen ristiriita).** Kohde: unit.md, *Common misconception*, ensimmäinen kappale. Näyttö: "A magnetic field cannot stop motion *along* the field lines at all". Saman yksikön *Mirror*-osio ja pred-mirror-palaute ("it can turn the direction of motion along the field around") sanovat päinvastaista: suppeneva kenttä pysäyttää ja kääntää $v_{\parallel}$:n. Väite pätee vain homogeeniseen tai suoraan kenttään. Korjausehdotus: "A uniform magnetic field cannot stop motion *along* the field lines; only a field that grows stronger, as in a mirror, can turn some particles back, and never those in the loss cone."

## Polish

- **Minor.** Kohde: pred-mirror, oikean vaihtoehdon palaute, ja simulaatio. Näyttö: "protons with $\theta \geq 30^\circ$ are trapped". Simulaation `trapped` on arvolla 30° `true` (rajaehto), mutta oma ajoni `model.js`:llä (`stepAlong`) antaa 30°:ssa kaksi heijastusta ja sitten pakenemisen, joten piirroksessa näkyy "escaped through the end", vaikka taulukkoon tulee "trapped". 35°:sta ylöspäin hiukkanen jää loukkuun, 25°:sta alaspäin se pakenee. Korjausehdotus: palautteeseen "$\theta > 30^\circ$" (tai "$40^\circ$ and more"), tai tasa-arvotapaus käsitellään mallissa heijastuksena.
- **Minor.** Kohde: exp-mirror. Näyttö: *Magnetic mirror* -valintaruutu ei ole adapterin `params`issa eikä `locked`issa. Jos ruutu poistetaan, `trapped` on `false` kaikilla kulmilla. Korjausehdotus: lisätään `mirror` adapteriin ja lukitaan se.
- **Minor.** Kohde: worked example, *Reasonableness*, vs. alpha-task. Näyttö: "a plasma about $2\ \text{m}$ across" vs. "ITER's plasma, which is about $4\ \text{m}$ across" ($a = 2{,}0$ m, joten halkaisija on 4 m). Korjausehdotus: "a plasma a few metres across".
- **Minor (figure).** Kohde: mirror-kuva. Näyttö: kierukan silmukat eivät pienene, vaikka kenttä voimistuu oikealle (oikeasti $r \propto v_{\perp}/B \propto B^{-1/2}$). Korjausehdotus: silmukat pienenevät kohti kääntymispistettä.
- **Minor (C/B).** Kohde: unit.md, revontulilause. Näyttö: "Particles that do reach the upper air near the poles make the northern lights" heti säteilyvyöhykkeiden jälkeen; revontulielektronit tulevat pääosin plasmalevystä eivätkä vyöhykkeistä. Korjausehdotus: "Charged particles that stream down the field lines near the poles make the northern lights."

## Checked

Kaikki luvut laskettu omalla skriptillä (CODATA ja tekstin arvot): esimerkki $r = 4{,}17$ mm, $T = 26{,}2$ ns, 38 MHz; protoni $20{,}9/10{,}4$ mm ja $65{,}6/32{,}8$ ns; d 41,7 mm, α 41,5 mm, e 0,011 mm, 1836; α-tehtävä $v = 1{,}299\cdot10^{7}$ m/s (4,3 % c), $r = 5{,}08$ cm (relativistisesti 5,085), virheet 10,2 ja 0,0508, toleranssi hyväksyy 5,1:n; 10 keV, suhde 335; häviökartio 30°; $v_{\max}/c = 3{,}3$ %. Oikeakätisyys: lorentz-kuva (⊗, + vastapäivään) ja check-2 (elektroni vasemmalle) ovat oikein. Toruksen ajautumisen mekanismi (gradientti- ja kaarevuusajautuminen → varausten erottuminen → $E\times B$ ulospäin) ja kierteytys ovat oikein. Kaikkien valintojen palautteet, explain-mallivastaukset, kokeiden lukitukset ja `simState`-avaimet `rmm`, `Tns` ja `trapped` on tarkistettu. Hash on alussa ja lopussa sama.

## Scores

- 1 Physics and mathematical correctness: **3** (yksi B-tyyppinen ristiriita teorian ja virhekäsitysosion välillä; laskut virheettömiä)
- 6 Experimental reasoning, fysiikan osuus: **4** (muuttujat on eristetty hyvin; peili-ruutu lukitsematta ja 30°:n rajatapaus)
