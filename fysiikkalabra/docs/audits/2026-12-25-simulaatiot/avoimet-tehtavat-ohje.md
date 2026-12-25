# Avoimet tehtävät (B 1038): nykyinen tehtävätyyppi riittää

Jaettuun koodiin ei tarvita uutta. Lisää luvun `inquiry.json`:n `activities`-listaan Tutki-vaiheen viimeisen kokeen jälkeen:

```json
{
  "id": "avoin-1",
  "stage": "tutki",
  "type": "explain",
  "optional": true,
  "title": "Kaksi sauvaa, sama piteneminen",
  "prompt": "…",
  "model": "…",
  "criteria": ["…", "…"]
}
```

- `id` on uusi; muiden tehtävien tunnukset eivät muutu (tallennettu edistyminen säilyy).
- `optional: true` tekee suljetun laatikon, jossa lukee Valinnainen. Älä kirjoita otsikkoon "Valinnainen:".
- Ei `core`-merkintää (tarkistin hylkää sen valinnaisessa). Ei `after`-kenttää: mallivastaus aukeaa oppilaan oman tekstin jälkeen ilman kokeiden mittauksia.
- Vaihe näyttää yhden kokeen ja kokoaa loput laatikkoon "Lisää tutkittavaa", joten avoin tehtävä on sen sisällä.
- Teksti sanatarkasti raportista (`FYn.md`, Ehdotus), suureet LaTeXina; englanti ja selkosuomi samalla `id`:llä.
- `inquiry.json`:n muutos vanhentaa luvun katselmoinnit, kuten muukin sisältömuutos. Tarkista: `python scripts/inquiry.py <id>`.
