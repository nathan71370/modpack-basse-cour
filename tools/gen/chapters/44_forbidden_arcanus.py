"""Onglet Forbidden and Arcanus : cristaux arcaniques, déorum, forge d'Héphaïstos et ses rituels."""

FA = "forbidden_arcanus:"

CHAPTER = dict(
    id="forbidden_arcanus",
    group="magie",
    title=("Forbidden and Arcanus", "Forbidden and Arcanus"),
    subtitle=("Pierre noire, sang et forge d'Héphaïstos", "Darkstone, blood and the Hephaestus Forge"),
    icon=FA + "hephaestus_forge_tier_1",
    quests=[
        # --- Premiers pas -------------------------------------------------------------
        dict(key="cristal", x=0, y=0, shape="hexagon", size=1.5,
             title=("Un éclat arcanique", "An Arcane Shard"),
             desc=[("Le &bcristal arcanique&r pousse comme un minerai dans la roche de l'Overworld, souvent en profondeur. "
                    "C'est la matière première de presque tout le mod.",
                    "&bArcane Crystal&r generates as an ore in Overworld stone, usually deep down. "
                    "It is the raw material for almost everything in this mod."),
                   ("Mine-le à la pioche en fer au minimum. Garde-en une bonne réserve : la poussière, le déorum et les "
                    "rituels en consomment beaucoup.",
                    "Mine it with at least an iron pickaxe. Keep a healthy stock: dust, deorum and rituals eat a lot of it.")],
             tasks=[("item", FA + "arcane_crystal", 4)],
             rewards=[("xp", 50), ("item", FA + "arcane_crystal", 2)]),
        dict(key="poussiere", x=2, y=0,
             title=("Poussière de cristal", "Crystal Dust"),
             desc=[("Fais cuire un cristal arcanique au four pour obtenir de la &bpoussière de cristal arcanique&r. "
                    "Neuf parcelles de poussière donnent aussi une poussière entière.",
                    "Smelt an arcane crystal in a furnace to get &bArcane Crystal Dust&r. "
                    "Nine dust specks also combine into one full dust."),
                   ("Cette poussière entre dans la Mundabitur, le déorum et l'engrais arcanique : prévois-en une dizaine.",
                    "This dust goes into Mundabitur, deorum and arcane bone meal: plan for about ten.")],
             tasks=[("item", FA + "arcane_crystal_dust", 4)],
             deps=["cristal"]),
        dict(key="pierre_noire", x=2, y=-2.5,
             title=("La pierre noire", "Darkstone"),
             desc=[("La &8pierre noire&r (darkstone) remplace la roche par poches dans les profondeurs. "
                    "Taille-la en pierre noire polie : c'est le matériau de construction de la forge et du Clibano.",
                    "&8Darkstone&r replaces stone in pockets deep underground. "
                    "Polish it: it is the building material for the forge and the Clibano."),
                   ("La forge seule en demande une soixantaine de blocs polis et dérivés : remplis un coffre.",
                    "The forge alone needs about sixty polished blocks and variants: fill a chest.")],
             tasks=[("item", FA + "darkstone", 64)],
             deps=["cristal"]),
        dict(key="rune", x=0, y=-2.5,
             title=("Runes", "Runes"),
             desc=[("La pierre runique se trouve elle aussi sous terre ; elle lâche des &druines&r. "
                    "Une rune et une fiole vide donnent un tube à essai, indispensable pour récolter le sang.",
                    "Runic stone is found underground too and drops &dRunes&r. "
                    "A rune and a glass bottle make a test tube, which you need to collect blood."),
                   ("Les runes servent aussi au cœur quantique et au quatrième palier de la forge : n'en gaspille pas.",
                    "Runes are also used for the quantum core and the forge's fourth tier: don't waste them.")],
             tasks=[("item", FA + "rune", 4)],
             deps=["cristal"]),
        dict(key="mundabitur", x=4, y=0, shape="diamond",
             title=("Poussière de Mundabitur", "Mundabitur Dust"),
             desc=[("Poussière de cristal, redstone, poudre de blaze, poudre d'os, membrane de phantom et poudre à canon : "
                    "on obtient 4 &dpoussières de Mundabitur&r.",
                    "Crystal dust, redstone, blaze powder, bone meal, phantom membrane and gunpowder give 4 "
                    "&dMundabitur Dust&r."),
                   ("C'est l'« allumette » du mod : utilisée sur une structure complète, elle la transforme (forge, "
                    "obélisque, Clibano). Sur un creeper, elle le rend chargé : à éviter près de ta base.",
                    "It is the mod's 'match': used on a complete structure it transforms it (forge, obelisk, Clibano). "
                    "Used on a creeper it charges it: don't try that near your base.")],
             tasks=[("item", FA + "mundabitur_dust", 4)],
             deps=["poussiere"]),
        dict(key="deorum", x=6, y=0, shape="diamond", size=1.25,
             title=("L'or déorum", "Deorum"),
             desc=[("Un lingot d'or, deux poussières de cristal, deux Mundabitur et quatre charbons de bois donnent un "
                    "&6lingot de déorum&r, l'or magique du mod.",
                    "A gold ingot, two crystal dusts, two Mundabitur and four charcoal make a &6Deorum Ingot&r, "
                    "the mod's magical gold."),
                   ("Il sert à la pierre noire arcanique, aux planches arcaniques, au troisième palier de la forge et à "
                    "l'écaille de dragon dorée.",
                    "It goes into arcane darkstone, arcane planks, the forge's third tier and the golden dragon scale.")],
             tasks=[("item", FA + "deorum_ingot", 3)],
             deps=["mundabitur"],
             rewards=[("xp", 100), ("item", FA + "deorum_nugget", 9)]),
        dict(key="gavel", x=0, y=3,
             title=("Le marteau de forgeron", "Blacksmith Gavel"),
             desc=[("Une tête de marteau (moulée dans de l'argile, cuite au four) plus des lingots et des bâtons : voici "
                    "un &emarteau de forgeron&r. Il existe en bois, pierre, fer, or, diamant puis netherite.",
                    "A gavel head (shaped from clay and fired) plus ingots and sticks makes a &eBlacksmith Gavel&r. "
                    "It comes in wood, stone, iron, gold, diamond and then netherite."),
                   ("Utilisé comme pioche, il a environ 30 % de chances de doubler les minerais. Il sert aussi d'outil "
                    "pour lancer les rituels de la forge.",
                    "Used as a pickaxe, it has about a 30% chance to double ore drops. It is also the tool that starts "
                    "the forge's rituals.")],
             tasks=[("item", FA + "iron_blacksmith_gavel")],
             deps=["cristal"]),
        dict(key="gavel_diamant", x=0, y=5, optional=True,
             title=("Un marteau qui dure", "A Gavel That Lasts"),
             desc=[("La version diamant tient bien plus longtemps, et passe ensuite en netherite à la table de forgeron. "
                    "Pratique si tu mines beaucoup de minerais au marteau.",
                    "The diamond version lasts much longer and can later be upgraded to netherite at a smithing table. "
                    "Handy if you mine a lot of ore with the gavel.")],
             tasks=[("item", FA + "diamond_blacksmith_gavel")],
             deps=["gavel"]),
        dict(key="aurum", x=2, y=2.5,
             title=("Arbres d'aurum", "Aurum Trees"),
             desc=[("Les forêts fleuries cachent des &6arbres d'aurum&r et des orchidées jaunes. Leurs feuilles pépitées "
                    "lâchent des pépites d'or quand on les casse.",
                    "Flower forests hide &6Aurum Trees&r and yellow orchids. Their nuggety leaves drop gold nuggets "
                    "when broken."),
                   ("Plante quelques pousses près de ta base : c'est une petite source d'or renouvelable pour le déorum.",
                    "Plant a few saplings at home: it's a small renewable gold source for deorum.")],
             tasks=[("item", FA + "aurum_sapling", 2)],
             deps=["cristal"]),
        dict(key="os_arcane", x=4, y=2.5,
             title=("Engrais arcanique", "Arcane Bone Meal"),
             desc=[("Quatre poudres d'os autour d'une poussière de cristal donnent 4 &aengrais arcaniques&r. "
                    "Sur une terre labourée, il la change en terre magique.",
                    "Four bone meal around a crystal dust give 4 &aArcane Bone Meal&r. "
                    "Used on farmland, it turns it into magical farmland."),
                   ("Les cultures plantées sur cette terre ont une chance de donner une double récolte.",
                    "Crops grown on magical farmland have a chance to drop a double harvest.")],
             tasks=[("item", FA + "arcane_bone_meal", 4)],
             deps=["poussiere"]),
        dict(key="edelwood", x=6, y=2.5,
             title=("Bois d'édel", "Edelwood"),
             desc=[("Les âmes perdues corrompues lâchent des &5âmes corrompues&r. Utilise-en une sur une pousse de chêne "
                    "pour la changer en édel naissant, qui grandit en tronc creux.",
                    "Corrupt lost souls drop &5Corrupt Souls&r. Use one on an oak sapling to turn it into a growing "
                    "edelwood, which becomes a hollow trunk."),
                   ("Les planches d'édel sont l'ingrédient principal du rituel du palier 2. Le tronc peut aussi suinter "
                    "de l'huile d'édel, à récolter avec une fiole.",
                    "Edelwood planks are the main ingredient of the tier 2 ritual. The trunk can also ooze edelwood oil, "
                    "collected with a glass bottle.")],
             tasks=[("item", FA + "edelwood_log", 4)],
             deps=["cristal"]),
        dict(key="seau_edelwood", x=6, y=4.5,
             title=("Le seau d'édel", "Edelwood Bucket"),
             desc=[("Un seau en planches d'édel. Il contient plusieurs seaux du même liquide (eau, lave, lait, neige "
                    "poudreuse) : un vrai gain de place.",
                    "A bucket made of edelwood planks. It holds several buckets' worth of the same fluid (water, lava, "
                    "milk, powder snow): a real space saver."),
                   ("Attention, le bois brûle : vérifie dans l'info-bulle combien de lave il tolère avant de l'emporter "
                    "dans le Nether.",
                    "Careful, wood burns: check its tooltip to see how much lava it tolerates before taking it to the "
                    "Nether.")],
             tasks=[("item", FA + "edelwood_bucket")],
             deps=["edelwood"]),
        # --- La forge ------------------------------------------------------------------
        dict(key="darkstone_arcane", x=8, y=0,
             title=("Pierre noire arcanique", "Arcane Darkstone"),
             desc=[("Huit pierres noires polies autour d'un lingot de déorum donnent 8 &dpierres noires arcaniques "
                    "polies&r. Taillées en dalles, elles font les blocs ciselés et les socles.",
                    "Eight polished darkstone around a deorum ingot give 8 &dArcane Polished Darkstone&r. "
                    "As slabs they make the chiseled blocks and the pedestals."),
                   ("Garde aussi les piliers : ils servent aux socles de pierre noire.",
                    "Keep some pillars too: they go into darkstone pedestals.")],
             tasks=[("item", FA + "arcane_polished_darkstone", 16)],
             deps=["deorum", "pierre_noire"]),
        dict(key="materiaux_forge", x=10, y=0,
             title=("Les fondations", "The Foundations"),
             desc=[("La base de la forge demande 9 pierres noires polies ciselées dorées (ciselée + pépite de déorum), "
                    "4 pierres noires arcaniques ciselées et 45 pierres noires polies.",
                    "The forge base needs 9 gilded chiseled polished darkstone (chiseled + a deorum nugget), "
                    "4 chiseled arcane polished darkstone and 45 polished darkstone."),
                   ("Le schéma exact s'affiche dans le Ponder du mod : regarde-le avant de poser le premier bloc.",
                    "The exact layout is shown in the mod's Ponder scene: look at it before placing the first block.")],
             tasks=[("item", FA + "gilded_chiseled_polished_darkstone", 9),
                    ("item", FA + "chiseled_arcane_polished_darkstone", 4),
                    ("item", FA + "polished_darkstone", 45)],
             deps=["darkstone_arcane"]),
        dict(key="forge", x=12, y=0, shape="gear", size=2,
             title=("La forge d'Héphaïstos", "The Hephaestus Forge"),
             desc=[("Pose une table de forgeron au centre des fondations, dégage l'espace autour, puis utilise une "
                    "poussière de Mundabitur dessus : un éclair cramoisi la change en &6forge d'Héphaïstos&r.",
                    "Place a smithing table in the middle of the foundations, clear the space around it, then use "
                    "Mundabitur Dust on it: a crimson lightning bolt turns it into the &6Hephaestus Forge&r."),
                   ("La forge consomme quatre essences (auréal, sang, âmes, expérience) pour ses rituels. "
                    "Son interface montre les jauges, les emplacements d'amplificateurs et son palier.",
                    "The forge burns four essences (aureal, blood, souls, experience) for its rituals. "
                    "Its screen shows the gauges, the enhancer slots and its tier.")],
             tasks=[("item", FA + "hephaestus_forge_tier_1")],
             deps=["materiaux_forge"],
             rewards=[("xp", 200)]),
        dict(key="socles", x=12, y=-2.5,
             title=("Socles de pierre noire", "Darkstone Pedestals"),
             desc=[("Les &dsocles&r se posent autour de la forge et portent les ingrédients secondaires d'un rituel ; "
                    "l'ingrédient principal va dans la forge elle-même.",
                    "&dPedestals&r go around the forge and hold a ritual's secondary ingredients; the main ingredient "
                    "goes inside the forge itself."),
                   ("Fais-en au moins quatre ; les rituels avancés en remplissent davantage.",
                    "Make at least four; advanced rituals fill more of them.")],
             tasks=[("item", FA + "darkstone_pedestal", 4)],
             deps=["forge"]),
        dict(key="obelisque", x=12, y=2.5,
             title=("Obélisque de cristal", "Crystal Obelisk"),
             desc=[("Empile deux blocs de cristal arcanique sur une pierre noire arcanique polie et frotte-les à la "
                    "Mundabitur : tu obtiens un &bobélisque de cristal arcanique&r.",
                    "Stack two arcane crystal blocks on an arcane polished darkstone and rub them with Mundabitur: "
                    "you get an &bArcane Crystal Obelisk&r."),
                   ("Placé sur les emplacements des socles autour de la forge, il produit de l'&bauréal&r tout seul. "
                    "Deux ou trois suffisent pour les premiers paliers.",
                    "Placed on the pedestal spots around the forge, it produces &bAureal&r by itself. "
                    "Two or three are enough for the first tiers.")],
             tasks=[("item", FA + "arcane_crystal_obelisk")],
             deps=["forge"]),
        dict(key="tube_sang", x=14, y=-2.5,
             title=("Prise de sang", "Blood Sample"),
             desc=[("Tiens un tube à essai dans la main secondaire et frappe des créatures : il se remplit de &csang&r. "
                    "C'est la source principale d'essence de sang pour la forge.",
                    "Hold a test tube in your off-hand and hit creatures: it fills with &cBlood&r. "
                    "This is the main source of blood essence for the forge."),
                   ("Les rituels demandent des milliers d'unités : prépare plusieurs tubes et fais un tour de ta "
                    "ferme à monstres avant chaque palier.",
                    "Rituals ask for thousands of units: prepare several tubes and visit your mob farm before each tier.")],
             tasks=[("item", FA + "blood_test_tube", 2)],
             deps=["forge", "rune"]),
        dict(key="ames", x=14, y=2.5,
             title=("Récolte d'âmes", "Soul Harvest"),
             desc=[("L'&5extracteur d'âmes&r s'utilise sur du sable des âmes (maintiens le clic droit) : il en tire une "
                    "âme et laisse du sable sans âme. Les âmes perdues, qui rôdent la nuit, en lâchent aussi.",
                    "The &5Soul Extractor&r is used on soul sand (hold right-click): it pulls out a soul and leaves "
                    "soulless sand. Lost souls, which roam at night, drop them too."),
                   ("Le palier 3 demande 50 âmes et le palier 5 en demande 500 : commence ta collection tôt.",
                    "Tier 3 asks for 50 souls and tier 5 for 500: start collecting early.")],
             tasks=[("item", FA + "soul_extractor"), ("item", FA + "soul", 5)],
             deps=["forge"]),
        dict(key="debris_spawner", x=14, y=0,
             title=("Débris de générateur", "Spawner Scrap"),
             desc=[("Casse un générateur de monstres sans Toucher de soie : il lâche un &7débris de générateur&r.",
                    "Break a monster spawner without Silk Touch: it drops a piece of &7Spawner Scrap&r."),
                   ("Il en faut un pour le palier 2 et un pour chaque capteur quantique. Les donjons et les mineshafts "
                    "en sont pleins.",
                    "You need one for tier 2 and one per quantum catcher. Dungeons and mineshafts are full of them.")],
             tasks=[("item", FA + "spawner_scrap", 2)],
             deps=["forge"]),
        dict(key="palier2", x=16, y=0, shape="hexagon", size=1.5,
             title=("Palier 2", "Tier 2"),
             desc=[("Premier rituel d'amélioration : des planches d'édel dans la forge, un cristal arcanique et un débris "
                    "de générateur sur les socles. Il coûte 500 auréal, 6 000 sang et 10 âmes.",
                    "First upgrade ritual: edelwood planks in the forge, an arcane crystal and a spawner scrap on the "
                    "pedestals. It costs 500 aureal, 6,000 blood and 10 souls."),
                   ("Quand tout est prêt, lance le rituel en frappant la forge avec ton marteau. Le palier 2 débloque "
                    "de nouveaux emplacements d'amplificateurs et l'armure draco arcanus.",
                    "When everything is ready, start the ritual by striking the forge with your gavel. Tier 2 unlocks "
                    "more enhancer slots and Draco Arcanus armor.")],
             tasks=[("item", FA + "hephaestus_forge_tier_2")],
             deps=["socles", "obelisque", "tube_sang", "ames", "debris_spawner", "edelwood"],
             rewards=[("xp", 300)]),
        dict(key="palier3", x=18, y=0, shape="hexagon", size=1.5,
             title=("Palier 3", "Tier 3"),
             desc=[("Pierre noire polie ciselée dans la forge, cristal arcanique et lingot de déorum sur les socles, "
                    "1 000 auréal, 9 000 sang et 50 âmes.",
                    "Chiseled polished darkstone in the forge, arcane crystal and deorum ingot on the pedestals, "
                    "1,000 aureal, 9,000 blood and 50 souls."),
                   ("Ajoute un obélisque de plus si l'auréal remonte trop lentement. Ce palier ouvre l'étoile éternelle.",
                    "Add one more obelisk if aureal refills too slowly. This tier unlocks the Eternal Stella.")],
             tasks=[("item", FA + "hephaestus_forge_tier_3")],
             deps=["palier2"],
             rewards=[("xp", 400)]),
        dict(key="stellarite", x=18, y=-2.5,
             title=("Stellarite", "Stellarite"),
             desc=[("Le minerai &dStella Arcanum&r est rare et profond. Sans Toucher de soie, il donne un "
                    "&dmorceau de stellarite&r.",
                    "&dStella Arcanum&r ore is rare and deep. Without Silk Touch it drops a &dStellarite Piece&r."),
                   ("Il en faut pour le palier 4, l'étoile éternelle et un bloc complet (9 morceaux) pour le palier 5. "
                    "Un marteau de forgeron peut doubler la récolte.",
                    "You need it for tier 4, the Eternal Stella and a full block (9 pieces) for tier 5. "
                    "A blacksmith gavel can double the drop.")],
             tasks=[("item", FA + "stellarite_piece", 3)],
             deps=["palier3"]),
        dict(key="palier4", x=20, y=0, shape="hexagon", size=1.5,
             title=("Palier 4", "Tier 4"),
             desc=[("Pierre noire polie ciselée au centre, morceau de stellarite et rune autour, 2 000 auréal, "
                    "12 000 sang et 100 âmes.",
                    "Chiseled polished darkstone in the middle, stellarite piece and rune around, 2,000 aureal, "
                    "12,000 blood and 100 souls."),
                   ("C'est le palier de l'armure de Tyr.",
                    "This is the tier for Tyr armor.")],
             tasks=[("item", FA + "hephaestus_forge_tier_4")],
             deps=["palier3", "stellarite"],
             rewards=[("xp", 500)]),
        dict(key="etoile_noire", x=20, y=-2.5,
             title=("Étoile du Nether sombre", "Dark Nether Star"),
             desc=[("Une étoile du Nether entourée de quatre lingots d'acier obsidienne devient une "
                    "&5étoile du Nether sombre&r.",
                    "A nether star surrounded by four obsidiansteel ingots becomes a &5Dark Nether Star&r."),
                   ("Elle est demandée par le dernier palier de la forge : prévois un combat contre le Wither.",
                    "The forge's last tier needs it: plan a fight with the Wither.")],
             tasks=[("item", FA + "dark_nether_star")],
             deps=["acier", "palier4"]),
        dict(key="palier5", x=22, y=0, shape="gear", size=2,
             title=("Palier 5 : la forge accomplie", "Tier 5: The Finished Forge"),
             desc=[("Le rituel final : un bloc de stellarite au centre, un catalyseur de sculk, une étoile du Nether "
                    "sombre et une écaille de dragon sur les socles. Il coûte 5 000 auréal, 20 000 sang et 500 âmes.",
                    "The final ritual: a stellarite block in the middle, a sculk catalyst, a dark nether star and a "
                    "dragon scale on the pedestals. It costs 5,000 aureal, 20,000 blood and 500 souls."),
                   ("Remplis toutes les jauges avant de lancer : un rituel qui manque d'essence reste bloqué.",
                    "Fill every gauge before starting: a ritual that runs out of essence stalls.")],
             tasks=[("item", FA + "hephaestus_forge_tier_5")],
             deps=["palier4", "etoile_noire", "ecaille"],
             rewards=[("xp", 1000)]),
        # --- Clibano et acier obsidienne ---------------------------------------------
        dict(key="clibano", x=6, y=-2.5, shape="square",
             title=("Le Clibano", "The Clibano"),
             desc=[("Un haut fourneau entouré de pierre noire donne le &6cœur de Clibano&r. Assemble la structure autour "
                    "(le Ponder et JEI la montrent) puis active-la à la Mundabitur.",
                    "A blast furnace surrounded by darkstone makes the &6Clibano Core&r. Build the structure around it "
                    "(Ponder and JEI show it) then activate it with Mundabitur."),
                   ("Ce four à deux entrées cuit plus vite qu'un four classique et peut rendre des résidus. "
                    "Il accepte aussi un amplificateur, qui débloque des alliages.",
                    "This two-input furnace cooks faster than a normal one and can give residues. "
                    "It also takes an enhancer, which unlocks alloys.")],
             tasks=[("item", FA + "clibano_core")],
             deps=["pierre_noire", "mundabitur"]),
        dict(key="relique", x=6, y=-4.5,
             title=("Relique d'artisan", "Artisan Relic"),
             desc=[("Fouille les coffres des forgerons de village (armurier, outilleur, fabricant d'armes) : ils peuvent "
                    "cacher une &erelique d'artisan&r.",
                    "Search village smith chests (armorer, toolsmith, weaponsmith): they can hide an "
                    "&eArtisan Relic&r."),
                   ("Dans le Clibano, elle permet les alliages ; dans la forge, elle réduit d'un quart l'expérience "
                    "demandée par les rituels.",
                    "In the Clibano it allows alloys; in the forge it cuts the experience cost of rituals by a quarter.")],
             tasks=[("item", FA + "artisan_relic")],
             deps=["clibano"]),
        dict(key="acier", x=8, y=-3.5, shape="diamond",
             title=("Acier obsidienne", "Obsidiansteel"),
             desc=[("Avec la relique d'artisan dans le Clibano, du fer brut et de l'obsidienne fusionnent en "
                    "&8lingot d'acier obsidienne&r.",
                    "With the Artisan Relic in the Clibano, raw iron and obsidian fuse into an "
                    "&8Obsidiansteel Ingot&r."),
                   ("Ce métal sert à l'armure draco arcanus, à l'étoile sombre, à la poussière de Corrupti et au crâne "
                    "d'obsidienne. Prévois une bonne pile.",
                    "This metal goes into Draco Arcanus armor, the dark star, Corrupti dust and the obsidian skull. "
                    "Make a good stack.")],
             tasks=[("item", FA + "obsidiansteel_ingot", 8)],
             deps=["relique"],
             rewards=[("xp", 150)]),
        dict(key="crane", x=8, y=-5.5,
             title=("Crâne d'obsidienne", "Obsidian Skull"),
             desc=[("Huit lingots d'acier obsidienne autour d'un crâne de squelette forment un &8crâne d'obsidienne&r.",
                    "Eight obsidiansteel ingots around a skeleton skull make an &8Obsidian Skull&r."),
                   ("Garde-le dans ton inventaire en explorant le Nether : il protège du feu et de la lave. "
                    "Lis son info-bulle pour sa durée.",
                    "Keep it in your inventory while exploring the Nether: it protects you from fire and lava. "
                    "Read its tooltip for the duration.")],
             tasks=[("item", FA + "obsidian_skull")],
             deps=["acier"]),
        # --- Dragon et armures -------------------------------------------------------
        dict(key="ecaille", x=16, y=3,
             title=("Écaille de dragon", "Dragon Scale"),
             desc=[("L'Ender Dragon lâche des &5écailles de dragon&r ; on en trouve aussi dans les coffres au trésor des "
                    "cités de l'End.",
                    "The Ender Dragon drops &5Dragon Scales&r; they also show up in End city treasure chests."),
                   ("Garde-les précieusement : armure draco, écailles dorées et aquatiques, et palier 5 en ont besoin.",
                    "Keep them safe: Draco armor, golden and aquatic scales, and tier 5 all need them.")],
             tasks=[("item", FA + "dragon_scale", 2)],
             deps=["forge"]),
        dict(key="draco", x=18, y=3, shape="pentagon",
             title=("Armure draco arcanus", "Draco Arcanus Armor"),
             desc=[("Au palier 2, un plastron en netherite dans la forge, avec une écaille de dragon et un lingot "
                    "d'acier obsidienne sur les socles, devient un &5plastron draco arcanus&r.",
                    "At tier 2, a netherite chestplate in the forge, with a dragon scale and an obsidiansteel ingot on "
                    "the pedestals, becomes a &5Draco Arcanus Chestplate&r."),
                   ("Même recette pour le casque, les jambières et les bottes : le rituel transforme directement la "
                    "pièce de netherite posée dans la forge.",
                    "Same recipe for helmet, leggings and boots: the ritual directly transforms the netherite piece "
                    "placed in the forge.")],
             tasks=[("item", FA + "draco_arcanus_chestplate")],
             deps=["palier2", "ecaille", "acier"],
             rewards=[("xp", 300)]),
        dict(key="tyr", x=20, y=4.5, shape="pentagon",
             title=("Armure de Tyr", "Tyr Armor"),
             desc=[("Au palier 4, une pièce draco arcanus avec une écaille aquatique (écaille + prismarine + poussière "
                    "de cristal) et une écaille dorée (écaille + déorum) devient une pièce de &6Tyr&r.",
                    "At tier 4, a Draco Arcanus piece with an aquatic scale (scale + prismarine + crystal dust) and a "
                    "golden scale (scale + deorum) becomes a &6Tyr&r piece."),
                   ("C'est l'armure de fin du mod, mais chaque pièce coûte près de 6 000 sang : prépare les tubes.",
                    "It's the mod's endgame armor, but each piece costs nearly 6,000 blood: prepare the tubes.")],
             tasks=[("item", FA + "tyr_chestplate")],
             deps=["draco", "palier4"],
             rewards=[("xp", 500)]),
        # --- Modificateurs -----------------------------------------------------------
        dict(key="gabarit", x=16, y=-3,
             title=("Gabarit de modificateur", "Modifier Template"),
             desc=[("Un gabarit d'amélioration en netherite entouré de pierre noire donne le &egabarit d'application de "
                    "modificateur&r.",
                    "A netherite upgrade template surrounded by darkstone gives the &eApply Modifier Smithing "
                    "Template&r."),
                   ("À la table de forgeron, il applique un objet de la forge (prisme, étoile, mélange…) sur une arme, "
                    "un outil ou une armure pour lui donner un modificateur.",
                    "At the smithing table, it applies a forge item (prism, stella, mixture…) to a weapon, tool or "
                    "armor piece to give it a modifier.")],
             tasks=[("item", FA + "apply_modifier_smithing_template")],
             deps=["palier2"]),
        dict(key="elementarium", x=14, y=-5, optional=True,
             title=("Elementarium", "Elementarium"),
             desc=[("Ce rare amplificateur se trouve dans les temples de la jungle, les pyramides du désert et les ruines "
                    "sous-marines.",
                    "This rare enhancer is found in jungle temples, desert pyramids and underwater ruins."),
                   ("Posé dans la forge, il autorise les rituels élémentaires, comme le prisme fondeur.",
                    "Placed in the forge, it allows elemental rituals such as the Smelter Prism.")],
             tasks=[("item", FA + "elementarium")],
             deps=["forge"]),
        dict(key="prisme", x=16, y=-5, optional=True,
             title=("Prisme fondeur", "Smelter Prism"),
             desc=[("Avec l'elementarium dans la forge : un bloc de cristal arcanique, du charbon et de la poudre de "
                    "blaze donnent le &6prisme fondeur&r.",
                    "With Elementarium in the forge: an arcane crystal block, coal and blaze powder give the "
                    "&6Smelter Prism&r."),
                   ("Appliqué avec le gabarit, il donne le modificateur « ardent » : l'outil fait fondre directement "
                    "ce qu'il mine.",
                    "Applied with the template, it gives the Fiery modifier: the tool smelts what it mines on the spot.")],
             tasks=[("item", FA + "smelter_prism")],
             deps=["elementarium", "gabarit"]),
        dict(key="etoile_eternelle", x=18, y=-4.5, shape="diamond",
             title=("Étoile éternelle", "Eternal Stella"),
             desc=[("Rituel du palier 3 : un diamant dans la forge, un orbe xpétrifié et un morceau de stellarite "
                    "autour. Il donne l'&6étoile éternelle&r.",
                    "Tier 3 ritual: a diamond in the forge, a Xpetrified Orb and a stellarite piece around it. "
                    "It gives the &6Eternal Stella&r."),
                   ("Appliquée avec le gabarit, elle rend un objet incassable : réserve-la à ton meilleur outil. "
                    "Cherche dans JEI comment obtenir l'orbe.",
                    "Applied with the template, it makes an item unbreakable: save it for your best tool. "
                    "Check JEI for how to get the orb.")],
             tasks=[("item", FA + "eternal_stella")],
             deps=["palier3", "stellarite", "gabarit"],
             optional=True,
             rewards=[("xp", 300)]),
        dict(key="quantique", x=14, y=4.5,
             title=("Capteur quantique", "Quantum Catcher"),
             desc=[("Rune, silex et Mundabitur font un cœur quantique. Dans la forge, avec un débris de générateur, il "
                    "devient un &bcapteur quantique&r.",
                    "Rune, flint and Mundabitur make a Quantum Core. In the forge, with a spawner scrap, it becomes a "
                    "&bQuantum Catcher&r."),
                   ("Il capture une créature et la relâche ailleurs : parfait pour déménager un villageois ou un animal "
                    "têtu.",
                    "It captures a creature and releases it elsewhere: perfect for moving a villager or a stubborn "
                    "animal.")],
             tasks=[("item", FA + "quantum_catcher")],
             deps=["debris_spawner", "ames"]),
    ],
)
