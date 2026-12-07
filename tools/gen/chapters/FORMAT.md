# Écrire un onglet du livre de quêtes

Le livre de quêtes du modpack « Basse-Cour » (Minecraft 1.21.1, NeoForge, ~290 mods, 2 à 5 amis) est
généré. Chaque onglet (chapitre) est un fichier Python `tools/gen/chapters/NN_nom.py` qui définit un
dictionnaire `CHAPTER`. Le moteur est `tools/gen/book.py` ; ne le modifie pas.

## Ce qu'on attend d'un onglet

Le joueur doit pouvoir **apprendre et finir le mod rien qu'en suivant l'onglet** : des premiers pas
jusqu'à la fin de partie du mod, dans l'ordre où on le joue vraiment.

- **30 à 50 quêtes** pour un gros mod, 20 à 30 pour un petit. Pas de remplissage : chaque quête est une
  vraie étape (une machine, un outil, une ressource clé, un palier, un boss, un lieu).
- Chaque quête a une **description de 2 à 5 phrases** qui dit à quoi sert la chose, comment on l'obtient
  ou on l'utilise, et un conseil concret (piège courant, astuce d'automatisation, quoi viser ensuite).
  Écris ce que tu sais être vrai pour la version 1.21.1 du mod. En cas de doute sur une recette ou un
  mécanisme, vérifie dans le fichier du mod (voir plus bas) ou reste général plutôt que d'inventer.
