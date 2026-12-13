"""Définition de la filière maison de Basse-Cour : matériaux, multiblocs, recettes, poules, quêtes.

Tout le contenu du pack est décrit ici ; generate.py en tire les fichiers du jeu.
Identifiants : espace de noms `bassecour`. `B('x')` = 'bassecour:x'.
"""

NS = "bassecour"


def B(x):
    return f"{NS}:{x}"


MMR = "modular_machinery_reborn"

# ---------------------------------------------------------------- matériaux
# (id, nom français, forme de texture, couleur)
ITEMS = [
    # chapitre 1
    ("argile_refractaire", "Argile réfractaire", "dust", 0xC9A27A),
    ("brique_refractaire", "Brique réfractaire", "brick", 0xD9B48A),
    ("fer_concasse", "Fer concassé", "crushed", 0xB8A090),
    ("cuivre_concasse", "Cuivre concassé", "crushed", 0xC97B4A),
    ("or_concasse", "Or concassé", "crushed", 0xE6C44A),
    ("laitier", "Laitier", "dust", 0x6E6A66),
    ("fonte_ingot", "Lingot de fonte", "ingot", 0x5B5F66),
    ("fonte_plate", "Plaque de fonte", "plate", 0x5B5F66),
    ("fonte_rod", "Tige de fonte", "rod", 0x5B5F66),
    ("fonte_gear", "Engrenage de fonte", "gear", 0x5B5F66),
    ("matrice_plaque", "Matrice à plaque", "disc", 0xD9B48A),
    ("matrice_tige", "Matrice à tige", "disc", 0xB98A5A),
    ("matrice_engrenage", "Matrice à engrenage", "disc", 0x8F6A46),
    ("matrice_fil", "Matrice à fil", "disc", 0x6E6A66),
    ("acier_brut", "Acier brut", "crushed", 0x7F8894),
    # chapitre 2
    ("coke_bc", "Coke métallurgique", "gem", 0x3A3A3E),
    ("brai", "Brai", "dust", 0x2A2420),
    ("acier_ingot", "Lingot d'acier cémenté", "ingot", 0x9AA6B4),
    ("acier_plate", "Plaque d'acier cémenté", "plate", 0x9AA6B4),
    ("acier_rod", "Tige d'acier cémenté", "rod", 0x9AA6B4),
    ("acier_gear", "Engrenage d'acier cémenté", "gear", 0x9AA6B4),
    ("module_mecanique", "Module mécanique", "module", 0x9AA6B4),
    # chapitre 3
    ("cupralite_ingot", "Lingot de cupralite", "ingot", 0xE08A3C),
    ("cupralite_plate", "Plaque de cupralite", "plate", 0xE08A3C),
    ("cupralite_wire", "Fil de cupralite", "wire", 0xE08A3C),
    ("bobine", "Bobine de cupralite", "coil", 0xE08A3C),
    ("moteur", "Moteur électrique", "module", 0xC06A2C),
    ("module_electrique", "Module électrique", "module", 0xE08A3C),
    # chapitre 4
    ("polymere", "Granulés de polymère", "dust", 0x3FA7A0),
    ("polymere_plate", "Plaque de polymère", "plate", 0x3FA7A0),
    ("joint", "Joint d'étanchéité", "ring", 0x2F7F7A),
    ("cable_isole", "Câble isolé", "wire", 0x2F7F7A),
    ("fibre_carbone", "Fibre de carbone", "plate", 0x2B2B30),
    ("module_chimique", "Module chimique", "module", 0x3FA7A0),
    # chapitre 5
    ("silicium_pur", "Silicium purifié", "gem", 0x6C7388),
    ("lingot_monocristal", "Lingot monocristallin", "rod", 0x8E97B8),
    ("galette", "Galette de silicium", "disc", 0x8E97B8),
    ("puce", "Puce gravée", "chip", 0x4E8B4A),
    ("processeur", "Processeur", "chip", 0x7A4EB0),
    ("module_logique", "Module logique", "module", 0x7A4EB0),
    # chapitre 6
    ("matiere_exotique", "Matière exotique", "gem", 0xD04AD8),
    ("stellarite_ingot", "Lingot de stellarite", "ingot", 0xF4E27A),
    ("stellarite_plate", "Plaque de stellarite", "plate", 0xF4E27A),
    ("module_stellaire", "Module stellaire", "module", 0xF4E27A),
    ("oeuf_stellaire", "Œuf stellaire", "egg", 0xFFF2B0),
]

# (id, nom, couleur) — carters : un par chapitre
BLOCKS = [
    ("briques_refractaires", "Briques réfractaires", 0xD9B48A, "bricks"),
    ("carter_fonte", "Carter de fonte", 0x5B5F66, "casing"),
    ("carter_acier", "Carter d'acier cémenté", 0x9AA6B4, "casing"),
    ("carter_cupralite", "Carter de cupralite", 0xE08A3C, "casing"),
    ("carter_polymere", "Carter de salle blanche", 0xD8E6E4, "casing"),
    ("carter_composite", "Carter composite", 0x4A3F66, "casing"),
    ("carter_stellaire", "Carter stellaire", 0xF4E27A, "casing"),
    ("bloc_bobine", "Bloc de bobinage", 0xE08A3C, "coilblock"),
]

# (id, nom, couleur)
FLUIDS = [
    ("vapeur", "Vapeur", 0xE8EEF2),
    ("goudron", "Goudron", 0x1E1A16),
    ("huile_legere", "Huile légère", 0xB58A2A),
    ("electrolyte", "Électrolyte", 0x6ED0E8),
    ("naphta", "Naphta", 0xE6D07A),
    ("resine", "Résine", 0xC8743A),
    ("lubrifiant", "Lubrifiant", 0x8A7A2A),
    ("plasma", "Plasma", 0xFF7AF0),
]

CASING = {1: "briques_refractaires", 2: "carter_fonte", 3: "carter_acier", 4: "carter_cupralite",
          5: "carter_polymere", 6: "carter_composite"}

# matériau des plaques pour fabriquer le carter du chapitre et les trappes de ce palier
PLATE = {2: "fonte_plate", 3: "acier_plate", 4: "cupralite_plate", 5: "polymere_plate", 6: "fibre_carbone",
         7: "stellarite_plate"}
HATCH_TIER = {2: "normal", 3: "reinforced", 4: "big", 5: "huge", 6: "ludicrous"}
HATCH_PREV = {"normal": "small", "reinforced": "normal", "big": "reinforced", "huge": "big", "ludicrous": "huge"}

# trappes de parallélisme : (palier, module, plaque, bloc central)
PARALLEL = [
    ("basic", "module_mecanique", "acier_plate", B("carter_acier")),
    ("medium", "module_electrique", "cupralite_plate", f"{MMR}:parallel_hatch_basic"),
    ("advanced", "module_chimique", "polymere_plate", f"{MMR}:parallel_hatch_medium"),
    ("max", "module_logique", "fibre_carbone", f"{MMR}:parallel_hatch_advanced"),
    ("ultimate", "module_stellaire", "stellarite_plate", f"{MMR}:parallel_hatch_max"),
]

CHAPTERS = {
    1: ("Terre et feu", "minecraft:bricks",
        "De l'argile, du charbon de bois et du minerai : on bâtit les premiers fours en briques réfractaires."),
    2: ("Acier et vapeur", B("acier_ingot"),
        "La fonte devient acier, le charbon devient coke et goudron, et la vapeur fait tourner les ateliers."),
    3: ("Le courant", B("bobine"),
        "La vapeur devient électricité. Un nouvel alliage, la cupralite, conduit le courant dans toute l'usine."),
    4: ("Pétrochimie", B("polymere"),
        "Le goudron des cokeries cache du naphta, de la résine et des polymères. Place à la chimie lourde."),
    5: ("Silicium", B("processeur"),
        "Du quartz au processeur : purifier, tirer un cristal, le scier, le graver. La salle blanche t'attend."),
    6: ("Les astres", B("stellarite_ingot"),
        "Accélérer la matière, allumer un plasma, forger la stellarite… et couver l'Œuf stellaire."),
}

