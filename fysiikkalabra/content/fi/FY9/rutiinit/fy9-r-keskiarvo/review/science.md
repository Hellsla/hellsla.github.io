VERDICT: PASS
CONTENT-HASH: 5b9d843cf80b346f

## Blocking
- Ei estäviä. Kierroksen 1 kohta 1 (eri kappaleiden punnitus esitettynä toistettuna mittauksena) on korjattu kaikilla kolmella kielellä. Nyt punnitaan sama peruna, sama omena tai sama kananmuna neljä kertaa. Periaate "Toistettujen mittausten paras arvio on keskiarvo" pitää siis paikkansa. Alueet on kavennettu: peruna $116$–$122\,\text{g}$, omena $155$–$161\,\text{g}$, muna $58{,}0$–$59{,}9\,\text{g}$.

## Polish
- muna: tarkkuusvaa'an toistohajonta on tyypillisesti noin $0{,}1\,\text{g}$:n luokkaa, mutta rivien vaihteluväli on enintään $1{,}9\,\text{g}$. Tämä on suurta, muttei väärä fysikaalinen kuva. Keittiövaa'alla vaihteluväli $6\,\text{g}$ on uskottava.
- Kierroksen 1 polish-kohta juoksusta on korjattu ("Mittaat sekuntikellolla").

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: 5b9d843cf80b346f.
- Kävin läpi muutokset kierroksen 1 jälkeen: massa-alueet, kuusi massa-testiä, tilanteet (fi, en, fi-easy), Järkevyys-lauseet ja fi-easyn otsikon "Onko järkevä?".
- Rakensin taulukon uudelleen ja laskin kaikki 900 riviä omalla kaavallani $(x_1+x_2+x_3+x_4)/4$ (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Poikkeamia 0.
- Laskin itse kaikki 22 testiä, myös muutetut, esim. $(116+117+120+122)/4=118{,}75\to119$ ja $(58{,}2+58{,}7+59{,}4+59{,}7)/4=59{,}0$. Poikkeamia 0.
- Vastausten vaihteluvälit: peruna $117$–$121\,\text{g}$, omena $156$–$160\,\text{g}$, muna $58{,}1$–$59{,}8\,\text{g}$. Muut kontekstit ennallaan.
- Kaikki keskiarvot jäävät kymmenpotenssin rajan alle, joten kolme merkitsevää numeroa on edelleen oikein.
