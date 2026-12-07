#!/usr/bin/env bash
# Produit dist/basse-cour-prism.zip : une instance Prism Launcher minuscule qui se met à jour toute seule.
# À chaque lancement, packwiz-installer lit pack.toml sur GitHub et télécharge ce qui a changé.
# L'archive ne change pas d'une version à l'autre : on ne l'envoie qu'une fois.
# Si notes/adresse-serveur.txt existe (hors dépôt), le serveur est déjà inscrit dans la liste multijoueur.
set -euo pipefail
cd "$(dirname "$0")/.."
W=$(mktemp -d); mkdir -p dist "$W/Basse-Cour"
cp -R prism/. "$W/Basse-Cour/"
if [[ -f notes/adresse-serveur.txt ]]; then
  python3 - "$(tr -d '[:space:]' < notes/adresse-serveur.txt)" "$W/Basse-Cour/minecraft/servers.dat" <<'PY'
import struct, sys
def s(v): b = v.encode(); return struct.pack(">H", len(b)) + b
def tag(name, v): return b"\x08" + s(name) + s(v)
entry = tag("name", "Basse-Cour") + tag("ip", sys.argv[1]) + b"\x00"
open(sys.argv[2], "wb").write(b"\x0a" + s("") + b"\x09" + s("servers") + b"\x0a" + struct.pack(">i", 1) + entry + b"\x00")
PY
fi
rm -f dist/basse-cour-prism.zip
(cd "$W" && zip -qr - Basse-Cour) > dist/basse-cour-prism.zip
rm -rf "$W"; ls -lh dist/basse-cour-prism.zip
