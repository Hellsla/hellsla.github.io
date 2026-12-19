VERDICT: PASS
CONTENT-HASH: cb1fabf04cba5d81

## Blocking
(none)

## Polish
- inquiry.json simulaatio / koe-1, koe-2 — langan pituus- ja poikkipinta-alasäätimet ovat näkyvissä ja liikuteltavissa, kun komponentti on vastus tai lamppu (captures #2, #43), vaikka ne eivät silloin vaikuta mihinkään; opiskelija voi etsiä vaikutusta turhaan — himmennä tai piilota säätimet muulla kuin langalla (howto kertoo asian, mutta vasta avattuna).
- inquiry.json johtopäätös, kriteeri 4 ("Sanoin, että luvut ovat mallin arvoja") — ei vastaa kysymykseen, jonka prompt esittää; itsearvioinnissa se palkitsee sivuseikkaa — siirrä promptiin ("Mainitse myös, ovatko luvut mittauksia vai mallin arvoja") tai poista.
- lesson.md:233 (Järkevyys) — näyttökaava `$$…$$` kesken virkkeen ja perässä piste ("$$. Siksi…") katkoo lukemista, vaikka capture #14 näyttää sen kelvollisena — jaa kaava omaksi lauseekseen tai kirjoita yksi rivi.
- inquiry.json koe-1 vihje 3 — antaa laskun valmiiksi sijoitettuna ($1{,}50\,\text{V} : 0{,}150\,\text{A}$); kolmas vihje saa paljastaa, mutta lukemat tulevat opiskelijan omasta taulukosta, joten vihjeen voisi lyhentää muotoon "Sijoita taulukkosi rivi kaavaan".
- inquiry.json siirto — 36 m:n johdinmatkan idea (meno ja paluu) on hyvä, mutta tehtävä on `optional`; ydinpolulla ei ole yhtään arkielämän $R=\rho l:A$ -siirtoa ennen harjoituksia — harkitse sen jättämistä pakolliseksi.

## Checked
- Polku: Pohdinta → Ennusta → Tutki → Teoria → Sovella → Tarkista; kertaus fy6-2:sta ja virrasta, avauskysymys (paksu kupari vs. ohut kromnikkeli) palaa pohdinnassa eikä vastausta kerrota ennen sitoutumista.
- Tavoitteet: resistanssi, Ohmin laki, ominaiskäyrä ja resistiivisyys katettu; ei ylimääräistä sisältöä.
- Ennusteet 1 ja 2 ovat kiistettävissä ennen todistetta; koe-2 ja koe-3 voivat kumota väärät vaihtoehdot (virta 0,182 → 0,250 A; 2,50 → 5,00 Ω); väärien vaihtoehtojen palautteet korjaavat virhekäsityksen ("virta kuluu", "kuuma johtaa paremmin").
- Muuttujien hallinta: koe-1/2 lukitsevat komponentin, koe-3 U:n ja A:n, koe-4 U:n ja L:n; yksi muuttuja kerrallaan.
- Etsi virhe (tangentti vs. U : I) on aito virhekäsitys, ja jokaisella vaihtoehdolla on oma palaute.
- Tarkista: käsitetesti, mittapisteisiin sovitettu suora (kuva tarpeellinen) ja selitys, jonka kriteerit ovat havaittavia.
- Esimerkki: 7 vaihetta, yksi askel per vaihe, yksikkömuunnos ja järkevyys erillään.
- Puhelin (390 px): sim, kuvaaja ja mittarit mahtuvat, mitään ei leikkaudu; 1280 px: koe ja sim rinnakkain, leveä asettelu toimii.
- Suomi: termit vastaavat sanastoa; ei havaittu kielioppivirheitä.
- Lähtölippu testaa ydinideaa (U : I) ja mittasuhteita (l puolitettu, A kaksinkertaistettu).
