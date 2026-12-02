VERDICT: PASS
CONTENT-HASH: 188acab6cfacd0b5

# Tieteellinen auditointi: fy14-fusion-society (en), kierros 1

Tila: audit (full). Tiiviste `units.py hash fy14-fusion-society --lang en` alussa ja lopussa sama. Sovella-tehtäväsarjaa ei ole (`sovella/tasks.json` puuttuu, deterministinen tarkistus ilmoittaa sen), joten arvioin unit.md:n, inquiry.json:n, teacher.md:n ja unit.json:n lähteet.

## Blocking
Ei yhtään. Ei Critical- eikä Major-löydöksiä.

## Polish (Minor)
1. **Kohde:** unit.md `## Key idea`. **Näyttö:** "the public prototype plans (STEP, 2040) come after the 2030 target, so climate plans cannot count on fusion for the cuts needed by 2050." Osio *Energy* mainitsee vain nettonollan 2050; "2030 target" (IPCC −45 %) on vain unit.json:n lähdemuistiinpanossa. Lisäksi päättely ohittaa välivaiheen: STEP on prototyyppi, ja kaupalliset voimalat tulisivat vasta sen jälkeen (luokka 6, sisäinen johdonmukaisuus). **Korjaus:** lisää *Energy*-osioon "about 45 % lower net CO₂ emissions by 2030" ja kirjoita näin: "STEP is only a prototype targeting 2040; commercial plants would come later still, so …".
2. **Kohde:** unit.md, Worked example, *Given* ja *Principle*. **Näyttö:** "The masses of the nuclei are about 2.014 u and 3.016 u" ja "The electrons' mass is very small and is left out." Arvot ovat atomimassoja (AME: ²H 2.01410 u, ³H 3.01605 u), joten ne sisältävät elektronin. Ytimen massat ovat 2.0136 u ja 3.0155 u. Lauseet ovat ristiriidassa keskenään, vaikka numeerinen vaikutus on alle 0,02 %. Sama koskee tritium-tehtävän muotoilua "tritium nucleus of mass 3.016 u". **Korjaus:** "The atomic masses are 2.014 u and 3.016 u; each electron (0.0005 u) changes the result by less than 0.02 %, so they serve as the fuel mass."
3. **Kohde:** inquiry.json `check-2`, oikean ja ”5 kg”-vaihtoehdon palaute. **Näyttö:** "(1/2)^{10/12.3} = 0.570". Omalla laskullani T½ = 12.3 a antaa 0,569; arvo 0,570 vastaa T½:ta 12,32 a. Vastaus 14 kg on oikein. Lisäksi "about 5 % a year": 1 − 2^(−1/12,3) = 5,5 %. **Korjaus:** 0.569; "about 5–6 %" tai "about 5.5 %".
4. **Kohde:** inquiry.json `review`, `find-error`, `sort` (Helion). **Näyttö:** "Running ITER takes over 300 MW of electricity", "In 2025 NIF reached a larger yield, 8.6 MJ" ja "Helion had also aimed to show net electricity in 2024". Näille ei ole riviä unit.json:n `sources`-listassa. En väitä niitä virheellisiksi. **Korjaus:** lisää lähteet päivämäärineen tai poista luvut.

## Checked
Laskin kaikki luvut omalla skriptilläni. E₁ = 2,820·10⁻¹² J, m₁ = 8,355·10⁻²⁷ kg, e_DT = 3,375·10¹⁴ J/kg ja suhde 7,27·10⁶. JET: 3,30·10¹⁴ J/kg ja 1,49 kg bensiiniä. Tritium-tehtävässä N = 1,119·10²⁸ ja m = 56,07 kg. Virhearvot 93,5 kg ja 1,78·10⁻⁶ kg tarkistin myös. Lisäksi tarkistin varaston riittävyyden 5,3 kk, NIFin vahvistuksen 1,54 ja suhteen 300/3,15 ≈ 95, tuulen ja aurinkovoiman osuuden 17,2 % sekä taulukon summan 100,0 %. Deuteriumia on 0,0348 g/l. Vaihtoehtojen kertoimet ovat 10³ ja 10⁵. Q = 10, 3,5 + 14,1 = 17,6 MeV, ja ⁶Li + n → T + ⁴He on tasapainossa. Ennusteissa, tarkistuksissa ja virheen etsinnässä on kussakin täsmälleen yksi oikea vaihtoehto, ja harhautinten palautteet pitävät paikkansa. Kuva `cycle` vastaa reaktioita. Ketjureaktion puuttuminen, aktivoituminen ja jätteen luokat vastaavat ITERin lähteitä.

## Scores
- 1 Fysiikan ja matematiikan oikeellisuus: 4
- 4 Tehtävien laatu (fysiikka): 4
- 6 Mallit ja epävarmuus: 4
