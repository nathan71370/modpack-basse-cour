"""Onglet Le monde : l'aventure du jeu de base, avec les outils d'exploration du pack."""

CHAPTER = dict(
    id="monde",
    group="aventure",
    title=("Le monde", "The World"),
    subtitle=("Nether, End, océans et profondeurs", "Nether, End, oceans and depths"),
    icon="minecraft:filled_map",
    quests=[
        dict(key="debut", x=0, y=0, shape="hexagon", size=1.5,
             title=("Partir à l'aventure", "Off on an Adventure"),
             desc=[("Cet onglet donne un fil à l'aventure du jeu de base : Nether, End, monuments, manoirs, "
                    "chambres des épreuves, cité antique. Les autres onglets « aventure » s'appuient dessus.",
                    "This tab threads through the vanilla adventure: Nether, End, monuments, mansions, trial "
                    "chambers, ancient city. The other \"adventure\" tabs build on it."),
                   ("Une boussole et une carte d'abord. Avec plus de 280 mods, le monde est grand et rempli de "
                    "nouvelles structures : note tes coordonnées.",
                    "A compass and a map first. With over 280 mods, the world is big and full of new structures: "
                    "write down your coordinates.")],
             tasks=[("item", "minecraft:compass"), ("item", "minecraft:map")],
             rewards=[("xp", 50), ("item", "minecraft:bread", 8)]),

        # ------------------------------------------------------------------ outils d'exploration
        dict(key="ex_nature", x=-2, y=-2,
             title=("La boussole naturelle", "Nature's Compass"),
             desc=[("Choisis un biome dans sa liste : elle pointe vers le plus proche. Indispensable avec tous les "
                    "biomes ajoutés par le pack.",
                    "Pick a biome from its list: it points to the nearest one. Essential with all the biomes the "
                    "pack adds."),
                   ("La recette est dans JEI. Elle cherche dans un grand rayon, laisse-lui quelques secondes.",
                    "The recipe is in JEI. It searches a large radius, give it a few seconds.")],
             tasks=[("item", "naturescompass:naturescompass")],
             deps=["debut"]),
        dict(key="ex_bop", x=-4, y=-1,
             title=("Biomes O' Plenty", "Biomes O' Plenty"), same_title=True,
             desc=[("Forêts de séquoias, palmeraies, prairies de lavande, marais… Biomes O' Plenty ajoute des "
                    "dizaines de biomes et leurs bois.",
                    "Redwood forests, palm groves, lavender fields, bogs… Biomes O' Plenty adds dozens of biomes and "
                    "their woods."),
                   ("Sers-toi de la boussole naturelle pour viser un biome précis plutôt que d'errer.",
                    "Use Nature's Compass to aim for a specific biome instead of wandering.")],
             tasks=[("item", "biomesoplenty:redwood_log", 16), ("item", "biomesoplenty:palm_log", 16)],
             deps=["ex_nature"], optional=True),
        dict(key="ex_ru", x=-4, y=-3,
             title=("Regions Unexplored", "Regions Unexplored"), same_title=True,
             desc=[("L'autre grand mod de biomes du pack : baobabs, eucalyptus, falaises de craie, forêts "
                    "d'érables… Ses arbres ont des formes bien à eux.",
                    "The pack's other big biome mod: baobabs, eucalyptus, chalk cliffs, maple forests… Its trees "
                    "have shapes of their own."),
                   ("Ramène des pousses : la plupart se replantent chez toi.",
                    "Bring saplings back: most of them can be replanted at home.")],
             tasks=[("item", "regions_unexplored:baobab_log", 16), ("item", "regions_unexplored:eucalyptus_log", 16)],
             deps=["ex_nature"], optional=True),
        dict(key="ex_explorer", x=-2, y=-4,
             title=("La boussole d'explorateur", "Explorer's Compass"),
             desc=[("Comme la boussole naturelle, mais pour les &6structures&r : villages, manoirs, monuments, "
                    "chambres des épreuves, et celles des mods (donjons de Cataclysm, etc.).",
                    "Like Nature's Compass, but for &6structures&r: villages, mansions, monuments, trial chambers, "
                    "and modded ones (Cataclysm dungeons, etc.)."),
                   ("Pour les donjons de Cataclysm, les yeux de repérage du mod restent plus pratiques.",
                    "For Cataclysm dungeons, the mod's locator eyes are still handier.")],
             tasks=[("item", "explorerscompass:explorerscompass")],
             deps=["debut"]),
        dict(key="ex_lootr", x=-4, y=-5,
             title=("Des coffres pour tout le monde", "Chests for Everyone"),
             desc=[("Grâce à &6Lootr&r, les coffres générés dans le monde (donjons, temples, épaves…) ont un butin "
                    "différent pour chaque joueur. Pas besoin de se battre pour arriver le premier.",
                    "Thanks to &6Lootr&r, chests generated in the world (dungeons, temples, wrecks…) have separate "
                    "loot for each player. No need to race to be first."),
                   ("Un coffre déjà ouvert par un ami reste plein pour toi : fouille tout, même derrière les autres.",
                    "A chest already opened by a friend is still full for you: search everything, even behind "
                    "the others.")],
             tasks=[("check", ("J'ai ouvert un coffre Lootr", "I opened a Lootr chest"))],
             icon="lootr:lootr_chest",
             deps=["ex_explorer"]),

        # ------------------------------------------------------------------ Nether
        dict(key="ne_obsidienne", x=2, y=0,
             title=("Un cadre d'obsidienne", "An Obsidian Frame"),
             desc=[("Dix blocs d'obsidienne (quatorze avec les coins) et un briquet : le portail du Nether. Une "
                    "pioche en diamant est nécessaire pour la miner.",
                    "Ten obsidian blocks (fourteen with corners) and flint and steel: the Nether portal. You need a "
                    "diamond pickaxe to mine it."),
                   ("Astuce : verse de l'eau sur de la lave source pour la créer sur place.",
                    "Tip: pour water onto source lava to make it on the spot.")],
             tasks=[("item", "minecraft:obsidian", 10), ("item", "minecraft:flint_and_steel")],
             deps=["debut"]),
        dict(key="ne_entree", x=4, y=0, shape="hexagon", size=1.5,
             title=("Le Nether", "The Nether"),
             desc=[("Un monde de lave et de feu. Un bloc parcouru dans le Nether vaut huit blocs dans le monde "
                    "normal : idéal pour voyager vite.",
                    "A world of lava and fire. One block travelled in the Nether equals eight in the overworld: "
                    "great for fast travel."),
                   ("Porte au moins une pièce d'armure en or, sinon les piglins t'attaquent. Ne dors jamais dans "
                    "un lit ici : il explose.",
                    "Wear at least one piece of gold armor, or piglins attack you. Never sleep in a bed here: it "
                    "explodes.")],
             tasks=[("dim", "minecraft:the_nether")],
             icon="minecraft:netherrack",
             deps=["ne_obsidienne"],
             rewards=[("xp", 100), ("item", "minecraft:golden_helmet")]),
        dict(key="ne_troc", x=6, y=0.5,
             title=("Troc avec les piglins", "Bartering with Piglins"),
             desc=[("Jette un lingot d'or à un piglin : il te rend un objet au hasard. Perles de l'Ender, "
                    "obsidienne pleureuse, potions de résistance au feu…",
                    "Throw a gold ingot to a piglin: it gives you back a random item. Ender pearls, crying obsidian, "
                    "fire resistance potions…"),
                   ("Les perles obtenues ainsi évitent de chasser les endermen pour les yeux de l'Ender.",
                    "Pearls from bartering save you from hunting endermen for Eyes of Ender.")],
             tasks=[("item", "minecraft:ender_pearl", 8)],
             deps=["ne_entree"]),
        dict(key="ne_forteresse", x=6, y=-1.5,
             title=("La forteresse", "The Fortress"),
             desc=[("Ces ponts de briques sombres abritent des blazes. Leurs bâtons donnent la poudre de blaze : "
                    "alambic, yeux de l'Ender, et plusieurs yeux de Cataclysm.",
                    "These dark brick bridges house blazes. Their rods give blaze powder: brewing stand, Eyes of "
                    "Ender, and several Cataclysm eyes."),
                   ("Combats les blazes avec boules de neige ou arc, et une potion de résistance au feu. La "
                    "verrue du Nether pousse dans les escaliers des forteresses.",
                    "Fight blazes with snowballs or a bow, and a fire resistance potion. Nether wart grows by the "
                    "fortress stairways.")],
             tasks=[("kill", "minecraft:blaze", 5), ("item", "minecraft:blaze_rod", 6)],
             deps=["ne_entree"]),
        dict(key="ne_wsquel", x=8, y=-1.5,
             title=("Crânes de squelette wither", "Wither Skeleton Skulls"),
             desc=[("Les squelettes wither des forteresses lâchent rarement leur crâne. Il en faut trois pour "
                    "invoquer le Wither.",
                    "Wither skeletons in fortresses rarely drop their skull. You need three to summon the Wither."),
                   ("Une épée avec Butin augmente nettement les chances. Leurs coups flétrissent : garde du lait.",
                    "A Looting sword greatly improves the odds. Their hits wither you: keep milk.")],
             tasks=[("kill", "minecraft:wither_skeleton", 5), ("item", "minecraft:wither_skeleton_skull", 3)],
             deps=["ne_forteresse"]),
        dict(key="ne_wither", x=10, y=-1.5, shape="diamond", size=2,
             title=("Le Wither", "The Wither"),
             desc=[("Sable des âmes en T, les trois crânes dessus : le Wither naît en explosant. Combats-le loin de "
                    "ta base, idéalement sous terre ou dans le Nether, où il ne peut pas fuir dans le ciel.",
                    "Soul sand in a T, the three skulls on top: the Wither spawns with an explosion. Fight it far "
                    "from your base, ideally underground or in the Nether, where it can't flee into the sky."),
                   ("À mi-vie, il devient insensible aux flèches : passe à l'épée (Châtiment fait des merveilles).",
                    "At half health it becomes immune to arrows: switch to a sword (Smite works wonders).")],
             tasks=[("kill", "minecraft:wither")],
             deps=["ne_wsquel"],
             rewards=[("xp", 500)]),
        dict(key="ne_etoile", x=12, y=-1.5, shape="gear",
             title=("L'étoile du Nether", "The Nether Star"),
             desc=[("Le butin du Wither. Elle réveille le Harbinger de Cataclysm et sert dans la filière maison.",
                    "The Wither's loot. It wakes Cataclysm's Harbinger and is used in the pack's own line."),
                   ("Une seule étoile suffit pour démarrer la &6poule étoile du Nether&r de Roost : ensuite, "
                    "elle les pond, et plus besoin de refaire le Wither.",
                    "A single star is enough to start Roost's &6Nether Star chicken&r: it then lays them, and you "
                    "never need to fight the Wither again.")],
             tasks=[("item", "minecraft:nether_star")],
             deps=["ne_wither"],
             rewards=[("xp", 100)]),
        dict(key="ne_balise", x=14, y=-1.5,
             title=("Une balise", "A Beacon"),
             desc=[("Étoile du Nether, obsidienne et verre, sur une pyramide de blocs de minerai. Elle donne "
                    "célérité, vitesse ou force à toute la base.",
                    "Nether star, obsidian and glass, on a pyramid of ore blocks. It gives haste, speed or strength "
                    "to the whole base.")],
             tasks=[("item", "minecraft:beacon")],
             deps=["ne_etoile"], optional=True),
        dict(key="ne_bastion", x=8, y=1.5, shape="square",
             title=("Le bastion", "The Bastion"),
             desc=[("Des ruines de blackstone pleines de piglins et de brutes, qui ne se calment pas avec l'or. "
                    "Les coffres valent le détour : blocs d'or, débris antiques, modèles de forge.",
                    "Blackstone ruins full of piglins and brutes, which gold won't calm down. The chests are worth "
                    "it: gold blocks, ancient debris, smithing templates."),
                   ("Avec Lootr, chaque joueur a son propre butin : venez à plusieurs.",
                    "With Lootr each player gets their own loot: come as a group.")],
             tasks=[("kill", "minecraft:piglin_brute")],
             deps=["ne_troc"],
             rewards=[("xp", 150)]),
        dict(key="ne_debris", x=8, y=0,
             title=("Débris antiques", "Ancient Debris"),
             desc=[("Enfouis vers le niveau Y 15 du Nether, insensibles aux explosions. Les lits et les ancres "
                    "explosent dans le Nether : de quoi creuser vite… avec prudence.",
                    "Buried around Y 15 in the Nether, immune to explosions. Beds and anchors explode in the "
                    "Nether: a fast way to dig… carefully."),
                   ("Fondu, un débris donne un fragment de netherite.",
                    "Smelted, one debris gives one netherite scrap.")],
             tasks=[("item", "minecraft:ancient_debris", 4)],
             deps=["ne_entree"]),
        dict(key="ne_netherite", x=10, y=0.5,
             title=("Lingot de netherite", "Netherite Ingot"),
             desc=[("Quatre fragments et quatre lingots d'or. Le métal le plus solide du jeu de base, qui ne brûle "
                    "pas dans la lave.",
                    "Four scraps and four gold ingots. The toughest vanilla metal, which doesn't burn in lava."),
                   ("Les fragments servent aussi aux yeux de flamme et monstrueux de Cataclysm.",
                    "Scraps are also used for Cataclysm's flame and monstrous eyes.")],
             tasks=[("item", "minecraft:netherite_ingot")],
             deps=["ne_debris"],
             rewards=[("xp", 150)]),
        dict(key="ne_modele", x=10, y=2.5,
             title=("Modèle d'amélioration", "Upgrade Template"),
             desc=[("Trouvé dans les coffres de bastion. Duplique-le dès que possible : sept diamants, un bloc de "
                    "netherrack et le modèle donnent deux modèles.",
                    "Found in bastion chests. Duplicate it as soon as possible: seven diamonds, a netherrack block "
                    "and the template give two templates.")],
             tasks=[("item", "minecraft:netherite_upgrade_smithing_template")],
             deps=["ne_bastion"]),
        dict(key="ne_armure", x=12, y=1.5,
             title=("Armure en netherite", "Netherite Armor"),
             desc=[("Table de forgeron : pièce en diamant + modèle + lingot de netherite. Tu gardes tes "
                    "enchantements.",
                    "Smithing table: diamond piece + template + netherite ingot. You keep your enchantments."),
                   ("C'est la base des armures de boss de Cataclysm (ignitium, cursium) et de Born in Chaos.",
                    "It's the base for Cataclysm's boss armors (ignitium, cursium) and Born in Chaos's.")],
             tasks=[("item", "minecraft:netherite_chestplate")],
             deps=["ne_netherite", "ne_modele"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------------ End
        dict(key="en_yeux", x=8, y=-3.5,
             title=("Yeux de l'Ender", "Eyes of Ender"),
             desc=[("Perle de l'Ender + poudre de blaze. Lancé, l'œil file vers la forteresse la plus proche. Il en "
                    "faut jusqu'à douze pour remplir le portail, plus ceux qui se brisent en route.",
                    "Ender pearl + blaze powder. Thrown, the eye flies toward the nearest stronghold. You need up to "
                    "twelve to fill the portal, plus the ones that break on the way.")],
             tasks=[("item", "minecraft:ender_eye", 12)],
             deps=["ne_forteresse"]),
        dict(key="en_fort", x=10, y=-4,
             title=("La forteresse souterraine", "The Stronghold"),
             desc=[("Là où l'œil plonge dans le sol, creuse : la forteresse cache une salle avec le portail de "
                    "l'End, souvent à moitié rempli.",
                    "Where the eye dives into the ground, dig: the stronghold hides a room with the End portal, "
                    "often half filled."),
                   ("Pose les yeux manquants, mais ne saute pas encore : prépare d'abord ton équipement.",
                    "Place the missing eyes, but don't jump in yet: prepare your gear first.")],
             tasks=[("check", ("J'ai trouvé et activé le portail de l'End", "I found and activated the End portal"))],
             icon="minecraft:end_portal_frame",
             deps=["en_yeux"]),
        dict(key="en_end", x=12, y=-4, shape="hexagon", size=1.5,
             title=("L'End", "The End"),
             desc=[("Une île dans le vide, des endermen partout et le dragon au-dessus des piliers. Tomber dans le "
                    "vide, c'est perdre tout son inventaire.",
                    "An island in the void, endermen everywhere and the dragon above the pillars. Falling into "
                    "the void means losing your whole inventory."),
                   ("Apporte des blocs, une citrouille sculptée (pour regarder les endermen), un arc et beaucoup "
                    "de flèches.",
                    "Bring blocks, a carved pumpkin (to look at endermen), a bow and lots of arrows.")],
             tasks=[("dim", "minecraft:the_end")],
             icon="minecraft:end_stone",
             deps=["en_fort"],
             rewards=[("xp", 100)]),
        dict(key="en_dragon", x=14, y=-4, shape="diamond", size=2,
             title=("Le dragon de l'Ender", "The Ender Dragon"),
             desc=[("Détruis d'abord les cristaux au sommet des piliers (ceux en cage se cassent en grimpant). "
                    "Ensuite, frappe le dragon quand il se pose sur le portail.",
                    "First destroy the crystals atop the pillars (caged ones need a climb). Then hit the dragon "
                    "when it lands on the portal."),
                   ("Son souffle reste au sol : ne reste pas dans le nuage violet. C'est l'un des deux boss du "
                    "chapitre 6 de la filière.",
                    "Its breath lingers on the ground: don't stand in the purple cloud. It's one of the two bosses "
                    "of chapter 6 of the Line.")],
             tasks=[("kill", "minecraft:ender_dragon")],
             deps=["en_end"],
             rewards=[("xp", 500)]),
        dict(key="en_oeuf", x=16, y=-5.5, shape="gear",
             title=("L'œuf de dragon", "The Dragon Egg"),
             desc=[("Il apparaît sur le portail après le premier combat, et il n'y en a &cqu'un seul&r par monde. "
                    "Ne le frappe pas : il se téléporte. Pousse-le avec un piston ou fais-le tomber sur une torche.",
                    "It appears on the portal after the first fight, and there is &conly one&r per world. Don't hit "
                    "it: it teleports. Push it with a piston or drop it onto a torch."),
                   ("Garde-le précieusement : le contrôleur de la &6Couveuse stellaire&r (« Stellar Incubator », "
                    "la grande œuvre de « La filière ») l'exige. Mettez-vous d'accord sur qui le garde.",
                    "Keep it safe: the &6Stellar Incubator&r controller (the great work of \"The Line\") requires "
                    "it. Agree on who keeps it.")],
             tasks=[("item", "minecraft:dragon_egg")],
             deps=["en_dragon"],
             rewards=[("xp", 200)]),
        dict(key="en_villes", x=16, y=-3,
             title=("Les cités de l'End", "End Cities"),
             desc=[("Lance une perle dans le passage qui apparaît après le dragon : tu arrives aux îles extérieures. "
                    "Les cités y sont gardées par des shulkers qui te font léviter.",
                    "Throw a pearl into the gateway that appears after the dragon: you reach the outer islands. "
                    "Cities there are guarded by shulkers that make you levitate."),
                   ("Du lait coupe la lévitation… ou attends au sol. Les carapaces font les boîtes "
                    "de shulker et l'œil du vide de Cataclysm.",
                    "Milk cancels levitation… or wait it out on solid ground. Shells make shulker boxes and "
                    "Cataclysm's Eye of Void.")],
             tasks=[("kill", "minecraft:shulker", 5), ("item", "minecraft:shulker_shell", 4)],
             deps=["en_dragon"]),
        dict(key="en_elytres", x=18, y=-3, shape="pentagon",
             title=("Les élytres", "The Elytra"),
             desc=[("Certaines cités ont un navire amarré : les élytres y sont accrochées au mur, gardées par un "
                    "shulker. Avec Lootr, chaque joueur peut prendre les siennes dans le même navire.",
                    "Some cities have a docked ship: the elytra hang on its wall, guarded by a shulker. With Lootr, each "
                    "player can take their own from the same ship."),
                   ("Fusées de feu d'artifice pour la propulsion, et Solidité + Raccommodage pour la durée.",
                    "Firework rockets for propulsion, and Unbreaking + Mending for durability.")],
             tasks=[("item", "minecraft:elytra")],
             deps=["en_villes"],
             rewards=[("xp", 200), ("item", "minecraft:firework_rocket", 16)]),
        dict(key="en_boite", x=18, y=-1.5,
             title=("Boîte de shulker", "Shulker Box"),
             desc=[("Deux carapaces et un coffre : un coffre transportable qui garde son contenu quand on le casse.",
                    "Two shells and a chest: a portable chest that keeps its contents when broken."),
                   ("Fais tuer des shulkers par d'autres shulkers pour les multiplier si tu en veux beaucoup.",
                    "Have shulkers hit each other to multiply them if you want a lot.")],
             tasks=[("item", "minecraft:shulker_box")],
             deps=["en_villes"], optional=True),

        # ------------------------------------------------------------------ océans
        dict(key="oc_tresor", x=2, y=4,
             title=("Trésor enfoui", "Buried Treasure"),
             desc=[("Les cartes au trésor des épaves et des ruines sous-marines mènent à un coffre enterré, avec "
                    "un &6cœur de la mer&r.",
                    "Treasure maps from shipwrecks and ocean ruins lead to a buried chest holding a &6Heart of the "
                    "Sea&r."),
                   ("Le X est précis à quelques blocs : creuse sous la plage ou le sable du fond.",
                    "The X is accurate to a few blocks: dig under the beach or the seabed sand.")],
             tasks=[("item", "minecraft:heart_of_the_sea")],
             deps=["debut"]),
        dict(key="oc_conduit", x=4, y=5.5,
             title=("Le conduit", "The Conduit"),
             desc=[("Cœur de la mer + huit coquilles de nautile (les noyés en tiennent parfois). Posé dans un cadre "
                    "de prismarine sous l'eau, il donne respiration et vision et attaque les monstres proches.",
                    "Heart of the Sea + eight nautilus shells (drowned sometimes hold them). Placed in a prismarine "
                    "frame underwater, it grants breathing and vision and attacks nearby monsters.")],
             tasks=[("item", "minecraft:conduit")],
             deps=["oc_tresor", "oc_monument"], optional=True),
        dict(key="oc_monument", x=4, y=4, shape="diamond",
             title=("Le monument océanique", "The Ocean Monument"),
             desc=[("Un temple de prismarine en eau profonde, gardé par trois &6grands gardiens&r qui donnent la "
                    "fatigue de minage. Tue-les tous pour pouvoir miner normalement.",
                    "A prismarine temple in deep water, guarded by three &6Elder Guardians&r that inflict mining "
                    "fatigue. Kill them all to mine normally again."),
                   ("Butin : éponges, prismarine et un trésor de blocs d'or au cœur du monument.",
                    "Loot: sponges, prismarine and a stash of gold blocks at the monument's heart.")],
             tasks=[("kill", "minecraft:elder_guardian", 3), ("item", "minecraft:wet_sponge")],
             deps=["oc_tresor"],
             rewards=[("xp", 300)]),
        dict(key="oc_trident", x=6, y=4,
             title=("Le trident", "The Trident"),
             desc=[("Seuls certains noyés le lâchent, et rarement. Enchanté Impulsion, il te propulse sous la "
                    "pluie ; Loyauté le ramène ; Canalisation appelle la foudre.",
                    "Only some drowned drop it, and rarely. With Riptide it launches you in the rain; Loyalty "
                    "brings it back; Channeling calls lightning.")],
             tasks=[("item", "minecraft:trident")],
             deps=["oc_monument"], optional=True),

        # ------------------------------------------------------------------ manoir
        dict(key="ma_manoir", x=6, y=5.5, shape="square",
             title=("Le manoir des bois", "The Woodland Mansion"),
             desc=[("Perdu dans les forêts sombres, très loin du point de départ : la boussole d'explorateur évite "
                    "des heures de recherche. Les évocateurs y lâchent le &6totem d'immortalité&r.",
                    "Lost in dark forests, very far from spawn: the Explorer's Compass saves hours of searching. "
                    "Evokers there drop the &6Totem of Undying&r."),
                   ("Garde le totem en main secondaire avant chaque combat de boss.",
                    "Keep the totem in your offhand before every boss fight.")],
             tasks=[("kill", "minecraft:evoker"), ("item", "minecraft:totem_of_undying")],
             deps=["ex_explorer"],
             rewards=[("xp", 250)]),

        # ------------------------------------------------------------------ chambres des épreuves
        dict(key="tr_cle", x=2, y=7.5,
             title=("Les chambres des épreuves", "Trial Chambers"),
             desc=[("Des salles de cuivre et de tuf sous terre. Chaque générateur d'épreuve lâche une &6clé "
                    "d'épreuve&r une fois sa vague vaincue ; elle ouvre un coffre-fort une fois par joueur.",
                    "Copper and tuff halls underground. Each trial spawner drops a &6Trial Key&r once its wave is "
                    "beaten; it opens a vault once per player."),
                   ("Le nombre de monstres dépend du nombre de joueurs proches.",
                    "The number of mobs depends on how many players are nearby.")],
             tasks=[("item", "minecraft:trial_key")],
             deps=["ex_explorer"]),
        dict(key="tr_breeze", x=4, y=7.5,
             title=("La Brise", "The Breeze"),
             desc=[("Elle bondit partout et renvoie tes flèches. Ses bâtons font des charges de vent, qui te "
                    "propulsent ou repoussent les ennemis.",
                    "It bounces around and deflects your arrows. Its rods make wind charges, which launch you or "
                    "push enemies away."),
                   ("Combats-la à l'épée, collé à elle.",
                    "Fight it with a sword, up close.")],
             tasks=[("kill", "minecraft:breeze"), ("item", "minecraft:breeze_rod", 2)],
             deps=["tr_cle"]),
        dict(key="tr_omineux", x=6, y=7.5,
             title=("Épreuves funestes", "Ominous Trials"),
             desc=[("Bois une &6fiole funeste&r (lâchée par les capitaines de patrouille) avant d'entrer : les "
                    "générateurs passent en mode funeste, plus durs, et lâchent des clés d'épreuve funestes.",
                    "Drink an &6Ominous Bottle&r (dropped by patrol captains) before entering: spawners turn "
                    "ominous, harder, and drop ominous trial keys.")],
             tasks=[("item", "minecraft:ominous_trial_key")],
             deps=["tr_breeze"]),
        dict(key="tr_noyau", x=8, y=7.5,
             title=("Le noyau lourd", "The Heavy Core"),
             desc=[("Rare récompense des coffres-forts funestes. C'est le cœur de la masse.",
                    "A rare reward from ominous vaults. It's the heart of the mace."),
                   ("Chaque joueur a ses propres ouvertures de coffre-fort : à plusieurs, vous multipliez les "
                    "chances.",
                    "Each player gets their own vault openings: as a group, you multiply your chances.")],
             tasks=[("item", "minecraft:heavy_core")],
             deps=["tr_omineux"]),
        dict(key="tr_masse", x=10, y=7.5, shape="pentagon",
             title=("La masse", "The Mace"),
             desc=[("Noyau lourd + bâton de Brise. Plus tu tombes de haut avant de frapper, plus le coup est "
                    "dévastateur, et la chute ne te blesse pas.",
                    "Heavy core + breeze rod. The higher you fall before striking, the more devastating the blow, "
                    "and the fall doesn't hurt you."),
                   ("Avec une charge de vent pour remonter, c'est une arme de boss redoutable.",
                    "With a wind charge to go back up, it's a fearsome boss weapon.")],
             tasks=[("item", "minecraft:mace")],
             deps=["tr_noyau"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ cité antique
        dict(key="ac_echo", x=10, y=4.5,
             title=("La cité antique", "The Ancient City"),
             desc=[("Tout au fond, dans les abîmes obscurs : des ruines de sculk avec des coffres riches en "
                    "&6éclats d'écho&r. Avance accroupi, chaque bruit compte.",
                    "Deep down in the deep dark: sculk ruins with chests rich in &6echo shards&r. Move while "
                    "sneaking, every sound counts."),
                   ("Laine sur les capteurs, pas de course : trois cris de hurleur et le Warden arrive.",
                    "Wool over sensors, no sprinting: three shrieks and the Warden comes.")],
             tasks=[("item", "minecraft:echo_shard", 8)],
             deps=["ne_entree"]),
        dict(key="ac_boussole", x=12, y=4,
             title=("La boussole de récupération", "Recovery Compass"),
             desc=[("Huit éclats d'écho et une boussole : elle pointe vers l'endroit de ta dernière mort. Précieuse "
                    "quand on meurt loin de chez soi.",
                    "Eight echo shards and a compass: it points to where you last died. Precious when you die far "
                    "from home.")],
             tasks=[("item", "minecraft:recovery_compass")],
             deps=["ac_echo"]),
        dict(key="ac_warden", x=12, y=5.5, shape="diamond", size=1.5,
             title=("Le Warden", "The Warden"),
             desc=[("Aveugle mais à l'ouïe parfaite, il frappe à travers les boucliers et son cri sonique traverse "
                    "les murs. Le battre demande une vraie préparation.",
                    "Blind but with perfect hearing, he hits through shields and his sonic boom goes through walls. "
                    "Beating him takes real preparation."),
                   ("Distrais-le avec des boules de neige lancées ailleurs, frappe à plusieurs, et prévois une "
                    "sortie.",
                    "Distract him by throwing snowballs elsewhere, hit as a group, and plan an exit.")],
             tasks=[("kill", "minecraft:warden")],
             deps=["ac_echo"],
             rewards=[("xp", 500)]),
        dict(key="ac_coeur", x=14, y=5.5, shape="gear",
             title=("Le cœur des profondeurs", "Heart of the Deep"),
             desc=[("Avec Deeper and Darker, le Warden lâche un &6cœur des profondeurs&r. Le contrôleur de la "
                    "&6Fonderie de puces&r (« Chip Foundry », chapitre 5 de « La filière ») en exige un.",
                    "With Deeper and Darker, the Warden drops a &6Heart of the Deep&r. The &6Chip Foundry&r "
                    "controller (chapter 5 of \"The Line\") requires one."),
                   ("Ouvrir le portail de l'Autre côté, dans une cité antique, en consomme un autre : il faut donc "
                    "plusieurs Wardens.",
                    "Opening the Otherside portal, in an ancient city, uses up another: so you'll need several "
                    "Wardens.")],
             tasks=[("item", "deeperdarker:heart_of_the_deep")],
             deps=["ac_warden"],
             rewards=[("xp", 200)]),
    ],
)
