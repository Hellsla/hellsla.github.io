# FY3:n uudet rutiinipohjat opettajalle (työjono 103.3, erä 1)

Yhdeksän pohjaa. Jokaisesta on yksi valmis esimerkkitehtävä puhelimen leveydellä (390 px) ja sen vastaus. Muut luvut arvotaan joka kerta. Kaikki tekstit kolmella kielellä, ratkaisut ja virhepalautteet: [TEKSTIT.md](TEKSTIT.md).

Tiede-, pedagogiikka- ja ulkoasukatselmointi: kaikki yhdeksän PASS (enintään kolme kierrosta). Raportit: `content/fi/FY3/rutiinit/<pohja>/review/`.

## 1. Työ kuvaajasta

<img src="kaappaukset/fy3-r-tyo-kuvaajasta-fi-390.png" width="390" alt="Työ kuvaajasta: esimerkkitehtävä">

**Vastaus:** $171\,\text{J}$

Variantit: tyo, matka.

## 2. Kokonaispaine syvyydessä

<img src="kaappaukset/fy3-r-kokonaispaine-fi-390.png" width="390" alt="Kokonaispaine syvyydessä: esimerkkitehtävä">

**Vastaus:** $352\,\text{kPa}$

Variantit: paine, syvyys.

## 3. Ominaislämpökapasiteetti kuvaajasta

<img src="kaappaukset/fy3-r-ominaislampo-fi-390.png" width="390" alt="Ominaislämpökapasiteetti kuvaajasta: esimerkkitehtävä">

**Vastaus:** $253\,\text{W}$

Variantit: c, teho.

## 4. Lämmitys ja sulaminen

<img src="kaappaukset/fy3-r-sulatus-fi-390.png" width="390" alt="Lämmitys ja sulaminen: esimerkkitehtävä">

**Vastaus:** $158\,\text{kJ}$

Variantit: sulatus.

## 5. Pituuden lämpölaajeneminen

<img src="kaappaukset/fy3-r-lampolaajeneminen-fi-390.png" width="390" alt="Pituuden lämpölaajeneminen: esimerkkitehtävä">

**Vastaus:** $0{,}0000085\,\text{K}^{-1}$

Variantit: alfa, pidentyma.

## 6. Kaasun tila muuttuu

<img src="kaappaukset/fy3-r-kaasun-tila-fi-390.png" width="390" alt="Kaasun tila muuttuu: esimerkkitehtävä">

**Vastaus:** $459\,\text{kPa}$

Variantit: paine.

## 7. Ainemäärä ja massa

<img src="kaappaukset/fy3-r-ainemaara-fi-390.png" width="390" alt="Ainemäärä ja massa: esimerkkitehtävä">

**Vastaus:** $0{,}148\,\text{mol}$

Variantit: n-a, n-b, massa.

## 8. Lämpöopin ensimmäinen pääsääntö

<img src="kaappaukset/fy3-r-paasaanto-fi-390.png" width="390" alt="Lämpöopin ensimmäinen pääsääntö: esimerkkitehtävä">

**Vastaus:** $1{,}41\,\text{kJ}$

Variantit: kuva, laajenee, puristus.

## 9. Lämpöteho rakenteen läpi

<img src="kaappaukset/fy3-r-uarvo-fi-390.png" width="390" alt="Lämpöteho rakenteen läpi: esimerkkitehtävä">

**Vastaus:** $84{,}8\,\text{W}$

Variantit: teho.

## Avoimet kohdat

1. **Tekstien hyväksyntä.** Opiskelijalle näkyvät tekstit odottavat hyväksyntää (TEKSTIT.md).
2. **Pituuden lämpötilakertoimen vastaus** on pieni desimaaliluku (esim. 0,0000099 1/K), hankala kirjoittaa. Suositus: yksikkö $10^{-6}$ 1/K; kysytty generaattorin tekijältä, ei vielä muutettu.
3. **Erä 2** (sekoitus, kosteus, voimalaitos, U-arvon energia) on haarassa `claude/103-3b-rutiinit-fy3` generaattorin päällä. Sitä ei ole katselmoitu. Suositus: katselmoidaan, kun generaattori on mainissa.
4. **Englanninkielinen sivu** näyttää pituudenmuutoskuvassa desimaalipilkut, koska `.en.png` otetaan käyttöön vasta generaattorimuutoksen (#1706) myötä. Suositus: odotetaan sitä.
5. **Kaavaan päättyvä lause** jää ilman pistettä, koska piste putoaisi omalle rivilleen. Suositus: korjaus yhteiseen sivukoodiin (`scripts/rutiini_sivu.py`).
6. **Lukujen linkit** korteilta lukuihin tulevat jaetussa generaattorimuutoksessa (#1826).
