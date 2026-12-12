VERDICT: PASS
CONTENT-HASH: 44099b192e964299

## Blocking
None.

## Polish
- Neljä varianttia (tilavuus, massa, aika, matka) on yksi taito kahdessa kaavassa; kaava annetaan tilanteessa, joten kortti harjoittelee juuri ratkaisemista eikä muistamista. Hyvä. Pohjia voisi myöhemmin lisätä kolmanteen kaavaan (esim. pitoisuus), jos kurssi sitä tarvitsee.
- Aika- ja matka-kontekstien arvot ovat fysikaalisesti uskottavia, mutta kävelijän 1,90 m/s on reipas; vaihteluväli 1,10-1,50 olisi realistisempi (ei oikeellisuusasia).
- Virhepalaute "Tulos on tilavuuden käänteisluku" on fi:ssä oikea mutta fi-easyssä "väärin päin" on selkeämpi; fi:n sanamuoto voisi seurata sitä.
- Ratkaisun "Vastaus"-vaihe toistaa merkitsevien numeroiden selityksen joka kerta; riittää, mutta kolmen kielen tekstit ovat samat, joten lyhyempi muoto ("3 merkitsevää numeroa") kevyempi puhelimella.

## Checked
- Pohjan JSON: neljä varianttia, arvoalueet (r 0,700-9,99; v 1,10-9,99; vastaukset 1-998), kontekstit vaihtavat vain pinnan; rakenne pysyy samana, vaikeaa arvoa ei tule vahingossa (vastaus >= 1,00 -ehto, pienin 1,05).
- Rivitaulukon alku ja tilastot: ilmentymät jakautuvat tasaisesti konteksteihin (150/150, 100/100/100), pudotukset syittäin järkeviä.
- Virheet: tulo ja käänteisluku todennäköisiä lipsahduksia; palaute nimeää virheen ja säännön, ei kerro vastausta eikä syytä.
- Ratkaisu fi ja fi-easy: seitsemän vaihetta, symbolit ennen lukuja, yksikkötarkistus ja takaisinlaskenta opettavat taidon; fi-easy lyhyitä lauseita.
- Kaappaus fi-easy 360 px: tilanne ensin, kysymys omana lihavoituna rivinä, "Ei aivan. Yritä uudelleen.", ei ajastinta eikä pisteitä; laskuri "Heti oikein: 0/4" neutraali; sivu mahtuu.
- Hash alussa ja lopussa sama.
