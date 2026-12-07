#!/bin/bash
# Met à jour tools/gen/known_items.json (objets, créatures, dimensions) depuis le serveur de test.
set -u
cd "$(dirname "$0")/.."
mkdir -p .boot-test/kubejs/server_scripts
rm -f .boot-test/kubejs/server_scripts/zz_dump.js .boot-test/kubejs/exported/registres.json
cp tools/dump_registries.js .boot-test/kubejs/server_scripts/zz_registres.js
BOOT_IDLE=5 tools/boot_test.sh > /dev/null 2>&1
rm -f .boot-test/kubejs/server_scripts/zz_registres.js
python3 - <<'PY'
import json
d = json.load(open(".boot-test/kubejs/exported/registres.json"))
out = {k: sorted(d[k]) for k in ("items", "entities", "dimensions")}
json.dump(out, open("tools/gen/known_items.json", "w"))
print({k: len(v) for k, v in out.items()})
PY
