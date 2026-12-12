VERDICT: FAIL
CONTENT-HASH: 77f3304c87e85fa7

## Blocking
1. **A, merkitsevät numerot. Kaikki variantit, fi, en ja fi-easy.** Vastaus-vaihe sanoo: "Annetuissa arvoissa on {{sn}} merkitsevää numeroa, joten vastauksessa on {{sn}}". Lauseeseen tulee aina luku 3, mutta nollalukemassa $z$ on joka rivillä kaksi merkitsevää numeroa (`sn` 2). Lause on siis väärä jokaisella rivillä. Erotuksen tarkkuus määräytyy desimaaleista eikä merkitsevistä numeroista. Säännöllä "sama sn kuin $x$:llä" syntyy 42 riviä, joissa vastaukseen tulee keksitty desimaali:
   - keittiö 28 riviä, esim. $100\,\text{g}-25\,\text{g}$ → vastaus $75{,}0\,\text{g}$, oikein $75\,\text{g}$
   - kävelijä 14 riviä, esim. $10{,}0\,\text{s}-2{,}5\,\text{s}$ → vastaus $7{,}50\,\text{s}$, oikein $7{,}5\,\text{s}$

   Korjaus: perustelu tarkkuudella ("lukemat on annettu $0{,}1\,\text{g}$:n tarkkuudella, joten erotus annetaan samalla tarkkuudella"). Lisäksi alueet tai rajoite niin, ettei $x-z$ mene kymmenpotenssin alle (keittiö $x\ge 125$, kävelijä $x\ge 12{,}5$). Muissa kontekstissa $x$:llä ja $z$:lla on sama desimaalimäärä, eikä erotus ylitä rajaa, joten niiden luvut ovat oikein.

## Polish
- viivain: "Viivaimen pää on kulunut, joten asteikko alkaa vasta lukemasta $z$" kuvaa tilannetta, jossa kappale asetetaan viivaimen fyysiseen päähän. Malli toimii. "Kulunut" on kuitenkin outo syy: jos pää kuluu, viivain lyhenee ja asteikko alkaa *ennen* nollaa. Selkeämpää olisi kirjoittaa "viivaimen asteikko alkaa vasta $z\,\text{mm}$:n päästä viivaimen päästä".

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: 77f3304c87e85fa7.
- Laskin uudelleen kaikki 900 riviä ja jokaisen virhearvon omilla kaavoillani: $x-z$, virheinä $x+z$ ja $x$. Poikkeamia 0. Erikseen tarkistin jokaisen rivin desimaalisäännön, ja poikkeamat ovat vain yllä mainitut 42 riviä.
- Laskin itse kaikki 25 käsin laskettua testiä, esim. $99{,}9-6{,}0=93{,}9$, $3{,}00-0{,}99=2{,}01$ ja $199-25=174$. Kaikki täsmäävät.
- Vastausten vaihteluvälit: kirje $40$–$94\,\text{g}$, näyte $14$–$57\,\text{g}$, jauhopussi $75$–$187\,\text{g}$, vaunu $2{,}0$–$6{,}6\,\text{s}$, kuula $3{,}0$–$8{,}5\,\text{s}$, kävelijä $7{,}5$–$18{,}7\,\text{s}$, kynänpätkä, ruuvi ja tikku $12$–$92\,\text{mm}$. Kaikki ovat realistisia. Nollavirheet ovat suuria, mutta tehtävä on rutiini, ja suuri nollavirhe kuuluu sen ideaan.
- Periaate (nollavirhe siirtää jokaista lukemaa saman verran), Järkevyys-vaihe ($z>0$, joten tulos < lukema) ja molemmat virhepalautteet ovat fysikaalisesti oikein.
