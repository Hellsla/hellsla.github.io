# 69.5f: kuvapaketti opettajalle (FY9:n käsin tehdyt tason 1–2 tehtävät: fy9-sahkokentta ja fy9-tasavirta)

Tämä erä käyttää **vain olemassa olevia, jo hyväksyttyjä kuvia** (`figcat`-katalogin FY6-kuvat): uusia kuvia ei piirretty, joten opettajan kuvahyväksyntää ei tarvita (B 366). Tehtävä viittaa kuvaan tunnisteella (`figure`), ei liitä SVG:tä. Uusia kuvatiedostoja ei lisätty `docs/audits/`-kansioon, joten kuvien pienennystä ei tarvittu. Pankkisivua ei ole vielä (`pankki.PAGES = False`), joten kuvakaappauksia ei ole.

Kuvalliset tehtävät: **34 / 56 (61 %)** (raja 25 %): sahkokentta 15 / 28, tasavirta 19 / 28; mittari `python scripts/valmentaja.py report`. Tehtävät: 36 tasoa 1 ja 20 tasoa 2, fi, fi-easy, en.

Katselmoinnit (`python scripts/reviews.py pankki-status`): kolme PASS kummallekin yksikölle, raportit `content/fi/FY9/pankki/<yksikkö>/review/`. Kierros 1 löysi Blocking-/Major-kohdat: sahkokentta p-27 (eristeen täyttämä väli puuttui; tiede), p-21 (ratkaisun lukuketju 2,1 / 2,125 nF ja 25 / 25,5 nC ristiriidassa) ja p-27 (`3{,}0\,C` luki lukuna; visuaalinen); tasavirta p-28 (virran suunta akun läpi väärin Periaate-askeleessa; tiede). Kaikki korjattu kaikissa kolmessa kielessä, kierros 2 PASS. CI:n KaTeX-tarkistus löysi vielä sahkokentta p-19:n `\\text{N·m}`-merkin (`\\cdotp`), korjattu muotoon `\\text{N} \\cdot \\text{m}`; sahkokentan kierros 3 (kaikki kolme) PASS. JSON-escape ja `\text`-käyttö tarkistettiin skriptillä ennen katselmointia (ei ohjausmerkkejä).

Avoimet Polish-kohdat (ei uutta kierrosta): tasavirta p-14 fi-palautteessa toistuu "jossa jännite on sama" ja en/fi-easy-versioiden sanamuoto on vielä "vain rinnankytkennässä"; sahkokentta p-19 `\text{N·m}`, p-28/p-16/p-11 sanamuodot; tasavirta p-5 "Piirrä sovitussuora"; p-26–p-28 peräkkäin käsitteellisiä valintoja.


## fy9-sahkokentta

| tehtävä | nimi | kuva |
|---|---|---|
| p-3 | Voima kaksinkertaisella etäisyydellä | fy6-10/check-graph |
| p-4 | Kumman parin varaukset ovat suuremmat? | fy6-10/ex-pari |
| p-6 | Kentän voimakkuus mittauksesta | fy6-11/fq-graph |
| p-7 | Kentän heikoin kohta | fy6-11/abc |
| p-8 | Kenttä potentiaalin kuvaajasta | fy6-12/ex-vgraph |
| p-11 | Kapasitanssi kuvaajasta | fy6-13/ex-qu |
| p-14 | Aurinkopaneelin teho | fy6-14/ex-kenno |
| p-17 | Kaksi sisäkkäistä neliötä | fy6-15/merkki-2 |
| p-18 | Sulakkeen raja | fy6-15/ex-kuorma |
| p-19 | Pallojen varaus kuvaajasta | fy6-10/check-graph |
| p-22 | Kondensaattorin purkausteho | fy6-13/ex-qu2 |
| p-23 | LEDin etuvastus | fy6-14/ex-led |
| p-24 | Askeljännite | fy6-15/ex-askel |
| p-25 | Latauksen energia ja toimintamatka | fy6-16/lataus-ex |
| p-26 | Protoni potentiaalissa | fy6-12/ex-vgraph |

## fy9-tasavirta

| tehtävä | nimi | kuva |
|---|---|---|
| p-1 | Johtimen läpi kulkenut varaus | fy6-1/virta-kuvaaja |
| p-2 | Miksi lamppu ei pala? | fy6-1/virhe-kaavio |
| p-5 | Vastuksen resistanssi mittauspisteistä | fy6-3/resistor-points |
| p-6 | Hehkulampun resistanssi | fy6-3/lamp-curve |
| p-7 | Rinnankytkettyjen vastusten resistanssi | fy6-4/task-parallel |
| p-8 | Mittausalueen valinta | fy6-2/multimeter-task |
| p-9 | Virta rinnakkaishaarassa | fy6-5/ex-branch |
| p-10 | Virran jakautuminen haarapisteessä | fy6-5/junction-q |
| p-11 | Vastus potentiaalikuvaajasta | fy6-5/ex-graph |
| p-15 | Pesukoneen energia ohjelman alussa | fy6-7/washer |
| p-19 | Sarja- ja rinnankytkentä yhdessä | fy6-4/task-mixed |
| p-21 | Tuntematon rinnakkainen vastus | fy6-5/ex-branch2 |
| p-22 | Keittolevyn energia | fy6-6/ex-pt |
| p-23 | Kuivausohjelman hinta | fy6-7/dryer |
| p-24 | Sisäinen resistanssi kuvaajasta | fy6-8/ex-graph |
| p-25 | Kannettavan akun lataus | fy6-9/ex-current2 |
| p-26 | Pariston mittauspisteet | fy6-8/check-graph |
| p-27 | Ajovalot himmenevät käynnistettäessä | fy6-8/ex-graph-car |
| p-28 | Latausvirran lauseke | fy6-9/latauspiiri |
