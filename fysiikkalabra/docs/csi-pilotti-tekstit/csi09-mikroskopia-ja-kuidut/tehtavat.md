# Mikroskopia ja biologiset kuidut: tehtävät ja malliratkaisut

Tasot: **Perus**, **Soveltava**, **Haastava**. Ydintehtävät ovat 2, 3 ja 5. Kaikki aineistot ovat keksittyjä esimerkkejä. Laskut: `tarkista.py`.

## 1. Kokonaissuurennus (Perus)

Mikroskoopin okulaarin suurennus on $10\times$ ja objektiivin $40\times$.

a) Mikä on kokonaissuurennus?

b) Miksi pelkkä suurennus ei riitä kuidun halkaisijan määrittämiseen?

**Vihjeet.** (1) Miten kaksi peräkkäistä suurennusta yhdistetään? (2) Mitä muuta pituuden mittaamiseen tarvitaan kuin suurennettu kuva?

### Malliratkaisu

**Annettu:** okulaari $10\times$, objektiivi $40\times$

**Kysytty:** a) kokonaissuurennus, b) miksi se ei riitä mittaamiseen

**Periaate:** Objektiivi muodostaa suurennetun kuvan, jota okulaari suurentaa lisää, joten suurennukset kerrotaan keskenään.

**Kaava:** $M = M_\text{objektiivi} \cdot M_\text{okulaari}$

**Muunnokset:** Ei tarvita.

**Sijoitus:** $M = 40 \cdot 10 = 400$

**Vastaus:** a) Kokonaissuurennus on $400\times$. b) Suurennus kertoo, kuinka monta kertaa suuremmalta kohde näyttää, mutta silmällä ei voi lukea kuvan kokoa millimetreinä. Mittaamiseen tarvitaan asteikko, joka näkyy samassa kuvassa, ja asteikko pitää kalibroida tunnetulla pituudella.

**Järkevyys:** Jos $20\,\text{µm}$:n kuitu suurennetaan $400$-kertaiseksi, se näyttää $8\,\text{mm}$:n levyiseltä. Se on helppo nähdä mutta mahdoton mitata ilman asteikkoa.

## 2. Kalibrointikerroin (Perus, ydintehtävä)

Okulaarimikrometrin $80$ jakoväliä vastaa objektimikrometrin pituutta $0{,}20\,\text{mm}$. Kuidun leveys on samalla objektiivilla $6{,}0$ jakoväliä.

Mikä on kalibrointikerroin ja kuidun halkaisija?

**Vihjeet.** (1) Muunna tunnettu pituus mikrometreiksi. (2) $k = \dfrac{L}{n_L}$. (3) $d = 2{,}5\,\text{µm} \cdot 6{,}0$.

### Malliratkaisu

**Annettu:** $L = 0{,}20\,\text{mm}$ vastaa $n_L = 80$ jakoväliä; kuidun leveys $n = 6{,}0$ jakoväliä

**Kysytty:** kalibrointikerroin $k$ ja halkaisija $d$

**Periaate:** Okulaarin asteikko kalibroidaan tunnetulla pituudella. Kerroin kertoo yhden jakovälin pituuden tällä objektiivilla.

**Kaava:** $k = \dfrac{L}{n_L}$ ja $d = k\,n$

**Muunnokset:** $0{,}20\,\text{mm} = 0{,}20 \cdot 1000\,\text{µm} = 200\,\text{µm}$

**Sijoitus:** $k = \dfrac{200\,\text{µm}}{80} = 2{,}5\,\text{µm}$ jakoväliä kohti ja $d = 2{,}5\,\text{µm} \cdot 6{,}0 = 15\,\text{µm}$

**Vastaus:** Kalibrointikerroin on $2{,}5\,\text{µm}$ jakoväliä kohti ja kuidun halkaisija $15\,\text{µm}$.

**Järkevyys:** Halkaisija on millimetrin sadasosien luokkaa, kuten ohuelle tekstiilikuidulle sopii. Puolen jakovälin lukutarkkuus vastaa noin $1\,\text{µm}$.

## 3. Halkaisija kuvasta (Soveltava, ydintehtävä)

Mikroskooppikuvassa objektimikrometrin väli $0{,}10\,\text{mm}$ on $236$ kuvapistettä pitkä. Samalla objektiivilla ja zoomauksella otetussa kuvassa kuidun leveys on $42$ kuvapistettä. Kuidun kumpikin reuna voidaan osoittaa yhden kuvapisteen tarkkuudella, joten leveyden epävarmuus on $2$ kuvapistettä.

Mikä on kuidun halkaisija epävarmuuksineen?

**Vihjeet.** (1) Kuinka monta mikrometriä yksi kuvapiste vastaa? (2) $d = \dfrac{L\,n}{n_L}$. (3) Epävarmuus: $\dfrac{100\,\text{µm}}{236} \cdot 2$.

### Malliratkaisu

