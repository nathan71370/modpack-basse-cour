"""Onglet Integrated Dynamics (avec Integrated Tunnels, Integrated Terminals et Integrated Crafting)."""

CHAPTER = dict(
    id="integrateddynamics",
    group="tech",
    title=("Integrated Dynamics", "Integrated Dynamics"),
    subtitle=("Programmer sa base avec des cartes", "Programming your base with cards"),
    icon="integrateddynamics:logic_programmer",
    quests=[
        # ---------------------------------------------------------------- le menril
        dict(key="menril", x=0, y=0, shape="hexagon", size=1.5,
             title=("L'arbre de menril", "The Menril Tree"),
             desc=[("Tout le mod pousse sur un arbre : le &bmenril&r, au tronc gris-bleu. On en trouve un peu partout "
                    "dans l'Overworld, et en forêts entières dans le biome froid de Meneglin.",
                    "The whole mod grows on a tree: &bmenril&r, with a blue-grey trunk. It appears here and there in "
                    "the Overworld, and as whole forests in the cold Meneglin biome."),
                   ("Ramasse des pousses pour en replanter près de ta base : tu vas consommer beaucoup de bûches.",
                    "Grab saplings to replant near your base: you'll go through a lot of logs.")],
             tasks=[("item", "integrateddynamics:menril_log", 16)],
             rewards=[("xp", 50), ("item", "integrateddynamics:menril_sapling", 4)]),
        dict(key="guide", x=0, y=-2,
             title=("Le manuel du mod", "The Mod's Manual"),
             desc=[("« On the Dynamics of Integration » est le manuel en jeu, avec des tutoriels qui se valident "
                    "tout seuls.",
                    "\"On the Dynamics of Integration\" is the in-game manual, with tutorials that check themselves "
                    "off."),
                   ("Integrated Dynamics ne ressemble à aucun autre mod : garde-le sous la main, surtout pour la "
                    "liste des opérateurs.",
                    "Integrated Dynamics is like no other mod: keep it handy, especially for the list of operators.")],
             tasks=[("item", "integrateddynamics:on_the_dynamics_of_integration")],
             deps=["menril"], optional=True),
        dict(key="pressoir", x=2, y=0,
             title=("Le pressoir", "The Squeezer"),
             desc=[("Pose une bûche de menril dessus et saute dessus : elle rend de la &brésine de menril&r. Une "
                    "impulsion de redstone remet le pressoir à zéro.",
                    "Put a menril log on it and jump on it: it gives &bmenril resin&r. A redstone pulse resets the "
                    "squeezer."),
                   ("Le liquide doit partir vers un réservoir ou un bassin de séchage voisin, sinon le pressoir reste "
                    "plein.",
                    "The liquid has to flow into a neighboring tank or drying basin, or the squeezer stays full.")],
             tasks=[("item", "integrateddynamics:squeezer")],
             deps=["menril"]),
        dict(key="sechage", x=4, y=0, shape="diamond",
             title=("Le bassin de séchage", "The Drying Basin"),
             desc=[("La résine qui sèche dans le bassin se solidifie en &bbloc de menril cristallisé&r, le matériau de "
                    "base de tout le mod.",
                    "Resin drying in the basin hardens into a &bcrystallized menril block&r, the base material of the "
                    "whole mod."),
                   ("Un bloc se casse en 9 morceaux à l'établi. Le bassin sèche aussi d'autres choses, comme le verre "
                    "de menril des terminaux.",
                    "A block breaks into 9 chunks at the crafting table. The basin dries other things too, like the "
                    "menril glass for terminals.")],
             tasks=[("item", "integrateddynamics:drying_basin"), ("item", "integrateddynamics:crystalized_menril_block", 4)],
             deps=["pressoir"],
             rewards=[("xp", 100)]),
        dict(key="cle", x=4, y=-2,
             title=("La clé", "The Wrench"),
             desc=[("Elle tourne les blocs et démonte proprement câbles et parties (shift + clic droit).",
                    "It rotates blocks and cleanly removes cables and parts (shift + right-click).")],
             tasks=[("item", "integrateddynamics:wrench")],
             deps=["sechage"]),
        dict(key="cable", x=6, y=0,
             title=("Câbles logiques", "Logic Cables"),
             desc=[("Morceaux de menril, bâtons et redstone. Les câbles relient tout le réseau ; les « parties » "
                    "(lecteurs, écrivains, interfaces) se posent sur leurs côtés.",
                    "Menril chunks, sticks and redstone. Cables link the whole network; \"parts\" (readers, writers, "
                    "interfaces) go on their sides."),
                   ("Un câble n'est pas un tuyau : il ne transporte rien tout seul. C'est Integrated Tunnels qui "
                    "déplace les objets.",
                    "A cable isn't a pipe: it carries nothing by itself. Integrated Tunnels is what moves items.")],
             tasks=[("item", "integrateddynamics:cable", 16)],
             deps=["sechage"]),
        dict(key="variables", x=6, y=-2,
             title=("Cartes de variable", "Variable Cards"),
             desc=[("Une carte de variable est vide au départ. Un lecteur ou le programmeur y écrit une valeur : un "
                    "nombre, un objet, un texte, une liste, une opération…",
                    "A variable card starts empty. A reader or the programmer writes a value on it: a number, an item, "
                    "a text, a list, an operation…"),
                   ("Les transformateurs d'entrée et de sortie entrent dans la recette de presque toutes les parties.",
                    "Input and output transformers go into the recipe of almost every part.")],
             tasks=[("item", "integrateddynamics:variable", 16),
                    ("item", "integrateddynamics:variable_transformer_input"),
                    ("item", "integrateddynamics:variable_transformer_output")],
             deps=["sechage"]),
        dict(key="programmeur", x=8, y=0, shape="gear", size=1.5,
             title=("Le programmeur logique", "The Logic Programmer"),
             desc=[("Le cœur du mod : il crée des valeurs fixes (un nombre, un objet) et des &6opérateurs&r qui "
                    "combinent d'autres variables (additionner, comparer, filtrer une liste…).",
                    "The heart of the mod: it creates fixed values (a number, an item) and &6operators&r that combine "
                    "other variables (add, compare, filter a list…)."),
                   ("Un bloc de menril cristallisé et un établi suffisent. Il en existe une version portable, bien "
                    "pratique sur le terrain.",
                    "A crystallized menril block and a crafting table are enough. A portable version exists, very "
                    "handy in the field.")],
             tasks=[("item", "integrateddynamics:logic_programmer")],
             deps=["cable", "variables"],
             rewards=[("xp", 150)]),
        # ---------------------------------------------------------------- énergie
        dict(key="batterie", x=4, y=-4,
             title=("Batterie", "Energy Battery"),
             desc=[("Elle stocke de l'énergie pour le réseau. Branchée au câble, elle alimente les parties qui en "
                    "consomment.",
                    "It stores power for the network. Connected to the cable, it powers the parts that use energy."),
                   ("Recraftée avec d'autres batteries, elle gagne en capacité.",
                    "Crafted together with other batteries, it gains capacity.")],
             tasks=[("item", "integrateddynamics:energy_battery")],
             deps=["sechage"]),
        dict(key="generateur", x=6, y=-4,
             title=("Générateur à charbon", "Coal Generator"),
             desc=[("Une batterie et un four : un petit générateur pour démarrer. N'importe quelle source FE du pack "
                    "fait aussi l'affaire.",
                    "A battery and a furnace: a small starter generator. Any FE source in the pack works too.")],
             tasks=[("item", "integrateddynamics:coal_generator")],
             deps=["batterie"], optional=True),
        dict(key="mecanique", x=8, y=-4,
             title=("Pressoir et bassin mécaniques", "Mechanical Squeezer and Basin"),
             desc=[("Les mêmes machines, mais électriques et automatisables : plus besoin de sauter.",
                    "The same machines, but powered and automatable: no more jumping."),
                   ("Avec une ferme de menril, elles fournissent du menril cristallisé à volonté.",
                    "With a menril farm they supply crystallized menril at will.")],
             tasks=[("item", "integrateddynamics:mechanical_squeezer"),
                    ("item", "integrateddynamics:mechanical_drying_basin")],
             deps=["generateur"]),
        # ---------------------------------------------------------------- lire, afficher, agir
        dict(key="lecteur", x=10, y=0, shape="hexagon",
             title=("Lire un inventaire", "Reading an Inventory"),
             desc=[("Le &6lecteur d'inventaire&r posé contre un coffre expose des « aspects » : nombre d'objets, "
                    "emplacements libres, coffre plein ou non…",
                    "The &6inventory reader&r placed against a chest exposes \"aspects\": item count, free slots, "
                    "chest full or not…"),
                   ("Glisse une carte vide à côté d'un aspect pour l'enregistrer : la carte suit maintenant la valeur "
                    "en direct.",
                    "Slide an empty card next to an aspect to record it: the card now follows the value live.")],
             tasks=[("item", "integrateddynamics:part_inventory_reader")],
             deps=["programmeur"]),
        dict(key="affichage", x=12, y=0,
             title=("Panneau d'affichage", "Display Panel"),
             desc=[("Il affiche la valeur d'une carte : le nombre de lingots en stock, l'énergie restante, un "
                    "texte…",
                    "It shows a card's value: ingots in stock, energy left, a text…"),
                   ("Ton premier tableau de bord : un lecteur, une carte, un panneau.",
                    "Your first dashboard: a reader, a card, a panel.")],
             tasks=[("item", "integrateddynamics:part_display_panel")],
             deps=["lecteur"]),
        dict(key="redstone", x=12, y=-2,
             title=("Écrivain de redstone", "Redstone Writer"),
             desc=[("Les écrivains agissent sur le monde. Celui-ci émet un signal de redstone selon une carte "
                    "booléenne (vrai ou faux).",
                    "Writers act on the world. This one emits a redstone signal according to a boolean card (true or "
                    "false)."),
                   ("Exemple : le programmeur compare « nombre de charbons » à 64, et l'écrivain allume une machine "
                    "quand le stock baisse.",
                    "Example: the programmer compares \"coal count\" to 64, and the writer turns on a machine when "
                    "stock drops.")],
             tasks=[("item", "integrateddynamics:part_redstone_writer"),
                    ("item", "integrateddynamics:part_redstone_reader")],
             deps=["lecteur"]),
        dict(key="operateurs", x=14, y=-2, shape="diamond",
             title=("Ma première logique", "My First Logic"),
             desc=[("Dans le programmeur, crée un opérateur (par exemple « supérieur à ») et donne-lui deux cartes. "
                    "La nouvelle carte se met à jour toute seule.",
                    "In the programmer, create an operator (for example \"greater than\") and give it two cards. The "
                    "new card updates by itself."),
                   ("Les cartes qui en utilisent d'autres doivent pouvoir les trouver : range-les dans un magasin à "
                    "variables du même réseau.",
                    "Cards that use other cards must be able to find them: store them in a variable store on the "
                    "same network.")],
             tasks=[("check", ("J'ai programmé un opérateur qui combine deux cartes",
                               "I programmed an operator combining two cards"))],
             icon="integrateddynamics:logic_programmer",
             deps=["redstone", "magasin"],
             rewards=[("xp", 150)]),
        dict(key="magasin", x=14, y=0,
             title=("Magasin à variables", "Variable Store"),
             desc=[("Un coffre à cartes : toutes les cartes rangées dedans sont lisibles par le reste du réseau.",
                    "A card chest: every card stored inside can be read by the rest of the network."),
                   ("Étiquette tes cartes avec l'étiqueteuse pour t'y retrouver quand il y en a des dizaines.",
                    "Label your cards with the labeller to find your way when there are dozens.")],
             tasks=[("item", "integrateddynamics:variablestore")],
             deps=["affichage"]),
        dict(key="proxy", x=16, y=0,
             title=("Le proxy", "The Proxy"),
             desc=[("Il rend une carte disponible sous un nouvel identifiant : tu changes la carte dans le proxy, "
                    "et tout ce qui l'utilise suit.",
                    "It exposes a card under a new id: swap the card in the proxy and everything using it follows."),
                   ("Pratique pour régler un seuil à un seul endroit pour toute la base.",
                    "Handy to set a threshold in one single place for the whole base.")],
             tasks=[("item", "integrateddynamics:proxy")],
             deps=["magasin"], optional=True),
        dict(key="materialiseur", x=16, y=-2,
             title=("Matérialiseur", "Materializer"),
             desc=[("Il « fige » une carte dynamique en une carte fixe, qui garde la valeur du moment.",
                    "It \"freezes\" a dynamic card into a static one that keeps the current value."),
                   ("Utile pour noter un état (une liste d'objets, une position) et le comparer plus tard.",
                    "Useful to record a state (a list of items, a position) and compare it later.")],
             tasks=[("item", "integrateddynamics:materializer")],
             deps=["operateurs"], optional=True),
        dict(key="monde", x=12, y=2,
             title=("Lire le monde", "Reading the World"),
             desc=[("Le lecteur de monde voit l'heure, la météo, le bloc en face ; le lecteur d'entités compte les "
                    "créatures et les joueurs devant lui.",
                    "The world reader sees time, weather, the block in front; the entity reader counts creatures and "
                    "players in front of it."),
                   ("Exemple : une porte qui s'ouvre seule quand un ami s'approche.",
                    "Example: a door that opens by itself when a friend walks up.")],
             tasks=[("item", "integrateddynamics:part_world_reader"), ("item", "integrateddynamics:part_entity_reader")],
             deps=["lecteur"], optional=True),
        dict(key="chorus", x=6, y=2,
             title=("Chorus cristallisé", "Crystallized Chorus"),
             desc=[("Des fruits de chorus pressés donnent du chorus liquide, qui sèche en &dchorus cristallisé&r.",
                    "Squeezed chorus fruit gives liquid chorus, which dries into &dcrystallized chorus&r."),
                   ("Il faut donc un passage dans l'End. Il sert au directeur logique et aux interfaces d'artisanat "
                    "avancées.",
                    "So you'll need a trip to the End. It's used for the logic director and the advanced crafting "
                    "interfaces.")],
             tasks=[("item", "integrateddynamics:crystalized_chorus_chunk", 8)],
             deps=["sechage"]),
        dict(key="directeur", x=8, y=2,
             title=("Directeur logique", "Logic Director"),
             desc=[("Morceaux de menril et de chorus avec un diamant : un composant pour les parties qui agissent à "
                    "distance.",
                    "Menril and chorus chunks with a diamond: a component for parts that act at a distance."),
                   ("Il entre dans les connecteurs et les importateurs et exportateurs de blocs.",
                    "It goes into connectors and block importers and exporters.")],
             tasks=[("item", "integrateddynamics:logic_director")],
             deps=["chorus", "programmeur"]),
        dict(key="connecteur", x=8, y=4,
             title=("Relier deux réseaux à distance", "Linking Networks at a Distance"),
             desc=[("Deux connecteurs monodirectionnels qui se font face, sur la même ligne, relient deux réseaux "
                    "sans câble entre eux. La version omnidirectionnelle relie tous les connecteurs du même groupe, "
                    "même dans une autre dimension.",
                    "Two mono-directional connectors facing each other on the same line join two networks with no "
                    "cable between. The omni-directional version links every connector of the same group, even in "
                    "another dimension.")],
             tasks=[("item", "integrateddynamics:part_connector_mono_directional", 2)],
             deps=["directeur"], optional=True),
        # ---------------------------------------------------------------- Integrated Tunnels
        dict(key="interface", x=10, y=4,
             title=("Interface d'objets", "Item Interface"),
             desc=[("Integrated Tunnels commence ici : une &6interface&r posée sur un coffre ajoute son contenu au "
                    "réseau.",
                    "Integrated Tunnels starts here: an &6interface&r placed on a chest adds its contents to the "
                    "network."),
                   ("Toutes les interfaces d'un réseau forment un grand stock commun, dans lequel les "
                    "importateurs puisent et déposent.",
                    "All interfaces on a network form one big shared stock, which importers pull from and push into.")],
             tasks=[("item", "integratedtunnels:part_interface_item", 2)],
             deps=["programmeur"]),
        dict(key="tunnels", x=12, y=4, shape="hexagon",
             title=("Importer et exporter", "Import and Export"),
             desc=[("L'&6importateur&r tire les objets d'un inventaire vers le réseau, l'&6exportateur&r les pousse "
                    "vers un autre.",
                    "The &6importer&r pulls items from an inventory into the network, the &6exporter&r pushes them "
                    "into another one."),
                   ("Sans carte, ils déplacent tout. Avec une carte (un objet, une liste, un prédicat), ils ne "
                    "déplacent que ce qui correspond : c'est là que la logique devient du tri.",
                    "Without a card they move everything. With a card (an item, a list, a predicate) they only move "
                    "what matches: that's where logic turns into sorting.")],
             tasks=[("item", "integratedtunnels:part_importer_item"), ("item", "integratedtunnels:part_exporter_item")],
             deps=["interface"],
             rewards=[("xp", 150)]),
        dict(key="fluides", x=14, y=4,
             title=("Fluides et énergie", "Fluids and Energy"),
             desc=[("Mêmes parties, pour les fluides et le FE : interfaces, importateurs et exportateurs.",
                    "Same parts for fluids and FE: interfaces, importers and exporters."),
                   ("Un réseau d'énergie Integrated Tunnels se programme comme le reste : tu peux couper le courant "
                    "d'une machine quand son stock est plein.",
                    "An Integrated Tunnels energy network is programmed like the rest: you can cut a machine's power "
                    "when its stock is full.")],
             tasks=[("item", "integratedtunnels:part_importer_fluid"), ("item", "integratedtunnels:part_importer_energy")],
             deps=["tunnels"]),
        dict(key="blocs", x=16, y=4,
             title=("Casser et poser des blocs", "Breaking and Placing Blocks"),
             desc=[("L'importateur de blocs casse le bloc en face et le range dans le réseau ; l'exportateur de blocs "
                    "pose un bloc du réseau.",
                    "The block importer breaks the block in front and stores it in the network; the block exporter "
                    "places a block from the network."),
                   ("Avec une carte « est-ce mûr ? », tu as une ferme qui ne récolte que les plantes prêtes.",
                    "With an \"is it ripe?\" card, you get a farm that only harvests ready crops.")],
             tasks=[("item", "integratedtunnels:part_importer_world_block"),
                    ("item", "integratedtunnels:part_exporter_world_block")],
             deps=["tunnels", "directeur"]),
        dict(key="simulateur", x=18, y=4, shape="pentagon",
             title=("Simulateur de joueur", "Player Simulator"),
             desc=[("Il clique à ta place : utiliser un objet, actionner un bloc, attaquer…",
                    "It clicks for you: use an item, activate a block, attack…"),
                   ("La pièce la plus chère d'Integrated Tunnels, et la plus polyvalente. Combine-la avec un lecteur "
                    "d'entités pour une défense ou un abattoir automatiques.",
                    "The most expensive part of Integrated Tunnels, and the most versatile. Combine it with an entity "
                    "reader for automatic defense or mob grinding.")],
             tasks=[("item", "integratedtunnels:part_player_simulator")],
             deps=["blocs"], optional=True),
        # ---------------------------------------------------------------- Integrated Terminals
        dict(key="verre", x=10, y=6,
             title=("Verre de menril", "Menril Glass"),
             desc=[("Du verre séché avec de la résine de menril dans le bassin de séchage. Il sert aux terminaux.",
                    "Glass dried with menril resin in the drying basin. It's used for terminals.")],
             tasks=[("item", "integratedterminals:menril_glass", 4)],
             deps=["interface"]),
        dict(key="terminal", x=12, y=6, shape="square", size=1.5,
             title=("Le terminal de stockage", "The Storage Terminal"),
             desc=[("Integrated Terminals affiche tout le contenu des interfaces du réseau, objets, fluides et "
                    "énergie, dans un seul écran.",
                    "Integrated Terminals shows the contents of every interface on the network, items, fluids and "
                    "energy, on one screen."),
                   ("Pas de cellules ni de canaux : tes coffres restent tes coffres, le terminal ne fait que les "
                    "regrouper.",
                    "No cells, no channels: your chests stay your chests, the terminal only gathers them.")],
             tasks=[("item", "integratedterminals:part_terminal_storage")],
             deps=["verre", "tunnels"],
             rewards=[("xp", 150)]),
        dict(key="portable", x=14, y=6,
             title=("Terminal portable", "Portable Terminal"),
             desc=[("Le même terminal dans ta poche. Lie-le à un réseau en cliquant sur un terminal posé.",
                    "The same terminal in your pocket. Link it to a network by clicking a placed terminal."),
                   ("Avec un œil de l'Ender en amélioration, il fonctionne à distance.",
                    "Upgraded with an eye of ender, it works at a distance.")],
             tasks=[("item", "integratedterminals:terminal_storage_portable")],
             deps=["terminal"]),
        # ---------------------------------------------------------------- Integrated Crafting
        dict(key="artisanat", x=12, y=8, shape="gear",
             title=("Interface d'artisanat", "Crafting Interface"),
             desc=[("Integrated Crafting ajoute l'autocraft. L'interface d'artisanat se pose contre une machine et "
                    "reçoit des cartes de &6recette&r écrites au programmeur.",
                    "Integrated Crafting adds autocrafting. The crafting interface goes against a machine and takes "
                    "&6recipe&r cards written in the programmer."),
                   ("Contre un assembleur ou une machine, elle envoie les ingrédients ; le résultat doit revenir dans "
                    "le réseau par un importateur ou une interface.",
                    "Against an assembler or a machine it sends the ingredients; the result has to come back into the "
                    "network through an importer or an interface.")],
             tasks=[("item", "integratedcrafting:part_interface_crafting")],
             deps=["terminal"],
             rewards=[("xp", 150)]),
        dict(key="taches", x=14, y=8,
             title=("Terminal des tâches", "Crafting Job Terminal"),
             desc=[("Il liste les fabrications en cours et en attente, avec ce qui manque à chacune.",
                    "It lists the crafting jobs running and waiting, with what each one is missing."),
                   ("Depuis le terminal de stockage, l'onglet d'artisanat lance une commande ; ce terminal-ci montre "
                    "où elle en est.",
                    "The storage terminal's crafting tab starts an order; this terminal shows how it's going.")],
             tasks=[("item", "integratedterminals:part_terminal_crafting_job")],
             deps=["artisanat"]),
        dict(key="ecrivain", x=16, y=8, shape="diamond",
             title=("Stock toujours plein", "Always in Stock"),
             desc=[("L'&6écrivain d'artisanat&r lance une fabrication tout seul quand sa carte le demande.",
                    "The &6crafting writer&r starts a craft by itself whenever its card asks for it."),
                   ("Combine-le à un lecteur : « s'il reste moins de 64 lingots, fabriques-en ». Ta base se "
                    "réapprovisionne sans toi.",
                    "Combine it with a reader: \"if fewer than 64 ingots remain, make more\". Your base restocks "
                    "itself without you.")],
             tasks=[("item", "integratedcrafting:part_crafting_writer")],
             deps=["taches", "operateurs"],
             rewards=[("xp", 200)]),
    ],
)
