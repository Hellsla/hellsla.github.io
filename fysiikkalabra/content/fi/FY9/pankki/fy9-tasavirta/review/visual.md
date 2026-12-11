VERDICT: PASS
CONTENT-HASH: 2d840ca1629684a3

Kierros 1. Yksikkö fy9-tasavirta, 28 tehtävää, fi, fi-easy ja en; sivua ei ole, joten arvioitiin lähdeteksti ja 19 viitattua kuvaa (renderöity `figcat.py render`, katsottu Chromella ilman sivuston CSS:ää ja KaTeXia, joten kaavioiden johdot ja LaTeX-nimiöt arvioitiin kuvausten ja nimiöiden perusteella). Skriptillä kaikissa kolmessa kielessä: `$`-parit parilliset, ei ohjausmerkkejä, `\text` ehjä, ei paljaita yksiköitä, ei `×`, ei `·` `\text`:n sisällä, desimaalipilkku fi/fi-easy ja piste en; luvut, vastaukset, oikeat vaihtoehdot ja virhearvot täsmäävät kielten välillä. Kuvien luvut täsmäävät kysymyksiin (p-1, p-5, p-7, p-9, p-10, p-11, p-15, p-19, p-21, p-22, p-23, p-24, p-25, p-26, p-27, p-28 ja p-2:n virheellinen kaavio), eikä kuva paljasta vastausta. Laskut tarkistettu esitystapaa varten: ketjut ovat johdonmukaisia.

## Blocking
(ei ole)

## Polish
- [Minor] p-17 virhevalinta 1.0 (fi, fi-easy, en) — "sisäisen resistanssin arvon $0{,}50$ virralla kertomatta": luvulla ei ole yksikköä ja virke on kömpelö; "Vähensit lähdejännitteestä pelkän sisäisen resistanssin $0{,}50\,\Omega$ kertomatta sitä virralla."
- [Minor] p-17 fi Sijoitus — tulos "$1{,}40\,\text{V}$" mutta kysymyksen tiedot ovat kahden numeron tarkkuudella ja vastaus on $1{,}4\,\text{V}$; yhdenmukaista "$1{,}4\,\text{V}$".
- [Minor] p-23 Ratkaisu — kustannuksen tunnus $C$ voi sekoittua kapasitanssiin ja coulombiin; harkitse tunnusta $K$ (huom. kurssin merkintätapa).
- [Minor] p-16 fi Päätelmä — "Akkujen energioita vertaillaan vasta jännite mukaan lukien" on kömpelö; "Akkuja voi verrata energian kannalta vasta, kun otetaan huomioon myös jännite."
- [Minor] p-15 — "$0$–$0{,}25\,\text{h}$": yksikkö vain jälkimmäisessä luvussa; kirjoita $0\,\text{h}$–$0{,}25\,\text{h}$ tai "$0\ldots 0{,}25\,\text{h}$".

Kierros 2. Tarkistettu diff `HEAD~1` kaikissa kolmessa kielessä ja skriptillä uudelleen (JSON ehjä, `$`-parit parilliset, ei `×`, ei `·` `\text`:n sisällä). Muutokset (suoraa jatkamalla leikkaus; virta akun läpi plusnavasta miinusnapaan, en vastaavasti) ovat selkeitä ja yhdenmukaisia kielten välillä. Uusi Minor: fi p-?? (Lamppu A -palaute) toistaa "jossa jännite on sama" kahdesti; "…silloin, kun jännite on sama, esimerkiksi rinnankytkennässä ($P = U^2/R$)." Blocking: ei ole. Kierroksen 1 Polish-kohdat voivat odottaa; kuvat eivät muuttuneet.

Scores: illustrations 4 · typography 5 · Finnish 4 · accessibility 4