# ---------------------------------------------------------------- multiblocs
# shape : (largeur, hauteur, profondeur) ; core : bloc intérieur (None = air) ; top : (bloc, hauteur) cheminée
# ctrl : ingrédients du contrôleur en plus du carter : liste de 4 objets (N, E, S, O autour du centre)
# center : objet au centre de la recette du contrôleur (porte d'exploration éventuelle)
MACHINES = [
    # ---- chapitre 1
    dict(id="malaxeur", name="Malaxeur d'argile", ch=1, shape=(3, 3, 3), core="minecraft:clay",
         ctrl=["minecraft:clay_ball", "minecraft:bucket", "minecraft:clay_ball", "minecraft:stick"], center="minecraft:cauldron",
         desc="Mélange argile, sable et eau pour produire l'argile réfractaire en quantité."),
    dict(id="four_chamotte", name="Four à chamotte", ch=1, shape=(3, 3, 3), core="minecraft:magma_block", top=("minecraft:bricks", 2),
         ctrl=["minecraft:charcoal", "minecraft:brick", "minecraft:charcoal", "minecraft:brick"], center="minecraft:furnace",
         desc="Cuit l'argile réfractaire en briques, bien plus vite qu'un four ordinaire."),
    dict(id="concasseur", name="Concasseur à mâchoires", ch=1, shape=(3, 3, 3), core="minecraft:iron_block",
         ctrl=["minecraft:flint", "minecraft:iron_ingot", "minecraft:flint", "minecraft:iron_ingot"], center="minecraft:piston",
         desc="Broie le minerai brut : chaque morceau donne deux portions de minerai concassé."),
    dict(id="bas_fourneau", name="Bas fourneau", ch=1, shape=(3, 4, 3), core="minecraft:magma_block", top=("minecraft:bricks", 1),
         ctrl=["minecraft:charcoal", B("fer_concasse"), "minecraft:charcoal", B("fer_concasse")], center="minecraft:blast_furnace",
         desc="Réduit le fer concassé au charbon de bois pour couler la fonte. Le laitier est un sous-produit utile."),
    dict(id="martinet", name="Martinet", ch=1, shape=(3, 3, 4), core="minecraft:anvil",
         ctrl=[B("fonte_ingot"), "minecraft:stick", B("fonte_ingot"), "minecraft:stick"], center="minecraft:anvil",
         desc="Marteau mécanique : forge plaques, tiges et engrenages de fonte."),
    dict(id="haut_fourneau", name="Haut fourneau à vent chaud", ch=1, shape=(5, 6, 5), core="minecraft:magma_block", top=("minecraft:bricks", 2),
         ctrl=[B("fonte_plate"), B("fonte_gear"), B("fonte_plate"), B("fonte_gear")], center="twilightforest:naga_scale", piece=True,
         desc="Pièce maîtresse du chapitre. Coule la fonte en masse et produit l'acier brut. "
              "Son contrôleur demande une écaille du Naga, gardien de la Forêt du Crépuscule."),
    # ---- chapitre 2
    dict(id="cokerie", name="Cokerie", ch=2, shape=(3, 3, 5), core="minecraft:coal_block", top=("minecraft:iron_bars", 1),
         ctrl=[B("fonte_plate"), "minecraft:coal", B("fonte_plate"), "minecraft:coal"], center="minecraft:furnace",
         desc="Distille le charbon à l'abri de l'air : du coke d'un côté, du goudron de l'autre."),
    dict(id="chaudiere", name="Chaudière à tubes", ch=2, shape=(3, 4, 3), core="minecraft:copper_block", top=("minecraft:iron_bars", 1),
         ctrl=[B("fonte_plate"), "minecraft:copper_ingot", B("fonte_plate"), "minecraft:copper_ingot"], center="minecraft:cauldron",
         desc="Brûle du coke pour changer l'eau en vapeur. La vapeur alimente les ateliers du chapitre."),
    dict(id="convertisseur", name="Convertisseur", ch=2, shape=(3, 4, 3), core="minecraft:magma_block",
         ctrl=[B("fonte_plate"), B("fonte_rod"), B("fonte_plate"), B("fonte_rod")], center=B("acier_brut"),
         desc="Souffle de la vapeur dans l'acier brut pour obtenir l'acier cémenté."),
    dict(id="laminoir", name="Laminoir", ch=2, shape=(5, 3, 3), core="minecraft:smooth_stone",
         ctrl=[B("acier_ingot"), B("fonte_gear"), B("acier_ingot"), B("fonte_gear")], center="minecraft:piston",
         desc="Écrase l'acier entre ses cylindres : plaques, tiges et engrenages."),
    dict(id="colonne_distillation", name="Colonne de distillation", ch=2, shape=(3, 7, 3), core="minecraft:copper_block",
         ctrl=[B("acier_plate"), "minecraft:glass", B("acier_plate"), "minecraft:glass"], center="minecraft:cauldron",
         desc="Sépare le goudron : de l'huile légère en haut, du brai solide en bas."),
    dict(id="acierie", name="Aciérie", ch=2, shape=(5, 5, 7), core="minecraft:magma_block", top=("minecraft:iron_bars", 2),
         ctrl=[B("acier_plate"), B("acier_gear"), B("acier_plate"), B("acier_gear")], center="twilightforest:lich_trophy", piece=True,
         desc="Pièce maîtresse du chapitre. Produit l'acier en masse et assemble les modules mécaniques. "
              "Son contrôleur enferme le trophée de la Liche."),
    # ---- chapitre 3
    dict(id="turbine", name="Turbine à vapeur", ch=3, shape=(3, 3, 5), core="minecraft:copper_block", energy_out=True,
         ctrl=[B("acier_plate"), B("acier_gear"), B("acier_plate"), B("acier_gear")], center=B("module_mecanique"),
         desc="Transforme la vapeur en électricité : c'est la première source de courant de la filière, à bâtir avant les machines électriques. Plus tard elle brûle aussi le naphta, puis le plasma, pour beaucoup plus de courant (prévois alors une trappe de sortie d'énergie d'un palier supérieur)."),
    dict(id="four_arc", name="Four à arc", ch=3, shape=(3, 4, 3), core="minecraft:lightning_rod", energy=True,
         ctrl=[B("acier_plate"), "minecraft:lightning_rod", B("acier_plate"), "minecraft:lightning_rod"], center=B("module_mecanique"),
         desc="Fond cuivre, zinc et nickel sous un arc électrique pour créer la cupralite."),
    dict(id="trefilerie", name="Tréfilerie", ch=3, shape=(5, 3, 3), core="minecraft:chain", energy=True,
         ctrl=[B("cupralite_ingot"), B("acier_gear"), B("cupralite_ingot"), B("acier_gear")], center=B("module_mecanique"),
         desc="Étire la cupralite en fil et la lamine en plaques."),
    dict(id="bobineuse", name="Bobineuse", ch=3, shape=(3, 3, 3), core="minecraft:chain", energy=True,
         ctrl=[B("cupralite_wire"), B("acier_rod"), B("cupralite_wire"), B("acier_rod")], center=B("module_mecanique"),
         desc="Enroule le fil en bobines et assemble les moteurs électriques."),
    dict(id="cuve_electrolyse", name="Cuve d'électrolyse", ch=3, shape=(5, 3, 5), core="minecraft:copper_block", energy=True,
         ctrl=[B("cupralite_plate"), "minecraft:redstone", B("cupralite_plate"), "minecraft:redstone"], center="minecraft:cauldron",
         desc="Prépare l'électrolyte et recycle le laitier en matériaux utiles."),
    dict(id="atelier_electromecanique", name="Atelier d'électromécanique", ch=3, shape=(5, 5, 7), core=B("bloc_bobine"), energy=True,
         ctrl=[B("cupralite_plate"), B("moteur"), B("cupralite_plate"), B("moteur")], center="undergarden:forgotten_ingot", piece=True,
         desc="Pièce maîtresse du chapitre. Assemble les modules électriques, clés de nombreux autres mods. "
              "Son contrôleur demande un lingot oublié, arraché au Gardien oublié du Jardin souterrain."),
    # ---- chapitre 4
    dict(id="craqueur", name="Craqueur", ch=4, shape=(3, 5, 3), core="minecraft:copper_block", energy=True,
         ctrl=[B("cupralite_plate"), B("acier_rod"), B("cupralite_plate"), B("acier_rod")], center=B("module_electrique"),
         desc="Casse l'huile légère à la vapeur pour en tirer le naphta."),
    dict(id="reacteur_chimique", name="Réacteur chimique", ch=4, shape=(3, 3, 3), core="minecraft:tinted_glass", energy=True,
         ctrl=[B("cupralite_plate"), "minecraft:glass", B("cupralite_plate"), "minecraft:glass"], center=B("module_electrique"),
         desc="Fait réagir le naphta pour obtenir la résine."),
    dict(id="autoclave", name="Autoclave", ch=4, shape=(3, 3, 4), core="minecraft:tinted_glass", energy=True,
         ctrl=[B("cupralite_plate"), B("acier_plate"), B("cupralite_plate"), B("acier_plate")], center=B("module_electrique"),
         desc="Durcit la résine sous pression : des granulés de polymère."),
    dict(id="extrudeuse", name="Extrudeuse", ch=4, shape=(5, 3, 3), core="minecraft:smooth_stone", energy=True,
         ctrl=[B("polymere"), B("moteur"), B("polymere"), B("moteur")], center=B("module_electrique"),
         desc="Met le polymère en forme : plaques, joints et gaines de câble."),
    dict(id="colonne_fractionnement", name="Colonne de fractionnement", ch=4, shape=(3, 9, 3), core="minecraft:copper_block", energy=True,
         ctrl=[B("cupralite_plate"), B("joint"), B("cupralite_plate"), B("joint")], center=B("module_electrique"),
         desc="Très haute colonne qui tire du brai le lubrifiant et la fibre de carbone."),
    dict(id="raffinerie", name="Raffinerie", ch=4, shape=(7, 5, 7), core="minecraft:copper_block", top=("minecraft:iron_bars", 3), energy=True,
         ctrl=[B("polymere_plate"), B("joint"), B("polymere_plate"), B("joint")], center="cataclysm:ignitium_ingot", piece=True,
         desc="Pièce maîtresse du chapitre. Traite le goudron d'un seul tenant et assemble les modules chimiques. "
              "Son contrôleur demande un lingot d'ignitium, pris à Ignis."),
    # ---- chapitre 5
    dict(id="purificateur", name="Four de purification", ch=5, shape=(3, 4, 3), core="minecraft:quartz_block", energy=True,
         ctrl=[B("polymere_plate"), "minecraft:quartz", B("polymere_plate"), "minecraft:quartz"], center=B("module_chimique"),
         desc="Réduit le quartz au coke pour obtenir le silicium purifié."),
    dict(id="tireuse_cristal", name="Tireuse de monocristal", ch=5, shape=(3, 7, 3), core="minecraft:glass", energy=True,
         ctrl=[B("polymere_plate"), B("silicium_pur"), B("polymere_plate"), B("silicium_pur")], center=B("module_chimique"),
         desc="Tire lentement un seul cristal géant hors du silicium fondu."),
    dict(id="scie_diamant", name="Scie à fil diamanté", ch=5, shape=(5, 3, 3), core="minecraft:chain", energy=True,
         ctrl=[B("polymere_plate"), "minecraft:diamond", B("polymere_plate"), "minecraft:diamond"], center=B("module_chimique"),
         desc="Découpe le lingot monocristallin en galettes."),
    dict(id="graveur", name="Graveur photolithographique", ch=5, shape=(3, 3, 5), core="minecraft:sea_lantern", energy=True,
         ctrl=[B("polymere_plate"), B("galette"), B("polymere_plate"), B("galette")], center=B("module_chimique"),
         desc="Grave les circuits sur les galettes à la lumière."),
    dict(id="assembleuse", name="Assembleuse de précision", ch=5, shape=(5, 3, 5), core="minecraft:observer", energy=True,
         ctrl=[B("polymere_plate"), B("puce"), B("polymere_plate"), B("puce")], center=B("module_chimique"),
         desc="Monte les puces sur leur support : voici le processeur."),
    dict(id="fonderie_puces", name="Fonderie de puces", ch=5, shape=(7, 5, 7), core="minecraft:sea_lantern", energy=True,
         ctrl=[B("fibre_carbone"), B("processeur"), B("fibre_carbone"), B("processeur")], center="deeperdarker:heart_of_the_deep", piece=True,
         desc="Pièce maîtresse du chapitre. Grande salle blanche qui produit processeurs et modules logiques en série. "
              "Son contrôleur demande un Cœur des profondeurs, laissé par le Warden."),
    # ---- chapitre 6
    dict(id="accelerateur", name="Accélérateur linéaire", ch=6, shape=(3, 3, 9), core=B("bloc_bobine"), energy=True,
         ctrl=[B("fibre_carbone"), B("bobine"), B("fibre_carbone"), B("bobine")], center=B("module_logique"),
         desc="Long tunnel d'aimants : il arrache à la matière ordinaire une matière exotique."),
    dict(id="chambre_plasma", name="Chambre à plasma", ch=6, shape=(5, 5, 5), core="minecraft:glowstone", energy=True,
         ctrl=[B("fibre_carbone"), B("matiere_exotique"), B("fibre_carbone"), B("matiere_exotique")], center=B("module_logique"),
         desc="Confine et allume le plasma. Très gourmande en courant."),
    dict(id="forge_stellaire", name="Forge stellaire", ch=6, shape=(5, 5, 7), core="minecraft:end_stone_bricks", energy=True,
         ctrl=[B("fibre_carbone"), "minecraft:netherite_ingot", B("fibre_carbone"), "minecraft:netherite_ingot"], center="cataclysm:witherite_ingot",
         desc="Forge la stellarite dans le plasma. Son contrôleur demande un lingot de witherite, pris au Harbinger."),
    dict(id="couveuse_stellaire", name="Couveuse stellaire", ch=6, shape=(9, 9, 9), core=None, energy=True, casing="carter_stellaire",
         ctrl=[B("module_stellaire"), "minecraft:nether_star", B("module_stellaire"), "minecraft:nether_star"], center="minecraft:dragon_egg", piece=True,
         desc="Le Grand Œuvre de la basse-cour : un cube géant de carter stellaire où couve l'Œuf stellaire. "
              "Il réclame la production de tous les chapitres et les trophées des plus grands boss."),
]

