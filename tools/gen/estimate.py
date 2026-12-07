#!/usr/bin/env python3
"""Estimation grossière du temps de machine par chapitre (une machine de chaque, sans parallèle).

Pour chaque chapitre : matériaux maison nécessaires pour bâtir tous ses multiblocs
(carters, cœur, contrôleur, trappes du palier), convertis en secondes de machine en
remontant les recettes. Les objets d'autres mods comptent pour zéro (ils se récoltent).
Sert à repérer un chapitre absurde (trop court ou interminable), pas à mesurer le temps de jeu.
"""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import design as D  # noqa: E402
import generate as G  # noqa: E402

PROD = {}  # objet -> (secondes par lot, quantité par lot, [(ingrédient, n)])
for r in D.RECIPES:
    for e in r["outs"]:
        if not e[0].startswith("~") or True:
            chance = e[2] if len(e) > 2 else 1
            if chance >= 1:
                PROD.setdefault(e[0].lstrip("~"), (r["time"] / 20, e[1], [(i[0].lstrip("~"), i[1]) for i in r["ins"] if len(i) < 3]))
for res, cnt, pat, keys in D.SHAPED:
    flat = "".join(pat)
    PROD.setdefault(res, (0, cnt, [(v, flat.count(k)) for k, v in keys.items()]))
for res, cnt, ings in D.SHAPELESS:
    c = defaultdict(int)
    for i in ings:
        c[i] += 1
    PROD.setdefault(res, (0, cnt, list(c.items())))
for src, dst in D.SMELT:
    PROD.setdefault(dst, (5, 1, [(src, 1)]))


def cost(item, seen=()):
    """Secondes de machine pour une unité."""
    if item not in PROD or item in seen:
        return 0.0
    t, n, ins = PROD[item]
    return (t + sum(cost(i, seen + (item,)) * q for i, q in ins)) / n


def chapter(c):
    total = 0.0
    detail = []
    for m in D.MACHINES:
        if m["ch"] != c:
            continue
        nc, nx, nk = G.block_count(m)
        s = nc * cost(G.casing_of(m)) + nx * cost(m.get("core") or "") + sum(cost(i) for i in m["ctrl"]) + cost(m["center"])
        s += 4 * cost(G.casing_of(m))  # contrôleur
        total += s
        detail.append((m["id"], s))
    return total, detail


if __name__ == "__main__":
    grand = 0
    for c in sorted(D.CHAPTERS):
        t, d = chapter(c)
        grand += t
        print(f"chapitre {c} : {t / 3600:6.1f} h de machine ; " + ", ".join(f"{i} {s / 60:.0f} min" for i, s in d))
    print(f"total : {grand / 3600:.1f} h de machine (hors exploration, boss, récolte, autres mods)")
    missing = sorted(i for i in ("bassecour:" + x[0] for x in D.ITEMS) if i not in PROD)
    print("objets maison sans recette sûre (sortie à chance ou poule seulement) :", missing)
