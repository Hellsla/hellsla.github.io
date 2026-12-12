VERDICT: PASS
CONTENT-HASH: e5d2b6997ba3086d

Kierros 1. Luettu kaikki 28 tehtävää kolmessa kielessä (fi, fi-easy, en): kysymykset, vaihtoehdot, virhepalautteet, virhearvot ja ratkaisut. Taso 1 (p-1…p-18) on yhden kaavan, kuvaajan luvun tai käsitteen rutiinia alle kahdessa minuutissa; taso 2 (p-19…p-28) vaatii kuvaajan luvun ja usean vaiheen (kulmakerroin -> B tai N/l, kulman sini, vuon etumerkin vaihto, häviöteho, hilayhtälö kulman kautta) tai perustellun päättelyn (p-26, p-27). Aiheet (magneettivoima, induktio, vaihtovirta, valo, polarisaatio, hila, säteily) jakautuvat hyvin ja choice/numeric-jakauma on vaihteleva. Lukuarvot ja virhearvot laskettu uudelleen kaikille numeerisille tehtäville (p-10…p-25): vastaukset ja virhearvot täsmäävät (esim. p-10 96,12 fN / 320,4 / 1068; p-14 12,0 V / 4408 / 120; p-22 0,587 T / 0,293 / 0,339; p-24 16,5 kW / 1,5125e6 / 0,3636; p-25 420 nm / 840 / 486); p-28:n harhavaihtoehtojen sinit täsmäävät. Fysiikka on oikein (p-2:n voiman suunta, Lenz, trafo, Wien, hila). Virhepalautteet nimeävät virheen ja opettavat, eikä vihjeissä paljastu vastausta. fi-easy on lyhytlauseista ja sisällöltään sama; en on luonteva; kaikki luvut ovat kolmessa kielessä samat (tarkistettu koneellisesti) ja scripts/pankki.py check on ok.

## Blocking
- Ei ole.

## Polish
- p-5 ja p-13 käyttävät samaa kuvaa (fy7-5/flux-task); p-13 ja p-23 ovat lähes sama tehtävä (p-23:ssa vain vuon etumerkki vaihtuu). Vaihda p-5:n kuva tai lukukohta, jotta kuvat vaihtelevat.
- p-3 (fi, fi-easy, en): kysymys kuvailee kuvan viivat ("kaartuvat poispäin toisistaan, eivätkä kulje magneetista toiseen"), joten vastaus ratkeaa tekstistä ilman kuvaa. Jätä kuvaus kuvaan ja kysy vain "Mitä kuvan kenttäviivat kertovat navoista?".
- p-6 ja p-8: oikea vaihtoehto on selvästi pisin ja teknisin. Lyhennä oikeaa tai pidennä harhoja.
- p-21 (fi): "sovitettu suora kulkee pisteen (5,0 A; 1,50 g) kautta" ei yksin määritä kulmakerrointa; ratkaisu olettaa suoran kulkevan origon kautta. Kirjoita "kulkee origon ja pisteen ... kautta". Teksti antaa jo luettavan arvon, joten kuva ei ole välttämätön; jätä arvo kuvaan.
- p-26 (fi): "E on kutakuinkin verrannollinen suureeseen cos^2 theta" ja "verrannollisuus pätee", vaikka suora ei kulje origon kautta (15 lx). Tarkempi: "E riippuu lineaarisesti suureesta cos^2 theta".
- p-28: taso 2 -merkintä on liioiteltu, koska tehtävä on yksi kuvaajan luku (+ tarkistus); tehtävä on tasoltaan lähellä tasoa 1. Voi muuttaa tasoksi 1 tai lisätä vaihe (esim. kriittinen kulma timantille n = 2,42 kuvan ulkopuolelta).
- p-18 (ratkaisu): "kappale hehkuu punertavana" ja "uunin kuumalla pinnalla" ovat epätarkkoja 2400 K:lle (keltaoranssi, hehkulanka); muotoile "kuten hehkulangan lämpötila".
- p-11 (ratkaisu): "yhden suklaalevyn painon luokkaa" on epätarkka (0,48 N ~ 50 g); poista tai kirjoita "noin 50 gramman painon".
- p-26 ja p-28: sekä p-26:ssa oikea vaihtoehto on pisin että p-27:ssa; p-26:n harhavaihtoehdot ovat ilmeisen heikkoja, mutta palautteet ovat opettavia.
- p-17 (virhepalaute 1): "Käytit aallonpituutta mikrometreinä. 650 nm = 650e-9 m, ei 1e-6 m" on sekava; kirjoita "Käytit 650 nm = 650e-6 m; oikein 650e-9 m".

Kierros 2. Delta-tarkistus: git diff HEAD -- content muuttaa kolmessa tiedostossa (fi, fi-easy, en) tasan yhden rivin, tehtävän p-18 viimeisen ratkaisuvaiheen "Järkevyys"/"Reasonableness", jossa "$2\,100\,^\circ\text{C}$" on nyt "$2100\,{}^{\circ}\text{C}$"; ympäröivä teksti on sana sanalta ennallaan eikä muita rivejä ole muutettu (docs/clipped-formulas/FY9.tsv on generoitu apulista, ei sisältöä). Lasku: 2,898e-3 / 1,2e-6 = 2415 K, josta 2415 - 273,15 = 2141,85 degC, joten "noin 2100 °C" on oikein pyöristettynä. Kaava on kelvollista LaTeXia: {}^{\circ} on KaTeXin vakiomuoto asteelle ja \text{C} sekä \, ovat tuettuja. Pedagogiset havainnot kierrokselta 1 pätevät ennallaan.
