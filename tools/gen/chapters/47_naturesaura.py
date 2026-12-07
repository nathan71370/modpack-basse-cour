"""Onglet Nature's Aura : feuille d'or, rituel de la forêt, autel naturel, aura, offrande aux dieux."""

N = "naturesaura:"

CHAPTER = dict(
    id="naturesaura",
    group="magie",
    title=("Nature's Aura", "Nature's Aura"),
    subtitle=("Récolter l'aura du monde sans le ruiner", "Harvest the world's aura without ruining it"),
    icon=N + "nature_altar",
    quests=[
        # --- Débuts -------------------------------------------------------------------
        dict(key="fibre", x=0, y=0, shape="hexagon", size=1.5,
             title=("Fibre brillante", "Brilliant Fiber"),
             desc=[("Des feuilles, des pépites d'or et une herbe donnent 4 &6fibres brillantes&r. Place-en une dans la "
                    "couronne d'un arbre : avec le temps, ses feuilles deviennent dorées.",
                    "Leaves, gold nuggets and a grass give 4 &6Brilliant Fibers&r. Place one in a tree's crown: over "
                    "time its leaves turn golden."),
                   ("Ouvre aussi le livre de l'aura naturelle : ses chapitres se débloquent avec ta progression.",
                    "Also open the Book of Natural Aura: its chapters unlock as you progress.")],
             tasks=[("item", N + "gold_fiber", 4)],
             rewards=[("xp", 50), ("item", "minecraft:gold_nugget", 9)]),
        dict(key="feuille_or", x=2, y=0,
             title=("Feuille d'or", "Gold Leaf"),
             desc=[("Casse les &6feuilles dorées&r pour récolter des &6feuilles d'or&r, le matériau de départ du mod.",
                    "Break the &6Golden Leaves&r to collect &6Gold Leaf&r, the mod's starting material."),
                   ("Laisse l'arbre se propager plutôt que de tout couper : les feuilles dorées gagnent les feuilles "
                    "voisines.",
                    "Let the tree spread instead of cutting everything: golden leaves take over neighboring leaves.")],
             tasks=[("item", N + "gold_leaf", 8)],
             deps=["fibre"],
             rewards=[("xp", 50), ("item", N + "gold_leaf", 4)]),
        dict(key="fleurs", x=0, y=2.5, optional=True,
             title=("Plantes à aura", "Aura Plants"),
             desc=[("Les fleurs d'aura poussent dans l'herbe, les cactus d'aura dans les déserts et les badlands, les "
                    "champignons d'aura sur le mycélium et dans les forêts du Nether.",
                    "Aura blooms grow in grass, aura cacti in deserts and badlands, aura mushrooms on mycelium and in "
                    "Nether forests."),
                   ("Elles enrichissent l'aura autour d'elles : c'est l'endroit idéal pour remplir tes premières "
                    "bouteilles sans abîmer la zone.",
                    "They enrich the aura around them: the ideal place to fill your first bottles without hurting the "
                    "area.")],
             tasks=[("item", N + "aura_bloom")],
             deps=["fibre"]),
        dict(key="bouteille", x=2, y=2.5,
             title=("Mettre l'aura en bouteille", "Bottling Aura"),
             desc=[("Une fiole et des planches donnent la &bbouteille à bouchon&r. Clic droit dans le vide pour capturer "
                    "l'aura : lumière du soleil dans l'Overworld, fantômes dans le Nether, ténèbres dans l'End.",
                    "A glass bottle and planks give the &bBottle and Cork&r. Right-click the air to capture aura: "
                    "sunlight in the Overworld, ghosts in the Nether, darkness in the End."),
                   ("Un distributeur rempli de bouteilles vides les remplit tout seul ; une trémie les ramasse. "
                    "Garde des bouteilles des deux premiers types : les jetons en dépendent.",
                    "A dispenser full of empty bottles fills them on its own; a hopper picks them up. "
                    "Keep bottles of the first two kinds: tokens depend on them.")],
             tasks=[("item", N + "aura_bottle", 4)],
             deps=["fibre"]),
        dict(key="support", x=2, y=-2.5,
             title=("Supports en bois", "Wooden Stands"),
             desc=[("Une feuille d'or sur une bûche : un &6support en bois&r. Il tient un ingrédient du rituel de la "
                    "forêt ; clic droit avec l'objet pour le poser dessus.",
                    "A gold leaf on a log: a &6Wooden Stand&r. It holds one ingredient for the Ritual of the Forest; "
                    "right-click with the item to place it."),
                   ("Fais-en huit : c'est le maximum d'ingrédients d'un rituel.",
                    "Make eight: that's the most ingredients a ritual uses.")],
             tasks=[("item", N + "wood_stand", 8)],
             deps=["feuille_or"]),
        dict(key="poudre_or", x=4, y=-2.5,
             title=("Poudre d'or", "Gold Powder"),
             desc=[("Une feuille d'or broyée à l'établi donne de la &6poudre d'or&r. Elle se pose au sol comme de la "
                    "redstone et trace le cercle du rituel.",
                    "A gold leaf crushed in a crafting grid gives &6Gold Powder&r. It is placed on the ground like "
                    "redstone and draws the ritual circle."),
                   ("Elle sert aussi aux poudres d'effet. Plus tard, le catalyseur de broyage en tire quatre par feuille.",
                    "It is also used for effect powders. Later, the crumbling catalyst gets four per leaf.")],
             tasks=[("item", N + "gold_powder", 16)],
             deps=["feuille_or"]),
        dict(key="rituel", x=4, y=0, shape="diamond", size=1.25,
             title=("Le rituel de la forêt", "Ritual of the Forest"),
             desc=[("Trace le motif de poudre d'or montré dans le livre, dispose les supports garnis autour, puis plante "
                    "la pousse demandée au centre. Quand elle pousse (attends ou poudre d'os), le rituel la dévore et "
                    "crée le résultat.",
                    "Draw the gold powder pattern shown in the book, set the loaded stands around it, then plant the "
                    "required sapling in the middle. When it grows (wait or use bone meal), the ritual consumes it and "
                    "creates the result."),
                   ("Premier essai : pousse de chêne, pissenlit, coquelicot, graines, canne à sucre et feuille d'or "
                    "donnent deux &dpousses anciennes&r.",
                    "First try: oak sapling, dandelion, poppy, seeds, sugar cane and gold leaf give two "
                    "&dAncient Saplings&r.")],
             tasks=[("item", N + "ancient_sapling", 2)],
             deps=["support", "poudre_or"],
             rewards=[("xp", 100)]),
        dict(key="bois_ancien", x=4, y=2.5,
             title=("Arbre ancien", "Ancient Tree"),
             desc=[("L'arbre ancien rend lentement l'aura à la zone, ses feuilles se fanant à mesure. Il ne fonctionne "
                    "que dans l'Overworld.",
                    "The ancient tree slowly gives aura back to the area, its leaves wilting as it does. It only works "
                    "in the Overworld."),
                   ("Ses planches donnent les &dbâtons anciens&r (deux dalles l'une sur l'autre), le manche de tous les "
                    "outils du mod.",
                    "Its planks give &dAncient Sticks&r (two slabs stacked), the handle of every tool in the mod.")],
             tasks=[("item", N + "ancient_log", 4), ("item", N + "ancient_stick", 4)],
             deps=["rituel"]),
        dict(key="oeil", x=6, y=-2.5,
             title=("Œil environnemental", "Environmental Eye"),
             desc=[("Rituel : œil d'araignée, lingot d'or et deux feuilles d'or. Dans la barre d'action, l'&bœil&r "
                    "affiche l'aura de la zone et le remplissage des blocs qui en stockent.",
                    "Ritual: spider eye, gold ingot and two gold leaves. In your hotbar, the &bEye&r shows the area's "
                    "aura and how full aura-holding blocks are."),
                   ("Garde-le toujours sur toi : vider une zone d'aura la fait dépérir (feuilles mortes, puis pire).",
                    "Always keep it on you: draining an area's aura makes it decay (dead leaves, then worse).")],
             tasks=[("item", N + "eye")],
             deps=["rituel"]),
        dict(key="jeton_joie", x=6, y=0,
             title=("Jeton de joie", "Token of Joy"),
             desc=[("Les &ejetons&r sont des figurines chargées d'une émotion. Joie : bouteille d'aura de l'Overworld, "
                    "feuille d'or, petite fleur, pomme, torche et lingot de fer, sur une pousse de chêne.",
                    "&eTokens&r are figurines charged with an emotion. Joy: Overworld aura bottle, gold leaf, small "
                    "flower, apple, torch and iron ingot, on an oak sapling."),
                   ("Un rituel en donne deux. Il en faut un pour l'autel, d'autres pour les générateurs.",
                    "One ritual gives two. You need one for the altar and more for generators.")],
             tasks=[("item", N + "token_joy", 2)],
             deps=["rituel", "bouteille"]),
        # --- Autel --------------------------------------------------------------------
        dict(key="briques_or", x=8, y=-2.5,
             title=("Briques de pierre dorées", "Golden Stone Bricks"),
             desc=[("Des briques de pierre et une fibre brillante. Ce sont les blocs de la structure de l'autel ; la "
                    "version Nether se fait de la même façon.",
                    "Stone bricks and a brilliant fiber. These are the blocks of the altar structure; the Nether "
                    "version is made the same way."),
                   ("Le livre montre la structure complète bloc par bloc.",
                    "The book shows the full structure block by block.")],
             tasks=[("item", N + "gold_brick", 8)],
             deps=["feuille_or"]),
        dict(key="autel", x=8, y=0, shape="gear", size=2,
             title=("L'autel naturel", "The Natural Altar"),
             desc=[("Rituel : trois pierres, une feuille d'or, un lingot d'or et un jeton de joie. Construis ensuite sa "
                    "structure : l'&6autel naturel&r aspire doucement l'aura alentour, sans jamais trop vider la zone.",
                    "Ritual: three stone, a gold leaf, a gold ingot and a Token of Joy. Then build its structure: the "
                    "&6Natural Altar&r slowly draws in the surrounding aura, without ever draining the area too far."),
                   ("Pose un objet sur l'autel plein : il l'infuse. C'est l'atelier central du mod.",
                    "Place an item on the filled altar: it infuses it. It's the mod's central workshop.")],
             tasks=[("item", N + "nature_altar")],
             deps=["jeton_joie", "briques_or"],
             rewards=[("xp", 200)]),
        dict(key="fer_infuse", x=10, y=0, shape="diamond",
             title=("Fer infusé", "Infused Iron"),
             desc=[("Un lingot de fer posé sur l'autel devient du &afer infusé&r (15 000 d'aura). "
                    "Un bloc de fer donne un bloc infusé d'un coup.",
                    "An iron ingot placed on the altar becomes &aInfused Iron&r (15,000 aura). "
                    "An iron block gives an infused block at once."),
                   ("C'est le métal de base de presque tous les appareils : infuse-en une pile pendant que tu explores.",
                    "It's the base metal of almost every device: infuse a stack while you explore.")],
             tasks=[("item", N + "infused_iron", 8)],
             deps=["autel"],
             rewards=[("xp", 100), ("item", N + "infused_iron", 2)]),
        dict(key="pierre_infusee", x=10, y=-2.5,
             title=("Roche infusée", "Infused Rock"),
             desc=[("De la pierre sur l'autel : de la &aroche infusée&r, rapide et bon marché (7 500 d'aura).",
                    "Stone on the altar: &aInfused Rock&r, quick and cheap (7,500 aura)."),
                   ("Elle entre dans la cache d'aura, les catalyseurs et le catalyseur de création.",
                    "It goes into the aura cache, the catalysts and the creational catalyst.")],
             tasks=[("item", N + "infused_stone", 8)],
             deps=["autel"]),
        dict(key="or_corrompu", x=10, y=2.5,
             title=("Or corrompu", "Tainted Gold"),
             desc=[("Un lingot d'or sur l'autel devient de l'&5or corrompu&r : long à infuser, mais il consomme peu "
                    "d'aura.",
                    "A gold ingot on the altar becomes &5Tainted Gold&r: slow to infuse, but it uses little aura."),
                   ("Offert aux dieux, il donne deux lingots du ciel au lieu d'un : garde-le pour plus tard.",
                    "Offered to the gods, it gives two sky ingots instead of one: save some for later.")],
             tasks=[("item", N + "tainted_gold", 4)],
             deps=["autel"]),
        dict(key="cache", x=12, y=-2.5,
             title=("Cache d'aura", "Aura Cache"),
             desc=[("Roche infusée, fer infusé et un seau : la &bcache d'aura&r se remplit posée sur l'autel et "
                    "t'accompagne partout.",
                    "Infused rock, infused iron and a bucket: the &bAura Cache&r fills up on the altar and goes "
                    "everywhere with you."),
                   ("Les outils et armures du mod s'y réparent quand tu restes accroupi, et les bâtons de recherche y "
                    "puisent leur énergie.",
                    "The mod's tools and armor repair from it while you sneak, and the finder staffs draw power from "
                    "it.")],
             tasks=[("item", N + "aura_cache")],
             deps=["fer_infuse", "pierre_infusee"]),
        dict(key="outils_infuses", x=12, y=2.5,
             title=("Outils de botaniste", "Botanist's Tools"),
             desc=[("Fer infusé et bâtons anciens : des outils proches du fer, réparables avec l'aura d'une cache.",
                    "Infused iron and ancient sticks: tools close to iron, repairable with aura from a cache."),
                   ("La pioche du botaniste rend moussus les blocs que tu cliques, pratique pour le générateur de "
                    "mousse.",
                    "The Botanist's Pickaxe turns clicked blocks mossy, handy for the moss generator.")],
             tasks=[("item", N + "infused_iron_pickaxe")],
             deps=["fer_infuse", "bois_ancien"]),
        dict(key="armure_infusee", x=12, y=4.5, optional=True,
             title=("Armure de botaniste", "Botanist's Armor"),
             desc=[("Aussi solide que le fer, réparable à l'aura. L'ensemble complet inflige un court flétrissement "
                    "aux créatures qui te frappent.",
                    "As tough as iron, repairable with aura. The full set gives a short wither to creatures that hit "
                    "you.")],
             tasks=[("item", N + "infused_iron_chest")],
             deps=["outils_infuses"]),
        # --- Générateurs d'aura -------------------------------------------------------
        dict(key="absorbeur", x=8, y=4.5,
             title=("Absorbeur herbivore", "Herbivorous Absorber"),
             desc=[("Ce générateur dévore les petites fleurs posées autour de lui et les change en aura. Il se lasse "
                    "d'une fleur répétée : alterne au moins six espèces.",
                    "This generator eats the small flowers around it and turns them into aura. It gets bored of the "
                    "same flower: rotate at least six species."),
                   ("Il ne fonctionne que dans l'Overworld. Comme la plupart des générateurs, il s'arrête quand la "
                    "zone est pleine (étincelles rouges).",
                    "It only works in the Overworld. Like most generators, it stops when the area is full (red "
                    "sparks).")],
             tasks=[("item", N + "flower_generator")],
             deps=["fer_infuse", "jeton_joie"]),
        dict(key="mousse", x=10, y=6.5,
             title=("Homi des marais", "Swamp Homi"),
             desc=[("Fer infusé, pierre moussue et jeton de joie. Il retire la mousse des blocs voisins et en tire de "
                    "l'aura.",
                    "Infused iron, mossy cobblestone and a Token of Joy. It strips moss from nearby blocks and turns "
                    "it into aura."),
                   ("Couple-le à la pioche du botaniste ou à de la poudre d'os sur de la pierre pour l'alimenter.",
                    "Pair it with the Botanist's Pickaxe or bone meal on stone to keep it fed.")],
             tasks=[("item", N + "moss_generator")],
             deps=["absorbeur"]),
        dict(key="diminueur", x=8, y=6.5,
             title=("Réducteur de canopée", "Canopy Diminisher"),
             desc=[("Près de pousses de chêne (10 blocs max), il empêche les grands chênes de pousser et change "
                    "l'énergie perdue en beaucoup d'aura.",
                    "Near oak saplings (10 blocks max), it stops big oaks from growing and turns the lost energy into a "
                    "lot of aura."),
                   ("Combiné à une ferme à arbres automatique, c'est un des meilleurs générateurs de départ.",
                    "Paired with an automatic tree farm, it's one of the best early generators.")],
             tasks=[("item", N + "oak_generator")],
             deps=["absorbeur", "jetons"]),
        dict(key="desenchevetreur", x=6, y=6.5, optional=True,
             title=("Démêleur des mortels", "Disentangler of Mortals"),
             desc=[("Tuer un animal passif à côté libère son âme sous forme de beaucoup d'aura, mais sans butin. "
                    "Un animal âgé d'environ une heure et demie donne bien plus qu'un jeune.",
                    "Killing a passive animal next to it releases its soul as a lot of aura, but no loot. "
                    "An animal about an hour and a half old gives far more than a young one.")],
             tasks=[("item", N + "animal_generator")],
             deps=["absorbeur", "jetons"]),
        # --- Offrande aux dieux --------------------------------------------------------
        dict(key="jetons", x=14, y=0,
             title=("Peur, tristesse, colère", "Fear, Sorrow, Anger"),
             desc=[("Trois nouveaux jetons par rituel. La peur et la colère demandent une bouteille d'aura du "
                    "&cNether&r ; la tristesse, une bouteille de l'Overworld, une larme de ghast et un poisson.",
                    "Three new tokens by ritual. Fear and anger need a &cNether&r aura bottle; sorrow needs an "
                    "Overworld bottle, a ghast tear and a fish."),
                   ("Un aller-retour dans le Nether avec une pile de bouteilles vides règle la question pour longtemps.",
                    "One trip to the Nether with a stack of empty bottles settles this for a long time.")],
             tasks=[("item", N + "token_fear", 2), ("item", N + "token_sorrow", 2), ("item", N + "token_anger", 2)],
             deps=["jeton_joie"]),
        dict(key="broyage", x=14, y=-2.5,
             title=("Catalyseur de broyage", "Crumbling Catalyst"),
             desc=[("Rituel : brique dorée, roche infusée, piston, silex et jeton de colère. Posé sur l'un des quatre "
                    "blocs dorés du bas de l'autel, il permet à l'autel de broyer.",
                    "Ritual: golden brick, infused rock, piston, flint and Token of Anger. Placed on one of the altar's "
                    "four lower golden blocks, it lets the altar crush items."),
                   ("Une feuille d'or donne alors 4 poudres d'or : rentable dès ton second rituel.",
                    "A gold leaf then gives 4 gold powder: worth it from your second ritual.")],
             tasks=[("item", N + "crushing_catalyst")],
             deps=["jetons", "pierre_infusee"]),
        dict(key="esprit", x=16, y=-2.5,
             title=("Esprit d'appel", "Spirit of Calling"),
             desc=[("Fer infusé, or corrompu, un diamant et une bouteille d'aura de chaque monde (Overworld et Nether) "
                    "donnent 3 &besprits d'appel&r.",
                    "Infused iron, tainted gold, a diamond and an aura bottle from each world (Overworld and Nether) "
                    "give 3 &bSpirits of Calling&r."),
                   ("C'est l'objet qu'on jette pour attirer l'attention des dieux.",
                    "It's the item you throw to get the gods' attention.")],
             tasks=[("item", N + "calling_spirit", 3)],
             deps=["fer_infuse", "or_corrompu"]),
        dict(key="table", x=16, y=0, shape="gear", size=1.5,
             title=("Table d'offrande", "Offering Table"),
             desc=[("Pierres, bûches, fer infusé et les jetons de peur et de tristesse. Entoure la &6table "
                    "d'offrande&r de fleurs comme dans le livre.",
                    "Stone, logs, infused iron and the Tokens of Fear and Sorrow. Surround the &6Offering Table&r with "
                    "flowers as shown in the book."),
                   ("Pose l'offrande dans le bol de la table, puis jette un esprit d'appel à côté : un éclair plus "
                    "tard, les dieux ont répondu.",
                    "Put the offering in the table's bowl, then throw a Spirit of Calling next to it: one lightning "
                    "bolt later, the gods have answered.")],
             tasks=[("item", N + "offering_table")],
             deps=["jetons", "fer_infuse"],
             rewards=[("xp", 200)]),
        dict(key="lingot_ciel", x=18, y=0, shape="diamond", size=1.25,
             title=("Lingot du ciel", "Ingot of the Sky"),
             desc=[("Offre du fer infusé : les dieux rendent un &blingot du ciel&r. Offre de l'or corrompu : ils en "
                    "rendent deux.",
                    "Offer infused iron: the gods return an &bIngot of the Sky&r. Offer tainted gold: they return two."),
                   ("Ce métal divin débloque les poudres d'effet, les outils du ciel, l'autel de naissance et la "
                    "suite du mod.",
                    "This divine metal unlocks effect powders, sky tools, the birthing altar and the rest of the mod.")],
             tasks=[("item", N + "sky_ingot", 4)],
             deps=["table", "esprit"],
             rewards=[("xp", 200)]),
        dict(key="jetons_sup", x=18, y=-2.5,
             title=("Jetons supérieurs", "Greater Tokens"),
             desc=[("Offre chaque jeton aux dieux pour sa version forte : joie → euphorie, peur → terreur, colère → "
                    "rage, tristesse → chagrin.",
                    "Offer each token to the gods for its strong version: joy → euphoria, fear → terror, anger → rage, "
                    "sorrow → grief."),
                   ("Les quatre ensemble font le catalyseur de création.",
                    "All four together make the creational catalyst.")],
             tasks=[("item", N + "token_euphoria"), ("item", N + "token_terror"),
                    ("item", N + "token_rage"), ("item", N + "token_grief")],
             deps=["table", "esprit"]),
        dict(key="outils_ciel", x=18, y=2.5,
             title=("Outils du chercheur de ciel", "Skyseeker's Tools"),
             desc=[("Lingots du ciel et bâtons anciens. La pioche envoie directement dans ton inventaire ce qu'elle "
                    "mine : plus de diamant perdu dans la lave.",
                    "Sky ingots and ancient sticks. The pickaxe sends what it mines straight to your inventory: no more "
                    "diamonds lost in lava."),
                   ("Chaque outil a son pouvoir ; lis les pages du livre pour les autres.",
                    "Each tool has its own power; read the book pages for the others.")],
             tasks=[("item", N + "sky_pickaxe")],
             deps=["lingot_ciel"]),
        dict(key="armure_ciel", x=18, y=4.5, optional=True,
             title=("Armure du chercheur de ciel", "Skyseeker's Armor"),
             desc=[("Réparable à l'aura, et l'ensemble complet (ou des élytres à la place du plastron) accélère tes "
                    "déplacements.",
                    "Repairable with aura, and the full set (or an elytra instead of the chestplate) speeds up your "
                    "movement.")],
             tasks=[("item", N + "sky_chest")],
             deps=["outils_ciel"]),
        dict(key="poudre", x=20, y=0,
             title=("Poudres d'effet", "Effect Powders"),
             desc=[("Rituel : deux poudres d'or, un lingot du ciel et du blé donnent 24 &apoudres de croissance&r. Pose "
                    "la pile au sol : quand l'aura déborde, les cultures dans ce rayon poussent plus vite.",
                    "Ritual: two gold powders, a sky ingot and wheat give 24 &aGrowth Powder&r. Put the stack on the "
                    "ground: when aura overflows, crops within that radius grow faster."),
                   ("La taille de la pile fixe le rayon. D'autres poudres bloquent un effet indésirable, ou font "
                    "pondre et s'accoupler les animaux.",
                    "Stack size sets the radius. Other powders block an unwanted effect, or make animals breed and "
                    "eggs hatch.")],
             tasks=[("item", N + "effect_powder", 24)],
             deps=["lingot_ciel"]),
        dict(key="naissance", x=20, y=2.5,
             title=("Autel de naissance", "Altar of Birthing"),
             desc=[("Lingots du ciel, foin, barreaux et jeton d'euphorie. Jette au sol les ingrédients liés à une "
                    "créature et un &desprit de naissance&r : l'autel la fait apparaître.",
                    "Sky ingots, hay, iron bars and a Token of Euphoria. Throw the ingredients tied to a creature and a "
                    "&dSpirit of Birthing&r on the ground: the altar spawns it."),
                   ("Les esprits de naissance tombent parfois quand des animaux s'accouplent dans une zone riche en "
                    "aura.",
                    "Spirits of Birthing sometimes drop when animals breed in an aura-rich area.")],
             tasks=[("item", N + "animal_spawner"), ("item", N + "birth_spirit")],
             deps=["lingot_ciel", "jetons_sup"]),
        dict(key="limite", x=20, y=-2.5, shape="hexagon",
             title=("Catalyseur de création", "Creational Catalyst"),
             desc=[("Les quatre jetons supérieurs, de la roche infusée et de l'or corrompu. Posé sous un générateur, il "
                    "lui permet de produire au-delà de la limite habituelle.",
                    "The four greater tokens, infused rock and tainted gold. Placed under a generator, it lets it "
                    "produce beyond the usual limit."),
                   ("Attention : l'aura trop éloignée de sa source finit par se dissiper. Un détecteur d'aura aide à "
                    "réguler.",
                    "Careful: aura that spreads too far from its source eventually fizzles. An aura detector helps "
                    "regulate it.")],
             tasks=[("item", N + "generator_limit_remover")],
             deps=["jetons_sup"],
             rewards=[("xp", 300)]),
        dict(key="amassement", x=22, y=-2.5,
             title=("Amassement minéral", "Mineral Amassing"),
             desc=[("Avec un surplus d'aura au-delà de la jauge et de la poudre du cœur fécond (rituel : poudres d'or, "
                    "minerai de diamant et de redstone), des minerais apparaissent dans la pierre et la netherrack.",
                    "With aura beyond the gauge and Powder of the Bountiful Core (ritual: gold powders, diamond ore and "
                    "redstone ore), ores start appearing in stone and netherrack."),
                   ("Ça consomme énormément d'aura : prévois plusieurs générateurs débridés.",
                    "It eats a huge amount of aura: plan several uncapped generators.")],
             tasks=[("check", ("J'ai vu des minerais apparaître grâce à l'aura", "I saw ores appear thanks to aura"))],
             icon=N + "effect_powder",
             deps=["limite"]),
        dict(key="profondeur", x=22, y=0, shape="diamond",
             title=("Lingot des profondeurs", "Ingot of the Depths"),
             desc=[("Deux lingots du ciel, deux ors corrompus et un fragment de netherite : le &5lingot des "
                    "profondeurs&r, le métal le plus fort du mod.",
                    "Two sky ingots, two tainted gold and a netherite scrap: the &5Ingot of the Depths&r, the mod's "
                    "strongest metal."),
                   ("Le bâton du savoir ancien t'aide à trouver les débris antiques nécessaires.",
                    "The Staff of Ancient Knowledge helps you find the ancient debris you need.")],
             tasks=[("item", N + "depth_ingot", 3)],
             deps=["lingot_ciel", "or_corrompu"],
             rewards=[("xp", 300)]),
        dict(key="outils_profondeur", x=22, y=2.5, shape="gear", size=1.5,
             title=("Outils de l'arpenteur d'âmes", "Soulstrider's Tools"),
             desc=[("La pioche des profondeurs, activée par accroupi + clic droit, mine un filon de minerai entier "
                    "d'un coup.",
                    "The depth pickaxe, toggled with sneak + right-click, mines a whole ore vein at once."),
                   ("L'armure assortie donne aussi un bonus d'ensemble : c'est l'équipement final de Nature's Aura.",
                    "The matching armor also gives a set bonus: it's Nature's Aura's final gear.")],
             tasks=[("item", N + "depth_pickaxe")],
             deps=["profondeur"],
             rewards=[("xp", 500)]),
        dict(key="oculaire", x=18, y=-4.5, optional=True,
             title=("Oculaire environnemental", "Environmental Ocular"),
             desc=[("Après la mort de l'Ender Dragon, des &droses de l'oubli&r poussent sur l'île de l'End. Avec deux "
                    "lingots du ciel et l'œil, le rituel donne l'&boculaire&r.",
                    "After the Ender Dragon dies, &dRoses of Oblivion&r grow on the End island. With two sky ingots and "
                    "the eye, the ritual gives the &bOcular&r."),
                   ("Il mesure l'aura plus loin et affiche les effets de déséquilibre en cours là où tu te tiens.",
                    "It measures aura further out and shows the imbalance effects currently active where you stand.")],
             tasks=[("item", N + "end_flower"), ("item", N + "eye_improved")],
             deps=["oeil", "lingot_ciel"]),
        dict(key="rails", x=16, y=4.5, optional=True,
             title=("Rails des mondes", "Rails of the Worlds"),
             desc=[("Un wagonnet qui passe sur ces rails change de dimension : Nether, Overworld ou End selon le rail, "
                    "avec la conversion de coordonnées habituelle.",
                    "A minecart crossing these rails changes dimension: Nether, Overworld or End depending on the rail, "
                    "with the usual coordinate conversion."),
                   ("La loupe mystique montre où le wagon arrivera.",
                    "The Mystical Magnifier shows where the cart will arrive.")],
             tasks=[("item", N + "dimension_rail_nether")],
             deps=["jetons_sup", "or_corrompu"]),
    ],
)
