VERDICT: PASS
CONTENT-HASH: 6bd1ebe6ee7dec59

## Blocking
None.

## Polish
None.

## Checked
- Delta 7ab19d66..f4a2cd24. Kieli fi-easy; vertailtu muuttuneet rivit fi-lähteeseen.
- Ennen/jälkeen-kuva M5 avattu (fi) ja uusi kaavio renderöity 350 px:n leveydellä tällä kielellä KaTeXilla: katkoviiva-akseli, kierron suuntaa näyttävä ellipsinuoli, $\omega$, $A$ ja $\overline{B}$ erottuvat ilman päällekkäisyyksiä, nuolenkärki kaaren suuntainen. `units.py figures --check`: ajan tasalla. aria-label vastaa kuvaa.
- Tekstit: poistetut virhepalautteet, pituuden symboli $l$, rakoputken vertailulause, hyväksymisväli 1,22–1,31, vihjeen ”johtopäätös” hilasta.
- Muut muutokset katselmoitu lähdetekstistä (sivua ei rakennettu eikä niistä otettu kuvakaappauksia); merkinnät, desimaalierotin, oikeinkirjoitus ja JSON kunnossa.
- Kolmas delta 0b27a439..10354317 (tiivis asettelu, korvaa aiemman kaaviotarkastuksen): kartta (350 px), kartta-2 (702 px) ja kartta-3 (1000 px) renderöity tällä kielellä KaTeXilla ja avattu, koko sivua ei rakennettu; generaattorin katkoviiva-akseli, kiertonuoli, $\omega$, $A$ ja $\overline{B}$ erottuvat, ei päällekkäisyyksiä. Nimiöiden bbox-tarkistus (päällekkäisyys, ylitys) tyhjä; `units.py figures --check` ajan tasalla; kolmen asettelun aria-label on sama ja vastaa kuvaa.
- Neljäs delta (M5: $\omega$ siirretty x 50 → 57, muu ei muuttunut): kartta, kartta-2 ja kartta-3 renderöity tällä kielellä ja $\omega$/$\overline{B}$ mitattu check_layoutin svg-text-säännöllä (.katex- tai div-laatikko): ei päällekkäisyyttä eikä ylitystä missään kuvan nimiössä, väli noin 2,5 px (KaTeX-laatikoilla noin 6 px). Kolmannen deltan katex-base-mittaus ei huomannut aiempaa 4 px:n päällekkäisyyttä. build.py:tä ja check_layout.py:tä ei ajettu.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
