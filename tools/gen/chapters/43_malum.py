"""Onglet Malum."""

CHAPTER = dict(
    id="malum",
    group="magie",
    title=("Malum", "Malum"),
    subtitle=("Récolter les âmes, en faire de la magie", "Reap souls, turn them into magic"),
    icon="malum:spirit_altar",
    quests=[
        # ---------------------------------------------------------------- tronc principal
        dict(key="ame", x=0, y=0, shape="hexagon", size=1.5,
             title=("Pierre d'âme", "Soulstone"),
             desc=[("Le minerai de &6pierre d'âme&r se trouve sous terre, surtout dans l'ardoise des abîmes. "
                    "Un minerai brut cuit au four donne deux pierres d'âme raffinées.",
                    "&6Soulstone&r ore is found underground, mostly in deepslate. "
                    "One raw soulstone smelted in a furnace gives two refined soulstones."),
                   ("C'est la base de tout le mod : faux, autel, acier, encyclopédie. Mines-en large.",
                    "It is the base of the whole mod: scythe, altar, steel, encyclopedia. Mine plenty.")],
             tasks=[("item", "malum:refined_soulstone", 8)],
             rewards=[("xp", 50), ("item", "malum:raw_soulstone", 4)]),
        dict(key="encyclo", x=2, y=0, shape="square",
             title=("Encyclopédie arcanique", "Encyclopedia Arcana"),
             desc=[("Un livre et une pierre d'âme raffinée. Le journal de recherche du mod, avec toutes les recettes "
                    "et la liste des esprits que donne chaque créature.",
                    "A book and a refined soulstone. The mod's research journal, with every recipe "
                    "and the spirits each creature gives."),
                   ("Garde-la précieusement : plus tard, elle se transforme en une version bien plus inquiétante.",
                    "Keep it safe: later on, it turns into a far more unsettling version.")],
             tasks=[("item", "malum:encyclopedia_arcana")],
             deps=["ame"]),
        dict(key="faux", x=4, y=0,
             title=("Faux rudimentaire", "Crude Scythe"),
             desc=[("Bâtons, fer et pierre d'âme raffinée. Une créature tuée à la faux brise son âme et lâche des "
                    "&6cristaux d'esprit&r en plus de son butin.",
                    "Sticks, iron and refined soulstone. A creature slain with a scythe shatters its soul and drops "
                    "&6spirit crystals&r on top of its loot."),
                   ("La faux frappe en balayage : parfait contre les groupes. Elle est moins tranchante qu'une épée, "
                    "garde ton épée pour les combats sérieux.",
                    "The scythe sweeps: perfect against groups. It is less sharp than a sword, "
                    "keep your sword for serious fights.")],
             tasks=[("item", "malum:crude_scythe")],
             deps=["encyclo"]),
        dict(key="esprits", x=6, y=0, shape="diamond",
             title=("Les premiers esprits", "The First Spirits"),
             desc=[("Chaque créature donne des esprits selon sa nature : la vache donne du sacré et du terrestre, "
                    "le zombie du malfaisant, le squelette de l'arcanique, l'enderman de l'eldritch, le blaze et le creeper de l'infernal.",
                    "Each creature gives spirits by its nature: cows give sacred and earthen, "
                    "zombies wicked, skeletons arcane, endermen eldritch, blazes and creepers infernal."),
                   ("L'encyclopédie liste les esprits de chaque créature : vérifie avant de partir chasser.",
                    "The encyclopedia lists every creature's spirits: check it before going hunting.")],
             tasks=[("item", "malum:sacred_spirit", 8), ("item", "malum:wicked_spirit", 8),
                    ("item", "malum:arcane_spirit", 8)],
             deps=["faux"], rewards=[("xp", 100)]),
        dict(key="autel", x=8, y=0, shape="gear", size=1.5,
             title=("Autel des esprits", "Spirit Altar"),
             desc=[("Planches de runebois, pierre d'âme raffinée et or. Pose l'objet principal sur l'autel, insère les esprits, "
                    "et place les ingrédients secondaires sur des supports en runebois à 4 blocs maximum.",
                    "Runewood planks, refined soulstone and gold. Put the main item on the altar, insert the spirits, "
                    "and place secondary ingredients on runewood item holders within 4 blocks."),
                   ("L'infusion est lente. Prévois plusieurs supports et un coffre d'esprits à côté.",
                    "Infusion is slow. Plan several holders and a spirit chest nearby.")],
             tasks=[("item", "malum:spirit_altar")],
             deps=["esprits", "runebois"], rewards=[("xp", 150)]),
        dict(key="cendres", x=10, y=0,
             title=("Cendres maléfiques et compagnie", "Hex Ash and Friends"),
             desc=[("Les trois premières infusions : poudre à canon + arcanique donne des &6cendres maléfiques&r, "
                    "la chair pourrie donne de la chair vivante, l'argile du calx alchimique.",
                    "The first three infusions: gunpowder + arcane gives &6Hex Ash&r, "
                    "rotten flesh gives living flesh, clay gives alchemical calx."),
                   ("Les cendres entrent dans presque tout : fais-en une pile.",
                    "Hex ash goes into almost everything: make a stack.")],
             tasks=[("item", "malum:hex_ash", 16), ("item", "malum:living_flesh"), ("item", "malum:alchemical_calx", 4)],
             deps=["autel"]),
        dict(key="roches", x=12, y=0,
             title=("Roche souillée et roche tordue", "Tainted and Twisted Rock"),
             desc=[("Seize pierres + sacré + arcanique donnent seize roches souillées ; avec du malfaisant, seize roches tordues.",
                    "Sixteen stone + sacred + arcane give sixteen tainted rock; with wicked, sixteen twisted rock."),
                   ("Leurs polarités opposées alimentent le creuset et les runes. Elles font aussi de jolies briques.",
                    "Their opposite polarities power the crucible and the runes. They also make nice bricks.")],
             tasks=[("item", "malum:tainted_rock", 16), ("item", "malum:twisted_rock", 16)],
             deps=["cendres"]),
        dict(key="creuset", x=14, y=0, shape="gear", size=1.5,
             title=("Creuset des esprits", "Spirit Crucible"),
             desc=[("Un fourneau, des cendres et les deux roches, avec huit infernaux et huit aqueux. "
                    "Le creuset « concentre » les esprits dans un catalyseur pour créer de la matière.",
                    "A furnace, hex ash and both rocks, with eight infernal and eight aqueous. "
                    "The crucible \"focuses\" spirits into a catalyst to create matter."),
                   ("Le catalyseur s'use un peu à chaque cycle : surveille sa durabilité.",
                    "The catalyst wears a little each cycle: watch its durability.")],
             tasks=[("item", "malum:spirit_crucible")],
             deps=["roches"], rewards=[("xp", 200)]),
        dict(key="totem", x=16, y=0, shape="hexagon",
             title=("Magie des totems", "Totem Magic"),
             desc=[("Quatre bûches de runebois, des planches et des cendres, avec deux esprits de chaque élément, donnent quatre "
                    "&6bases de totem&r. Empile des bûches de runebois dessus et grave-y des esprits.",
                    "Four runewood logs, planks and hex ash, with two spirits of each element, give four "
                    "&6totem bases&r. Stack runewood logs on top and engrave spirits into them."),
                   ("Chaque combinaison d'esprits forme un rite qui agit sur le monde : soin, croissance des cultures, "
                    "fonte des blocs... Une hache efface une gravure ratée.",
                    "Each spirit combination forms a rite that affects the world: healing, crop growth, "
                    "smelting blocks... An axe strips a wrong engraving.")],
             tasks=[("item", "malum:runewood_totem_base"),
                    ("check", ("J'ai lancé mon premier rite", "I performed my first rite"))],
             deps=["creuset"], rewards=[("xp", 200)]),
        dict(key="puits", x=18, y=0, shape="diamond", size=1.5,
             title=("Le puits pleureur", "The Weeping Well"),
             desc=[("Une ancienne structure souterraine de l'Overworld, entourée de roche souillée, autour d'un bassin d'une "
                    "substance étrange. Jettes-y certains objets : ils ressortent transformés, plein sud.",
                    "An ancient underground Overworld structure, walled with tainted rock, around a pool of strange "
                    "substance. Throw certain items in: they come out transformed, due south."),
                   ("Pierre d'âme raffinée → ardoise nulle, cendres → sels du vide, or chthonien → plomb malin, "
                    "brillance → fragment mnémonique, poudre de blaze → braises auriques.",
                    "Refined soulstone → null slate, hex ash → void salts, cthonic gold → malignant lead, "
                    "brilliance → mnemonic fragment, blaze powder → auric embers.")],
             tasks=[("item", "malum:null_slate", 8), ("item", "malum:void_salts", 4)],
             deps=["totem", "or_cthonien"], rewards=[("xp", 400)]),
        dict(key="plomb", x=20, y=0,
             title=("Plomb malin", "Malignant Lead"),
             desc=[("De l'or chthonien jeté dans le puits. Ce métal corrompu est la clé de l'étain malin.",
                    "Cthonic gold thrown into the well. This corrupted metal is the key to malignant pewter.")],
             tasks=[("item", "malum:malignant_lead")],
             deps=["puits"]),
        dict(key="etain", x=22, y=0, shape="hexagon", size=1.5,
             title=("Étain malin", "Malignant Pewter"),
             desc=[("Quatre lingots de fer, un plomb malin, huit ardoises nulles et deux débris de netherite, avec seize esprits "
                    "terrestres et seize eldritch. Un métal où la magie ne peut pas se former.",
                    "Four iron ingots, a malignant lead, eight null slates and two netherite scraps, with sixteen earthen "
                    "and sixteen eldritch spirits. A metal where magic cannot form."),
                   ("Il ronge les armures adverses et brise les âmes. C'est le matériau de la fin du mod.",
                    "It eats through enemy armor and shatters souls. It is the mod's endgame material.")],
             tasks=[("item", "malum:malignant_pewter_ingot")],
             deps=["plomb", "eldritch"], rewards=[("xp", 500)]),
        dict(key="delivrance", x=24, y=0, shape="diamond", size=2,
             title=("Le Tranchant de la délivrance", "The Edge of Deliverance"),
             desc=[("Une faux en acier d'âme infusée avec de l'étain malin et trente-deux esprits terrestres, malfaisants et eldritch. "
                    "La faux ultime de Malum.",
                    "A soulstained steel scythe infused with malignant pewter and thirty-two earthen, wicked and eldritch spirits. "
                    "Malum's ultimate scythe."),
                   ("Tu as fait le tour du mod. Il reste les anneaux et runes du vide à explorer pour peaufiner ton équipement.",
                    "You have seen the whole mod. Void rings and runes remain to fine-tune your gear.")],
             tasks=[("item", "malum:edge_of_deliverance")],
             deps=["etain", "faux_acier"], rewards=[("xp", 1000)]),

        # ---------------------------------------------------------------- métaux et équipement
        dict(key="brillance", x=2, y=-2, optional=True,
             title=("Brillance", "Brilliance"),
             desc=[("Un minerai souterrain qui se fond en brillance : de l'expérience condensée. "
                    "Elle se transforme en fioles d'expérience.",
                    "An underground ore that smelts into brilliance: condensed experience. "
                    "It turns into bottles o' enchanting."),
                   ("Un obélisque de brillance compte comme cinq bibliothèques pour une table d'enchantement.",
                    "A brilliant obelisk counts as five bookshelves for an enchanting table.")],
             tasks=[("item", "malum:refined_brilliance", 4)],
             deps=["ame"]),
        dict(key="or_cthonien", x=4, y=-2,
             title=("Or chthonien", "Cthonic Gold"),
             desc=[("On le trouve très profond, dans l'ardoise des abîmes, enraciné dans les filons d'or. "
                    "Il ressemble à de la pyrite mais pèse comme de l'or.",
                    "It is found very deep, in deepslate, rooted into gold veins. "
                    "It looks like pyrite but weighs like gold."),
                   ("Il sert aux impetus de métaux, au brasero de liaison d'âme et, plus tard, au puits pleureur.",
                    "It goes into metal impetuses, the soulbinding brazier and, later, the weeping well.")],
             tasks=[("item", "malum:cthonic_gold", 4)],
             deps=["ame"]),
        dict(key="or_beni", x=8, y=-2,
             title=("Or béni", "Hallowed Gold"),
             desc=[("Un lingot d'or et quatre quartz, avec deux esprits sacrés et un arcanique. "
                    "Le conducteur parfait pour les esprits.",
                    "A gold ingot and four quartz, with two sacred spirits and one arcane. "
                    "The perfect conductor for spirits.")],
             tasks=[("item", "malum:hallowed_gold_ingot", 4)],
             deps=["autel"]),
        dict(key="jarre", x=10, y=-2,
             title=("Jarre à esprits", "Spirit Jar"),
             desc=[("Or béni et verre. Une jarre stocke une quantité presque infinie d'un seul type d'esprit.",
                    "Hallowed gold and glass. A jar stores a near-infinite amount of a single spirit type."),
                   ("Une jarre par esprit, bien étiquetée près de l'autel, et ta magie devient beaucoup plus confortable.",
                    "One jar per spirit, well labeled next to the altar, and your magic gets much more comfortable.")],
             tasks=[("item", "malum:spirit_jar", 4)],
             deps=["or_beni"]),
        dict(key="obelisque", x=8, y=-4, optional=True,
             title=("Obélisque de runebois", "Runewood Obelisk"),
             desc=[("Or béni et planches de runebois. Jusqu'à quatre obélisques près de l'autel accélèrent l'infusion d'un quart chacun.",
                    "Hallowed gold and runewood planks. Up to four obelisks near the altar speed up infusion by a quarter each.")],
             tasks=[("item", "malum:runewood_obelisk", 2)],
             deps=["or_beni"]),
        dict(key="acier", x=12, y=-2,
             title=("Acier d'âme", "Soulstained Steel"),
             desc=[("Un lingot de fer et quatre pierres d'âme raffinées, avec trois esprits malfaisants, un terrestre et un arcanique. "
                    "Tout ce qui est fait de cet acier frappe directement l'âme.",
                    "An iron ingot and four refined soulstones, with three wicked, one earthen and one arcane spirit. "
                    "Anything made of this steel strikes the soul directly."),
                   ("Ses outils et armes valent ceux en diamant et récoltent des esprits.",
                    "Its tools and weapons match diamond and harvest spirits.")],
             tasks=[("item", "malum:soul_stained_steel_ingot", 8)],
             deps=["autel"]),
        dict(key="armure_acier", x=12, y=-4,
             title=("Armure d'acier d'âme", "Soulstained Armor"),
             desc=[("Plaques d'acier d'âme, pierre d'âme, roche tordue et une pièce d'armure en fer sur l'autel. "
                    "Elle protège ton âme du contact de l'acier et absorbe une partie des dégâts magiques.",
                    "Soulstained plating, soulstone, twisted rock and an iron armor piece on the altar. "
                    "It shields your soul from the steel and soaks some magic damage.")],
             tasks=[("item", "malum:soul_stained_steel_chestplate")],
             deps=["acier", "roches"]),
        dict(key="faux_acier", x=14, y=-4, shape="octagon",
             title=("Faux d'acier d'âme", "Soulstained Scythe"),
             desc=[("La faux rudimentaire, de l'acier d'âme, des cendres et une pierre d'âme. Bien plus forte, "
                    "et elle accepte des enchantements propres aux faux.",
                    "The crude scythe, soulstained steel, hex ash and soulstone. Much stronger, "
                    "and it takes scythe-specific enchantments."),
                   ("La moisson ésotérique fait aussi tomber des réactifs rares : essence pourrie des zombies, "
                    "talc sinistre des squelettes, tissage astral des phantoms, flux de distorsion des endermen.",
                    "Esoteric reaping also drops rare reagents: rotting essence from zombies, "
                    "grim talc from skeletons, astral weave from phantoms, warp flux from endermen.")],
             tasks=[("item", "malum:soul_stained_steel_scythe")],
             deps=["acier", "cendres"], rewards=[("xp", 200)]),
        dict(key="ether", x=16, y=-2,
             title=("Éther", "Ether"),
             desc=[("Le quartz ardent se mine dans le Nether. Avec de la poudre de pierre lumineuse et des esprits infernaux, "
                    "il donne l'&6éther&r, une flamme éternelle.",
                    "Blazing quartz is mined in the Nether. With glowstone dust and infernal spirits, "
                    "it makes &6Ether&r, an everlasting flame."),
                   ("L'éther allume le brasero de liaison d'âme et alimente le catalyseur. Il fait aussi de jolies torches.",
                    "Ether lights the soulbinding brazier and fuels the catalyzer. It also makes nice torches.")],
             tasks=[("item", "malum:blazing_quartz", 4), ("item", "malum:ether", 2)],
             deps=["autel"]),
        dict(key="catalyseur", x=18, y=-2, optional=True,
             title=("Catalyseur d'esprits", "Spirit Catalyzer"),
             desc=[("Roches, éther et un support de roche tordue. Chaque catalyseur alimenté près du creuset l'accélère, "
                    "jusqu'à huit.",
                    "Rocks, ether and a twisted rock holder. Each fueled catalyzer near the crucible speeds it up, "
                    "up to eight."),
                   ("Revers de la médaille : l'impetus s'abîme plus vite. Trouve ton équilibre.",
                    "The flip side: the impetus wears faster. Find your balance.")],
             tasks=[("item", "malum:spirit_catalyzer")],
             deps=["ether", "creuset"]),
        dict(key="esoterica", x=18, y=-4, optional=True,
             title=("Encyclopédie ésotérique", "Encyclopedia Esoterica"),
             desc=[("Jette ton encyclopédie arcanique dans le puits pleureur. Elle revient réécrite, "
                    "avec les recherches sur le vide.",
                    "Throw your Encyclopedia Arcana into the weeping well. It comes back rewritten, "
                    "with research on the void.")],
             tasks=[("item", "malum:encyclopedia_esoterica")],
             deps=["puits"]),
        dict(key="conscience", x=20, y=-2,
             title=("Conscience fusionnée", "Fused Consciousness"),
             desc=[("Jette un bloc de fer dans le puits pour obtenir un dessin anormal. Une fois complété, "
                    "rejette le dessin dans le puits : il devient une conscience fusionnée.",
                    "Throw an iron block into the well for an anomalous design. Once completed, "
                    "throw the design back in: it becomes a fused consciousness."),
                   ("Elle entre dans les objets les plus étranges du mod, comme l'ancre de fission ou le mécanisme stellaire.",
                    "It goes into the mod's strangest items, like the sundering anchor or the stellar mechanism.")],
             tasks=[("item", "malum:fused_consciousness")],
             deps=["puits"]),
        dict(key="poids", x=22, y=-2, optional=True,
             title=("Le Poids des mondes", "The Weight of Worlds"),
             desc=[("Une hache d'acier d'âme infusée avec de l'étain malin. Une arme lourde qui écrase les armures.",
                    "A soulstained axe infused with malignant pewter. A heavy weapon that crushes armor.")],
             tasks=[("item", "malum:weight_of_worlds")],
             deps=["etain"]),

        # ---------------------------------------------------------------- runebois, tissus, runes, rites
        dict(key="runebois", x=2, y=2,
             title=("Runebois", "Runewood"),
             desc=[("Des arbres aux feuilles orange et jaunes, surtout dans les plaines. Leur bois porte naturellement la magie.",
                    "Trees with orange-yellow leaves, mostly in plains. Their wood naturally carries magic."),
                   ("Écorce une bûche couverte de sève et récupère la sève runique en bouteille : elle soigne. "
                    "Le charbon de runebois brûle plus longtemps.",
                    "Strip a sap-covered log and bottle the runic sap: it heals. "
                    "Runewood charcoal burns longer.")],
             tasks=[("item", "malum:runewood_log", 16)],
             deps=["ame"]),
        dict(key="supports", x=4, y=2,
             title=("Supports en runebois", "Runewood Item Holders"),
             desc=[("Piédestaux et présentoirs en runebois accueillent les ingrédients secondaires des infusions.",
                    "Runewood pedestals and stands hold the secondary ingredients of infusions."),
                   ("Quatre ou cinq autour de l'autel suffisent pour la plupart des recettes.",
                    "Four or five around the altar cover most recipes.")],
             tasks=[("item", "malum:runewood_item_pedestal", 4)],
             deps=["runebois"]),
        dict(key="soie", x=8, y=2,
             title=("Soie tissée d'âme", "Soulwoven Silk"),
             desc=[("Laine et ficelle, avec trois esprits aériens et trois terrestres. Un tissu qui isole des énergies magiques.",
                    "Wool and string, with three aerial and three earthen spirits. A cloth that insulates against magic."),
                   ("Les esprits aériens viennent des créatures volantes, les aqueux des créatures marines : pense à varier tes chasses.",
                    "Aerial spirits come from flying creatures, aqueous ones from sea creatures: vary your hunts.")],
             tasks=[("item", "malum:soulwoven_silk", 8)],
             deps=["autel"]),
        dict(key="chasseur", x=8, y=4,
             title=("Armure de chasseur d'âmes", "Soulhunter Armor"),
             desc=[("Soie, pierre d'âme, cuir et une pièce d'armure en cuir. Légère, elle renforce la magie de la faux.",
                    "Silk, soulstone, leather and a leather armor piece. Light, it boosts scythe magic."),
                   ("Un bon choix si tu joues à la faux plutôt qu'à l'épée.",
                    "A good pick if you play with the scythe rather than the sword.")],
             tasks=[("item", "malum:soul_hunter_robe")],
             deps=["soie"]),
        dict(key="tisserand", x=6, y=4, optional=True,
             title=("Établi du tisserand", "Weaver's Workbench"),
             desc=[("Runebois, cendres et or béni. Il applique des tissages à tes armures pour en changer l'apparence.",
                    "Runewood, hex ash and hallowed gold. It applies weaves to your armor to change its look."),
                   ("Purement cosmétique, mais pratique pour reconnaître les membres du groupe de loin.",
                    "Purely cosmetic, but handy to spot your group from afar.")],
             tasks=[("item", "malum:weavers_workbench")],
             deps=["soie", "or_beni"]),
        dict(key="anneau", x=10, y=2, optional=True,
             title=("Anneau doré", "Gilded Ring"),
             desc=[("Or béni et cuir. La base des anneaux d'esprit : chaque infusion lui donne un pouvoir, "
                    "comme l'anneau des butins ésotériques.",
                    "Hallowed gold and leather. The base of spirit rings: each infusion grants a power, "
                    "like the ring of esoteric spoils."),
                   ("Ceintures et colliers suivent le même principe.",
                    "Belts and necklaces follow the same idea.")],
             tasks=[("item", "malum:gilded_ring")],
             deps=["or_beni"]),
        dict(key="etabli_runique", x=10, y=4, shape="square",
             title=("Établi runique", "Runic Workbench"),
             desc=[("Runebois, soie, or béni et un piédestal, avec seize sacrés, arcaniques et aqueux. "
                    "On y grave des runes sur des plaques de roche.",
                    "Runewood, silk, hallowed gold and a pedestal, with sixteen sacred, arcane and aqueous. "
                    "It carves runes onto rock slates.")],
             tasks=[("item", "malum:runic_workbench")],
             deps=["soie", "roches"]),
        dict(key="broche", x=12, y=4,
             title=("Broche runique", "Runic Brooch"),
             desc=[("Du cuir, un lingot et un bloc d'or béni. La broche se porte sur le cœur et accueille les runes : "
                    "chaque rune donne un effet permanent.",
                    "Leather, a hallowed gold ingot and a hallowed gold block. The brooch is worn over the heart and holds runes: "
                    "each rune grants a permanent effect.")],
             tasks=[("item", "malum:runic_brooch")],
             deps=["etabli_runique"]),
        dict(key="rune", x=14, y=4,
             title=("Une première rune", "A First Rune"),
             desc=[("Quatre roches souillées et seize esprits sacrés à l'établi : la rune de vitalité, plus de points de vie.",
                    "Four tainted rock and sixteen sacred spirits at the workbench: the rune of vitality, more health."),
                   ("Les roches tordues donnent des runes plus offensives. Choisis selon ton rôle dans le groupe.",
                    "Twisted rock gives more offensive runes. Pick according to your role in the group.")],
             tasks=[("item", "malum:rune_of_vitality")],
             deps=["broche"], rewards=[("xp", 150)]),
        dict(key="impetus", x=14, y=2,
             title=("Impetus alchimique", "Alchemical Impetus"),
             desc=[("Calx alchimique, pierre d'âme et cendres, avec arcaniques et terrestres. "
                    "Le catalyseur de base du creuset.",
                    "Alchemical calx, soulstone and hex ash, with arcane and earthen. "
                    "The crucible's basic catalyst."),
                   ("Un impetus usé peut être réparé au creuset : ne le jette pas.",
                    "A worn impetus can be repaired at the crucible: do not throw it away.")],
             tasks=[("item", "malum:alchemical_impetus")],
             deps=["creuset"]),
        dict(key="noeud", x=16, y=2,
             title=("Nœuds de métal", "Metal Nodes"),
             desc=[("L'impetus alchimique + du fer, de l'or chthonien et de la poudre à canon donne un impetus de fer. "
                    "Au creuset, il produit des &6nœuds de fer&r, qui se fondent en pépites.",
                    "Alchemical impetus + iron, cthonic gold and gunpowder gives an iron impetus. "
                    "In the crucible it makes &6iron nodes&r, which smelt into nuggets."),
                   ("Ça marche pour la plupart des métaux du pack (cuivre, or, étain, plomb...). "
                    "Les poules de Roost restent plus rapides, mais c'est plus magique.",
                    "It works for most of the pack's metals (copper, gold, tin, lead...). "
                    "Roost chickens are still faster, but this is more magical.")],
             tasks=[("item", "malum:iron_impetus"), ("item", "malum:iron_node", 4)],
             deps=["impetus", "or_cthonien"]),
        dict(key="brasero", x=18, y=2, shape="octagon",
             title=("Geas et brasero de liaison", "Geasa and the Soulbinding Brazier"),
             desc=[("Roche souillée, runebois, or béni et or chthonien. Mets les offrandes d'un serment dedans, allume-le à l'éther, "
                    "puis offre ton sang en interagissant : tu es lié par un &6geas&r.",
                    "Tainted rock, runewood, hallowed gold and cthonic gold. Put an oath's offerings inside, light it with ether, "
                    "then offer your blood by interacting: you are bound by a &6geas&r."),
                   ("Chaque geas donne un pouvoir contre un prix. Une âme n'en porte que deux, et les retirer coûte cher : choisis bien.",
                    "Each geas grants a power at a price. A soul holds only two, and removing them is costly: choose well.")],
             tasks=[("item", "malum:soulbinding_brazier"),
                    ("check", ("J'ai prêté mon premier serment", "I swore my first oath"))],
             deps=["ether", "or_cthonien", "roches"], rewards=[("xp", 300)]),
        dict(key="eldritch", x=20, y=2,
             title=("Esprits eldritch et terrestres", "Eldritch and Earthen Spirits"),
             desc=[("L'étain malin réclame seize esprits eldritch et seize terrestres, la faux ultime trente-deux de chaque. "
                    "Les endermen sont la meilleure source d'eldritch.",
                    "Malignant pewter needs sixteen eldritch and sixteen earthen spirits, the ultimate scythe thirty-two each. "
                    "Endermen are the best eldritch source."),
                   ("Une ferme à endermen dans l'End, faux en main, règle le problème en une soirée.",
                    "An enderman farm in the End, scythe in hand, solves it in one evening.")],
             tasks=[("item", "malum:eldritch_spirit", 32), ("item", "malum:earthen_spirit", 32)],
             deps=["faux_acier"]),
        dict(key="armure_maligne", x=22, y=2, optional=True,
             title=("Armure de la forteresse maligne", "Malignant Stronghold Armor"),
             desc=[("Soie, plaques d'étain malin et une pièce d'armure d'acier d'âme. "
                    "Une armure anti-magie redoutable, la plus solide de Malum.",
                    "Silk, malignant pewter plating and a soulstained armor piece. "
                    "A fearsome anti-magic armor, Malum's toughest."),
                   ("Elle demande beaucoup d'étain : à fabriquer après la faux.",
                    "It takes a lot of pewter: craft it after the scythe.")],
             tasks=[("item", "malum:malignant_stronghold_chestplate")],
             deps=["etain", "armure_acier"]),
    ],
)
