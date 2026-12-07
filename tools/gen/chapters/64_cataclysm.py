"""Onglet L_Ender's Cataclysm : les grands boss, leurs donjons et leur butin."""

CHAPTER = dict(
    id="cataclysm",
    group="aventure",
    title=("Cataclysme", "Cataclysm"),
    subtitle=("Huit donjons, huit boss, un arsenal", "Eight dungeons, eight bosses, one arsenal"),
    icon="cataclysm:ignitium_ingot",
    quests=[
        # ------------------------------------------------------------------ départ
        dict(key="debut", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le Cataclysme commence", "The Cataclysm Begins"),
             desc=[("Ce mod ajoute de grands donjons gardés chacun par un boss. Pour les trouver, on fabrique des "
                    "&6yeux de repérage&r : chacun part d'un œil de l'Ender et se lance comme lui, en volant vers "
                    "la structure correspondante.",
                    "This mod adds large dungeons, each guarded by a boss. To find them you craft &6locator eyes&r: "
                    "each one starts from an Eye of Ender and is thrown the same way, flying toward its structure."),
                   ("Fais une bonne provision d'yeux de l'Ender : un œil de repérage peut se briser en route, "
                    "comme ceux du jeu de base.",
                    "Stock up on Eyes of Ender: a locator eye can break on the way, just like vanilla ones."),
                   ("Ces boss sont durs. Viens avec une armure en diamant au minimum, de la nourriture, des potions "
                    "et, si possible, les amis.",
                    "These bosses are tough. Bring at least diamond armor, food, potions and, ideally, your friends.")],
             tasks=[("item", "minecraft:ender_eye", 4)],
             icon="cataclysm:mech_eye",
             rewards=[("xp", 50), ("item", "minecraft:ender_pearl", 4)]),

        # ------------------------------------------------------------------ désert : Vestige antique
        dict(key="oeil_desert", x=2, y=-2.5,
             title=("Œil du désert", "Eye of Desert"),
             desc=[("Il mène à la &6Pyramide maudite&r, qui n'apparaît que dans les déserts. Recette : œil de "
                    "l'Ender, or, cactus, buisson mort, os, chair putréfiée, émeraude et grès sculpté.",
                    "It leads to the &6Cursed Pyramid&r, which only spawns in deserts. Recipe: Eye of Ender, gold, "
                    "cactus, dead bush, bone, rotten flesh, emerald and chiseled sandstone."),
                   ("La pyramide est piégée : dalles qui tombent, fléchettes empoisonnées, pièges de feu. "
                    "Avance en regardant tes pieds.",
                    "The pyramid is trapped: falling floors, poison darts, fire traps. Watch your step.")],
             tasks=[("item", "cataclysm:desert_eye")],
             deps=["debut"]),
        dict(key="koboleton", x=4, y=-3.5,
             title=("Kobolosses", "Koboletons"),
             desc=[("Ces petits squelettes du désert te volent ce que tu tiens en main ! Ils lâchent des os de "
                    "koboleton et du &6métal antique&r.",
                    "These little desert skeletons steal what you hold in your hand! They drop koboleton bones "
                    "and &6ancient metal&r."),
                   ("Les gants collants (cuir, peau de lapin, boule de slime, ficelle) empêchent leurs vols. "
                    "Le Wadjet, serpent-garde de la pyramide, lâche aussi du métal antique.",
                    "Sticky Gloves (leather, rabbit hide, slimeball, string) stop their thieving. The Wadjet, "
                    "the pyramid's snake guard, also drops ancient metal.")],
             tasks=[("kill", "cataclysm:koboleton", 5), ("item", "cataclysm:ancient_metal_ingot", 2)],
             deps=["oeil_desert"]),
        dict(key="kobolediator", x=6, y=-4.5, shape="square",
             title=("Le Kobolédiateur", "The Kobolediator"),
             desc=[("Mini-boss du désert : un gladiateur squelette géant avec une lame énorme. Garde tes distances "
                    "pendant ses moulinets.",
                    "Desert mini-boss: a giant skeleton gladiator with a huge blade. Keep your distance during "
                    "his swings."),
                   ("Son crâne, des os de koboleton et du métal antique font le &6casque et le plastron de reptile "
                    "d'os&r, une bonne armure de milieu de partie.",
                    "His skull, koboleton bones and ancient metal make the &6Bone Reptile helmet and chestplate&r, "
                    "a good mid-game armor.")],
             tasks=[("kill", "cataclysm:kobolediator"), ("item", "cataclysm:bone_reptile_helmet")],
             deps=["koboleton"],
             rewards=[("xp", 100)]),
        dict(key="collier", x=6, y=-2.5,
             title=("Le collier du désert", "Necklace of the Desert"),
             desc=[("Au cœur de la Pyramide maudite, fouille le &6sable suspect&r au pinceau : c'est là que se cache "
                    "le collier qui réveille le gardien endormi.",
                    "Deep in the Cursed Pyramid, brush the &6suspicious sand&r: that's where the necklace that "
                    "wakes the sleeping guardian is hidden."),
                   ("Avec Lootr, chaque joueur a son propre butin dans les coffres : chacun peut fouiller.",
                    "With Lootr, each player gets their own loot in chests: everyone can search.")],
             tasks=[("item", "cataclysm:necklace_of_the_desert")],
             deps=["oeil_desert"]),
        dict(key="remnant", x=8, y=-2.5, shape="diamond", size=1.5,
             title=("Le Vestige antique", "The Ancient Remnant"),
             desc=[("Présente le collier au squelette géant endormi dans la pyramide pour le réveiller. Il charge, "
                    "fouette avec sa queue et lève des tempêtes de sable.",
                    "Show the necklace to the giant skeleton sleeping in the pyramid to wake it. It charges, "
                    "whips its tail and raises sandstorms."),
                   ("La salle est grande : cours en cercle et frappe quand il se retourne. Les pièges de la "
                    "pyramide restent actifs pendant le combat.",
                    "The room is big: run in circles and strike when it turns around. The pyramid's traps stay "
                    "active during the fight.")],
             tasks=[("kill", "cataclysm:ancient_remnant")],
             deps=["collier"],
             rewards=[("xp", 300)]),
        dict(key="butin_remnant", x=10, y=-2.5,
             title=("Tempête en bouteille", "Sandstorm in a Bottle"),
             desc=[("Le Vestige lâche un bloc de métal antique, son crâne et une &6tempête en bouteille&r : clic "
                    "droit pour faire tourner deux tempêtes de sable autour de toi.",
                    "The Remnant drops an ancient metal block, its skull and a &6Sandstorm in a Bottle&r: "
                    "right-click to have two sandstorms orbit around you."),
                   ("Garde la bouteille : fondue avec le gantelet du Gardien de l'Ender, elle donne le Gantelet "
                    "du maelström. Le crâne invoque un Vestige moderne, apprivoisable avec un œuf de renifleur.",
                    "Keep the bottle: fused with the Ender Guardian's gauntlet it becomes the Gauntlet of Maelstrom. "
                    "The skull summons a Modern Remnant, tamed with a sniffer egg.")],
             tasks=[("item", "cataclysm:sandstorm_in_a_bottle")],
             deps=["remnant"]),

        # ------------------------------------------------------------------ neige : Maledictus
        dict(key="oeil_maudit", x=2, y=-6,
             title=("Œil de la malédiction", "Eye of Curse"),
             desc=[("Il mène à la &6Prison gelée&r, cachée dans les plaines enneigées. Recette : œil de l'Ender, "
                    "or, os, membrane de phantom et chair putréfiée.",
                    "It leads to the &6Frosted Prison&r, hidden in snowy plains. Recipe: Eye of Ender, gold, bone, "
                    "phantom membrane and rotten flesh."),
                   ("Prends des bottes adaptées à la poudreuse ou un seau pour te sortir des pièges de neige.",
                    "Bring powder-snow-proof boots or a bucket to get out of snow traps.")],
             tasks=[("item", "cataclysm:cursed_eye")],
             deps=["debut"]),
        dict(key="draugr", x=4, y=-7,
             title=("Draugr et acier noir", "Draugr and Black Steel"),
             desc=[("Les morts-vivants nordiques de la prison lâchent des pépites et des lingots d'&6acier noir&r. "
                    "Les draugr d'élite et royaux sont nettement plus coriaces.",
                    "The prison's Norse undead drop nuggets and ingots of &6black steel&r. Elite and royal draugr "
                    "are much tougher."),
                   ("L'acier noir fait des outils solides, la targe d'acier noir, et entre dans le modèle "
                    "d'amélioration de cursium.",
                    "Black steel makes sturdy tools, the Black Steel Targe, and goes into the cursium upgrade "
                    "template.")],
             tasks=[("kill", "cataclysm:draugr", 5), ("item", "cataclysm:black_steel_ingot", 4)],
             deps=["oeil_maudit"]),
        dict(key="aptrgangr", x=6, y=-7, shape="square",
             title=("L'Aptrgangr", "The Aptrgangr"),
             desc=[("Ce géant mort-vivant garde la prison avec une hache énorme. Il lâche la &6clé étrange&r, qui "
                    "ouvre la Porte du sceau derrière laquelle repose Maledictus.",
                    "This undead giant guards the prison with a huge axe. It drops the &6Strange Key&r, which opens "
                    "the Door of Seal behind which Maledictus rests."),
                   ("Ses coups portent loin : bouclier levé, et recule quand il arme.",
                    "His blows reach far: keep your shield up and back off when he winds up.")],
             tasks=[("kill", "cataclysm:aptrgangr"), ("item", "cataclysm:strange_key")],
             deps=["draugr"],
             rewards=[("xp", 100)]),
        dict(key="maledictus", x=8, y=-7, shape="diamond", size=1.5,
             title=("Maledictus", "Maledictus"), same_title=True,
             desc=[("Derrière la Porte du sceau, la &6Pierre tombale maudite&r appelle Maledictus, un spectre "
                    "guerrier qui vole, plonge et fait pleuvoir des hallebardes fantômes.",
                    "Behind the Door of Seal, the &6Cursed Tombstone&r calls Maledictus, a ghostly warrior who "
                    "flies, dives and rains phantom halberds."),
                   ("Si la tombe répond que son pouvoir est encore faible, la prison n'est pas prête : explore-la "
                    "jusqu'au bout. Bouge sans arrêt, ses attaques au sol sont annoncées.",
                    "If the tomb says its power is still weak, the prison isn't ready: explore it to the end. "
                    "Keep moving, his ground attacks are telegraphed.")],
             tasks=[("kill", "cataclysm:maledictus")],
             deps=["aptrgangr"],
             rewards=[("xp", 400)]),
        dict(key="cursium", x=10, y=-7,
             title=("Lingot de cursium", "Cursium Ingot"),
             desc=[("Maledictus lâche 3 ou 4 lingots de &6cursium&r. Il en faut pour l'armure de cursium, mais "
                    "surtout pour l'&6Œuf stellaire&r, le but final de la filière maison (« La filière »).",
                    "Maledictus drops 3 or 4 &6cursium&r ingots. You need them for cursium armor, but above all "
                    "for the &6Stellar Egg&r, the final goal of the pack's own production line (\"The Line\")."),
                   ("Mets-en au moins un de côté avant de tout transformer en armure.",
                    "Set at least one aside before turning everything into armor.")],
             tasks=[("item", "cataclysm:cursium_ingot")],
             deps=["maledictus"]),
        dict(key="armure_cursium", x=12, y=-8,
             title=("Armure de cursium", "Cursium Armor"),
             desc=[("Le modèle d'amélioration se fabrique avec un modèle de netherite, de l'acier noir et de l'or. "
                    "Ensuite, table de forgeron : pièce en netherite + modèle + lingot de cursium.",
                    "The upgrade template is crafted from a netherite template, black steel and gold. Then, at the "
                    "smithing table: netherite piece + template + cursium ingot."),
                   ("Le plastron te ramène à 5 points de vie au lieu de mourir, une fois toutes les quelques "
                    "minutes. Le casque montre les créatures derrière les murs.",
                    "The chestplate brings you back at 5 health instead of dying, once every few minutes. "
                    "The helmet reveals creatures behind walls.")],
             tasks=[("item", "cataclysm:cursium_chestplate")],
             deps=["cursium"],
             rewards=[("xp", 150)]),
        dict(key="annihilateur", x=12, y=-6,
             title=("L'Annihilateur", "The Annihilator"),
             desc=[("Une arme lourde en cursium et acier noir, aux coups critiques renforcés. Tenue à deux mains, "
                    "elle se charge deux secondes pour frapper toute une zone.",
                    "A heavy weapon of cursium and black steel with boosted critical hits. Held in both hands, it "
                    "charges for two seconds to hit a whole area."),
                   ("Pense au cursium réservé à l'Œuf stellaire avant de la fabriquer.",
                    "Remember the cursium set aside for the Stellar Egg before crafting it.")],
             tasks=[("item", "cataclysm:the_annihilator")],
             deps=["cursium"], optional=True),

        # ------------------------------------------------------------------ Nether : Monstruosité de netherite
        dict(key="oeil_monstrueux", x=2, y=2.5,
             title=("Œil monstrueux", "Eye of Monstrous"),
             desc=[("Il mène à la &6Forge des âmes&r, dans le Nether (déserts du Nether, forêts carmin et "
                    "biscornues, vallées des âmes). Recette : œil de l'Ender, débris de netherite, blackstone et "
                    "seau de lave.",
                    "It leads to the &6Soul Forge&r in the Nether (nether wastes, crimson and warped forests, soul "
                    "sand valleys). Recipe: Eye of Ender, netherite scrap, blackstone and a lava bucket."),
                   ("Il faut donc déjà un peu de débris antiques : vois l'onglet « Le monde ».",
                    "So you already need some ancient debris: see \"The World\" tab.")],
             tasks=[("item", "cataclysm:monstrous_eye")],
             deps=["debut"]),
        dict(key="monstruosite", x=4, y=2.5, shape="diamond", size=1.5,
             title=("La Monstruosité de netherite", "The Netherite Monstrosity"),
             desc=[("Ce colosse de netherite dort au fond de la Forge des âmes et se réveille quand tu approches. "
                    "Il frappe le sol, crache de la lave et ses coups traversent les boucliers mal tenus.",
                    "This netherite colossus sleeps deep in the Soul Forge and wakes as you approach. It slams the "
                    "ground, spits lava and its blows break through a poorly held shield."),
                   ("Résistance au feu indispensable. Ne reste pas collé à lui quand il lève les bras.",
                    "Fire resistance is a must. Don't hug it when it raises its arms.")],
             tasks=[("kill", "cataclysm:netherite_monstrosity")],
             deps=["oeil_monstrueux"],
             rewards=[("xp", 400), ("item", "minecraft:golden_apple", 2)]),
        dict(key="forge_infernale", x=6, y=1.5,
             title=("La Forge infernale", "The Infernal Forge"),
             desc=[("Ce marteau est aussi une pioche : clic droit sur un bloc pour une onde de choc qui blesse "
                    "tout autour.",
                    "This hammer is also a pickaxe: right-click a block for a shockwave that hurts everything "
                    "around."),
                   ("La Monstruosité lâche aussi 16 à 24 cellules de lave, qui apprivoisent la petite Ministrosité. "
                    "Fondue avec un noyau du vide, la forge devient la Forge du vide.",
                    "The Monstrosity also drops 16 to 24 lava power cells, which tame the little Ministrosity. "
                    "Fused with a void core, the forge becomes the Void Forge.")],
             tasks=[("item", "cataclysm:infernal_forge")],
             deps=["monstruosite"]),
        dict(key="casque_monstrueux", x=6, y=3.5,
             title=("Le heaume monstrueux", "The Monstrous Helm"),
             desc=[("La corne de la Monstruosité, posée sur un casque en netherite à la table de forgeron (avec un "
                    "modèle d'amélioration en netherite), donne ce heaume.",
                    "The Monstrosity's horn, applied to a netherite helmet at the smithing table (with a netherite "
                    "upgrade template), gives this helm."),
                   ("Sous la moitié de tes points de vie, il repousse tout ce qui t'entoure et te donne défense et "
                    "régénération : idéal pour les combats de boss suivants.",
                    "Below half health it knocks back everything around you and grants defense and regeneration: "
                    "perfect for the next boss fights.")],
             tasks=[("item", "cataclysm:monstrous_helm")],
             deps=["monstruosite"],
             rewards=[("xp", 150)]),

        # ------------------------------------------------------------------ Nether : Ignis
        dict(key="oeil_flamme", x=2, y=5,
             title=("Œil de flamme", "Eye of Flame"),
             desc=[("Il mène à l'&6Arène brûlante&r, une immense arène dans les déserts du Nether. Recette : œil de "
                    "l'Ender, débris de netherite, poudre de blaze et sable des âmes.",
                    "It leads to the &6Burning Arena&r, a huge arena in nether wastes. Recipe: Eye of Ender, "
                    "netherite scrap, blaze powder and soul sand.")],
             tasks=[("item", "cataclysm:flame_eye")],
             deps=["debut"]),
        dict(key="revenant", x=4, y=5.5, shape="square",
             title=("Revenants embrasés", "Ignited Revenants"),
             desc=[("Ces gardiens de flammes rôdent autour de l'arène et lâchent des &6cendres ardentes&r. C'est "
                    "l'offrande qui réveille Ignis.",
                    "These flame guardians roam around the arena and drop &6Burning Ashes&r. That's the offering "
                    "that wakes Ignis."),
                   ("Les Berserkers embrasés sont plus rapides et lâchent des braises mourantes. Bats-toi loin de "
                    "la lave.",
                    "Ignited Berserkers are faster and drop dying embers. Fight away from lava.")],
             tasks=[("kill", "cataclysm:ignited_revenant"), ("item", "cataclysm:burning_ashes")],
             deps=["oeil_flamme"],
             rewards=[("xp", 100)]),
        dict(key="ignis", x=6, y=5.5, shape="diamond", size=1.5,
             title=("Ignis", "Ignis"), same_title=True,
             desc=[("Pose les cendres ardentes sur l'&6Autel du feu&r au centre de l'arène : Ignis, chevalier de "
                    "flammes, se lève. Il passe aux flammes bleues quand il faiblit, puis devient bien plus agressif.",
                    "Place the burning ashes on the &6Altar of Fire&r at the center of the arena: Ignis, a knight "
                    "of flames, rises. He turns to blue flames as he weakens, then gets far more aggressive."),
                   ("Potions de résistance au feu obligatoires, bouclier conseillé. C'est le boss du chapitre 4 de "
                    "la filière : son butin y est attendu.",
                    "Fire resistance potions are mandatory, a shield is recommended. He is the boss of chapter 4 of "
                    "the Line: his loot is needed there.")],
             tasks=[("kill", "cataclysm:ignis")],
             deps=["revenant"],
             rewards=[("xp", 400), ("item", "minecraft:golden_apple", 2)]),
        dict(key="lingot_ignitium", x=8, y=5.5, shape="gear",
             title=("Lingot d'ignitium", "Ignitium Ingot"),
             desc=[("Le butin d'Ignis. Le contrôleur de la &6Raffinerie&r (« Refinery », chapitre 4 de « La "
                    "filière ») exige un lingot d'ignitium : sans Ignis, pas de module chimique.",
                    "Ignis's loot. The &6Refinery&r controller (chapter 4 of \"The Line\") requires an ignitium "
                    "ingot: no Ignis, no chemical module."),
                   ("Réserve d'abord le lingot de la Raffinerie, puis sers-toi du reste pour l'armure et les armes.",
                    "Reserve the Refinery's ingot first, then use the rest for armor and weapons.")],
             tasks=[("item", "cataclysm:ignitium_ingot")],
             deps=["ignis"],
             rewards=[("xp", 100)]),
        dict(key="armure_ignitium", x=10, y=6.5,
             title=("Armure d'ignitium", "Ignitium Armor"),
             desc=[("Le modèle d'amélioration se fabrique : modèle de netherite, poudre de blaze et briques du "
                    "Nether. Ensuite, table de forgeron sur une pièce en netherite avec un lingot d'ignitium.",
                    "The upgrade template is crafted: netherite template, blaze powder and nether bricks. Then use "
                    "the smithing table on a netherite piece with an ignitium ingot."),
                   ("Les bottes marchent sur la lave, le casque marque les ennemis au fer rouge, et le plastron peut "
                    "être fusionné avec des élytres.",
                    "The boots walk on lava, the helmet brands enemies, and the chestplate can be fused with an "
                    "elytra.")],
             tasks=[("item", "cataclysm:ignitium_chestplate")],
             deps=["lingot_ignitium"],
             rewards=[("xp", 150)]),
        dict(key="rempart", x=10, y=4.5,
             title=("Rempart de la flamme", "Bulwark of the Flame"),
             desc=[("Un bouclier d'ignitium : relâche-le accroupi pour charger droit devant. Un ennemi projeté "
                    "contre un mur prend des dégâts en plus et reste sonné.",
                    "An ignitium shield: release it while sneaking to charge forward. An enemy slammed into a "
                    "wall takes extra damage and is stunned."),
                   ("Recette : bouclier, lingots d'ignitium, bâtons de blaze et briques du Nether.",
                    "Recipe: shield, ignitium ingots, blaze rods and nether bricks.")],
             tasks=[("item", "cataclysm:bulwark_of_the_flame")],
             deps=["lingot_ignitium"]),
        dict(key="incinerateur", x=12, y=4.5,
             title=("L'Incinérateur", "The Incinerator"),
             desc=[("Une épée en netherite améliorée à l'ignitium. Maintiens le clic droit trois secondes, relâche : "
                    "une frappe de flammes part droit devant.",
                    "A netherite sword upgraded with ignitium. Hold right-click for three seconds, release: a flame "
                    "strike shoots straight ahead."),
                   ("Attention, l'explosion peut détruire les objets au sol : ne l'utilise pas sur le butin d'un boss.",
                    "Careful, the blast can destroy items on the ground: don't use it on a boss's loot.")],
             tasks=[("item", "cataclysm:the_incinerator")],
             deps=["rempart"], optional=True),
        dict(key="elytre_ignitium", x=12, y=6.5, shape="pentagon",
             title=("Plastron-élytres d'ignitium", "Ignitium Elytra Chestplate"),
             desc=[("Fusionne un plastron d'ignitium et des élytres sur l'&6Enclume de fusion mécanique&r : tu voles "
                    "sans sacrifier ton armure.",
                    "Fuse an ignitium chestplate and an elytra on the &6Mechanical Fusion Anvil&r: you fly without "
                    "giving up your armor."),
                   ("Il faut donc avoir tué le Harbinger (pour l'enclume) et le dragon (pour les élytres).",
                    "So you need to have killed the Harbinger (for the anvil) and the dragon (for the elytra).")],
             tasks=[("item", "cataclysm:ignitium_elytra_chestplate")],
             deps=["armure_ignitium", "enclume"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------------ souterrain : Harbinger
        dict(key="oeil_meca", x=10, y=0,
             title=("Œil mécanique", "Eye of Mech"),
             desc=[("Il mène à l'&6Usine antique&r, enfouie sous terre dans le monde normal. Recette : œil de l'Ender, "
                    "lingots de fer et blocs de redstone.",
                    "It leads to the &6Ancient Factory&r, buried underground in the overworld. Recipe: Eye of Ender, "
                    "iron ingots and redstone blocks."),
                   ("L'œil vole vers un point en surface : creuse ensuite tout droit vers le bas.",
                    "The eye flies to a point on the surface: then dig straight down.")],
             tasks=[("item", "cataclysm:mech_eye")],
             deps=["monstruosite"]),
        dict(key="prowler", x=12, y=-1, shape="square",
             title=("Le Rôdeur", "The Prowler"),
             desc=[("Robot-araignée de l'usine, armé de lasers et d'une scie. Les Veilleurs, plus petits, volent "
                    "en essaim. Les deux lâchent du fer et de la redstone.",
                    "The factory's spider robot, armed with lasers and a saw. The smaller Watchers fly in swarms. "
                    "Both drop iron and redstone."),
                   ("Casse-lui la ligne de vue derrière un pilier pendant qu'il charge son laser.",
                    "Break line of sight behind a pillar while it charges its laser.")],
             tasks=[("kill", "cataclysm:the_prowler")],
             deps=["oeil_meca"],
             rewards=[("xp", 100)]),
        dict(key="etoile", x=12, y=1,
             title=("Une étoile pour le réveil", "A Star to Wake It"),
             desc=[("Le Harbinger dort, éteint, au cœur de l'usine. Pour le réveiller, donne-lui une &6étoile du "
                    "Nether&r : il faut donc avoir tué un Wither.",
                    "The Harbinger sleeps, powered down, at the heart of the factory. To wake it, give it a "
                    "&6Nether Star&r: so you must have killed a Wither."),
                   ("La filière en consomme aussi. Une fois la première obtenue, la poule étoile du Nether du mod "
                    "Roost peut les produire en continu.",
                    "The Line consumes some too. Once you have the first one, the Roost Nether Star chicken can "
                    "produce them continuously.")],
             tasks=[("item", "minecraft:nether_star")],
             deps=["oeil_meca"]),
        dict(key="harbinger", x=14, y=0, shape="diamond", size=2,
             title=("Le Harbinger", "The Harbinger"),
             desc=[("Machine de guerre du Wither : missiles, laser de la mort, impulsions électriques qui coupent "
                    "tes objets. Il se soigne en tirant de l'énergie des tubes de l'usine.",
                    "The Wither's war machine: missiles, a death laser, electric pulses that disrupt your gear. "
                    "It heals by drawing power from the factory's tubes."),
                   ("Lait contre le flétrissement, potions de soin, et frappe vite pendant qu'il recharge. C'est l'un "
                    "des deux boss du chapitre 6 de la filière.",
                    "Milk against wither, healing potions, and hit hard while it recharges. It is one of the two "
                    "bosses of chapter 6 of the Line.")],
             tasks=[("kill", "cataclysm:the_harbinger")],
             deps=["prowler", "etoile"],
             rewards=[("xp", 600), ("item", "minecraft:golden_apple", 3)]),
        dict(key="witherite", x=16, y=0, shape="gear",
             title=("Lingot de withérite", "Witherite Ingot"),
             desc=[("Le Harbinger lâche un &6bloc de withérite&r : défais-le à l'établi en neuf lingots.",
                    "The Harbinger drops a &6Witherite Block&r: break it down at the crafting table into nine "
                    "ingots."),
                   ("Le contrôleur de la &6Forge stellaire&r (« Stellar Forge », chapitre 6 de « La filière ») "
                    "exige un lingot de withérite. Les autres servent à l'enclume de fusion et aux armes.",
                    "The &6Stellar Forge&r controller (chapter 6 of \"The Line\") requires a witherite ingot. "
                    "The others go into the fusion anvil and weapons.")],
             tasks=[("item", "cataclysm:witherite_ingot", 9)],
             deps=["harbinger"],
             rewards=[("xp", 150)]),
        dict(key="enclume", x=18, y=-1.5, shape="hexagon",
             title=("Enclume de fusion mécanique", "Mechanical Fusion Anvil"),
             desc=[("Withérite, enclume et blocs de redstone. Cette enclume fusionne deux objets de boss en un "
                    "seul plus puissant.",
                    "Witherite, an anvil and redstone blocks. This anvil fuses two boss items into a single, "
                    "stronger one."),
                   ("Fusions connues : plastron d'ignitium + élytres, Forge infernale + noyau du vide, gantelet de "
                    "garde + rempart ou tempête en bouteille. Regarde JEI pour la liste complète.",
                    "Known fusions: ignitium chestplate + elytra, Infernal Forge + void core, Gauntlet of Guard + "
                    "bulwark or sandstorm bottle. Check JEI for the full list.")],
             tasks=[("item", "cataclysm:mechanical_fusion_anvil")],
             deps=["witherite"],
             rewards=[("xp", 100)]),
        dict(key="canon_wither", x=18, y=0.5,
             title=("Lance-missiles du Wither", "Wither Assault Shoulder Weapon"),
             desc=[("L'arme du Harbinger, à ton épaule : clic droit pour des missiles, accroupi pour des obus de "
                    "Wither. Recette : withérite, poudre à canon et bloc de redstone.",
                    "The Harbinger's weapon, on your shoulder: right-click for missiles, sneak for Wither "
                    "howitzers. Recipe: witherite, gunpowder and a redstone block."),
                   ("Fusionné avec un noyau du vide, il devient l'arme d'assaut du vide.",
                    "Fused with a void core, it becomes the Void Assault Shoulder Weapon.")],
             tasks=[("item", "cataclysm:wither_assault_shoulder_weapon")],
             deps=["witherite"], optional=True),
        dict(key="gatling", x=20, y=-0.5,
             title=("Gatling laser", "Laser Gatling"),
             desc=[("Une mitrailleuse à rayons qui se recharge avec la redstone de ton inventaire. Le Hachoir à "
                    "viande, autre arme de withérite, frappe devant toi en ignorant l'invulnérabilité des cibles.",
                    "A beam machine gun that reloads with redstone from your inventory. The Meat Shredder, another "
                    "witherite weapon, hits in front of you and ignores the target's invulnerability frames."),
                   ("Ne la fabrique qu'une fois le lingot de la Forge stellaire mis de côté.",
                    "Only craft it once the Stellar Forge's ingot is set aside.")],
             tasks=[("item", "cataclysm:laser_gatling")],
             deps=["witherite"], optional=True),

        # ------------------------------------------------------------------ End : Gardien de l'Ender
        dict(key="oeil_vide", x=14, y=-4.5,
             title=("Œil du vide", "Eye of Void"),
             desc=[("Il mène à la &6Citadelle en ruine&r, dans les îles extérieures de l'End. Recette : œil de "
                    "l'Ender, carapaces de shulker, briques de pierre de l'End et blocs de purpur.",
                    "It leads to the &6Ruined Citadel&r in the outer End islands. Recipe: Eye of Ender, shulker "
                    "shells, end stone bricks and purpur blocks."),
                   ("Il faut donc avoir battu le dragon et pillé quelques cités de l'End.",
                    "So you need to have beaten the dragon and raided a few End cities.")],
             tasks=[("item", "cataclysm:void_eye")],
             deps=["remnant"]),
        dict(key="golem_ender", x=16, y=-6, shape="square",
             title=("Golems de l'Ender", "Ender Golems"),
             desc=[("Ces gros golems violets gardent la citadelle et lâchent un &6noyau du vide&r : clic droit pour "
                    "faire jaillir des runes du vide sous tes ennemis.",
                    "These big purple golems guard the citadel and drop a &6Void Core&r: right-click to make void "
                    "runes erupt under your enemies."),
                   ("Les noyaux servent surtout aux fusions : Forge du vide et arme d'assaut du vide.",
                    "The cores are mostly used for fusions: Void Forge and Void Assault Shoulder Weapon.")],
             tasks=[("kill", "cataclysm:ender_golem"), ("item", "cataclysm:void_core")],
             deps=["oeil_vide"],
             rewards=[("xp", 100)]),
        dict(key="gardien", x=16, y=-3.5, shape="diamond", size=1.5,
             title=("Le Gardien de l'Ender", "The Ender Guardian"),
             desc=[("Il attend au sommet de la citadelle, près de l'Autel du vide, et s'éveille quand tu entres "
                    "dans sa salle. Il téléporte des blocs, tire des projectiles à tête chercheuse et attire à lui.",
                    "He waits at the top of the citadel, by the Altar of Void, and wakes when you enter his room. "
                    "He hurls blocks, fires homing projectiles and pulls you in."),
                   ("Prends des perles de l'Ender ou de quoi planer : tomber dans le vide de l'End fait tout perdre.",
                    "Bring ender pearls or something to glide: falling into the End void loses everything.")],
             tasks=[("kill", "cataclysm:ender_guardian")],
             deps=["oeil_vide"],
             rewards=[("xp", 500)]),
        dict(key="gantelet_rempart", x=18, y=-3.5,
             title=("Gantelet du rempart", "Gauntlet of Bulwark"),
             desc=[("Le Gardien lâche le &6Gantelet de garde&r (clic droit : attire les créatures). Fusionné avec "
                    "le Rempart de la flamme, il devient ce gantelet qui repousse, brûle puis charge.",
                    "The Guardian drops the &6Gauntlet of Guard&r (right-click: pulls creatures in). Fused with the "
                    "Bulwark of the Flame, it becomes this gauntlet that pushes, brands, then charges.")],
             tasks=[("item", "cataclysm:gauntlet_of_bulwark")],
             deps=["gardien", "rempart", "enclume"], optional=True),
        dict(key="maelstrom", x=20, y=-4.5,
             title=("Gantelet du maelström", "Gauntlet of Maelstrom"),
             desc=[("L'autre fusion du Gantelet de garde, avec la tempête en bouteille du Vestige antique : clic "
                    "droit pour invoquer un vortex du vide.",
                    "The other Gauntlet of Guard fusion, with the Ancient Remnant's sandstorm bottle: right-click "
                    "to summon a void vortex."),
                   ("Un seul gantelet de garde par Gardien : choisis entre rempart et maelström, ou affronte-le "
                    "deux fois.",
                    "One Gauntlet of Guard per Guardian: choose between bulwark and maelstrom, or fight him twice.")],
             tasks=[("item", "cataclysm:gauntlet_of_maelstrom")],
             deps=["gardien", "butin_remnant", "enclume"], optional=True),
        dict(key="forge_vide", x=18, y=-6.5, shape="pentagon",
             title=("La Forge du vide", "The Void Forge"),
             desc=[("Forge infernale + noyau du vide sur l'enclume de fusion. Toujours une pioche, mais son clic "
                    "droit lance un éventail de runes du vide.",
                    "Infernal Forge + void core on the fusion anvil. Still a pickaxe, but its right-click fires a "
                    "fan of void runes."),
                   ("Un noyau du vide sur le lance-missiles du Wither donne de même l'arme d'assaut du vide.",
                    "A void core on the Wither shoulder weapon likewise gives the Void Assault Shoulder Weapon.")],
             tasks=[("item", "cataclysm:void_forge")],
             deps=["golem_ender", "forge_infernale", "enclume"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------------ océan : Léviathan
        dict(key="oeil_abysse", x=14, y=2.5,
             title=("Œil de l'abysse", "Eye of Abyss"),
             desc=[("Il mène à la &6Cité engloutie&r, au fond des océans profonds. Recette : œil de l'Ender, "
                    "obsidienne et obsidienne pleureuse.",
                    "It leads to the &6Sunken City&r at the bottom of deep oceans. Recipe: Eye of Ender, obsidian "
                    "and crying obsidian."),
                   ("Respiration aquatique, Vision nocturne et une pioche avec Affinité aquatique : tu vas "
                    "passer longtemps sous l'eau.",
                    "Water breathing, night vision and an Aqua Affinity pickaxe: you'll spend a long time underwater.")],
             tasks=[("item", "cataclysm:abyss_eye")],
             deps=["monstruosite"]),
        dict(key="deeplings", x=16, y=2,
             title=("Les Profondins", "Deeplings"),
             desc=[("Les habitants de la cité. Les prêtres et les sorciers profondins lâchent un &6athamé&r, la "
                    "dague rituelle qu'exige le sacrifice abyssal.",
                    "The city's inhabitants. Deepling priests and warlocks drop an &6Athame&r, the ritual dagger "
                    "the abyssal sacrifice requires."),
                   ("Les brutes frappent fort, les pêcheurs t'aveuglent : nettoie la cité salle par salle.",
                    "Brutes hit hard, anglers blind you: clear the city room by room.")],
             tasks=[("kill", "cataclysm:deepling_priest"), ("item", "cataclysm:athame")],
             deps=["oeil_abysse"]),
        dict(key="corail", x=16, y=3.5, shape="square",
             title=("Le Coralossus", "The Coralssus"),
             desc=[("Ce géant de corail lâche un morceau de corail ; les golems de corail, plus petits, lâchent des "
                    "fragments de corail cristallisé. L'un ou l'autre complète le sacrifice abyssal.",
                    "This coral giant drops a coral chunk; the smaller coral golems drop crystallized coral "
                    "fragments. Either one completes the abyssal sacrifice."),
                   ("Le morceau de corail sert aussi aux armes de corail du mod.",
                    "The coral chunk is also used for the mod's coral weapons.")],
             tasks=[("kill", "cataclysm:coralssus"), ("item", "cataclysm:coral_chunk")],
             deps=["oeil_abysse"],
             rewards=[("xp", 100)]),
        dict(key="sacrifice", x=18, y=3,
             title=("Le sacrifice abyssal", "Abyssal Sacrifice"),
             desc=[("Une offrande coûteuse : athamé, corail cristallisé (ou morceau de corail), cœur de la mer, "
                    "coquille de nautile et un bloc de fer, d'or, de diamant, d'émeraude et d'améthyste.",
                    "A costly offering: athame, crystallized coral (or coral chunk), heart of the sea, nautilus "
                    "shell and a block each of iron, gold, diamond, emerald and amethyst."),
                   ("Pose-la sur l'&6Autel de l'abysse&r de la cité pour ouvrir le portail du Léviathan.",
                    "Place it on the city's &6Altar of Abyss&r to open the Leviathan's portal.")],
             tasks=[("item", "cataclysm:abyssal_sacrifice")],
             deps=["deeplings", "corail"]),
        dict(key="leviathan", x=20, y=3, shape="diamond", size=1.5,
             title=("Le Léviathan", "The Leviathan"),
             desc=[("Un prédateur des abysses qui surgit d'un portail : morsures, rayons et tentacules, dans l'eau "
                    "et dans le noir.",
                    "An abyssal predator that bursts out of a portal: bites, beams and tentacles, underwater and "
                    "in the dark."),
                   ("Combats-le dans une salle que tu connais, avec Respiration aquatique longue durée. Le trident "
                    "Impulsion n'est pas de trop.",
                    "Fight it in a room you know, with long water breathing. A Riptide trident doesn't hurt.")],
             tasks=[("kill", "cataclysm:the_leviathan")],
             deps=["sacrifice"],
             rewards=[("xp", 500)]),
        dict(key="griffes", x=22, y=2,
             title=("Griffes des marées", "Tidal Claws"),
             desc=[("Clic droit : un grappin pour te tirer partout. Clic gauche : un tentacule qui blesse à distance.",
                    "Right-click: a grappling hook to pull yourself anywhere. Left-click: a tentacle that hurts at "
                    "range."),
                   ("Le Léviathan lâche aussi un œuf abyssal, d'où sort un bébé Léviathan à garder dans un seau.",
                    "The Leviathan also drops an abyssal egg, which hatches a baby Leviathan you can keep in a "
                    "bucket.")],
             tasks=[("item", "cataclysm:tidal_claws")],
             deps=["leviathan"]),

        # ------------------------------------------------------------------ ciel : Scylla
        dict(key="oeil_tempete", x=20, y=5,
             title=("Œil de la tempête", "Eye of Storm"),
             desc=[("Il mène à l'&6Acropole&r, perchée dans le ciel au-dessus des océans chauds. Recette : œil de "
                    "l'Ender, diamants, paratonnerre, éclats et cristaux de prismarine, seau d'eau.",
                    "It leads to the &6Acropolis&r, perched in the sky above warm oceans. Recipe: Eye of Ender, "
                    "diamonds, lightning rod, prismarine shards and crystals, water bucket."),
                   ("Les Clawdians, crevettes géantes du coin, lâchent pinces de chitine et lacrima.",
                    "The local Clawdians, giant shrimp, drop chitin claws and lacrima.")],
             tasks=[("item", "cataclysm:storm_eye")],
             deps=["leviathan"]),
        dict(key="scylla", x=22, y=5, shape="diamond", size=1.5,
             title=("Scylla, impératrice des tempêtes", "Scylla, Storm Empress"),
             desc=[("La dernière venue du mod : elle manie une ancre et la foudre, et lance des vagues. Elle dort "
                    "au sommet de l'Acropole.",
                    "The mod's newest boss: she wields an anchor and lightning, and throws waves. She sleeps at "
                    "the top of the Acropolis."),
                   ("Pas de paratonnerre sur toi, mais des élytres ou un moyen de voler : la chute depuis l'Acropole "
                    "est longue.",
                    "No lightning rod on you, but an elytra or a way to fly: the fall from the Acropolis is long.")],
             tasks=[("kill", "cataclysm:scylla")],
             deps=["oeil_tempete"],
             rewards=[("xp", 600)]),
        dict(key="astrape", x=24, y=4,
             title=("Astrapé", "Astrape"),
             desc=[("Scylla lâche des essences de la tempête et des lacrima. Avec les deux : Astrapé, qui tire des "
                    "lances de foudre au clic droit.",
                    "Scylla drops essences of the storm and lacrima. With both: Astrape, which fires lightning "
                    "spears on right-click.")],
             tasks=[("item", "cataclysm:astrape")],
             deps=["scylla"]),
        dict(key="ceraunus", x=24, y=6,
             title=("Céraunus", "Ceraunus"),
             desc=[("L'ancre de Scylla, à toi : elle se lance, et accroupi elle déploie des vagues en éventail.",
                    "Scylla's anchor, yours: it can be thrown, and while sneaking it sends waves in a fan."),
                   ("Tu as alors battu tous les boss du mod. Bravo, Cataclysmien !",
                    "By now you've beaten every boss of the mod. Well done, Cataclysmfarer!")],
             tasks=[("item", "cataclysm:ceraunus")],
             deps=["scylla"],
             rewards=[("xp", 300)]),
    ],
)
