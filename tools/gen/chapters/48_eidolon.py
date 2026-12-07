"""Onglet Eidolon: Repraised (nécromancie, alchimie, prières)."""

CHAPTER = dict(
    id="eidolon",
    group="magie",
    title="Eidolon",
    subtitle=("Alchimie, prières et nécromancie", "Alchemy, prayers and necromancy"),
    icon="eidolon_repraised:codex",
    quests=[
        # ------------------------------------------------------------ départ
        dict(key="codex", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le Codex", "The Codex"),
             desc=[("Tout commence par ce livre : un livre normal et une chair putréfiée, sans établi spécial. "
                    "Il contient chaque recette, chaque rituel et chaque chant du mod, et se complète à mesure que tu apprends.",
                    "Everything starts with this book: a plain book and a piece of rotten flesh, no special table needed. "
                    "It holds every recipe, ritual and chant of the mod, and fills in as you learn."),
                   ("Garde-le toujours sur toi : la page des signes sert aussi à réciter les chants.",
                    "Always keep it on you: the signs page is also where you recite chants.")],
             tasks=[("item", "eidolon_repraised:codex")],
             rewards=[("xp", 50), ("item", "minecraft:rotten_flesh", 8)]),
        dict(key="plomb", x=2, y=-1.5,
             title=("Du plomb", "Some Lead"),
             desc=[("Le plomb se trouve à peu près à la même profondeur que le fer. Dans ce pack les métaux sont unifiés : "
                    "le minerai d'Eidolon, celui de Mekanism ou d'Immersive Engineering donnent tous le même lingot.",
                    "Lead shows up at about the same depth as iron. Metals are unified in this pack: "
                    "Eidolon's ore, Mekanism's or Immersive Engineering's all give the same ingot."),
                   ("Si la mine te lasse, une poule de plomb fera très bien l'affaire.",
                    "If mining bores you, a lead chicken will do the job nicely.")],
             tasks=[("item", "mekanism:ingot_lead", 8)],
             deps=["codex"]),
        dict(key="argent", x=2, y=1.5,
             title=("De l'argent", "Some Silver"),
             desc=[("L'argent est aussi rare que l'or. Il sert à l'encensoir, à l'encre magique et surtout aux armes d'argent, "
                    "redoutables contre les morts-vivants.",
                    "Silver is as rare as gold. It goes into the censer, magic ink and above all silver weapons, "
                    "which are brutal against the undead."),
                   ("Comme le plomb, il est unifié : n'importe quel lingot d'argent du pack convient. "
                    "Forge vite une épée d'argent (deux lingots et un bâton) pour tes chasses nocturnes.",
                    "Like lead, it is unified: any silver ingot in the pack works. "
                    "Forge a silver sword early (two ingots and a stick) for your night hunts.")],
             tasks=[("item", "immersiveengineering:ingot_silver", 4), ("item", "eidolon_repraised:silver_sword")],
             deps=["codex"]),
        dict(key="etain", x=4, y=-1.5, shape="diamond",
             title=("L'étain d'Eidolon", "Pewter"),
             desc=[("Un lingot de plomb et un lingot de fer donnent deux mélanges d'étain ; fais-les cuire pour obtenir des lingots. "
                    "Cet alliage est totalement inerte à la magie, c'est donc le métal de structure de tout le mod.",
                    "One lead ingot and one iron ingot give two pewter blends; smelt them into ingots. "
                    "The alloy is completely inert to magic, which makes it the structural metal of the whole mod."),
                   ("Prévois large : creuset, brasero, établi, armes et incrustations en réclament beaucoup.",
                    "Make plenty: the crucible, brazier, worktable, weapons and inlays all eat it up.")],
             tasks=[("item", "eidolon_repraised:pewter_ingot", 8)],
             deps=["plomb"],
             rewards=[("xp", 75), ("item", "eidolon_repraised:pewter_blend", 4)]),
        dict(key="incrustation", x=6, y=-1.5,
             title=("Incrustations d'étain", "Pewter Inlays"),
             desc=[("Quatre lingots en losange donnent deux incrustations. Ce sont les supports gravés qu'on retrouve dans "
                    "presque toutes les recettes magiques.",
                    "Four ingots in a diamond give two inlays. They are the engraved bases found in almost every magical recipe."),
                   ("Plus tard, un chant sombre transforme une incrustation d'étain en symbole impie : garde-en une ou deux.",
                    "Later, a dark chant turns a pewter inlay into an unholy symbol: keep one or two around.")],
             tasks=[("item", "eidolon_repraised:pewter_inlay", 4)],
             deps=["etain"]),
        dict(key="etabli", x=8, y=0, shape="gear", size=1.5,
             title=("L'établi d'ouvrage", "The Worktable"),
             desc=[("Un établi normal ne sait pas exprimer une recette magique. Celui-ci a la grille 3x3 habituelle plus quatre "
                    "emplacements de réactifs, un sur chaque côté.",
                    "A regular crafting table can't express a magical recipe. This one has the usual 3x3 grid plus four "
                    "reagent slots, one on each side."),
                   ("Moquette violette, planches et une incrustation d'étain. Le Codex indique pour chaque recette où va chaque réactif.",
                    "Purple carpet, planks and a pewter inlay. The Codex shows where each reagent goes for every recipe.")],
             tasks=[("item", "eidolon_repraised:worktable")],
             deps=["incrustation"],
             rewards=[("xp", 100)]),

        # ------------------------------------------------------------ alchimie
        dict(key="cendre", x=2, y=4,
             title=("Cendre enchantée", "Enchanted Ash"),
             desc=[("Un os cuit au four donne deux cendres enchantées. C'est un sel purifiant : posée en ligne au sol, "
                    "la cendre forme une barrière que les morts-vivants ne franchissent pas.",
                    "Smelting a bone gives two enchanted ash. It is a purifying salt: laid in a line on the ground, "
                    "it forms a barrier the undead won't cross."),
                   ("Elle entre aussi dans le soufre, la calx d'ender, le parchemin et la cotte de protection.",
                    "It also goes into sulfur, ender calx, parchment and warded mail.")],
             tasks=[("item", "eidolon_repraised:enchanted_ash", 16)],
             deps=["codex"]),
        dict(key="creuset", x=6, y=-4, shape="diamond", size=1.25,
             title=("Le creuset", "The Crucible"),
             desc=[("Sept lingots d'étain en forme de chaudron. Pose-le sur un feu (feu de camp, netherrack en feu…), remplis-le d'eau "
                    "et attends qu'elle bouille.",
                    "Seven pewter ingots shaped like a cauldron. Put it over a fire (campfire, burning netherrack…), fill it with water "
                    "and wait for it to boil."),
                   ("Une recette d'alchimie se fait par étapes : jette les objets de la première, attends que l'eau change de couleur, "
                    "puis passe à la suivante. Quand la recette demande de remuer, clic droit à main vide.",
                    "An alchemy recipe works in steps: drop in the first step's items, wait for the water to change colour, "
                    "then move on. When a step asks for stirring, right-click with an empty hand.")],
             tasks=[("item", "eidolon_repraised:crucible")],
             deps=["etain"],
             rewards=[("xp", 100)]),
        dict(key="cire", x=8, y=-5.5,
             title=("Cire de magicien", "Magician's Wax"),
             desc=[("Prépare d'abord deux ingrédients : le suif (chair putréfiée au haut fourneau) et la calx d'ender "
                    "(perle de l'Ender et cendre au creuset, en une seule étape).",
                    "First prepare two ingredients: tallow (rotten flesh in a blast furnace) and ender calx "
                    "(ender pearl and ash in the crucible, one single step)."),
                   ("Puis trois étapes au creuset : calx, redstone et colorant rouge, deux suifs en remuant deux fois. "
                    "La cire donne des bougies magiques, bien plus fortes sur un autel que les bougies de suif.",
                    "Then three crucible steps: calx, redstone and red dye, two tallow with two stirs. "
                    "Wax makes magic candles, much stronger on an altar than tallow candles.")],
             tasks=[("item", "eidolon_repraised:ender_calx", 2), ("item", "eidolon_repraised:magicians_wax", 4),
                    ("item", "eidolon_repraised:magic_candle", 4)],
             deps=["creuset", "cendre"]),
        dict(key="encre", x=10, y=-5.5,
             title=("Parchemin et encre magique", "Parchment and Magic Ink"),
             desc=[("Le parchemin : du cuir, deux coups de touillette à vide, puis papier et cendre. L'encre : colorant noir et poche "
                    "d'encre luisante, colorant bleu, pépites d'argent, et enfin une fiole vide.",
                    "Parchment: leather, two empty stirs, then paper and ash. Ink: black dye and a glow ink sac, "
                    "blue dye, silver nuggets, and finally an empty bottle."),
                   ("Les deux servent au scriptorium. L'encre entre aussi dans le rituel qui localise les catacombes.",
                    "Both feed the scriptorium. Ink is also used in the ritual that locates the catacombs.")],
             tasks=[("item", "eidolon_repraised:parchment", 4), ("item", "eidolon_repraised:magic_ink", 2)],
             deps=["creuset", "cendre", "argent"]),

        # ------------------------------------------------------------ âmes
        dict(key="eclat", x=6, y=2.5, shape="diamond", size=1.25,
             title=("Éclats d'âme", "Soul Shards"),
             desc=[("La monnaie de toute la magie d'Eidolon. Tous les rituels partent d'un brasero : l'objet déclencheur se pose dessus, "
                    "les autres composants dans des mains de pierre autour, puis on allume au briquet.",
                    "The currency of all Eidolon magic. Every ritual starts at a brazier: the trigger item goes on top, "
                    "the other components in stone hands around it, then you light it with flint and steel."),
                   ("Le rituel de cristallisation (os en poudre sur le brasero, deux redstone dans les mains) détruit les morts-vivants "
                    "proches et laisse des éclats. Lance-le la nuit près d'un enclos à zombies.",
                    "The crystallization ritual (bone meal on the brazier, two redstone in the hands) destroys nearby undead "
                    "and leaves shards. Run it at night next to a zombie pen."),
                   ("Clic droit à main vide sur un brasero allumé pour l'éteindre et dissiper le rituel.",
                    "Right-click a lit brazier with an empty hand to put it out and dispel the ritual.")],
             tasks=[("item", "eidolon_repraised:brazier"), ("item", "eidolon_repraised:stone_hand", 2),
                    ("item", "eidolon_repraised:soul_shard", 8)],
             deps=["etain"],
             rewards=[("xp", 100), ("item", "minecraft:bone_meal", 16)]),
        dict(key="or_arcane", x=8, y=2.5, shape="diamond",
             title=("Or arcanique", "Arcane Gold"),
             desc=[("Au creuset : deux redstone et un éclat d'âme, puis deux lingots d'or. Tu récupères deux lingots d'or arcanique, "
                    "plus solides et bien plus conducteurs de magie.",
                    "In the crucible: two redstone and a soul shard, then two gold ingots. You get two arcane gold ingots, "
                    "sturdier and far more magically conductive."),
                   ("Il remplace l'étain dès qu'un objet doit canaliser du pouvoir : encensoir, gobelet, baguettes, bijoux. "
                    "Quatre lingots en losange donnent deux incrustations d'or, demandées par l'effigie impie et la baguette de feu d'âme.",
                    "It replaces pewter whenever an item must channel power: censer, goblet, wands, trinkets. "
                    "Four ingots in a diamond give two gold inlays, needed for the unholy effigy and the soulfire wand.")],
             tasks=[("item", "eidolon_repraised:arcane_gold_ingot", 6), ("item", "eidolon_repraised:gold_inlay", 2)],
             deps=["eclat", "creuset"]),
        dict(key="brute", x=4, y=5.5,
             title=("Cœurs de zombie", "Zombie Hearts"),
             desc=[("Les brutes zombies sont des zombies plus grands, plus rapides et plus coriaces. Elles lâchent parfois un cœur de zombie, "
                    "base de l'essence de mort.",
                    "Zombie brutes are bigger, faster and tougher zombies. They sometimes drop a zombie heart, "
                    "the base of death essence."),
                   ("Une épée d'argent les découpe bien plus vite.",
                    "A silver sword cuts through them much faster.")],
             tasks=[("kill", "eidolon_repraised:zombie_brute", 3), ("item", "eidolon_repraised:zombie_heart")],
             deps=["codex"]),
        dict(key="essence_mort", x=6, y=5.5,
             title=("Essence de mort", "Death Essence"),
             desc=[("Cœur de zombie et chair putréfiée, puis deux os en poudre en remuant deux fois, puis du charbon de bois : "
                    "quatre essences de mort. C'est la poudre noire de la nécromancie.",
                    "Zombie heart and rotten flesh, then two bone meal with two stirs, then charcoal: "
                    "four death essence. It is the black powder of necromancy."),
                   ("Un cœur flétri (wither) en donne aussi par une autre recette, si tu en as.",
                    "A withered heart also yields some through another recipe, if you have one.")],
             tasks=[("item", "eidolon_repraised:death_essence", 4)],
             deps=["brute", "creuset"]),
        dict(key="gemme_ame", x=8, y=5.5,
             title=("Gemme d'âme mineure", "Lesser Soul Gem"),
             desc=[("Les éclats suffisent à la magie de base ; au-delà, il faut les fusionner. Redstone et lapis, puis quatre éclats "
                    "(deux coups de touillette), puis du quartz.",
                    "Shards are enough for basic magic; beyond that you must fuse them. Redstone and lapis, then four shards "
                    "(two stirs), then quartz."),
                   ("Elle alimente les baguettes, les ceintures et la recharge des baguettes au brasero.",
                    "It powers wands, belts and wand recharging at the brazier.")],
             tasks=[("item", "eidolon_repraised:lesser_soul_gem", 2)],
             deps=["eclat", "creuset"]),
        dict(key="gemme_ombre", x=10, y=5.5, shape="diamond", size=1.25,
             title=("Gemme d'ombre", "Shadow Gem"),
             desc=[("Quatre étapes : charbon ; larme de ghast et essence de mort ; deux éclats et une essence de mort ; un diamant. "
                    "Elle brille comme un diamant mais semble boire la lumière.",
                    "Four steps: coal; ghast tear and death essence; two shards and a death essence; a diamond. "
                    "It gleams like a diamond yet seems to drink the light."),
                   ("C'est le cœur des baguettes, du tissage maudit et de la faux de mort : fais-en plusieurs.",
                    "It is the heart of wands, wicked weave and the deathbringer scythe: make several.")],
             tasks=[("item", "eidolon_repraised:shadow_gem", 2)],
             deps=["essence_mort", "gemme_ame"],
             rewards=[("xp", 150)]),

        # ------------------------------------------------------------ théurgie
        dict(key="autel", x=-2, y=-3, shape="pentagon",
             title=("Autel et effigie", "Altar and Effigy"),
             desc=[("Pour prier, il faut un autel (des autels en bois côte à côte, la forme est libre) et une icône posée dessus : "
                    "l'effigie de paille, trois blés en croix.",
                    "To pray you need an altar (wooden altars side by side, any shape) and an icon on top: "
                    "the straw effigy, three wheat in a cross."),
                   ("Bougies, crânes et plantes en pot posés sur l'autel augmentent sa puissance et sa capacité. "
                    "Seul le meilleur objet de chaque famille compte.",
                    "Candles, skulls and potted plants on the altar raise its power and capacity. "
                    "Only the best item of each kind counts.")],
             tasks=[("item", "eidolon_repraised:wooden_altar", 3), ("item", "eidolon_repraised:straw_effigy")],
             deps=["codex"]),
        dict(key="signes", x=-4, y=-3, shape="hexagon",
             title=("Tes premiers signes", "Your First Signs"),
             desc=[("Les signes sont les syllabes des chants. Les tout premiers s'apprennent auprès d'un praticien de la magie : "
                    "essaie de confier ton Codex à une sorcière.",
                    "Signs are the syllables of chants. The very first ones are taught by a practitioner of magic: "
                    "try handing your Codex to a witch."),
                   ("Ensuite, ouvre la page des signes, compose la suite indiquée et récite-la devant l'autel : "
                    "trois signes maléfiques pour la prière sombre, trois sacrés pour la prière de lumière. Une prière par jour.",
                    "Then open the signs page, build the listed sequence and recite it before the altar: "
                    "three wicked signs for the dark prayer, three sacred ones for the light prayer. One prayer per day.")],
             tasks=[("check", ("J'ai récité ma première prière", "I recited my first prayer"))],
             deps=["autel"]),
        dict(key="gobelet", x=-6, y=-1.5,
             title=("Gobelet et sacrifices", "Goblet and Sacrifices"),
             desc=[("Tue une créature au-dessus d'un gobelet posé sur l'autel : il se remplit de sang, et le chant de sacrifice "
                    "attire bien plus de faveur qu'une simple prière.",
                    "Kill a creature above a goblet placed on the altar: it fills with blood, and the sacrifice chant "
                    "earns far more favour than a plain prayer."),
                   ("Le gobelet ajoute aussi deux points de capacité à l'autel. Un sacrifice par jour, comme les prières.",
                    "The goblet also adds two capacity to the altar. One sacrifice per day, like prayers.")],
             tasks=[("item", "eidolon_repraised:goblet")],
             deps=["signes", "or_arcane"]),
        dict(key="encensoir", x=-6, y=-4.5,
             title=("L'encensoir", "The Censer"),
             desc=[("Rempli d'encens et allumé sur l'autel, il offre une offrande au dieu de lumière sans verser de sang. "
                    "Il ajoute aussi deux points de capacité.",
                    "Filled with incense and lit on the altar, it makes an offering to the light deity without bloodshed. "
                    "It also adds two capacity."),
                   ("Les encens se font avec des plantes rares révélées par l'athamé : résine de merammer, fleur d'oanna… "
                    "Chacun a son effet de zone (soin, armure, vitesse, répulsion des morts…).",
                    "Incenses use rare plants revealed by the athame: merammer resin, oanna bloom… "
                    "Each has an area effect (healing, armour, speed, undead repelling…).")],
             tasks=[("item", "eidolon_repraised:censer")],
             deps=["signes", "or_arcane", "argent"]),
        dict(key="athame", x=-8, y=-4.5,
             title=("L'athamé et la cueillette", "The Athame and Foraging"),
             desc=[("Ce couteau rituel frappe fort les créatures de l'End. Maintiens clic droit avec sur une plante ordinaire : "
                    "il arrive qu'une plante rare se cache dedans (un nénuphar peut révéler une fleur d'oanna).",
                    "This ritual knife hits Ender creatures hard. Hold right-click with it on an ordinary plant: "
                    "sometimes a rare plant hides inside (a lily pad can reveal an oanna bloom)."),
                   ("Ces plantes se cultivent ensuite dans la jardinière d'Eidolon.",
                    "You can then grow those plants in Eidolon's planter.")],
             tasks=[("item", "eidolon_repraised:athame"), ("item", "eidolon_repraised:oanna_bloom")],
             deps=["etabli"]),
        dict(key="symbole", x=-8, y=-1.5,
             title=("Symbole impie ou sacré", "Unholy or Holy Symbol"),
             desc=[("Quand ton patron t'accorde le toucher sombre, récite-le en regardant une incrustation d'étain posée au sol : "
                    "elle devient un symbole impie. Le toucher sacré fait de même avec une incrustation d'or.",
                    "Once your patron grants you the dark touch, recite it while looking at a pewter inlay lying on the ground: "
                    "it becomes an unholy symbol. The holy touch does the same with a gold inlay."),
                   ("Le symbole de ton patron est demandé par la faux, la hache fendoir et l'effigie impie.",
                    "Your patron's symbol is required by the scythe, the cleaving axe and the unholy effigy.")],
             tasks=[("item", "eidolon_repraised:unholy_symbol")],
             deps=["gobelet", "incrustation"],
             rewards=[("xp", 100)]),
        dict(key="autel_pierre", x=-10, y=-3, shape="octagon", size=1.25,
             title=("Autel de pierre et effigie impie", "Stone Altar and Unholy Effigy"),
             desc=[("Les rites puissants exigent un autel de pierre (à l'établi d'ouvrage, avec un éclat d'âme) surmonté de "
                    "l'effigie impie, la statue que le seigneur sombre t'a laissé entrevoir.",
                    "Powerful rites need a stone altar (at the worktable, with a soul shard) topped with "
                    "the unholy effigy, the statue the dark lord let you glimpse."),
                   ("C'est là que se font le sacrifice de villageois, la zombification et, côté lumière, la guérison des villageois zombies.",
                    "That's where villager sacrifice, zombification and, on the light side, curing zombie villagers happen.")],
             tasks=[("item", "eidolon_repraised:stone_altar", 3), ("item", "eidolon_repraised:unholy_effigy")],
             deps=["symbole", "or_arcane"],
             rewards=[("xp", 150)]),
        dict(key="scriptorium", x=-10, y=0,
             title=("Scriptorium et rouleaux", "Scriptorium and Scrolls"),
             desc=[("Le scriptorium écrit une suite de signes déjà apprise sur un parchemin, avec de l'encre magique. "
                    "Le rouleau obtenu récite le chant d'un clic, sans ouvrir le Codex.",
                    "The scriptorium writes a learned sign sequence onto parchment with magic ink. "
                    "The resulting scroll casts the chant in one click, without opening the Codex."),
                   ("Le rouleau tombe en poussière après usage : garde-le pour les chants d'urgence (lumière, soin…).",
                    "The scroll crumbles after use: keep it for emergency chants (light, healing…).")],
             tasks=[("item", "eidolon_repraised:scriptorium"), ("item", "eidolon_repraised:chant_scroll")],
             deps=["signes", "encre"]),

        # ------------------------------------------------------------ nécromancie et armes
        dict(key="faux", x=10, y=0, shape="diamond",
             title=("La faux du faucheur", "The Reaper Scythe"),
             desc=[("Un mort-vivant abattu avec cette faux voit son corps détruit et son âme cristallisée : c'est la façon active "
                    "de récolter des éclats d'âme.",
                    "An undead felled by this scythe has its body destroyed and its soul crystallized: the hands-on way "
                    "to harvest soul shards."),
                   ("Il faut le symbole de ton patron et du tissu en lambeaux (lâché par les spectres) dans les réactifs.",
                    "It needs your patron's symbol and tattered cloth (dropped by wraiths) as reagents.")],
             tasks=[("item", "eidolon_repraised:reaper_scythe")],
             deps=["etabli", "symbole", "spectre"],
             rewards=[("xp", 150)]),
        dict(key="spectre", x=12, y=1.5,
             title=("Chasse aux spectres", "Wraith Hunt"),
             desc=[("Les spectres flottent au-dessus des liquides et leurs griffes infligent Glacé, qui bloque toute régénération. "
                    "Ils lâchent du tissu en lambeaux et, rarement, un cœur de spectre.",
                    "Wraiths hover over liquids and their claws inflict Chilled, which stops all healing. "
                    "They drop tattered cloth and, rarely, a wraith heart."),
                   ("Un rituel d'invocation au brasero (charbon de bois, éclat et tissu) en fait apparaître un à la demande.",
                    "A summoning ritual at the brazier (charcoal, a shard and cloth) brings one on demand.")],
             tasks=[("kill", "eidolon_repraised:wraith", 3), ("item", "eidolon_repraised:wraith_heart")],
             deps=["codex"]),
        dict(key="faux_mort", x=12, y=-1.5, shape="diamond",
             title=("La faux de mort", "The Deathbringer Scythe"),
             desc=[("La faux du faucheur entourée d'os, d'un crâne de squelette et d'un crâne de wither-squelette, avec gemmes d'ombre "
                    "et essences de mort en réactifs.",
                    "The reaper scythe surrounded by bones, a skeleton skull and a wither skeleton skull, with shadow gems "
                    "and death essence as reagents."),
                   ("Elle ne récolte plus d'éclats, mais inflige Non-mort : la cible brûle au soleil et ne peut plus manger. "
                    "Garde l'ancienne faux pour la récolte.",
                    "It no longer harvests shards, but inflicts Undeath: the target burns in sunlight and can no longer eat. "
                    "Keep the old scythe for harvesting.")],
             tasks=[("item", "eidolon_repraised:deathbringer_scythe")],
             deps=["faux", "gemme_ombre"],
             rewards=[("xp", 200)]),
        dict(key="baguette_feu", x=12, y=4,
             title=("Baguette de feu d'âme", "Soulfire Wand"),
             desc=[("Chaque coup de baguette lance un trait d'énergie qui frappe fort à peu près tout. Or arcanique, gemme d'ombre, "
                    "incrustation d'or ; gemme d'âme et poudre de blaze en réactifs.",
                    "Each swing fires a bolt of energy that hits almost anything hard. Arcane gold, shadow gem, "
                    "gold inlay; soul gem and blaze powder as reagents."),
                   ("Elle s'use : le rituel de recharge au brasero (gemme d'âme, poudre de blaze, redstone, baguette sur un foyer nécrotique) "
                    "lui rend sa durabilité. Le foyer nécrotique se fabrique avec de la pierre, un os et de l'étain.",
                    "It wears down: the recharge ritual at the brazier (soul gem, blaze powder, redstone, wand on a necrotic focus) "
                    "restores its durability. The necrotic focus is made of stone, a bone and pewter.")],
             tasks=[("item", "eidolon_repraised:soulfire_wand"), ("item", "eidolon_repraised:necrotic_focus")],
             deps=["gemme_ombre", "or_arcane"]),
        dict(key="baguette_glace", x=14, y=2.5,
             title=("Baguette d'os glacé", "Bonechill Wand"),
             desc=[("Elle glace l'âme de sa cible, qui ne peut plus se soigner, exactement comme les griffes d'un spectre. "
                    "Son cœur est un cœur de spectre.",
                    "It chills its target's soul so it can no longer heal, just like a wraith's claws. "
                    "Its core is a wraith heart."),
                   ("Idéale contre les monstres qui se régénèrent ou les potions de soin d'une sorcière.",
                    "Great against regenerating monsters or a witch's healing potions.")],
             tasks=[("item", "eidolon_repraised:bonechill_wand")],
             deps=["spectre", "gemme_ame"]),
        dict(key="necromancien", x=6, y=7.5, optional=True,
             title=("Le nécromancien", "The Necromancer"),
             desc=[("Ce lanceur de sorts invoque des morts-vivants et inflige Vulnérable. Il rejoint les dernières vagues des raids "
                    "de pillards : prépare-toi avant de boire une bouteille de mauvais présage.",
                    "This spellcaster summons undead minions and inflicts Vulnerable. He joins the last waves of pillager raids: "
                    "get ready before drinking an ominous bottle."),
                   ("Il lâche son bâton d'invocation, qui peut contenir des morts-vivants asservis par le chant d'envoûtement.",
                    "He drops his summoning staff, which can hold undead enthralled by the enthrall chant.")],
             tasks=[("kill", "eidolon_repraised:necromancer")],
             deps=["argent"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------ armures et bijoux
        dict(key="tissage", x=14, y=5.5,
             title=("Tissage maudit", "Wicked Weave"),
             desc=[("Huit laines blanches autour d'une gemme d'ombre, avec un symbole impie et du colorant bleu : huit coupons de tissage maudit. "
                    "C'est le tissu de toutes les tenues de sorcier.",
                    "Eight white wool around a shadow gem, with an unholy symbol and blue dye: eight wicked weave. "
                    "It is the cloth of every warlock garment."),
                   ("Une seule gemme d'ombre pour huit coupons : c'est la recette la plus rentable du mod, lance-la deux fois d'un coup.",
                    "One shadow gem for eight pieces: the most cost-effective recipe in the mod, run it twice in a row.")],
             tasks=[("item", "eidolon_repraised:wicked_weave", 8)],
             deps=["gemme_ombre", "symbole"]),
        dict(key="sorcier", x=16, y=5.5, shape="hexagon", size=1.25,
             title=("La tenue de sorcier", "Warlock Attire"),
             desc=[("Le chapeau ajoute 50 % aux dégâts magiques et de wither, le manteau divise par deux ceux que tu reçois, "
                    "les bottes ignorent la lenteur et la moitié des ralentissements du terrain.",
                    "The hat adds 50% to magic and wither damage, the cloak halves the ones you take, "
                    "the boots ignore slowness and half of terrain slowdowns."),
                   ("Chaque pièce demande deux éclats d'âme en réactifs. Elles se teignent comme du cuir.",
                    "Each piece needs two soul shards as reagents. They can be dyed like leather.")],
             tasks=[("item", "eidolon_repraised:warlock_hat"), ("item", "eidolon_repraised:warlock_cloak"),
                    ("item", "eidolon_repraised:warlock_boots")],
             deps=["tissage"],
             rewards=[("xp", 250)]),
        dict(key="bijoux", x=10, y=8,
             title=("Bijoux de base", "Basic Trinkets"),
             desc=[("L'amulette (ficelle et or arcanique), la ceinture (cuir) et la bague (or arcanique et éclat) n'offrent qu'un léger bonus. "
                    "Ce sont surtout les bases des vrais bijoux magiques.",
                    "The amulet (string and arcane gold), belt (leather) and ring (arcane gold and a shard) only give a small bonus. "
                    "They are mostly the bases for the real magic trinkets."),
                   ("Ils se portent dans les emplacements de Curios.",
                    "They go in Curios slots.")],
             tasks=[("item", "eidolon_repraised:basic_amulet"), ("item", "eidolon_repraised:basic_belt"),
                    ("item", "eidolon_repraised:basic_ring")],
             deps=["or_arcane"]),
        dict(key="ceinture_grav", x=10, y=10,
             title=("Ceinture de gravité", "Gravity Belt"),
             desc=[("La gravité s'affaiblit nettement : tu chutes lentement et les dégâts de chute sont divisés par quatre.",
                    "Gravity weakens a lot: you fall slowly and fall damage is quartered."),
                   ("Elle sert ensuite de base au manteau de corbeau, avec des plumes de corbeau (les corbeaux des forêts en lâchent en volant).",
                    "It then becomes the base of the raven cloak, with raven feathers (forest ravens drop them while flying).")],
             tasks=[("item", "eidolon_repraised:gravity_belt")],
             deps=["bijoux", "gemme_ame"]),
        dict(key="corbeau", x=12, y=10, shape="diamond",
             title=("Manteau de corbeau", "Raven Cloak"),
             desc=[("Il se transforme en ailes : appuie ou maintiens saut pour battre des ailes ou planer, accroupis-toi pour te poser doucement.",
                    "It turns into wings: tap or hold jump to flap or glide, sneak to land slowly."),
                   ("Il faut la ceinture de gravité, du tissage maudit, du tissu en lambeaux et des membranes de phantom.",
                    "It needs the gravity belt, wicked weave, tattered cloth and phantom membranes.")],
             tasks=[("item", "eidolon_repraised:raven_cloak")],
             deps=["ceinture_grav", "tissage"],
             rewards=[("xp", 200)]),
        dict(key="enchanteur", x=16, y=-1.5, shape="gear", size=1.25,
             title=("L'enchanteur d'âmes", "Soul Enchanter"),
             desc=[("Il enchante sans condition de niveau minimal et accepte les objets déjà enchantés. Mais il ne donne qu'un enchantement "
                    "de niveau 1, ou monte d'un niveau un enchantement existant.",
                    "It enchants with no level requirement and accepts already-enchanted items. But it only grants a level-1 enchantment, "
                    "or raises an existing one by one level."),
                   ("Monter haut demande beaucoup de passages, donc beaucoup d'éclats et de niveaux : réserve-le à tes pièces maîtresses.",
                    "Going high takes many passes, so many shards and levels: keep it for your key pieces.")],
             tasks=[("item", "eidolon_repraised:soul_enchanter")],
             deps=["faux", "or_arcane"],
             rewards=[("xp", 200)]),
        dict(key="catacombes", x=18, y=2.5, shape="octagon", size=1.25,
             title=("Les catacombes", "The Catacombs"),
             desc=[("Des nécromanciens ont pris des catacombes où reposaient de grands guerriers de lumière. Le rituel de localisation "
                    "(carte sur le brasero ; boussole, encre magique et plume de corbeau) en marque une sur la carte.",
                    "Necromancers seized catacombs where great warriors of light rested. The locating ritual "
                    "(a map on the brazier; compass, magic ink and raven feather) marks one on the map."),
                   ("Les squelettes géants qui y rôdent lâchent parfois des os imprégnés : il en faut pour l'armure du seigneur des os.",
                    "The giant skeletons roaming there sometimes drop imbued bones: you need them for the bonelord armour.")],
             tasks=[("kill", "eidolon_repraised:giant_skeleton"), ("item", "eidolon_repraised:imbued_bones", 4)],
             deps=["spectre", "encre"],
             rewards=[("xp", 250)]),
        dict(key="seigneur_os", x=20, y=2.5, shape="hexagon", size=1.5,
             title=("L'armure du seigneur des os", "Bonelord Armour"),
             desc=[("Réplique des armures d'argent des paladins des tombes : os imprégnés, lingots d'argent, tissu en lambeaux "
                    "et symbole saint. Elle régénère tes cœurs éthérés et immunise contre poison et wither.",
                    "A replica of the grave paladins' silver armour: imbued bones, silver ingots, tattered cloth "
                    "and a holy symbol. It regenerates your ethereal hearts and grants poison and wither immunity."),
                   ("Combine-la avec l'amulette d'os d'âme, qui donne des cœurs éthérés à chaque ennemi tué.",
                    "Pair it with the soulbone amulet, which grants ethereal hearts for every enemy killed.")],
             tasks=[("item", "eidolon_repraised:bonelord_helm"), ("item", "eidolon_repraised:bonelord_chestplate"),
                    ("item", "eidolon_repraised:bonelord_greaves")],
             deps=["catacombes", "enchanteur"],
             rewards=[("xp", 400)]),
        dict(key="os_ame", x=20, y=5,
             title=("Amulette d'os d'âme", "Soulbone Amulet"),
             desc=[("Chaque ennemi tué te donne un cœur éthéré (jusqu'à dix), consommé avant tes vrais cœurs.",
                    "Every enemy you kill gives you an ethereal heart (up to ten), used up before your real hearts."),
                   ("Amulette de base, os, cœur de spectre et gemme d'ombre ; calx et essence de mort en réactifs.",
                    "Basic amulet, bones, a wraith heart and a shadow gem; calx and death essence as reagents.")],
             tasks=[("item", "eidolon_repraised:soulbone_amulet")],
             deps=["bijoux", "baguette_glace"]),
        dict(key="saignee", x=-10, y=3, optional=True,
             title=("Rituels de sang", "Blood Rituals"),
             desc=[("Deux rituels de fabrication au brasero dévorent la vie des créatures proches : dix cœurs pour l'épée de saignée "
                    "(dégâts de wither qui te soignent), vingt pour l'amulette sanguine (stocke la vie en trop et te la rend).",
                    "Two crafting rituals at the brazier devour the life of nearby creatures: ten hearts for the sapping sword "
                    "(wither damage that heals you), twenty for the sanguine amulet (stores spare health and gives it back)."),
                   ("Une potion de dégâts va dans le foyer nécrotique. Enferme quelques vaches à côté du brasero.",
                    "A potion of harming goes on the necrotic focus. Pen a few cows next to the brazier.")],
             tasks=[("item", "eidolon_repraised:sapping_sword")],
             deps=["autel_pierre"],
             rewards=[("xp", 150)]),
    ],
)