# ---------------------------------------------------------------- recettes des multiblocs
# R(machine, durée en ticks, entrées, sorties, énergie FE/tick)
# entrée/sortie : (id, quantité[, chance]) ; un id commençant par '#' est une étiquette ; un fluide est préfixé '~' (mB)
def R(m, t, i, o, e=0):
    return dict(machine=m, time=t, ins=i, outs=o, energy=e)


W = "~minecraft:water"
# matrices : posées dans le bus d'entrée, jamais consommées (chance 0) ; elles choisissent le produit
MP, MT, ME, MF = ((B("matrice_" + k), 1, 0) for k in ("plaque", "tige", "engrenage", "fil"))
RECIPES = [
    # ---- chapitre 1
    R("malaxeur", 100, [("minecraft:clay_ball", 4), ("#c:sands", 2), (W, 250)], [(B("argile_refractaire"), 6)]),
    R("four_chamotte", 120, [(B("argile_refractaire"), 4), ("#minecraft:coals", 1)], [(B("brique_refractaire"), 4)]),
    R("concasseur", 80, [("#c:raw_materials/iron", 1)], [(B("fer_concasse"), 2), ("minecraft:gravel", 1, 0.2)]),
    R("concasseur", 80, [("#c:raw_materials/copper", 1)], [(B("cuivre_concasse"), 2), ("minecraft:gravel", 1, 0.2)]),
    R("concasseur", 80, [("#c:raw_materials/gold", 1)], [(B("or_concasse"), 2), ("minecraft:gravel", 1, 0.2)]),
    R("concasseur", 60, [("#c:cobblestones", 1)], [("minecraft:gravel", 1)]),
    R("concasseur", 60, [(B("laitier"), 2)], [("minecraft:gravel", 1), ("minecraft:iron_nugget", 1, 0.25)]),
    R("concasseur", 60, [("minecraft:gravel", 1)], [("minecraft:sand", 1), ("minecraft:flint", 1, 0.25)]),
    R("bas_fourneau", 200, [(B("fer_concasse"), 2), ("#minecraft:coals", 1)], [(B("fonte_ingot"), 2), (B("laitier"), 1, 0.5)]),
    R("martinet", 60, [(B("fonte_ingot"), 1), MP], [(B("fonte_plate"), 1)]),
    R("martinet", 60, [(B("fonte_ingot"), 2), MT], [(B("fonte_rod"), 4)]),
    R("martinet", 100, [(B("fonte_plate"), 4), ME], [(B("fonte_gear"), 1)]),
    R("haut_fourneau", 300, [(B("fer_concasse"), 8), ("#minecraft:coals", 4), (B("laitier"), 1)], [(B("fonte_ingot"), 12), (B("laitier"), 2)]),
    R("haut_fourneau", 400, [(B("fonte_ingot"), 4), ("minecraft:calcite", 1), ("#minecraft:coals", 2)], [(B("acier_brut"), 3), (B("laitier"), 1)]),
    # ---- chapitre 2
    R("cokerie", 200, [("minecraft:coal", 2)], [(B("coke_bc"), 2), ("~" + B("goudron"), 250)]),
    R("cokerie", 200, [("#minecraft:logs_that_burn", 4)], [("minecraft:charcoal", 4), ("~" + B("goudron"), 100)]),
    R("chaudiere", 100, [(W, 1000), (B("coke_bc"), 1)], [("~" + B("vapeur"), 4000)]),
    R("chaudiere", 100, [(W, 1000), ("#minecraft:coals", 2)], [("~" + B("vapeur"), 2000)]),
    R("chaudiere", 100, [(W, 1000), ("~" + B("goudron"), 250)], [("~" + B("vapeur"), 3000)]),
    R("chaudiere", 100, [(W, 1000), ("~" + B("huile_legere"), 250)], [("~" + B("vapeur"), 6000)]),
    R("chaudiere", 100, [(W, 1000), (B("brai"), 1)], [("~" + B("vapeur"), 4000)]),
    R("convertisseur", 160, [(B("acier_brut"), 2), ("~" + B("vapeur"), 500)], [(B("acier_ingot"), 2), (B("laitier"), 1, 0.3)]),
    R("laminoir", 60, [(B("acier_ingot"), 1), MP, ("~" + B("vapeur"), 100)], [(B("acier_plate"), 1)]),
    R("laminoir", 60, [(B("acier_ingot"), 2), MT, ("~" + B("vapeur"), 100)], [(B("acier_rod"), 4)]),
    R("laminoir", 100, [(B("acier_plate"), 4), ME, ("~" + B("vapeur"), 200)], [(B("acier_gear"), 1)]),
    R("laminoir", 60, [("#c:ingots/iron", 1), MP, ("~" + B("vapeur"), 100)], [("create:iron_sheet", 1)]),
    R("laminoir", 60, [("#c:ingots/copper", 1), MP, ("~" + B("vapeur"), 100)], [("create:copper_sheet", 1)]),
    R("laminoir", 60, [("#c:ingots/gold", 1), MP, ("~" + B("vapeur"), 100)], [("create:golden_sheet", 1)]),
    R("laminoir", 60, [("#c:ingots/brass", 1), MP, ("~" + B("vapeur"), 100)], [("create:brass_sheet", 1)]),
    R("colonne_distillation", 240, [("~" + B("goudron"), 1000), ("~" + B("vapeur"), 500)], [("~" + B("huile_legere"), 400), (B("brai"), 2)]),
    R("acierie", 300, [(B("fonte_ingot"), 8), ("minecraft:calcite", 1), ("~" + B("vapeur"), 2000)], [(B("acier_ingot"), 8), (B("laitier"), 2)]),
    R("acierie", 200, [(B("acier_gear"), 2), (B("acier_plate"), 4), (B("fonte_rod"), 4), ("~" + B("vapeur"), 1000)], [(B("module_mecanique"), 1)]),
    R("acierie", 160, [("create:golden_sheet", 1), (B("acier_gear"), 1), (B("fonte_rod"), 2), ("~" + B("vapeur"), 500)], [("create:precision_mechanism", 1)]),
    # ---- chapitre 3
    R("turbine", 100, [("~" + B("vapeur"), 1000)], [], -120),
    R("turbine", 100, [("~" + B("naphta"), 100)], [], -1500),
    R("turbine", 100, [("~" + B("plasma"), 100)], [], -15000),
    R("four_arc", 200, [("#c:ingots/copper", 3), ("#c:ingots/zinc", 1), ("#c:ingots/nickel", 1)], [(B("cupralite_ingot"), 5)], 40),
    R("four_arc", 160, [(B("acier_brut"), 4), (B("coke_bc"), 1)], [(B("acier_ingot"), 5)], 40),
    R("four_arc", 160, [("#c:ingots/copper", 3), ("#c:ingots/tin", 1)], [("mekanism:ingot_bronze", 4)], 40),
    R("four_arc", 160, [("#c:ingots/gold", 1), ("#c:ingots/silver", 1)], [("immersiveengineering:ingot_electrum", 2)], 40),
    R("four_arc", 160, [("#c:ingots/iron", 2), ("#c:ingots/nickel", 1)], [("modern_industrialization:invar_ingot", 3)], 40),
    R("trefilerie", 60, [(B("cupralite_ingot"), 1), MF], [(B("cupralite_wire"), 3)], 30),
    R("trefilerie", 60, [(B("cupralite_ingot"), 1), MP], [(B("cupralite_plate"), 1)], 30),
    R("bobineuse", 100, [(B("cupralite_wire"), 4), (B("acier_rod"), 1)], [(B("bobine"), 1)], 30),
    R("bobineuse", 160, [(B("bobine"), 2), (B("acier_plate"), 2), (B("acier_gear"), 1)], [(B("moteur"), 1)], 40),
    R("bobineuse", 100, [(B("bobine"), 4), (B("carter_acier"), 1)], [(B("bloc_bobine"), 1)], 40),
    R("cuve_electrolyse", 120, [(W, 1000), ("minecraft:redstone", 2)], [("~" + B("electrolyte"), 1000)], 40),
    R("cuve_electrolyse", 200, [(B("laitier"), 4), ("~" + B("electrolyte"), 250)], [("minecraft:quartz", 2), ("minecraft:iron_nugget", 6), ("minecraft:glowstone_dust", 1, 0.25)], 60),
    R("atelier_electromecanique", 240, [(B("moteur"), 1), (B("bobine"), 2), (B("cupralite_plate"), 4), (B("module_mecanique"), 1), ("~" + B("electrolyte"), 500)], [(B("module_electrique"), 1)], 80),
    R("atelier_electromecanique", 300, [("#c:ingots/copper", 12), ("#c:ingots/zinc", 4), ("#c:ingots/nickel", 4), ("~" + B("electrolyte"), 250)], [(B("cupralite_ingot"), 24)], 80),
    # ---- chapitre 4
    R("craqueur", 200, [("~" + B("huile_legere"), 1000), ("~" + B("vapeur"), 500)], [("~" + B("naphta"), 600)], 120),
    R("reacteur_chimique", 160, [("~" + B("naphta"), 500), ("minecraft:gunpowder", 1)], [("~" + B("resine"), 500)], 120),
    R("autoclave", 200, [("~" + B("resine"), 250), (B("coke_bc"), 1)], [(B("polymere"), 2)], 120),
    R("extrudeuse", 60, [(B("polymere"), 2), MP], [(B("polymere_plate"), 1)], 100),
    R("extrudeuse", 60, [(B("polymere"), 1), MT], [(B("joint"), 2)], 100),
    R("extrudeuse", 80, [(B("polymere"), 1), (B("cupralite_wire"), 2), MF], [(B("cable_isole"), 2)], 100),
    R("colonne_fractionnement", 300, [(B("brai"), 4), ("~" + B("vapeur"), 1000)], [("~" + B("lubrifiant"), 500), (B("fibre_carbone"), 1)], 160),
    R("raffinerie", 400, [("~" + B("goudron"), 4000), ("~" + B("vapeur"), 2000)], [("~" + B("naphta"), 2000), ("~" + B("lubrifiant"), 1000), (B("brai"), 4)], 240),
    R("raffinerie", 300, [(B("polymere_plate"), 4), (B("joint"), 4), (B("cable_isole"), 2), (B("module_electrique"), 1), ("~" + B("lubrifiant"), 500)], [(B("module_chimique"), 1)], 240),
    # ---- chapitre 5
    R("purificateur", 200, [("minecraft:quartz", 4), (B("coke_bc"), 1)], [(B("silicium_pur"), 2), (B("laitier"), 1, 0.5)], 400),
    R("purificateur", 200, [("#c:sands", 4), (B("coke_bc"), 1)], [("minecraft:quartz", 2)], 400),
    R("tireuse_cristal", 1200, [(B("silicium_pur"), 8), ("~" + B("electrolyte"), 500)], [(B("lingot_monocristal"), 1)], 400),
    R("scie_diamant", 200, [(B("lingot_monocristal"), 1), ("~" + B("lubrifiant"), 100)], [(B("galette"), 8)], 300),
    R("graveur", 300, [(B("galette"), 1), ("minecraft:redstone", 2), ("minecraft:gold_nugget", 2), ("~" + B("resine"), 100)], [(B("puce"), 1)], 500),
    R("graveur", 200, [(B("galette"), 1), ("#c:ingots/gold", 1), ("~" + B("resine"), 100)], [("ae2:logic_processor", 2)], 500),
    R("graveur", 200, [(B("galette"), 1), ("ae2:certus_quartz_crystal", 1), ("~" + B("resine"), 100)], [("ae2:calculation_processor", 2)], 500),
    R("graveur", 200, [(B("galette"), 1), ("minecraft:diamond", 1), ("~" + B("resine"), 100)], [("ae2:engineering_processor", 2)], 500),
    R("assembleuse", 240, [(B("puce"), 2), (B("cable_isole"), 2), (B("polymere_plate"), 1)], [(B("processeur"), 1)], 500),
    R("assembleuse", 160, [(B("puce"), 1), ("#c:ingots/osmium", 1), ("minecraft:redstone", 2)], [("mekanism:basic_control_circuit", 2)], 500),
    R("assembleuse", 200, [(B("processeur"), 1), ("mekanism:alloy_infused", 2)], [("mekanism:advanced_control_circuit", 2)], 500),
    R("assembleuse", 200, [(B("processeur"), 1), ("mekanism:alloy_reinforced", 2)], [("mekanism:elite_control_circuit", 2)], 500),
    R("assembleuse", 200, [(B("processeur"), 1), ("mekanism:alloy_atomic", 2)], [("mekanism:ultimate_control_circuit", 2)], 500),
    R("fonderie_puces", 600, [(B("galette"), 8), ("minecraft:redstone", 12), ("minecraft:gold_ingot", 1), ("~" + B("resine"), 500)], [(B("puce"), 10)], 1200),
    R("fonderie_puces", 400, [(B("processeur"), 4), (B("module_electrique"), 1), (B("module_chimique"), 1), (B("fibre_carbone"), 4)], [(B("module_logique"), 1)], 1200),
    # ---- chapitre 6
    R("accelerateur", 400, [("minecraft:ender_pearl", 1), ("minecraft:glowstone_dust", 4)], [(B("matiere_exotique"), 1)], 4000),
    R("accelerateur", 400, [(B("matiere_exotique"), 1), ("minecraft:coal_block", 4)], [("minecraft:diamond", 2)], 4000),
    R("accelerateur", 600, [(B("matiere_exotique"), 2), ("minecraft:gold_block", 1), ("minecraft:netherrack", 16)], [("minecraft:netherite_scrap", 1)], 4000),
    R("accelerateur", 1200, [(B("matiere_exotique"), 4), ("minecraft:wither_skeleton_skull", 1), ("minecraft:soul_sand", 4)], [("minecraft:nether_star", 1)], 6000),
    R("chambre_plasma", 300, [(B("matiere_exotique"), 1), (W, 1000)], [("~" + B("plasma"), 500)], 8000),
    R("forge_stellaire", 600, [("~" + B("plasma"), 1000), ("minecraft:netherite_ingot", 1), (B("processeur"), 1)], [(B("stellarite_ingot"), 2)], 12000),
    R("forge_stellaire", 200, [(B("stellarite_ingot"), 1), ("~" + B("plasma"), 100)], [(B("stellarite_plate"), 1)], 6000),
    R("forge_stellaire", 800, [(B("stellarite_plate"), 4), (B("module_logique"), 1), (B("matiere_exotique"), 4), ("~" + B("plasma"), 2000)], [(B("module_stellaire"), 1)], 12000),
    R("couveuse_stellaire", 12000, [
        ("minecraft:egg", 1), (B("stellarite_ingot"), 64), (B("module_stellaire"), 8), (B("module_logique"), 8),
        (B("module_chimique"), 16), (B("module_electrique"), 16), (B("module_mecanique"), 32),
        ("twilightforest:hydra_trophy", 1), ("twilightforest:ur_ghast_trophy", 1), ("twilightforest:snow_queen_trophy", 1),
        ("cataclysm:cursium_ingot", 1), ("mowziesmobs:ice_crystal", 1), ("~" + B("plasma"), 16000)],
      [(B("oeuf_stellaire"), 1)], 40000),
]

