"""Onglet The Bumblezone : la dimension-ruche, sa reine et ses sanctuaires."""

CHAPTER = dict(
    id="bumblezone",
    group="aventure",
    title=("La Bumblezone", "The Bumblezone"),
    subtitle=("Une dimension entière de miel et d'abeilles", "A whole dimension of honey and bees"),
    icon="the_bumblezone:honey_crystal",
    quests=[
        dict(key="entree", x=0, y=0, shape="hexagon", size=1.5,
             title=("Bzzz, on entre !", "Bzzz, Let's Go In!"),
             desc=[("Lance une &6perle de l'Ender&r sur un nid d'abeilles ou une ruche : tu es aspiré dans la "
                    "Bumblezone, un monde creux de cire, de miel et de rayons.",
                    "Throw an &6Ender Pearl&r at a bee nest or beehive: you get pulled into the Bumblezone, a "
                    "hollow world of wax, honey and comb."),
                   ("Pour rentrer, descends sous le fond du monde ou monte au-dessus du plafond : tu ne meurs pas, "
                    "tu es renvoyé dans le monde normal.",
                    "To leave, go below the bottom of the world or above its ceiling: you don't die, you get sent "
                    "back to the overworld."),
                   ("Note bien la ruche d'entrée : tu ressortiras près d'elle.",
                    "Remember your entry hive: you'll come out near it.")],
             tasks=[("dim", "the_bumblezone:the_bumblezone")],
             icon="minecraft:bee_nest",
             rewards=[("xp", 50), ("item", "minecraft:ender_pearl", 2)]),
        dict(key="apaiser", x=2, y=-2,
             title=("Ne fâche pas les abeilles", "Don't Anger the Bees"),
             desc=[("Ici, prendre du miel, ramasser des blocs de miel ou frapper une abeille te donne la &cColère "
                    "de la ruche&r : toutes les abeilles du coin te traquent, plus fortes, à travers les murs.",
                    "Here, taking honey, picking up honey blocks or hitting a bee gives you &cWrath of the Hive&r: "
                    "every bee nearby hunts you, stronger, through walls."),
                   ("L'&6eau sucrée&r (remplis une bouteille dans l'eau sucrée de la Bumblezone) nourrit les abeilles et les garde de ton côté. Si "
                    "l'essaim est déjà furieux, lui offrir à manger peut le calmer… si tu survis assez longtemps.",
                    "&6Sugar water&r (fill a bottle in the Bumblezone's sugar water) feeds bees and keeps them on your side. If the swarm is "
                    "already furious, offering food can calm it… if you survive long enough.")],
             tasks=[("item", "the_bumblezone:sugar_water_bottle", 4)],
             deps=["entree"]),
        dict(key="miel", x=2, y=0,
             title=("Récolte de miel", "Honey Harvest"),
             desc=[("Les blocs de rayon poreux remplis se vident avec une bouteille. C'est la ressource de base, "
                    "mais chaque récolte peut déclencher la colère.",
                    "Filled porous honeycomb blocks are emptied with a bottle. It's the basic resource, but each "
                    "harvest can trigger the wrath."),
                   ("Récolte vite, recule, et garde un pot de lait sous la main contre le poison des dards.",
                    "Harvest fast, back off, and keep milk handy against stinger poison.")],
             tasks=[("item", "minecraft:honey_bottle", 8)],
             deps=["entree"]),
        dict(key="pollen", x=4, y=-2,
             title=("Bouffées de pollen", "Pollen Puffs"),
             desc=[("Casse les tas de pollen ou fauche des abeilles pollinisées : tu obtiens des bouffées de "
                    "pollen. Lancées sur une fleur, elles en font pousser d'autres autour.",
                    "Break piles of pollen or hit pollinated bees: you get pollen puffs. Thrown at a flower, they "
                    "make more grow around it."),
                   ("Neuf bouffées font un tas de pollen. On en a besoin pour le pain d'abeille et la boussole.",
                    "Nine puffs make a pile of pollen. You need them for bee bread and the compass.")],
             tasks=[("item", "the_bumblezone:pollen_puff", 8)],
             deps=["apaiser"]),
        dict(key="pain", x=6, y=-2,
             title=("Pain d'abeille", "Bee Bread"),
             desc=[("Bouffée de pollen + miel (bouteille, ou seau pour trois pains). Un aliment que les abeilles "
                    "adorent, et un ingrédient de la soupe d'abeille.",
                    "Pollen puff + honey (bottle, or a bucket for three loaves). A food bees love, and an "
                    "ingredient of bee soup.")],
             tasks=[("item", "the_bumblezone:bee_bread", 3)],
             deps=["pollen", "miel"]),
        dict(key="soupe", x=8, y=-2.5,
             title=("Soupe d'abeille", "Bee Soup"),
             desc=[("Pain d'abeille, dard, rayon de miel, pomme de terre et betterave dans un bol. Bon repas, et "
                    "surtout un objet que la Reine réclame pour ses plus beaux échanges.",
                    "Bee bread, a stinger, honeycomb, potato and beetroot in a bowl. A good meal, and above all an "
                    "item the Queen asks for in her best trades."),
                   ("Les dards tombent des abeilles qui t'ont piqué : ramasse-les au sol.",
                    "Stingers drop from bees that stung you: pick them up off the ground.")],
             tasks=[("item", "the_bumblezone:bee_soup")],
             deps=["pain"]),
        dict(key="slime", x=2, y=-4,
             title=("Slimes de miel", "Honey Slimes"),
             desc=[("Des slimes collants qui vivent dans la Bumblezone. Ils raffolent du sucre : nourris-en deux "
                    "pour qu'ils se reproduisent.",
                    "Sticky slimes that live in the Bumblezone. They love sugar: feed two of them to breed them."),
                   ("Ils sont lents et peu dangereux : une bonne cible pour s'échauffer.",
                    "They're slow and not very dangerous: a good target to warm up on.")],
             tasks=[("kill", "the_bumblezone:honey_slime")],
             deps=["apaiser"], optional=True),
        dict(key="beehemoth", x=6, y=-4, shape="square",
             title=("Un Béhémoth à monter", "A Beehemoth to Ride"),
             desc=[("Le Béhémoth est une abeille géante. Nourris-le avec des seaux de miel jusqu'à l'apprivoiser, "
                    "puis pose-lui une selle : te voilà avec une monture volante.",
                    "The Beehemoth is a giant bee. Feed it honey buckets until it's tamed, then saddle it: you now "
                    "have a flying mount."),
                   ("Il ne te suit que si tu tiens un seau de miel. Plus tu le nourris, plus il t'aime.",
                    "It only follows you while you hold a honey bucket. The more you feed it, the more it likes "
                    "you.")],
             tasks=[("item", "the_bumblezone:honey_bucket"), ("item", "minecraft:saddle")],
             deps=["pain"]),
        dict(key="pierre_sucree", x=2, y=2,
             title=("Pierre sucrée", "Sugar Infused Stone"),
             desc=[("La pierre de la Bumblezone baigne dans l'eau sucrée. Elle sert à fabriquer et à réparer le "
                    "canon à abeilles.",
                    "Bumblezone stone soaks in sugar water. It's used to craft and repair the Bee Cannon."),
                   ("Prends-en une bonne pile en passant : elle ne se trouve que dans la Bumblezone.",
                    "Grab a good stack while you're there: it's only found in the Bumblezone.")],
             tasks=[("item", "the_bumblezone:sugar_infused_stone", 8)],
             deps=["miel"]),
        dict(key="canon", x=4, y=2.5,
             title=("Le canon à abeilles", "The Bee Cannon"),
             desc=[("Pierre et pavé sucrés + poudre à canon. Il contient jusqu'à trois abeilles : maintiens le clic "
                    "droit puis relâche, et elles attaquent ce que tu visais.",
                    "Sugar infused stone and cobblestone + gunpowder. It holds up to three bees: hold right-click "
                    "then release, and they attack whatever you aimed at."),
                   ("Pour charger une abeille, clic droit dessus avec le canon. Pratique contre les mobs, très "
                    "drôle contre les amis.",
                    "To load a bee, right-click it with the cannon. Handy against mobs, very funny against friends.")],
             tasks=[("item", "the_bumblezone:bee_cannon")],
             deps=["pierre_sucree"]),
        dict(key="cristaux", x=4, y=0,
             title=("Cristaux de miel", "Honey Crystals"),
             desc=[("Les blocs de cristal de miel poussent sur les parois. Casse-les pour des éclats ; quatre "
                    "éclats font un cristal de miel scintillant.",
                    "Honey crystal blocks grow on the walls. Break them for shards; four shards make a glistering "
                    "honey crystal."),
                   ("Les éclats entrent dans la boussole, le bouclier et le canon à cristaux.",
                    "Shards go into the compass, the shield and the crystal cannon.")],
             tasks=[("item", "the_bumblezone:honey_crystal_shards", 12)],
             deps=["miel"]),
        dict(key="boussole", x=6, y=0,
             title=("La boussole de miel", "The Honey Compass"),
             desc=[("Boussole + seau de miel + éclats + bouffée de pollen. Clic droit en l'air dans la Bumblezone : "
                    "elle cherche un &6labyrinthe de cellules&r. Clic droit sur une ruche : elle pointe vers elle.",
                    "Compass + honey bucket + shards + pollen puff. Right-click the air in the Bumblezone: it looks "
                    "for a &6Cell Maze&r. Right-click a hive: it points to it."),
                   ("Verrouille-la sur ta ruche d'entrée pour toujours retrouver la sortie.",
                    "Lock it onto your entry hive so you can always find your way out.")],
             tasks=[("item", "the_bumblezone:honey_compass")],
             deps=["cristaux", "pollen"]),
        dict(key="bouclier", x=6, y=1.5,
             title=("Bouclier de cristal de miel", "Honey Crystal Shield"),
             desc=[("Sept éclats en forme de bouclier. Il monte en niveau à force de bloquer, et se répare avec des "
                    "éclats.",
                    "Seven shards in a shield shape. It levels up as it blocks, and is repaired with shards.")],
             tasks=[("item", "the_bumblezone:honey_crystal_shield")],
             deps=["cristaux"], optional=True),
        dict(key="canon_cristal", x=6, y=3.5,
             title=("Le canon à cristaux", "The Crystal Cannon"),
             desc=[("Canon à abeilles + cristal + éclats. Il tire jusqu'à trois éclats de cristal de miel avec de "
                    "gros dégâts et un fort recul.",
                    "Bee cannon + crystal + shards. It fires up to three honey crystal shards with high damage and "
                    "strong knockback."),
                   ("Moins drôle que les abeilles, mais bien plus efficace contre ce qui ne craint pas les dards.",
                    "Less fun than bees, but much more effective against things that don't fear stingers.")],
             tasks=[("item", "the_bumblezone:crystal_cannon")],
             deps=["canon", "cristaux"]),
        dict(key="fleur", x=8, y=3.5,
             title=("La fleur cristalline", "The Crystalline Flower"),
             desc=[("Une fleur de cristal qu'on pose sur du cristal de miel scintillant ou de l'améthyste. Donne-lui "
                    "des objets et de l'expérience : elle grandit.",
                    "A crystal flower placed on glistering honey crystal or amethyst. Feed it items and experience: "
                    "it grows."),
                   ("Clic droit pour son interface : elle enchante livres et livres enchantés, jusqu'à des "
                    "enchantements de haut niveau. Elle blesse ce qui la traverse.",
                    "Right-click for its interface: it enchants books and enchanted books, up to high-tier "
                    "enchantments. It hurts whatever walks through it.")],
             tasks=[("item", "the_bumblezone:crystalline_flower")],
             deps=["cristaux"], optional=True),
        dict(key="labyrinthe", x=8, y=0.5,
             title=("Le labyrinthe de cellules", "The Cell Maze"),
             desc=[("Les labyrinthes de cellules cachent du butin, mais y entrer te colle la Colère de la ruche. "
                    "Porte la &6coiffe de fleurs&r (casque en cuir entouré de fleurs) : la colère ne se déclenche "
                    "plus à l'intérieur.",
                    "Cell Mazes hide loot, but entering one gives you Wrath of the Hive. Wear the &6Flower "
                    "Headwear&r (a leather helmet ringed with flowers): the wrath no longer triggers inside."),
                   ("Fouille les coffres : certains contiennent une boussole qui mène au trône de la Reine.",
                    "Search the chests: some hold a compass leading to the Queen's throne.")],
             tasks=[("item", "the_bumblezone:flower_headwear")],
             deps=["boussole"]),
        dict(key="reine", x=10, y=0, shape="diamond", size=1.5,
             title=("La Reine des abeilles", "The Bee Queen"),
             desc=[("La Reine trône au sommet d'un &6Pilier du trône&r. Elle ne se bat pas : elle échange. Tends-lui "
                    "un objet (ou jette-le devant elle) pour voir ce qu'elle offre.",
                    "The Queen sits atop a &6Throne Pillar&r. She doesn't fight: she trades. Hold out an item (or "
                    "drop it in front of her) to see what she offers."),
                   ("Elle annonce parfois un objet bonus : apporté à temps, l'échange rapporte plusieurs fois plus. "
                    "JEI liste tous ses échanges.",
                    "She sometimes calls for a bonus item: brought in time, the trade pays several times more. JEI "
                    "lists all her trades.")],
             tasks=[("check", ("J'ai trouvé la Reine des abeilles", "I found the Bee Queen"))],
             icon="the_bumblezone:bee_queen_spawn_egg",
             deps=["labyrinthe"],
             rewards=[("xp", 200)]),
        dict(key="desir", x=12, y=0, shape="gear",
             title=("Le Désir de la Reine", "The Queen's Desire"),
             desc=[("Parler à la Reine ouvre une série de défis (onglet des progrès) : élever des abeilles, chasser "
                    "araignées et lépismes, boire du miel, tirer des dards… Chaque défi réussi rapporte une "
                    "&6fiole de gelée royale&r.",
                    "Talking to the Queen opens a series of challenges (advancements screen): breed bees, hunt "
                    "spiders and silverfish, drink honey, fire stingers… Each completed challenge gives a &6Royal "
                    "Jelly Bottle&r."),
                   ("À plusieurs, répartissez-vous les défis : c'est long à faire seul.",
                    "In a group, split the challenges: they're long to do alone.")],
             tasks=[("item", "the_bumblezone:royal_jelly_bottle")],
             deps=["reine"],
             rewards=[("xp", 150)]),
        dict(key="plastron", x=12, y=2,
             title=("Plastron de bourdon", "Bumble Bee Chestplate"),
             desc=[("Les pièces d'armure d'abeille s'obtiennent surtout en échange avec la Reine, contre ses objets "
                    "chers (bloc de miel, bloc de diamant, ruche, soupe d'abeille…).",
                    "Bee armor pieces come mostly from trading with the Queen, for her pricey items (honey block, "
                    "diamond block, beehive, bee soup…)."),
                   ("Le plastron te laisse voler un court moment en maintenant le saut après un bond. Plus tu portes "
                    "de pièces d'abeille, plus le vol dure.",
                    "The chestplate lets you fly briefly by holding jump after a leap. The more bee pieces you "
                    "wear, the longer you fly.")],
             tasks=[("item", "the_bumblezone:bumble_bee_chestplate_1")],
             deps=["reine", "soupe"]),
        dict(key="bottes", x=14, y=2,
             title=("Bottes d'abeille charpentière", "Carpenter Bee Boots"),
             desc=[("Tu cours sur les murs de bois, de feuilles et de rayons, et tu t'en sers d'appui pour sauter. "
                    "Accroupi au centre d'un de ces blocs, en regardant vers le bas, tu creuses à travers.",
                    "You wall-run on wood, leaves and comb, and jump off them. Crouching in the middle of one of "
                    "those blocks while looking down, you dig through.")],
             tasks=[("item", "the_bumblezone:carpenter_bee_boots_1")],
             deps=["plastron"], optional=True),
        dict(key="casque_jambieres", x=13, y=3.5,
             title=("Casque et jambières", "Helmet and Leggings"),
             desc=[("Le casque d'abeille sans dard fait briller abeilles et Béhémoths quand tu t'accroupis. Les "
                    "jambières ignorent les ralentissements des blocs de la Bumblezone et récoltent du pollen.",
                    "The Stingless Bee Helmet makes bees and Beehemoths glow when you crouch. The leggings ignore "
                    "slowdowns from Bumblezone blocks and collect pollen."),
                   ("Les quatre pièces ensemble donnent le meilleur vol au plastron.",
                    "All four pieces together give the chestplate its best flight.")],
             tasks=[("item", "the_bumblezone:stingless_bee_helmet_1"), ("item", "the_bumblezone:honey_bee_leggings_1")],
             deps=["plastron"], optional=True),
        dict(key="lance", x=12, y=-2,
             title=("La lance à dard", "The Stinger Spear"),
             desc=[("Deux bâtons et un dard. Une lance fragile mais qui se lance, et qui empoisonne toute cible qui "
                    "n'est pas un mort-vivant.",
                    "Two sticks and a stinger. A fragile spear that can be thrown, and poisons any target that isn't "
                    "undead."),
                   ("L'enchantement Neurotoxines peut même paralyser, y compris des créatures très costaudes.",
                    "The Neurotoxins enchantment can even paralyze, including very beefy creatures.")],
             tasks=[("item", "the_bumblezone:stinger_spear")],
             deps=["reine"]),
        dict(key="mallette", x=14, y=-2,
             title=("La mallette bourdonnante", "The Buzzing Briefcase"),
             desc=[("Une mallette qui transporte des abeilles. Depuis son menu, tu les soignes au miel, leur remets "
                    "leur dard ou les fais grandir.",
                    "A briefcase that carries bees. From its menu you heal them with honey, give them back their "
                    "stinger or make them grow up."),
                   ("Parfait pour ramener des abeilles chez toi ou pour remplir le canon.",
                    "Perfect to bring bees home or to keep the cannon fed.")],
             tasks=[("item", "the_bumblezone:buzzing_briefcase")],
             deps=["reine"], optional=True),
        dict(key="gelee_seau", x=13, y=-3.5,
             title=("Un seau de gelée royale", "A Bucket of Royal Jelly"),
             desc=[("Quatre fioles et un seau. Donnée à un Béhémoth apprivoisé, la gelée royale en fait une "
                    "&6Reine Béhémoth&r, plus rapide et plus solide.",
                    "Four bottles and a bucket. Fed to a tamed Beehemoth, royal jelly turns it into a &6Queen "
                    "Beehemoth&r, faster and sturdier."),
                   ("Le bloc de gelée royale ne peut être que tiré par les pistons collants, jamais poussé : "
                    "de quoi s'amuser en redstone.",
                    "A royal jelly block can only be pulled by sticky pistons, never pushed: fun for redstone.")],
             tasks=[("item", "the_bumblezone:royal_jelly_bucket")],
             deps=["desir", "beehemoth"], optional=True),
        dict(key="essence_abeilles", x=16, y=0, shape="hexagon", size=1.5,
             title=("Essence des abeilles", "Essence of the Bees"),
             desc=[("Termine tous les défis du Désir de la Reine, puis fais clic droit sur elle : elle te remet "
                    "l'&6Essence des abeilles&r.",
                    "Complete every Queen's Desire challenge, then right-click her: she hands you the &6Essence of "
                    "the Bees&r."),
                   ("Consomme-la : tu entres dans les labyrinthes sans colère, et les &6Sanctuaires sempiternels&r "
                    "s'ouvrent à toi.",
                    "Consume it: you enter Cell Mazes without wrath, and the &6Sempiternal Sanctums&r open to you.")],
             tasks=[("item", "the_bumblezone:essence_of_the_bees")],
             deps=["desir"],
             rewards=[("xp", 300)]),
        dict(key="sanctuaire", x=18, y=0,
             title=("Les Sanctuaires sempiternels", "The Sempiternal Sanctums"),
             desc=[("Six sanctuaires de cire antique, un par couleur. Une boussole de miel de sanctuaire (trouvée "
                    "dans les coffres) mène à chacun.",
                    "Six sanctums of ancient wax, one per color. A sanctum honey compass (found in chests) leads to "
                    "each one."),
                   ("Au centre, une épreuve t'attend. La réussir rapporte une essence : un objet de fin de partie "
                    "à tenir dans la main secondaire.",
                    "At the center, a trial awaits. Winning it grants an essence: an endgame item to hold in your "
                    "offhand.")],
             tasks=[("item", "the_bumblezone:ancient_wax_bricks", 4)],
             deps=["essence_abeilles"]),
        dict(key="ess_rage", x=20, y=-5,
             title=("Essence de rage", "Essence of Raging"),
             desc=[("Sanctuaire rouge. En main secondaire, elle surligne les monstres proches ; chaque monstre "
                    "surligné tué augmente ta Force, en chaîne.",
                    "Red sanctum. In the offhand it highlights nearby monsters; each highlighted kill raises your "
                    "Strength, in a chain.")],
             tasks=[("item", "the_bumblezone:essence_raging")],
             deps=["sanctuaire"],
             rewards=[("xp", 200)]),
        dict(key="ess_savoir", x=20, y=-3,
             title=("Essence du savoir", "Essence of Knowing"),
             desc=[("Sanctuaire violet. Elle révèle de très loin les créatures, les coffres, les générateurs et les "
                    "blocs suspects : l'outil rêvé pour explorer.",
                    "Purple sanctum. It reveals creatures, chests, spawners and suspicious blocks from very far "
                    "away: the dream tool for exploring.")],
             tasks=[("item", "the_bumblezone:essence_knowing")],
             deps=["sanctuaire"],
             rewards=[("xp", 200)]),
        dict(key="ess_calme", x=20, y=-1,
             title=("Essence du calme", "Essence of Calming"),
             desc=[("Sanctuaire bleu. Beaucoup de créatures cessent d'être hostiles envers toi, tant que tu "
                    "n'attaques pas et ne te fais pas toucher. Courir la vide vite.",
                    "Blue sanctum. Many creatures stop being hostile to you, as long as you don't attack or get "
                    "hit. Sprinting drains it fast.")],
             tasks=[("item", "the_bumblezone:essence_calming")],
             deps=["sanctuaire"],
             rewards=[("xp", 200)]),
        dict(key="ess_vie", x=20, y=1,
             title=("Essence de vie", "Essence of Life"),
             desc=[("Sanctuaire vert. Elle fait pousser les cultures autour de toi et soigne tes alliés et tes "
                    "animaux, en retirant poison et flétrissement.",
                    "Green sanctum. It grows crops around you and heals your allies and pets, curing poison and "
                    "wither.")],
             tasks=[("item", "the_bumblezone:essence_life")],
             deps=["sanctuaire"],
             rewards=[("xp", 200)]),
        dict(key="ess_eclat", x=20, y=3,
             title=("Essence de rayonnement", "Essence of Radiance"),
             desc=[("Sanctuaire jaune. Sous le soleil, à ciel ouvert, elle te donne régénération, vitesse, "
                    "résistance et célérité, et répare lentement ton armure.",
                    "Yellow sanctum. Under the open sun it grants regeneration, speed, resistance and haste, and "
                    "slowly repairs your armor.")],
             tasks=[("item", "the_bumblezone:essence_radiance")],
             deps=["sanctuaire"],
             rewards=[("xp", 200)]),
        dict(key="ess_continuite", x=20, y=5,
             title=("Essence de continuité", "Essence of Continuity"),
             desc=[("Sanctuaire blanc. Au lieu de mourir, tu es renvoyé à ton point de réapparition, soigné et avec "
                    "ton inventaire. Elle doit ensuite se recharger.",
                    "White sanctum. Instead of dying, you're sent back to your respawn point, healed and with your "
                    "inventory. It then needs to recharge."),
                   ("La meilleure assurance avant un combat de boss d'un autre onglet.",
                    "The best insurance before a boss fight from another tab.")],
             tasks=[("item", "the_bumblezone:essence_continuity")],
             deps=["sanctuaire"],
             rewards=[("xp", 300)]),
        dict(key="sentinelle", x=18, y=-3,
             title=("Le Guetteur de sentinelle", "The Sentry Watcher"),
             desc=[("Les statues d'abeille des sanctuaires foncent sur tout ce qui n'est pas une abeille. Avec de "
                    "la cire antique et de la cire luminescente, tu fabriques leur œuf : la tienne ne te chargera "
                    "jamais.",
                    "The sanctums' bee statues charge at anything that isn't a bee. With ancient wax and luminescent "
                    "wax you craft their egg: yours will never charge you."),
                   ("Placée face à un couloir, c'est un excellent garde.",
                    "Placed facing a corridor, it makes an excellent guard.")],
             tasks=[("item", "the_bumblezone:sentry_watcher_spawn_egg")],
             deps=["sanctuaire"], optional=True),
    ],
)
