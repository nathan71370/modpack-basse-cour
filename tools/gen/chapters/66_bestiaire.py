"""Onglet Bestiaire : les créatures et boss ajoutés au monde normal."""

CHAPTER = dict(
    id="bestiaire",
    group="aventure",
    title=("Bestiaire", "Bestiary"),
    subtitle=("Ce qui rôde dehors, et ce qu'on en tire", "What roams outside, and what it drops"),
    icon="mowziesmobs:wrought_helmet",
    quests=[
        dict(key="debut", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le monde a des dents", "The World Has Teeth"),
             desc=[("Le pack ajoute beaucoup de créatures au monde normal : des boss errants, des monstres mutants, "
                    "de nouveaux illageois, des pirates fantômes et quelques gentilles bêtes.",
                    "The pack adds plenty of creatures to the overworld: roaming bosses, mutant monsters, new "
                    "illagers, ghost pirates and a few friendly beasts."),
                   ("Chaque branche de cet onglet suit un mod. Commence par un bouclier : la moitié de ces "
                    "créatures annoncent leurs coups, et un bouclier levé au bon moment sauve la vie.",
                    "Each branch of this tab follows one mod. Start with a shield: half of these creatures "
                    "telegraph their attacks, and a shield raised at the right time saves your life.")],
             tasks=[("item", "minecraft:shield")],
             rewards=[("xp", 50), ("item", "minecraft:cooked_beef", 8)]),

        # ------------------------------------------------------------------ Creeper Overhaul
        dict(key="cr_caverne", x=-2, y=-2,
             title=("Des creepers du coin", "Local Creepers"),
             desc=[("Creeper Overhaul donne à chaque biome son creeper : de cactus au désert, de neige en "
                    "montagne, de champignon, de bambou… Celui des cavernes guette sous terre.",
                    "Creeper Overhaul gives every biome its own creeper: cactus in the desert, snow in the "
                    "mountains, mushroom, bamboo… The cave one lurks underground."),
                   ("Ils sifflent toujours avant d'exploser, mais certains laissent des effets derrière eux "
                    "(poison, lenteur) : recule vite.",
                    "They still hiss before exploding, but some leave effects behind (poison, slowness): back off "
                    "fast.")],
             tasks=[("kill", "creeperoverhaul:cave_creeper", 3)],
             deps=["debut"]),
        dict(key="cr_tour", x=-4, y=-2,
             title=("Le tour du monde des creepers", "Creeper World Tour"),
             desc=[("Trois biomes, trois creepers : désert, plaines enneigées et jungle. Une bonne excuse pour "
                    "voyager.",
                    "Three biomes, three creepers: desert, snowy plains and jungle. A good excuse to travel."),
                   ("Un chat près de la base les fait toujours fuir.",
                    "A cat near the base still scares them off.")],
             tasks=[("kill", "creeperoverhaul:desert_creeper"), ("kill", "creeperoverhaul:snowy_creeper"),
                    ("kill", "creeperoverhaul:jungle_creeper")],
             deps=["cr_caverne"], optional=True),

        # ------------------------------------------------------------------ Friends & Foes
        dict(key="ff_crabe", x=-2, y=2,
             title=("Pince de crabe", "Crab Claw"),
             desc=[("Les crabes vivent sur les plages et dans les mangroves. Leur pince, tenue en main secondaire, "
                    "allonge ta portée pour poser et casser des blocs.",
                    "Crabs live on beaches and in mangrove swamps. Their claw, held in the offhand, extends your "
                    "reach for placing and breaking blocks."),
                   ("Inoffensifs : ne prends que ce qu'il te faut.",
                    "Harmless: only take what you need.")],
             tasks=[("item", "friendsandfoes:crab_claw")],
             deps=["debut"]),
        dict(key="ff_iceologer", x=-4, y=2, shape="square",
             title=("L'Iceologer", "The Iceologer"),
             desc=[("Un illageois des biomes enneigés qui fait tomber des blocs de glace sur ta tête. Il lâche le "
                    "&6totem de gel&r.",
                    "An illager of snowy biomes that drops chunks of ice on your head. It drops the &6Totem of "
                    "Freezing&r."),
                   ("Comme le totem d'immortalité, il se déclenche quand tu es en mauvaise posture, en gelant ce "
                    "qui t'entoure. Pendant le combat, bouge sans arrêt : la glace tombe là où tu étais.",
                    "Like the totem of undying, it triggers when you're in trouble, freezing what's around you. "
                    "During the fight, keep moving: the ice falls where you were.")],
             tasks=[("kill", "friendsandfoes:iceologer"), ("item", "friendsandfoes:totem_of_freezing")],
             deps=["ff_crabe"]),
        dict(key="ff_illusion", x=-2, y=4, shape="square",
             title=("L'Illusionniste", "The Illusioner"),
             desc=[("L'illageois oublié du jeu de base revient, dans les taïgas : il se dédouble et t'aveugle. "
                    "Frappe le vrai, celui dont les flèches partent.",
                    "Vanilla's forgotten illager is back, in taigas: it splits into copies and blinds you. Hit the "
                    "real one, the one firing arrows."),
                   ("Il lâche le &6totem d'illusion&r (quand il se déclenche, des copies de toi distraient "
                    "l'ennemi) et la poussière illusoire d'Illager Invasion.",
                    "It drops the &6Totem of Illusion&r (when it triggers, copies of you distract the enemy) and "
                    "Illager Invasion's illusionary dust.")],
             tasks=[("kill", "minecraft:illusioner"), ("item", "friendsandfoes:totem_of_illusion")],
             deps=["ff_crabe"]),
        dict(key="ff_wildfire", x=-4, y=4, shape="diamond",
             title=("Le Feu-follet", "The Wildfire"),
             desc=[("Le chef des blazes, entouré de boucliers enflammés, garde les bastions du Nether. Casse ses "
                    "boucliers un par un avant de viser son corps.",
                    "The blazes' leader, ringed with fiery shields, guards Nether bastions. Break its shields one by "
                    "one before aiming at its body."),
                   ("Ses fragments de couronne se combinent en &6couronne du feu-follet&r, un casque trophée. "
                    "Résistance au feu de rigueur pendant le combat.",
                    "Its crown fragments combine into the &6Wildfire Crown&r, a trophy helmet. Fire resistance is "
                    "a must during the fight.")],
             tasks=[("kill", "friendsandfoes:wildfire"), ("item", "friendsandfoes:wildfire_crown")],
             deps=["ff_illusion"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------------ Mowzie's Mobs
        dict(key="mo_foliaath", x=2, y=-7.5,
             title=("Foliaath", "Foliaath"), same_title=True,
             desc=[("Ces plantes carnivores des jungles se cachent en buisson et mordent ce qui passe. On ne les "
                    "voit qu'au dernier moment.",
                    "These carnivorous jungle plants hide as bushes and bite whatever walks by. You only see them "
                    "at the last moment."),
                   ("Leur graine plante un bébé foliaath : un garde vert pour ta base, si tu le nourris.",
                    "Their seed plants a baby foliaath: a green guard for your base, if you feed it.")],
             tasks=[("kill", "mowziesmobs:foliaath"), ("item", "mowziesmobs:foliaath_seed")],
             deps=["debut"]),
        dict(key="mo_ferronaute", x=4, y=-9, shape="diamond", size=1.5,
             title=("Le Ferronaute", "The Ferrous Wroughtnaut"),
             desc=[("Une armure vivante géante, enfermée dans une salle souterraine derrière une grille. Il est "
                    "invulnérable de face.",
                    "A giant living suit of armor, locked in an underground chamber behind bars. It's invulnerable "
                    "from the front."),
                   ("Esquive son coup de hache : il reste planté un instant, cours dans son dos et frappe. "
                    "Recommence. Ne tente pas de le blesser de face, c'est inutile.",
                    "Dodge his axe swing: he gets stuck for a moment, run behind him and strike. Repeat. Don't "
                    "bother hitting him from the front.")],
             tasks=[("kill", "mowziesmobs:ferrous_wroughtnaut")],
             deps=["mo_foliaath"],
             rewards=[("xp", 300)]),
        dict(key="mo_hache", x=6, y=-9,
             title=("La hache forgée", "The Wrought Axe"),
             desc=[("Une hache énorme et lente, qui balaie tout devant toi. Le heaume forgé, son autre butin, est "
                    "un casque très solide.",
                    "A huge, slow axe that sweeps everything in front of you. The Wrought Helm, his other drop, is "
                    "a very sturdy helmet."),
                   ("Elle ne s'use pas : un excellent outil d'abattage aussi.",
                    "It doesn't wear out: a great tree-felling tool too.")],
             tasks=[("item", "mowziesmobs:wrought_axe")],
             deps=["mo_ferronaute"]),
        dict(key="mo_frostmaw", x=4, y=-7.5, shape="diamond", size=1.5,
             title=("Gueule-de-givre", "Frostmaw"),
             desc=[("Un grand singe des neiges qui dort parfois dans les plaines et forêts enneigées. Réveillé, il "
                    "souffle de la glace, bondit et frappe le sol.",
                    "A great snow ape that sometimes sleeps in snowy plains and forests. Awake, it breathes ice, "
                    "leaps and slams the ground."),
                   ("Combats-le à plusieurs, avec une bonne armure et beaucoup de nourriture. S'il dort, prépare-"
                    "toi avant de le frapper : le premier coup lance le combat.",
                    "Fight him as a group, with good armor and plenty of food. If he's asleep, get ready before "
                    "hitting him: the first blow starts the fight.")],
             tasks=[("kill", "mowziesmobs:frostmaw")],
             deps=["mo_foliaath"],
             rewards=[("xp", 300)]),
        dict(key="mo_cristal", x=6, y=-7.5, shape="gear",
             title=("Le cristal de glace", "The Ice Crystal"),
             desc=[("Le butin de Gueule-de-givre : tenu en main, il te laisse souffler de la glace à ton tour, et "
                    "se recharge avec le temps.",
                    "Frostmaw's loot: held in hand, it lets you breathe ice yourself, and recharges over time."),
                   ("Garde-le précieusement : l'&6Œuf stellaire&r, le but final de « La filière », exige un "
                    "cristal de glace.",
                    "Keep it safe: the &6Stellar Egg&r, the final goal of \"The Line\", requires an ice crystal.")],
             tasks=[("item", "mowziesmobs:ice_crystal")],
             deps=["mo_frostmaw"],
             rewards=[("xp", 150)]),
        dict(key="mo_umvuthana", x=8, y=-9,
             title=("Les Umvuthana", "The Umvuthana"),
             desc=[("Ces guerriers masqués vivent dans des bosquets de la savane. Approche sans masque et toute la "
                    "tribu te tombe dessus.",
                    "These masked warriors live in savanna groves. Walk in without a mask and the whole tribe "
                    "jumps you."),
                   ("Leurs masques se portent : chacun donne un effet différent (fureur, peur, foi…).",
                    "Their masks can be worn: each one gives a different effect (fury, fear, faith…).")],
             tasks=[("kill", "mowziesmobs:umvuthana", 4)],
             deps=["mo_ferronaute"]),
        dict(key="mo_umvuthi", x=10, y=-9, shape="diamond", size=1.5,
             title=("Umvuthi, l'oiseau-soleil", "Umvuthi, the Sunbird"),
             desc=[("Le chef de la tribu, au centre du bosquet. Il peut aussi échanger : contre une offrande, il "
                    "accorde la &6bénédiction du soleil&r, qui te laisse tirer des rayons solaires.",
                    "The tribe's leader, at the center of the grove. He can also trade: for an offering, he grants "
                    "the &6Sun's Blessing&r, which lets you fire solar beams."),
                   ("Vaincu, il laisse le &6Visage solaire&r, son masque. Ses frappes solaires brûlent fort : "
                    "reste en mouvement.",
                    "Defeated, he leaves the &6Sol Visage&r, his mask. His sun strikes burn hard: keep moving.")],
             tasks=[("kill", "mowziesmobs:umvuthi")],
             deps=["mo_umvuthana"],
             rewards=[("xp", 400)]),
        dict(key="mo_naga", x=8, y=-7.5,
             title=("La Naga", "The Naga"),
             desc=[("Des serpents ailés qui survolent les côtes rocheuses et crachent du poison de haut. Un arc ou "
                    "une arbalète s'impose.",
                    "Winged serpents that fly over rocky coasts and spit poison from above. Bring a bow or a "
                    "crossbow."),
                   ("Ses crocs font la dague de naga et les fléchettes empoisonnées.",
                    "Its fangs make the naga fang dagger and poison darts.")],
             tasks=[("kill", "mowziesmobs:naga"), ("item", "mowziesmobs:naga_fang")],
             deps=["mo_frostmaw"]),
        dict(key="mo_sarbacane", x=10, y=-7.5,
             title=("Sarbacane", "Blowgun"),
             desc=[("Bambou et ficelle pour la sarbacane, croc de naga, plume et bâton pour les fléchettes. Elles "
                    "empoisonnent et paralysent un court instant.",
                    "Bamboo and string for the blowgun, naga fang, feather and stick for the darts. They poison "
                    "and briefly paralyze.")],
             tasks=[("item", "mowziesmobs:blowgun"), ("item", "mowziesmobs:dart", 8)],
             deps=["mo_naga"], optional=True),
        dict(key="mo_sculpteur", x=12, y=-8.5, shape="pentagon",
             title=("Tongbi, le Sculpteur", "Tongbi, the Sculptor"),
             desc=[("Il médite au sommet d'un immense pilier de pierre, en montagne. Parle-lui pour lancer son "
                    "épreuve : grimper jusqu'à lui sans poser, casser de bloc ni voler, avant la fin du temps.",
                    "He meditates on top of a huge stone pillar in the mountains. Talk to him to start his test: "
                    "climb to him without placing or breaking blocks or flying, before time runs out."),
                   ("Réussis et il t'offre le &6gantelet terrefendeur&r, qui fait jaillir des piliers du sol.",
                    "Pass and he gives you the &6Earthrend Gauntlet&r, which raises pillars from the ground.")],
             tasks=[("item", "mowziesmobs:earthrend_gauntlet")],
             deps=["mo_umvuthi"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ Born in Chaos
        dict(key="bi_metal", x=2, y=-4,
             title=("Métal sombre", "Dark Metal"),
             desc=[("Beaucoup de créatures de Born in Chaos lâchent des &6morceaux de métal sombre&r. Neuf font un "
                    "tas, et un tas passé au haut fourneau donne un lingot.",
                    "Many Born in Chaos creatures drop &6pieces of dark metal&r. Nine make a pile, and a pile "
                    "smelted in a blast furnace gives an ingot."),
                   ("Ce métal fait les meilleures armes et armures du mod.",
                    "This metal makes the mod's best weapons and armor.")],
             tasks=[("item", "born_in_chaos_v1:dark_metal_ingot")],
             deps=["debut"]),
        dict(key="bi_chiens", x=4, y=-5.5,
             title=("Molosses de l'effroi", "Dread Hounds"),
             desc=[("Des chiens maigres qui chassent la nuit en meute. Ils lâchent de la chair et de la &6peau de "
                    "monstre&r, le cuir des armures du mod.",
                    "Gaunt dogs that hunt in packs at night. They drop flesh and &6monster skin&r, the leather of "
                    "the mod's armors."),
                   ("Dos au mur, toujours : ils encerclent.",
                    "Back to a wall, always: they surround you.")],
             tasks=[("kill", "born_in_chaos_v1:dread_hound", 3), ("item", "born_in_chaos_v1:monster_skin", 4)],
             deps=["bi_metal"]),
        dict(key="bi_meute", x=6, y=-5.5, shape="square",
             title=("Le chef de meute", "The Dire Hound Leader"),
             desc=[("Le plus gros des molosses, rare et coriace. Il lâche son croc, un trophée de chasse.",
                    "The biggest of the hounds, rare and tough. It drops its fang, a hunting trophy."),
                   ("Il ne vient jamais seul : élimine les petits d'abord.",
                    "It never comes alone: take out the small ones first.")],
             tasks=[("kill", "born_in_chaos_v1:dire_hound_leader")],
             deps=["bi_chiens"],
             rewards=[("xp", 150)]),
        dict(key="bi_supreme", x=4, y=-2.5, shape="square",
             title=("Le Suprême Appelle-os", "The Supreme Bonescaller"),
             desc=[("Un nécromancien squelette qui invoque des os et des squelettes en renfort. Le Suprême revient "
                    "à la vie une fois avant de tomber pour de bon.",
                    "A skeleton necromancer that summons bones and skeleton reinforcements. The Supreme one comes "
                    "back to life once before falling for good."),
                   ("Il lâche le totem de mort, qui t'évite une mort contre ta satiété.",
                    "It drops the Death Totem, which saves you from death in exchange for your hunger.")],
             tasks=[("kill", "born_in_chaos_v1:supreme_bonescaller")],
             deps=["bi_metal"],
             rewards=[("xp", 200)]),
        dict(key="bi_chevalier", x=6, y=-4, shape="diamond",
             title=("Le Chevalier déchu du chaos", "The Fallen Chaos Knight"),
             desc=[("Un chevalier en armure sombre, très résistant. C'est lui qui lâche l'&6amélioration sombre&r, "
                    "le modèle de forge de l'armure en métal sombre.",
                    "A knight in dark armor, very resilient. He's the one who drops the &6Dark Upgrade&r, the "
                    "smithing template of dark metal armor.")],
             tasks=[("kill", "born_in_chaos_v1:fallen_chaos_knight"), ("item", "born_in_chaos_v1:dark_upgrade")],
             deps=["bi_metal"],
             rewards=[("xp", 200)]),
        dict(key="bi_armure", x=8, y=-4,
             title=("Armure en métal sombre", "Dark Metal Armor"),
             desc=[("Plaque de blindage (lingot de métal sombre + peau de monstre), amélioration sombre et pièce en "
                    "netherite à la table de forgeron.",
                    "Armor plate (dark metal ingot + monster skin), dark upgrade and a netherite piece at the "
                    "smithing table."),
                   ("Quand ta vie baisse, elle te plonge dans une rage meurtrière.",
                    "When your health runs low, it sends you into a murderous rampage.")],
             tasks=[("item", "born_in_chaos_v1:dark_metal_armor_chestplate")],
             deps=["bi_chevalier"],
             rewards=[("xp", 150)]),
        dict(key="bi_cauchemar", x=6, y=-2.5, shape="square",
             title=("Le Rôdeur des cauchemars", "The Nightmare Stalker"),
             desc=[("Une créature qui chasse dans le noir. Elle lâche sa griffe et son crâne, et beaucoup de peau "
                    "de monstre.",
                    "A creature that hunts in the dark. It drops its claw and its skull, and lots of monster skin."),
                   ("Le crâne coiffe l'armure du cauchemar, qui te rend plus rapide dans l'obscurité.",
                    "The skull tops the Nightmare armor, which makes you faster in the dark.")],
             tasks=[("kill", "born_in_chaos_v1:nightmare_stalker")],
             deps=["bi_chiens"],
             rewards=[("xp", 150)]),
        dict(key="bi_faux", x=8, y=-2.5,
             title=("La faux du cauchemar", "The Nightmare Scythe"),
             desc=[("Griffe du rôdeur, lingot de métal sombre et manche en os. Chaque coup te soigne et flétrit la "
                    "cible.",
                    "Stalker claw, dark metal ingot and bone handle. Each hit heals you and withers the target.")],
             tasks=[("item", "born_in_chaos_v1:nightmare_scythe")],
             deps=["bi_cauchemar"], optional=True),

        # ------------------------------------------------------------------ Mutant Monsters
        dict(key="mu_zombie", x=2, y=-1, shape="diamond",
             title=("Zombie mutant", "Mutant Zombie"),
             desc=[("Rare, la nuit : un zombie énorme qui frappe le sol et se relève une fois tombé. Quand il est à "
                    "terre, mets-lui le feu au briquet pour l'achever.",
                    "Rare, at night: a huge zombie that slams the ground and gets back up once downed. While it's "
                    "down, set it on fire with flint and steel to finish it."),
                   ("Il lâche le &6marteau de Hulk&r.",
                    "It drops the &6Hulk Hammer&r.")],
             tasks=[("kill", "mutantmonsters:mutant_zombie")],
             deps=["debut"],
             rewards=[("xp", 200)]),
        dict(key="mu_marteau", x=4, y=-1,
             title=("Le marteau de Hulk", "The Hulk Hammer"),
             desc=[("Clic droit sur le sol : une onde de choc soulève tout ce qui est devant toi.",
                    "Right-click the ground: a shockwave throws up everything in front of you.")],
             tasks=[("item", "mutantmonsters:hulk_hammer")],
             deps=["mu_zombie"]),
        dict(key="mu_squelette", x=6, y=-1, shape="diamond",
             title=("Squelette mutant", "Mutant Skeleton"),
             desc=[("Un archer géant qui tire des flèches perforantes et frappe au corps à corps. Il se brise en "
                    "pièces détachées : côtes, bassin, membres, crâne, épaulières.",
                    "A giant archer that fires piercing arrows and fights up close. It shatters into parts: ribs, "
                    "pelvis, limbs, skull, shoulder pads."),
                   ("Il faut souvent en tuer plusieurs pour réunir toutes les pièces.",
                    "You often need to kill several to collect all the parts.")],
             tasks=[("kill", "mutantmonsters:mutant_skeleton")],
             deps=["mu_marteau"],
             rewards=[("xp", 200)]),
        dict(key="mu_armure", x=8, y=-1,
             title=("Armure de squelette mutant", "Mutant Skeleton Armor"),
             desc=[("Côtes → cage thoracique, + bras (membres et épaulières) → plastron. Le crâne fait le casque, "
                    "le bassin les jambières, les membres les bottes.",
                    "Ribs → rib cage, + arms (limbs and shoulder pads) → chestplate. The skull makes the helmet, the "
                    "pelvis the leggings, the limbs the boots."),
                   ("L'ensemble complet renforce tes tirs à l'arc et à l'arbalète.",
                    "The full set boosts your bow and crossbow shots.")],
             tasks=[("item", "mutantmonsters:mutant_skeleton_chestplate")],
             deps=["mu_squelette"],
             rewards=[("xp", 150)]),
        dict(key="mu_creeper", x=2, y=0.5, shape="diamond",
             title=("Creeper mutant", "Mutant Creeper"),
             desc=[("Un creeper à quatre pattes qui saute, charge et explose sans mourir… jusqu'à la dernière "
                    "explosion. Éloigne-toi quand il gonfle.",
                    "A four-legged creeper that jumps, charges and explodes without dying… until its last blast. "
                    "Get away when it swells."),
                   ("Ses éclats de creeper font exploser ce que tu frappes ; ses œufs donnent des mini-creepers "
                    "dociles.",
                    "Its creeper shards make what you hit explode; its eggs hatch tame creeper minions.")],
             tasks=[("kill", "mutantmonsters:mutant_creeper"), ("item", "mutantmonsters:creeper_shard")],
             deps=["debut"],
             rewards=[("xp", 200)]),
        dict(key="mu_enderman", x=4, y=0.5, shape="diamond",
             title=("Enderman mutant", "Mutant Enderman"),
             desc=[("Quatre bras, des blocs qui volent, des clones et des téléportations. Ne le regarde pas en "
                    "face sans casque ou citrouille.",
                    "Four arms, flying blocks, clones and teleports. Don't stare at it without a helmet or "
                    "pumpkin."),
                   ("Il lâche la &6main d'âme d'Ender&r : elle saisit et lance les blocs, et téléporte là où tu "
                    "vises.",
                    "It drops the &6Endersoul Hand&r: it grabs and throws blocks, and teleports where you aim.")],
             tasks=[("kill", "mutantmonsters:mutant_enderman"), ("item", "mutantmonsters:endersoul_hand")],
             deps=["mu_creeper"],
             rewards=[("xp", 250)]),

        # ------------------------------------------------------------------ Illager Invasion
        dict(key="il_platine", x=2, y=2,
             title=("Du platine illageois", "Illager Platinum"),
             desc=[("Avec Illager Invasion, pillards et ravageurs lâchent parfois des &6morceaux de platine&r. "
                    "Ils font des feuilles de platine, utilisables en ornement d'armure.",
                    "With Illager Invasion, pillagers and ravagers sometimes drop &6platinum chunks&r. They make "
                    "platinum sheets, usable as an armor trim material."),
                   ("Le mod ajoute ses propres repaires : fort illageois, tour de l'illusionniste, huttes du "
                    "sorcier et de l'invocateur de feu, labyrinthe.",
                    "The mod adds its own lairs: illager fort, illusioner tower, sorcerer and firecaller huts, "
                    "labyrinth.")],
             tasks=[("item", "illagerinvasion:platinum_chunk", 3)],
             deps=["debut"]),
        dict(key="il_sorcier", x=4, y=2, shape="square",
             title=("Le Sorcier", "The Sorcerer"),
             desc=[("Il lance des sorts depuis sa hutte et dans les raids. Il lâche de la &6poussière étrange&r.",
                    "He casts spells from his hut and in raids. He drops &6unusual dust&r.")],
             tasks=[("kill", "illagerinvasion:sorcerer"), ("item", "illagerinvasion:unusual_dust")],
             deps=["il_platine"]),
        dict(key="il_illusionniste", x=4, y=3.5,
             title=("Poussière illusoire", "Illusionary Dust"),
             desc=[("L'illusionniste, dans sa tour ou dans les taïgas, lâche de la &6poussière illusoire&r. Les deux "
                    "poussières sont nécessaires à la gemme bénie.",
                    "The illusioner, in its tower or in taigas, drops &6illusionary dust&r. Both dusts are needed "
                    "for the hallowed gem.")],
             tasks=[("item", "illagerinvasion:illusionary_dust")],
             deps=["il_platine"]),
        dict(key="il_gemme", x=6, y=2.5,
             title=("La gemme bénie", "The Hallowed Gem"),
             desc=[("Diamant, éclats d'améthyste et les deux poussières. Une pierre précieuse qui sert au cor de "
                    "vision.",
                    "Diamond, amethyst shards and both dusts. A precious stone used in the Horn of Sight.")],
             tasks=[("item", "illagerinvasion:hallowed_gem")],
             deps=["il_sorcier", "il_illusionniste"]),
        dict(key="il_cor", x=8, y=2,
             title=("Le cor de vision", "The Horn of Sight"),
             desc=[("Corne de chèvre, or et gemme bénie. Souffle dedans : les créatures proches s'illuminent à "
                    "travers les murs.",
                    "Goat horn, gold and hallowed gem. Blow into it: nearby creatures glow through walls."),
                   ("Parfait pour nettoyer un manoir ou un fort sans surprise.",
                    "Perfect to clear a mansion or a fort with no surprises.")],
             tasks=[("item", "illagerinvasion:horn_of_sight")],
             deps=["il_gemme"]),
        dict(key="il_invocateur", x=6, y=4, shape="diamond",
             title=("L'Invocateur", "The Invoker"),
             desc=[("Le boss illageois : boucliers magiques, crocs, téléportations et renforts. Il lâche l'"
                    "&6essence primitive&r.",
                    "The illager boss: magic shields, fangs, teleports and reinforcements. He drops &6primal "
                    "essence&r."),
                   ("Casse son bouclier avant de le frapper, et tue les renforts vite.",
                    "Break his shield before hitting him, and kill the reinforcements quickly.")],
             tasks=[("kill", "illagerinvasion:invoker"), ("item", "illagerinvasion:primal_essence")],
             deps=["il_platine"],
             rewards=[("xp", 300)]),
        dict(key="il_table", x=8, y=4,
             title=("La table d'imprégnation", "The Imbuing Table"),
             desc=[("Chêne noir, cuivre, fiole d'expérience, papier et essence primitive. Elle pousse un "
                    "enchantement au-delà de son niveau normal.",
                    "Dark oak, copper, a bottle o' enchanting, paper and primal essence. It pushes an enchantment "
                    "beyond its normal level."),
                   ("Vérifie dans JEI quels enchantements elle accepte avant d'y sacrifier un livre précieux.",
                    "Check in JEI which enchantments it accepts before sacrificing a precious book.")],
             tasks=[("item", "illagerinvasion:imbuing_table")],
             deps=["il_invocateur"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------------ Aquamirae
        dict(key="aq_poisson", x=2, y=6,
             title=("Le Labyrinthe de glace", "The Ice Maze"),
             desc=[("Aquamirae recouvre les océans gelés profonds d'un labyrinthe de glace plein d'épaves. Les "
                    "baudroies géantes y chassent : elles lâchent nageoires, crocs et leurre lumineux.",
                    "Aquamirae covers deep frozen oceans with an ice maze full of wrecks. Giant anglerfish hunt "
                    "there: they drop fins, fangs and glowing lures."),
                   ("Viens en bateau, avec Respiration aquatique et une source de lumière : il fait sombre sous la "
                    "glace.",
                    "Come by boat, with water breathing and a light source: it's dark under the ice.")],
             tasks=[("kill", "aquamirae:anglerfish"), ("item", "aquamirae:fin", 2)],
             deps=["debut"]),
        dict(key="aq_modele", x=4, y=6,
             title=("Modèle terrible", "Terrible Template"),
             desc=[("Croc de baudroie et nageoires font le modèle d'amélioration terrible. Il transforme l'armure "
                    "en fer en armure terrible, plus efficace contre les créatures du labyrinthe.",
                    "Angler fang and fins make the terrible upgrade template. It turns iron armor into terrible "
                    "armor, more effective against the maze's creatures."),
                   ("Garde un modèle : il entre aussi dans le modèle abyssal.",
                    "Keep one template: it also goes into the abyssal template.")],
             tasks=[("item", "aquamirae:terrible_upgrade_smithing_template")],
             deps=["aq_poisson"]),
        dict(key="aq_armure", x=6, y=6,
             title=("Armure terrible", "Terrible Armor"),
             desc=[("Pièce en fer + modèle + nageoire à la table de forgeron. Les armes terribles (lame, crochet, "
                    "croc, chakram) se fabriquent avec les mêmes trophées.",
                    "Iron piece + template + fin at the smithing table. Terrible weapons (blade, cleaver, fang, "
                    "chakram) are crafted from the same trophies.")],
             tasks=[("item", "aquamirae:terrible_chestplate")],
             deps=["aq_modele"], optional=True),
        dict(key="aq_cor", x=2, y=8,
             title=("La corne de coquillage", "The Shell Horn"),
             desc=[("Fouille les navires pirates gelés : on y trouve la &6corne de coquillage&r, qui invoque le "
                    "fantôme de la capitaine Cornelia.",
                    "Search the frozen pirate ships: you'll find the &6Shell Horn&r, which summons the ghost of "
                    "Captain Cornelia."),
                   ("Elle ne fonctionne que près de l'eau, dans le Labyrinthe de glace.",
                    "It only works near water, inside the Ice Maze.")],
             tasks=[("item", "aquamirae:shell_horn")],
             deps=["aq_poisson"]),
        dict(key="aq_cornelia", x=4, y=8, shape="diamond", size=1.5,
             title=("Capitaine Cornelia", "Captain Cornelia"),
             desc=[("Le fantôme de la capitaine se bat à la lame et appelle des renforts de l'au-delà. Combats-la "
                    "sur un pont de navire, pas dans l'eau.",
                    "The captain's ghost fights with a blade and calls reinforcements from beyond. Fight her on a "
                    "ship's deck, not in the water."),
                   ("Elle lâche la &6clé gelée&r, et parfois le trident Perce-marée.",
                    "She drops the &6Frozen Key&r, and sometimes the Tidepiercer.")],
             tasks=[("kill", "aquamirae:captain_cornelia")],
             deps=["aq_cor"],
             rewards=[("xp", 400)]),
        dict(key="aq_cle", x=6, y=8,
             title=("La clé gelée", "The Frozen Key"),
             desc=[("Elle ouvre un coffre gelé caché au fond du labyrinthe, plein de trésors pirates.",
                    "It opens a frozen chest hidden deep in the maze, full of pirate treasure."),
                   ("Avec Lootr, chaque joueur a son propre butin dans les coffres normaux, mais une seule clé "
                    "n'ouvre qu'un coffre gelé.",
                    "With Lootr each player gets their own loot in normal chests, but one key only opens one "
                    "frozen chest.")],
             tasks=[("item", "aquamirae:frozen_key")],
             deps=["aq_cornelia"]),
        dict(key="aq_echo", x=8, y=6,
             title=("Écho du cimetière marin", "Ship Graveyard Echo"),
             desc=[("La trace étrange laissée par le Briseur de navires, la plus terrible créature du labyrinthe. "
                    "Le disque fêlé, trouvé dans les épaves, l'invoque.",
                    "The eerie trace left by the Shipbreaker, the maze's most fearsome creature. The cracked "
                    "record, found in wrecks, summons it."),
                   ("Les échos entrent dans l'armure de récupérateur, la boussole à écho et le modèle abyssal.",
                    "Echoes go into salvager armor, the echo compass and the abyssal template.")],
             tasks=[("item", "aquamirae:ship_graveyard_echo")],
             deps=["aq_modele"]),
        dict(key="aq_mere", x=8, y=8, shape="square",
             title=("La Mère du labyrinthe", "The Maze Mother"),
             desc=[("Une créature géante qui garde les profondeurs du labyrinthe. Elle lâche l'&6améthyste "
                    "abyssale&r.",
                    "A giant creature guarding the depths of the maze. She drops &6abyssal amethyst&r.")],
             tasks=[("kill", "aquamirae:maze_mother"), ("item", "aquamirae:abyssal_amethyst")],
             deps=["aq_cle"],
             rewards=[("xp", 300)]),
        dict(key="aq_abyssal", x=10, y=7, shape="pentagon",
             title=("Armure abyssale", "Abyssal Armor"),
             desc=[("Modèle abyssal (améthyste abyssale + écho + modèle terrible), puis pièce en diamant + améthyste "
                    "abyssale à la table de forgeron.",
                    "Abyssal template (abyssal amethyst + echo + terrible template), then a diamond piece + abyssal "
                    "amethyst at the smithing table."),
                   ("La meilleure armure d'Aquamirae. La tiare abyssale, elle, se fabrique avec un totem "
                    "d'immortalité.",
                    "Aquamirae's best armor. The abyssal tiara is crafted with a totem of undying.")],
             tasks=[("item", "aquamirae:abyssal_brigandine")],
             deps=["aq_mere", "aq_echo"],
             rewards=[("xp", 200)]),
    ],
)