**Annettu:** $L = 0{,}10\,\text{mm}$ vastaa $n_L = 236$ kuvapistettä; kuidun leveys $n = 42$ kuvapistettä; $\Delta n = 2$ kuvapistettä

**Kysytty:** $d$ ja $\Delta d$

**Periaate:** Kuvan mittakaava kalibroidaan samoin kuin okulaarin asteikko: tunnettu pituus kertoo, kuinka pitkää matkaa yksi kuvapiste vastaa. Kalibrointi pätee vain samalla objektiivilla ja zoomauksella otettuihin kuviin.

**Kaava:** $k = \dfrac{L}{n_L}$, $d = k\,n$ ja $\Delta d = k\,\Delta n$

**Muunnokset:** $0{,}10\,\text{mm} = 100\,\text{µm}$

**Sijoitus:** $k = \dfrac{100\,\text{µm}}{236} = 0{,}424\,\text{µm}$ kuvapistettä kohti. $d = 0{,}424\,\text{µm} \cdot 42 = 17{,}8\,\text{µm}$ ja $\Delta d = 0{,}424\,\text{µm} \cdot 2 = 0{,}85\,\text{µm}$.

**Vastaus:** Kuidun halkaisija on $18 \pm 1\,\text{µm}$.

**Järkevyys:** Kuitu on vajaa viidesosa kalibrointivälistä ($42$ kuvapistettä $236$:sta), ja tulos on vajaa viidesosa $100\,\text{µm}$:stä. Kuvasta lukutarkkuus on parempi kuin okulaarin asteikolta, mutta epätarkka kuva voi leventää kuitua enemmän kuin kaksi kuvapistettä.

## 4. Näkökentän menetelmä (Soveltava)

Mikroskoopissa ei ole asteikkoa. Ryhmä mittaa läpinäkyvällä viivaimella, että $4\times$-objektiivilla näkökentän halkaisija on $4{,}5\,\text{mm}$. Sitten se vaihtaa $40\times$-objektiiviin ja arvioi, että kuitu on noin $\tfrac{1}{25}$ näkökentän halkaisijasta. Arvio voi yhtä hyvin olla $\tfrac{1}{20}$ tai $\tfrac{1}{30}$.

Kuinka suuri kuidun halkaisija on tämän arvion mukaan, ja kuinka epävarma tulos on?

**Vihjeet.** (1) Miten näkökenttä muuttuu, kun suurennus kasvaa kymmenkertaiseksi? (2) Näkökentän halkaisija on kääntäen verrannollinen suurennukseen. (3) Laske halkaisija osuuksilla $\tfrac{1}{20}$, $\tfrac{1}{25}$ ja $\tfrac{1}{30}$.

### Malliratkaisu

**Annettu:** näkökentän halkaisija $D_4 = 4{,}5\,\text{mm}$ objektiivilla $4\times$; kuitu on noin $\tfrac{1}{25}$ näkökentästä objektiivilla $40\times$ (arvion rajat $\tfrac{1}{20}$ ja $\tfrac{1}{30}$)

**Kysytty:** kuidun halkaisija ja sen epävarmuus

**Periaate:** Kun suurennus kasvaa, näkökenttä pienenee samassa suhteessa. Kuidun koko saadaan sen osuutena näkökentän halkaisijasta.

**Kaava:** $D_{40} = D_4 \cdot \dfrac{4}{40}$ ja $d = p\,D_{40}$, missä $p$ on kuidun osuus näkökentästä

**Muunnokset:** $4{,}5\,\text{mm} = 4500\,\text{µm}$

**Sijoitus:** $D_{40} = 4500\,\text{µm} \cdot \dfrac{4}{40} = 450\,\text{µm}$. $d = \dfrac{450\,\text{µm}}{25} = 18\,\text{µm}$. Rajoilla $\dfrac{450\,\text{µm}}{30} = 15\,\text{µm}$ ja $\dfrac{450\,\text{µm}}{20} = 22{,}5\,\text{µm}$.

**Vastaus:** Kuidun halkaisija on noin $18\,\text{µm}$, ja arvio on välillä $15$–$23\,\text{µm}$.

**Järkevyys:** Suuruusluokka on sama kuin asteikolla mitatuilla kuiduilla, mutta väli on monta kertaa leveämpi kuin okulaarimikrometrillä. Menetelmä riittää erottamaan hyvin ohuen kuidun paksusta, mutta ei kahta lähes yhtä paksua kuitua. Lisäksi objektiivien todellinen suurennussuhde voi poiketa hieman merkitystä.

## 5. Keskiarvo ja keskihajonta (Soveltava, ydintehtävä)

Vertailukankaasta mitataan kahdeksan kuidun halkaisijat: $12$, $14$, $13$, $15$, $12$, $13$, $16$ ja $13\,\text{µm}$.

Laske halkaisijan keskiarvo ja otoskeskihajonta. Mitä keskihajonta tässä kuvaa?

**Vihjeet.** (1) Laske ensin summa. (2) Laske jokaisen arvon poikkeama keskiarvosta ja korota se toiseen. (3) Jaa neliöiden summa luvulla $N - 1 = 7$ ja ota neliöjuuri.

