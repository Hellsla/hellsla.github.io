#!/usr/bin/env bash
# YO-hakemiston linkkivalvonta (työjono 47.2): ajaa verkkotarkistuksen, kirjoittaa raportin tiedostoon ja
# työnkulun yhteenvetoon ja palauttaa tarkistuksen paluukoodin. Varoitukset (exit 0) eivät kaada ajoa.
# Käyttö: scripts/yo_linkit.sh [raporttihakemisto]   YO_CHECK_CMD korvaa tarkistuskomennon (testi ilman verkkoa).
set -u
out="${1:-yo-linkit-raportti}"
mkdir -p "$out"
cmd="${YO_CHECK_CMD:-python scripts/yo_index.py check --online}"
bash -c "$cmd" > "$out/tulos.txt" 2>&1
rc=$?
{
  if [ "$rc" -eq 0 ]; then echo "## YO-linkit: kunnossa"; else echo "## YO-linkit: VIRHE (poistumiskoodi $rc)"; fi
  echo
  echo "Ajettu: $(date -u +%Y-%m-%dT%H:%MZ). Komento: \`$cmd\`"
  echo
  echo "Virheitä: $(grep -c '^FAIL' "$out/tulos.txt"), varoituksia: $(grep -c '^WARN' "$out/tulos.txt")"
  echo
  echo '```'
  cat "$out/tulos.txt"
  echo '```'
} > "$out/raportti.md"
cat "$out/raportti.md"
[ -n "${GITHUB_STEP_SUMMARY:-}" ] && cat "$out/raportti.md" >> "$GITHUB_STEP_SUMMARY"
exit "$rc"
