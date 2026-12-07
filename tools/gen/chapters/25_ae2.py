"""Onglet Applied Energistics 2 (avec ExtendedAE, Applied Mekanistics et AE2 Wireless Terminals)."""

CHAPTER = dict(
    id="ae2",
    group="tech",
    title=("Applied Energistics 2", "Applied Energistics 2"),
    subtitle=("Tout ton stock dans un seul terminal", "Your whole stock in a single terminal"),
    icon="ae2:controller",
    quests=[
        # ---------------------------------------------------------------- météorites et cristaux
        dict(key="meteorite", x=0, y=0, shape="hexagon", size=1.5,
             title=("Tombé du ciel", "Fallen from the Sky"),
             desc=[("Tout commence par une &6météorite&r : un cratère de pierre céleste, souvent à moitié enfoui, dans "
                    "l'Overworld. On en croise en explorant, en surface comme sous terre.",
                    "It all starts with a &6meteorite&r: a crater of sky stone, often half buried, in the Overworld. "
                    "You come across them while exploring, on the surface and underground."),
                   ("Creuse jusqu'au cœur : tu y trouveras un &6cube mystérieux&r et du quartz certus bourgeonnant. "
                    "Ramène aussi de la pierre céleste, elle sert pour le contrôleur.",
                    "Dig to the core: you'll find a &6mysterious cube&r and budding certus quartz. Bring back sky "
                    "stone too, it's needed for the controller."),
                   ("Pénurie de pierre céleste ? Une poule de pierre céleste existe au poulailler.",
                    "Short on sky stone? There is a sky stone chicken for the roost.")],
             tasks=[("item", "ae2:sky_stone_block", 16)],
             rewards=[("xp", 50), ("item", "ae2:sky_stone_block", 8)]),
        dict(key="certus", x=2, y=-2,
             title=("Quartz certus", "Certus Quartz"),
             desc=[("Le quartz certus pousse en grappes sur les blocs de quartz bourgeonnant. Casse seulement les "
                    "grappes adultes : les bourgeons cassés ne donnent rien.",
                    "Certus quartz grows in clusters on budding quartz blocks. Only break fully grown clusters: "
                    "broken buds give nothing."),
                   ("&cNe déplace pas&r le bloc bourgeonnant parfait (flawless) : une fois cassé, il perd un niveau "
                    "de qualité. Construis plutôt ta ferme autour de lui, sur place.",
                    "&cDon't move&r the flawless budding block: once broken it loses a quality level. Build your farm "
                    "around it, in place.")],
             tasks=[("item", "ae2:certus_quartz_crystal", 16)],
             deps=["meteorite"]),
        dict(key="chargeur", x=4, y=-2,
             title=("Le chargeur", "The Charger"),
             desc=[("Il charge le certus avec de l'énergie : le &6cristal de certus chargé&r est la clé du fluix. Il "
                    "se branche sur n'importe quelle source FE, ou se tourne à la manivelle au tout début.",
                    "It charges certus with power: the &6charged certus crystal&r is the key to fluix. It takes any FE "
                    "source, or a crank at the very start."),
                   ("Il fabrique aussi la boussole de météorite, qui pointe vers le cœur de la météorite la plus "
                    "proche.",
                    "It also makes the meteorite compass, which points to the core of the nearest meteorite.")],
             tasks=[("item", "ae2:charger"), ("item", "ae2:charged_certus_quartz_crystal", 4)],
             deps=["certus"]),
        dict(key="fluix", x=6, y=-2, shape="diamond",
             title=("Cristaux de fluix", "Fluix Crystals"),
             desc=[("Jette dans l'eau un cristal de certus chargé, de la redstone et du quartz du Nether : ils se "
                    "combinent en deux cristaux de &dfluix&r.",
                    "Throw a charged certus crystal, redstone and nether quartz into water: they combine into two "
                    "&dfluix&r crystals."),
                   ("Le fluix est partout : câbles, contrôleur, cellules. Une poule de fluix peut prendre le relais "
                    "quand tu en voudras par piles entières.",
                    "Fluix is everywhere: cables, controller, cells. A fluix chicken can take over when you want it "
                    "by the stack.")],
             tasks=[("item", "ae2:fluix_crystal", 16)],
             deps=["chargeur"],
             rewards=[("xp", 100)]),
        dict(key="accelerateur", x=8, y=-4,
             title=("Accélérateur de croissance", "Growth Accelerator"),
             desc=[("Posé contre un bloc bourgeonnant et alimenté, il fait pousser le quartz bien plus vite.",
                    "Placed against a budding block and powered, it makes quartz grow much faster."),
                   ("Entoure le bloc de plusieurs accélérateurs et ajoute un plan d'annihilation pour récolter seul "
                    "les grappes adultes : ta ferme de certus tourne sans toi.",
                    "Surround the block with several accelerators and add an annihilation plane to harvest grown "
                    "clusters on its own: your certus farm runs without you.")],
             tasks=[("item", "ae2:growth_accelerator")],
             deps=["fluix"], optional=True),
        dict(key="bourgeon", x=4, y=-4,
             title=("Refaire du bourgeonnant", "Making New Budding Quartz"),
             desc=[("Jette un bloc de quartz certus et un cristal chargé dans l'eau : il devient un bloc bourgeonnant "
                    "abîmé. Recommence avec d'autres cristaux pour remonter les niveaux.",
                    "Throw a certus quartz block and a charged crystal into water: it becomes a damaged budding block. "
                    "Repeat with more crystals to climb the quality levels."),
                   ("Les blocs imparfaits s'usent en produisant : prévois de les renouveler de temps en temps.",
                    "Imperfect blocks wear out as they produce: plan to renew them now and then.")],
             tasks=[("item", "ae2:flawed_budding_quartz")],
             deps=["chargeur"], optional=True),
        # ---------------------------------------------------------------- presses et processeurs
        dict(key="presses", x=2, y=0, shape="diamond",
             title=("Les quatre presses", "The Four Presses"),
             desc=[("Casse le &6cube mystérieux&r au centre de la météorite : il donne les presses de calcul, "
                    "d'ingénierie, de logique et de silicium.",
                    "Break the &6mysterious cube&r at the center of the meteorite: it gives the calculation, "
                    "engineering, logic and silicon presses."),
                   ("Il te faut les quatre. Une seule météorite ne suffit pas toujours, mais l'inscripteur sait "
                    "recopier une presse à partir d'un bloc de fer.",
                    "You need all four. One meteorite isn't always enough, but the inscriber can copy a press from an "
                    "iron block.")],
             tasks=[("item", "ae2:calculation_processor_press"), ("item", "ae2:engineering_processor_press"),
                    ("item", "ae2:logic_processor_press"), ("item", "ae2:silicon_press")],
             deps=["meteorite"],
             rewards=[("xp", 100)]),
        dict(key="inscripteur", x=4, y=0, shape="gear", size=1.5,
             title=("L'inscripteur", "The Inscriber"),
             desc=[("La machine à circuits d'AE2. Une presse en haut, la matière au milieu : il imprime les circuits, "
                    "puis les assemble en processeurs.",
                    "AE2's circuit machine. A press on top, the material in the middle: it prints circuits, then "
                    "assembles them into processors."),
                   ("Il broie aussi le certus en poudre. Prévois-en plusieurs, un par presse, pour ne pas changer "
                    "de presse toute la journée.",
                    "It also grinds certus into dust. Plan for several, one per press, so you don't swap presses all "
                    "day.")],
             tasks=[("item", "ae2:inscriber")],
             deps=["presses"],
             rewards=[("xp", 100)]),
        dict(key="silicium", x=4, y=2,
             title=("Silicium imprimé", "Printed Silicon"),
             desc=[("Fais cuire de la poudre de certus pour obtenir du silicium, puis presse-le avec la presse à "
                    "silicium.",
                    "Smelt certus dust into silicon, then press it with the silicon press."),
                   ("Chaque processeur consomme un silicium imprimé : c'est souvent lui qui manque.",
                    "Every processor uses one printed silicon: it's often what runs short.")],
             tasks=[("item", "ae2:printed_silicon", 8)],
             deps=["inscripteur"]),
        dict(key="processeurs", x=6, y=0, shape="hexagon", size=1.5,
             title=("Les trois processeurs", "The Three Processors"),
             desc=[("Circuit imprimé (or pour la logique, certus pour le calcul, diamant pour l'ingénierie) + "
                    "silicium imprimé + redstone dans l'inscripteur.",
                    "Printed circuit (gold for logic, certus for calculation, diamond for engineering) + printed "
                    "silicon + redstone in the inscriber."),
                   ("Ils sont dans quasiment chaque objet d'AE2. Ce sera la première chose à automatiser une fois "
                    "le réseau en place.",
                    "They are in almost every AE2 item. They'll be the first thing to automate once the network is "
                    "up.")],
             tasks=[("item", "ae2:logic_processor", 4), ("item", "ae2:calculation_processor", 4),
                    ("item", "ae2:engineering_processor", 4)],
             deps=["inscripteur", "silicium"],
             rewards=[("xp", 150)]),
        # ---------------------------------------------------------------- le réseau
        dict(key="cable", x=8, y=0,
             title=("Câbles de fluix", "Fluix Cables"),
             desc=[("Le câble de verre relie tout le réseau. Teins-le pour séparer deux réseaux côte à côte : deux "
                    "couleurs différentes ne se connectent pas.",
                    "Glass cable links the whole network. Dye it to keep two side-by-side networks apart: two "
                    "different colors don't connect."),
                   ("Le câble couvert est identique mais plus joli ; le câble intelligent montre les canaux qui y "
                    "passent.",
                    "Covered cable is the same but prettier; smart cable shows the channels running through it.")],
             tasks=[("item", "ae2:fluix_glass_cable", 16)],
             deps=["fluix", "processeurs"]),
        dict(key="accepteur", x=8, y=2,
             title=("Accepteur d'énergie", "Energy Acceptor"),
             desc=[("Le réseau AE2 tourne sur sa propre énergie (AE). L'accepteur convertit le FE de n'importe quel "
                    "générateur du pack.",
                    "The AE2 network runs on its own energy (AE). The acceptor converts FE from any generator in the "
                    "pack."),
                   ("Une &6cellule d'énergie&r à côté sert de tampon pour les pics de consommation.",
                    "An &6energy cell&r next to it acts as a buffer for consumption spikes.")],
             tasks=[("item", "ae2:energy_acceptor"), ("item", "ae2:energy_cell")],
             deps=["cable"]),
        dict(key="controleur", x=10, y=0, shape="diamond", size=2,
             title=("Le contrôleur ME", "The ME Controller"),
             desc=[("Le cerveau du réseau. &cDans ce pack, sa recette change&r : pierre céleste lisse, cristaux de "
                    "fluix et un &6module électrique&r de la filière (chapitre 3 de « La filière »).",
                    "The brain of the network. &cIn this pack its recipe changes&r: smooth sky stone, fluix crystals "
                    "and an &6Electrical Module&r from the line (chapter 3 of \"The Line\")."),
                   ("Sans contrôleur, un petit réseau « ad hoc » accepte 8 appareils au plus. Avec lui, chaque face "
                    "envoie 32 canaux. Plusieurs blocs de contrôleur collés forment un seul contrôleur plus grand.",
                    "Without a controller, a small \"ad hoc\" network takes 8 devices at most. With one, each face "
                    "sends out 32 channels. Several controller blocks stuck together form one bigger controller.")],
             tasks=[("item", "ae2:controller")],
             deps=["cable", "accepteur"],
             rewards=[("xp", 200)]),
        dict(key="lecteur", x=12, y=0, shape="square",
             title=("Le lecteur ME", "The ME Drive"),
             desc=[("Il accueille 10 cellules de stockage et les rend accessibles à tout le réseau.",
                    "It holds 10 storage cells and makes them available to the whole network."),
                   ("Un lecteur prend un seul canal, quel que soit le nombre de cellules : c'est le stockage le plus "
                    "économe.",
                    "A drive takes a single channel, however many cells it holds: it's the thriftiest storage.")],
             tasks=[("item", "ae2:drive")],
             deps=["controleur"]),
        dict(key="cellule1k", x=12, y=2,
             title=("Ta première cellule", "Your First Cell"),
             desc=[("Composant 1k + boîtier de cellule = cellule de stockage d'objets 1k. Elle stocke 63 sortes "
                    "d'objets au plus.",
                    "1k component + cell housing = 1k item storage cell. It holds 63 item types at most."),
                   ("Chaque nouvelle sorte coûte de la place : mieux vaut beaucoup d'un même objet que peu de "
                    "beaucoup d'objets.",
                    "Each new type costs space: lots of one item is better than a little of many.")],
             tasks=[("item", "ae2:item_storage_cell_1k", 2)],
             deps=["lecteur"]),
        dict(key="cellules", x=14, y=2,
             title=("Monter en capacité", "Scaling Up"),
             desc=[("Quatre composants 1k font un 4k, quatre 4k un 16k, et ainsi de suite jusqu'au 256k.",
                    "Four 1k components make a 4k, four 4k a 16k, and so on up to 256k."),
                   ("Une cellule vide se démonte avec shift + clic droit en l'air : tu récupères le boîtier et le "
                    "composant pour les recycler.",
                    "An empty cell comes apart with shift + right-click in the air: you get the housing and the "
                    "component back to recycle.")],
             tasks=[("item", "ae2:item_storage_cell_16k")],
             deps=["cellule1k"]),
        dict(key="fluides", x=12, y=4,
             title=("Stocker les fluides", "Storing Fluids"),
             desc=[("Même principe avec le boîtier de cellule à fluides : l'eau, la lave et les fluides des autres "
                    "mods entrent dans le réseau.",
                    "Same idea with the fluid cell housing: water, lava and other mods' fluids go into the network."),
                   ("Un seau vidé dans le terminal remplit la cellule ; un seau vide cliqué dessus la vide.",
                    "A bucket emptied into the terminal fills the cell; an empty bucket clicked on it drains it.")],
             tasks=[("item", "ae2:fluid_storage_cell_1k")],
             deps=["cellule1k"]),
        dict(key="etabli_cellule", x=14, y=4,
             title=("Établi à cellules", "Cell Workbench"),
             desc=[("Il partitionne une cellule : elle n'accepte plus que les objets choisis. On y ajoute aussi des "
                    "cartes (inversion, flou, vide).",
                    "It partitions a cell: it then only accepts the chosen items. You can also add cards (inverter, "
                    "fuzzy, void)."),
                   ("Une cellule réservée à la cobblestone avec une carte de vide, et tu ne seras plus jamais "
                    "envahi.",
                    "A cell reserved for cobblestone with a void card, and you'll never be flooded again.")],
             tasks=[("item", "ae2:cell_workbench")],
             deps=["cellule1k"]),
        dict(key="chimique", x=16, y=4,
             title=("Gaz de Mekanism dans le réseau", "Mekanism Gases in the Network"),
             desc=[("Applied Mekanistics ajoute les &6cellules chimiques&r : oxygène, hydrogène, boues… tout se range "
                    "dans le réseau ME.",
                    "Applied Mekanistics adds &6chemical cells&r: oxygen, hydrogen, slurries… everything goes into the "
                    "ME network."),
                   ("Le boîtier se fait avec de l'osmium. Les bus et interfaces d'AE2 savent alors importer et "
                    "exporter les produits chimiques vers les machines de Mekanism.",
                    "The housing is made with osmium. AE2's buses and interfaces can then import and export chemicals "
                    "to Mekanism machines.")],
             tasks=[("item", "appmek:chemical_storage_cell_1k")],
             deps=["fluides"], optional=True),
        dict(key="terminal", x=12, y=-2,
             title=("Le terminal ME", "The ME Terminal"),
             desc=[("L'écran qui affiche tout le stock du réseau. Pose-le sur un câble et regarde l'inventaire de "
                    "toute ta base.",
                    "The screen that shows the network's whole stock. Put it on a cable and see the inventory of your "
                    "whole base."),
                   ("La barre de recherche peut se synchroniser avec celle de JEI : pratique pour trouver un objet et sa "
                    "recette d'un coup.",
                    "The search bar can sync with JEI's: handy to find an item and its recipe in one go.")],
             tasks=[("item", "ae2:terminal")],
             deps=["controleur"],
             rewards=[("xp", 100)]),
        dict(key="terminal_craft", x=14, y=-2,
             title=("Terminal d'artisanat", "Crafting Terminal"),
             desc=[("Le terminal avec une grille d'artisanat qui puise directement dans le réseau.",
                    "The terminal with a crafting grid that pulls straight from the network."),
                   ("Le bouton « + » de JEI remplit la grille tout seul : plus besoin de vider tes coffres.",
                    "JEI's \"+\" button fills the grid for you: no more emptying chests.")],
             tasks=[("item", "ae2:crafting_terminal")],
             deps=["terminal"]),
        dict(key="sans_fil", x=16, y=-2,
             title=("Accès sans fil", "Wireless Access"),
             desc=[("Un &6point d'accès sans fil&r branché au réseau, et le terminal sans fil marche dans son rayon. "
                    "Les amplificateurs sans fil agrandissent ce rayon.",
                    "A &6wireless access point&r on the network, and the wireless terminal works within its range. "
                    "Wireless boosters extend that range."),
                   ("Lie le terminal au réseau en le posant dans le point d'accès, et recharge-le dans un chargeur.",
                    "Link the terminal by putting it in the access point, and recharge it in a charger.")],
             tasks=[("item", "ae2:wireless_access_point"), ("item", "ae2:wireless_crafting_terminal")],
             deps=["terminal_craft"]),
        dict(key="universel", x=18, y=-2,
             title=("Le terminal universel", "The Universal Terminal"),
             desc=[("AE2 Wireless Terminals fusionne les terminaux sans fil (artisanat, encodage, accès aux "
                    "modèles) en un seul objet : assemble-les deux par deux dans la grille.",
                    "AE2 Wireless Terminals merges the wireless terminals (crafting, encoding, pattern access) into a "
                    "single item: combine them two by two in the grid."),
                   ("Un raccourci clavier ouvre le terminal sans le tenir en main : configure-le dans les touches.",
                    "A key binding opens the terminal without holding it: set it in the controls.")],
             tasks=[("item", "ae2wtlib:wireless_universal_terminal")],
             deps=["sans_fil", "terminal_modeles"]),
        dict(key="aimant", x=20, y=-2,
             title=("Carte aimant", "Magnet Card"),
             desc=[("Glissée dans le terminal sans fil, elle attire les objets autour de toi et peut les envoyer "
                    "directement dans le réseau.",
                    "Slid into the wireless terminal, it pulls in nearby items and can send them straight into the "
                    "network."),
                   ("Change de mode avec sa touche dédiée : ramassage vers l'inventaire, vers le réseau, ou coupé.",
                    "Switch modes with its own key: pickup to inventory, to the network, or off.")],
             tasks=[("item", "ae2wtlib:magnet_card")],
             deps=["universel"], optional=True),
        # ---------------------------------------------------------------- bus et automatisation simple
        dict(key="bus_stockage", x=10, y=-4,
             title=("Bus de stockage", "Storage Bus"),
             desc=[("Posé sur un coffre (ou un tiroir, une barrique…), il rend son contenu visible et utilisable "
                    "dans le réseau, comme une cellule.",
                    "Placed on a chest (or a drawer, a barrel…), it makes its contents visible and usable in the "
                    "network, like a cell."),
                   ("Parfait pour brancher les gros stockages des autres mods. Avec une priorité plus haute, il "
                    "reçoit les objets avant les cellules.",
                    "Perfect for hooking up other mods' big storage. With a higher priority it receives items before "
                    "the cells.")],
             tasks=[("item", "ae2:storage_bus")],
             deps=["terminal"]),
        dict(key="bus_io", x=12, y=-4,
             title=("Bus d'import et d'export", "Import and Export Buses"),
             desc=[("L'&6import&r aspire le contenu d'une machine dans le réseau ; l'&6export&r pousse un objet "
                    "choisi vers une machine.",
                    "The &6import&r bus sucks a machine's contents into the network; the &6export&r bus pushes a "
                    "chosen item into a machine."),
                   ("Ensemble, ils alimentent un four ou un broyeur sans aucun coffre intermédiaire.",
                    "Together they feed a furnace or a crusher with no chest in between.")],
             tasks=[("item", "ae2:import_bus"), ("item", "ae2:export_bus")],
             deps=["bus_stockage"]),
        dict(key="emetteur", x=14, y=-4,
             title=("Émetteur de niveau", "Level Emitter"),
             desc=[("Il émet un signal de redstone selon la quantité d'un objet dans le réseau.",
                    "It emits a redstone signal depending on how much of an item the network holds."),
                   ("Avec une &6carte de redstone&r sur un bus d'export, tu n'exportes que quand le stock dépasse un "
                    "seuil : idéal pour ne pas vider tes réserves.",
                    "With a &6redstone card&r on an export bus, you only export when stock is above a threshold: "
                    "ideal so you never drain your reserves.")],
             tasks=[("item", "ae2:level_emitter"), ("item", "ae2:redstone_card")],
             deps=["bus_io"]),
        dict(key="cartes", x=16, y=-4,
             title=("Cartes d'amélioration", "Upgrade Cards"),
             desc=[("Accélération (vitesse), capacité (plus de filtres), flou (ignorer l'usure)… Chaque bus et "
                    "machine affiche les cartes qu'il accepte.",
                    "Acceleration (speed), capacity (more filters), fuzzy (ignore damage)… Each bus and machine shows "
                    "which cards it accepts."),
                   ("Quatre cartes d'accélération dans un inscripteur, et il va enfin à la vitesse de ton appétit en "
                    "processeurs.",
                    "Four acceleration cards in an inscriber, and it finally keeps up with your appetite for "
                    "processors.")],
             tasks=[("item", "ae2:speed_card", 4), ("item", "ae2:capacity_card")],
             deps=["emetteur"]),
        # ---------------------------------------------------------------- canaux
        dict(key="canaux", x=14, y=0, shape="pentagon",
             title=("Comprendre les canaux", "Understanding Channels"),
             desc=[("Chaque appareil (bus, terminal, interface) consomme un canal. Un câble normal en porte 8, un "
                    "câble &6dense&r 32.",
                    "Each device (bus, terminal, interface) uses one channel. A normal cable carries 8, a &6dense&r "
                    "cable 32."),
                   ("Règle de base : des câbles denses depuis le contrôleur, puis des câbles normaux vers des "
                    "groupes de 8 appareils au plus. Les câbles intelligents montrent où ça coince.",
                    "Basic rule: dense cables out of the controller, then normal cables to groups of at most 8 "
                    "devices. Smart cables show where things jam.")],
             tasks=[("item", "ae2:fluix_smart_cable", 8), ("item", "ae2:fluix_smart_dense_cable", 2)],
             deps=["lecteur", "terminal"]),
        # ---------------------------------------------------------------- autocraft
        dict(key="encodage", x=16, y=0,
             title=("Terminal d'encodage", "Pattern Encoding Terminal"),
             desc=[("Il écrit des &6modèles&r (patterns) sur des modèles vierges : une recette d'artisanat ou une "
                    "recette de machine (« traitement »).",
                    "It writes &6patterns&r onto blank patterns: a crafting recipe or a machine recipe "
                    "(\"processing\")."),
                   ("Avec JEI, clique sur le « + » d'une recette pour l'encoder d'un coup.",
                    "With JEI, click a recipe's \"+\" to encode it in one go.")],
             tasks=[("item", "ae2:pattern_encoding_terminal"), ("item", "ae2:blank_pattern", 8)],
             deps=["canaux", "terminal_craft"]),
        dict(key="assembleur", x=18, y=0,
             title=("Fournisseur et assembleur", "Provider and Assembler"),
             desc=[("Le &6fournisseur de modèles&r garde les modèles et envoie les ingrédients. Collé à un "
                    "&6assembleur moléculaire&r, il fabrique les recettes d'artisanat.",
                    "The &6pattern provider&r holds patterns and sends ingredients out. Stuck to a &6molecular "
                    "assembler&r, it makes crafting recipes."),
                   ("Un fournisseur peut entourer plusieurs assembleurs : ajoute-en pour que les gros lots aillent "
                    "plus vite.",
                    "One provider can feed several assemblers: add more so big batches go faster.")],
             tasks=[("item", "ae2:pattern_provider"), ("item", "ae2:molecular_assembler")],
             deps=["encodage"]),
        dict(key="cpu", x=20, y=0, shape="gear", size=1.5,
             title=("Le processeur d'artisanat", "The Crafting CPU"),
             desc=[("Un multibloc plein (cube ou pavé) d'unités d'artisanat, avec au moins un &6stockage "
                    "d'artisanat&r et des &6co-processeurs&r pour la vitesse.",
                    "A solid multiblock (cube or box) of crafting units, with at least one &6crafting storage&r and "
                    "&6co-processing units&r for speed."),
                   ("Maintenant, demande un objet dans le terminal avec un clic molette : le réseau fabrique toute "
                    "la chaîne tout seul. Construis plusieurs CPU pour lancer plusieurs commandes à la fois.",
                    "Now request an item in the terminal with a middle click: the network crafts the whole chain by "
                    "itself. Build several CPUs to run several orders at once.")],
             tasks=[("item", "ae2:crafting_unit", 4), ("item", "ae2:1k_crafting_storage"),
                    ("item", "ae2:crafting_accelerator")],
             deps=["assembleur"],
             rewards=[("xp", 300)]),
        dict(key="traitement", x=22, y=0,
             title=("Automatiser les machines", "Automating Machines"),
             desc=[("Un modèle de traitement dans un fournisseur collé à une machine (four, inscripteur, machine de "
                    "Mekanism…) : le fournisseur envoie les ingrédients, et le résultat doit revenir au réseau.",
                    "A processing pattern in a provider stuck to a machine (furnace, inscriber, Mekanism machine…): "
                    "the provider sends the ingredients, and the output must come back to the network."),
                   ("Le plus simple : la machine renvoie sa sortie dans le fournisseur, ou une interface récupère le "
                    "résultat. Commence par les processeurs !",
                    "Simplest way: the machine pushes its output back into the provider, or an interface collects the "
                    "result. Start with the processors!")],
             tasks=[("item", "ae2:processing_pattern"), ("item", "ae2:interface")],
             deps=["cpu"]),
        dict(key="terminal_modeles", x=20, y=2,
             title=("Terminal d'accès aux modèles", "Pattern Access Terminal"),
             desc=[("Il liste tous les fournisseurs du réseau et leurs modèles : tu en ajoutes ou en retires sans te "
                    "déplacer.",
                    "It lists every provider on the network and its patterns: add or remove them without walking "
                    "over."),
                   ("Nomme tes fournisseurs avec une enclume pour t'y retrouver.",
                    "Name your providers with an anvil to keep track.")],
             tasks=[("item", "ae2:pattern_access_terminal")],
             deps=["cpu"]),
        # ---------------------------------------------------------------- P2P, quantique, spatial
        dict(key="p2p", x=8, y=4,
             title=("Tunnels P2P", "P2P Tunnels"),
             desc=[("Un tunnel ME P2P fait passer 32 canaux dans un seul canal : pose une entrée et des sorties, et "
                    "relie-les avec la &6carte mémoire&r (shift + clic droit sur l'entrée, clic droit sur la sortie).",
                    "An ME P2P tunnel carries 32 channels through a single channel: place an input and outputs, then "
                    "link them with the &6memory card&r (shift + right-click the input, right-click the output)."),
                   ("Clic droit sur un tunnel avec un seau ou de la redstone le change en tunnel de fluide ou de "
                    "redstone. Il existe aussi des tunnels d'objets et d'énergie.",
                    "Right-clicking a tunnel with a bucket or redstone turns it into a fluid or redstone tunnel. "
                    "There are item and energy tunnels too.")],
             tasks=[("item", "ae2:me_p2p_tunnel", 2), ("item", "ae2:memory_card")],
             deps=["canaux"]),
        dict(key="singularite", x=12, y=6,
             title=("Singularités", "Singularities"),
             desc=[("Le &6condenseur de matière&r détruit tout ce qu'on lui donne ; avec un composant de 256k, il "
                    "en tire une singularité.",
                    "The &6matter condenser&r destroys whatever you feed it; with a large storage component and "
                    "set to singularity mode, it squeezes a singularity out of it."),
                   ("Jette ensuite la singularité et de la poudre d'ender dans une explosion (une mini-TNT d'AE2 "
                    "suffit) : tu obtiens une paire de singularités intriquées.",
                    "Then throw the singularity and ender dust into an explosion (an AE2 tiny TNT does it): you get a "
                    "pair of entangled singularities.")],
             tasks=[("item", "ae2:condenser"), ("item", "ae2:quantum_entangled_singularity", 2)],
             deps=["cellules", "p2p"]),
        dict(key="quantique", x=14, y=6, shape="diamond", size=1.5,
             title=("Le pont quantique", "The Quantum Bridge"),
             desc=[("Huit anneaux quantiques autour d'une liaison quantique, de chaque côté. Une singularité "
                    "intriquée dans chaque liaison, et les deux réseaux n'en font plus qu'un, même d'une dimension à "
                    "l'autre.",
                    "Eight quantum rings around a quantum link, on each side. One entangled singularity in each link, "
                    "and the two networks become one, even across dimensions."),
                   ("Les deux côtés doivent rester chargés et alimentés. Il transporte 32 canaux.",
                    "Both sides must stay loaded and powered. It carries 32 channels.")],
             tasks=[("item", "ae2:quantum_ring", 16), ("item", "ae2:quantum_link", 2)],
             deps=["singularite"],
             rewards=[("xp", 300)]),
        dict(key="carte_quantique", x=16, y=6,
             title=("Portée illimitée", "Unlimited Range"),
             desc=[("La carte de pont quantique d'AE2 Wireless Terminals, glissée dans ton terminal sans fil, le "
                    "relie au réseau par un pont quantique : plus de limite de portée.",
                    "AE2 Wireless Terminals' quantum bridge card, slid into your wireless terminal, connects it to "
                    "the network through a quantum bridge: no more range limit."),
                   ("Pratique pour piocher dans le stock de la base depuis le Nether ou une autre dimension.",
                    "Handy to dip into the base's stock from the Nether or another dimension.")],
             tasks=[("item", "ae2wtlib:quantum_bridge_card")],
             deps=["quantique", "universel"], optional=True),
        dict(key="spatial", x=10, y=8,
             title=("Stockage spatial", "Spatial Storage"),
             desc=[("Des &6pylônes spatiaux&r délimitent une zone, le &6port d'E/S spatial&r l'aspire dans une cellule "
                    "spatiale… avec tout ce qu'elle contient, blocs, machines et créatures.",
                    "&6Spatial pylons&r outline an area, the &6spatial IO port&r sucks it into a spatial cell… with "
                    "everything inside, blocks, machines and creatures."),
                   ("Recolle la zone ailleurs en relançant le port avec la cellule pleine. Il faut beaucoup "
                    "d'énergie d'un coup : prévois des cellules d'énergie denses.",
                    "Paste the area elsewhere by running the port again with the full cell. It needs a lot of power "
                    "at once: bring dense energy cells.")],
             tasks=[("item", "ae2:spatial_pylon", 8), ("item", "ae2:spatial_io_port")],
             deps=["p2p"]),
        dict(key="cellule_spatiale", x=12, y=8,
             title=("Déménager une pièce", "Moving a Room"),
             desc=[("La cellule 2³ prend une toute petite zone, la 16³ une pièce, la 128³ un bâtiment entier.",
                    "The 2³ cell takes a tiny area, the 16³ a room, the 128³ a whole building."),
                   ("Un usage malin : une pièce entière stockée dans une cellule, c'est une base de secours toute "
                    "prête.",
                    "A clever use: a whole room stored in a cell is a ready-made backup base.")],
             tasks=[("item", "ae2:spatial_storage_cell_16")],
             deps=["spatial"], optional=True),
        # ---------------------------------------------------------------- ExtendedAE
        dict(key="entro", x=18, y=4,
             title=("Le cristal d'entro", "Entro Crystal"),
             desc=[("ExtendedAE ajoute un nouveau cristal. Les &6graines d'entro&r (sable, poudres d'ender, de "
                    "redstone, de glowstone et de pierre céleste) mènent à un bloc d'entro bourgeonnant qui pousse "
                    "comme le certus.",
                    "ExtendedAE adds a new crystal. &6Entro seeds&r (sand, ender, redstone, glowstone and sky stone "
                    "dusts) lead to a budding entro block that grows like certus."),
                   ("Poudre d'entro + lingot d'or + lapis jetés dans l'eau donnent le &6lingot d'entro&r.",
                    "Entro dust + gold ingot + lapis thrown into water give the &6entro ingot&r.")],
             tasks=[("item", "extendedae:entro_crystal", 4), ("item", "extendedae:entro_ingot", 4)],
             deps=["cpu"]),
        dict(key="cadre", x=20, y=4,
             title=("Cadre de machine", "Machine Frame"),
             desc=[("Lingots d'entro, cuivre, fer et verre de quartz : la base de toutes les machines d'ExtendedAE.",
                    "Entro ingots, copper, iron and quartz glass: the base of every ExtendedAE machine.")],
             tasks=[("item", "extendedae:machine_frame", 2)],
             deps=["entro"]),
        dict(key="assembleur_cristaux", x=22, y=4, shape="gear",
             title=("L'assembleur de cristaux", "The Crystal Assembler"),
             desc=[("Une machine d'assemblage à plusieurs entrées (et un fluide) : c'est elle qui fabrique presque "
                    "tous les blocs étendus.",
                    "An assembly machine with several inputs (and a fluid): it makes almost every extended block."),
                   ("Elle fait aussi les &6processeurs concurrents&r, à partir de circuits découpés dans un bloc "
                    "d'entro par le découpeur de circuits.",
                    "It also makes &6concurrent processors&r, from prints cut out of an entro block by the circuit "
                    "cutter.")],
             tasks=[("item", "extendedae:crystal_assembler")],
             deps=["cadre"],
             rewards=[("xp", 150)]),
        dict(key="ex_fournisseur", x=22, y=6,
             title=("Fournisseur étendu", "Extended Pattern Provider"),
             desc=[("Quatre fois plus de modèles dans un seul bloc, ce qui économise des canaux.",
                    "Four times more patterns in a single block, which saves channels."),
                   ("Il existe aussi une interface étendue et un lecteur étendu (ME Extended Drive) : même idée, plus "
                    "de place.",
                    "There's also an extended interface and an extended drive: same idea, more room.")],
             tasks=[("item", "extendedae:ex_pattern_provider")],
             deps=["assembleur_cristaux"]),
        dict(key="ex_lecteur", x=20, y=6,
             title=("Lecteur étendu", "Extended Drive"),
             desc=[("Un lecteur ME qui accepte bien plus de cellules, toujours pour un seul canal.",
                    "An ME drive that takes many more cells, still for a single channel."),
                   ("Il se fabrique dans l'assembleur de cristaux à partir d'un lecteur normal.",
                    "It's made in the crystal assembler from a regular drive.")],
             tasks=[("item", "extendedae:ex_drive")],
             deps=["assembleur_cristaux"], optional=True),
        dict(key="matrice", x=18, y=6, shape="octagon",
             title=("La matrice d'assemblage", "The Assembler Matrix"),
             desc=[("Un multibloc qui remplace des dizaines d'assembleurs moléculaires : cadre, murs, verre, et à "
                    "l'intérieur des unités d'artisanat, de modèles et de vitesse.",
                    "A multiblock that replaces dozens of molecular assemblers: frame, walls, glass, and inside, "
                    "crafter, pattern and speed units."),
                   ("Les modèles d'artisanat se rangent directement dedans : plus besoin de fournisseurs pour les "
                    "recettes de l'établi.",
                    "Crafting patterns go straight inside: no more providers needed for crafting-table recipes.")],
             tasks=[("item", "extendedae:assembler_matrix_frame", 8), ("item", "extendedae:assembler_matrix_crafter"),
                    ("item", "extendedae:assembler_matrix_pattern")],
             deps=["ex_fournisseur"],
             rewards=[("xp", 300)]),
        dict(key="connecteur", x=20, y=8,
             title=("Connecteur sans fil", "Wireless Connector"),
             desc=[("Deux connecteurs liés avec l'outil sans fil relient deux morceaux de réseau sans câble, dans "
                    "la même dimension et à portée.",
                    "Two connectors linked with the wireless tool join two parts of a network with no cable, in the "
                    "same dimension and within range."),
                   ("Moins cher qu'un pont quantique pour franchir une rivière ou monter à l'étage.",
                    "Cheaper than a quantum bridge to cross a river or reach the upper floor.")],
             tasks=[("item", "extendedae:wireless_connect", 2), ("item", "extendedae:wireless_tool")],
             deps=["assembleur_cristaux"]),
        dict(key="graveur_filiere", x=6, y=2, optional=True, shape="pentagon",
             title=("Des processeurs sans presses", "Processors Without Presses"),
             desc=[("Ajout du pack : le &6Graveur photolithographique&r de la filière (chapitre 5) transforme une galette de "
                    "silicium en deux processeurs d'un coup. Avec un lingot d'or : logique. Avec un cristal de certus : "
                    "calcul. Avec un diamant : ingénierie.",
                    "Pack addition: the &6Photolithography Etcher&r of the line (chapter 5) turns one silicon wafer into "
                    "two processors at once. With a gold ingot: logic. With a certus crystal: calculation. With a "
                    "diamond: engineering."),
                   ("C'est bien plus rapide que quatre inscripteurs en chaîne, et le silicium purifié de la filière devient "
                    "du silicium AE2 au tailleur de pierre.",
                    "It is much faster than four chained inscribers, and the line's purified silicon becomes AE2 silicon "
                    "at the stonecutter.")],
             tasks=[("item", "ae2:logic_processor", 16), ("item", "ae2:calculation_processor", 16),
                    ("item", "ae2:engineering_processor", 16)],
             deps=["processeurs"], rewards=[("xp", 150)]),
    ],
)
