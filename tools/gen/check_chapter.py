#!/usr/bin/env python3
"""Vérifie un ou plusieurs modules de chapitre : python3 tools/gen/check_chapter.py tools/gen/chapters/xx.py
Affiche les erreurs (objet inconnu, dépendance inconnue, positions, textes manquants) et quelques chiffres."""
import importlib.util
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import book  # noqa: E402

bad = 0
for arg in sys.argv[1:]:
    f = Path(arg)
    spec = importlib.util.spec_from_file_location("chapitre_" + f.stem, f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    b = book.new_book(Path(__file__).parent)
    ch = mod.CHAPTER
    b.chapter(ch)
    b.resolve()
    errs = [e for e in b.errors if "dépendance inconnue" not in e or "/" not in e.split("dépendance inconnue ")[1]]
    nodesc = [q["key"] for q in ch["quests"] if not q.get("desc")]
    mono = [q["key"] for q in ch["quests"] if isinstance(q.get("title"), str) and not q.get("same_title")]
    print(f"{f.name} : {len(ch['quests'])} quêtes, {len(errs)} erreur(s), {len(nodesc)} sans description")
    for e in errs:
        print("  ERREUR", e)
    if nodesc:
        print("  sans description :", ", ".join(nodesc))
    if mono:
        print("  titre identique dans les deux langues (ajouter same_title=True si voulu) :", ", ".join(mono))
    bad += len(errs)
sys.exit(1 if bad else 0)
