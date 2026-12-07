#!/bin/bash
# Test en jeu sans intervention : sur le serveur de test, construit un multibloc par recette
# (les 59), l'alimente et vérifie ses sorties. Dure environ un quart d'heure
# (la recette finale prend 10 minutes de jeu). Code 0 si tout passe.
set -u
cd "$(dirname "$0")/.."
python3 - <<'PY'
import json, pathlib, sys
sys.path.insert(0, "tools/gen")
import design as D
ch = {m["id"]: m["ch"] for m in D.MACHINES}
n, recs = {}, []
# débit des trappes à énergie par palier (config de MMR) : une recette prend la trappe de son
# chapitre, ou la première assez grosse pour son débit (cas de la turbine au naphta ou au plasma)
DEBIT = [("small", 512), ("normal", 512), ("reinforced", 2048), ("big", 8192), ("huge", 32768), ("ludicrous", 131072)]
def palier(c, fe):
    base = "small" if c == 1 else D.HATCH_TIER[c]
    names = [t for t, _ in DEBIT]
    for t, d in DEBIT[names.index(base):]:
        if d >= fe:
            return t
    return "ludicrous"
import os
ONLY = os.environ.get("ONLY", "")
for r in D.RECIPES:
    m = r["machine"]; n[m] = n.get(m, 0) + 1
    tag = lambda i: "#bassecour:r/" + i[1:].replace(":", "_").replace("/", "_") if i.startswith("#") else i
    recs.append({
        "nom": f"{m}_{n[m]}", "machine": m, "temps": r["time"], "courant": r["energy"],
        "palier": palier(ch[m], abs(r["energy"])),
        "objets_in": [[tag(e[0]), e[1]] for e in r["ins"] if not e[0].startswith("~")],
        "gardes": [e[0] for e in r["ins"] if len(e) > 2 and e[2] == 0],
        "fluides_in": [[e[0][1:], e[1]] for e in r["ins"] if e[0].startswith("~")],
        "objets_out": [[e[0], e[1]] for e in r["outs"] if not e[0].startswith("~") and (len(e) < 3 or e[2] >= 1)],
        "fluides_out": [[e[0][1:], e[1]] for e in r["outs"] if e[0].startswith("~")],
    })
if ONLY:
    recs = [r for r in recs if r["machine"] in ONLY.split(",")]
short = max([r["temps"] for r in recs if r["temps"] <= 2000] or [100])
p = pathlib.Path(".boot-test/kubejs/data/bassecour"); p.mkdir(parents=True, exist_ok=True)
(p / "_plan.json").write_text(json.dumps({"recettes": recs, "fin": 120 + short + 300,
                                          "fin_longue": max(120 + max(r["temps"] for r in recs) + 400, 120 + short + 320)}))
PY
rm -rf .boot-test/world
mkdir -p .boot-test/kubejs/server_scripts
cp tools/ingame_test.js .boot-test/kubejs/server_scripts/zz_test.js
BOOT_IDLE=${BOOT_IDLE:-$([ -n "${ONLY:-}" ] && echo 150 || echo 900)} tools/boot_test.sh >/dev/null 2>&1
rm -f .boot-test/kubejs/server_scripts/zz_test.js
LOG=.boot-test/logs/kubejs/server.log
grep -h "TEST.*ECHEC\|TEST bilan\|TEST fin\|zz_test.js#" "$LOG" | cut -c12-400
grep -q "TEST fin" "$LOG" && ! grep -q "TEST.*ECHEC" "$LOG"