# ---------------------------------------------------------------- recettes d'établi et de four (hors multiblocs)
# shaped : (résultat, quantité, motif, clés) ; shapeless : (résultat, quantité, [ingrédients]) ; smelt : (entrée, sortie)
SHAPED = [
    (B("briques_refractaires"), 2, ["BB", "BB"], {"B": B("brique_refractaire")}),
    (B("matrice_plaque"), 1, ["BBB"], {"B": B("brique_refractaire")}),
    (B("matrice_tige"), 1, ["B", "B", "B"], {"B": B("brique_refractaire")}),
    (B("matrice_engrenage"), 1, [" B ", "B B", " B "], {"B": B("brique_refractaire")}),
    (B("matrice_fil"), 1, ["B  ", " B ", "  B"], {"B": B("brique_refractaire")}),
    (B("carter_fonte"), 4, [" P ", "PCP", " P "], {"P": B("fonte_plate"), "C": B("briques_refractaires")}),
    (B("carter_acier"), 4, [" P ", "PCP", " P "], {"P": B("acier_plate"), "C": B("carter_fonte")}),
    (B("carter_cupralite"), 4, [" P ", "PCP", " P "], {"P": B("cupralite_plate"), "C": B("carter_acier")}),
    (B("carter_polymere"), 4, [" P ", "PCP", " P "], {"P": B("polymere_plate"), "C": B("carter_cupralite")}),
    (B("carter_composite"), 4, [" P ", "PCP", " P "], {"P": B("fibre_carbone"), "C": B("carter_polymere")}),
    (B("carter_stellaire"), 4, [" P ", "PCP", " P "], {"P": B("stellarite_plate"), "C": B("carter_composite")}),
    (f"{MMR}:blueprint", 1, ["PL", "  "], {"P": "minecraft:paper", "L": "minecraft:lapis_lazuli"}),
    # portes vers les autres mods
    ("mekanism:steel_casing", 1, ["SGS", "GMG", "SGS"], {"S": B("acier_ingot"), "G": "minecraft:glass", "M": B("module_electrique")}),
    ("ae2:controller", 1, ["SFS", "FMF", "SFS"], {"S": "ae2:smooth_sky_stone_block", "F": "ae2:fluix_crystal", "M": B("module_electrique")}),
    ("ad_astra:nasa_workbench", 1, ["PLP", "PMP", "PCP"], {"P": B("acier_plate"), "L": "minecraft:lever", "M": B("module_chimique"), "C": "minecraft:crafting_table"}),
    ("industrialforegoing:machine_frame_pity", 1, ["WGW", "GRG", "WGW"], {"W": "#minecraft:logs", "G": B("fonte_gear"), "R": "minecraft:redstone_block"}),
    ("powah:energizing_orb", 1, ["GGG", "GDG", "PPP"], {"G": "minecraft:glass", "D": "minecraft:diamond", "P": B("cupralite_plate")}),
    ("oritech:machine_core_1", 2, ["PGP", "GRG", "PGP"], {"P": B("fonte_plate"), "G": B("fonte_gear"), "R": "minecraft:redstone"}),
]
SHAPELESS = [
    (B("argile_refractaire"), 2, ["minecraft:clay_ball", "minecraft:clay_ball", "#c:sands", "minecraft:gravel"]),
]
SMELT = [
    (B("argile_refractaire"), B("brique_refractaire")),
    (B("fer_concasse"), "minecraft:iron_ingot"),
    (B("cuivre_concasse"), "minecraft:copper_ingot"),
    (B("or_concasse"), "minecraft:gold_ingot"),
]
# passerelles au tailleur de pierre : le produit de la filière devient celui qu'attendent les autres mods
STONECUT = [
    (B("acier_ingot"), "mekanism:ingot_steel"), (B("acier_plate"), "immersiveengineering:plate_steel"),
    (B("polymere_plate"), "industrialforegoing:plastic"), (B("polymere_plate"), "pneumaticcraft:plastic"),
    (B("polymere_plate"), "mekanism:hdpe_sheet"), (B("polymere_plate"), "immersiveengineering:plate_duroplast"),
    (B("silicium_pur"), "ae2:silicon"), (B("coke_bc"), "immersiveengineering:coal_coke"),
    (B("fibre_carbone"), "oritech:carbon_fibre_strands"),
]
# recettes d'origine retirées, car remplacées ci-dessus par une version qui passe par la filière maison
REMOVE_OUTPUT = [
    "mekanism:steel_casing", "ae2:controller", "ad_astra:nasa_workbench", "industrialforegoing:machine_frame_pity",
    "powah:energizing_orb", "oritech:machine_core_1",
]

