# 69.5e: kuvapaketti opettajalle (FY9:n käsin tehdyt tason 1–2 tehtävät: fy9-ympyraliike ja fy9-aallot)

Tämä erä käyttää **vain olemassa olevia, jo hyväksyttyjä kuvia** (`figcat`-katalogin kuvat): uusia kuvia ei piirretty, joten opettajan kuvahyväksyntää ei tarvita (B 366). Tehtävä viittaa kuvaan tunnisteella (`figure`), ei liitä SVG:tä. Uusia kuvatiedostoja ei lisätty `docs/audits/`-kansioon, joten kuvien pienennystä ei tarvittu. Pankkisivua ei ole vielä (`pankki.PAGES = False`), joten kuvakaappauksia ei ole.

Kuvalliset tehtävät: **30 / 56 (53 %)** (raja 25 %): ympyraliike 14 / 28, aallot 16 / 28; mittari `python scripts/valmentaja.py report`. Tehtävät: 36 tasoa 1 ja 20 tasoa 2, fi, fi-easy, en.

Katselmoinnit (`python scripts/reviews.py pankki-status`): kolme PASS kummallekin yksikölle, raportit `content/fi/FY9/pankki/<yksikkö>/review/`. Kierros 1 löysi Blocking-kohdat: ympyraliike p-2 (oikean vaihtoehdon perustelu "kauimpana saranasta" ristiriidassa kuvan kanssa), p-24 (järkevyyslauseen säde); aallot p-13 (70°-vaihtoehdon palaute väitti suunnan muuttuvan 70°), p-4 (keinun jaksonaika 0,80 s; kohde vaihdettu pieneksi heiluriksi), p-28 (kaksi kertaa "toisen"). Kaikki korjattu kaikissa kolmessa kielessä; kierroksella 2 löytyi p-12:n JSON-escape-virhe (`\text`), korjattu, ja kierros 3 kirjattu aallot-yksikön raportteihin.

## fy9-ympyraliike

| tehtävä | nimi | kuva |
|---|---|---|
| p-1 | Voiman momentti ruudukossa | fy5-1/ruutu |
| p-2 | Mihin ovea kannattaa työntää? | fy5-1/ovi |
| p-6 | Karusellin reunan ratanopeus | fy5-3/karuselli |
| p-9 | Virhe nyppylän voimakuviossa | fy5-4/virhe |
| p-11 | Etäisyys kaksinkertaistuu | fy5-5/kuvaaja |
| p-12 | Työkalun paino Marsissa | fy5-5/planeetat |
| p-14 | Onko rata ympyrä? | fy5-6/radat |
| p-15 | Auton kokonaisvoima kaarteessa | fy5-4/kuvaaja-a |
| p-18 | Gravitaatiokenttä ympyrällä | fy5-5/kentta |
| p-19 | Hyppylaudan tukivoima | fy5-2/lauta |
| p-20 | Kyltin vaijerin voima | fy5-2/kyltti |
| p-21 | Hyllyn kaatumiskulma | fy5-2/hylly |
| p-22 | Kaarteen säde kuvaajasta | fy5-4/kuvaaja-b |
| p-23 | Avaruusaseman kiertoaika | fy5-6/vr |

## fy9-aallot

| tehtävä | nimi | kuva |
|---|---|---|
| p-1 | Jaksonaika kuvaajasta | fy5-7/l1-kuvaaja |
| p-2 | Ilmatyynyradan vaunun taajuus | fy5-7/l2-kuvaaja |
| p-5 | Jousivakio kuvaajasta | fy5-8/ex-suora |
| p-9 | Aallonpituus valokuvasta | fy5-10/valokuva |
| p-10 | Yhden kohdan kuvaaja | fy5-10/yt-kuvaaja |
| p-11 | Aallonpituus aaltoaltaassa | fy5-11/rako-ruudukko |
| p-15 | Seisova aalto narussa | fy5-13/kuvio-tehtava |
| p-16 | Ruohonleikkuri ja keskustelu | fy5-16/scale-tehtava |
| p-18 | Äänen perustaajuus | fy5-14/spektri-tehtava |
| p-19 | Jousen energia mittauksesta | fy5-8/mittaus |
| p-20 | Rajapinnan syvyys ultraäänikuvassa | fy5-17/a-scan |
| p-21 | Jousivakio jaksonajasta | fy5-9/kuvaaja-k |
| p-22 | Taso kauempana kaiuttimesta | fy5-15/kuvaaja-tehtava |
| p-25 | Hiljainen piste kahden kaiuttimen edessä | fy5-12/ruudukko-tehtava |
| p-26 | Maanjäristyksen etäisyys | fy5-17/seismogrammi-ex |
| p-28 | Huojunta kahdella ääniraudalla | fy5-14/huojunta-tehtava |
