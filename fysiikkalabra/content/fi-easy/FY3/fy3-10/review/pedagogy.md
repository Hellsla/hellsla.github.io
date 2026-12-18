VERDICT: PASS
CONTENT-HASH: fc286bcd89553e5d

## Blocking

## Polish
- lesson.md:203 (valokuva hot-air-balloon-burner) — kuva ja tekstilaatikon kuvateksti (sisäilman paine) on sijoitettu simulaation jälkeen kappaleen "Joskus kaasun määrä ei muutu" viereen, vaikka kuva liittyy vasta siirtotehtävään (kuumailmapallo, `siirto`). Siirrä kuva siirtotehtävän yhteyteen tai lisää kuvatekstiin yhteys; nyt se on irrallinen.
- inquiry.json `siirto` solution, "Järkevyys" — viimeinen virke ("ero kantaa pallon, korin ja matkustajat") ennakoi nostetta, joka on FY4-asia (fy4-17). Pehmennä: "Tästä erosta lisää FY4:ssä" tai poista virke.
- inquiry.json `punnitus-vertailu`, `pred-1` — kolme erilaista vastausta ("helium / hiilidioksidi / kaikki sama") ovat heti taulukon vieressä; `pred-1` toistaa vertailun johtopäätöksen. Oppilas voi vastata pelkällä edellisellä kysymyksellä. Jos tunti tuntuu pitkältä, tee `pred-1` valinnaiseksi.
- lesson.md:260 — "Kummassakin on kaksi numeroa, joten tulokset annetaan kahdella merkitsevällä numerolla" on raskas lukijalle; lyhennä: "Tulokset annetaan kahdella merkitsevällä numerolla, koska $V$ ja $M$ on annettu kahdella."
- inquiry.json `exp-1` intro — pitkä ohjeteksti (nollaus, 2 s odotus, N-rivi Kokeeseen 2) tiivistettävä luettelomuotoon puhelimella.

## Checked
- Polku: kertaus (Boyle) -> ennuste (N kaksinkertaistuu) -> punnitus -> koe 1 ja 2 -> taulukko -> R -> johtopäätös; alun kysymys (helium vs. ilma) vastataan vasta sitoutumisen jälkeen; slotin tavoitteet täyttyvät.
- Ennuste on kiistettävissä: kaikki neljä vaihtoehtoa mallintavat todellisen virheen, ja koe 1 voi kumota "paine ei muutu" ja "nelinkertaistuu".
- Simulaatio (sim-t50-390, lab-1280): paine syntyy lasketuista osumista, ennustetta ei näytetä; säätimet ja lukema ymmärrettävät puhelimella, laajalla näytöllä sim vierekkäin kokeiden kanssa.
- Koe 2 (T=600 K, etsi N) vaatii päättelyn, ei pelkkää kaavan toistoa; vaihtoehtojen palaute korjaa virheet (esim. 200, 71, 25).
- Muuttujien hallinta: koe 1 lukitsee T ja V; koe 2 lukitsee T ja V, vertaa riviin N=100.
- Kuvat (fig-3 ym.): tunnistettavia, värit eivät ainoa koodi (massapalkit nimetty), alt-tekstit antavat saman tiedon.
- Esimerkki porrastettu (tunnetut, periaate, kaava, muunnokset, sijoitus, tulos, järkevyys); luvut tarkistettu (n=0,2073 mol, m=0,83 g).
- Tarkista: käsite- ja kelvin-tehtävät testaavat harhakäsityksiä; explain-kriteerit havaittavia ja vastaavat kysymystä.
- Poistumislippu testaa ydinideaa (n=pV/RT, kelvinmuunnos); ratkaisu seurattavissa.
- Suomi: termit sanaston mukaiset; ei estäviä virheitä. Työmäärä noin tunti (valinnaiset erottuvat).
