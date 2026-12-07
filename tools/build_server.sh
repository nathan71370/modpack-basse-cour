#!/usr/bin/env bash
# Usage : build_server.sh <dossier>. Installe NeoForge serveur, les mods côté serveur et les fichiers de server/.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DEST="${1:?dossier de destination}"; mkdir -p "$DEST"; DEST="$(cd "$DEST" && pwd)"
JAVA="${JAVA:-java}"
NF=$(grep '^neoforge' "$ROOT/pack.toml" | cut -d'"' -f2)
cd "$DEST"
if [[ ! -f "libraries/net/neoforged/neoforge/$NF/unix_args.txt" ]]; then
  curl -fsSL -o neoforge-installer.jar "https://maven.neoforged.net/releases/net/neoforged/neoforge/$NF/neoforge-$NF-installer.jar"
  "$JAVA" -jar neoforge-installer.jar --installServer . > neoforge-install.log 2>&1
  rm -f neoforge-installer.jar run.bat
fi
[[ -f packwiz-installer-bootstrap.jar ]] || curl -fsSL -o packwiz-installer-bootstrap.jar \
  "https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest/download/packwiz-installer-bootstrap.jar"
"$JAVA" -jar packwiz-installer-bootstrap.jar -g -s server "${PACK_URL:-file://$ROOT/pack.toml}"
for f in server.properties whitelist.json.example; do [[ -f "$f" ]] || cp "$ROOT/server/$f" .; done
grep -q "^-Xmx" user_jvm_args.txt 2>/dev/null || cp "$ROOT/server/user_jvm_args.txt" .
cp "$ROOT/server/run.sh" . && chmod +x run.sh
echo "eula=true" > eula.txt
echo "Serveur prêt dans $DEST ($(ls mods/*.jar | wc -l | tr -d ' ') mods)"
