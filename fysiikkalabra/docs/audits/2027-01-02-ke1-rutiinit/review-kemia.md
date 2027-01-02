VERDICT: FAIL

Kohteena `ehdotukset.md`. Esimerkkien lopputulokset ovat oikein; korjattavaa on väitteissä, rajoissa ja merkinnöissä.

## Pakko korjata

1. **Pohja 7, palaute A (A).** "Yhtä kaavayksikköä kohti vettä on useampi mooli." → "Yhtä moolia kohti kidevedellistä ainetta on useampi mooli vettä." Kaavayksikköä kohti on molekyylejä, ei mooleja.
2. **Pohja 7, Kaava (A).** $n(\text{vesi}) = n \cdot m/M$: *n* on sekä ainemäärä että kideveden kerroin. → kertoimelle oma tunnus, esim. $x$: $n(\ce{H2O}) = x \cdot m/M$; sama Periaatteeseen ja virhearvoihin.
3. **Pohja 11, Järkevyys (A).** "korkeintaan muutamia kymmeniä grammoja": alueella tulee jopa 242 g, ja glukoosilla yli puolet arvoista ylittää 50 g. Oikea vastaus näyttäisi väärältä. → vertaa massaan, joka olisi litrassa liuosta ($cM$).
4. **Pohja 1, arvot (A).** "väliltä 3–146" → A 4–146, B 7–238, C 3–92.
5. **Pohja 6, esimerkki 4 (A).** $9{,}60\cdot10^{22}$ on alueen $1{,}00\cdot10^{23}$–$6{,}00\cdot10^{24}$ ulkopuolella. → vaihda luku tai alaraja.
6. **Pohja 10A, KNO$_3$ (B).** Enimmillään 2,86 mol/l (0,300 mol, 105 ml). Huoneenlämmössä (20 °C) kylläinen liuos on noin 2,7–2,8 mol/l (muistitieto, tarkista taulukosta). → rajoite $c \le 2{,}0$ mol/l KNO$_3$:lle.
7. **Pohjat 8B ja 9, arvot (A).** Kahden numeron kokonaisluku ≥ 100 pudotetaan (`rutiini.py` `make_instance`, "monitulkintainen-lahtoarvo"). 8B:n $m$ ja 9A:n ja 9B:n $m_1$: kelpaavia arvoja 0, joten tehtäviä ei synny. → $m$ kolmella numerolla, vastaus kahdella. Sama koskee 8A:n ja 9A:n vesimassoja ≥ 100 g.
8. **Pohja 9, merkintä.** $p_1$, $p_2$ Kaava-vaiheessa → sanat: massaprosentti(NaCl) (B 1168).
9. **Suureyhtälö ja sijoitus (B 1162).** Pohja 9: $m(\text{aine})$ alkaa luvuista (esim. 1–3), ja esim. 3:n $m_2$:sta puuttuu sijoitus $18\,\text{g}$. Pohja 7 esim. 2: viimeisestä rivistä puuttuvat luvut yksiköineen.

## Suositus

- **Pohja 4B:** "kerroin vain ensimmäiseen" poikkeaa oikeasta 1,7 % (Mg(OH)$_2$), 2,6 % (Al(OH)$_3$) ja 3,1 % ((NH$_4$)$_2$SO$_4$). Sivu sanoo alle 5 %:n erosta "Lähellä" (`virhe.js`), joten palaute näkyy vain Ca(NO$_3$)$_2$:lla. Lisää esim. Al$_2$(SO$_4$)$_3$-tyyppisiä aineita (ei samaa: ke1-7-L2-07). Pohja 4 puuttuu tarkistustaulukosta.
- Pohja 4, tavoite: "kertoimien" → "alaindeksien".
- Toistot: Cu elektronit (1C) = ke1-4-L1-07; Na-23 (1A) ja Ca$^{2+}$ (3A) ovat lukujen esimerkkejä; CuSO$_4$·5H$_2$O 12,5 g (7A) = ke1-7-L2-05. Rajaa pois.
- Pohja 3: Be$^{2+}$ pois (berylliumin yhdisteet ovat pääosin kovalenttisia). Li$^+$ saa heliumin rakenteen, ei kahdeksaa: täsmennä palaute.
- Pohja 2, Kaava: "M (8)" → "M:lle tulee 8", kuten luvussa; M:lle mahtuisi 18.
- Merkinnät kuten luvussa ke1-3: neutronit $N$, varaus $q$.
- Tarkka tulos: "=", ei "≈" (30 g, 9,0 %, 4,8 %, 75 g, 0,400 ja 0,300 mol/l).
- Esimerkit 8.2 (17,5) ja 12.1 (0,425) ovat tasapelejä, jotka generaattori pudottaa.
- **Turvallisuus:** NaOH (pohjat 5 ja 11) on syövyttävää, ja pohja 11 kuulostaa työohjeelta. Kirjoita laskuna ("Kuinka suuri massa tarvitaan?"). Mahdollinen turvallisuusohje vaatii opettajan luvan.

## Tarkistettu

- Oma skripti: esimerkkien moolimassat ja pohjien 5–12 vastaukset täsmäävät.
- Isotoopit todellisia; kuorijaot Z = 3–20; ionien varaukset; hydraattien kaavat; muiden liuosten liukoisuus.
- Moolimassat pyöristämättä, kertoimet ja aineen kaava näkyvissä, pieni l.
- Laajuus: "ainemäärä ja konsentraatio", "jaksollinen järjestelmä ja atomin rakenne elektronikuorimallin avulla", "puhtaat aineet, seokset ja erotusmenetelmät" (LOPS); massaprosentti tukimateriaalissa; Rf soveltavana (B 1168).

## Ei tarkistettu

- Atomimassat taulukkokirjasta: N, Mg, K ja Ba avoinna (opettaja). Toleranssi pohjassa 4 on opettajan päätös.
- Lopulliset ratkaisutekstit ja ulkoasu.
