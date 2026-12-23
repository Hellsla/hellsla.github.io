# FY3:n uudet rutiinipohjat opettajalle (työjono 103.3, erä 1)

Yhdeksän pohjaa. Jokaisesta on yksi valmis esimerkkitehtävä puhelimen leveydellä (390 px) ja sen vastaus. Muut luvut arvotaan joka kerta. Kaikki tekstit kolmella kielellä, ratkaisut ja virhepalautteet: [TEKSTIT.md](TEKSTIT.md).

Tiede-, pedagogiikka- ja ulkoasukatselmointi: kaikki yhdeksän PASS (enintään kolme kierrosta). Raportit: `content/fi/FY3/rutiinit/<pohja>/review/`.

## 1. Työ kuvaajasta

<img src="kaappaukset/fy3-r-tyo-kuvaajasta-fi-390.png" width="390" alt="Työ kuvaajasta: esimerkkitehtävä">

**Vastaus:** $172\,\text{J}$

Variantit: tyo, matka.

## 2. Kokonaispaine syvyydessä

<img src="kaappaukset/fy3-r-kokonaispaine-fi-390.png" width="390" alt="Kokonaispaine syvyydessä: esimerkkitehtävä">

**Vastaus:** $149\,\text{kPa}$

Variantit: paine, syvyys.

## 3. Ominaislämpökapasiteetti kuvaajasta

<img src="kaappaukset/fy3-r-ominaislampo-fi-390.png" width="390" alt="Ominaislämpökapasiteetti kuvaajasta: esimerkkitehtävä">

**Vastaus:** $646\,\text{J/kg/K}$

Variantit: c, teho.

## 4. Lämmitys ja sulaminen

<img src="kaappaukset/fy3-r-sulatus-fi-390.png" width="390" alt="Lämmitys ja sulaminen: esimerkkitehtävä">

**Vastaus:** $95{,}6\,\text{kJ}$

Variantit: sulatus.

## 5. Pituuden lämpölaajeneminen

<img src="kaappaukset/fy3-r-lampolaajeneminen-fi-390.png" width="390" alt="Pituuden lämpölaajeneminen: esimerkkitehtävä">

**Vastaus:** $8{,}0\,\text{mm}$

Variantit: pidentyma.

## 6. Kaasun tila muuttuu

<img src="kaappaukset/fy3-r-kaasun-tila-fi-390.png" width="390" alt="Kaasun tila muuttuu: esimerkkitehtävä">

**Vastaus:** $635\,\text{kPa}$

Variantit: paine.

## 7. Ainemäärä ja massa

<img src="kaappaukset/fy3-r-ainemaara-fi-390.png" width="390" alt="Ainemäärä ja massa: esimerkkitehtävä">

**Vastaus:** $0{,}172\,\text{mol}$

Variantit: n-a, n-b, massa.

## 8. Lämpöopin ensimmäinen pääsääntö

<img src="kaappaukset/fy3-r-paasaanto-fi-390.png" width="390" alt="Lämpöopin ensimmäinen pääsääntö: esimerkkitehtävä">

**Vastaus:** $4{,}17\,\text{kJ}$

Variantit: kuva, laajenee, puristus.

## 9. Lämpöteho rakenteen läpi

<img src="kaappaukset/fy3-r-uarvo-fi-390.png" width="390" alt="Lämpöteho rakenteen läpi: esimerkkitehtävä">

**Vastaus:** $337\,\text{W}$

Variantit: teho.

## Hyväksyntä ja avoimet kohdat

Tekstit ja kuvat on hyväksytty yövaltuudella (B 717, `docs/hyvaksynnat.md`) kahdella muutoksella: pidentymän `miinus`-palaute on uusittu, ja `alfa`-variantti (pituuden lämpötilakerroin) on jätetty pois, koska vastauskenttä näyttäisi yksikön muodossa MK⁻¹ eikä $10^{-6}$ 1/K.

1. **`alfa`-variantti** voidaan palauttaa, kun `templates/rutiini.js` näyttää yksikön `MK^-1` muodossa $10^{-6}$ 1/K (yhden rivin jaettu muutos). Suositus: tehdään se ja palautetaan variantti ja sen kuva.
2. **Kaavaan päättyvä lause** jää ilman pistettä, koska piste putoaisi omalle rivilleen. Suositus: korjaus yhteiseen sivukoodiin.

