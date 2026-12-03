#!/bin/sh
# Bring an open branch past work queue 0h PR 2 (the generated files are no longer committed on main): the figure catalog
# docs/figures/catalog.json, docs/assessment/, docs/coverage/ and palautus/'s Tehtavat.gs, Virhe.gs and arviointi-*.html.
# Run it in the branch's checkout, from anywhere inside it: it merges origin/main, accepts the deletion of those files
# (the branch's own changes to them are dropped; CI generates them, and they are not part of the content hash, so no rebuild and
# no new review is needed) and commits. Nothing is pushed. The files stay in your working folder as git-ignored caches;
# `python scripts/figcat.py build` and `palautus_tasks.py` refresh them. Modelled on site_migrate.sh (work queue 0g PR 3).
set -e
cd "$(git rev-parse --show-toplevel)"
G="fysiikkalabra/docs/figures/catalog.json fysiikkalabra/docs/assessment fysiikkalabra/docs/coverage fysiikkalabra/palautus/apps-script/Tehtavat.gs fysiikkalabra/palautus/apps-script/Virhe.gs"
git fetch -q origin main
git merge origin/main || true                         # a modify/delete conflict on these files is expected
git rm -rq --cached --ignore-unmatch $G 'fysiikkalabra/palautus/arviointi-*.html'
if [ -n "$(git diff --name-only --diff-filter=U)" ]; then
  echo "generated_migrate: conflicts outside the generated files remain; fix them and commit:"; git diff --name-only --diff-filter=U; exit 1
fi
git commit -qm "Merge main: the generated files are no longer committed (work queue 0h PR 2)" 2>/dev/null || true
echo "generated_migrate: done; tracked generated files left: $(git ls-files $G 'fysiikkalabra/palautus/arviointi-*.html' | wc -l)"