# [Nathan, 2026-12-07] tout ce qu'une recette consomme doit pouvoir s'automatiser, étoile du Nether
# comprise : la poule à étoile du Nether de Roost reste donc en place. Rien à retirer ici.
REMOVE_IDS = []
HIDE_ITEMS = []

# ---------------------------------------------------------------- poules ajoutées
# (id, nom, objet pondu, palier, poule de base, quantité de matériau pour la créer)
CHICKENS = [
    ("c_bc_fonte", "Poule de fonte", B("fonte_ingot"), 3, "c_iron"),
    ("c_bc_coke", "Poule de coke", B("coke_bc"), 3, "c_coal"),
    ("c_bc_acier", "Poule d'acier cémenté", B("acier_ingot"), 4, "c_iron"),
    ("c_bc_cupralite", "Poule de cupralite", B("cupralite_ingot"), 5, "c_copper"),
    ("c_bc_polymere", "Poule de polymère", B("polymere"), 6, "c_slime"),
    ("c_bc_silicium", "Poule de silicium", B("silicium_pur"), 7, "c_quartz"),
    ("c_bc_exotique", "Poule exotique", B("matiere_exotique"), 8, "c_enderpearl"),
    ("c_bc_stellarite", "Poule de stellarite", B("stellarite_ingot"), 9, "c_netherstar"),
    # matériaux des dimensions : la poule se fabrique une fois la dimension visitée
    ("c_bc_ironwood", "Poule de bois-de-fer", "twilightforest:raw_ironwood", 3, "c_iron"),
    ("c_bc_steeleaf", "Poule feuille-d'acier", "twilightforest:steeleaf_ingot", 4, "c_iron"),
    ("c_bc_knightmetal", "Poule de métal chevalier", "twilightforest:knightmetal_ingot", 6, "c_iron"),
    ("c_bc_carminite", "Poule de carminite", "twilightforest:carminite", 6, "c_redstone"),
    ("c_bc_ambrosium", "Poule d'ambrosium", "aether:ambrosium_shard", 3, "c_glowstone"),
    ("c_bc_zanite", "Poule de zanite", "aether:zanite_gemstone", 4, "c_lapis"),
    ("c_bc_gravitite", "Poule de gravitite", "aether:enchanted_gravitite", 6, "c_obsidian"),
    ("c_bc_skyjade", "Poule de jade céleste", "deep_aether:skyjade", 5, "c_emerald"),
    ("c_bc_cloggrum", "Poule de cloggrum", "undergarden:raw_cloggrum", 4, "c_copper"),
    ("c_bc_froststeel", "Poule d'acier givré", "undergarden:raw_froststeel", 5, "c_iron"),
    ("c_bc_utherium", "Poule d'uthérium", "undergarden:utherium_crystal", 6, "c_redstone"),
    ("c_bc_regalium", "Poule de régalium", "undergarden:regalium_crystal", 6, "c_gold"),
    ("c_bc_resonarium", "Poule de résonarium", "deeperdarker:resonarium", 7, "c_diamond"),
    ("c_bc_source", "Poule de source", "ars_nouveau:source_gem", 4, "c_lapis"),
    ("c_bc_arcane", "Poule arcanique", "irons_spellbooks:arcane_essence", 4, "c_lapis"),
    ("c_bc_fluorite", "Poule de fluorine", "mekanism:fluorite_gem", 4, "c_lapis"),
    ("c_bc_fluix", "Poule de fluix", "ae2:fluix_crystal", 5, "c_quartz"),
    ("c_bc_skystone", "Poule de pierre céleste", "ae2:sky_stone_block", 4, "c_obsidian"),
    ("c_bc_calcite", "Poule de calcite", "minecraft:calcite", 2, "c_quartz"),
]

