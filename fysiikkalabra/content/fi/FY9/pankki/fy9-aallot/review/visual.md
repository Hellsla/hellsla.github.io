VERDICT: PASS
CONTENT-HASH: 7d16fbee3bd35341

Kierros 1. Yksikkö fy9-aallot, 28 tehtävää, fi, en ja fi-easy; sivua ei ole, joten arvioitiin lähdeteksti ja viitatut kuvat. `pankki.py check` on kunnossa. Skriptillä tarkistettu kaikissa kolmessa kielessä: `$`-merkit parilliset, ei paljaita yksiköitä, ei merkkiä ×, ei `·`-merkkiä `\text`:n sisällä, desimaalipilkku fi ja fi-easy, piste en, rakenne yhtenäinen. Kuvia 16/28 (57 %), kaikki 16 id:tä erilaisia ja katalogissa; kuvien luvut vastaavat tehtäviä (p-5: 0,10 m ja 6 N; p-9: harjat 0,5, 2,0 ja 3,5 m; p-11: ruutu 2,0 cm, rintamat viivoilla 1 ja 5; p-16: 60 ja 90 dB; p-19: piste 9,8 cm ja 2,94 N; p-20: kaiku C 90 µs; p-21: huiput 0, 0,40 ja 0,80 s; p-22: 80,0, 74,0, 68,0 dB; p-25: ruutu 0,50 m, S2 5 ruutua ylempänä, P 12 ruutua oikealla; p-26: P 12 s, S 30 s; p-28: voimistuminen 0,25 s välein). Renderöitynä katsoin vain fy5-4-kuvan toisessa yksikössä; tämän yksikön kuvat (renderöinti ilman sivuston CSS:ää ja KaTeXia ei kelvannut) arvioitiin kuvausten ja nimiöiden perusteella, ja ne ovat jo hyväksyttyjä oppitunneissa.

## Blocking
- [Major] fi ja en p-4 — keinun $30$ heilahdusta $24\,\text{s}$:ssa antaa $T = 0{,}80\,\text{s}$, ja ratkaisu väittää sen sopivan lasten keinulle (en: "reasonable pace for a children's swing"); oikea keinun jaksonaika on noin $3$–$5\,\text{s}$, joten väite on väärä — korjaus: vaihda tehtävän kohde ja viimeinen lause: fi "Pieni heiluri tekee $30$ täyttä heilahdusta ajassa $24\,\text{s}$." ja Järkevyys "… Alle sekunnin jaksonaika sopii lyhyelle heilurille." (en: "A small pendulum makes … That is a reasonable period for a short pendulum."); päivitä nimi ja fi-easy vastaavasti. (Tieteellinen tarkistus: for science.)
- [Major] fi p-28 — "Toisen ääniraudan taajuus on $440\,\text{Hz}$ ja toinen on korkeampi. Mikä on toisen ääniraudan taajuus?" on kirjaimellisesti ristiriitainen (sama "toinen" kahdesti) — korjaus: "Ensimmäisen ääniraudan taajuus on $440\,\text{Hz}$ ja toisen korkeampi. Mikä on toisen ääniraudan taajuus?" (sama fi-easy; en tarkistettava samoin); ratkaisun $f_1$, $f_2$ pysyvät.

## Polish
- [Minor] p-10 — vaihtoehdoissa "kun huippujen väli on $0{,}4$" ja "huippujen väli on $0{,}4$" ilman yksikköä; lisää `\,\text{m}` tai `\,\text{s}` vastaavasti.
- [Minor] p-25 — askelnimi "Kuvaajan lukeminen" ruudukkokuvalle; käytä "Kuvasta" kuten ympyräliike-yksikössä.
- [Minor] Ratkaisun askelten teksti alkaa pienellä kirjaimella ("**Annettu ja kysytty:** käyrä…"), ympyräliike-yksikössä isolla; yhdenmukaista (tiedostojen välinen ero).
- [Minor] p-1 Sijoitus "$T = 1{,}2\,\text{s} - 0$" ja p-9 "Kuva näyttää tältä." — kömpelöt; kirjoita "$T = 1{,}2\,\text{s}$ ja $\lambda$ …" / "Tulos on järkevä kuvaan nähden."
- [Minor] p-11 Järkevyys viittaa rakoon, jota kysymyksessä ei mainita; mainitse kuvan rako tai poista lause.

Kierros 2. Round 1 -kohdat p-4 (keinu -> heiluri) ja p-28 ("Ensimmäisen ... toisen") korjattu kaikissa kolmessa kielessä. UUSI Blocking [Critical]: p-12 (tehtavat/11) kysymyksessä uusi teksti `($100\,\text{Hz}$)` ja `($4000\,\text{Hz}$)` on JSONissa yhdellä kenolla, joten `\t` muuttuu sarkaimeksi ja `\text` rikkoutuu (fi, en, fi-easy). Korjaus: kirjoita `\\,\\text{Hz}` kuten muualla. Muut muutokset ovat kunnossa; kuvatunnukset ennallaan.

Kierros 3. Kaikki kolme tiedostoa: ei ohjausmerkkejä, `$`-pariteetti ok, `\text` ehjä, yksiköt LaTeXissa, pankki.py check ok.