### Malliratkaisu

**Annettu:** kahdeksan halkaisijaa, $N = 8$

**Kysytty:** $\overline{d}$ ja $s$

**Periaate:** Keskiarvo kuvaa jakauman paikkaa ja otoskeskihajonta sen leveyttä. Otoksesta laskettaessa neliöiden summa jaetaan luvulla $N - 1$.

**Kaava:** $\overline{d} = \dfrac{d_1 + \dots + d_N}{N}$ ja $s = \sqrt{\dfrac{(d_1 - \overline{d})^2 + \dots + (d_N - \overline{d})^2}{N - 1}}$

**Muunnokset:** Ei tarvita.

**Sijoitus:** Summa on $108\,\text{µm}$, joten $\overline{d} = \dfrac{108\,\text{µm}}{8} = 13{,}5\,\text{µm}$. Poikkeamat keskiarvosta ovat $-1{,}5$; $0{,}5$; $-0{,}5$; $1{,}5$; $-1{,}5$; $-0{,}5$; $2{,}5$ ja $-0{,}5\,\text{µm}$. Niiden neliöiden summa on $14{,}0\,\text{µm}^2$, joten $s = \sqrt{\dfrac{14{,}0\,\text{µm}^2}{7}} = 1{,}41\,\text{µm}$.

**Vastaus:** Keskiarvo on $13{,}5\,\text{µm}$ ja keskihajonta $1{,}4\,\text{µm}$.

**Järkevyys:** Useimmat arvot ovat välillä $12$–$15\,\text{µm}$ eli noin yhden keskihajonnan päässä keskiarvosta. Keskihajonta kuvaa sekä kuitujen todellista paksuusvaihtelua että mittauksen lukutarkkuutta. Kahdeksan kuitua on pieni otos: kahdellakymmenellä jakauman muoto näkyisi paremmin.

## 6. Retkipeiton kuidut (Haastava)

Luokan retkipeitto katoaa leirikoulussa ja löytyy bussin takapenkiltä. Peitosta otetaan teippinäyte. Vertailuna ovat kolmen oppilaan takit: A:n punainen villatakki, B:n musta polyesteritakki ja C:n keltainen puuvillahuppari. Bussin penkkien kangas on mustaa polyesteriä. Mukana on kontrolliteippi, jolla ei otettu näytettä peitosta.

| Näyte | punainen villa | musta polyesteri | keltainen puuvilla | ei tunnistettu |
|---|---|---|---|---|
| peitto | $7$ | $12$ | $0$ | $3$ |
| kontrolli | $0$ | $1$ | $0$ | $0$ |

Arvioi väitteet:

1. ”Peitossa oli seitsemän kuitua, jotka sopivat punaiseen villaan.”
2. ”B on käsitellyt peittoa eniten, koska mustaa polyesteriä on eniten.”
3. ”C ei ole koskenut peittoon.”
4. ”A vei peiton bussiin.”

**Vihjeet.** (1) Mikä väite toistaa vain taulukon? (2) Mistä kaikkialta musta polyesterikuitu voi olla peräisin? (3) Mitä kuitu kertoo ajasta?

### Malliratkaisu

**Väite 1** on havainto, ja aineisto tukee sitä: taulukossa on seitsemän kuitua, jotka luokiteltiin punaiseksi villaksi, eikä kontrollissa ole yhtään sellaista. Väite ei nimeä vaatetta eikä henkilöä.

**Väite 2** ei ole perusteltu. Mustaa polyesteriä on myös bussin penkeissä, joilla peitto makasi, joten kuidut voivat olla penkistä. Lisäksi kontrollissa on yksi musta polyesterikuitu: tätä kuitutyyppiä pääsee teippiin jo käsittelyssä. Musta polyesteri on hyvin yleinen kangas, joten se erottelee huonosti.

**Väite 3** ei seuraa aineistosta. Keltaista puuvillaa ei löytynyt tästä näytteestä, mutta se ei osoita, ettei kosketusta ollut: kaikista kankaista ei irtoa kuituja, ja teippi kerää vain osan. Oikea muotoilu on ”näytteestä ei löytynyt keltaista puuvillaa”.

**Väite 4** on johtopäätös teosta, eikä kuitutulos tue sitä. Punaiset villakuidut sopivat A:n takin kankaaseen, mutta myös muihin punaisiin villavaatteisiin. Kuidut ovat voineet tarttua peittoon aiemmin leirikoulun aikana, kun peittoa käytettiin luvallisesti, tai siirtyä välikäden kautta. Kuitu ei ajoita kosketusta eikä kerro, kuka peiton siirsi.

**Yhteenveto:** aineisto tukee väitettä 1. Muut väitteet sanovat enemmän kuin näyte ja kontrolli yhdessä sallivat. Lisätutkimukseksi sopisi näyte bussin penkistä ja toisesta, käyttämättömästä peitosta.