# ---------------------------------------------------------------- portes d'exploration (pour les quêtes)
# chapitre -> (dimension ou lieu, boss, entité à tuer, objet, texte)
GATES = {
    1: ("twilightforest:twilight_forest", "le Naga", "twilightforest:naga", "twilightforest:naga_scale",
        "Jette un diamant dans une mare entourée de fleurs pour ouvrir le portail de la Forêt du Crépuscule. "
        "Le Naga vit dans une cour de pierre ; ses écailles tiennent la chaleur du haut fourneau."),
    2: ("twilightforest:twilight_forest", "la Liche", "twilightforest:lich", "twilightforest:lich_trophy",
        "La Liche règne au sommet de sa tour, dans la Forêt du Crépuscule. Renvoie-lui ses projectiles. "
        "Son trophée scelle le contrôleur de l'aciérie."),
    3: ("undergarden:undergarden", "le Gardien oublié", "undergarden:forgotten_guardian", "undergarden:forgotten_ingot",
        "Le Jardin souterrain s'ouvre par un cadre de briques de pierre allumé avec un catalyseur. "
        "Le Gardien oublié garde le métal oublié dont l'atelier a besoin. Il lâche des pépites : neuf font un lingot, il faut parfois un second gardien."),
    4: ("minecraft:the_nether", "Ignis", "cataclysm:ignis", "cataclysm:ignitium_ingot",
        "Ignis attend dans la Forteresse ardente du Nether. Emporte de la résistance au feu. "
        "Son ignitium supporte la chaleur de la raffinerie."),
    5: ("deeperdarker:otherside", "le Warden", "minecraft:warden", "deeperdarker:heart_of_the_deep",
        "Bats un Warden pour obtenir son cœur. Ce cœur sert au contrôleur de la fonderie : ouvrir le portail de l'Autre-côté, dans une cité antique, en consomme un autre. "
        "Le Cœur des profondeurs rythme les horloges de la fonderie de puces."),
    6: ("minecraft:the_end", "le Harbinger et le Dragon", "cataclysm:the_harbinger", "cataclysm:witherite_ingot",
        "Le Harbinger dort dans une usine antique sous terre et lâche un bloc de withérite, à défaire en lingots ; l'œuf du Dragon repose dans l'End (il n'y en a qu'un, garde-le pour le contrôleur de la couveuse). "
        "Il faut les deux pour allumer les astres."),
}

# ---------------------------------------------------------------- équipement
# Cinq gammes, une par matériau de la filière. plate/rod : ingrédients ; level : palier de minage
# (étiquette minecraft:incorrect_for_<level>_tool) ; armor : casque, plastron, jambières, bottes ;
# dur : multiplicateur de durabilité d'armure (fer 15, diamant 33, netherite 37).
GEAR = [
    dict(id="fonte", fr="en fonte", en="Cast Iron", ch=1, color=0x6B7078, plate=B("fonte_plate"), rod=B("fonte_rod"),
         uses=400, speed=6.5, dmg=2.5, ench=9, level="iron", armor=(2, 6, 5, 2), tough=0.5, kb=0.05, dur=18, sound="iron"),
    dict(id="acier", fr="en acier cémenté", en="Carburized Steel", ch=2, color=0xA9B6C6, plate=B("acier_plate"), rod=B("acier_rod"),
         uses=1100, speed=7.5, dmg=3.5, ench=12, level="diamond", armor=(3, 8, 6, 3), tough=1.5, kb=0.0, dur=28, sound="iron"),
    dict(id="cupralite", fr="en cupralite", en="Cupralite", ch=3, color=0xE89A4C, plate=B("cupralite_plate"), rod=B("acier_rod"),
         uses=1600, speed=10.0, dmg=4.0, ench=22, level="diamond", armor=(3, 8, 6, 3), tough=2.5, kb=0.0, dur=34, sound="gold",
         bonus=[("minecraft:haste", 0)], bonus_fr="Célérité", bonus_en="Haste"),
    dict(id="composite", fr="composite", en="Composite", ch=4, color=0x4A4660, plate=B("fibre_carbone"), rod=B("acier_rod"),
         uses=2600, speed=11.0, dmg=5.0, ench=15, level="netherite", armor=(4, 9, 7, 4), tough=3.5, kb=0.1, dur=42, sound="netherite",
         bonus=[("minecraft:speed", 0), ("minecraft:fire_resistance", 0)], bonus_fr="Vitesse et Résistance au feu", bonus_en="Speed and Fire Resistance"),
    dict(id="stellarite", fr="en stellarite", en="Stellarite", ch=6, color=0xFFE98A, plate=B("stellarite_plate"), rod=B("acier_rod"),
         uses=9000, speed=16.0, dmg=9.0, ench=30, level="netherite", armor=(5, 10, 8, 5), tough=5.0, kb=0.2, dur=90, sound="netherite",
         core=B("module_stellaire"), bonus=[("minecraft:fire_resistance", 0), ("minecraft:night_vision", 0)],
         bonus_fr="Résistance au feu et Vision nocturne", bonus_en="Fire Resistance and Night Vision"),
]
# (suffixe, type KubeJS, nom français, nom anglais, motif d'établi : P plaque, R tige, M cœur éventuel du plastron)
GEAR_PIECES = [
    ("sword", "sword", "Épée", "Sword", [" P ", " P ", " R "]),
    ("pickaxe", "pickaxe", "Pioche", "Pickaxe", ["PPP", " R ", " R "]),
    ("axe", "axe", "Hache", "Axe", ["PP ", "PR ", " R "]),
    ("shovel", "shovel", "Pelle", "Shovel", [" P ", " R ", " R "]),
    ("hoe", "hoe", "Houe", "Hoe", ["PP ", " R ", " R "]),
    ("helmet", "helmet", "Casque", "Helmet", ["PPP", "P P"]),
    ("chestplate", "chestplate", "Plastron", "Chestplate", ["P P", "PMP", "PPP"]),
    ("leggings", "leggings", "Jambières", "Leggings", ["PPP", "P P", "P P"]),
    ("boots", "boots", "Bottes", "Boots", ["P P", "P P"]),
]


# ================================================================ ères (retour de Nathan, 2026-12-07)
# Chaque ère a : deux pièces venues des autres mods (une technique, un sceau de magie) que son module
# exige, un boss maison invoqué par un appeau, et un objet d'ère (l'objectif) forgé avec son trophée.
MODULE_ERA = {"module_mecanique": 2, "module_electrique": 3, "module_chimique": 4, "module_logique": 5, "module_stellaire": 6}

