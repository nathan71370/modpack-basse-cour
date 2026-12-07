"""Onglet Bâtir et décorer : outils de construction, blocs décoratifs, mobilier."""

CHAPTER = dict(
    id="construction",
    group="vie",
    title=("Bâtir et décorer", "Build and Decorate"),
    subtitle=("Des outils pour bâtir vite, des blocs pour bâtir beau", "Tools to build fast, blocks to build pretty"),
    icon="rechiseled:chisel",
    quests=[
        # ------------------------------------------------------------------ racine
        dict(key="ciseau", x=0, y=0, shape="hexagon", size=1.5,
             title=("Un coup de ciseau", "A Touch of the Chisel"),
             desc=[("Un lingot de fer sur un bâton. Clic droit avec le &6ciseau&r : il ouvre une liste de variantes "
                    "du bloc que tu tiens (briques, dalles, motifs) et les échange une contre une, sans perte.",
                    "An iron ingot on a stick. Right-click with the &6chisel&r: it opens a list of variants for the "
                    "block you hold (bricks, tiles, patterns) and swaps them one for one, at no cost."),
                   ("Beaucoup de variantes ont une version « connectée » dont la texture se raccorde à ses voisines.",
                    "Many variants have a \"connecting\" version whose texture joins up with its neighbors."),
                   ("Cet onglet est libre : fais les branches qui t'intéressent pour ta base.",
                    "This tab is free-form: do the branches that interest you for your base.")],
             tasks=[("item", "rechiseled:chisel")],
             rewards=[("xp", 50), ("item", "minecraft:stone_bricks", 32)]),
        dict(key="verre", x=0, y=2,
             title=("Verre sans bordure", "Borderless Glass"),
             desc=[("Passe du verre au ciseau : Connected Glass donne du verre clair, sans bordure ou rayé, dont les "
                    "vitres se raccordent pour former une seule grande baie.",
                    "Put glass through the chisel: Connected Glass gives clear, borderless or scratched glass whose "
                    "panes join into one big window."),
                   ("Il existe en toutes couleurs et en vitres.",
                    "It comes in every color and as panes.")],
             tasks=[("item", "connectedglass:clear_glass", 16)],
             deps=["ciseau"]),

        # ------------------------------------------------------------------ Framed Blocks, Copycats, Create Deco
        dict(key="cadre", x=2, y=0,
             title=("Blocs à habiller", "Framed Blocks"),
             desc=[("Le cube encadré (planches et bâtons) prend l'apparence de n'importe quel bloc : clic droit "
                    "dessus avec le bloc voulu.",
                    "The framed cube (planks and sticks) takes the look of any block: right-click it with the block "
                    "you want."),
                   ("Pentes, coins, demi-dalles, piliers... plus de 200 formes, toutes habillables. Le bloc "
                    "d'habillage est rendu quand tu casses le cadre.",
                    "Slopes, corners, half slabs, pillars... over 200 shapes, all dressable. The camo block is given "
                    "back when you break the frame.")],
             tasks=[("item", "framedblocks:framed_cube", 8)],
             deps=["ciseau"]),
        dict(key="outils_cadre", x=4, y=0,
             title=("Marteau et clé", "Hammer and Wrench"),
             desc=[("Le marteau encadré retire l'habillage d'un bloc, la clé encadrée le fait pivoter ou change sa "
                    "forme.",
                    "The framed hammer removes a block's camo, the framed wrench rotates it or changes its shape."),
                   ("Indispensables pour corriger une pente posée dans le mauvais sens.",
                    "Essential to fix a slope placed the wrong way round.")],
             tasks=[("item", "framedblocks:framed_hammer"), ("item", "framedblocks:framed_wrench")],
             deps=["cadre"]),
        dict(key="scie", x=6, y=0, shape="rsquare",
             title=("La scie à cadres", "The Framing Saw"),
             desc=[("Trois cubes encadrés et un lingot de fer. Elle fabrique toutes les formes encadrées à partir "
                    "de cubes ou de bois, sans chercher chaque recette.",
                    "Three framed cubes and an iron ingot. It makes every framed shape from cubes or wood, without "
                    "hunting for each recipe."),
                   ("Choisis la forme dans la liste, comme au tailleur de pierre.",
                    "Pick the shape from the list, like at a stonecutter.")],
             tasks=[("item", "framedblocks:framing_saw")],
             deps=["outils_cadre"]),
        dict(key="plan", x=8, y=0, optional=True,
             title=("Plan d'architecte", "Framed Blueprint"),
             desc=[("Accroupi, clic droit sur un bloc encadré déjà habillé : le plan le mémorise. Ensuite, il pose "
                    "des copies identiques, habillage compris.",
                    "Sneak-right-click an already dressed framed block: the blueprint remembers it. Then it places "
                    "identical copies, camo included."),
                   ("Il consomme les matériaux de ton inventaire.",
                    "It uses up materials from your inventory.")],
             tasks=[("item", "framedblocks:framed_blueprint")],
             deps=["scie"]),
        dict(key="copycat", x=10, y=0,
             title=("Blocs imitateurs", "Copycat Blocks"),
             desc=[("Copycats+ étend les blocs imitateurs de Create : pentes, escaliers, couches, portes. Ils se "
                    "taillent au tailleur de pierre dans un lingot de zinc.",
                    "Copycats+ extends Create's copycat blocks: slopes, stairs, layers, doors. They are cut from a "
                    "zinc ingot at the stonecutter."),
                   ("Comme les cadres, clic droit avec un bloc pour l'habiller. Ils se marient bien avec les "
                    "machines Create.",
                    "Like frames, right-click with a block to dress them. They blend well with Create machines.")],
             tasks=[("item", "copycats:copycat_block", 4), ("item", "copycats:copycat_slope", 4)],
             deps=["scie"]),
        dict(key="passerelle", x=12, y=0,
             title=("Passerelles d'usine", "Factory Catwalks"),
             desc=[("Create Deco ajoute passerelles, rambardes, coques, grilles et portes en métal. La passerelle "
                    "en andésite se taille dans un alliage d'andésite.",
                    "Create Deco adds catwalks, railings, hulls, bars and metal doors. The andesite catwalk is cut "
                    "from andesite alloy."),
                   ("Idéal pour circuler au-dessus de tes machines sans tout casser.",
                    "Ideal to walk above your machines without breaking anything.")],
             tasks=[("item", "createdeco:andesite_catwalk", 8)],
             deps=["copycat"]),
        dict(key="conteneur", x=14, y=0,
             title=("Conteneur maritime", "Shipping Container"),
             desc=[("Un coffre-fort géant façon port de commerce : il se fabrique avec un tonneau, des plaques de "
                    "fer et un colorant, ou en teignant un coffre-fort de Create.",
                    "A giant harbor-style vault: made with a barrel, iron sheets and a dye, or by dyeing a Create "
                    "item vault."),
                   ("Comme le coffre-fort de Create, plusieurs blocs collés forment un seul grand stockage.",
                    "Like Create's item vault, several blocks placed together form a single large storage.")],
             tasks=[("item", "createdeco:white_shipping_container")],
             deps=["passerelle"]),
        dict(key="decals", x=14, y=2, optional=True,
             title=("Panneaux de signalisation", "Decals"),
             desc=[("Danger, sortie, électricité : les décalcomanies se taillent dans une plaque de fer et se collent "
                    "sur les murs.",
                    "Danger, exit, electrical: decals are cut from an iron sheet and stuck on walls."),
                   ("Pratique pour signaler aux copains où ne pas mettre les pieds.",
                    "Handy to show your friends where not to step.")],
             tasks=[("item", "createdeco:decal_warning")],
             deps=["conteneur"]),

        # ------------------------------------------------------------------ Chipped
        dict(key="menuisier", x=2, y=2,
             title=("Table de menuisier", "Carpenter's Table"),
             desc=[("Chipped propose des milliers de variantes de blocs, chacune dans son atelier. Celui-ci traite "
                    "le bois : planches, bûches, tonneaux, caisses.",
                    "Chipped offers thousands of block variants, each in its own workshop. This one handles wood: "
                    "planks, logs, barrels, crates."),
                   ("Pose un bloc, choisis la variante, récupère autant d'exemplaires que tu en as mis.",
                    "Insert a block, pick the variant, get back as many as you put in.")],
             tasks=[("item", "chipped:carpenters_table")],
             deps=["ciseau"]),
        dict(key="macon", x=4, y=2,
             title=("Table de maçon", "Mason Table"),
             desc=[("Pour la pierre : andésite, diorite, ardoise des abîmes, pierre taillée, et toutes leurs "
                    "variantes.",
                    "For stone: andesite, diorite, deepslate, cobblestone, and all their variants."),
                   ("Un mur en pierre varié se fait en quelques clics au lieu d'une après-midi de recherche.",
                    "A varied stone wall takes a few clicks instead of an afternoon of searching.")],
             tasks=[("item", "chipped:mason_table")],
             deps=["menuisier"]),
        dict(key="verrier", x=6, y=2,
             title=("Atelier du verrier", "Glassblower"),
             desc=[("Un établi, des briques, du verre et un haut fourneau : il décline le verre et les vitres en "
                    "vitraux et motifs.",
                    "A crafting table, bricks, glass and a blast furnace: it turns glass and panes into stained and "
                    "patterned variants."),
                   ("Combine avec le verre connecté pour de belles verrières.",
                    "Combine it with connected glass for nice glass roofs.")],
             tasks=[("item", "chipped:glassblower")],
             deps=["macon"]),
        dict(key="botaniste", x=8, y=2, optional=True,
             title=("Établi du botaniste", "Botanist's Workbench"),
             desc=[("Feuilles, terre, argile, glace, neige : il décline les blocs naturels.",
                    "Leaves, dirt, clay, ice, snow: it varies natural blocks."),
                   ("Les autres ateliers de Chipped (alchimie, bricoleur, métier à tisser) suivent le même principe.",
                    "Chipped's other workshops (alchemy, tinkering, loom) follow the same idea.")],
             tasks=[("item", "chipped:botanist_workbench")],
             deps=["verrier"]),

        # ------------------------------------------------------------------ outils de construction
        dict(key="truelle", x=2, y=-2,
             title=("La truelle", "The Trowel"),
             desc=[("Quark : clic droit avec la truelle pose un bloc pris au hasard dans ta barre d'action.",
                    "Quark: right-clicking with the trowel places a random block from your hotbar."),
                   ("Mets trois sortes de pierre dans la barre et ton mur a l'air naturellement usé.",
                    "Put three kinds of stone in the hotbar and your wall looks naturally weathered.")],
             tasks=[("item", "quark:trowel")],
             deps=["ciseau"]),
        dict(key="dalles", x=0, y=-2, optional=True,
             title=("Dalles verticales", "Vertical Slabs"),
             desc=[("Quark ajoute des dalles verticales pour presque chaque matériau : de quoi faire des murs fins "
                    "et des encadrements.",
                    "Quark adds vertical slabs for almost every material: thin walls and trims made easy."),
                   ("Elles se fabriquent à partir de trois dalles normales et se retransforment au besoin.",
                    "They are made from three regular slabs and can be turned back if needed.")],
             tasks=[("item", "quark:stone_vertical_slab", 6)],
             deps=["ciseau"]),
        dict(key="aleatoire", x=4, y=-2,
             title=("Outil aléatoire", "Randomizer Tool"),
             desc=[("Effortless Building : l'outil aléatoire pose au hasard un des blocs que tu lui as confiés, selon "
                    "les proportions que tu choisis.",
                    "Effortless Building: the randomizer tool places one of the blocks you gave it at random, in the "
                    "proportions you choose."),
                   ("Parfait pour les sols de chemin, les toits usés et les falaises.",
                    "Perfect for path floors, worn roofs and cliffs.")],
             tasks=[("item", "effortlessbuilding:randomizer_tool")],
             deps=["truelle"]),
        dict(key="modes", x=6, y=-2,
             title=("Modes de construction", "Build Modes"),
             desc=[("Effortless Building ajoute des modes de pose sans objet : ligne, mur, sol, cube, diagonale, "
                    "cercle, avec symétrie miroir et répétition.",
                    "Effortless Building adds item-free placement modes: line, wall, floor, cube, diagonal, circle, "
                    "with mirror symmetry and arrays."),
                   ("Ouvre son menu radial avec la touche indiquée dans Contrôles (catégorie Effortless Building). "
                    "En survie, les blocs viennent de ton inventaire.",
                    "Open its radial menu with the key shown in Controls (Effortless Building category). In survival, "
                    "blocks come from your inventory.")],
             tasks=[("check", ("J'ai construit un mur en mode « Mur »", "I built a wall in Wall mode"))],
             icon="minecraft:bricks",
             deps=["aleatoire"]),
        dict(key="gadget_construction", x=2, y=-4, shape="rsquare",
             title=("Gadget de construction", "Building Gadget"),
             desc=[("Building Gadgets 2 : un outil électrique qui pose d'un coup des rangées, des murs ou des sols "
                    "entiers, en prenant les blocs dans ton inventaire.",
                    "Building Gadgets 2: an electric tool that places whole rows, walls or floors at once, taking "
                    "blocks from your inventory."),
                   ("Il fonctionne à l'énergie (FE) : recharge-le dans n'importe quel chargeur du pack. Accroupi, "
                    "clic droit sur un bloc pour choisir ce qu'il pose.",
                    "It runs on energy (FE): charge it in any charger in the pack. Sneak-right-click a block to "
                    "choose what it places.")],
             tasks=[("item", "buildinggadgets2:gadget_building")],
             deps=["truelle"]),
        dict(key="echange", x=4, y=-4,
             title=("Gadget d'échange", "Exchanging Gadget"),
             desc=[("Il remplace une zone de blocs par un autre bloc, sans rien casser à la main.",
                    "It swaps an area of blocks for another block, with no manual breaking."),
                   ("Idéal pour refaire un sol entier ou changer le matériau d'un mur.",
                    "Ideal to redo a whole floor or change a wall's material.")],
             tasks=[("item", "buildinggadgets2:gadget_exchanging")],
             deps=["gadget_construction"]),
        dict(key="destruction", x=6, y=-4,
             title=("Gadget de destruction", "Destruction Gadget"),
             desc=[("Il efface un volume de blocs d'un coup. Les blocs détruits ne sont pas rendus.",
                    "It erases a volume of blocks at once. Destroyed blocks are not given back."),
                   ("Utile pour creuser une cave ou raser une colline. Vérifie bien la zone affichée avant de "
                    "valider.",
                    "Useful to dig a basement or flatten a hill. Check the shown area carefully before confirming.")],
             tasks=[("item", "buildinggadgets2:gadget_destruction")],
             deps=["echange"]),
        dict(key="copier", x=8, y=-4,
             title=("Copier-coller", "Copy-Paste Gadget"),
             desc=[("Sélectionne deux coins d'une construction pour la copier, puis colle-la ailleurs : le gadget "
                    "demande les blocs nécessaires.",
                    "Select two corners of a build to copy it, then paste it elsewhere: the gadget asks for the "
                    "blocks needed."),
                   ("Pratique pour une rangée de maisons identiques pour toute la bande.",
                    "Handy for a row of identical houses for the whole gang.")],
             tasks=[("item", "buildinggadgets2:gadget_copy_paste")],
             deps=["destruction"]),
        dict(key="modeles", x=10, y=-4, optional=True,
             title=("Gestionnaire de modèles", "Template Manager"),
             desc=[("Il enregistre tes copies sur des modèles, pour les garder ou les échanger avec les copains.",
                    "It saves your copies onto templates, to keep them or trade them with friends."),
                   ("Un modèle peut aussi se partager sous forme de texte.",
                    "A template can also be shared as text.")],
             tasks=[("item", "buildinggadgets2:template_manager")],
             deps=["copier"]),

        # ------------------------------------------------------------------ Supplementaries
        dict(key="cle", x=2, y=-6,
             title=("La clé à molette", "The Wrench"),
             desc=[("Supplementaries : la clé en cuivre fait pivoter presque n'importe quel bloc posé.",
                    "Supplementaries: the copper wrench rotates almost any placed block."),
                   ("Fini de casser un escalier pour le reposer dans le bon sens.",
                    "No more breaking a stair to place it the right way round.")],
             tasks=[("item", "supplementaries:wrench")],
             deps=["gadget_construction"]),
        dict(key="colombage", x=4, y=-6,
             title=("Colombages", "Timber Frames"),
             desc=[("Des bâtons en losange donnent un colombage ; argile et paille donnent du torchis. Pose le "
                    "colombage sur le torchis pour une façade normande.",
                    "Sticks in a diamond make a timber frame; clay and straw make daub. Place the frame on the daub "
                    "for a half-timbered facade."),
                   ("Il existe des versions en croix et en diagonale.",
                    "There are cross and diagonal versions.")],
             tasks=[("item", "supplementaries:timber_frame", 8), ("item", "supplementaries:daub", 8)],
             deps=["cle"]),
        dict(key="bocal", x=6, y=-6,
             title=("Bocaux et étagères", "Jars and Shelves"),
             desc=[("Le bocal garde objets, liquides, lucioles ou poissons et les montre à travers le verre. "
                    "L'étagère expose un objet au mur.",
                    "The jar holds items, liquids, fireflies or fish and shows them through the glass. The item "
                    "shelf displays an item on the wall."),
                   ("De quoi décorer une cuisine ou une salle des trophées.",
                    "Great to decorate a kitchen or a trophy room.")],
             tasks=[("item", "supplementaries:jar"), ("item", "supplementaries:item_shelf", 2)],
             deps=["colombage"]),
        dict(key="sac_toile", x=2, y=-8,
             title=("Sac de toile", "Sack"),
             desc=[("Un petit stockage posable, fait en toile de Farmer's Delight, qui garde son contenu quand on le "
                    "casse.",
                    "A small placeable storage, made from Farmer's Delight canvas, that keeps its contents when "
                    "broken."),
                   ("Il ralentit quand on en porte plusieurs pleins : ce n'est pas un sac à dos.",
                    "Carrying several full ones slows you down: it is not a backpack.")],
             tasks=[("item", "supplementaries:sack")],
             deps=["cle"]),
        dict(key="panneau", x=4, y=-8, optional=True,
             title=("Panneau d'affichage", "Notice Board"),
             desc=[("Planches et papier. Il affiche une page de livre ou une carte : parfait pour laisser des "
                    "consignes à la bande.",
                    "Planks and paper. It displays a book page or a map: perfect to leave notes for the gang."),
                   ("Les livres écrits y défilent page par page.",
                    "Written books can be browsed page by page on it.")],
             tasks=[("item", "supplementaries:notice_board")],
             deps=["sac_toile"]),

        # ------------------------------------------------------------------ Macaw's
        dict(key="toits", x=-2, y=2,
             title=("Des vrais toits", "Real Roofs"),
             desc=[("Macaw's Roofs ajoute des toits pentus, plats, à pignon, dans tous les bois et toutes les "
                    "pierres.",
                    "Macaw's Roofs adds steep, flat and gabled roofs in every wood and stone."),
                   ("Un toit en bûches de chêne se fait avec deux bûches et un bâton. Les pièces s'adaptent toutes "
                    "seules aux angles.",
                    "An oak log roof takes two logs and a stick. The pieces adapt to corners on their own.")],
             tasks=[("item", "mcwroofs:oak_roof", 16)],
             deps=["ciseau"]),
        dict(key="portes", x=-4, y=2,
             title=("Portes et trappes", "Doors and Trapdoors"),
             desc=[("Macaw's Doors et Trapdoors : portes de grange, japonaises, vitrées, et autant de trappes.",
                    "Macaw's Doors and Trapdoors: barn doors, Japanese doors, glass doors, and as many trapdoors."),
                   ("Choisis-les assorties pour que la façade ait du style.",
                    "Pick matching ones so your facade has style.")],
             tasks=[("item", "mcwdoors:oak_barn_door"), ("item", "mcwtrpdoors:oak_barn_trapdoor")],
             deps=["toits"]),
        dict(key="fenetres", x=-6, y=2,
             title=("Fenêtres", "Windows"),
             desc=[("Macaw's Windows : fenêtres à croisillons, volets, stores et parapets. Les fenêtres empilées "
                    "se raccordent.",
                    "Macaw's Windows: cross windows, shutters, blinds and parapets. Stacked windows join up."),
                   ("Les volets et stores s'ouvrent d'un clic droit.",
                    "Shutters and blinds open with a right-click.")],
             tasks=[("item", "mcwwindows:oak_plank_window", 4)],
             deps=["portes"]),
        dict(key="meubles_macaw", x=-2, y=4,
             title=("Meubles de Macaw", "Macaw's Furniture"),
             desc=[("Bureaux, armoires, tables, placards : Macaw's Furniture donne de quoi meubler toute une maison. "
                    "Le bureau se fait avec des bûches et des barrières.",
                    "Desks, wardrobes, tables, cupboards: Macaw's Furniture has enough to furnish a whole house. The "
                    "desk is made with logs and fences."),
                   ("Les tiroirs et armoires servent aussi de rangement.",
                    "Drawers and wardrobes also work as storage.")],
             tasks=[("item", "mcwfurnitures:oak_desk"), ("item", "mcwfurnitures:oak_chair")],
             deps=["toits"]),
        dict(key="lumieres", x=-4, y=4,
             title=("Éclairage", "Lighting"),
             desc=[("Macaw's Lights : lanternes de taverne, lampadaires, lustres et torches tiki. La lanterne de "
                    "taverne se fait avec une torche et des pépites de fer.",
                    "Macaw's Lights: tavern lanterns, street lamps, chandeliers and tiki torches. The tavern lantern "
                    "takes a torch and iron nuggets."),
                   ("Un village bien éclairé, c'est aussi un village sans monstres.",
                    "A well-lit village is also a monster-free village.")],
             tasks=[("item", "mcwlights:tavern_lantern", 4)],
             deps=["meubles_macaw"]),
        dict(key="chemins", x=-6, y=4,
             title=("Chemins et ponts", "Paths and Bridges"),
             desc=[("Macaw's Paths donne des pavés, dalles et chemins de pierre ; Macaw's Bridges des ponts en "
                    "bois, en corde et en pierre qui s'assemblent tout seuls.",
                    "Macaw's Paths gives cobbles, flagstones and stone paths; Macaw's Bridges gives wooden, rope and "
                    "stone bridges that join up by themselves."),
                   ("Relie les maisons de la bande avec un vrai réseau de chemins.",
                    "Link the gang's houses with a proper path network.")],
             tasks=[("item", "mcwpaths:andesite_flagstone", 16), ("item", "mcwbridges:oak_log_bridge_middle", 4)],
             deps=["lumieres"]),
        dict(key="clotures", x=-4, y=6, optional=True,
             title=("Clôtures et rambardes", "Fences and Railings"),
             desc=[("Macaw's Fences et Stairs : palissades, haies, rambardes, balcons et escaliers de grenier.",
                    "Macaw's Fences and Stairs: picket fences, hedges, railings, balconies and loft stairs."),
                   ("Les haies se font avec des feuilles : un jardin propre sans tailler à la main.",
                    "Hedges are made with leaves: a neat garden with no manual trimming.")],
             tasks=[("item", "mcwfences:oak_picket_fence", 8), ("item", "mcwstairs:oak_railing", 4)],
             deps=["chemins"]),

        # ------------------------------------------------------------------ Handcrafted, Another Furniture
        dict(key="marteau_hc", x=2, y=5,
             title=("Marteau d'artisan", "Handcrafted Hammer"),
             desc=[("Handcrafted ajoute chaises, tables, canapés, lits, vaisselle et trophées. Son marteau change la "
                    "forme des meubles et des moulures déjà posés.",
                    "Handcrafted adds chairs, tables, couches, beds, tableware and trophies. Its hammer changes the "
                    "shape of furniture and trims already placed."),
                   ("Les chaises et canapés permettent de s'asseoir pour de vrai.",
                    "Chairs and couches let you actually sit down.")],
             tasks=[("item", "handcrafted:hammer")],
             deps=["ciseau"]),
        dict(key="salle_manger", x=4, y=5,
             title=("Salle à manger", "Dining Room"),
             desc=[("Une table et des chaises Handcrafted. Pose une nappe ou un coussin dessus pour changer leur "
                    "couleur.",
                    "A Handcrafted table and chairs. Put a sheet or cushion on them to change their color."),
                   ("Les tables posées côte à côte se raccordent en une grande tablée.",
                    "Tables placed side by side join into one long table.")],
             tasks=[("item", "handcrafted:oak_table"), ("item", "handcrafted:oak_chair", 4)],
             deps=["marteau_hc"]),
        dict(key="lit", x=6, y=5, optional=True,
             title=("Un lit digne de ce nom", "A Proper Bed"),
             desc=[("Le grand lit de Handcrafted fonctionne comme un lit normal, avec bien plus d'allure.",
                    "Handcrafted's fancy bed works like a regular bed, with far more style."),
                   ("Change ses draps avec un drap de couleur.",
                    "Change its covers with a colored sheet.")],
             tasks=[("item", "handcrafted:oak_fancy_bed")],
             deps=["salle_manger"]),
        dict(key="marteau_af", x=2, y=7,
             title=("Another Furniture", "Another Furniture"),
             same_title=True,
             desc=[("Bancs, tabourets, rideaux, volets, jardinières... Le marteau à meubles change leur variante une "
                    "fois posés.",
                    "Benches, stools, curtains, shutters, flower boxes... The furniture hammer changes their variant "
                    "once placed."),
                   ("Les volets s'ouvrent et se ferment ensemble quand ils sont empilés.",
                    "Stacked shutters open and close together.")],
             tasks=[("item", "another_furniture:furniture_hammer")],
             deps=["marteau_hc"]),
        dict(key="volets", x=4, y=7,
             title=("Volets et jardinières", "Shutters and Flower Boxes"),
             desc=[("Des volets de chaque côté des fenêtres et une jardinière dessous : la façade change tout de "
                    "suite.",
                    "Shutters on each side of the windows and a flower box below: the facade changes at once."),
                   ("La jardinière accepte de vraies fleurs.",
                    "The flower box takes real flowers.")],
             tasks=[("item", "another_furniture:oak_shutter", 4), ("item", "another_furniture:oak_flower_box", 2)],
             deps=["marteau_af"]),

        # ------------------------------------------------------------------ Refurbished Furniture
        dict(key="etabli_rf", x=8, y=5, shape="rsquare",
             title=("L'établi d'ameublement", "The Furniture Workbench"),
             desc=[("Furniture Refurbished fabrique tout son mobilier à cet établi : choisis le meuble, il prend les "
                    "matériaux dans ton inventaire.",
                    "Furniture Refurbished makes all its furniture at this workbench: pick the item, it takes the "
                    "materials from your inventory."),
                   ("Cuisines, salles de bain, bureaux, jardins : tout y est, en plusieurs couleurs.",
                    "Kitchens, bathrooms, offices, gardens: it is all there, in several colors.")],
             tasks=[("item", "refurbished_furniture:workbench")],
             deps=["salle_manger"]),
        dict(key="cuisine_rf", x=10, y=5,
             title=("Une cuisine équipée", "A Fitted Kitchen"),
             desc=[("Évier, plans de travail, placards : l'évier se remplit avec un seau et sert vraiment.",
                    "Sink, counters, cupboards: the sink is filled with a bucket and actually works."),
                   ("Le grill, la poêle et la planche de ce mod cuisent aussi de vrais aliments.",
                    "This mod's grill, frying pan and cutting board also cook real food.")],
             tasks=[("item", "refurbished_furniture:oak_kitchen_sink")],
             deps=["etabli_rf"]),
        dict(key="electricite", x=8, y=7,
             title=("Courant électrique", "Electric Power"),
             desc=[("Certains meubles ont besoin de courant : plafonniers, frigo, télévision. Le générateur brûle du "
                    "combustible et alimente les appareils reliés.",
                    "Some furniture needs power: ceiling lights, fridge, television. The generator burns fuel and "
                    "powers the linked appliances."),
                   ("Relie générateur et appareils avec la clé du mod, en cliquant sur l'un puis sur l'autre.",
                    "Link the generator and appliances with the mod's wrench, clicking one then the other.")],
             tasks=[("item", "refurbished_furniture:light_electricity_generator"),
                    ("item", "refurbished_furniture:wrench")],
             deps=["etabli_rf"]),
        dict(key="appareils", x=10, y=7,
             title=("Électroménager", "Appliances"),
             desc=[("Un frigo qui garde au frais et une télévision qui change de chaîne. Fabriqués à l'établi, "
                    "alimentés par le générateur.",
                    "A fridge that keeps things cool and a television that changes channels. Made at the workbench, "
                    "powered by the generator."),
                   ("Ajoute des plafonniers : ils éclairent mieux que des torches et se coupent à l'interrupteur.",
                    "Add ceiling lights: they light better than torches and turn off with a switch.")],
             tasks=[("item", "refurbished_furniture:light_fridge"), ("item", "refurbished_furniture:television")],
             deps=["electricite"]),
        dict(key="courrier", x=12, y=5,
             title=("Le facteur passe", "Mail Delivery"),
             desc=[("Chaque joueur pose sa boîte aux lettres. La boîte d'envoi expédie des objets dans la boîte d'un "
                    "autre joueur, où qu'il soit.",
                    "Each player places a mailbox. The post box sends items to another player's mailbox, wherever "
                    "they are."),
                   ("Pratique pour s'échanger du matériel entre bases éloignées.",
                    "Handy to swap gear between distant bases.")],
             tasks=[("item", "refurbished_furniture:oak_mail_box"), ("item", "refurbished_furniture:post_box")],
             deps=["cuisine_rf"]),

        # ------------------------------------------------------------------ Immersive Paintings
        dict(key="peinture", x=12, y=7,
             title=("Tes propres tableaux", "Your Own Paintings"),
             desc=[("Immersive Paintings : pose le tableau puis choisis une image, y compris une image de ton "
                    "ordinateur, avec la taille et le cadre voulus.",
                    "Immersive Paintings: place the painting then choose a picture, including one from your "
                    "computer, with the size and frame you want."),
                   ("Les images ajoutées sont partagées avec les autres joueurs du serveur : reste sympa.",
                    "Uploaded pictures are shared with the other players on the server: keep it friendly.")],
             tasks=[("item", "immersive_paintings:painting")],
             deps=["appareils"]),
        dict(key="graffiti", x=14, y=7, optional=True,
             title=("Graffiti", "Graffiti"),
             same_title=True,
             desc=[("Comme le tableau, mais peint directement sur le mur, sans cadre. Une poche d'encre luisante le "
                    "rend lumineux.",
                    "Like the painting, but sprayed straight on the wall, with no frame. A glow ink sac makes it "
                    "glow."),
                   ("Signe ta base, ou celle d'un copain pendant son absence.",
                    "Tag your base, or a friend's while they are away.")],
             tasks=[("item", "immersive_paintings:graffiti")],
             deps=["peinture"]),
    ],
)
