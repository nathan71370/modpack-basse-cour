"""Onglet Industrial Foregoing (+ Mob Grinding Utils)."""

CHAPTER = dict(
    id="industrialforegoing",
    group="tech",
    title=("Industrial Foregoing", "Industrial Foregoing"),
    subtitle=("Plastique, fermes automatiques et lasers", "Plastic, automated farms and lasers"),
    icon="industrialforegoing:machine_frame_simple",
    quests=[
        # ------------------------------------------------------------------ bases
        dict(key="cadre", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le châssis pitoyable", "The Pitiful Frame"),
             desc=[("Toutes les machines d'Industrial Foregoing reposent sur un châssis, en quatre paliers : "
                    "pitoyable, simple, avancé et suprême. On commence en bas de l'échelle.",
                    "Every Industrial Foregoing machine sits on a frame, in four tiers: pitiful, simple, "
                    "advanced and supreme. We start at the bottom."),
                   ("&cRecette du pack&r : des bûches, des &6engrenages de fonte&r (chapitre 1 de « La "
                    "filière ») et un bloc de redstone.",
                    "&cPack recipe&r: logs, &6Cast Iron Gears&r (chapter 1 of \"The Line\") and a redstone "
                    "block."),
                   ("Fabrique-en trois ou quatre d'un coup : les premières machines en mangent chacune un.",
                    "Make three or four at once: each early machine eats one.")],
             tasks=[("item", "industrialforegoing:machine_frame_pity", 2)],
             rewards=[("xp", 100), ("item", "minecraft:redstone_block", 2)]),
        dict(key="engrenages", x=0, y=-2.5,
             title=("Engrenages", "Gears"),
             desc=[("Fer, or et diamant se taillent en engrenages (quatre lingots ou gemmes chacun). L'engrenage "
                    "d'or est partout, celui de diamant sert aux machines plus avancées.",
                    "Iron, gold and diamond can be cut into gears (four ingots or gems each). The gold gear is "
                    "everywhere, the diamond one goes into more advanced machines."),
                   ("Garde-en toujours quelques-uns d'avance, c'est souvent eux qui manquent.",
                    "Always keep a few spare, they're usually what you're missing.")],
             tasks=[("item", "industrialforegoing:iron_gear", 2), ("item", "industrialforegoing:gold_gear", 4)],
             deps=["cadre"]),
        dict(key="pitiful", x=0, y=2.5,
             title=("Générateur pitoyable", "Pitiful Generator"),
             desc=[("Il brûle n'importe quel combustible pour un peu de FE. Il porte bien son nom : il continue "
                    "de brûler même quand son stock d'énergie est plein.",
                    "It burns any fuel for a little FE. It deserves its name: it keeps burning even when its "
                    "buffer is full."),
                   ("Suffisant pour lancer les premières machines ; remplace-le dès que le biocarburant arrive.",
                    "Enough to start the first machines; replace it as soon as biofuel arrives.")],
             tasks=[("item", "industrialforegoing:pitiful_generator")],
             deps=["cadre"]),
        dict(key="extracteur", x=2.5, y=0,
             title=("Extracteur de fluide", "Fluid Extractor"),
             desc=[("Posé face à une bûche, il en tire du &elatex&r. La bûche s'use : elle devient écorcée, "
                    "puis disparaît.",
                    "Placed facing a log, it pulls &elatex&r out of it. The log wears down: it gets stripped, "
                    "then vanishes."),
                   ("Plusieurs extracteurs peuvent viser la même bûche. Un arbre planté devant, une ferme "
                    "automatique derrière, et le latex coule sans fin.",
                    "Several extractors can work the same log. Plant a tree in front, run a tree farm behind "
                    "it, and latex flows forever.")],
             tasks=[("item", "industrialforegoing:fluid_extractor")],
             deps=["cadre"]),
        dict(key="lpu", x=4.5, y=0,
             title=("Unité de traitement du latex", "Latex Processing Unit"),
             desc=[("750 mB de latex et 500 mB d'eau donnent du caoutchouc sec. Il lui faut de l'énergie et "
                    "une arrivée d'eau.",
                    "750 mB of latex and 500 mB of water make dry rubber. It needs power and a water supply."),
                   ("Colle-la à l'extracteur : il pousse le latex directement dedans.",
                    "Put it right against the extractor: it pushes the latex straight in.")],
             tasks=[("item", "industrialforegoing:latex_processing_unit"),
                    ("item", "industrialforegoing:dryrubber", 4)],
             deps=["extracteur"]),
        dict(key="plastique", x=6.5, y=0, shape="hexagon", size=1.5,
             title=("Plastique", "Plastic"),
             desc=[("Le caoutchouc sec se cuit au four et devient du &6plastique&r. Presque toutes les machines "
                    "suivantes en demandent.",
                    "Dry rubber smelts into &6plastic&r. Almost every machine from here on asks for it."),
                   ("Automatise la chaîne extracteur → unité → four dès maintenant, tu en voudras des centaines.",
                    "Automate the extractor → unit → furnace chain right away, you'll want hundreds.")],
             tasks=[("item", "industrialforegoing:plastic", 16)],
             deps=["lpu"],
             rewards=[("xp", 100)]),
        dict(key="dissolution", x=8.5, y=0, shape="gear", size=1.5,
             title=("Chambre de dissolution", "Dissolution Chamber"),
             desc=[("L'atelier central du mod : jusqu'à huit objets et un fluide donnent un résultat. Les "
                    "recettes sont sans forme, les objets vont dans n'importe quelle case.",
                    "The mod's main workshop: up to eight items and one fluid make one result. Recipes are "
                    "shapeless, items go in any slot."),
                   ("Les châssis, les améliorations, les lentilles et les outils infinis passent tous par elle. "
                    "Garde-lui une réserve de latex.",
                    "Frames, addons, lenses and infinity tools all go through it. Keep it a latex supply.")],
             tasks=[("item", "industrialforegoing:dissolution_chamber")],
             deps=["plastique", "engrenages"],
             rewards=[("xp", 100)]),
        dict(key="cadre_simple", x=10.5, y=0, shape="diamond",
             title=("Châssis simple", "Simple Frame"),
             desc=[("Dans la chambre : plastique, châssis pitoyable, briques du Nether, fer, engrenage d'or et "
                    "250 mB de latex.",
                    "In the chamber: plastic, a pitiful frame, nether bricks, iron, a gold gear and 250 mB of "
                    "latex."),
                   ("Il ouvre le laser de forage, les lits hydroponiques et la station de fermentation.",
                    "It unlocks the laser drill, hydroponic beds and the fermentation station.")],
             tasks=[("item", "industrialforegoing:machine_frame_simple")],
             deps=["dissolution"]),
        dict(key="cadre_avance", x=13, y=0, shape="diamond",
             title=("Châssis avancé", "Advanced Frame"),
             desc=[("Plastique, châssis simple, deux débris de netherite, or, engrenage de diamant et 500 mB de "
                    "&dslime rose&r, celui de l'usine d'abattage.",
                    "Plastic, a simple frame, two netherite scraps, gold, a diamond gear and 500 mB of &dpink "
                    "slime&r from the slaughter factory."),
                   ("Les débris de netherite sont le vrai frein : va les chercher dans le Nether, ou demande-les "
                    "à une poule.",
                    "Netherite scrap is the real bottleneck: dig it up in the Nether, or ask a chicken.")],
             tasks=[("item", "industrialforegoing:machine_frame_advanced")],
             deps=["cadre_simple", "abattoir"],
             rewards=[("xp", 150)]),
        dict(key="cadre_supreme", x=15.5, y=0, shape="diamond", size=1.5,
             title=("Châssis suprême", "Supreme Frame"),
             desc=[("Le dernier palier : plastique, châssis avancé, deux lingots de netherite, diamants, "
                    "engrenage de diamant et 135 mB de &5gaz d'éther&r.",
                    "The last tier: plastic, an advanced frame, two netherite ingots, diamonds, a diamond gear "
                    "and 135 mB of &5ether gas&r."),
                   ("L'éther demande un Wither vivant : c'est le grand saut du chapitre.",
                    "Ether needs a living Wither: this is the chapter's big leap.")],
             tasks=[("item", "industrialforegoing:machine_frame_supreme")],
             deps=["cadre_avance", "ether"],
             rewards=[("xp", 250)]),
        dict(key="wither", x=18, y=0, shape="octagon",
             title=("Usine à Withers", "Wither Factory"),
             desc=[("Le constructeur de Wither assemble tout seul la structure d'invocation (trois crânes de "
                    "Wither squelette, quatre sable des âmes) dans sa zone.",
                    "The wither builder assembles the summoning structure on its own (three wither skeleton "
                    "skulls, four soul sand) in its area."),
                   ("Couplé au broyeur de créatures et à une base laser à fluide, il fait tourner une boucle "
                    "étoiles du Nether + éther. Enferme bien tout ça : un Wither qui s'échappe, ça se voit.",
                    "Paired with a mob crusher and a fluid laser base, it runs a nether star + ether loop. Wall "
                    "it in properly: an escaped Wither gets noticed.")],
             tasks=[("item", "industrialforegoing:wither_builder")],
             deps=["cadre_supreme"],
             rewards=[("xp", 250)]),

        # ------------------------------------------------------------------ énergie
        dict(key="bioreacteur", x=4.5, y=2.5,
             title=("Bioréacteur", "Bioreactor"),
             desc=[("Avec de l'eau, il transforme graines, pousses, teintures (et même des crânes) en "
                    "&5biocarburant&r.",
                    "With water, it turns seeds, saplings, dyes (and even skulls) into &5biofuel&r."),
                   ("Plus il contient de sortes d'objets différentes, plus chaque objet rapporte : varie les "
                    "entrées.",
                    "The more different item types it holds, the more each one yields: mix up the inputs.")],
             tasks=[("item", "industrialforegoing:bioreactor")],
             deps=["plastique"]),
        dict(key="biocarburant", x=6.5, y=2.5,
             title=("Générateur à biocarburant", "Biofuel Generator"),
             desc=[("160 FE/t, et il s'arrête quand son stock est plein, lui. C'est la centrale de référence "
                    "d'Industrial Foregoing.",
                    "160 FE/t, and it stops when its buffer is full. It's Industrial Foregoing's go-to power "
                    "plant."),
                   ("Le biocarburant sert aussi aux outils infinis : il les fait consommer du carburant au lieu "
                    "de l'énergie.",
                    "Biofuel also feeds infinity tools: they burn it instead of power.")],
             tasks=[("item", "industrialforegoing:biofuel_generator")],
             deps=["bioreacteur"],
             rewards=[("xp", 75)]),

        # ------------------------------------------------------------------ créatures
        dict(key="mit", x=8.5, y=2.5,
             title=("Outil d'emprisonnement", "Mob Imprisonment Tool"),
             desc=[("Clic droit sur une créature pour l'enfermer dedans, clic droit au sol pour la relâcher. "
                    "Plastique et larme de Ghast.",
                    "Right-click a mob to trap it inside, right-click the ground to release it. Plastic and a "
                    "ghast tear."),
                   ("Indispensable pour déménager des animaux, et pour le duplicateur.",
                    "Essential to move animals around, and for the duplicator.")],
             tasks=[("item", "industrialforegoing:mob_imprisonment_tool")],
             deps=["plastique"]),
        dict(key="abattoir", x=10.5, y=2.5,
             title=("Usine d'abattage", "Mob Slaughter Factory"),
             desc=[("Elle transforme les créatures de sa zone en &cviande liquide&r et en &dslime rose&r, sans "
                    "butin ni expérience. Les animaux paisibles donnent plus de slime rose.",
                    "It turns mobs in its area into &cliquid meat&r and &dpink slime&r, with no drops or "
                    "experience. Passive mobs give more pink slime."),
                   ("Le slime rose est la clé du châssis avancé et de la foreuse infinie. Une ferme à vaches "
                    "devant, et c'est parti.",
                    "Pink slime is the key to the advanced frame and the infinity drill. A cow farm in front "
                    "and you're off.")],
             tasks=[("item", "industrialforegoing:mob_slaughter_factory")],
             deps=["plastique"]),
        dict(key="broyeur", x=13, y=2.5,
             title=("Broyeur de créatures", "Mob Crusher"),
             desc=[("Il tue les créatures comme le ferait un joueur : vrai butin, plus de l'&aessence&r "
                    "(l'expérience en liquide).",
                    "It kills mobs as a player would: real drops, plus &aessence&r (liquid experience)."),
                   ("Un autre mode remplace l'essence par du butin avec Fortune au hasard. L'essence alimente "
                    "l'usine d'enchantement et le duplicateur.",
                    "An alternate mode swaps the essence for drops with random Fortune. Essence feeds the "
                    "enchantment factory and the duplicator.")],
             tasks=[("item", "industrialforegoing:mob_crusher"), ("item", "industrialforegoing:essence_bucket")],
             deps=["cadre_avance"]),
        dict(key="duplicateur", x=15.5, y=2.5,
             title=("Duplicateur de créatures", "Mob Duplicator"),
             desc=[("Mets une créature capturée dans l'outil d'emprisonnement, donne-lui de l'énergie et de "
                    "l'essence : il en fait apparaître des copies autour de lui.",
                    "Give it a mob stored in an imprisonment tool, plus power and essence: it spawns copies "
                    "around itself."),
                   ("Il s'arrête tout seul s'il y a trop de monde. Associé au broyeur, c'est une ferme à butin "
                    "complète, sans spawner.",
                    "It stops by itself when it's too crowded. Next to a crusher, it's a full loot farm with no "
                    "spawner.")],
             tasks=[("item", "industrialforegoing:mob_duplicator")],
             deps=["broyeur", "mit"],
             rewards=[("xp", 150)]),

        # ------------------------------------------------------------------ lasers
        dict(key="laser", x=10.5, y=5,
             title=("Laser de forage", "Laser Drill"),
             desc=[("Seul, il ne mine rien : il charge la première base laser (à minerai ou à fluide) qu'il "
                    "trouve dans sa zone.",
                    "Alone, it mines nothing: it charges the first laser base (ore or fluid) it finds in its "
                    "area."),
                   ("Prévois-en plusieurs autour d'une même base pour la remplir plus vite.",
                    "Put several around one base to fill it faster.")],
             tasks=[("item", "industrialforegoing:laser_drill")],
             deps=["cadre_simple"]),
        dict(key="lentille", x=13, y=5,
             title=("Lentilles laser", "Laser Lenses"),
             desc=[("Quatre vitres, une teinture et un peu de latex dans la chambre de dissolution. Chaque couleur "
                    "favorise certains minerais ; la lentille n'est jamais consommée.",
                    "Four glass panes, a dye and some latex in the dissolution chamber. Each color favors certain "
                    "ores; the lens is never used up."),
                   ("Bleu clair pour les diamants, violet pour l'éther : JEI montre ce que chaque lentille "
                    "pousse, selon la profondeur et le biome.",
                    "Light blue for diamonds, purple for ether: JEI shows what each lens boosts, by depth and "
                    "biome.")],
             tasks=[("item", "industrialforegoing:light_blue_laser_lens")],
             deps=["laser", "dissolution"]),
        dict(key="base_minerai", x=15.5, y=5, shape="hexagon",
             title=("Base laser à minerai", "Ore Laser Base"),
             desc=[("Chargée par les lasers, elle produit des minerais à partir de rien. Ce qu'elle sort dépend "
                    "du biome, de la profondeur réglée et de la lentille.",
                    "Charged by lasers, it produces ores out of nothing. What it outputs depends on the biome, "
                    "the set depth and the lens."),
                   ("Une source de minerai infinie : branche-la sur ton système de traitement des minerais.",
                    "An infinite ore source: hook it to your ore processing line.")],
             tasks=[("item", "industrialforegoing:ore_laser_base")],
             deps=["lentille", "cadre_avance"],
             rewards=[("xp", 150)]),
        dict(key="base_fluide", x=18, y=5,
             title=("Base laser à fluide", "Fluid Laser Base"),
             desc=[("Même principe, pour les fluides : lave, pétrole… et le gaz d'éther. Certains fluides "
                    "demandent une créature précise juste sous la base.",
                    "Same idea for fluids: lava, oil… and ether gas. Some fluids need a specific mob right "
                    "under the base."),
                   ("Elle aussi attend une lentille dans son emplacement de catalyseur.",
                    "It also needs a lens in its catalyst slot.")],
             tasks=[("item", "industrialforegoing:fluid_laser_base")],
             deps=["base_minerai"]),
        dict(key="ether", x=20.5, y=5, shape="diamond", size=1.5,
             title=("Gaz d'éther", "Ether Gas"),
             desc=[("Lentille violette dans la base à fluide, et un &5Wither vivant&r coincé juste dessous : la "
                    "base récolte de l'éther.",
                    "A purple lens in the fluid base and a &5living Wither&r stuck right under it: the base "
                    "harvests ether."),
                   ("Le premier Wither, tu le poses à la main. Enferme-le dans de l'obsidienne ou du verre teinté "
                    "solide (celui de Mob Grinding Utils résiste), et garde tes distances.",
                    "You place the first Wither by hand. Box it in obsidian or tough tinted glass (Mob Grinding "
                    "Utils' holds up), and keep your distance."),
                   ("L'éther sert au châssis suprême et accélère énormément les lits hydroponiques.",
                    "Ether goes into the supreme frame and massively speeds up hydroponic beds.")],
             tasks=[("item", "industrialforegoing:ether_gas_bucket")],
             deps=["base_fluide"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ cultures
        dict(key="semeur", x=4.5, y=-2.5,
             title=("Semeur de plantes", "Plant Sower"),
             desc=[("Il plante graines et pousses dans sa zone. Ses neuf cases colorées correspondent aux neuf "
                    "secteurs marqués sur son dessus.",
                    "It plants seeds and saplings in its area. Its nine colored slots match the nine sectors "
                    "marked on its top."),
                   ("Une seule sorte de graine par case, et ta ferme reste bien rangée.",
                    "One kind of seed per slot and your farm stays tidy.")],
             tasks=[("item", "industrialforegoing:plant_sower")],
             deps=["plastique", "engrenages"]),
        dict(key="recolteur", x=6.5, y=-2.5,
             title=("Récolteur de plantes", "Plant Gatherer"),
             desc=[("Il coupe les arbres entiers et récolte les cultures mûres. Chaque opération produit un peu "
                    "de boue (sludge).",
                    "It chops whole trees and harvests ripe crops. Each operation makes a little sludge."),
                   ("Semeur + récolteur + extracteur de latex sur la même ferme à arbres : le trio de base du mod.",
                    "Sower + gatherer + latex extractor on the same tree farm: the mod's basic trio.")],
             tasks=[("item", "industrialforegoing:plant_gatherer")],
             deps=["semeur"]),
        dict(key="hydroponique", x=10.5, y=-2.5,
             title=("Lit hydroponique", "Hydroponic Bed"),
             desc=[("Posé sous une culture, avec énergie et eau (lave pour les plantes du Nether), il accélère sa "
                    "pousse.",
                    "Placed under a crop with power and water (lava for nether plants), it speeds up its "
                    "growth."),
                   ("Avec quelques gouttes d'éther, la culture pousse beaucoup plus vite et se replante toute "
                    "seule. Sa recette demande de l'engrais du composteur.",
                    "With a few drops of ether, the crop grows much faster and replants itself. Its recipe needs "
                    "fertilizer from the composter.")],
             tasks=[("item", "industrialforegoing:hydroponic_bed", 2)],
             deps=["recolteur", "cadre_simple", "engrais"]),

        # ------------------------------------------------------------------ animaux
        dict(key="eleveur", x=4.5, y=-5,
             title=("Éleveur d'animaux", "Animal Rancher"),
             desc=[("Il tond les moutons et trait les vaches de sa zone, sans les blesser.",
                    "It shears sheep and milks cows in its area, without hurting them."),
                   ("Pose un nourrisseur d'animaux à côté pour que l'enclos se repeuple tout seul.",
                    "Add an animal feeder next to it so the pen restocks itself.")],
             tasks=[("item", "industrialforegoing:animal_rancher")],
             deps=["plastique"]),
        dict(key="egout", x=6.5, y=-5,
             title=("Égout", "Sewer"),
             desc=[("Placé sous un enclos, il récupère les eaux usées des animaux et transforme l'expérience au "
                    "sol en essence.",
                    "Placed under a pen, it collects the animals' sewage and turns experience orbs on the ground "
                    "into essence."),
                   ("Mieux vaut ne pas trop se demander ce qu'il y a dans le réservoir.",
                    "Better not think too hard about what's in the tank.")],
             tasks=[("item", "industrialforegoing:sewer")],
             deps=["eleveur"]),
        dict(key="engrais", x=8.5, y=-5,
             title=("Engrais", "Fertilizer"),
             desc=[("Le composteur à eaux usées en fait de l'engrais, qui s'utilise comme de la poudre d'os.",
                    "The sewage composter turns it into fertilizer, which works like bone meal."),
                   ("Il en faut aussi pour fabriquer les lits hydroponiques.",
                    "You also need some to craft hydroponic beds.")],
             tasks=[("item", "industrialforegoing:sewage_composter"), ("item", "industrialforegoing:fertilizer", 8)],
             deps=["egout"]),

        # ------------------------------------------------------------------ outils infinis
        dict(key="addons", x=13, y=-3,
             title=("Améliorations de machine", "Machine Addons"),
             desc=[("Les améliorations de portée, de vitesse, d'efficacité et de traitement se font dans la "
                    "chambre de dissolution. Chaque palier de portée agrandit la zone d'un bloc.",
                    "Range, speed, efficiency and processing addons are made in the dissolution chamber. Each "
                    "range tier grows the area by one block."),
                   ("La portée de palier 11 (émeraudes) entre aussi dans la foreuse infinie.",
                    "Tier 11 range (emeralds) also goes into the infinity drill.")],
             tasks=[("item", "industrialforegoing:range_addon_tier_1"), ("item", "industrialforegoing:speed_addon_tier_1")],
             deps=["dissolution"]),
        dict(key="chargeur", x=15.5, y=-3,
             title=("Chargeur infini", "Infinity Charger"),
             desc=[("Il recharge n'importe quel objet à énergie, et les outils infinis très vite.",
                    "It charges any powered item, and infinity tools very quickly."),
                   ("Les outils infinis montent de palier avec l'énergie stockée : plus ils sont chargés, plus "
                    "ils sont forts.",
                    "Infinity tools go up in tier with stored power: the more charged, the stronger.")],
             tasks=[("item", "industrialforegoing:infinity_charger")],
             deps=["cadre_avance", "addons"]),
        dict(key="foreuse", x=18, y=-3, shape="gear", size=1.5,
             title=("Foreuse infinie", "Infinity Drill"),
             desc=[("Blocs de diamant, pelle en diamant, portée de palier 11, engrenages d'or et 2 000 mB de slime "
                    "rose dans la chambre de dissolution.",
                    "Diamond blocks, a diamond shovel, tier 11 range, gold gears and 2,000 mB of pink slime in "
                    "the dissolution chamber."),
                   ("Accroupi + clic droit pour choisir la taille de la zone minée. Remplis-la de biocarburant : "
                    "elle le brûle avant de toucher à l'énergie.",
                    "Sneak + right-click to pick the mining area size. Fill it with biofuel: it burns that "
                    "before touching its power.")],
             tasks=[("item", "industrialforegoing:infinity_drill")],
             deps=["chargeur", "abattoir"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ Mob Grinding Utils
        dict(key="m_pics", x=-2.5, y=0,
             title=("Pointes", "Spikes"),
             desc=[("Mob Grinding Utils, c'est le kit de la ferme à créatures à l'ancienne. Les pointes blessent "
                    "ce qui marche dessus et laissent tomber l'expérience.",
                    "Mob Grinding Utils is the old-school mob farm kit. Spikes hurt anything walking on them and "
                    "drop experience."),
                   ("Elles ne comptent pas comme une mise à mort par un joueur : certains butins rares ne "
                    "tombent pas.",
                    "They don't count as player kills: some rare drops won't fall.")],
             tasks=[("item", "mob_grinding_utils:spikes", 4)],
             deps=["cadre"]),
        dict(key="m_ventilo", x=-4.5, y=1.5,
             title=("Ventilateur", "Mob Fan"),
             desc=[("Il pousse les créatures dans la direction où il regarde. Avec un signal de redstone, il "
                    "s'arrête.",
                    "It pushes mobs in the direction it faces. A redstone signal turns it off."),
                   ("Ses améliorations de largeur, de hauteur et de vitesse règlent sa zone ; l'interface "
                    "l'affiche en jeu.",
                    "Width, height and speed upgrades tune its area; the GUI can display it in-world.")],
             tasks=[("item", "mob_grinding_utils:fan")],
             deps=["m_pics"]),
        dict(key="m_scie", x=-6.5, y=1.5, shape="hexagon",
             title=("Broyeuse", "Mob Masher"),
             desc=[("La scie compte comme une mise à mort par un joueur : tout le butin tombe, y compris les "
                    "objets réservés aux joueurs.",
                    "The masher counts as a player kill: every drop falls, player-only loot included."),
                   ("Les ventilateurs amènent les créatures, la scie les hache, une trémie ramasse.",
                    "Fans bring the mobs, the masher chops them, a hopper collects.")],
             tasks=[("item", "mob_grinding_utils:saw")],
             deps=["m_ventilo"],
             rewards=[("xp", 100)]),
        dict(key="m_amelio", x=-8.5, y=1.5,
             title=("Améliorations de la scie", "Masher Upgrades"),
             desc=[("Tranchant, Butin, Aura de feu, Châtiment, Fléau des arthropodes et Décapitation : chaque "
                    "amélioration ajoute un niveau, jusqu'à un plafond.",
                    "Sharpness, Looting, Fire Aspect, Smite, Bane of Arthropods and Beheading: each upgrade "
                    "adds a level, up to a cap."),
                   ("Butin d'abord, Décapitation si tu veux des têtes de squelette wither pour ton Wither.",
                    "Looting first, Beheading if you want wither skeleton skulls for your Wither.")],
             tasks=[("item", "mob_grinding_utils:saw_upgrade_looting"),
                    ("item", "mob_grinding_utils:saw_upgrade_sharpness")],
             deps=["m_scie"]),
        dict(key="m_aspirateur", x=-4.5, y=-1.5,
             title=("Trémie d'absorption", "Absorption Hopper"),
             desc=[("Elle aspire les objets et les orbes d'expérience dans un cube de 7×7×7. L'expérience devient "
                    "liquide et part vers un réservoir.",
                    "It vacuums items and experience orbs in a 7×7×7 cube. Experience turns liquid and flows to "
                    "a tank."),
                   ("Chaque face se règle en sortie ; sa zone peut être décalée depuis l'interface.",
                    "Each side can be set as an output; its area can be offset from the GUI.")],
             tasks=[("item", "mob_grinding_utils:absorption_hopper")],
             deps=["m_pics"]),
        dict(key="m_reservoir", x=-6.5, y=-1.5,
             title=("Réservoir d'expérience", "XP Tank"),
             desc=[("Le réservoir stocke l'expérience liquide. Garde-la : elle sert au solidificateur et à la "
                    "nourriture génétique.",
                    "The tank stores liquid experience. Keep it: it feeds the solidifier and the genetic feed."),
                   ("Le grand réservoir (jumbo) en contient bien plus.",
                    "The jumbo tank holds a lot more.")],
             tasks=[("item", "mob_grinding_utils:tank")],
             deps=["m_aspirateur"]),
        dict(key="m_robinet", x=-6.5, y=-4, optional=True,
             title=("Robinet à expérience", "XP Tap"),
             desc=[("Fixé sur le côté d'un réservoir, il reverse l'expérience liquide en orbes. Ouvre-le et "
                    "tiens-toi devant pour remonter de niveau.",
                    "Attached to a tank's side, it turns liquid experience back into orbs. Open it and stand in "
                    "front to level up.")],
             tasks=[("item", "mob_grinding_utils:xp_tap")],
             deps=["m_reservoir"]),
        dict(key="m_solidif", x=-8.5, y=-1.5,
             title=("Solidificateur", "XP Solidifier"),
             desc=[("Avec un moule et de l'expérience liquide, il produit des &abonbons d'expérience&r, des "
                    "objets qui se mangent pour l'XP et qui alimentent le générateur de créatures.",
                    "With a mould and liquid experience, it makes &aXP jelly babies&r, items you can eat for XP "
                    "and that fuel the entity spawner."),
                   ("Le moule vierge se transforme en moule à bonbons à l'établi.",
                    "The blank mould becomes a jelly baby mould at the crafting table.")],
             tasks=[("item", "mob_grinding_utils:xpsolidifier"), ("item", "mob_grinding_utils:solid_xp_baby", 8)],
             deps=["m_reservoir"]),
        dict(key="m_spawner", x=-10.5, y=-1.5, shape="hexagon",
             title=("Générateur de créatures", "Entity Spawner"),
             desc=[("Un œuf d'apparition dans la case du haut, des bonbons d'expérience comme carburant : il fait "
                    "apparaître la créature dans une zone de 3×3.",
                    "A spawn egg in the top slot, XP jelly babies as fuel: it spawns that mob in a 3×3 area."),
                   ("Ses améliorations de largeur et de hauteur agrandissent la zone. Sa recette demande des "
                    "blocs d'expérience solide.",
                    "Width and height upgrades enlarge the area. Its recipe needs solid XP blocks.")],
             tasks=[("item", "mob_grinding_utils:entity_spawner")],
             deps=["m_solidif"],
             rewards=[("xp", 150)]),
        dict(key="m_ecouvillon", x=-8.5, y=-4,
             title=("Écouvillon", "Mob Swab"),
             desc=[("Utilise-le sur une créature pour lui prélever son « ADN ». L'écouvillon usagé garde la "
                    "trace de l'espèce.",
                    "Use it on a mob to take its \"DNA\". The used swab remembers the species.")],
             tasks=[("item", "mob_grinding_utils:mob_swab_used")],
             deps=["m_reservoir"]),
        dict(key="m_nourriture", x=-10.5, y=-4,
             title=("Nourriture génétique", "GM Chicken Feed"),
             desc=[("Graines, écouvillon usagé et un seau d'expérience liquide. Une poule qui la mange pond un "
                    "œuf d'apparition de la créature prélevée… et n'y survit pas.",
                    "Seeds, a used swab and a bucket of liquid experience. A chicken that eats it lays a spawn "
                    "egg of the swabbed mob… and doesn't survive it."),
                   ("C'est la façon d'obtenir des œufs pour le générateur de créatures. Prends une poule "
                    "ordinaire, pas une de tes poules à ressources !",
                    "That's how you get eggs for the entity spawner. Use an ordinary chicken, not one of your "
                    "resource chickens!")],
             tasks=[("item", "mob_grinding_utils:gm_chicken_feed")],
             deps=["m_ecouvillon"]),
        dict(key="m_terre", x=-10.5, y=-6.5, optional=True,
             title=("Terre redoutable", "Dreadful Dirt"),
             desc=[("La nourriture maudite fait pondre un œuf pourri ; utilisé sur de l'herbe ou de la terre, il "
                    "crée une zone de 5×5 de terre redoutable, où les monstres apparaissent bien plus.",
                    "Cursed feed makes a chicken lay a rotten egg; used on grass or dirt, it creates a 5×5 "
                    "patch of dreadful dirt where hostile mobs spawn far more."),
                   ("Elle prend feu au soleil : garde-la à l'abri. L'œuf doré fait l'inverse, pour les animaux.",
                    "It catches fire in sunlight: keep it covered. The golden egg does the opposite, for "
                    "animals.")],
             tasks=[("item", "mob_grinding_utils:rotten_egg")],
             deps=["m_nourriture"]),
    ],
)
