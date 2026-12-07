"""Onglet Create, avec Crafts & Additions, New Age et Enchantment Industry."""

CHAPTER = dict(
    id="create",
    group="tech",
    title=("Create", "Create"),
    subtitle=("Rouages, tapis, trains et un peu d'électricité", "Cogs, belts, trains and a bit of electricity"),
    icon="create:cogwheel",
    quests=[
        # --- Premiers pas -------------------------------------------------
        dict(key="alliage", x=0, y=0, shape="hexagon", size=1.5,
             title=("L'alliage d'andésite", "Andesite Alloy"),
             desc=[("Tout Create commence ici : de l'andésite et des pépites de fer (ou de zinc) en diagonale dans "
                    "l'établi. Ce lingot gris sert à presque toutes les pièces mécaniques du mod.",
                    "All of Create starts here: andesite and iron (or zinc) nuggets placed diagonally in a crafting "
                    "grid. This grey ingot goes into nearly every mechanical part of the mod."),
                   ("Fais-en une bonne pile. Plus tard, un mélangeur mécanique en produira tout seul.",
                    "Make a good stack. Later, a mechanical mixer will churn it out on its own.")],
             tasks=[("item", "create:andesite_alloy", 16)],
             rewards=[("xp", 50), ("item", "create:zinc_nugget", 9)]),
        dict(key="arbres", x=2, y=0,
             title=("Arbres et rouages", "Shafts and Cogs"),
             desc=[("Les arbres transmettent la rotation en ligne droite, les rouages la passent à leurs voisins. "
                    "Deux rouages côte à côte tournent en sens inverse.",
                    "Shafts carry rotation in a straight line, cogwheels pass it to their neighbours. Two cogs side "
                    "by side spin in opposite directions."),
                   ("Chaque machine consomme de la « contrainte » : une source ne peut en fournir qu'une quantité "
                    "limitée, d'où l'intérêt de bien les dimensionner.",
                    "Every machine consumes \"stress\": a source only supplies a limited amount, so plan your "
                    "networks accordingly.")],
             tasks=[("item", "create:shaft", 8), ("item", "create:cogwheel", 4)],
             deps=["alliage"]),
        dict(key="roue_eau", x=4, y=-1,
             title=("La roue à aubes", "Water Wheel"),
             desc=[("Ta première source de rotation : des planches autour d'un arbre. Pose-la dans un courant d'eau "
                    "qui coule sur ses pales, pas dans de l'eau immobile.",
                    "Your first rotation source: planks around a shaft. Place it where flowing water runs over its "
                    "paddles, not in still water."),
                   ("Huit planches de plus autour donnent la grande roue, plus lente mais bien plus costaude.",
                    "Eight more planks around it make the large water wheel: slower, but much stronger.")],
             tasks=[("item", "create:water_wheel")],
             deps=["arbres"]),
        dict(key="moulin", x=4, y=1,
             title=("Moulin à vent", "Windmill"),
             desc=[("Un roulement de moulin, des voiles fixées autour (à la super colle), puis clic droit sur le "
                    "roulement pour lancer le moulin.",
                    "A windmill bearing, some sails stuck around it, then right-click the bearing to start it."),
                   ("Plus il y a de voiles, plus il fournit de contrainte. Pas besoin d'eau, juste de la place.",
                    "More sails means more stress capacity. No water needed, just room.")],
             tasks=[("item", "create:windmill_bearing"), ("item", "create:white_sail", 8)],
             deps=["arbres"]),
        dict(key="vitesses", x=6, y=0,
             title=("Changer de vitesse", "Shifting Gears"),
             desc=[("Un grand rouage engrené avec un petit double ou divise la vitesse. Le boîtier de transmission "
                    "renvoie la rotation à angle droit.",
                    "A large cogwheel meshed with a small one doubles or halves the speed. The gearbox turns "
                    "rotation by 90 degrees."),
                   ("Les machines vont plus vite à haute vitesse, mais la contrainte consommée augmente avec elle.",
                    "Machines work faster at high speed, but the stress they use goes up with it.")],
             tasks=[("item", "create:large_cogwheel", 2), ("item", "create:gearbox")],
             deps=["arbres"]),
        dict(key="boitier_andesite", x=8, y=0, shape="square",
             title=("Boîtier en andésite", "Andesite Casing"),
             desc=[("Clic droit avec de l'alliage d'andésite sur une bûche écorcée : tu obtiens un boîtier. C'est "
                    "la carcasse de la plupart des machines de base.",
                    "Right-click a stripped log with andesite alloy to get a casing. It is the shell of most basic "
                    "machines."),
                   ("Garde une pile de bûches écorcées sous la main, tu en feras beaucoup.",
                    "Keep a stack of stripped logs handy, you will need a lot.")],
             tasks=[("item", "create:andesite_casing", 8)],
             deps=["vitesses"]),
        dict(key="presse", x=10, y=0, shape="hexagon", size=1.25,
             title=("La presse mécanique", "Mechanical Press"),
             desc=[("Elle aplatit les lingots en plaques : pose un lingot sur un dépôt sous la presse, ou fais "
                    "passer un tapis dessous.",
                    "It flattens ingots into sheets: put an ingot on a depot under the press, or run a belt below it."),
                   ("Les plaques de fer, de cuivre et d'or sont partout dans Create. Le &6Laminoir&r de la filière "
                    "sait aussi produire les tôles de fer et de cuivre.",
                    "Iron, copper and gold sheets are everywhere in Create. The &6Rolling Mill&r of The Line can "
                    "also make iron and copper sheets.")],
             tasks=[("item", "create:mechanical_press"), ("item", "create:iron_sheet", 8)],
             deps=["boitier_andesite"],
             rewards=[("xp", 100)]),
        dict(key="lunettes", x=10, y=-2,
             title=("Lunettes et clé", "Goggles and Wrench"),
             desc=[("Les lunettes d'ingénieur affichent la vitesse, la contrainte et le contenu des machines quand "
                    "tu les regardes. Indispensables pour comprendre pourquoi ça ne tourne pas.",
                    "The engineer's goggles show speed, stress and contents when you look at a machine. Essential "
                    "to understand why something will not turn."),
                   ("La clé tourne les blocs (clic droit) et les ramasse d'un coup (accroupi + clic droit).",
                    "The wrench rotates blocks (right-click) and picks them up instantly (sneak + right-click).")],
             tasks=[("item", "create:goggles"), ("item", "create:wrench")],
             deps=["presse"]),
        dict(key="tapis", x=8, y=2,
             title=("Tapis et dépôts", "Belts and Depots"),
             desc=[("Le tapis se fabrique avec du varech séché : relie deux arbres en cliquant sur l'un puis "
                    "l'autre. Le dépôt est une petite plateforme où poser un objet à traiter.",
                    "Belts are made of dried kelp: link two shafts by clicking one then the other. The depot is a "
                    "small platform to hold an item for processing."),
                   ("Tapis + presse + fours = ta première chaîne automatique.",
                    "Belt + press + furnaces = your first automatic line.")],
             tasks=[("item", "create:belt_connector", 4), ("item", "create:depot")],
             deps=["boitier_andesite"]),
        dict(key="entonnoir", x=10, y=2,
             title=("Entonnoirs et tunnels", "Funnels and Tunnels"),
             desc=[("L'entonnoir sort ou rentre les objets d'un coffre ou d'un tapis. Le tunnel posé sur un tapis "
                    "répartit les objets entre plusieurs tapis côte à côte.",
                    "Funnels pull items from or push items into a chest or belt. A tunnel on a belt splits items "
                    "across side-by-side belts."),
                   ("Un entonnoir alimenté en redstone s'arrête : pratique pour doser.",
                    "A redstone-powered funnel stops: handy for metering.")],
             tasks=[("item", "create:andesite_funnel", 4), ("item", "create:andesite_tunnel", 2)],
             deps=["tapis"]),
        # --- Transformation -------------------------------------------------
        dict(key="meule", x=6, y=-2,
             title=("La meule", "Millstone"),
             desc=[("Elle broie lentement minerais, graviers et fleurs. Un minerai brut donne un minerai concassé, "
                    "qui rend plus de lingots qu'une simple cuisson.",
                    "It slowly grinds ores, gravel and flowers. A raw ore becomes crushed ore, which yields more "
                    "ingots than plain smelting."),
                   ("Elle sert de transition en attendant les roues de concassage.",
                    "Use it as a stopgap until you have crushing wheels.")],
             tasks=[("item", "create:millstone")],
             deps=["boitier_andesite"]),
        dict(key="ventilo", x=8, y=-2,
             title=("Le ventilateur", "Encased Fan"),
             desc=[("Un ventilateur souffle sur les objets posés devant lui. Derrière de l'eau il lave, derrière "
                    "du feu il fume, derrière de la lave il fond, derrière du feu des âmes il hante.",
                    "A fan blows over items in front of it. Through water it washes, through fire it smokes, "
                    "through lava it smelts, through soul fire it haunts."),
                   ("Laver les minerais concassés donne des pépites bonus et parfois un sous-produit rare.",
                    "Washing crushed ores gives bonus nuggets and sometimes a rare by-product.")],
             tasks=[("item", "create:encased_fan")],
             deps=["boitier_andesite"]),
        dict(key="melangeur", x=12, y=0,
             title=("Bassin et mélangeur", "Basin and Mixer"),
             desc=[("Le mélangeur au-dessus d'un bassin combine les ingrédients du bassin. C'est lui qui fabrique "
                    "l'alliage d'andésite en masse.",
                    "The mixer above a basin combines whatever is in the basin. It is how you mass-produce andesite "
                    "alloy."),
                   ("Une presse au-dessus d'un bassin compacte au lieu de mélanger : blocs, pâtes, plaques.",
                    "A press above a basin compacts instead of mixing: blocks, dough, sheets.")],
             tasks=[("item", "create:basin"), ("item", "create:mechanical_mixer")],
             deps=["presse"]),
        dict(key="blaze", x=14, y=0, shape="diamond",
             title=("Le brûleur à blaze", "Blaze Burner"),
             desc=[("Fabrique un brûleur vide, va dans le Nether et fais clic droit sur un blaze pour l'enfermer "
                    "dedans. Nourri au charbon ou au bois, il chauffe le bassin posé dessus.",
                    "Craft an empty blaze burner, go to the Nether and right-click a blaze to trap it. Fed coal or "
                    "wood, it heats the basin above it."),
                   ("Avec un gâteau de blaze, il passe en surchauffe pour les recettes les plus exigeantes.",
                    "A blaze cake makes it superheated for the most demanding recipes.")],
             tasks=[("item", "create:blaze_burner")],
             deps=["melangeur"],
             rewards=[("xp", 100)]),
        dict(key="laiton", x=16, y=0, shape="hexagon", size=1.25,
             title=("Du laiton !", "Brass!"),
             desc=[("Cuivre et zinc dans un bassin chauffé, sous un mélangeur : deux lingots de laiton. Le laiton "
                    "ouvre toute la deuxième moitié du mod.",
                    "Copper and zinc in a heated basin under a mixer: two brass ingots. Brass unlocks the whole "
                    "second half of the mod."),
                   ("Le zinc se trouve en minerai dans le monde normal, ou se pond chez les poules de la basse-cour.",
                    "Zinc ore is found in the Overworld, or laid by the farmyard chickens.")],
             tasks=[("item", "create:brass_ingot", 16)],
             deps=["blaze"],
             rewards=[("xp", 150)]),
        # --- Fluides ---------------------------------------------------------
        dict(key="pompe", x=12, y=2,
             title=("Pompe et tuyaux", "Pump and Pipes"),
             desc=[("Les tuyaux en cuivre transportent les fluides, mais il faut une pompe mécanique pour les faire "
                    "avancer. La flèche de la pompe indique le sens.",
                    "Copper pipes carry fluids, but a mechanical pump is needed to push them. The arrow on the pump "
                    "shows the direction."),
                   ("Une pompe au bout d'un tuyau dans un lac aspire une source infinie d'eau.",
                    "A pump with a pipe dipped in a lake draws an endless supply of water.")],
             tasks=[("item", "create:mechanical_pump"), ("item", "create:fluid_pipe", 16)],
             deps=["melangeur"]),
        dict(key="reservoir", x=12, y=4,
             title=("Réservoir", "Fluid Tank"),
             desc=[("Les réservoirs s'empilent et fusionnent en un grand volume. Ils servent aussi de chaudière au "
                    "moteur à vapeur.",
                    "Tanks stack and merge into one large volume. They also act as the boiler for steam engines."),
                   ("Clique avec la clé pour changer l'affichage de la jauge.",
                    "Use the wrench to change the gauge display.")],
             tasks=[("item", "create:fluid_tank", 4)],
             deps=["pompe"]),
        dict(key="bec", x=14, y=2,
             title=("Le bec verseur", "Spout"),
             desc=[("Il remplit les objets posés dessous : bouteilles, seaux, et surtout les étapes de remplissage "
                    "des assemblages séquencés.",
                    "It fills items placed below it: bottles, buckets, and above all the filling steps of sequenced "
                    "assemblies."),
                   ("Il faut un boîtier en cuivre (cuivre sur une bûche écorcée) et du varech séché.",
                    "It needs a copper casing (copper on a stripped log) and dried kelp.")],
             tasks=[("item", "create:spout")],
             deps=["pompe"]),
        dict(key="vapeur", x=16, y=2, shape="gear", size=1.25,
             title=("Moteur à vapeur", "Steam Engine"),
             desc=[("Un réservoir rempli d'eau, des brûleurs à blaze dessous et un moteur à vapeur collé au flanc : "
                    "une énorme source de rotation.",
                    "A water-filled tank, blaze burners under it and a steam engine on its side: a huge rotation "
                    "source."),
                   ("Regarde le réservoir avec les lunettes : il indique le niveau de la chaudière et ce qui manque "
                    "(eau, chaleur ou taille).",
                    "Look at the tank with goggles: it shows the boiler level and what is lacking (water, heat or "
                    "size).")],
             tasks=[("item", "create:steam_engine", 2)],
             deps=["blaze", "reservoir"],
             rewards=[("xp", 150)]),
        dict(key="coffre", x=14, y=4,
             title=("Coffre-fort", "Item Vault"),
             desc=[("Des plaques de fer autour d'un tonneau. Les coffres-forts se combinent en un grand stockage "
                    "qui accepte entonnoirs et bras.",
                    "Iron sheets around a barrel. Vaults combine into one big storage that accepts funnels and arms."),
                   ("Il sert aussi plus tard à fabriquer les stations à grenouille du réseau de colis.",
                    "It is also needed later for the package frogports.")],
             tasks=[("item", "create:item_vault", 4)],
             deps=["presse"]),
        # --- Contraptions ----------------------------------------------------
        dict(key="foreuse", x=10, y=-4,
             title=("Foreuse et scie", "Drill and Saw"),
             desc=[("La foreuse casse les blocs devant elle, la scie coupe les arbres et transforme les bûches en "
                    "planches sur un tapis.",
                    "The drill breaks blocks in front of it, the saw fells trees and cuts logs into planks on a belt."),
                   ("Posées sur une contraption en mouvement, elles minent ou récoltent toutes seules.",
                    "Mounted on a moving contraption, they mine or harvest on their own.")],
             tasks=[("item", "create:mechanical_drill"), ("item", "create:mechanical_saw")],
             deps=["ventilo"]),
        dict(key="roulement", x=12, y=-4,
             title=("Faire bouger des blocs", "Moving Blocks"),
             desc=[("Le roulement mécanique fait tourner les blocs collés devant lui, le piston mécanique les "
                    "pousse. La super colle relie les blocs entre eux.",
                    "The mechanical bearing spins the blocks attached to it, the mechanical piston pushes them. "
                    "Super glue binds blocks together."),
                   ("Une foreuse sur un piston, c'est déjà une petite mine automatique.",
                    "A drill on a piston is already a small automatic mine.")],
             tasks=[("item", "create:mechanical_bearing"), ("item", "create:super_glue")],
             deps=["foreuse"]),
        # --- Laiton et précision ----------------------------------------------
        dict(key="quartz", x=14, y=-2,
             title=("Quartz rose poli", "Polished Rose Quartz"),
             desc=[("Du quartz et huit poudres de redstone donnent du quartz rose. Polis-le au papier de verre "
                    "(clic droit maintenu), ou laisse un déployeur qui en tient un s'en charger.",
                    "Quartz and eight redstone dust make rose quartz. Polish it with sandpaper (hold right-click), "
                    "or let a deployer holding sandpaper do it."),
                   ("Il sert surtout aux tubes électroniques.",
                    "It is mostly used for electron tubes.")],
             tasks=[("item", "create:polished_rose_quartz", 8)],
             deps=["presse"]),
        dict(key="tube", x=16, y=-2,
             title=("Tube électronique", "Electron Tube"),
             desc=[("Quartz rose poli sur une plaque de fer. Cette petite lampe est le « cerveau » des machines en "
                    "laiton : déployeur, crafteur, entonnoirs intelligents.",
                    "Polished rose quartz on an iron sheet. This little lamp is the \"brain\" of brass machines: "
                    "deployer, crafter, smart funnels.")],
             tasks=[("item", "create:electron_tube", 8)],
             deps=["quartz"]),
        dict(key="boitier_laiton", x=18, y=0, shape="square",
             title=("Boîtier en laiton", "Brass Casing"),
             desc=[("Comme pour l'andésite : un lingot de laiton sur une bûche écorcée. C'est la base des machines "
                    "avancées.",
                    "Same as andesite: a brass ingot on a stripped log. It is the base of advanced machines."),
                   ("Avec un tube électronique, il donne aussi les entonnoirs et tunnels en laiton, qui filtrent.",
                    "With an electron tube it also makes brass funnels and tunnels, which can filter.")],
             tasks=[("item", "create:brass_casing", 8)],
             deps=["laiton"]),
        dict(key="deployeur", x=18, y=-2,
             title=("Le déployeur", "Deployer"),
             desc=[("Une main mécanique qui utilise l'objet qu'elle tient, comme un joueur : poser, frapper, "
                    "appliquer un objet sur un autre.",
                    "A mechanical hand that uses whatever it holds, like a player: place, hit, apply an item to "
                    "another."),
                   ("C'est l'étape « déploiement » des assemblages séquencés. Un déployeur avec une épée tue les "
                    "mobs d'une ferme.",
                    "It is the \"deploying\" step of sequenced assemblies. A deployer with a sword kills mobs in a "
                    "farm.")],
             tasks=[("item", "create:deployer")],
             deps=["tube", "laiton"]),
        dict(key="crafteur", x=20, y=-2,
             title=("Crafteurs mécaniques", "Mechanical Crafters"),
             desc=[("Pose-les en grille, fais-les se suivre avec la clé, donne-leur de la rotation : ils réalisent "
                    "les grandes recettes (jusqu'à 9×9) que l'établi ne sait pas faire.",
                    "Lay them out in a grid, chain them with the wrench, give them rotation: they handle large "
                    "recipes (up to 9×9) a crafting table cannot."),
                   ("Les roues de concassage et plusieurs machines des extensions passent par eux.",
                    "Crushing wheels and several add-on machines are made this way.")],
             tasks=[("item", "create:mechanical_crafter", 9)],
             deps=["boitier_laiton", "tube"]),
        dict(key="concasseur", x=22, y=-2,
             title=("Roues de concassage", "Crushing Wheels"),
             desc=[("Deux roues face à face qui tournent vers l'intérieur broient tout ce qui tombe entre elles, "
                    "bien plus vite que la meule.",
                    "Two wheels facing each other, spinning inward, crush whatever falls between them, much faster "
                    "than the millstone."),
                   ("Minerai concassé, puis lavage au ventilateur : c'est le doublement de minerai façon Create.",
                    "Crushed ore, then fan washing: that is Create-style ore doubling.")],
             tasks=[("item", "create:crushing_wheel", 2)],
             deps=["crafteur"]),
        dict(key="precision", x=20, y=0, shape="gear", size=2,
             title=("Mécanisme de précision", "Precision Mechanism"),
             desc=[("Un assemblage séquencé : une plaque d'or reçoit un rouage, un grand rouage puis une pépite de "
                    "fer, cinq fois de suite. Monte un tapis avec deux déployeurs et une presse.",
                    "A sequenced assembly: a golden sheet gets a cogwheel, a large cogwheel and an iron nugget, five "
                    "times over. Build a belt with two deployers and a press."),
                   ("Une partie des pièces ratées revient sous forme de déchets : recycle-les.",
                    "Some attempts fail and give scrap back: recycle it."),
                   ("Ce mécanisme ouvre le bras mécanique et les trains.",
                    "This mechanism unlocks the mechanical arm and trains.")],
             tasks=[("item", "create:precision_mechanism", 4)],
             deps=["deployeur"],
             rewards=[("xp", 250)]),
        dict(key="bras", x=22, y=0,
             title=("Le bras mécanique", "Mechanical Arm"),
             desc=[("Il prend un objet à un endroit et le dépose ailleurs, dans un rayon de quelques blocs. Avant de "
                    "le poser, clique sur les blocs d'entrée et de sortie avec le bras en main.",
                    "It picks an item up in one place and drops it elsewhere, within a few blocks. Before placing "
                    "it, click its input and output blocks with the arm in hand."),
                   ("Parfait pour nourrir les brûleurs ou servir plusieurs dépôts.",
                    "Perfect for feeding burners or serving several depots.")],
             tasks=[("item", "create:mechanical_arm")],
             deps=["precision"]),
        # --- Trains ----------------------------------------------------------
        dict(key="robuste", x=20, y=2,
             title=("Plaque robuste", "Sturdy Sheet"),
             desc=[("De l'obsidienne en poudre (broyée), remplie de lave au bec puis pressée deux fois : un "
                    "assemblage séquencé de plus.",
                    "Powdered obsidian (crushed), filled with lava by a spout then pressed twice: another sequenced "
                    "assembly."),
                   ("Ces plaques servent aux boîtiers ferroviaires, aux horaires et aux backtanks en netherite.",
                    "These sheets go into train casings, schedules and netherite backtanks.")],
             tasks=[("item", "create:sturdy_sheet", 8)],
             deps=["bec", "concasseur"]),
        dict(key="ferroviaire", x=20, y=4, shape="square",
             title=("Boîtier ferroviaire", "Train Casing"),
             desc=[("Une plaque robuste appliquée sur un boîtier en laiton. Tous les blocs de train en dépendent : "
                    "gares, signaux, commandes.",
                    "A sturdy sheet applied to a brass casing. Every train block depends on it: stations, signals, "
                    "controls.")],
             tasks=[("item", "create:railway_casing", 8)],
             deps=["robuste", "boitier_laiton"]),
        dict(key="rails", x=18, y=4,
             title=("Des rails", "Train Tracks"),
             desc=[("Assemblage séquencé : une dalle reçoit deux pépites de fer (ou de zinc) puis passe sous la "
                    "presse. Prévois-en des centaines.",
                    "Sequenced assembly: a slab gets two iron (or zinc) nuggets then goes under the press. Plan for "
                    "hundreds."),
                   ("Les rails se posent en courbe en cliquant sur un rail puis sur la destination.",
                    "Tracks curve when you click one track and then the destination.")],
             tasks=[("item", "create:track", 64)],
             deps=["deployeur"]),
        dict(key="gare", x=22, y=4, shape="hexagon", size=1.5,
             title=("Gare et commandes", "Station and Controls"),
             desc=[("Pose une gare le long des rails, assemble ton train dessus (bogies, boîtiers, sièges) puis "
                    "colle les commandes au train et clique sur la gare pour l'assembler.",
                    "Place a station along the tracks, build your train on it (bogeys, casings, seats), attach the "
                    "controls and click the station to assemble it."),
                   ("Un train a besoin d'une source de rotation à bord ? Non : il roule tout seul, il lui faut juste "
                    "un conducteur assis aux commandes ou un horaire.",
                    "Does a train need rotation on board? No: it runs by itself, it just needs a seated driver or a "
                    "schedule.")],
             tasks=[("item", "create:track_station", 2), ("item", "create:controls")],
             deps=["ferroviaire", "rails", "precision"],
             rewards=[("xp", 250)]),
        dict(key="horaire", x=22, y=6,
             title=("Horaires et signaux", "Schedules and Signals"),
             desc=[("Un horaire donné au conducteur fait circuler le train de gare en gare tout seul. Les signaux "
                    "découpent le réseau en tronçons pour éviter les collisions.",
                    "A schedule given to the driver makes the train run between stations on its own. Signals split "
                    "the network into sections to avoid collisions."),
                   ("Un train de minerai automatique entre ta mine et ta base, c'est la récompense de tout ce chapitre.",
                    "An automatic ore train between your mine and your base is the reward for this whole chapter.")],
             tasks=[("item", "create:schedule"), ("item", "create:track_signal", 4)],
             deps=["gare"]),
        # --- Logistique de colis (Create 6) ------------------------------------
        dict(key="emballeur", x=22, y=-4,
             title=("L'emballeur", "Packager"),
             desc=[("Il met le contenu d'un inventaire en colis de carton, ou déballe les colis qu'il reçoit. Le "
                    "carton vient de la pulpe pressée (pulpe = bois ou papier mélangé à de l'eau).",
                    "It packs an inventory's contents into cardboard packages, or unpacks the ones it receives. "
                    "Cardboard is pressed pulp (pulp = wood or paper mixed with water)."),
                   ("Écris une adresse sur l'emballeur (avec un panneau ou le presse-papiers) pour que les colis "
                    "sachent où aller.",
                    "Give the packager an address (with a sign or the clipboard) so packages know where to go.")],
             tasks=[("item", "create:packager", 2)],
             deps=["boitier_laiton", "melangeur"]),
        dict(key="stock", x=20, y=-4,
             title=("Lien et guichet de stock", "Stock Link and Ticker"),
             desc=[("Le lien de stock relie tes emballeurs en un réseau sans fil. Le guichet de stock affiche tout ce "
                    "que le réseau contient et te laisse commander : les colis arrivent tout seuls.",
                    "The stock link joins your packagers into a wireless network. The stock ticker shows everything "
                    "in the network and lets you order: packages come to you."),
                   ("Un guichet tenu par un villageois assis sur un siège devient un vrai magasin.",
                    "A ticker run by a villager sitting on a seat turns into a real shop.")],
             tasks=[("item", "create:stock_link"), ("item", "create:stock_ticker")],
             deps=["emballeur", "coffre"]),
        dict(key="frogport", x=22, y=-6,
             title=("La grenouille postière", "Package Frogport"),
             desc=[("Posée au bout d'une chaîne de convoyage, elle attrape les colis à son adresse et lance les "
                    "tiens sur la chaîne. Un réseau postal sur des câbles !",
                    "Placed by a chain conveyor, it grabs packages addressed to it and throws yours onto the chain. "
                    "A postal network on cables!"),
                   ("Les chaînes de convoyage se tendent entre de grands rouages, sur de longues distances.",
                    "Chain conveyors stretch between large cogwheels, over long distances.")],
             tasks=[("item", "create:package_frogport"), ("item", "create:chain_conveyor", 2)],
             deps=["stock"],
             optional=True),
        # --- Create Crafts & Additions -----------------------------------------
        dict(key="cca_laminoir", x=2, y=4,
             title=("Laminoir de Crafts & Additions", "Crafts & Additions Rolling Mill"),
             desc=[("Ce laminoir à rotation tire les plaques en fils et les lingots en tiges. C'est la porte d'entrée "
                    "de l'électricité de &6Create Crafts & Additions&r.",
                    "This rotation-powered mill draws sheets into wires and ingots into rods. It is the entry point "
                    "to &6Create Crafts & Additions&r electricity."),
                   ("Ne le confonds pas avec le Laminoir de la filière, qui est un multibloc.",
                    "Do not confuse it with The Line's Rolling Mill, which is a multiblock.")],
             tasks=[("item", "createaddition:rolling_mill")],
             deps=["presse"]),
        dict(key="cca_bobine", x=4, y=4,
             title=("Bobines et connecteurs", "Spools and Connectors"),
             desc=[("Enroule du fil de cuivre sur une bobine vide. Les connecteurs se posent sur les machines, et la "
                    "bobine tend un câble de l'un à l'autre (clic sur le premier, puis sur le second).",
                    "Wind copper wire onto an empty spool. Connectors go on machines, and the spool stretches a "
                    "cable between them (click the first, then the second)."),
                   ("Le grand connecteur porte plus de courant sur de plus longues distances.",
                    "The large connector carries more power over longer distances.")],
             tasks=[("item", "createaddition:copper_spool", 2), ("item", "createaddition:connector", 6)],
             deps=["cca_laminoir"]),
        dict(key="cca_alternateur", x=6, y=4, shape="diamond",
             title=("L'alternateur", "Alternator"),
             desc=[("Il transforme la rotation en énergie (FE). Branche-le sur une grosse source, comme un moteur à "
                    "vapeur, pour alimenter les machines électriques d'autres mods.",
                    "It turns rotation into energy (FE). Hook it to a big source, like a steam engine, to power "
                    "other mods' electric machines."),
                   ("Recette au crafteur mécanique : prévois une grille de 5×5.",
                    "It is a mechanical crafter recipe: plan a 5×5 grid.")],
             tasks=[("item", "createaddition:alternator")],
             deps=["cca_bobine", "crafteur"],
             rewards=[("xp", 150)]),
        dict(key="cca_moteur", x=6, y=6,
             title=("Moteur électrique", "Electric Motor"),
             desc=[("L'inverse de l'alternateur : il consomme de l'énergie pour produire de la rotation, réglable "
                    "avec la molette.",
                    "The reverse of the alternator: it uses energy to make rotation, with an adjustable speed."),
                   ("Pratique pour faire tourner une usine Create à partir de panneaux solaires ou d'un réacteur.",
                    "Handy to run a Create factory from solar panels or a reactor.")],
             tasks=[("item", "createaddition:electric_motor")],
             deps=["cca_alternateur"]),
        dict(key="cca_accu", x=8, y=4,
             title=("Accumulateur modulaire", "Modular Accumulator"),
             desc=[("Une batterie qui s'agrandit quand tu en colles plusieurs ensemble. Ses angles portent des "
                    "connecteurs pour les câbles.",
                    "A battery that grows when you put several together. Cables plug into connectors on its corners."),
                   ("Il faut du fil d'électrum : de l'or et de l'argent mélangés à chaud, puis passés au laminoir.",
                    "It needs electrum wire: gold and silver mixed while heated, then run through the rolling mill.")],
             tasks=[("item", "createaddition:modular_accumulator", 2)],
             deps=["cca_bobine", "boitier_laiton"]),
        dict(key="cca_tesla", x=8, y=6,
             title=("Bobine Tesla", "Tesla Coil"),
             desc=[("Posée au-dessus d'un tapis ou d'un dépôt, elle recharge les objets qui passent dessous. Elle "
                    "électrise aussi certains matériaux, et les mobs trop curieux.",
                    "Placed above a belt or depot, it charges items passing below. It also electrifies some "
                    "materials, and curious mobs."),
                   ("Un lingot d'or chargé ainsi devient de l'électrum.",
                    "A gold ingot charged this way turns into electrum.")],
             tasks=[("item", "createaddition:tesla_coil")],
             deps=["cca_accu", "crafteur"],
             optional=True),
        # --- Create: New Age -----------------------------------------------------
        dict(key="na_aimant", x=0, y=-4,
             title=("Aimants de New Age", "New Age Magnets"),
             desc=[("&6Create: New Age&r produit son électricité avec des aimants. La magnétite se trouve en blocs "
                    "dans le monde ; l'aimant de redstone se fabrique.",
                    "&6Create: New Age&r makes electricity with magnets. Magnetite is found as blocks in the world; "
                    "the redstone magnet is crafted."),
                   ("Plus les aimants sont forts, meilleur est le rendement.",
                    "The stronger the magnets, the better the efficiency.")],
             tasks=[("item", "create_new_age:magnetite_block", 4), ("item", "create_new_age:redstone_magnet", 4)],
             deps=["vitesses"]),
        dict(key="na_bobine", x=2, y=-4, shape="diamond",
             title=("Bobines de générateur", "Generator Coils"),
             desc=[("Fais tourner des bobines de générateur entourées d'aimants : elles produisent de l'électricité, "
                    "récupérée par les balais de carbone en bout de ligne.",
                    "Spin generator coils surrounded by magnets: they make electricity, collected by carbon brushes "
                    "at the end of the line."),
                   ("Les bobines ne créent pas de rotation, elles en consomment beaucoup : il faut une grosse source.",
                    "Coils do not create rotation, they eat a lot of it: you need a big source.")],
             tasks=[("item", "create_new_age:generator_coil", 2), ("item", "create_new_age:carbon_brushes")],
             deps=["na_aimant"]),
        dict(key="na_moteur", x=2, y=-6,
             title=("Moteur de New Age", "New Age Motor"),
             desc=[("Il reconvertit l'électricité en rotation. Une extension de moteur collée derrière augmente sa "
                    "capacité de contrainte, contre plus de consommation.",
                    "It turns electricity back into rotation. A motor extension behind it raises its stress "
                    "capacity, at the cost of more power."),
                   ("Le fil de cuivre de New Age relie les blocs électriques entre eux.",
                    "New Age copper wire links electrical blocks together.")],
             tasks=[("item", "create_new_age:basic_motor")],
             deps=["na_bobine"]),
        dict(key="na_energiseur", x=4, y=-6,
             title=("Énergiseur", "Energiser"),
             desc=[("Alimenté en électricité et en rotation, il surcharge les objets posés dessous sur un dépôt ou un "
                    "tapis. Le fer surchargé sert aux aimants et aux fils de meilleure qualité.",
                    "Given electricity and rotation, it overcharges items below it on a depot or belt. Overcharged "
                    "iron is used for better magnets and wires.")],
             tasks=[("item", "create_new_age:basic_energiser"), ("item", "create_new_age:overcharged_iron", 4)],
             deps=["na_moteur"]),
        dict(key="na_reacteur", x=0, y=-6,
             title=("Le réacteur nucléaire", "Nuclear Reactor"),
             desc=[("Barres de réacteur, injecteur de combustible au thorium et évents de chaleur : il produit une "
                    "chaleur énorme, à évacuer vers un moteur Stirling ou une chaudière.",
                    "Reactor rods, a thorium fuel inserter and heat vents: it makes enormous heat, to send to a "
                    "Stirling engine or a boiler."),
                   ("Il émet des radiations : enferme-le entièrement dans du boîtier ou du verre de réacteur. Sans "
                    "consommateur de chaleur, il fond.",
                    "It gives off radiation: enclose it fully in reactor casing or glass. With nothing using its "
                    "heat, it melts down.")],
             tasks=[("item", "create_new_age:reactor_rod", 4), ("item", "create_new_age:reactor_fuel_acceptor")],
             deps=["na_bobine", "crafteur"],
             optional=True),
        # --- Create: Enchantment Industry -----------------------------------------
        dict(key="cei_meule", x=14, y=-6,
             title=("Meule mécanique", "Mechanical Grindstone"),
             desc=[("&6Enchantment Industry&r transforme l'expérience en liquide. Pose une meule mécanique sur un "
                    "égouttoir : elle broie les pépites d'expérience en expérience liquide.",
                    "&6Enchantment Industry&r turns experience into a liquid. Put a mechanical grindstone on an item "
                    "drain: it grinds experience nuggets into liquid experience."),
                   ("Les roues de concassage et les déployeurs qui tuent des mobs lâchent ces pépites.",
                    "Crushing wheels and deployers that kill mobs drop those nuggets.")],
             tasks=[("item", "create_enchantment_industry:mechanical_grindstone")],
             deps=["bec"]),
        dict(key="cei_imprimante", x=16, y=-6,
             title=("L'imprimante", "Printer"),
             desc=[("Elle copie des livres écrits, des horaires de train, des adresses de colis... et des livres "
                    "enchantés, contre de l'expérience liquide.",
                    "It copies written books, train schedules, package addresses... and enchanted books, for liquid "
                    "experience."),
                   ("Place l'objet modèle dans son filtre et nourris-la du bon fluide.",
                    "Put the template item in its filter and feed it the right fluid.")],
             tasks=[("item", "create_enchantment_industry:printer")],
             deps=["cei_meule"]),
        dict(key="cei_enchanteur", x=18, y=-6, shape="diamond",
             title=("Enchanteur à blaze", "Blaze Enchanter"),
             desc=[("Un brûleur à blaze amélioré à la table de forgeron avec une table d'enchantement et un modèle "
                    "d'amélioration de blaze. Il enchante à la chaîne avec de l'expérience liquide.",
                    "A blaze burner upgraded at a smithing table with an enchanting table and a blaze upgrade "
                    "template. It enchants on an assembly line with liquid experience."),
                   ("Le premier modèle d'amélioration se trouve en explorant ; ensuite tu le dupliques avec des "
                    "bâtons de blaze et de la netherrack.",
                    "Find your first upgrade template while exploring; then duplicate it with blaze rods and "
                    "netherrack.")],
             tasks=[("item", "create_enchantment_industry:blaze_enchanter")],
             deps=["cei_meule", "blaze"],
             rewards=[("xp", 200)]),
        dict(key="cei_forgeur", x=20, y=-6,
             title=("Forgeur à blaze", "Blaze Forger"),
             desc=[("La version enclume : il fusionne les enchantements sans coût de réparation et peut extraire un "
                    "enchantement vers un modèle vierge.",
                    "The anvil version: it merges enchantments with no repair cost and can extract an enchantment "
                    "onto a blank template."),
                   ("Nourri d'un gâteau d'enchantement, il dépasse les niveaux normaux. Garde un paratonnerre à côté !",
                    "Fed a Cake o' Enchanting, it goes beyond normal levels. Keep a lightning rod nearby!")],
             tasks=[("item", "create_enchantment_industry:blaze_forger")],
             deps=["cei_enchanteur"],
             optional=True),
    ],
)
