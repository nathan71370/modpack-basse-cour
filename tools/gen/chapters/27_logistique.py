"""Onglet Tuyaux et réseaux : Pipez, LaserIO, XNet, Modular Routers, Entangled et Flux Networks."""

CHAPTER = dict(
    id="logistique",
    group="tech",
    title=("Tuyaux et réseaux", "Pipes and Networks"),
    subtitle=("Déplacer objets, fluides et énergie sans porter un seul coffre",
              "Move items, fluids and power without carrying a single chest"),
    icon="pipez:universal_pipe",
    quests=[
        dict(key="choisir", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le bon tuyau pour le bon travail", "The Right Pipe for the Job"),
             desc=[("Six mods, six façons de transporter. En bref : &6Pipez&r pour le simple et le pas cher, "
                    "&6LaserIO&r pour les blocs compacts sans tuyau visible, &6XNet&r pour une grande base pilotée "
                    "depuis un seul écran, &6Modular Routers&r pour tout ce qui n'est pas du transport (casser, "
                    "poser, aspirer), &6Entangled&r pour accéder à un coffre de loin, &6Flux Networks&r pour "
                    "l'énergie sans fil.",
                    "Six mods, six ways to move things. In short: &6Pipez&r for simple and cheap, &6LaserIO&r for "
                    "compact setups with no visible pipes, &6XNet&r for a big base driven from one screen, &6Modular "
                    "Routers&r for everything that isn't transport (breaking, placing, vacuuming), &6Entangled&r to "
                    "reach a chest from afar, &6Flux Networks&r for wireless power."),
                   ("Chaque branche dit quand préférer son mod. Rien n'empêche de les mélanger.",
                    "Each branch tells you when to pick its mod. Nothing stops you from mixing them.")],
             tasks=[("check", ("J'ai lu le tour d'horizon", "I read the overview"))],
             icon="pipez:universal_pipe",
             rewards=[("xp", 50), ("item", "pipez:item_pipe", 16)]),
        # ---------------------------------------------------------------- Pipez
        dict(key="pipez_objets", x=3, y=-6, shape="diamond",
             title=("Pipez : le tuyau à objets", "Pipez: The Item Pipe"),
             desc=[("&aQuand le préférer :&r dès le début, pour relier une machine à un coffre sans réfléchir. Fer, "
                    "redstone et droppers : c'est le tuyau le moins cher du pack.",
                    "&aWhen to pick it:&r right from the start, to link a machine to a chest without thinking. Iron, "
                    "redstone and droppers: it's the cheapest pipe in the pack."),
                   ("Un tuyau ne fait rien tant qu'aucune connexion n'est en &6extraction&r : avec la clé à tuyaux, "
                    "règle la connexion côté source pour qu'elle extraie. Les objets partent alors vers toutes les "
                    "autres connexions.",
                    "A pipe does nothing until a connection is set to &6extract&r: with the pipe wrench, set the "
                    "connection on the source side to extract. Items then go to every other connection.")],
             tasks=[("item", "pipez:item_pipe", 16), ("item", "pipez:wrench")],
             deps=["choisir"]),
        dict(key="pipez_fluides", x=5, y=-6,
             title=("Fluides et énergie", "Fluids and Power"),
             desc=[("Même principe pour les liquides et le FE. Les tuyaux de types différents ne se connectent pas "
                    "entre eux : tu peux les poser côte à côte.",
                    "Same principle for liquids and FE. Pipes of different types don't connect to each other: you can "
                    "lay them side by side."),
                   ("Le tuyau d'énergie n'a pas besoin d'extraction si le générateur pousse déjà son énergie.",
                    "The energy pipe doesn't need extraction if the generator already pushes its power out.")],
             tasks=[("item", "pipez:fluid_pipe", 8), ("item", "pipez:energy_pipe", 8)],
             deps=["pipez_objets"]),
        dict(key="pipez_gaz", x=7, y=-6,
             title=("Tuyau à gaz", "Gas Pipe"),
             desc=[("Il transporte les produits chimiques de Mekanism (oxygène, hydrogène, boues…).",
                    "It carries Mekanism's chemicals (oxygen, hydrogen, slurries…)."),
                   ("Bien plus simple que les tubes pressurisés pour une petite installation : une connexion en "
                    "extraction, et c'est parti.",
                    "Much simpler than pressurized tubes for a small setup: one connection on extract and off you "
                    "go.")],
             tasks=[("item", "pipez:gas_pipe", 8)],
             deps=["pipez_fluides"], optional=True),
        dict(key="pipez_universel", x=9, y=-6,
             title=("Le tuyau universel", "The Universal Pipe"),
             desc=[("Objets, fluides, énergie et gaz dans un seul tuyau. Chaque connexion se règle séparément pour "
                    "chaque type.",
                    "Items, fluids, power and gas in a single pipe. Each connection is set separately for each type."),
                   ("Idéal pour brancher une machine qui a tout besoin à la fois, avec un seul fil.",
                    "Ideal for hooking up a machine that needs everything at once, with a single line.")],
             tasks=[("item", "pipez:universal_pipe", 8)],
             deps=["pipez_fluides"]),
        dict(key="pipez_amelio", x=11, y=-6,
             title=("Améliorations de tuyau", "Pipe Upgrades"),
             desc=[("Une amélioration se glisse dans une connexion en extraction : elle augmente le débit et débloque "
                    "les réglages (mode de distribution, redstone, filtres).",
                    "An upgrade goes into an extracting connection: it raises throughput and unlocks settings "
                    "(distribution mode, redstone, filters)."),
                   ("Sans amélioration, la connexion envoie au plus proche d'abord. En « tourniquet », elle répartit "
                    "entre toutes les machines.",
                    "Without an upgrade, the connection sends to the nearest first. In \"round robin\" it spreads "
                    "items across every machine.")],
             tasks=[("item", "pipez:basic_upgrade"), ("item", "pipez:improved_upgrade")],
             deps=["pipez_objets"]),
        dict(key="pipez_ultime", x=13, y=-6,
             title=("Débit maximal", "Maximum Throughput"),
             desc=[("Les améliorations avancée puis ultime déplacent des piles entières très vite.",
                    "Advanced and then ultimate upgrades move whole stacks very fast."),
                   ("Ne les mets que là où ça compte (sortie d'un mineur, d'une ferme) : la plupart des connexions "
                    "s'en sortent très bien avec une amélioration de base.",
                    "Only put them where it matters (a miner or farm output): most connections do fine with a basic "
                    "upgrade.")],
             tasks=[("item", "pipez:advanced_upgrade"), ("item", "pipez:ultimate_upgrade")],
             deps=["pipez_amelio"], optional=True),
        dict(key="pipez_destination", x=11, y=-8,
             title=("Filtrer par destination", "Filter by Destination"),
             desc=[("L'outil de destination enregistre un bloc précis. Dans un filtre, il force les objets "
                    "correspondants à aller vers ce bloc-là, et pas ailleurs.",
                    "The destination tool records one specific block. In a filter, it forces matching items to go to "
                    "that block and nowhere else."),
                   ("La solution propre pour trier vers dix coffres avec un seul tuyau.",
                    "The clean way to sort into ten chests with a single pipe.")],
             tasks=[("item", "pipez:filter_destination_tool")],
             deps=["pipez_amelio"], optional=True),
        # ---------------------------------------------------------------- LaserIO
        dict(key="laser_puce", x=3, y=-3,
             title=("LaserIO : la puce logique", "LaserIO: The Logic Chip"),
             desc=[("&aQuand le préférer :&r pour des installations compactes, où des dizaines de machines se touchent "
                    "et où les tuyaux deviendraient un plat de spaghetti. Les nœuds se parlent par laser, sans fil "
                    "au sol.",
                    "&aWhen to pick it:&r for compact setups where dozens of machines touch each other and pipes "
                    "would turn into spaghetti. Nodes talk by laser, no lines on the floor."),
                   ("Tout commence par la puce logique : quartz, argile, or et redstone, puis un passage au four.",
                    "It all starts with the logic chip: quartz, clay, gold and redstone, then a trip to the furnace.")],
             tasks=[("item", "laserio:logic_chip", 8)],
             deps=["choisir"]),
        dict(key="laser_noeud", x=5, y=-3, shape="diamond",
             title=("Le nœud laser", "The Laser Node"),
             desc=[("Un nœud se pose contre une ou plusieurs machines. Chacune de ses six faces reçoit des "
                    "&6cartes&r qui disent quoi faire avec le bloc de ce côté.",
                    "A node goes against one or more machines. Each of its six sides takes &6cards&r saying what to "
                    "do with the block on that side."),
                   ("Un seul nœud au milieu de quatre machines suffit souvent à tout automatiser.",
                    "A single node in the middle of four machines is often enough to automate them all.")],
             tasks=[("item", "laserio:laser_node", 4)],
             deps=["laser_puce"],
             rewards=[("xp", 100)]),
        dict(key="laser_cle", x=7, y=-3,
             title=("Relier les nœuds", "Linking Nodes"),
             desc=[("La clé laser relie deux nœuds : clique sur l'un, puis sur l'autre. Un faisceau apparaît, et ils "
                    "forment maintenant un seul réseau.",
                    "The laser wrench links two nodes: click one, then the other. A beam appears, and they now form a "
                    "single network."),
                   ("La distance entre deux nœuds est limitée : place des nœuds relais pour aller plus loin.",
                    "Distance between two nodes is limited: add relay nodes to go further.")],
             tasks=[("item", "laserio:laser_wrench")],
             deps=["laser_noeud"]),
        dict(key="laser_carte", x=9, y=-3,
             title=("Cartes d'objets", "Item Cards"),
             desc=[("Une carte en mode &6extraction&r prend dans la machine, une carte en &6insertion&r y dépose. "
                    "Le mode &6stock&r garde une quantité précise en place.",
                    "A card in &6extract&r mode takes from the machine, a card in &6insert&r mode puts into it. "
                    "&6Stock&r mode keeps an exact amount in place."),
                   ("Les cartes ont un canal (une couleur) : une extraction n'envoie qu'aux insertions du même canal.",
                    "Cards have a channel (a color): an extract card only sends to insert cards on the same channel.")],
             tasks=[("item", "laserio:card_item", 4)],
             deps=["laser_cle"]),
        dict(key="laser_filtre", x=11, y=-3,
             title=("Filtres", "Filters"),
             desc=[("Un filtre glissé dans la carte limite ce qu'elle déplace : liste d'objets, tag, mod, ou "
                    "quantité.",
                    "A filter slid into a card limits what it moves: item list, tag, mod, or count."),
                   ("Le filtre par tag (« tous les minerais ») évite de devoir lister chaque objet un par un.",
                    "The tag filter (\"all ores\") saves you from listing every item one by one.")],
             tasks=[("item", "laserio:filter_basic"), ("item", "laserio:filter_tag")],
             deps=["laser_carte"]),
        dict(key="laser_types", x=13, y=-3,
             title=("Fluides, énergie, chimie", "Fluids, Power, Chemicals"),
             desc=[("D'autres cartes pour les fluides, le FE, la redstone et les produits chimiques de Mekanism. Un "
                    "seul réseau de nœuds peut tout transporter en même temps.",
                    "Other cards for fluids, FE, redstone and Mekanism chemicals. One node network can carry "
                    "everything at once."),
                   ("Le porte-cartes garde tes cartes prêtes dans l'inventaire ; le cloneur copie les réglages d'une "
                    "carte sur une autre.",
                    "The card holder keeps your cards ready in your inventory; the cloner copies one card's settings "
                    "onto another.")],
             tasks=[("item", "laserio:card_fluid"), ("item", "laserio:card_energy")],
             deps=["laser_carte"]),
        dict(key="laser_overclock", x=15, y=-3,
             title=("Surcadençage", "Overclocking"),
             desc=[("Le surcadenceur de carte augmente la quantité déplacée à chaque passage ; le surcadenceur de "
                    "nœud accélère le nœud entier.",
                    "The card overclocker raises how much moves each pass; the node overclocker speeds up the whole "
                    "node.")],
             tasks=[("item", "laserio:overclocker_card", 2)],
             deps=["laser_types"], optional=True),
        # ---------------------------------------------------------------- XNet
        dict(key="xnet_controleur", x=3, y=0, shape="diamond",
             title=("XNet : le contrôleur", "XNet: The Controller"),
             desc=[("&aQuand le préférer :&r pour une grande base où tu veux tout régler depuis un seul écran. Les "
                    "câbles sont fins, ne transportent rien eux-mêmes, et toute la logique vit dans le contrôleur.",
                    "&aWhen to pick it:&r for a big base you want to control from one screen. Cables are thin, carry "
                    "nothing themselves, and all the logic lives in the controller."),
                   ("Il demande un cadre de machine de RFTools et un peu d'énergie pour fonctionner.",
                    "It needs an RFTools machine frame and a little power to run.")],
             tasks=[("item", "rftoolsbase:machine_frame"), ("item", "xnet:controller")],
             deps=["choisir"],
             rewards=[("xp", 100)]),
        dict(key="xnet_cables", x=5, y=0,
             title=("Câbles et connecteurs", "Cables and Connectors"),
             desc=[("Les câbles relient le contrôleur aux &6connecteurs&r, qui se posent contre les machines. Chaque "
                    "connecteur apparaît alors dans l'interface du contrôleur.",
                    "Cables link the controller to &6connectors&r, which go against machines. Each connector then "
                    "shows up in the controller's interface."),
                   ("Les couleurs (rouge, vert, bleu, jaune) séparent les réseaux qui se croisent.",
                    "Colors (red, green, blue, yellow) keep crossing networks apart.")],
             tasks=[("item", "xnet:netcable_red", 16), ("item", "xnet:connector_red", 4)],
             deps=["xnet_controleur"]),
        dict(key="xnet_canaux", x=7, y=0, shape="hexagon",
             title=("Les canaux", "Channels"),
             desc=[("Le contrôleur a plusieurs canaux. Donne un type à chacun (objets, fluides, énergie, logique), "
                    "puis règle pour chaque connecteur s'il insère ou extrait, avec quelle priorité et quels "
                    "filtres.",
                    "The controller has several channels. Give each one a type (items, fluids, energy, logic), then "
                    "set for each connector whether it inserts or extracts, with what priority and filters."),
                   ("Le canal logique lit des capteurs et pilote les autres canaux : coupe le transport quand un "
                    "coffre est plein, par exemple.",
                    "The logic channel reads sensors and drives the other channels: stop transport when a chest is "
                    "full, for example.")],
             tasks=[("check", ("J'ai réglé un canal d'objets dans le contrôleur", "I set up an item channel in the controller"))],
             icon="xnet:controller",
             deps=["xnet_cables"]),
        dict(key="xnet_avance", x=9, y=0,
             title=("Connecteurs avancés", "Advanced Connectors"),
             desc=[("Un connecteur avancé accède à toutes les faces de la machine (utile quand l'entrée et la sortie "
                    "sont sur des côtés différents) et déplace les objets plus vite.",
                    "An advanced connector reaches every side of the machine (useful when input and output are on "
                    "different sides) and moves items faster."),
                   ("Un connecteur normal se transforme en avancé avec une amélioration de connecteur.",
                    "A normal connector becomes advanced with a connector upgrade.")],
             tasks=[("item", "xnet:advanced_connector_red", 2)],
             deps=["xnet_canaux"]),
        dict(key="xnet_routeur", x=11, y=0,
             title=("Le routeur", "The Router"),
             desc=[("Un contrôleur n'a qu'un nombre limité de canaux. Le routeur partage des canaux « publics » "
                    "entre plusieurs contrôleurs, via ses propres câbles de routage.",
                    "A controller has a limited number of channels. The router shares \"public\" channels between "
                    "several controllers, through its own routing cables."),
                   ("Donne un nom à un canal dans le contrôleur et coche « public » pour qu'il traverse le routeur.",
                    "Name a channel in the controller and tick \"public\" so it crosses the router.")],
             tasks=[("item", "xnet:router"), ("item", "xnet:netcable_routing", 8), ("item", "xnet:connector_routing", 2)],
             deps=["xnet_avance"]),
        dict(key="xnet_sansfil", x=13, y=0,
             title=("Routeur sans fil", "Wireless Router"),
             desc=[("Deux routeurs sans fil, chacun avec une base d'antenne et une antenne au-dessus, relient deux "
                    "parties de la base sans câble.",
                    "Two wireless routers, each with an antenna base and an antenna on top, join two parts of the "
                    "base with no cable."),
                   ("La parabole porte encore plus loin, au prix d'une forte consommation.",
                    "The dish reaches even further, at the cost of heavy power use.")],
             tasks=[("item", "xnet:wireless_router"), ("item", "xnet:antenna_base"), ("item", "xnet:antenna")],
             deps=["xnet_routeur"], optional=True),
        # ---------------------------------------------------------------- Modular Routers
        dict(key="mr_routeur", x=3, y=3, shape="diamond",
             title=("Modular Routers : le routeur", "Modular Routers: The Router"),
             desc=[("&aQuand le préférer :&r pour faire des choses qu'un tuyau ne sait pas faire : casser et poser "
                    "des blocs, aspirer les objets au sol, cliquer comme un joueur, envoyer à distance. Un routeur "
                    "fait ce que disent les &6modules&r glissés dedans.",
                    "&aWhen to pick it:&r to do things a pipe can't: break and place blocks, vacuum items off the "
                    "ground, click like a player, send at a distance. A router does whatever the &6modules&r inside "
                    "it say."),
                   ("Un routeur prend les objets dans son propre emplacement tampon : place-le contre ce qu'il doit "
                    "vider ou remplir.",
                    "A router works through its own buffer slot: place it against whatever it should empty or "
                    "fill.")],
             tasks=[("item", "modularrouters:modular_router"), ("item", "modularrouters:blank_module", 4)],
             deps=["choisir"],
             rewards=[("xp", 100)]),
        dict(key="mr_envoi", x=5, y=3,
             title=("Envoyer", "Sending"),
             desc=[("Le module d'envoi I pousse le contenu du tampon vers l'inventaire en face, à quelques blocs. Le "
                    "II envoie vers un inventaire choisi (clic droit dessus avec le module), le III n'importe où, même "
                    "dans une autre dimension.",
                    "Sender Module I pushes the buffer contents into the inventory in front, a few blocks away. "
                    "Module II sends to a chosen inventory (right-click it with the module), Module III anywhere, even "
                    "another dimension.")],
             tasks=[("item", "modularrouters:sender_module_1")],
             deps=["mr_routeur"]),
        dict(key="mr_tirer", x=7, y=3,
             title=("Tirer", "Pulling"),
             desc=[("Le module d'extraction prend les objets dans l'inventaire voisin et les met dans le tampon. Avec "
                    "un module d'envoi dans le même routeur, tu as un tuyau complet en un bloc.",
                    "The puller module takes items out of the neighboring inventory into the buffer. With a sender "
                    "module in the same router, you have a complete pipe in one block.")],
             tasks=[("item", "modularrouters:puller_module_1")],
             deps=["mr_envoi"]),
        dict(key="mr_amelio", x=9, y=3,
             title=("Vitesse et quantité", "Speed and Stack"),
             desc=[("Les améliorations se mettent dans le routeur lui-même : vitesse (il agit plus souvent), "
                    "quantité (il déplace plus d'objets à la fois).",
                    "Upgrades go into the router itself: speed (it acts more often), stack (it moves more items at "
                    "once)."),
                   ("Les augmentations, elles, se glissent dans un module pour le modifier (portée, filtre en "
                    "tourniquet, contrôle par redstone…).",
                    "Augments, on the other hand, go into a module to change it (range, round-robin, redstone "
                    "control…).")],
             tasks=[("item", "modularrouters:speed_upgrade", 2), ("item", "modularrouters:stack_upgrade")],
             deps=["mr_tirer"]),
        dict(key="mr_filtres", x=11, y=3,
             title=("Filtres de module", "Module Filters"),
             desc=[("Chaque module a ses emplacements de filtre. Le filtre en vrac prend toute une liste d'objets "
                    "d'un coup ; il existe aussi des filtres par tag, par mod et par expression.",
                    "Each module has its own filter slots. The bulk filter takes a whole item list at once; there are "
                    "also tag, mod and regex filters.")],
             tasks=[("item", "modularrouters:bulk_item_filter")],
             deps=["mr_amelio"], optional=True),
        dict(key="mr_blocs", x=13, y=3, shape="pentagon",
             title=("Casser et poser", "Breaking and Placing"),
             desc=[("Le module casseur casse le bloc en face et range ce qui tombe ; le module poseur pose un bloc du "
                    "tampon.",
                    "The breaker module breaks the block in front and keeps the drops; the placer module places a "
                    "block from the buffer."),
                   ("Un casseur face à un générateur de pierre, et tu as une carrière de cobblestone infinie.",
                    "A breaker facing a cobblestone generator, and you have an endless quarry.")],
             tasks=[("item", "modularrouters:breaker_module"), ("item", "modularrouters:placer_module")],
             deps=["mr_amelio"]),
        dict(key="mr_extrudeur", x=15, y=3,
             title=("L'extrudeur", "The Extruder"),
             desc=[("Il pose une ligne de blocs devant le routeur, puis la ravale quand le signal de redstone change. "
                    "Le roi des ponts et des portes secrètes.",
                    "It lays a line of blocks in front of the router, then pulls it back when the redstone signal "
                    "changes. King of bridges and secret doors.")],
             tasks=[("item", "modularrouters:extruder_module_1")],
             deps=["mr_blocs"], optional=True),
        dict(key="mr_aspirateur", x=13, y=5,
             title=("Aspirateur", "Vacuum"),
             desc=[("Le module aspirateur ramasse les objets au sol autour du routeur. Avec l'augmentation "
                    "d'expérience, il récupère aussi les orbes d'expérience.",
                    "The vacuum module picks up items on the ground around the router. With the XP augment, it also "
                    "collects experience orbs."),
                   ("Pose-le sous une ferme de créatures : plus rien ne traîne par terre.",
                    "Put it under a mob farm: nothing lies on the floor anymore.")],
             tasks=[("item", "modularrouters:vacuum_module")],
             deps=["mr_blocs"], optional=True),
        # ---------------------------------------------------------------- Entangled
        dict(key="entangled", x=3, y=6, shape="diamond",
             title=("Entangled : le bloc intriqué", "Entangled: The Entangled Block"),
             desc=[("&aQuand le préférer :&r quand une machine est loin (ou dans une autre dimension) et que tu veux "
                    "y brancher un tuyau comme si elle était à côté. Le bloc intriqué se comporte exactement comme le "
                    "bloc auquel il est lié : inventaire, fluides, énergie.",
                    "&aWhen to pick it:&r when a machine is far away (or in another dimension) and you want to pipe "
                    "into it as if it were next door. The entangled block behaves exactly like the block it's bound "
                    "to: inventory, fluids, power."),
                   ("Le bloc lié doit rester chargé pour que ça marche.",
                    "The bound block has to stay loaded for it to work.")],
             tasks=[("item", "entangled:block")],
             deps=["choisir"]),
        dict(key="entangled_lieur", x=5, y=6,
             title=("Le lieur", "The Binder"),
             desc=[("Clic droit avec le lieur sur le bloc cible (un coffre, une machine), puis sur le bloc intriqué : "
                    "les voilà liés.",
                    "Right-click the target block (a chest, a machine) with the binder, then the entangled block: "
                    "they're now bound."),
                   ("Un bloc intriqué collé à ton réseau de stockage, lié au coffre d'une base lointaine, et tu "
                    "piocheras dedans depuis chez toi.",
                    "An entangled block next to your storage network, bound to a chest at a far-off base, and you'll "
                    "pull from it from home.")],
             tasks=[("item", "entangled:item")],
             deps=["entangled"]),
        # ---------------------------------------------------------------- Flux Networks
        dict(key="flux_poudre", x=3, y=8, shape="diamond",
             title=("Flux Networks : la poudre de flux", "Flux Networks: Flux Dust"),
             desc=[("&aQuand le préférer :&r pour l'énergie, dès que les câbles deviennent pénibles. Flux Networks "
                    "envoie le FE sans fil, sans limite de distance, même entre dimensions.",
                    "&aWhen to pick it:&r for power, as soon as cables get annoying. Flux Networks sends FE "
                    "wirelessly, with no distance limit, even across dimensions."),
                   ("La poudre se fait dans le monde : pose de l'obsidienne sur de la &6bedrock&r, jette de la "
                    "redstone dessus, puis frappe l'obsidienne (clic gauche). La redstone se compresse en poudre de "
                    "flux.",
                    "The dust is made in the world: put obsidian on &6bedrock&r, drop redstone on top, then hit the "
                    "obsidian (left-click). The redstone compresses into flux dust.")],
             tasks=[("item", "fluxnetworks:flux_dust", 16)],
             deps=["choisir"],
             rewards=[("xp", 100)]),
        dict(key="flux_coeur", x=5, y=8,
             title=("Cœurs et blocs de flux", "Flux Cores and Blocks"),
             desc=[("Poudre de flux, obsidienne et œil de l'Ender donnent les cœurs ; le bloc de flux sert de base aux "
                    "appareils.",
                    "Flux dust, obsidian and an eye of ender make the cores; the flux block is the base of the "
                    "devices.")],
             tasks=[("item", "fluxnetworks:flux_core", 4), ("item", "fluxnetworks:flux_block", 2)],
             deps=["flux_poudre"]),
        dict(key="flux_prise", x=7, y=8, shape="hexagon",
             title=("Prise et point", "Plug and Point"),
             desc=[("La &6prise de flux&r reçoit l'énergie des générateurs voisins ; le &6point de flux&r la donne aux "
                    "machines voisines. Crée un réseau dans l'interface et mets-y les deux.",
                    "The &6flux plug&r takes power from neighboring generators; the &6flux point&r gives it to "
                    "neighboring machines. Create a network in the interface and add both."),
                   ("Chaque réseau a sa couleur et sa sécurité : en privé, tes amis ne peuvent pas s'y brancher sans "
                    "ton accord.",
                    "Each network has its color and security: set it private and your friends can't tap in without "
                    "your say-so.")],
             tasks=[("item", "fluxnetworks:flux_plug"), ("item", "fluxnetworks:flux_point")],
             deps=["flux_coeur"],
             rewards=[("xp", 150)]),
        dict(key="flux_stockage", x=9, y=8,
             title=("Stockage de flux", "Flux Storage"),
             desc=[("Une batterie branchée directement sur le réseau sans fil. Elle lisse les pics : les machines "
                    "puisent dedans quand les générateurs ne suivent plus.",
                    "A battery plugged straight into the wireless network. It smooths spikes: machines draw from it "
                    "when generators can't keep up."),
                   ("Les versions herculéenne et gargantuesque stockent énormément plus.",
                    "The herculean and gargantuan versions hold vastly more.")],
             tasks=[("item", "fluxnetworks:basic_flux_storage")],
             deps=["flux_prise"]),
        dict(key="flux_controleur", x=11, y=8,
             title=("Recharge sans fil", "Wireless Charging"),
             desc=[("Le contrôleur de flux recharge les objets électriques de ton inventaire et de ton armure, où "
                    "que tu sois, tant que tu es lié à son réseau.",
                    "The flux controller recharges the powered items in your inventory and armor wherever you are, as "
                    "long as you're linked to its network."),
                   ("Parfait avec la MekaSuit ou un jetpack : tu ne tombes plus jamais en panne.",
                    "Perfect with the MekaSuit or a jetpack: you'll never run dry again.")],
             tasks=[("item", "fluxnetworks:flux_controller")],
             deps=["flux_stockage"]),
        dict(key="flux_configurateur", x=9, y=10,
             title=("Configurateur de flux", "Flux Configurator"),
             desc=[("Il copie les réglages d'un appareil (réseau, priorité, limite) et les colle sur un autre. "
                    "Précieux quand tu poses vingt points de flux.",
                    "It copies a device's settings (network, priority, limit) and pastes them onto another. Precious "
                    "when you place twenty flux points.")],
             tasks=[("item", "fluxnetworks:flux_configurator")],
             deps=["flux_prise"], optional=True),
    ],
)
