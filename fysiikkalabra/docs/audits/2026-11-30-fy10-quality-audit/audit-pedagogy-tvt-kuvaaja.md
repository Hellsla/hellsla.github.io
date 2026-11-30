VERDICT: FAIL
CONTENT-HASH: 999e1646e6ee0566

# Pedagoginen audit: tvt-kuvaaja (Mittauspisteiden kuvaaja)

Tila: audit, ei portti. Luettu: guide.json, guide.md ja kuva fig-1 390 px:ssä (huono/hyvä kuvaaja, luettavissa). Graphical Analysis -käyttöliittymän valikkopolkuja en voinut tarkistaa; ne perustuvat tekstiin.

## Vahvuudet
Selkeä rakenne: tarve, vaiheet, virheet, tarkistuslista. Huono–hyvä-vertailu on opettavainen: puuttuvat akselit, murtoviiva ja litistynyt asteikko ovat kukin yksi tunnistettava virhe, ja hyvässä kuvaajassa on virhepalkit. Englanninkieliset valikkonimet on annettu suomalaisten rinnalla. Linkit sovitukseen ja epävarmuuteen eivät kopioi.

## Critical
Ei ole.

## Major
1. **Virhepalkkien suuruus jää auki.** Vaihe 5 ("Merkitse epävarmuus"): ohje kertoo vain, että *Näytä virhepalkit* otetaan käyttöön sarakkeen ominaisuuksista. Se ei sano, mistä palkin pituus tulee (vakio, prosentti vai oma sarake) tai miten se syötetään. Opiskelija saa palkit, mutta ei tiedä, mitä arvoa niille antaa. Tavoite "merkitsemään kuvaajaan mittausten epävarmuuden" ei täyty. Ehdotus: yksi lause, miten arvo annetaan ohjelmassa, ja viittaus [[ohje:tvt-epavarmuus]]:iin siitä, mistä arvo tulee. Tarkista ohjelmasta.
2. **Tavoite "valitsemaan asteikot perustellusti" jää ilman perusteluja.** Vaihe 3 kertoo asetukset (Automatic, Always Show 0, Manual), mutta ei sitä, miten valitaan sopivat rajat ja jaot (nollan näyttäminen vs. ei, kymmenen- tai kahden jaot) eikä käsin piirtämistä, vaikka ohje sanoo periaatteiden pätevän siihen. Opiskelija oppii nappien paikan, ei päätöstä.

## Minor
- Vaihe 1: esimerkki on $T^2$ ja $l$, mutta kuvakaappauksessa akselit ovat $V$ ja $m$. Mainitse, että kuvakaappaus on eri aineistosta (tämä sanotaan vasta kuvatekstissä "esimerkkiarvoja").
- Vaiheet 1 ja 3 ovat tiheitä (yli 120 sanaa). Jaa asetukset luetteloksi.
- Ei harjoitusta. Pieni taulukko ($l$, $T^2$, $\Delta T^2$), jonka opiskelija syöttää ja jonka kuvaajan hän vertaa hyvään, antaisi tarkistuksen.
- "Tarkista ennen kuin jatkat" -lista on hyvä; lisää kohta "kuvaaja vastaa kysymystä, johon sitä käytetään (akselit mallin mukaan)".

## Pisteet
2. Käsitteellinen selkeys: 4. Kuvaajan tarkoitus ja virheet on selitetty; virhepalkin merkitys vain osittain.
3. Pedagoginen vaikuttavuus: 3. Vaiheet ja virheet ovat mutta opiskelija ei tee mitään tarkistettavaa; kaksi tavoitetta (asteikko, epävarmuus) jäävät ohjeen varaan.
6. Kokeellinen päättely ja data: 3. Epävarmuus vain esitetään, ei opeteta määrittämään.
(TVT-ohjeet linkitetään eivätkä kopioidu: ok.)
