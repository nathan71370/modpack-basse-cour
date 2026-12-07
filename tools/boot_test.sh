#!/usr/bin/env bash
# Monte un serveur dans .boot-test/, attend "Done (" (15 min max), l'arrête. Code 0 si démarré.
set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export JAVA="${JAVA:-$HOME/.sdkman/candidates/java/21.0.13.1+2-tem/bin/java}"
T="$ROOT/.boot-test"; mkdir -p "$T"
# l'index doit connaître les fichiers générés depuis le dernier passage, sinon ils ne sont pas installés
[ -x "$HOME/go/bin/packwiz" ] && (cd "$ROOT" && "$HOME/go/bin/packwiz" refresh >/dev/null)
"$ROOT/tools/build_server.sh" "$T" > "$T/build.log" 2>&1 || { echo "ÉCHEC de construction"; tail -30 "$T/build.log"; exit 1; }
cd "$T"
printf -- '-Xms2G\n-Xmx%s\n-XX:+UseG1GC\n' "${BOOT_MEM:-6G}" > user_jvm_args.txt
sed -i '' 's/^white-list=.*/white-list=false/; s/^online-mode=.*/online-mode=false/; s/^server-port=.*/server-port=25599/' server.properties
rm -rf crash-reports logs/latest.log; mkfifo -m 600 stdin.fifo 2>/dev/null || true
ARGS=$(ls libraries/net/neoforged/neoforge/*/unix_args.txt | tail -1)
( tail -f stdin.fifo | "$JAVA" @user_jvm_args.txt @"$ARGS" nogui > console.log 2>&1 ) &
start=$(date +%s); rc=1
while :; do
  sleep 5; now=$(( $(date +%s) - start ))
  if grep -q 'Done (' console.log 2>/dev/null; then rc=0; break; fi
  if ls crash-reports/* >/dev/null 2>&1; then echo "PLANTAGE après ${now}s"; break; fi
  if ! pgrep -f "$ARGS" >/dev/null; then echo "Le serveur s'est arrêté après ${now}s"; break; fi
  if (( now > ${BOOT_TIMEOUT:-900} )); then echo "DÉLAI dépassé"; break; fi
done
if (( rc == 0 )); then
  echo "DÉMARRÉ en ${now}s : $(grep 'Done (' console.log | tail -1)"
  sleep "${BOOT_IDLE:-0}"
  [[ -n "${BOOT_CMDS:-}" ]] && { printf '%b\n' "$BOOT_CMDS" > stdin.fifo; sleep 8; }
else
  if grep -q 'Loading errors encountered' console.log; then
    grep -A1 -E '^\t- ' console.log | grep -vE '^--$|^\t\tat ' | cut -c1-400 | head -60
  else
    grep -nE 'ERROR|FATAL|Exception|Caused by' console.log | tail -40; tail -15 console.log
  fi
  ls crash-reports 2>/dev/null | head -3
fi
echo stop > stdin.fifo; sleep 20; pkill -f "$ARGS" 2>/dev/null; pkill -f "tail -f stdin.fifo" 2>/dev/null
exit $rc
