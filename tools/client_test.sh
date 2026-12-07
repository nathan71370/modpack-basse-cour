#!/bin/bash
# Test client sans intervention : met à jour l'instance de test, démarre le serveur de test,
# lance un vrai client (hors ligne) qui le rejoint, attend, puis résume les journaux du client.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
T="$ROOT/.boot-test"; C="$T/client"
JAVA="${JAVA:-$HOME/.sdkman/candidates/java/21.0.13.1+2-tem/bin/java}"
~/go/bin/packwiz --help >/dev/null 2>&1 && (cd "$ROOT" && ~/go/bin/packwiz refresh >/dev/null)
(cd "$C" && "$JAVA" -jar packwiz-installer-bootstrap.jar -g -s client "file://$ROOT/pack.toml" > "$T/client-install.log" 2>&1) || { echo "ÉCHEC installation client"; tail -5 "$T/client-install.log"; exit 1; }
rm -f "$C/logs/latest.log" "$C/logs/kubejs/client.log"; rm -rf "$C/crash-reports"
# CLIENT_LANG : langue du client de test (fr_fr ou en_us) ; la sonde écrit les noms affichés dans le journal
if [ -n "${CLIENT_LANG:-}" ] && [ -f "$C/options.txt" ]; then
  grep -q '^lang:' "$C/options.txt" && sed -i '' "s/^lang:.*/lang:$CLIENT_LANG/" "$C/options.txt" || echo "lang:$CLIENT_LANG" >> "$C/options.txt"
fi
mkdir -p "$C/kubejs/client_scripts"; cp "$ROOT/tools/client_probe.js" "$C/kubejs/client_scripts/zz_sonde.js"
( BOOT_IDLE=${CLIENT_WAIT:-420} "$ROOT/tools/boot_test.sh" > "$T/client-test-server.log" 2>&1 ) &
for i in $(seq 1 180); do sleep 5; grep -q 'Done (' "$T/console.log" 2>/dev/null && [ "$T/console.log" -nt "$T/client-install.log" ] && break; done
grep -q 'Done (' "$T/console.log" || { echo "serveur de test non démarré"; exit 1; }
cd "$T"
( venv/bin/portablemc --main-dir "$T/pmc" start --mc-dir "$C" --jvm-arg=-Xmx10G --resolution 1280x720 \
    --join-server localhost --join-server-port 25599 -u Testeur neoforge::21.1.268 > "$T/client.log" 2>&1 ) &
joined=0
for i in $(seq 1 70); do sleep 5; grep -q 'Testeur joined the game' "$T/console.log" && { joined=1; break; }; ls "$C"/crash-reports/* >/dev/null 2>&1 && break; done
[ $joined = 1 ] && sleep "${CLIENT_STAY:-60}"
# CLIENT_CMDS : commandes serveur envoyées une fois le client entré (ex. ouvrir une quête), une par ligne
if [ $joined = 1 ] && [ -n "${CLIENT_CMDS:-}" ]; then
  printf '%s\n' "$CLIENT_CMDS" | while read -r c; do echo "$c" > "$T/stdin.fifo"; sleep "${CLIENT_CMD_GAP:-12}"; done
  sleep 10
fi
pkill -f "$C" 2>/dev/null; sleep 3
echo stop > "$T/stdin.fifo" 2>/dev/null
pkill -f "tools/boot_test.sh" 2>/dev/null; sleep 25; pkill -f "unix_args.txt" 2>/dev/null; pkill -f "tail -f stdin.fifo" 2>/dev/null
echo "client entré sur le serveur : $joined"
L="$C/logs/latest.log"
echo "erreurs client : $(grep -c '/ERROR\]' "$L")  avertissements bassecour : $(grep -ci 'bassecour' <(grep -E '/(WARN|ERROR)\]' "$L"))"
grep -E '/(WARN|ERROR)\]' "$L" | grep -i 'bassecour\|kubejs\|ftbquests\|modular_machinery\|chicken_roost' | cut -c1-300 | sort | uniq -c | sort -rn | head -40
rm -f "$C/kubejs/client_scripts/zz_sonde.js"
echo "--- noms affichés"; grep -h 'SONDE' "$C/logs/kubejs/client.log" 2>/dev/null | cut -c12-200
echo "--- textures ou modèles manquants : $(grep -c -i 'bassecour.*\(missing\|unable to load\|not found\)\|\(missing\|unable to load\).*bassecour' "$L")"
echo "--- kubejs client.log"; grep -E 'ERR|WARN' "$C/logs/kubejs/client.log" 2>/dev/null | cut -c1-300 | head -20
ls "$C"/crash-reports 2>/dev/null
