# 87.8 Kielitietoinen fysiikan opetus: korjaukset (2026-12-18)

Tiedosto `assets/shared/esitykset/kielitietoinen-fysiikan-opetus.html`. Kuvat: `fi-1280-…` ja `en-1280-…` (1280 px), `en-390-…` (puhelin); tiedostonimessä dia (`oppimisp` = dia 7, `hyvan-va` = dia 12, `formatii` = dia 13) ja askel.

## Uudet tekstit (fi / en) opettajalle
**Dia 7.** Askel kerrallaan yksi suurennettu oppimispolun rivi (päivä, luku, aihe, tavoite, tehtävät, kertaus, itsearviointi); väli- ja määräaikarivit omina korttinaan. Lue-tila ja tulostus näyttävät koko taulukon. Ei uusia tekstejä (rivit ovat taulukon rivejä). Päivämäärät en: *Tue 6 Oct* jne. (ennen *6.10.*). *DEADLINE* → fi *MÄÄRÄAIKA*, en *Deadline*.
**Dia 12 (B 413 päätös 1).** Otsikot *Opiskelijan vastaus A / B* · *Student answer A / B*; teksti *Opiskelijoiden vastaukset, virheet säilytetty.* · *Student answers, errors kept (Finnish decimal comma).* Viimeisellä askeleella virheet korostuvat (A: neliö puuttuu `T/4π²`, tulos `0,9993621… m ≈ 999,36 mm`; B: `T = 2 s`, `(2.0)² s`, `≈ 1 m`) ja vasemmalle tulee kortti *Korjattu ratkaisu* · *Corrected solution*: `l = gT²/(4π²) = 9,81 m/s² · (2,0 s)²/(4π²) ≈ 0,99 m` (en `9.81`, `0.99`) sekä keskustelukysymys *Mikä kummassakin vastauksessa on hyvää ja mitä pitää korjata?* · *What is good in each answer, and what has to be corrected?* (laskettu: 9,81 · 4 / 39,478 = 0,9940 m; tarkalla g:llä 0,9936 m; molemmat 0,99 m).
**Dia 13.** Palkkien selite *Pisteet / 15 · edistyminen · tehtäviin käytetty aika* · *Points out of 15 · progress · time spent on the exercises* (aikaluvut selitetty); en-desimaalit pisteellä (*10.01*, *2.6 nN*).
**Englanti (kieli.md §3, Major + osa Minor):** *led by Katriina Rapatti*; *course* (ei *study unit*); *Given*, *step-by-step worked example*, *gap-fill summary*; *How fast is the icicle moving…*; *Students must be able to explain and use physics concepts*; *Give students chances … in every lesson* (fi: *Jokaiselle oppitunnille mahdollisuuksia …*); *Seating plans assigned by lot*; *the word game Alias*; *The teacher follows the exercises…*; *LUMA (science and mathematics) workshop*; dia 16: *The same physics in three language versions* (fi *Sama fysiikka kolmena kieliversiona*), *Plain Finnish* (fi *selkeä suomi*), *Language should not be an unnecessary barrier…* (fi *Kielen ei pitäisi olla tarpeeton este fysiikan ymmärtämiselle.*).
**Lähteet (dia 18):** englanninkieliset selitteet suomenkielisille lähteille hakasulkeissa (lukiolaki, OPH 2017 ja 2019, Aalto & Tarnanen, Virtanen ym.); ei uusia lähteitä.

## Ei tehty / avoin
- Dian 13 oppilastyön kielivirheet (*massat on … ja jota ei huomata*) jäävät: ne on jo merkitty korostuksella opettajan virheiksi.
- Lisäksi suositellut mutta ei pakolliset Minor-kohdat (*orbital speed*, *Questions…*) jätetty.
- Tiede-, pedagogiikka- ja visuaalikatselmointi: tarkistettu tässä sessiossa vain laskenta ja kuvat; riippumattomia katselmointeja (esitykset eivät kuulu oppituntien katselmointiputkeen) ei ajettu.

## Tarkistukset
`python scripts/test_esitykset.py --only kielitietoinen-fysiikan-opetus`: 80 läpi, 0 virhettä (askeleet 20 → 28, `scripts/esitykset_tila/`). Dia 7: ei vaakavieritystä esitystilassa (taulukko piilossa, `.pathfull`), Lue-tilassa taulukko ennallaan.
