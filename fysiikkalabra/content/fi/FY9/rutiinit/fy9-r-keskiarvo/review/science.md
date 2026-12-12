VERDICT: FAIL
CONTENT-HASH: a8fb2930947d8ab3

## Blocking
1. **A, määritelmä ja johdonmukaisuus. Variantti massa (peruna, omena, muna), fi, en ja fi-easy.** Tilanteissa punnitaan neljä *eri* kappaletta: "neljä samanlaista perunaa", "neljä omenaa", "neljä kananmunaa". Silti tilanne puhuu "mittaustuloksista", ja Periaate-vaihe sanoo "Toistettujen mittausten paras arvio on keskiarvo". Neljän eri munan massat eivät ole saman suureen toistettuja mittauksia. Niiden hajonta (esim. $56$–$64\,\text{g}$) on kappaleiden todellista vaihtelua eikä satunnaisvirhettä. Yksikön teoria taas määrittelee toistetun mittauksen saman suureen mittaamiseksi useaan kertaan ("Mittaat saman ajan viisi kertaa"), ja keskiarvo vaimentaa satunnaisvirhettä. Rutiini antaa siis väärän kuvan siitä, mikä toistettu mittaus on. Korjaus: punnitaan yksi kappale neljä kertaa, jolloin vaihteluväli on vaa'an luokkaa ($\pm 1$–$2\,\text{g}$, tarkkuusvaa'alla $0{,}1\,\text{g}$:n luokkaa). Toinen tapa: kysytään "kappaleen keskimääräinen massa", ja massa-variantin Periaate-vaihe kirjoitetaan uudelleen ilman sanoja "toistettu mittaus".

## Polish
- juoksu: neljä juoksua ovat neljä eri suoritusta. Hajonnassa on juoksijan vaihtelua eikä vain kellon epävarmuutta. Tämä menee tasolle sopivana, koska kysytään saman oppilaan juoksuaikaa. "Kello mittaa" on kuitenkin outo ilmaus: kello ei mittaa itse, joten "Mittaat sekuntikellolla" olisi parempi.

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: a8fb2930947d8ab3.
- Laskin uudelleen kaikki 900 riviä ja jokaisen virhearvon omilla kaavoillani (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Kaavat: $(x_1+x_2+x_3+x_4)/4$, virheinä summa ja $/3$. Poikkeamia 0.
- Laskin itse kaikki 22 käsin laskettua testiä, esim. $(14{,}0+14{,}0+14{,}3+14{,}4)/4=14{,}175\to14{,}2$ ja $(58{,}2+60{,}5+59{,}4+61{,}1)/4=59{,}8$. Kaikki täsmäävät.
- Merkitsevät numerot: kaikilla lähtöarvoilla on kontekstin sisällä sama desimaalimäärä, eikä mikään keskiarvo ylitä kymmenpotenssin rajaa. Siksi kolme merkitsevää numeroa on oikein ja vastaa myös desimaalisääntöä.
- Vastausten vaihteluvälit: heilahdus $14{,}1$–$14{,}9\,\text{s}$ (10 heilahdusta, $T\approx1{,}45\,\text{s}$ eli $\ell\approx0{,}5\,\text{m}$), pallo $0{,}602$–$0{,}695\,\text{s}$ (vapaa pudotus $2\,\text{m}$:stä: $\sqrt{2h/g}=0{,}639\,\text{s}$), juoksu $7{,}02$–$7{,}92\,\text{s}$ $50\,\text{m}$:llä, kirja $24\,\text{cm}$, kynä $17\,\text{cm}$, pöytä $120\,\text{cm}$, peruna $111$–$124\,\text{g}$, omena $151$–$164\,\text{g}$, muna $56$–$63\,\text{g}$. Kaikki ovat realistisia.
- Virhepalautteet ovat oikein. Järkevyys-vaihe (keskiarvo on pienimmän ja suurimman välissä) pitää paikkansa.
