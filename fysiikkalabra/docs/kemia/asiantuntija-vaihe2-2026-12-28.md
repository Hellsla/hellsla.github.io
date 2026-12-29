# Vaihe 2: kemian asiantuntijan arvio (2026-12-28)

VERDICT: FAIL

O = `docs/chemistry-guardrails.md`, S = `docs/kemia/ke1-7-suunnitelma.md`, T = tukimateriaali.

## Pakko korjata
1. **A. O r. 74 ja S r. 68: mooli.** Nyt: "Mooli on lukumäärän yksikkö"; "Lukumäärän yksiköt rinnakkain: pari, tusina, mooli". Korjaus: "Mooli on ainemäärän yksikkö: 1 mol sisältää 6,022 · 10²³ hiukkasta"; "Sovitut määrät rinnakkain: pari, tusina, mooli". Syy: *N*:n yksikkö on 1 (O:n oma taulukko, r. 44).
2. **B. O r. 55: atomimassa.** Nyt: "ei minkään yksittäisen atomin massa". Korjaus: "ei yleensä minkään yksittäisen atomin massa; jos alkuaineella on luonnossa vain yksi isotooppi (Al, Na, F), arvot ovat samat". S käyttää juuri alumiinia ja natriumia.
3. **B. O r. 61: tarkat luvut.** Nyt: "hiukkasten lukumäärät ovat tarkkoja". Korjaus: "yksitellen lasketut lukumäärät ovat tarkkoja; mitattu tai laskettu *N* (8,36 · 10²⁴) noudattaa lähtöarvojen tarkkuutta".
4. **A. O r. 31 ja 51: lähderivi.** T r. 737 kertoo moolitilavuuden määrittämisestä kokeellisena työnä. Korjaus: stoikiometria T r. 620–621; NTP T r. 723–724, *n* = *V*/*V*_m T r. 624–626.
5. **A. O r. 85: lähde.** T r. 164–174 tukee pitoisuutta, varoitusmerkintöjä ja suojausta, ei toimintaa vahingossa eikä jätteitä. Merkitse nämä K tai Talo.
6. **A. S r. 81: turvallisuusteksti.** Nyt: "eikä kemikaaleja; punnittua ei tarvitse maistaa". O r. 88: "eikä kemikaalien sekoittamista, mitään ei maisteta". Korjaus: O:n sanamuoto molempiin. Syy: vesi ja sokeri ovat kemikaaleja, "ei tarvitse" on lievempi kuin kielto, ja O r. 4 vaatii samat sanat. Opettaja hyväksyy ohjeen.

## Suositus
- O r. 37: "1 mol CaCl₂ → 2 mol Cl⁻" käyttää reaktionuolta. Parempi: "1 mol CaCl₂:a sisältää 1 mol Ca²⁺- ja 2 mol Cl⁻-ioneja".
- O r. 51: 22,41 dm³/mol on ideaalikaasun arvo; sano se. "Vain kaasu" koskee tätä arvoa, ei suuretta *V*_m.
- O r. 26: KE5:n muodostumisentalpiayhtälöissä tarvitaan myös murtolukukertoimia (½ O₂); lisää poikkeus ennen KE5:tä.
- S r. 49: summa on 342,296, joten "≈ 342,30".
- S r. 50: 250 g on P7:n mukaan kaksinumeroinen, vastaukset kolminumeroisia. Sano, että 250 g on vaa'an lukema.
- S r. 55: elintarvike on seos. "Elintarvikkeen sisältämän aineen (esim. suolan) ainemäärä".
- S r. 56: lisäravinnetehtävä ei saa antaa annosteluohjetta.
- S r. 36–37: ioniyhdisteet opetetaan vasta KE2:ssa. Lisää ioni pohjatietoihin (yläkoulu), selitä kaavayksikkö lyhyesti ja pidä kidevesi vain soveltavana (T r. 268–271).
- S r. 63–64: sano, mitä *N* laskee (NaCl: kaavayksiköt), ja pidä pisteen arvo samana molemmissa kupeissa.

## Tarkistettu
- **Luvut (oma skripti / suunnitelma):** sakkaroosi 342,296 / 342,30 g/mol; vesi 13,877 / 13,9 mol; *N* 8,357 / 8,36 · 10²⁴; NaCl 8,766 / 8,77 g (Na 22,99, Cl 35,45); Al 2,23 · 10²³ > Fe 1,08 · 10²³ atomia; *V*_m 22,414 (101,325 kPa) ja 22,711 dm³/mol (100 kPa).
- **Lähteet:** LOPS-lainaukset (`curriculum.json`), S:n T-lainaukset, muut T-rivit ja YTL:n yleisohje (avattu) pitävät paikkansa.
- **SI, IUPAC, CLP:** väitteet ovat vakiintuneen tiedon mukaisia.
- **Ladonta:** KaTeX 0.16.11; `\ce` ja `\pu` antavat virheen, muut esimerkit toimivat; `mathlayout.py` ei jaa nuolesta; `virhe.js` lukee yksiköt g/mol ja mol/l.

## Ei tarkistettu
SI-, IUPAC- ja CLP-asiakirjat, MAOL:n taulukkoarvot, mhchem-tiedoston koko, ääneenluku, 360 px:n näyttö. AVOIN-kohdat jäävät opettajalle.

## Tekijän korjaukset (2026-12-28)
Kaikki kuusi pakollista korjausta ja kaikki suositukset tehtiin. Korjattua tekstiä ei ole tarkistettu uudelleen, joten yllä oleva verdict koskee versiota ennen korjauksia.
