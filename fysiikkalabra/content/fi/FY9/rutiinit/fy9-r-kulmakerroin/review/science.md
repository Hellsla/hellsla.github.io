VERDICT: FAIL
CONTENT-HASH: 7ef4ff75d6d3c6f8

## Blocking
1. **A, fysikaalinen malli. Variantti jousi (kaikki kontekstit), fi, en ja fi-easy.** Tilanne on "jousen venymä ja siihen tarvittava voima". Hooken lain mukaan $F=kx$, joten venymän funktiona piirretty suora kulkee (mittaustarkkuuden rajoissa) origon kautta. Pisteistä laskettu vakiotermi $F_1-kx_1$ on kuitenkin rivien mukaan $-3{,}50$…$+1{,}15\,\text{N}$, ja jäykässä kontekstissa se on aina negatiivinen ($-0{,}39$…$-3{,}50\,\text{N}$). Esimerkki testistä: $(0{,}0200\,\text{m};\,1{,}00\,\text{N})$ ja $(0{,}0500\,\text{m};\,8{,}00\,\text{N})$ antavat $k=233\,\text{N/m}$. Silloin nollavenymällä tarvittaisiin voima $-3{,}67\,\text{N}$, mikä on mahdotonta. Lisäksi palaute `jousi-origo` sanoo: "Tämä suora ei kulje origon kautta". Jousen $F(x)$-suoralle se opettaa väärin. Korjaus: $x$ on jousen pituus eikä venymä, jolloin vakiotermi saa olla mikä tahansa ja origo-virhe on aito virhe. Toinen tapa: pidetään venymä, valitaan pisteet lähelle suoraa $F=kx$ ja korvataan origo-virhe toisella.

## Polish
- nopeus: vakiotermi $s_1-kt_1$ on $-16{,}9$…$+5{,}5\,\text{m}$. "Kulkema matka" ei voi olla negatiivinen hetkellä $t=0$. Esimerkiksi pyöräilijä olisi kulkenut $0\,\text{m}$ hetkellä $1{,}9\,\text{s}$ ja $10\,\text{m}$ hetkellä $3{,}0\,\text{s}$, eli lähtenyt heti vauhdissa $9\,\text{m/s}$. Ehdotus: "paikka" tai "etäisyys lähtöpaikasta", tai rajoite $s_1\ge kt_1$.
- lampotila/huone: $\Delta T=3$–$8\,\text{K}$ on kokonaisista kelvineistä laskettu erotus, jossa on yksi merkitsevä numero. Silti vastaukseksi annetaan kolme merkitsevää numeroa (esim. $0{,}0600\,\text{K/min}$), ja perustelu on "Annetuissa arvoissa on 3 merkitsevää numeroa". Hyväksyntä on $\pm2\,\%$, joten tämä ei estä. Sama koskee lievempänä erotuksia $s_2-s_1$ ja $t_2-t_1$, kuten $10{,}0-3{,}00=7{,}0$. Ehdotus: lämpötilat yhden desimaalin tarkkuudella tai suuremmat erotukset.
- jousi: pehmeän ($22$–$49\,\text{N/m}$) ja keskijäykän ($42$–$112\,\text{N/m}$) jousen alueet menevät osin päällekkäin.

## Checked
- `rutiini-hash` oli sama alussa ja lopussa: 7ef4ff75d6d3c6f8.
- Laskin uudelleen kaikki 900 riviä ja jokaisen virhearvon omilla kaavoillani: $(y_2-y_1)/(x_2-x_1)$, käänteinen, $y_2/x_2$ ja $(y_2-y_1)/x_2$ (Decimal, ROUND_HALF_UP, 3 merkitsevää numeroa). Poikkeamia 0.
- Laskin itse kaikki 41 käsin laskettua testiä, esim. $57{,}0/8{,}50=6{,}71$, $7{,}00/0{,}0450=156$ ja $3/50{,}0=0{,}0600$. Kaikki täsmäävät.
- Vastausten vaihteluvälit: kävelijä $0{,}93$–$1{,}98\,\text{m/s}$, juoksija $2{,}2$–$4{,}8\,\text{m/s}$, pyöräilijä $4{,}6$–$9{,}1\,\text{m/s}$, kattila $4{,}9$–$8{,}9\,\text{K/min}$, kuumennettava neste $1{,}9$–$5{,}0\,\text{K/min}$, huone $0{,}06$–$0{,}26\,\text{K/min}$. Kaikki ovat realistisia. Jousivakiot ovat koulujousien luokkaa.
- Palautteet `kaanteinen` ja `vain-x2` ovat oikein. Palaute `origo` on oikein nopeudelle ja lämpötilalle, koska niiden suora ei kulje origon kautta.
