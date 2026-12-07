#!/usr/bin/env bash
# Produit dist/basse-cour-<version>.zip (format CurseForge, importable dans CurseForge et Prism).
set -euo pipefail
cd "$(dirname "$0")/.."
PW="${PACKWIZ:-$HOME/go/bin/packwiz}"
V=$(grep '^version' pack.toml | cut -d'"' -f2)
mkdir -p dist; "$PW" refresh >/dev/null
"$PW" curseforge export -o "dist/basse-cour-$V.zip" 2>&1 | tee dist/export.log | grep -iE "manual|warn|error|disabled|export" | head -40
ls -lh "dist/basse-cour-$V.zip"