- **Textes originaux**, écrits par toi. Ne recopie pas les quêtes d'un autre modpack (FTB, ATM…).
- **Deux langues partout** : chaque texte est un couple `("français", "English")`. Le français tutoie le
  joueur. Un nom propre identique dans les deux langues peut rester une simple chaîne (ajoute alors
  `same_title=True` à la quête si c'est son titre).
- Ton : direct, concret, un peu d'humour permis, jamais de blabla.
- Récompenses modestes et utiles (expérience, quelques matériaux du mod, un outil de départ). Rien qui
  court-circuite la progression (pas de machine de fin de partie offerte, pas de piles de diamants).

## Format

```python
"""Onglet Waystones (exemple)."""

CHAPTER = dict(
    id="waystones",                      # identifiant unique, minuscules et tirets bas ; = nom du fichier sans le numéro
    group="vie",                         # filiere | tech | magie | aventure | vie
    title=("Pierres de voyage", "Waystones"),
    subtitle=("Se téléporter d'un point à l'autre", "Teleport from place to place"),
    icon="waystones:waystone",
    quests=[
        dict(key="pierre", x=0, y=0, shape="hexagon", size=1.5,
             title=("Une première pierre", "A First Waystone"),
             desc=[("Les villages en ont souvent une. Clic droit pour l'activer : elle apparaît alors dans ta liste.",
                    "Villages often have one. Right-click to activate it: it then shows up in your list."),
                   ("Tu peux aussi en fabriquer une avec une pierre de rappel et de l'obsidienne.",
                    "You can also craft one with a warp stone and obsidian.")],
             tasks=[("item", "waystones:waystone")],
             rewards=[("xp", 50), ("item", "minecraft:ender_pearl", 2)]),
        dict(key="parchemin", x=2, y=0,
             title=("Parchemin de rappel", "Warp Scroll"),
             desc=[("À usage unique : il te ramène à une pierre de ton choix.",
                    "Single use: it takes you back to a waystone of your choice.")],
             tasks=[("item", "waystones:warp_scroll", 3)],
             deps=["pierre"]),
    ],
)
```

### Champs d'une quête

| Champ | Rôle |
|---|---|
| `key` | identifiant de la quête dans l'onglet (minuscules, chiffres, `_`). **Ne le change plus une fois écrit** : la progression des joueurs en dépend. |
| `x`, `y` | position dans la grille, par pas de 0,5. Deux quêtes doivent être à **au moins 1 case** l'une de l'autre (le vérificateur refuse sinon) ; vise 1,5 à 2 d'écart. |
| `title` | titre (couple fr/en) |
| `subtitle` | sous-titre court, facultatif |
| `desc` | liste de paragraphes (couples fr/en) |
| `tasks` | liste de tâches, voir ci-dessous. Plusieurs tâches = toutes à remplir. |
| `deps` | clés des quêtes à finir avant (`"cle"` dans le même onglet) |
| `rewards` | `("xp", n)` ou `("item", "mod:objet", n)` ; par défaut 50 d'expérience |
| `icon` | objet affiché, si différent de celui de la première tâche |
| `shape` | `circle` (défaut), `square`, `rsquare`, `diamond`, `pentagon`, `hexagon`, `octagon`, `heart`, `gear` |
| `size` | taille (1 par défaut ; 1,5 ou 2 pour une étape majeure) |
| `optional` | `True` pour une quête annexe |

### Tâches

- `("item", "mod:objet")` ou `("item", "mod:objet", 16)` : avoir l'objet dans l'inventaire.
- `("kill", "mod:creature")` ou `("kill", "mod:creature", 5)` : tuer.
- `("dim", "mod:dimension")` : entrer dans la dimension.
- `("check", ("Texte de la case", "Checkbox text"))` : case à cocher, pour une étape qu'on ne peut pas
  détecter (construire une structure, lire un guide). À utiliser avec modération.

Codes de couleur autorisés dans les textes : `&6texte&r` (or), `&e`, `&a`, `&b`, `&c`, `&d`, toujours
refermés par `&r`. Sers-t'en seulement pour faire ressortir le nom d'un objet clé.

### Mise en page

Dessine un **arbre lisible** : la progression va de gauche à droite (ou de haut en bas), les branches
annexes partent vers le haut ou le bas. Pas de grille compacte de 6 colonnes sans liens. La première
quête est en (0, 0), grande (`size=1.5`), sans dépendance. Les étapes majeures ont une forme différente
(`hexagon`, `diamond`, `gear`…). Reste dans environ −12…+24 en x et −10…+10 en y.

## Identifiants : uniquement ceux qui existent

Tous les objets, créatures et dimensions du pack sont dans `tools/gen/known_items.json`
(clés `items`, `entities`, `dimensions`). Cherche dedans, par exemple :

```bash
python3 -c "import json;k=json.load(open('tools/gen/known_items.json'));print('\n'.join(i for i in k['items'] if i.startswith('waystones:')))"
```

Un identifiant absent fait échouer la génération. Si un objet auquel tu pensais n'existe pas dans cette
version du mod, prends l'objet qui le remplace ou retire la quête.

Les fichiers des mods sont dans `.boot-test/mods/*.jar` (des archives zip). Pour vérifier une recette :
`unzip -l fichier.jar | grep recipe` puis `unzip -p fichier.jar chemin/recette.json`. Lecture seule : ne
modifie rien dans `.boot-test`, ne lance pas le jeu.

## Ce que le pack change

Le pack a une filière maison (espace de noms `bassecour`) : 34 multiblocs qui produisent, chapitre après
chapitre, fonte, acier cémenté, cupralite, polymère, silicium, stellarite, et des « modules ». Quelques
recettes d'autres mods passent par elle. **Signale-le dans la quête concernée** si ton onglet en parle :

| Objet | Recette du pack |
|---|---|
| `mekanism:steel_casing` | lingots d'acier cémenté + verre + un **module électrique** (`bassecour:module_electrique`, « Electrical Module », chapitre 3 de la filière) |
| `ae2:controller` | pierre céleste lisse + cristaux de fluix + un **module électrique** |
| `ad_astra:nasa_workbench` | plaques d'acier cémenté + levier + établi + un **module chimique** (`bassecour:module_chimique`, « Chemical Module », chapitre 4) |
| `industrialforegoing:machine_frame_pity` | bûches + **engrenages de fonte** (`bassecour:fonte_gear`, « Cast Iron Gear », chapitre 1) + bloc de redstone |
| `powah:energizing_orb` | verre + diamant + **plaques de cupralite** (`bassecour:cupralite_plate`, « Cupralite Plate », chapitre 3) |
| `oritech:machine_core_1` | **plaques et engrenages de fonte** + redstone |

Noms anglais du contenu maison : voir `tools/gen/en.py`. L'onglet de la filière s'appelle « La filière »
/ « The Line ». Les poules (mod Roost Ultimate, `chicken_roost`) pondent presque toutes les ressources,
y compris celles des dimensions : tu peux le rappeler quand une ressource est pénible à récolter.

Le pack ne contient **ni Mystical Agriculture ni GregTech**. Les métaux en double sont unifiés par Almost
Unified (une seule sorte de lingot d'étain, etc.).

## Vérifier

```bash
python3 tools/gen/check_chapter.py tools/gen/chapters/NN_nom.py
```

Le fichier est terminé quand cette commande affiche `0 erreur(s)` et aucune quête sans description.
