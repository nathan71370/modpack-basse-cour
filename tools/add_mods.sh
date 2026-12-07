#!/usr/bin/env bash
# Ajoute à packwiz chaque ligne des fichiers de liste donnés : "<mr|cf>:<slug> [client|server|both]".
# Les lignes déjà traitées (modlist/.faits) sont sautées ; les échecs vont dans modlist/echecs.txt.
set -u
cd "$(dirname "$0")/.."
PW="${PACKWIZ:-$HOME/go/bin/packwiz}"
DONE=modlist/.faits; FAIL=modlist/echecs.txt
touch "$DONE"; : > "$FAIL.new"
for list in "$@"; do
  while read -r entry side _; do
    [[ -z "${entry:-}" || "$entry" == \#* ]] && continue
    [[ "${side:-}" == \#* ]] && side=""
    grep -qxF "$entry" "$DONE" && continue
    src="${entry%%:*}"; slug="${entry#*:}"
    case "$src" in
      mr) # packwiz cherche par mots-clés si le slug n'existe pas : on vérifie d'abord qu'il existe.
          code=$(curl -s -o /dev/null -w '%{http_code}' -A basse-cour-pack "https://api.modrinth.com/v2/project/$slug")
          [[ "$code" == 200 ]] || { echo "FAIL $entry (slug Modrinth inconnu)"; echo "$entry # slug Modrinth inconnu" >> "$FAIL.new"; continue; }
          cmd=(modrinth add "$slug" -y) ;;
      cf) cmd=(curseforge add "$slug" -y) ;;
      *) echo "$entry # source inconnue" >> "$FAIL.new"; continue ;;
    esac
    before=$(ls mods 2>/dev/null | sort)
    if out=$("$PW" "${cmd[@]}" 2>&1 </dev/null); then
      echo "$entry" >> "$DONE"
      if [[ -n "${side:-}" ]]; then
        f="mods/$slug.pw.toml"
        [[ -f "$f" ]] || f="mods/$(comm -13 <(echo "$before") <(ls mods | sort) | head -1)"
        [[ -f "$f" ]] && sed -i '' "s/^side = .*/side = \"$side\"/" "$f"
      fi
      echo "ok   $entry"
    else
      echo "FAIL $entry"
      echo "$entry # $(echo "$out" | tail -1 | cut -c1-150)" >> "$FAIL.new"
    fi
  done < "$list"
done
mv "$FAIL.new" "$FAIL"
echo "--- $(ls mods | wc -l | tr -d ' ') mods, $(wc -l < "$FAIL" | tr -d ' ') échecs"
