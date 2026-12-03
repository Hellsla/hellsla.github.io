# Visuaalinen ja toimituksellinen auditointi: fy14-iron-curtain (en), kierros 1

Tila: audit (täysi arvio), ei portin raportti. CONTENT-HASH alussa ja lopussa: `b94f961ff347095e` (ei muutosta).
Kuvat olivat ajan tasalla (stamp vastasi hashia). Erillisiä `fig-N-390`-kaappauksia ei ole; kuvat arvioitu sivukaappauksista.

## Avatut kaappaukset
- Kaikki viisi kontaktilehteä (contact-1…5, kaappaukset #1–#58 luokiteltu).
- Täysikokoisina: `intro-1280`, `stage-tutki-390-7`, `stage-tutki-390-8` (taulukko ja Thomson-teksti), `stage-tutki-390-9` (Thomson-kuva 390 px), `stage-tutki-1280-6` (Thomson-kuva 1280 px), `stage-sovella-390-2` (ratkaisu).
- Lisäksi SVG:n lähde (unit.md rivit 65–135) ja aria-labelit diagnoosia varten.
- EI avattu täysikokoisina: top-390/1280, herata-, ennusta-, selita-, tarkista-kaappaukset, fx-1/fx-2, sources, credits, teacher (näistä vain kontaktilehden pikkukuva).

## Critical
Ei löydetty.

## Major
- [Major] `inquiry.json` (match-tehtävä rivi 189, choices 223, 309, 312, 415; kaappaukset #12/#26/#53, #14) — arvo ja yksikkö kirjoitettu tavallisena tekstinä: "1 keV", "10 milliseconds" (lajittelutehtävän kohdat, thomson-data-valinta "T-3 was about 1 keV", check-3-valinta "A laser spectrum was wide enough for about 1 keV", mallivastaus "about 1 keV", report-kriteeri). Kaappauksissa ne näkyvät sans-kirjasimella, kun saman sivun muut arvot ovat KaTeXia (esim. "$1\ \text{keV}$" tekstissä). Syy: opettajan sääntö 2026-11-01 (jokainen arvo yksikköineen LaTeXina myös proosassa); uudessa tekstissä Major. Myös `source_note` (rivi 216) "694 nm". Korjaus: `$1\,\text{keV}$`, `$10\,\text{ms}$` (tai "$10\,\text{ms}$"), `$694\,\text{nm}$`. Huom. valintalistan `<select>`-optioissa ei voi olla matematiikkaa: tehtävän lauseet ovat itse tekstiä ja ne voi kirjoittaa LaTeXina.

## Minor
- [Minor] Koko yksikkö (`unit.md`, `inquiry.json`, 19 kohtaa) — yksiköt kirjoitettu `1\ \text{keV}` (tavallinen väli), ei ohut väli `\,`. Kaappauksissa väli on leveämpi kuin projektin tyyli. Korjaus: `\,`.
- [Minor] Thomson-kuva (`unit.md` 65–135; tutki-390-9, tutki-1280-6) — kuvan 600×720 on korkeampi kuin ohjeen 300–380; luettavuus 390 px:llä kuitenkin hyvä. Kuvaus ja kuva eivät sano, että spektrikäyrät ovat kaaviollisia (ei asteikkoa; tekstissä leveys on ~100 nm, kuvassa murto-osa). Lisää aria-labeliin ja kuvatekstiin "schematic, not to scale" ja akselille ei tarvita lukuja. Lisäksi sanan "plasma" laatikko on aivan ellipsin reunan vieressä (alaoikea), siirrä ~10 px ulospäin; oranssi "hotter" (#e8590c valkoisella) on 13 px:n puhelinkoossa kontrastiltaan noin 3,6:1.
- [Minor] Thomson-kuva — Doppler-selitys (lyhyempi/pidempi aallonpituus) ei näy kuvassa; akselille voisi merkitä "shorter / longer" vasemmalle ja oikealle, mikä tukisi viereistä kappaletta. Ehdotus, ei virhe.
- [Minor] `inquiry.json` kev-kelvin-ratkaisu (sovella-390-2) — rivinvaihto katkaisee "T-/3's" ja "273-/degree" (muodossa `$273$-degree`). Käytä sitovaa tavuviivaa (U+2011) tunnuksessa "T‑3" tai kirjoita "temperature difference of $273$ degrees".
- [Minor] Lausealut (sentence starters, sovella-390-1/-2 ja #7) — "The British accepted because …" katkeaa niin, että "…" jää omalle riville; kirjoita "because …" ei-katkeavalla välillä.

## Arviot dimensioittain
- Kuvat: hero (intro-1280) on rauhallinen, tasainen vektorityyli, aihe keskikolmanneksessa, ei tekstiä; aria-label kattava. Thomson-kuva opettaa kappaleen asian (levenevä spektri), kaikki tekstit LaTeXia, sinisen nopeus ja värit johdonmukaisia, ei päällekkäisyyksiä. Pienet huomiot yllä.
- Typografia: KaTeX-renderöinti ehjä, ratkaisun ketju (Substitution, Answer, Reasonableness) kohdistettu ja katkeaa puhelimella siististi; ei punaista lähdekoodia; huomiot vain plain-arvoista ja välistä.
- Englanti: sujuvaa, yksi opetusääni, lähteet selkeästi eroteltu havainnoista ja tulkinnoista; ei mekaanista AI-kieltä. Ei löydetty virheitä.
- Käytettävyys: 390 px ja 1280 px kaappauksissa ei leikkautumista tai vaakavieritystä; taulukko mahtuu (otsikon tavutus "tempera-ture" oikeaoppinen); vihjeet ja ratkaisu avautuvat kortin sisään; kuvalle ja valokuvalle on alt-teksti. Lukittu "Show the model answer" -painike on vaalea mutta se on disabled-tilassa.

## Pisteet
illustrations 4 · typography 3 · English (Finnish-dimension) 4 · accessibility 4

Raportin ennakoiva päätelmä (jos portti): FAIL vain Major-kohdan (plain-arvot) vuoksi; muuten ei estäviä.
