"""Onglet EvilCraft : gemmes sombres, sang, infuseur, promesses, esprits vengeurs."""

E = "evilcraft:"

CHAPTER = dict(
    id="evilcraft",
    group="magie",
    title=("EvilCraft", "EvilCraft"),
    subtitle=("Magie du sang et esprits vengeurs", "Blood magic and vengeance spirits"),
    icon=E + "blood_infuser",
    quests=[
        # --- Premier âge --------------------------------------------------------------
        dict(key="gemme", x=0, y=0, shape="hexagon", size=1.5,
             title=("Gemmes sombres", "Dark Gems"),
             desc=[("Le &8minerai sombre&r se cache surtout à la hauteur de la redstone, parfois plus haut. "
                    "Il faut une pioche en fer au minimum ; avec Fortune, il lâche aussi de la poussière terne.",
                    "&8Dark Ore&r hides mostly at redstone depth, sometimes higher. "
                    "You need at least an iron pickaxe; with Fortune it also drops dull dust."),
                   ("Presque tout le mod commence par ces gemmes : vise une bonne trentaine.",
                    "Almost everything in the mod starts with these gems: aim for thirty or so.")],
             tasks=[("item", E + "dark_gem", 8)],
             rewards=[("xp", 50), ("item", E + "dark_gem", 4)]),
        dict(key="livre", x=0, y=-2.5,
             title=("Origines des ténèbres", "Origins of Darkness"),
             desc=[("Le guide du mod s'obtient de façon… originale : fais manger une &8pomme assombrie&r (pomme + gemme "
                    "sombre) à une créature, puis lance vite un livre sur l'anomalie qui apparaît.",
                    "The mod's guide is obtained in an… original way: feed a &8Darkened Apple&r (apple + dark gem) to "
                    "a creature, then quickly throw a book at the anomaly that appears."),
                   ("Le livre est très complet : toutes les recettes et les structures y sont.",
                    "The book is thorough: every recipe and structure is in it.")],
             tasks=[("item", E + "origins_of_darkness")],
             deps=["gemme"]),
        dict(key="meteo", x=0, y=2.5, optional=True,
             title=("Conteneur météo", "Weather Container"),
             desc=[("Gemme sombre, fiole et sucre : ce flacon jeté au cœur d'un &5temple sombre&r aspire la météo "
                    "du moment. Jeté ailleurs, il la relâche.",
                    "Dark gem, glass bottle and sugar: thrown into the core of a &5Dark Temple&r, this flask absorbs "
                    "the current weather. Thrown elsewhere, it releases it."),
                   ("Les accumulateurs des temples servent aussi à renforcer certains objets par la foudre.",
                    "Temple accumulators can also empower some items with lightning.")],
             tasks=[("item", E + "weather_container", 2)],
             deps=["gemme"]),
        dict(key="gemme_ecrasee", x=2, y=-2.5,
             title=("Gemme sombre écrasée", "Crushed Dark Gem"),
             desc=[("Une gemme sombre posée au sol et écrasée par un bloc qui tombe devient une &8gemme sombre "
                    "écrasée&r. Vérifie la méthode exacte dans le livre ou JEI.",
                    "A dark gem on the ground crushed by a falling block becomes a &8Crushed Dark Gem&r. "
                    "Check the exact method in the book or JEI."),
                   ("Elle sert à l'anneau de vengeance, à la boîte des mystères éternels, au balai et aux promesses.",
                    "It goes into the vengeance ring, the box of eternal closure, the broom and promises.")],
             tasks=[("item", E + "dark_gem_crushed", 8)],
             deps=["gemme"]),
        dict(key="pointes", x=2, y=0,
             title=("Pointes sombres", "Dark Spikes"),
             desc=[("Une gemme sombre sur un lingot de fer donne 16 &8pointes sombres&r. Elles servent à l'extracteur "
                    "de sang, à la plaque à pointes, aux griffes et à l'épée des veines.",
                    "A dark gem over an iron ingot gives 16 &8Dark Spikes&r. They go into the blood extractor, the "
                    "spiked plate, the claws and the vein sword.")],
             tasks=[("item", E + "dark_spike", 16)],
             deps=["gemme"]),
        dict(key="reservoir", x=2, y=2.5,
             title=("Réservoir sombre", "Dark Tank"),
             desc=[("Fer, verre et gemmes sombres : un &8réservoir&r de 16 seaux, à poser ou à porter. "
                    "Combine-en plusieurs à l'établi pour augmenter sa capacité sans rien perdre.",
                    "Iron, glass and dark gems: a 16-bucket &8Dark Tank&r you can place or carry. "
                    "Combine several in a crafting grid to raise the capacity without losing anything."),
                   ("Clic droit sur le réservoir posé : il se vide automatiquement dans ce qui se trouve dessous.",
                    "Right-click the placed tank: it drains automatically into whatever is below.")],
             tasks=[("item", E + "dark_tank")],
             deps=["gemme"]),
        dict(key="extracteur", x=4, y=0, shape="diamond",
             title=("Extracteur de sang", "Blood Extractor"),
             desc=[("Trois pointes, du verre et une gemme sombre. Garde l'&cextracteur de sang&r dans ton inventaire en "
                    "tuant des créatures : il se remplit de &csang&r.",
                    "Three spikes, glass and a dark gem. Keep the &cBlood Extractor&r in your inventory while killing "
                    "creatures: it fills with &cBlood&r."),
                   ("Accroupi + clic droit sur une tache de sang (laissée par une chute mortelle) pour la récupérer. "
                    "Combine plusieurs extracteurs pour en augmenter la capacité.",
                    "Sneak + right-click a blood stain (left by a deadly fall) to collect it. "
                    "Combine several extractors to raise the capacity.")],
             tasks=[("item", E + "blood_extractor")],
             deps=["pointes"],
             rewards=[("xp", 100)]),
        dict(key="plaque", x=4, y=2.5,
             title=("Plaque à pointes", "Spiked Plate"),
             desc=[("Des pointes sur une plaque de pression lourde : elle blesse les créatures mais pas les joueurs, et les "
                    "tue comme si un joueur l'avait fait (le butin rare tombe).",
                    "Spikes on a heavy weighted pressure plate: it hurts creatures but not players, and kills them as if a player had "
                    "(rare drops included)."),
                   ("Elle émet un signal de redstone quand elle fait des dégâts. Base idéale d'une ferme à sang.",
                    "It emits a redstone signal when dealing damage. The ideal base for a blood farm.")],
             tasks=[("item", E + "spiked_plate", 4)],
             deps=["pointes"]),
        dict(key="piedestal", x=6, y=2.5,
             title=("Piédestal sanguinaire", "Sanguinary Pedestal"),
             desc=[("Ce piédestal aspire les taches de sang autour de lui et remplit les réservoirs voisins. Avec une "
                    "plaque à pointes posée dessus, il récupère aussi le sang des créatures qu'elle tue.",
                    "This pedestal absorbs nearby blood stains and fills neighboring tanks. With a spiked plate on top, "
                    "it also collects the blood of the creatures the plate kills."),
                   ("Sous une ferme à monstres, c'est ta source de sang automatique.",
                    "Under a mob farm, it's your automatic blood source.")],
             tasks=[("item", E + "sanguinary_pedestal_0")],
             deps=["plaque", "gemme_pouvoir"]),
        dict(key="sang_durci", x=4, y=-2,
             title=("Sang durci", "Hardened Blood"),
             desc=[("Le sang posé au sec finit par durcir. Casse ce bloc avec un briquet pour obtenir des &céclats de "
                    "sang durci&r ; à la main ou à la pioche, il redevient liquide.",
                    "Blood left in a dry place hardens. Break that block with flint and steel to get &cHardened Blood "
                    "Shards&r; with a hand or pickaxe it turns back into liquid."),
                   ("Huit éclats autour d'une gemme de pouvoir font le cœur d'infusion.",
                    "Eight shards around a power gem make the infusion core.")],
             tasks=[("item", E + "hardened_blood_shard", 8)],
             deps=["extracteur"]),
        dict(key="gemme_pouvoir", x=6, y=0, shape="diamond",
             title=("Gemme de pouvoir sombre", "Dark Power Gem"),
             desc=[("Vide ton extracteur pour former une mare d'au moins cinq blocs de sang, puis jette une gemme sombre "
                    "dedans : elle devient une &5gemme de pouvoir sombre&r.",
                    "Empty your extractor to make a pool of at least five blood source blocks, then toss a dark gem "
                    "in: it becomes a &5Dark Power Gem&r."),
                   ("Une seule suffit pour démarrer ; l'infuseur en fera ensuite pour bien moins cher.",
                    "One is enough to start; the infuser will make them much more cheaply afterwards.")],
             tasks=[("item", E + "dark_power_gem")],
             deps=["extracteur"]),
        # --- Infusion -----------------------------------------------------------------
        dict(key="coeur", x=8, y=0,
             title=("Cœur d'infusion", "Blood Infusion Core"),
             desc=[("Une gemme de pouvoir entourée d'éclats de sang durci. Ce &ccœur&r est le moteur de toutes les "
                    "machines à sang du mod.",
                    "A power gem surrounded by hardened blood shards. This &cCore&r drives every blood machine in "
                    "the mod.")],
             tasks=[("item", E + "blood_infusion_core")],
             deps=["sang_durci", "gemme_pouvoir"]),
        dict(key="coffre_sang", x=8, y=-2,
             title=("Coffre de sang", "Blood Chest"),
             desc=[("Des planches autour d'un cœur d'infusion. Les outils rangés dedans se réparent en buvant du sang.",
                    "Planks around an infusion core. Tools stored inside repair themselves by drinking blood."),
                   ("Effet secondaire : un outil peut parfois attraper une malédiction. Le purificateur la retire.",
                    "Side effect: a tool can occasionally catch a curse. The purifier removes it.")],
             tasks=[("item", E + "blood_chest")],
             deps=["coeur"]),
        dict(key="infuseur", x=10, y=0, shape="gear", size=1.75,
             title=("Infuseur de sang", "Blood Infuser"),
             desc=[("Des pierres autour d'un cœur d'infusion. L'&cinfuseur de sang&r remplit les objets de sang ou les "
                    "transforme : gemmes de pouvoir pour 250 mB, pousse morte-vivante, briques de sang…",
                    "Cobblestone around an infusion core. The &cBlood Infuser&r fills items with blood or transforms "
                    "them: power gems for 250 mB, undead sapling, blood bricks…"),
                   ("Certaines recettes exigent un palier : il se débloque avec les promesses de ténacité.",
                    "Some recipes require a tier: it is unlocked with promises of tenacity.")],
             tasks=[("item", E + "blood_infuser")],
             deps=["coeur"],
             rewards=[("xp", 200)]),
        dict(key="purificateur", x=8, y=2.5,
             title=("Purificateur", "Purifier"),
             desc=[("Rempli de sang, le &cpurificateur&r retire les malédictions des outils. Avec un Blook (livre infusé "
                    "de sang), il déplace un enchantement de l'objet vers le livre.",
                    "Filled with blood, the &cPurifier&r removes curses from tools. With a Blook (a blood-infused book) "
                    "it moves an enchantment from the item to the book."),
                   ("Il sait aussi enfermer un effet de potion dans une fiole et rendre aux têtes de monstres leur forme "
                    "d'origine.",
                    "It can also bottle a potion effect and restore mob heads to their original form.")],
             tasks=[("item", E + "purifier")],
             deps=["coeur"]),
        dict(key="bois", x=12, y=-2,
             title=("Bois mort-vivant", "Undead Wood"),
             desc=[("Un buisson mort dans l'infuseur devient une &2pousse morte-vivante&r. L'arbre qui en pousse suinte "
                    "un peu de sang.",
                    "A dead bush in the infuser becomes an &2Undead Sapling&r. The tree that grows from it oozes a "
                    "little blood."),
                   ("Ses planches et une gemme sombre donnent des &8bâtons sombres&r, base du balai et des armes. "
                    "Lâchés au sol, ces bâtons pointent vers… quelque chose.",
                    "Its planks and a dark gem give &8Dark Sticks&r, the base of the broom and weapons. Dropped on the "
                    "ground, these sticks point towards… something.")],
             tasks=[("item", E + "undead_log", 4), ("item", E + "dark_stick", 4)],
             deps=["infuseur"]),
        dict(key="calice", x=20, y=4.5, optional=True,
             title=("Calice intriqué", "Entangled Chalice"),
             desc=[("Une larme de ghast infusée de 10 000 mB de sang (infuseur de palier 3) devient une larme corrompue, cœur des &ccalices intriqués&r : "
                    "deux calices partagent le même sang, où qu'ils soient.",
                    "A ghast tear infused with 10,000 mB of blood (tier 3 infuser) becomes a corrupted tear, the heart of &cEntangled Chalices&r: two "
                    "chalices share the same blood, wherever they are."),
                   ("Remplace l'or central de la recette par un calice existant pour agrandir le réseau.",
                    "Replace the recipe's central gold with an existing chalice to expand the network.")],
             tasks=[("item", E + "entangled_chalice")],
             deps=["promesse3"]),
        # --- Promesses ----------------------------------------------------------------
        dict(key="bol", x=12, y=2.5,
             title=("Bol de promesses", "Bowl of Promises"),
             desc=[("Deux gemmes de pouvoir font un bol vide ; deux gemmes écrasées le saupoudrent ; l'infuseur le "
                    "remplit pour 5 000 mB. Le bol n'est pas consommé dans les recettes de promesses.",
                    "Two power gems make an empty bowl; two crushed gems dust it; the infuser fills it for 5,000 mB. "
                    "The bowl is not used up in promise recipes."),
                   ("Chaque palier d'infuseur donne un bol plus fort, nécessaire aux promesses suivantes.",
                    "Each infuser tier gives a stronger bowl, needed for the next promises.")],
             tasks=[("item", E + "bowl_of_promises_tier1")],
             deps=["infuseur", "gemme_ecrasee"]),
        dict(key="accepteur", x=14, y=2.5,
             title=("Accepteur de promesse", "Promise Acceptor"),
             desc=[("Un bloc de fer infusé de 10 000 mB de sang devient un &7accepteur de promesse en fer&r. "
                    "L'or (40 000 mB) et le diamant suivront pour les paliers supérieurs.",
                    "An iron block infused with 10,000 mB of blood becomes an &7Iron Promise Acceptor&r. "
                    "Gold (40,000 mB) and diamond follow for the higher tiers."),
                   ("C'est là que le sang commence à couler à flots : branche ta ferme sur l'infuseur.",
                    "This is where blood starts flowing in earnest: hook your farm up to the infuser.")],
             tasks=[("item", E + "promise_acceptor_iron")],
             deps=["bol"]),
        dict(key="promesse1", x=16, y=2.5, shape="hexagon",
             title=("Promesse de ténacité I", "Promise of Tenacity I"),
             desc=[("Bol de promesses, accepteur en fer et œil d'araignée. Posée dans l'emplacement d'amélioration de "
                    "l'infuseur, elle le passe au palier 1 et double son réservoir.",
                    "Bowl of promises, iron acceptor and spider eye. Placed in the infuser's upgrade slot, it raises it "
                    "to tier 1 and doubles its tank."),
                   ("Elle sert aussi aux recettes de palier inférieur : pas besoin de la retirer.",
                    "It also works for lower-tier recipes: no need to remove it.")],
             tasks=[("item", E + "promise_tier_1")],
             deps=["accepteur"],
             rewards=[("xp", 150)]),
        dict(key="promesse2", x=18, y=2.5, shape="hexagon",
             title=("Promesse de ténacité II", "Promise of Tenacity II"),
             desc=[("Bol de palier 1 ou plus, accepteur en or et perle de l'Ender : palier 2, réservoir ×4.",
                    "Tier 1+ bowl, gold acceptor and ender pearl: tier 2, tank ×4."),
                   ("Le palier 2 débloque les briques de sang sombres, indispensables au four spirituel.",
                    "Tier 2 unlocks dark blood bricks, which the spirit furnace needs.")],
             tasks=[("item", E + "promise_tier_2")],
             deps=["promesse1"],
             rewards=[("xp", 250)]),
        dict(key="promesse3", x=20, y=2.5, shape="hexagon",
             title=("Promesse de ténacité III", "Promise of Tenacity III"),
             desc=[("Bol de palier 2 ou plus, accepteur en diamant et œil de l'Ender : palier 3, réservoir ×8.",
                    "Tier 2+ bowl, diamond acceptor and eye of ender: tier 3, tank ×8."),
                   ("Seul ce palier permet d'infuser la garmonbozia.",
                    "Only this tier can infuse garmonbozia.")],
             tasks=[("item", E + "promise_tier_3")],
             deps=["promesse2"],
             rewards=[("xp", 400)]),
        dict(key="vitesse", x=16, y=4.5,
             title=("Promesses de vitesse et de productivité", "Velocity and Productivity Promises"),
             desc=[("Accepteur en fer + bloc de redstone : la machine va deux fois plus vite. Accepteur en fer + bloc "
                    "de lapis : elle consomme un tiers de sang en moins.",
                    "Iron acceptor + redstone block: the machine runs twice as fast. Iron acceptor + lapis block: it "
                    "uses a third less blood."),
                   ("Remplis les emplacements libres de l'infuseur avec ces deux-là.",
                    "Fill the infuser's free slots with these two.")],
             tasks=[("item", E + "promise_speed_0"), ("item", E + "promise_efficiency_0")],
             deps=["promesse1"]),
        dict(key="anneau_effort", x=18, y=4.5, optional=True,
             title=("Anneau sans effort", "Effortless Ring"),
             desc=[("Les deux promesses précédentes, de l'or et du fer : un anneau qui fait marcher plus vite, sauter "
                    "plus haut et monter les marches tout seul, depuis l'inventaire.",
                    "The two previous promises, gold and iron: a ring that makes you walk faster, jump higher and step "
                    "up blocks automatically, from your inventory.")],
             tasks=[("item", E + "effortless_ring")],
             deps=["vitesse"]),
        # --- Esprits vengeurs ---------------------------------------------------------
        dict(key="anneau", x=2, y=-4.5,
             title=("Anneau de vengeance", "Vengeance Ring"),
             desc=[("Quand une créature meurt, son &5esprit vengeur&r peut rester. L'&5anneau de vengeance&r (fer et "
                    "gemmes écrasées) les rend visibles… et les attire.",
                    "When a creature dies, its &5Vengeance Spirit&r may linger. The &5Vengeance Ring&r (iron and "
                    "crushed gems) makes them visible… and attracts them."),
                   ("Accroupi + clic droit pour activer son bonus : de bons pouvoirs, mais des esprits en colère.",
                    "Sneak + right-click to toggle its boost: nice powers, but angry spirits.")],
             tasks=[("item", E + "vengeance_ring")],
             deps=["gemme_ecrasee"]),
        dict(key="focus", x=4, y=-4.5,
             title=("Focus de vengeance", "Vengeance Focus"),
             desc=[("L'anneau entouré de fer et de gemmes écrasées devient un &5focus&r. Vise un esprit et maintiens le "
                    "clic droit pour le figer.",
                    "The ring surrounded by iron and crushed gems becomes a &5Focus&r. Aim at a spirit and hold "
                    "right-click to freeze it."),
                   ("Un esprit figé peut être aspiré par une boîte des mystères éternels.",
                    "A frozen spirit can be sucked into a box of eternal closure.")],
             tasks=[("item", E + "vengeance_focus")],
             deps=["anneau"]),
        dict(key="boite", x=6, y=-4.5, shape="square",
             title=("Boîte des mystères éternels", "Box of Eternal Closure"),
             desc=[("Gemmes écrasées, potions de faiblesse et un coffre de l'Ender. Pose la boîte, fige un esprit avec "
                    "le focus près d'elle : elle l'enferme pour toujours.",
                    "Crushed gems, weakness potions and an ender chest. Place the box, freeze a spirit near it with the "
                    "focus: it locks it away forever."),
                   ("On en trouve aussi, avec des esprits dégradés, au fil de l'exploration. Chaque boîte remplie sert "
                    "au four spirituel ou au réanimateur.",
                    "You can also find some, with degraded spirits, while exploring. Each filled box feeds the spirit "
                    "furnace or the reanimator.")],
             tasks=[("item", E + "box_of_eternal_closure")],
             deps=["focus"]),
        dict(key="reanimateur", x=8, y=-4.5,
             title=("Réanimateur spirituel", "Spirit Reanimator"),
             desc=[("Avec une boîte remplie, un œuf et du sang, le &5réanimateur&r enferme l'esprit dans un œuf "
                    "d'apparition. L'esprit est consommé : une boîte, un œuf.",
                    "With a filled box, an egg and blood, the &5Reanimator&r locks the spirit into a spawn egg. The "
                    "spirit is used up: one box, one egg."),
                   ("Certaines créatures refusent d'entrer dans l'œuf. Teste avant d'en capturer dix.",
                    "Some creatures refuse to enter the egg. Test before catching ten.")],
             tasks=[("item", E + "spirit_reanimator")],
             deps=["boite", "coeur"]),
        dict(key="focus_percant", x=6, y=-6.5,
             title=("Focus perçant", "Piercing Vengeance Focus"),
             desc=[("Les esprits craignent tout ce qui touche à la « fin ». Cristaux de l'End, chorus éclaté et orbes de "
                    "sang remplis (10 000 mB chacun) autour du focus : il peut enfin les blesser.",
                    "Spirits fear anything related to 'endings'. End crystals, popped chorus and filled blood orbs "
                    "(10,000 mB each) around the focus: it can finally hurt them."),
                   ("Un esprit tué lâche ce que portait son ancien corps et de l'essence de vengeance.",
                    "A killed spirit drops what its former body carried, plus vengeance essence.")],
             tasks=[("item", E + "piercing_vengeance_focus")],
             deps=["focus", "infuseur"]),
        dict(key="essence", x=8, y=-6.5,
             title=("Essence de vengeance", "Vengeance Essence"),
             desc=[("Ramasse l'&5essence de vengeance&r laissée par les esprits tués au focus perçant. Huit gemmes "
                    "écrasées autour la matérialisent.",
                    "Pick up the &5Vengeance Essence&r left by spirits killed with the piercing focus. Eight crushed "
                    "gems around it materialize it."),
                   ("L'essence matérialisée est la base de la garmonbozia.",
                    "Materialized essence is the base of garmonbozia.")],
             tasks=[("item", E + "vengeance_essence_materialized")],
             deps=["focus_percant"]),
        dict(key="four", x=18, y=0, shape="gear", size=1.5,
             title=("Four spirituel", "Spirit Furnace"),
             desc=[("Construis un cube creux en &cbriques de sang sombres&r (infuseur de palier 2) assez grand pour la "
                    "créature voulue (3×4 pour un zombie), avec un &5four spirituel&r dans la paroi.",
                    "Build a hollow cube of &cDark Blood Bricks&r (tier 2 infuser) big enough for the creature you want "
                    "(3×4 for a zombie), with a &5Spirit Furnace&r in the wall."),
                   ("Mets une boîte remplie et du sang : il ranime l'esprit, le cuit aussitôt et garde son butin. "
                    "La boîte n'est jamais vidée : butin infini.",
                    "Add a filled box and blood: it revives the spirit, cooks it immediately and keeps the loot. "
                    "The box is never emptied: endless loot.")],
             tasks=[("item", E + "spirit_furnace"), ("item", E + "dark_blood_brick", 16)],
             deps=["promesse2", "boite"],
             rewards=[("xp", 300)]),
        # --- Outils -------------------------------------------------------------------
        dict(key="balai", x=14, y=-2, shape="pentagon",
             title=("Le balai", "The Broom"),
             desc=[("Un manche, une brosse et un embout (bâtons et gemmes écrasées) assemblés à l'établi donnent un "
                    "&5balai&r volant, qui consomme du sang en vol.",
                    "A rod, a brush and a cap (dark sticks and crushed gems) combined in a crafting grid give a flying "
                    "&5Broom&r, which burns blood while flying."),
                   ("Chaque matériau de pièce change ses statistiques, et des modificateurs s'ajoutent à l'établi. "
                    "L'info-bulle de chaque pièce t'aide à choisir.",
                    "Each part's material changes its stats, and modifiers are added in a crafting grid. Each part's "
                    "tooltip helps you choose.")],
             tasks=[("item", E + "broom")],
             deps=["bois", "infuseur"],
             rewards=[("xp", 200)]),
        dict(key="perle", x=16, y=-2,
             title=("Perle de téléportation sanglante", "Blood Pearl of Teleportation"),
             desc=[("Perles de l'Ender et gemmes de pouvoir : une perle réutilisable qui consomme du sang au lieu de "
                    "disparaître.",
                    "Ender pearls and power gems: a reusable pearl that spends blood instead of disappearing.")],
             tasks=[("item", E + "blood_pearl_of_teleportation")],
             deps=["infuseur"]),
        dict(key="epee", x=12, y=-4.5,
             title=("Épée des veines", "Vein Sword"),
             desc=[("Gemmes de pouvoir, bâton sombre et pointes. Elle augmente le sang récolté par l'extracteur et "
                    "arrive avec Butin déjà appliqué.",
                    "Power gems, a dark stick and spikes. It boosts the blood your extractor collects and comes with "
                    "Looting already applied.")],
             tasks=[("item", E + "vein_sword")],
             deps=["bois"]),
        dict(key="pioche", x=14, y=-4.5,
             title=("Pioche de vengeance", "Vengeance Pickaxe"),
             desc=[("Éclats de sang durci, diamants et bâtons sombres : elle sort de l'établi avec &6Fortune V&r… et "
                    "la malédiction de vengeance, qui fait apparaître des esprits quand tu mines.",
                    "Hardened blood shards, diamonds and dark sticks: it comes out of the crafting grid with "
                    "&6Fortune V&r… and the curse of vengeance, which spawns spirits as you mine."),
                   ("Sa durabilité est faible : garde-la pour les minerais précieux et range-la dans le coffre de sang.",
                    "Its durability is low: save it for precious ores and keep it in the blood chest.")],
             tasks=[("item", E + "vengeance_pickaxe")],
             deps=["bois"]),
        # --- Fin ----------------------------------------------------------------------
        dict(key="garmonbozia", x=22, y=0, shape="gear", size=2,
             title=("Garmonbozia", "Garmonbozia"),
             desc=[("L'essence de vengeance matérialisée, infusée de 50 000 mB de sang dans un infuseur de palier 3, "
                    "donne la &4garmonbozia&r, « douleur et chagrin » en forme de maïs à la crème.",
                    "Materialized vengeance essence, infused with 50,000 mB of blood in a tier 3 infuser, gives "
                    "&4Garmonbozia&r, 'pain and sorrow' in creamed-corn form."),
                   ("C'est le matériau de fin du mod : masse de destruction, lunettes spectrales et autres objets "
                    "ultimes en dépendent.",
                    "It's the mod's endgame material: the mace of destruction, spectral glasses and other ultimate "
                    "items depend on it.")],
             tasks=[("item", E + "garmonbozia")],
             deps=["promesse3", "essence"],
             rewards=[("xp", 1000)]),
        dict(key="lunettes", x=22, y=2.5, optional=True,
             title=("Lunettes spectrales", "Spectral Glasses"),
             desc=[("Deux anneaux de vengeance et une garmonbozia : avec ces lunettes, tu vois les esprits sans qu'ils "
                    "te voient, sauf s'ils te traquaient déjà.",
                    "Two vengeance rings and a garmonbozia: with these glasses you see spirits without them seeing "
                    "you, unless they were already hunting you.")],
             tasks=[("item", E + "spectral_glasses")],
             deps=["garmonbozia", "anneau"]),
    ],
)
