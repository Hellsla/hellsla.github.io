# Taustamuoto: vasen alakulma ei katkea vaakaviivaan

Opettaja 2.12. (etusivu n. 1915 px leveänä): vasemman reunan vaaleanvihreä taustamuoto loppui suoraan vaakaviivaan.

**Syy.** Vasen alamuoto on ankkuroitu rungon (`body`) alareunaan (`bottom -10 %`). Kun sivu on ikkunaa lyhyempi,
runko loppuu ennen ikkunan alareunaa ja muodon suora alareuna näkyy vaakaviivana ikkunan puolivälissä.

**Korjaus.** `templates/site.css`: etusivun ja Sivustosta-sivun runko on vähintään ikkunan korkuinen
(`min-height:100vh/100dvh`), joten muodon suora reuna jää aina ikkunan alapuolelle. Vain tausta ja korkeus;
ei tekstejä, ei liikettä (`prefers-reduced-motion` ei muutu), ei tummaa tilaa (sivustolla ei ole). Sama tausta on vain
etusivulla (`main.home`) ja Sivustosta-sivulla (`main.about-page`); kurssi- ja ohjesivuilla ei ole taustamuotoa.

Kuvat: `ennen/` ja `jalkeen/`, tiedostot `fi-<leveys>.png` ja `en-<leveys>.png`, leveydet 1280, 1440, 1920, 2560 ja 390 px
(ikkunan korkeudet 800, 900, 1080, 1300 ja 844 px; koko sivu).