# ère -> {tech|arcane: (id, français, anglais, couleur, [(objet d'un autre mod, quantité), ...] au choix)}
PIECES = {
    2: dict(tech=("mecanisme_atelier", "Mécanisme d'atelier", "Workshop Mechanism", 0xB08D57,
                  [("create:precision_mechanism", 1), ("immersiveengineering:component_steel", 2), ("actuallyadditions:advanced_coil", 2)]),
            arcane=("sceau_apprenti", "Sceau d'apprenti", "Apprentice Seal", 0x9B6FD0,
                    [("ars_nouveau:source_gem", 4), ("naturesaura:infused_iron", 2), ("occultism:otherstone", 8), ("malum:hallowed_gold_ingot", 2)])),
    3: dict(tech=("regulateur_tension", "Régulateur de tension", "Voltage Regulator", 0xD9772E,
                  [("mekanism:alloy_infused", 4), ("immersiveengineering:coil_mv", 2), ("enderio:conductive_alloy_ingot", 4), ("create:electron_tube", 4)]),
            arcane=("sceau_adepte", "Sceau d'adepte", "Adept Seal", 0x5C7FE0,
                    [("irons_spellbooks:arcane_ingot", 2), ("forbidden_arcanus:arcane_crystal", 4), ("evilcraft:dark_gem", 4), ("malum:soul_stained_steel_ingot", 2)])),
    4: dict(tech=("carte_commande", "Carte de commande", "Control Board", 0x2E9C8F,
                  [("pneumaticcraft:printed_circuit_board", 1), ("modern_industrialization:electronic_circuit", 2), ("powah:crystal_niotic", 2), ("oritech:adamant_ingot", 2)]),
            arcane=("sceau_maitre", "Sceau de maître", "Master Seal", 0x3FB7B0,
                    [("occultism:iesnium_ingot", 2), ("naturesaura:tainted_gold", 2), ("ars_nouveau:manipulation_essence", 2), ("evilcraft:dark_power_gem", 2)])),
    5: dict(tech=("unite_calcul", "Unité de calcul", "Computing Unit", 0x7A4EB0,
                  [("mekanism:elite_control_circuit", 2), ("ae2:engineering_processor", 4), ("enderio:vibrant_crystal", 2), ("modern_industrialization:digital_circuit", 2)]),
            arcane=("sceau_archimage", "Sceau d'archimage", "Archmage Seal", 0xC04FA8,
                    [("forbidden_arcanus:deorum_ingot", 2), ("naturesaura:sky_ingot", 2), ("malum:malignant_pewter_ingot", 2), ("ars_nouveau:conjuration_essence", 2)])),
    6: dict(tech=("coeur_reacteur", "Cœur de réacteur", "Reactor Core", 0xF2C94C,
                  [("ad_astra:calorite_ingot", 4), ("powah:crystal_nitro", 2), ("oritech:super_ai_chip", 1), ("mekanism:pellet_polonium", 4), ("ae2:singularity", 1)]),
            arcane=("sceau_celeste", "Sceau céleste", "Celestial Seal", 0xFFF2B0,
                    [("forbidden_arcanus:dark_nether_star", 1), ("naturesaura:depth_ingot", 2), ("justdirethings:eclipsealloy_ingot", 2), ("evilcraft:garmonbozia", 1)])),
}

# ère -> boss maison : une créature existante renforcée, invoquée par un appeau, qui lâche un trophée
BOSSES = {
    1: dict(ent="mutantmonsters:mutant_zombie", fr="Le Fondeur", en="The Smelter", hp=300, scale=1.3, dmg=0.25, drops=4,
            bait="minecraft:rotten_flesh", plate="fonte_plate", color=0x8A4B2A, trophy=("Cœur de fonte", "Cast Iron Heart"),
            tip=("Il frappe le sol et relève les morts. Garde tes distances quand il lève les bras, et bats-toi en plein jour, à découvert.",
                 "It slams the ground and raises the dead. Back off when it lifts its arms, and fight in daylight, in the open.")),
    2: dict(ent="mutantmonsters:mutant_skeleton", fr="Le Contremaître", en="The Foreman", hp=400, scale=1.3, dmg=0.4, drops=4,
            bait="minecraft:bone", plate="acier_plate", color=0xD8D2C0, trophy=("Sifflet du contremaître", "Foreman's Whistle"),
            tip=("Il tire des salves de flèches et bondit. Un bouclier et des piliers pour te couvrir font la différence.",
                 "It fires arrow volleys and leaps. A shield and some pillars to hide behind make the difference.")),
    3: dict(ent="mowziesmobs:ferrous_wroughtnaut", fr="Le Disjoncteur", en="The Breaker", hp=160, scale=1.25, dmg=0.5, drops=4,
            bait="minecraft:lightning_rod", plate="cupralite_plate", color=0xE08A3C, trophy=("Fusible géant", "Giant Fuse"),
            tip=("Son armure arrête tout de face. Esquive son coup de hache, puis frappe-le &6dans le dos&r pendant qu'il est planté.",
                 "Its armor stops everything from the front. Dodge the axe swing, then hit it &6in the back&r while it is stuck.")),
    4: dict(ent="cataclysm:netherite_monstrosity", fr="Le Raffineur", en="The Refiner", hp=600, scale=1.15, dmg=0.3, drops=4,
            bait="minecraft:magma_cream", plate="polymere_plate", color=0x3FA7A0, trophy=("Valve du raffineur", "Refiner's Valve"),
            tip=("Il crache de la lave et écrase tout. Résistance au feu obligatoire ; invoque-le loin de ta base.",
                 "It spits lava and crushes everything. Fire resistance is mandatory; summon it far from your base.")),
    5: dict(ent="cataclysm:the_prowler", fr="L'Horloger", en="The Clockmaker", hp=500, scale=1.3, dmg=0.5, drops=4,
            bait="minecraft:clock", plate="puce", color=0x8E97B8, trophy=("Optique de l'horloger", "Clockmaker's Optic"),
            tip=("Une machine de guerre : missiles et lasers. Reste mobile et ne te bats pas dans un couloir.",
                 "A war machine: missiles and lasers. Keep moving and do not fight in a corridor.")),
    6: dict(ent="cataclysm:ender_guardian", fr="L'Astre mort", en="The Dead Star", hp=900, scale=1.3, dmg=0.6, drops=6,
            bait="minecraft:ender_eye", plate="stellarite_plate", color=0x7B3FD0, trophy=("Éclat d'astre mort", "Dead Star Shard"),
            tip=("Le dernier gardien. Il téléporte, cogne et ouvre des failles : l'armure de stellarite et le vol ne sont pas de trop.",
                 "The last guardian. It teleports, punches and opens rifts: stellarite armor and flight are not too much.")),
}

