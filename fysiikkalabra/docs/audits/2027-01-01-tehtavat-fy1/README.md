# FY1: kymmenen uutta tehtävää (työjono 115.C, 2027-01-01)

Hyväksytty sanamuoto: B 1249 (`docs/audits/2027-01-01-ohjaus-fy1/ehdotukset.md`, commit 285a678). Kolme kuvaa ja fy1-1-L1-12:n viiden palauterivin poisjättö: B 1254 (merkitään, kun rivi on mainissa).

## Poikkeamat hyväksytystä tekstistä
- fy1-1-L1-12: järjestämistehtävässä ei ole osakohtaista palautetta, joten viisi palauteriviä puuttuu.
- fy1-2-L2-10: ratkaisun otsikko on "Mallivastaus" eikä "Vastaus" (`check_solutions.py`).
- L1-12, L2-09, L3-07, fy1-8-L2-08 ja L3-06: lyhyt vastaus on koottu mallivastauksen lauseista.
- fy1-1-L3-07: mallivastaus on jaettu kahteen kappaleeseen. "Arvon perustelu" on laatijan muistiinpano eikä näy sivulla.
- en, fi-easy ja kuvien vaihtoehtotekstit ovat meidän. fi-easy fy1-2-L2-10:n ohjelause korjattiin katselmoinnin jälkeen (visual, Major).

## Pienet huomiot (ei korjattu)
Hyväksyttyyn sanamuotoon (korjaus vaatii opettajan luvan):
- fy1-1-L3-07, ratkaisu (fi, fi-easy): "maan pinnalla" → "Maan pinnalla".
- fy1-1-L3-07: "Kysytty" mainitsee kaksi perusvuorovaikutusta, tehtävä kysyy yhtä nimeltä.
- fy1-1-L3-06: "18 protonia ja neutronia" → "yhteensä 18 protonia ja neutronia".
- fy1-1-L3-06: annetut luvut 1, 8 ja 8 ovat tavallista tekstiä.
- fy1-8-L3-06: mittausepävarmuuden ehto näyttää koskevan myös tapausta, jossa d ei kasva.
- fy1-8-L2-08: kumoava tulos ei mainitse mittausepävarmuutta.
- fy1-1-L2-08: mallivastaus ei kerro, mistä B ja C tunnistaa kuvasta.
- fy1-1-L2-09: mallivastauksessa on vain tuomiot; perustelut ovat väittämien palautteissa.

Muut:
- fi-easy fy1-2-L2-10: "niin monella numerolla" → "niin monella merkitsevällä numerolla".
- Kuvat (hyväksytty, ei muutettu): heliumkuvan "ei mittakaavassa" on 390 px:ssä pieni; kumilenkin lentorata alkaa hieman yläviistoon.
- L2-09 näyttää sekä tehtävän "Arvioi, ovatko väitteet tosia." että yhteisen kehotteen "Onko väite tosi vai epätosi?".

## Kulutus ja ylitys
Arvio lopullisista konteksteista, jaettu katselmoija kolmelle luvulle: fy1-1 noin 330k, fy1-2 noin 435k, fy1-8 noin 305k. `/exercises`-komennon raja 250k ylittyi. Koordinaattori salli lesson.md:n budjetin (300k / 450k). Syyt: kehittäjä käytti yksin 165–194k lukua kohti; en- ja fi-easy-science ei voinut periytyä suomesta, koska vanhemmissa tehtävissä kaavat eroavat; fy1-2:n fi-easy-korjaus vaati uudet pedagogiikka- ja ulkoasukatselmoinnit.
