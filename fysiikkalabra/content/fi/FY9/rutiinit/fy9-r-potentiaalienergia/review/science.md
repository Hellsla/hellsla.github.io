VERDICT: PASS
CONTENT-HASH: 92aa4bb935a92abd

## Blocking
None.

## Polish
- Nollataso: Periaate puhuu "korkeudesta nollatason yläpuolella", mutta ratkaisu ei sano, mikä nollataso on. Hyllyssä ja telineessä lattia tai maa on luonteva taso. Kiipeilijällä ja vaeltajalla h on nousu lähtöpaikasta, joten laskettu suure on potentiaalienergia lähtöpaikkaan verrattuna (sen muutos). Ehdotus: lisää Annettu-vaiheeseen "nollataso: lattia / maa / lähtöpaikka".
- ep-g-cm, Järkevyys: "Pienen esineen energia on joulen kokoluokkaa". Väite pitää useimmissa riveissä (0,981–9,79 J), mutta 9 rivissä 300:sta vastaus on 10–17,6 J. Lause ei myöskään tarkista ilmentymää.
- ep-kj, Järkevyys: "… mikä sopii noin $m$ kg massan nostamiseen $h$ m" toistaa annetut tiedot eikä ole tarkistus.

## Checked
- `rutiini-hash` alussa ja lopussa sama: 92aa4bb935a92abd.
- Laskin uudelleen kaikki 900 riviä ja kaikki 3000 virhearvoa omilla kaavoillani (Decimal, ROUND_HALF_UP, sn laskettuna m:stä ja h:sta; g = 9,81 annettuna). Kaavat: $mgh$, $mgh/1000$ ja $(m/1000)g(h/100)$. Virheet raaka-arvoista: $mh$, $mgh^2$, $gh$, $mgh$ ("ei kJ" ja "ei muunnoksia"), $mgh/1000$ (vain g muunnettu), $mgh/100$ (vain cm muunnettu) ja $mh/10^5$. Poikkeamia 0. Palautteet nimeävät oikean puuttuvan muunnoksen. Esimerkiksi "ep-g-cm-ei-cm" $=mgh/1000$ tarkoittaa, että massa on muunnettu mutta korkeus ei, ja palaute sanoo juuri sen.
- Laskin itse kaikki 16 testiä, esim. 7,30 · 9,81 · 3,10 = 222 J; 730 · 9,81 · 11,3 = 80,9 kJ; 0,330 · 9,81 · 1,37 = 4,44 J. Kaikki täsmäävät, ja syötteet ovat kontekstiensa alueilla.
- Vastausten vaihteluväli: kirja 1,47–29,4 J, paketti 10,3–368 J, ämpäri 23,5–318 J, kiipeilijä 2,70–37,3 kJ, vesisäiliö 3,92–132 kJ, vaeltaja 58,9–883 kJ (nousu enintään 900 m), kirja (g, cm) 0,981–17,6 J, muki 2,94–8,78 J, omena 1,47–9,79 J. Kaikki ovat uskottavia.
- g = 9,81 m/s² yksikössä m/s². Nimi "painovoiman potentiaalienergia" ja symboli $E_\text{p}$ ovat oikein. ep-g-cm:n järkevyysrivi "painovoiman tekemä työ putoamisessa" pitää, kun kappale putoaa nollatasolle.
- `physics_phrases.py` kolmelle kielelle: ei osumia.