# ère -> objet d'ère : l'objectif du chapitre. tex : texture du jeu reteinte ; reg : suite de la déclaration KubeJS
OBJECTIVES = {
    1: dict(id="masse_fondeur", fr="Masse du fondeur", en="Smelter's Sledge", machine="haut_fourneau", energy=0, time=400,
            ins=[("fonte_ingot", 16), ("fonte_rod", 4), ("trophee_1", 1)], tex="mace", color=0x5B5F66, kind="pickaxe",
            reg=".tier('bassecour_fonte').maxDamage(1800)",
            effect=("Une pioche qui mine en &63×3&r. Accroupis-toi pour ne casser qu'un seul bloc.",
                    "A pickaxe that mines in &63×3&r. Sneak to break a single block.")),
    2: dict(id="exosquelette", fr="Exosquelette à vapeur", en="Steam Exoskeleton", machine="acierie", energy=0, time=600,
            ins=[("module_mecanique", 2), ("acier_plate", 16), ("acier_gear", 8), ("trophee_2", 1), ("~vapeur", 4000)],
            tex="iron_horse_armor", color=0x9AA6B4, reg=".maxStackSize(1)",
            effect=("Dans l'inventaire : tu montes les blocs sans sauter, tu cours 15 % plus vite, tu frappes plus fort (+3) et tu recules moins.",
                    "In your inventory: you step up blocks without jumping, run 15% faster, hit harder (+3) and get knocked back less.")),
    3: dict(id="aimant_induction", fr="Aimant à induction", en="Induction Magnet", machine="atelier_electromecanique", energy=80, time=600,
            ins=[("module_electrique", 1), ("bobine", 8), ("cupralite_plate", 8), ("trophee_3", 1)],
            tex="recovery_compass_16", color=0xE08A3C, reg=".maxStackSize(1)",
            effect=("Dans l'inventaire : attire les objets au sol à 8 blocs. Accroupis-toi pour le couper.",
                    "In your inventory: pulls dropped items from 8 blocks away. Sneak to switch it off.")),
    4: dict(id="reacteur_dorsal", fr="Réacteur dorsal", en="Jetpack", machine="raffinerie", energy=240, time=800,
            ins=[("module_chimique", 2), ("fibre_carbone", 8), ("joint", 8), ("trophee_4", 1), ("~naphta", 4000)],
            tex="elytra", color=0x3FA7A0, reg=".maxStackSize(1).maxDamage(3600)",
            effect=("Dans l'inventaire : tu voles comme en créatif. Un plein dure &6une heure de vol&r ; refais-le dans l'établi avec un seau de naphta.",
                    "In your inventory: you fly as in creative mode. A full tank lasts &6one hour of flight&r; refill it in the crafting grid with a naphtha bucket.")),
    5: dict(id="gant_telemanipulateur", fr="Gant télémanipulateur", en="Telemanipulator Glove", machine="fonderie_puces", energy=1200, time=800,
            ins=[("module_logique", 1), ("processeur", 8), ("moteur", 4), ("trophee_5", 1)],
            tex="rabbit_foot", color=0x7A4EB0, reg=".maxStackSize(1)",
            effect=("Dans l'inventaire : portée de +4 blocs pour poser et casser, +2 pour frapper, et tu mines 30 % plus vite.",
                    "In your inventory: +4 blocks of reach to place and break, +2 to hit, and you mine 30% faster.")),
}
# ère 6 : objets créatifs, forgés avec un éclat d'astre mort. (objet de base, objet créatif)
CREATIVE = [
    ("powah:energy_cell_nitro", "powah:energy_cell_creative"),
    ("ae2:dense_energy_cell", "ae2:creative_energy_cell"),
    ("enderio:vibrant_capacitor_bank", "enderio:creative_power"),
    ("mekanism:ultimate_fluid_tank", "mekanism:creative_fluid_tank"),
]

# machines des autres mods qui demandent une pièce de la filière : (ère, produit, ingrédient remplacé, pièce maison)
LINKS = [
    (1, "create:mechanical_press", "#c:storage_blocks/iron", "fonte_gear"),
    (1, "actuallyadditions:atomic_reconstructor", "#c:ingots/iron", "fonte_plate"),
    (1, "theurgy:calcination_oven", "#c:ingots/iron", "fonte_plate"),
    (1, "irons_spellbooks:arcane_anvil", "minecraft:polished_deepslate", "fonte_plate"),
    (1, "rftoolsbase:machine_frame", "#c:ingots/iron", "fonte_plate"),
    (1, "integrateddynamics:squeezer", "#c:ingots/iron", "fonte_rod"),
    (1, "evilcraft:blood_infuser", "#c:cobblestones", "briques_refractaires"),
    (2, "mekanism:metallurgic_infuser", "#c:ingots/iron", "acier_plate"),
    (2, "enderio:void_chassis", "#c:ingots/iron", "acier_plate"),
    (2, "create:mechanical_crafter", "minecraft:crafting_table", "acier_gear"),
    (2, "immersiveengineering:heavy_engineering", "#c:ingots/electrum", "acier_gear"),
    (2, "ars_nouveau:arcane_core", "#c:ingots/gold", "acier_plate"),
    (2, "powah:dielectric_casing", "minecraft:iron_ingot", "acier_plate"),
    (3, "immersiveengineering:generator", "#c:sheetmetals/steel", "cupralite_plate"),
    (3, "oritech:machine_core_3", "#c:dusts/redstone", "cupralite_wire"),
    (3, "ae2:molecular_assembler", "#c:ingots/iron", "cupralite_plate"),
    (3, "actuallyadditions:empowerer", "actuallyadditions:double_battery", "bobine"),
    (3, "apotheosis:salvaging_table", "#c:ingots/copper", "cupralite_ingot"),
    (3, "modern_industrialization:basic_machine_hull", "modern_industrialization:redstone_battery", "bobine"),
    (4, "oritech:machine_core_4", "#oritech:plating", "polymere_plate"),
    (4, "mekanism:teleporter_frame", "#c:ingots/refined_obsidian", "fibre_carbone"),
    (4, "modern_industrialization:advanced_machine_hull", "modern_industrialization:silicon_battery", "module_chimique"),
    (5, "ae2:quantum_ring", "#c:ingots/iron", "processeur"),
    (5, "oritech:machine_core_5", "oritech:adamant_ingot", "processeur"),
    (5, "modern_industrialization:turbo_machine_hull", "modern_industrialization:sodium_battery", "module_logique"),
    (6, "oritech:machine_core_7", "oritech:prometheum_ingot", "stellarite_ingot"),
    (6, "modern_industrialization:quantum_machine_hull", "modern_industrialization:plutonium_battery", "module_stellaire"),
]

EN_EXTRA = {}
SPECIAL = {}      # id -> objectif (objets à texture reteinte et déclaration particulière)
SEEDS = set()     # objets maison obtenus hors recette (trophées de boss)
for _c, _p in PIECES.items():
    for _kind in ("tech", "arcane"):
        _id, _fr, _en, _col, _opts = _p[_kind]
        ITEMS.append((_id, _fr, "module" if _kind == "tech" else "ring", _col))
        EN_EXTRA[_id] = _en
        for _o, _n in _opts:
            SHAPELESS.append((B(_id), 1, [_o] * _n + [B(PLATE[_c])]))
for _r in RECIPES:
    _c = MODULE_ERA.get(_r["outs"][0][0].split(":")[-1]) if len(_r["outs"]) == 1 else None
    if _c:
        _r["ins"] += [(B(PIECES[_c]["tech"][0]), 1), (B(PIECES[_c]["arcane"][0]), 1)]
for _c, _b in BOSSES.items():
    ITEMS.append((f"appeau_{_c}", f"Appeau : {_b['fr']}", "disc", _b["color"]))
    EN_EXTRA[f"appeau_{_c}"] = f"Lure: {_b['en']}"
    ITEMS.append((f"trophee_{_c}", _b["trophy"][0], "gem", _b["color"]))
    EN_EXTRA[f"trophee_{_c}"] = _b["trophy"][1]
    SEEDS.add(B(f"trophee_{_c}"))
    SHAPED.append((B(f"appeau_{_c}"), 1, [" P ", "PXP", " P "], {"P": B(_b["plate"]), "X": _b["bait"]}))
for _c, _o in OBJECTIVES.items():
    SPECIAL[_o["id"]] = _o
    EN_EXTRA[_o["id"]] = _o["en"]
    RECIPES.append(R(_o["machine"], _o["time"], [(("~" + B(i[1:])) if i.startswith("~") else B(i), n) for i, n in _o["ins"]],
                     [(B(_o["id"]), 1)], _o["energy"]))
for _base, _cre in CREATIVE:
    RECIPES.append(R("forge_stellaire", 1200, [(_base, 1), (B("module_stellaire"), 4), (B("stellarite_plate"), 16), (B("trophee_6"), 1)],
                     [(_cre, 1)], 12000))
# plein du réacteur dorsal : le seau vide est rendu par l'établi
SHAPELESS.append((B("reacteur_dorsal"), 1, [B("reacteur_dorsal"), B("naphta_bucket")]))


# Base chickens that Roost only spawns in the wild (one or two vanilla biomes each):
# an egg plus the resource also makes them, so none depends on finding the right biome.
WILD = {"c_apple": "minecraft:apple", "c_basalt": "minecraft:basalt", "c_beetroot": "minecraft:beetroot",
        "c_birchwood": "minecraft:birch_log", "c_bone": "minecraft:bone", "c_carrot": "minecraft:carrot",
        "c_chorusfruit": "minecraft:chorus_fruit", "c_darkoak": "minecraft:dark_oak_log", "c_endstone": "minecraft:end_stone",
        "c_flint": "minecraft:flint", "c_glowberries": "minecraft:glow_berries", "c_junglewood": "minecraft:jungle_log",
        "c_melon": "minecraft:melon_slice", "c_quartz": "minecraft:quartz", "c_netherrack": "minecraft:netherrack",
        "c_oakwood": "minecraft:oak_log", "c_rotten": "minecraft:rotten_flesh", "c_sand": "minecraft:sand",
        "c_snow": "minecraft:snowball", "c_soulsand": "minecraft:soul_sand", "c_soulsoil": "minecraft:soul_soil",
        "c_spidereye": "minecraft:spider_eye", "c_sprucewood": "minecraft:spruce_log", "c_stone": "minecraft:stone",
        "c_string": "minecraft:string", "c_sugar": "minecraft:sugar", "c_sweetberries": "minecraft:sweet_berries",
        "c_tuff": "minecraft:tuff"}
