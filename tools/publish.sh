#!/usr/bin/env bash
# Publie la version courante : les instances Prism la téléchargent à leur prochain lancement.
# Refuse de pousser si un fichier du pack (index.toml) n'est pas suivi par git : l'installation échouerait.
set -euo pipefail
cd "$(dirname "$0")/.."
"${PACKWIZ:-$HOME/go/bin/packwiz}" refresh >/dev/null
git add -A
manque=$(comm -23 <(grep '^file = ' index.toml | cut -d'"' -f2 | sort) <(git ls-files | sort))
if [[ -n "$manque" ]]; then echo "Fichiers du pack absents du dépôt (git add -f) :"; echo "$manque"; exit 1; fi
git diff --cached --quiet && { echo "Rien à publier."; exit 0; }
git commit -q -m "${1:-Basse-Cour $(grep '^version' pack.toml | cut -d'"' -f2)}

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>"
git push -q origin main && echo "Publié : $(git log --oneline | head -1)"
