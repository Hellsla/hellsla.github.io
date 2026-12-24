VERDICT: PASS
CONTENT-HASH: c38c383eb8e2bf9b

## Blocking
Ei ole.

## Polish
- fy1-s2, Hyväksytään myös: "keskiarvon keskivirheellä. Päätelmä on sama: ero on epävarmuutta pienempi" ei ole tarkka. Keskivirheet ovat 0,031 s (teräs) ja 0,025 s (muovi), joten ero 0,03 s on niiden suuruinen; pienempi se on vain erotuksen keskivirheeseen 0,040 s verrattuna. b-kohdan vastaus sanoo asian oikein. Sama muoto tähänkin: "ero ei ole epävarmuutta selvästi suurempi".
- fy1-s1 d, 1. kriteeri: mittausväliksi annetaan vain 0,4–2,0 s, vaikka b-kohta hyväksyy myös pisteet t ≥ 0,6 s. Lisää "tai 0,6–2,0 s".

## Checked
- Luettu kokonaan packet-science.md, rivit 1–350 ja 346–502 (loppuun), sekä docs/physics-guardrails.md. Tiiviste sama alussa ja lopussa.
- fy1-s1 laskettu omalla skriptillä: luettu nopeus 0,80 m/s; sovitus 0,7998 m/s (t ≥ 0,4 s) ja 0,7993 m/s (t ≥ 0,6 s); vakiotermi −0,16 m; 7,83 m hetkellä 10 s; suurin poikkeama suorasta 1,95 mm. Kaikkiin pisteisiin sovitettu suora antaa 0,756 m/s, eli "liian pieni" on oikein. Rampin pisteet vastaavat tasaisesti kiihtyvää liikettä, jonka loppunopeus on 0,79 m/s, joten aineisto on ristiriidaton ja vakiotermin selitys oikea.
- fy1-s2: keskiarvot 2,37 s ja 2,40 s, vaihteluvälin puolikkaat 0,08 s ja 0,07 s, ero 0,03 s. Vaihteluvälin puolikasta ei esitetä keskiarvon epävarmuutena, eikä päällekkäisistä väleistä päätellä, että ajat ovat samat. Samankokoisten umpinaisten kuulien vierimisaika ei riipu massasta, joten aineisto sopii fysiikkaan. Kuulien massat sopivat teräkseen ja muoviin samalla koolla.
- fy1-s2 a: kuusi puutetta ovat aiheellisia, ja korjaukset poistavat ne; myös muut perustellut puutteet hyväksytään.
- fy1-s3: kriteerit vastaavat raportin osia.
- Pistesummat 12, 15 ja 14, kriteerien summat, yksiköt, merkitsevät numerot, laajuus ja keksittyjen aineistojen merkinnät kunnossa.
- Kuvaajan luvut tarkistettu figures.py:n koodista, ei kuvakaappauksista.
