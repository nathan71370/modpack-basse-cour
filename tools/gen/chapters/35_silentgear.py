"""Onglet Silent Gear : outils et armures sur mesure."""

CHAPTER = dict(
    id="silentgear",
    group="tech",
    title=("Silent Gear", "Silent Gear"),
    subtitle=("Des outils et des armures sur mesure", "Made-to-measure tools and armor"),
    icon="silentgear:pickaxe",
    quests=[
        # ------------------------------------------------------------------ premiers pas
        dict(key="enclume", x=0, y=0, shape="hexagon", size=1.5,
             title=("L'âge de pierre", "The Stone Age"),
             desc=[("Silent Gear fabrique outils et armures à partir de pièces, et chaque pièce prend les "
                    "statistiques et les &etraits&r de son matériau. Un même pic peut être en fer, en cuivre ou "
                    "en un alliage maison, avec des effets très différents.",
                    "Silent Gear builds tools and armor from parts, and each part takes the stats and "
                    "&etraits&r of its material. The same pickaxe can be iron, copper or a homemade alloy, with "
                    "very different effects."),
                   ("On commence par une enclume de pierre : pavés et un bloc de terre.",
                    "Start with a stone anvil: cobblestone and a dirt block.")],
             tasks=[("item", "silentgear:stone_anvil")],
             rewards=[("xp", 50)]),
        dict(key="couteau", x=2.5, y=0,
             title=("Couteau grossier", "Crude Knife"),
             desc=[("Pavé, terre et bâton donnent des pièces d'outil grossières ; avec un pavé, elles font un "
                    "couteau grossier.",
                    "Cobblestone, dirt and a stick make crude tool parts; with cobblestone they make a crude "
                    "knife."),
                   ("Le couteau sert surtout à tailler : c'est lui qui transforme les bûches en planches à "
                    "gabarit.",
                    "The knife is mostly for carving: it's what turns logs into template boards.")],
             tasks=[("item", "silentgear:crude_knife")],
             deps=["enclume"]),
        dict(key="planches", x=5, y=0,
             title=("Planches à gabarit", "Template Boards"),
             desc=[("Une bûche taillée au couteau (sur l'enclume de pierre) donne six planches à gabarit. Le "
                    "couteau perd un peu de durabilité à chaque fois.",
                    "A log carved with the knife (on the stone anvil) gives six template boards. The knife "
                    "loses a bit of durability each time."),
                   ("Ces planches servent aux gabarits, au kit de modification et aux premiers kits de "
                    "réparation.",
                    "These boards go into templates, the mod kit and the first repair kits.")],
             tasks=[("item", "silentgear:template_board", 12)],
             deps=["couteau"],
             rewards=[("xp", 50), ("item", "minecraft:oak_log", 4)]),
        dict(key="carnet", x=2.5, y=-2.5, optional=True,
             title=("Lire les traits", "Reading Traits"),
             desc=[("Le livre des matériaux liste chaque matériau, ses statistiques et ses traits. L'infobulle "
                    "d'un matériau ou d'un outil en montre aussi le détail quand tu maintiens la touche indiquée.",
                    "The material book lists every material, its stats and its traits. A material's or tool's "
                    "tooltip shows the details too when you hold the key it mentions."),
                   ("Un trait comme Malléable ou Magnétique change vraiment le jeu : lis avant de forger.",
                    "A trait like Malleable or Magnetic really changes things: read before you forge.")],
             tasks=[("item", "silentgear:material_book")],
             deps=["couteau"]),

        # ------------------------------------------------------------------ gabarits et pièces
        dict(key="gabarit", x=7.5, y=-2,
             title=("Gabarit de pioche", "Pickaxe Template"),
             desc=[("Un gabarit indique la forme d'une pièce. Il ne sert qu'une fois : il est consommé avec les "
                    "matériaux.",
                    "A template defines a part's shape. It's single use: it gets consumed with the materials."),
                   ("Son infobulle dit combien de matériau il faut. Les gabarits existent pour chaque outil et "
                    "chaque pièce d'armure.",
                    "Its tooltip says how much material you need. There's a template for every tool and armor "
                    "piece.")],
             tasks=[("item", "silentgear:pickaxe_template")],
             deps=["planches"]),
        dict(key="tete", x=10, y=-2,
             title=("Tête de pioche", "Pickaxe Head"),
             desc=[("Gabarit + matériau principal (ici trois lingots ou gemmes) à l'établi : tu obtiens la tête. "
                    "C'est elle qui porte l'essentiel des statistiques.",
                    "Template + main material (three ingots or gems here) at the crafting table: you get the "
                    "head. It carries most of the stats."),
                   ("Le fer ou le cuivre font un très bon début. Compare les traits avant de te décider.",
                    "Iron or copper make a fine start. Compare traits before you decide.")],
             tasks=[("item", "silentgear:pickaxe_head")],
             deps=["gabarit"]),
        dict(key="manche", x=7.5, y=2,
             title=("Manches", "Rods"),
             desc=[("Le manche est la deuxième pièce obligatoire. Un bâton fonctionne, mais une tige de pierre ou "
                    "de fer apporte ses propres traits et un peu de durabilité.",
                    "The rod is the second required part. A stick works, but a stone or iron rod brings its own "
                    "traits and some durability."),
                   ("Deux lingots de fer en colonne donnent quatre tiges de fer.",
                    "Two iron ingots in a column make four iron rods.")],
             tasks=[("item", "silentgear:iron_rod", 4)],
             deps=["planches"]),
        dict(key="lin", x=5, y=4,
             title=("Lin", "Flax"),
             desc=[("Du lin sauvage pousse dans la nature : récolte-le pour ses graines, puis cultive-le. Ses "
                    "fibres donnent de la ficelle de lin.",
                    "Wild flax grows out in the world: harvest it for seeds, then farm it. Its fibers make flax "
                    "string."),
                   ("La ficelle de lin fait une bonne reliure et une bonne corde d'arc.",
                    "Flax string makes a good binding and a good bowstring.")],
             tasks=[("item", "silentgear:flax_string", 8)],
             deps=["planches"]),
        dict(key="reliure", x=10, y=2,
             title=("Reliure", "Binding"),
             desc=[("Facultative mais utile : la reliure s'ajoute à l'outil et apporte ses traits (cuir, "
                    "ficelle, lin…).",
                    "Optional but useful: the binding goes onto the tool and adds its traits (leather, string, "
                    "flax…)."),
                   ("Le gabarit de reliure se fait directement avec deux unités du matériau voulu.",
                    "The binding template is made directly with two units of the chosen material.")],
             tasks=[("item", "silentgear:binding")],
             deps=["manche", "lin"]),
        dict(key="pioche", x=12.5, y=0, shape="gear", size=1.5,
             title=("Ta propre pioche", "Your Own Pickaxe"),
             desc=[("Tête + manche (+ reliure si tu veux) à l'établi : voilà une pioche Silent Gear.",
                    "Head + rod (+ binding if you like) at the crafting table: there's your Silent Gear pickaxe."),
                   ("Quand elle arrive à zéro, elle ne disparaît pas : elle se casse et attend d'être réparée. "
                    "Plus d'outil préféré perdu bêtement.",
                    "When it hits zero, it doesn't vanish: it breaks and waits for repair. No more favorite tool "
                    "lost for nothing.")],
             tasks=[("item", "silentgear:pickaxe")],
             deps=["tete", "manche"],
             rewards=[("xp", 150)]),
        dict(key="plans", x=10, y=-4.5,
             title=("Plans réutilisables", "Reusable Blueprints"),
             desc=[("Le papier à plan (papier et teinture bleue) donne des plans, la version durable des "
                    "gabarits : un plan ne s'use jamais.",
                    "Blueprint paper (paper and blue dye) makes blueprints, the lasting version of templates: a "
                    "blueprint never wears out."),
                   ("Fais un plan pour chaque outil que tu refais souvent. Le classeur à plans les range tous.",
                    "Make a blueprint for every tool you craft often. The blueprint book holds them all.")],
             tasks=[("item", "silentgear:pickaxe_blueprint")],
             deps=["tete"]),

        # ------------------------------------------------------------------ outils et armure
        dict(key="epee", x=15, y=-2,
             title=("Lames", "Blades"),
             desc=[("Épée, katana, machette, dague : même principe, autre gabarit. Le katana frappe vite, la "
                    "machette coupe aussi la végétation.",
                    "Sword, katana, machete, dagger: same idea, different template. The katana strikes fast, the "
                    "machete also clears plants."),
                   ("Un matériau avec un trait offensif (Ardent, Dentelé…) fait toute la différence.",
                    "A material with an offensive trait (Fiery, Jagged…) makes all the difference.")],
             tasks=[("item", "silentgear:sword")],
             deps=["pioche"]),
        dict(key="chantier", x=15, y=0,
             title=("Outils de chantier", "Big Job Tools"),
             desc=[("Le marteau mine en 3×3, l'excavatrice creuse la terre en 3×3. Ils s'usent plus vite et "
                    "demandent beaucoup de matériau.",
                    "The hammer mines 3×3, the excavator digs dirt 3×3. They wear faster and take a lot of "
                    "material."),
                   ("L'amélioration de plaque large agrandit encore leur zone.",
                    "The wide plate upgrade enlarges their area further.")],
             tasks=[("item", "silentgear:hammer"), ("item", "silentgear:excavator")],
             deps=["pioche"]),
        dict(key="reparation", x=15, y=-4.5,
             title=("Kit de réparation", "Repair Kit"),
             desc=[("Remplis un kit en le fabriquant avec des matériaux, puis fabrique-le avec un outil abîmé ou "
                    "cassé pour le réparer.",
                    "Fill a kit by crafting it with materials, then craft it with a damaged or broken tool to "
                    "repair it."),
                   ("Les kits supérieurs (robuste, cramoisi, azur) contiennent plus et réparent mieux.",
                    "Higher kits (sturdy, crimson, azure) hold more and repair better.")],
             tasks=[("item", "silentgear:crude_repair_kit")],
             deps=["pioche"]),
        dict(key="armure", x=12.5, y=2.5,
             title=("Armure sur mesure", "Custom Armor"),
             desc=[("Les plaques d'armure se font avec un gabarit et le matériau principal ; on peut y ajouter une "
                    "doublure (tissu, laine…) pour des traits en plus.",
                    "Armor plates are made with a template and the main material; you can add a lining (cloth, "
                    "wool…) for extra traits."),
                   ("Commence par le plastron : c'est la pièce qui protège le plus.",
                    "Start with the chestplate: it's the piece that protects the most.")],
             tasks=[("item", "silentgear:chestplate")],
             deps=["reliure", "gabarit"]),

        # ------------------------------------------------------------------ métaux et alliages
        dict(key="fer_cramoisi", x=12.5, y=5,
             title=("Fer cramoisi", "Crimson Iron"),
             desc=[("Le minerai de fer cramoisi se trouve dans le Nether, dans la netherrack et la pierre noire. "
                    "Fonds-le en lingots.",
                    "Crimson iron ore is found in the Nether, in netherrack and blackstone. Smelt it into "
                    "ingots."),
                   ("Un bon matériau d'outil, et la base de l'acier cramoisi.",
                    "A good tool material, and the base of crimson steel.")],
             tasks=[("item", "silentgear:crimson_iron_ingot", 16)],
             deps=["pioche"]),
        dict(key="acier_cramoisi", x=15, y=5,
             title=("Acier cramoisi", "Crimson Steel"),
             desc=[("Fer cramoisi, baguettes de blaze et crème de magma, à l'établi. Ce premier alliage débloque "
                    "la forge d'alliage.",
                    "Crimson iron, blaze rods and magma cream, at the crafting table. This first alloy unlocks "
                    "the alloy forge."),
                   ("Une poule à blaze rend les baguettes beaucoup moins pénibles.",
                    "A blaze chicken makes the rods far less of a chore.")],
             tasks=[("item", "silentgear:crimson_steel_ingot", 4)],
             deps=["fer_cramoisi"]),
        dict(key="forge", x=17.5, y=5, shape="hexagon", size=1.5,
             title=("Forge d'alliage", "Alloy Forge"),
             desc=[("Elle fabrique les alliages en meilleur rendement qu'à l'établi : un bloc de fer cramoisi, "
                    "deux baguettes de blaze et une crème de magma y donnent trois lingots d'acier cramoisi.",
                    "It makes alloys at a better rate than the crafting table: one crimson iron block, two blaze "
                    "rods and a magma cream give three crimson steel ingots there."),
                   ("Elle fait aussi l'or de blaze, l'électrum azur, l'acier tyrien et l'acier à haute teneur en "
                    "carbone.",
                    "It also makes blaze gold, azure electrum, tyrian steel and high carbon steel.")],
             tasks=[("item", "silentgear:alloy_forge")],
             deps=["acier_cramoisi"],
             rewards=[("xp", 150)]),
        dict(key="or_blaze", x=17.5, y=2.5,
             title=("Or de blaze", "Blaze Gold"),
             desc=[("De l'or et de la poudre de blaze. Un matériau rapide, et surtout l'ingrédient de "
                    "l'évaluateur de matériaux et du chargeur stellaire.",
                    "Gold and blaze powder. A fast material, and above all an ingredient of the material grader "
                    "and the starlight charger.")],
             tasks=[("item", "silentgear:blaze_gold_ingot", 8)],
             deps=["forge"]),
        dict(key="recuperateur", x=10, y=5, optional=True,
             title=("Récupérateur", "Salvager"),
             desc=[("Il démonte les vieux outils et armures (vanilla ou Silent Gear) pour récupérer une partie de "
                    "leurs matériaux.",
                    "It takes old tools and armor apart (vanilla or Silent Gear) to recover part of their "
                    "materials."),
                   ("Parfait pour recycler les pièces en diamant ramassées sur les zombies.",
                    "Perfect for recycling diamond gear picked up from zombies.")],
             tasks=[("item", "silentgear:salvager")],
             deps=["fer_cramoisi"]),
        dict(key="argent_azur", x=17.5, y=7.5,
             title=("Argent azur", "Azure Silver"),
             desc=[("Ce minerai se trouve dans l'End. Fonds-le en lingots, puis passe un bloc à la forge avec de "
                    "l'or et une perle de l'Ender pour obtenir de l'électrum azur.",
                    "This ore is found in the End. Smelt it into ingots, then put a block in the forge with gold "
                    "and an ender pearl for azure electrum."),
                   ("L'électrum azur est très rapide et léger.",
                    "Azure electrum is very fast and light.")],
             tasks=[("item", "silentgear:azure_silver_ingot", 9), ("item", "silentgear:azure_electrum_ingot", 3)],
             deps=["forge"]),
        dict(key="tyrien", x=20, y=6.5, shape="diamond", size=1.5,
             title=("Acier tyrien", "Tyrian Steel"),
             desc=[("Acier cramoisi, électrum azur, coquille de shulker broyée et débris de netherite à la forge : "
                    "quatre lingots du meilleur métal de Silent Gear.",
                    "Crimson steel, azure electrum, crushed shulker shell and netherite scrap in the forge: four "
                    "ingots of Silent Gear's best metal."),
                   ("Garde-le pour les têtes d'outil et les plaques d'armure qui comptent.",
                    "Save it for the tool heads and armor plates that matter.")],
             tasks=[("item", "silentgear:tyrian_steel_ingot", 8)],
             deps=["acier_cramoisi", "argent_azur"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ amélioration
        dict(key="base_amelio", x=17.5, y=-2,
             title=("Bases d'amélioration", "Upgrade Bases"),
             desc=[("Papier, planches et pierre donnent des bases d'amélioration ; la version avancée ajoute or, "
                    "pépites de diamant et teinture bleue.",
                    "Paper, planks and stone make upgrade bases; the advanced version adds gold, diamond nuggets "
                    "and blue dye."),
                   ("Les améliorations (cuillère, plaque large, aimant…) s'appliquent à la table de forgeron, "
                    "avec un bâton comme modèle.",
                    "Upgrades (spoon, wide plate, magnet…) are applied at the smithing table, with a stick as "
                    "the template.")],
             tasks=[("item", "silentgear:upgrade_base", 4), ("item", "silentgear:advanced_upgrade_base")],
             deps=["chantier"]),
        dict(key="pointe", x=20, y=-2,
             title=("Embout", "Tip"),
             desc=[("L'embout se fabrique avec son gabarit et un matériau (redstone, quartz, diamant…) puis "
                    "s'ajoute à un outil ou une arme pour lui donner des statistiques et des traits en plus.",
                    "The tip is made with its template and a material (redstone, quartz, diamond…), then added "
                    "to a tool or weapon for extra stats and traits.")],
             tasks=[("item", "silentgear:tip")],
             deps=["base_amelio"]),
        dict(key="classeur", x=20, y=-4.5,
             title=("Évaluateur de matériaux", "Material Grader"),
             desc=[("Il attribue une note aux matériaux, qui augmente leurs statistiques. Chaque essai consomme un "
                    "catalyseur : poussière lumineuse, puis flamboyante, puis scintillante pour viser plus haut.",
                    "It grades materials, which boosts their stats. Each attempt uses a catalyst: glowing dust, "
                    "then blazing, then glittery to aim higher."),
                   ("La note est tirée au hasard : passe une pile entière d'un coup et garde les meilleures.",
                    "The grade is random: run a whole stack at once and keep the best.")],
             tasks=[("item", "silentgear:material_grader"), ("item", "silentgear:glowing_dust", 4)],
             deps=["base_amelio", "or_blaze"]),
        dict(key="etoiles", x=22.5, y=-4.5,
             title=("Chargé d'étoiles", "Star-Charged"),
             desc=[("Le chargeur stellaire accumule la lumière des étoiles la nuit, à ciel ouvert, et l'infuse "
                    "dans les matériaux : ils gagnent l'enchantement « chargé d'étoiles », qui améliore nettement "
                    "leurs statistiques.",
                    "The starlight charger gathers starlight at night under open sky and infuses it into "
                    "materials: they gain the \"star charged\" enchantment, which boosts their stats a lot."),
                   ("Pose-le sur le toit et laisse-le travailler pendant que tu dors… enfin, pendant que tu ne "
                    "dors pas.",
                    "Put it on the roof and let it work while you sleep… well, while you don't.")],
             tasks=[("item", "silentgear:starlight_charger")],
             deps=["classeur"],
             rewards=[("xp", 200)]),
        dict(key="revetement", x=22.5, y=-2, optional=True,
             title=("Revêtement", "Coating"),
             desc=[("Le modèle de revêtement (modèle d'amélioration en netherite, papier à plan et bort) permet, "
                    "à la table de forgeron, de recouvrir un outil fini d'un nouveau matériau.",
                    "The coating template (netherite upgrade template, blueprint paper and bort) lets you coat a "
                    "finished tool in a new material at the smithing table."),
                   ("Il peut se dupliquer : ne gâche pas ton premier.",
                    "It can be duplicated: don't waste your first one.")],
             tasks=[("item", "silentgear:coating_smithing_template")],
             deps=["pointe"]),

        # ------------------------------------------------------------------ fin de partie
        dict(key="recristalliseur", x=20, y=9,
             title=("Recristalliseur", "Recrystallizer"),
             desc=[("L'équivalent de la forge pour les gemmes : diamant et émeraude y donnent de la dimeralde, et "
                    "d'autres mélanges donnent des gemmes hybrides aux traits combinés.",
                    "The forge's counterpart for gems: diamond and emerald become dimerald, and other mixes make "
                    "hybrid gems with combined traits.")],
             tasks=[("item", "silentgear:recrystallizer")],
             deps=["argent_azur"]),
        dict(key="super_mixer", x=22.5, y=8, shape="hexagon", size=1.5,
             title=("Super mélangeur", "Super Mixer"),
             desc=[("Blocs d'acier tyrien, une balise et une dimeralde : il fabrique des alliages à partir de "
                    "n'importe quels matériaux, pour inventer les tiens.",
                    "Tyrian steel blocks, a beacon and a dimerald: it makes alloys out of any materials, so you "
                    "can invent your own."),
                   ("Mélange des matériaux aux traits complémentaires et regarde le résultat dans l'infobulle "
                    "avant de forger.",
                    "Mix materials with complementary traits and check the result's tooltip before forging.")],
             tasks=[("item", "silentgear:super_mixer")],
             deps=["tyrien", "recristalliseur"],
             rewards=[("xp", 300)]),
        dict(key="chef_oeuvre", x=22.5, y=3, shape="gear", size=2,
             title=("Chef-d'œuvre", "Masterpiece"),
             desc=[("Assemble ton outil ultime : tête en acier tyrien (ou ton meilleur alliage) noté et chargé "
                    "d'étoiles, manche et reliure choisis pour leurs traits, embout et améliorations.",
                    "Build your ultimate tool: a tyrian steel head (or your best alloy), graded and star-charged, "
                    "a rod and binding picked for their traits, a tip and upgrades."),
                   ("Le paxel (pioche, pelle et hache en un) est un bon candidat.",
                    "The paxel (pickaxe, shovel and axe in one) is a fine candidate.")],
             tasks=[("item", "silentgear:paxel"),
                    ("check", ("Mon outil a une tête notée et chargée d'étoiles",
                               "My tool has a graded, star-charged head"))],
             deps=["tyrien", "etoiles"],
             rewards=[("xp", 500)]),
    ],
)
