#!/usr/bin/env python3
"""Contrôle des règles du pack : nombre de mods, interdits, obligatoires, côtés, doublons."""
import argparse
import sys
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED = {"roost-ultimate", "kubejs", "modular-machinery-reborn", "ftb-quests", "ftb-teams", "jei"}
SIDES = {"both", "client", "server"}


def load_mods(mods_dir: Path) -> list[dict]:
    mods = []
    for f in sorted(mods_dir.glob("*.pw.toml")):
        d = tomllib.loads(f.read_text())
        mods.append({
            "name": d.get("name", ""),
            "filename": d.get("filename", ""),
            "side": d.get("side", ""),
            "slug": f.name[: -len(".pw.toml")],
        })
    return mods


def load_excluded(path: Path) -> set[str]:
    out = set()
    for line in path.read_text().splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            out.add(line)
    return out


def _matches(slug: str, pattern: str) -> bool:
    if pattern.endswith("*"):
        return slug.startswith(pattern[:-1])
    return slug == pattern


def _has(slugs: set[str], required: str) -> bool:
    return any(s == required or s.startswith(required + "-") for s in slugs)


def check(mods: list[dict], excluded: set[str], required: set[str], min_mods: int) -> list[str]:
    violations = []
    if len(mods) < min_mods:
        violations.append(f"seulement {len(mods)} mods, il en faut au moins {min_mods}")
    slugs = {m["slug"] for m in mods}
    for m in mods:
        for pat in excluded:
            if _matches(m["slug"], pat):
                violations.append(f"mod interdit présent : {m['slug']} (règle {pat})")
        if m["side"] not in SIDES:
            violations.append(f"side invalide pour {m['slug']} : {m['side']!r}")
    for r in sorted(required):
        if not _has(slugs, r):
            violations.append(f"mod obligatoire absent : {r}")
    for slug, n in Counter(m["slug"] for m in mods).items():
        if n > 1:
            violations.append(f"slug en double : {slug}")
    return violations


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-mods", type=int, default=201)
    args = ap.parse_args()
    mods = load_mods(ROOT / "mods")
    violations = check(mods, load_excluded(ROOT / "modlist" / "exclus.txt"), REQUIRED, args.min_mods)
    pack = tomllib.loads((ROOT / "pack.toml").read_text())
    if pack["versions"].get("minecraft") != "1.21.1":
        violations.append("pack.toml : minecraft doit valoir 1.21.1")
    sides = Counter(m["side"] for m in mods)
    print(f"{len(mods)} mods ({dict(sides)})")
    for v in violations:
        print("VIOLATION:", v)
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
