"""Onglet Immersive Engineering."""

CHAPTER = dict(
    id="immersiveengineering",
    group="tech",
    title=("Immersive Engineering", "Immersive Engineering"),
    subtitle=("Briques, acier, câbles et gros multiblocs", "Bricks, steel, cables and big multiblocks"),
    icon="immersiveengineering:hammer",
    quests=[
        # --- Débuts --------------------------------------------------------
        dict(key="marteau", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le marteau d'ingénieur", "Engineer's Hammer"),
             desc=[("Fer, ficelle et bâtons : c'est l'outil qui assemble tous les multiblocs du mod. Construis la "
                    "structure, puis frappe le bloc indiqué par le manuel avec le marteau pour la former.",
                    "Iron, string and sticks: this is the tool that assembles every multiblock of the mod. Build "
                    "the structure, then hit the block shown in the manual with the hammer to form it."),
                   ("Dans l'établi, le marteau aplatit aussi un lingot en plaque. Lis le manuel de l'ingénieur "
                    "offert ici : il contient le plan de chaque structure.",
                    "In a crafting grid, the hammer also flattens an ingot into a plate. Read the Engineer's Manual "
                    "given here: it holds the layout of every structure.")],
             tasks=[("item", "immersiveengineering:hammer")],
             rewards=[("xp", 50), ("item", "immersiveengineering:manual", 1)]),
        dict(key="four_coke", x=2, y=0,
             title=("Le four à coke", "Coke Oven"),
             desc=[("Un cube plein de 3×3×3 briques à coke (argile, briques et grès). Frappe le centre d'une face "
                    "avec le marteau pour le former.",
                    "A solid 3×3×3 cube of coke bricks (clay, bricks and sandstone). Hit the middle of one face with "
                    "the hammer to form it."),
                   ("Il ne consomme pas de combustible : il cuit lentement le charbon tout seul.",
                    "It needs no fuel: it slowly bakes coal on its own.")],
             tasks=[("item", "immersiveengineering:cokebrick", 27)],
             deps=["marteau"]),
        dict(key="coke", x=4, y=0,
             title=("Coke et créosote", "Coke and Creosote"),
             desc=[("Le charbon devient du coke, un combustible plus riche que le charbon, et laisse de la créosote "
                    "dans le four. Mets un seau vide dans l'emplacement prévu pour la récupérer.",
                    "Coal becomes coal coke, a richer fuel than coal, and leaves creosote oil in the oven. Put an "
                    "empty bucket in its slot to collect it."),
                   ("Le coke alimente le haut fourneau ; la créosote traite le bois.",
                    "Coke feeds the blast furnace; creosote treats wood.")],
             tasks=[("item", "immersiveengineering:coal_coke", 16), ("item", "immersiveengineering:creosote_bucket")],
             deps=["four_coke"]),
        dict(key="bois_traite", x=4, y=2,
             title=("Bois traité", "Treated Wood"),
             desc=[("Huit planches autour d'un seau de créosote : huit planches de bois traité. Ce bois ne brûle pas "
                    "et sert de charpente à beaucoup de blocs.",
                    "Eight planks around a creosote bucket: eight treated wood planks. This wood does not burn and "
                    "frames many blocks."),
                   ("Un bec verseur de Create peut aussi traiter les planches à la chaîne.",
                    "A Create spout can also treat planks on a belt.")],
             tasks=[("item", "immersiveengineering:treated_wood_horizontal", 32)],
             deps=["coke"]),
        dict(key="chanvre", x=0, y=2,
             title=("Chanvre industriel", "Industrial Hemp"),
             desc=[("Casse de l'herbe haute pour trouver des graines de chanvre. La plante pousse sur deux blocs "
                    "de haut : récolte le haut et laisse le bas repousser.",
                    "Break tall grass to find hemp seeds. The plant grows two blocks tall: harvest the top and leave "
                    "the bottom to regrow."),
                   ("La fibre de chanvre donne le tissu des voiles et des câbles isolés.",
                    "Hemp fiber makes the fabric for sails and insulated wires.")],
             tasks=[("item", "immersiveengineering:hemp_fiber", 16)],
             deps=["marteau"]),
        dict(key="tissu", x=0, y=4,
             title=("Tissu de chanvre", "Hemp Fabric"),
             desc=[("Huit fibres autour d'un bâton. Le tissu sert aux voiles d'éolienne, aux câbles isolés et "
                    "même aux voiles du moulin de Create.",
                    "Eight fibers around a stick. Fabric is used for windmill sails, insulated wires and even "
                    "Create windmill sails.")],
             tasks=[("item", "immersiveengineering:hemp_fabric", 8)],
             deps=["chanvre"]),
        # --- Acier -----------------------------------------------------------
        dict(key="haut_fourneau", x=6, y=0,
             title=("Le haut fourneau", "Blast Furnace"),
             desc=[("Encore un cube de 3×3×3, en briques de haut fourneau cette fois (briques du Nether, briques et "
                    "bloc de magma). Il transforme le fer en acier en brûlant du coke.",
                    "Another 3×3×3 cube, made of blast bricks this time (nether bricks, bricks and a magma block). "
                    "It turns iron into steel by burning coke."),
                   ("C'est lent et il ne s'automatise pas : construis-en deux ou trois, et vide le laitier, sinon "
                    "il s'arrête.",
                    "It is slow and cannot be automated: build two or three, and empty the slag or it stops.")],
             tasks=[("item", "immersiveengineering:blastbrick", 27)],
             deps=["coke"]),
        dict(key="acier", x=8, y=0, shape="hexagon", size=1.5,
             title=("De l'acier, enfin", "Steel at Last"),
             desc=[("Un lingot de fer et du coke dans le haut fourneau donnent un lingot d'acier et du laitier. "
                    "Frappe ensuite un lingot au marteau pour en faire une plaque d'acier.",
                    "An iron ingot and coke in the blast furnace give a steel ingot and slag. Then hammer an ingot "
                    "into a steel plate."),
                   ("Les lingots d'acier de tous les mods sont unifiés : celui qui sort peut porter le nom d'un "
                    "autre mod, c'est normal.",
                    "Steel ingots from all mods are unified: the one you get may carry another mod's name, that is "
                    "expected.")],
             tasks=[("item", "immersiveengineering:plate_steel", 4)],
             deps=["haut_fourneau"],
             rewards=[("xp", 150)]),
        dict(key="hf_ameliore", x=8, y=-2,
             title=("Haut fourneau amélioré", "Improved Blast Furnace"),
             desc=[("Une version plus grande en briques renforcées (brique de haut fourneau + plaque d'acier), avec "
                    "des préchauffeurs électriques sur les côtés. Elle va bien plus vite.",
                    "A bigger version in reinforced blast bricks (blast brick + steel plate), with electric "
                    "preheaters on its sides. It is much faster."),
                   ("Les préchauffeurs ont besoin de courant : à faire une fois ton réseau électrique en route.",
                    "The preheaters need power: do this once your grid is running.")],
             tasks=[("item", "immersiveengineering:blastbrick_reinforced", 24),
                    ("item", "immersiveengineering:blastfurnace_preheater", 2)],
             deps=["acier", "dynamo"]),
        # --- Alliages et fils ---------------------------------------------------
        dict(key="four_alliage", x=2, y=-2,
             title=("Four à alliage", "Alloy Kiln"),
             desc=[("Un petit cube de 2×2×2 briques à alliage (grès et briques). Il fond deux métaux ensemble avec "
                    "un combustible ordinaire.",
                    "A small 2×2×2 cube of kiln bricks (sandstone and bricks). It melts two metals together with "
                    "ordinary fuel.")],
             tasks=[("item", "immersiveengineering:alloybrick", 8)],
             deps=["marteau"]),
        dict(key="alliages", x=4, y=-2,
             title=("Constantan et électrum", "Constantan and Electrum"),
             desc=[("Cuivre + nickel donne le constantan, or + argent donne l'électrum. Le premier sert aux "
                    "générateurs thermoélectriques, le second aux câbles de moyenne tension.",
                    "Copper + nickel makes constantan, gold + silver makes electrum. The first goes into "
                    "thermoelectric generators, the second into medium-voltage wires."),
                   ("Nickel et argent se trouvent en minerai, ou se pondent chez les poules du pack.",
                    "Nickel and silver come from ores, or from the pack's chickens.")],
             tasks=[("item", "immersiveengineering:ingot_constantan", 8), ("item", "immersiveengineering:ingot_electrum", 8)],
             deps=["four_alliage"]),
        dict(key="cisaille", x=0, y=-2,
             title=("Pince coupante et fil de cuivre", "Wire Cutters and Copper Wire"),
             desc=[("Une plaque de cuivre et la pince dans l'établi donnent un fil. La pince coupe aussi les câbles "
                    "tendus entre deux connecteurs.",
                    "A copper plate and the wire cutters in a crafting grid make a wire. The cutters also cut "
                    "cables stretched between two connectors."),
                   ("La scie mécanique de Create sait aussi tirer deux fils d'une plaque.",
                    "Create's mechanical saw can also cut two wires from one plate.")],
             tasks=[("item", "immersiveengineering:wirecutter"), ("item", "immersiveengineering:wire_copper", 8)],
             deps=["marteau"]),
        dict(key="bobine_lv", x=0, y=-4,
             title=("Câble basse tension", "Low-Voltage Wire"),
             desc=[("Quatre fils autour d'un bâton donnent une bobine de câble. Pose des connecteurs basse tension "
                    "sur les machines, puis clique sur l'un puis l'autre avec la bobine.",
                    "Four wires around a stick make a wire coil. Put LV connectors on machines, then click one and "
                    "then the other with the coil."),
                   ("Le câble ne doit rien traverser : prévois des relais pour contourner les obstacles.",
                    "The wire must not pass through blocks: use relays to go around obstacles.")],
             tasks=[("item", "immersiveengineering:wirecoil_copper", 8), ("item", "immersiveengineering:connector_lv", 4)],
             deps=["cisaille"]),
        # --- Énergie ------------------------------------------------------------
        dict(key="composants", x=10, y=0,
             title=("Composants mécaniques", "Engineering Components"),
             desc=[("Des plaques et un lingot de cuivre donnent les composants de fer et d'acier, les pièces de "
                    "base des machines.",
                    "Plates and a copper ingot make iron and steel components, the basic parts of machines."),
                   ("L'établi d'ingénieur les fabrique moins cher, plus loin dans l'onglet.",
                    "The engineer's workbench makes them cheaper, further in this tab.")],
             tasks=[("item", "immersiveengineering:component_iron", 8), ("item", "immersiveengineering:component_steel", 4)],
             deps=["acier"]),
        dict(key="dynamo", x=2, y=-4, shape="diamond",
             title=("La dynamo cinétique", "Kinetic Dynamo"),
             desc=[("Elle change la rotation en courant. Place une éolienne ou une roue à eau sur sa face avant, "
                    "et un connecteur sur le dessus.",
                    "It turns rotation into power. Put a windmill or a water wheel on its front face, and a "
                    "connector on top."),
                   ("La bobine basse tension de sa recette se fait avec huit bobines de câble autour d'un lingot.",
                    "The LV coil in its recipe is eight wire coils around an iron ingot.")],
             tasks=[("item", "immersiveengineering:dynamo")],
             deps=["bobine_lv", "composants"],
             rewards=[("xp", 100)]),
        dict(key="eolienne", x=2, y=-6,
             title=("L'éolienne", "Windmill"),
             desc=[("Huit pales de bois traité autour d'un lingot de fer. Elle a besoin d'espace libre devant elle "
                    "et tourne plus vite sous la pluie ou l'orage.",
                    "Eight treated wood blades around an iron ingot. It needs open space in front of it and spins "
                    "faster in rain or storms."),
                   ("Pose la dynamo d'abord, l'éolienne ensuite, sinon elles ne se connectent pas. Clic droit avec "
                    "des voiles en tissu pour augmenter sa puissance.",
                    "Place the dynamo first and the windmill second, or they will not connect. Right-click it with "
                    "fabric sails to boost its output.")],
             tasks=[("item", "immersiveengineering:windmill")],
             deps=["dynamo", "bois_traite"]),
        dict(key="roue", x=4, y=-6,
             title=("Roue à eau", "Water Wheel"),
             desc=[("Des segments de bois traité autour d'un lingot d'acier. Elle tourne dans l'eau qui coule et "
                    "fournit un courant régulier jour et nuit.",
                    "Treated wood segments around a steel ingot. It spins in flowing water and gives steady power "
                    "day and night.")],
             tasks=[("item", "immersiveengineering:watermill")],
             deps=["dynamo", "acier"],
             optional=True),
        dict(key="thermo", x=4, y=-4,
             title=("Générateur thermoélectrique", "Thermoelectric Generator"),
             desc=[("Il produit du courant à partir d'une différence de température : du chaud d'un côté (lave, "
                    "magma), du froid de l'autre (eau, glace).",
                    "It makes power from a temperature difference: something hot on one side (lava, magma), "
                    "something cold on the other (water, ice)."),
                   ("Plus l'écart est grand, plus il produit. Rien ne se consomme si tu utilises des sources.",
                    "The bigger the gap, the more it makes. Nothing is consumed if you use source blocks.")],
             tasks=[("item", "immersiveengineering:thermoelectric_generator")],
             deps=["alliages", "bobine_lv", "acier"]),
        dict(key="mv", x=6, y=-4,
             title=("Moyenne tension", "Medium Voltage"),
             desc=[("Le câble d'électrum porte bien plus de courant. Le transformateur relie un réseau basse tension "
                    "à un réseau moyenne tension.",
                    "Electrum wire carries much more power. The transformer links a low-voltage network to a "
                    "medium-voltage one."),
                   ("Attention : un câble non isolé sous tension électrocute qui le touche.",
                    "Careful: a live uninsulated wire shocks anyone who touches it.")],
             tasks=[("item", "immersiveengineering:wirecoil_electrum", 8), ("item", "immersiveengineering:connector_mv", 4),
                    ("item", "immersiveengineering:transformer")],
             deps=["alliages", "composants_elec", "bobine_lv"]),
        dict(key="hv", x=6, y=-6,
             title=("Haute tension", "High Voltage"),
             desc=[("Le câble d'acier, avec du fil d'aluminium, transporte d'énormes quantités d'énergie sur de "
                    "longues distances. Les connecteurs haute tension demandent de l'aluminium.",
                    "Steel wire, with aluminum wire, carries huge amounts of energy over long distances. HV "
                    "connectors need aluminum."),
                   ("L'aluminium vient de la bauxite, ou des poules.",
                    "Aluminum comes from bauxite ore, or from chickens.")],
             tasks=[("item", "immersiveengineering:wirecoil_steel", 8), ("item", "immersiveengineering:connector_hv", 4),
                    ("item", "immersiveengineering:transformer_hv")],
             deps=["mv"]),
        # --- Atelier --------------------------------------------------------------
        dict(key="etabli", x=6, y=2,
             title=("L'établi d'ingénieur", "Engineer's Workbench"),
             desc=[("Fabriqué à partir de la table d'artisan en bois traité. Il lit les plans (blueprints) : "
                    "composants, moules, tubes, munitions.",
                    "Made from the treated-wood crafting table. It reads blueprints: components, molds, tubes, "
                    "ammunition."),
                   ("Pose le plan dans son emplacement, les ingrédients en dessous, et choisis la recette.",
                    "Put the blueprint in its slot, the ingredients below, and pick the recipe.")],
             tasks=[("item", "immersiveengineering:workbench")],
             deps=["bois_traite"]),
        dict(key="moules", x=8, y=2,
             title=("Moules de presse", "Press Molds"),
             desc=[("Le plan « moules » permet de tailler des moules dans des plaques d'acier. Chaque moule donne une "
                    "forme à la presse : plaque, tige, fil, engrenage, compactage.",
                    "The \"molds\" blueprint carves molds from steel plates. Each mold gives the press a shape: "
                    "plate, rod, wire, gear, packing.")],
             tasks=[("item", "immersiveengineering:mold_plate")],
             deps=["etabli", "acier"]),
        dict(key="composants_elec", x=10, y=2,
             title=("Composants électroniques", "Electronic Components"),
             desc=[("Au plan « composants » : dalle de bois traité, quartz, redstone et fil d'électrum. On les "
                    "retrouve dans les transformateurs, les capteurs et les machines avancées.",
                    "With the \"components\" blueprint: treated wood slab, quartz, redstone and electrum wire. They "
                    "go into transformers, sensors and advanced machines.")],
             tasks=[("item", "immersiveengineering:component_electronic", 4)],
             deps=["etabli", "alliages"]),
        dict(key="cloche", x=6, y=4,
             title=("La cloche de jardin", "Garden Cloche"),
             desc=[("Une petite serre électrique : une graine, un peu de terre et du courant, et elle récolte toute "
                    "seule. Parfaite pour le chanvre.",
                    "A small electric greenhouse: a seed, some soil and power, and it harvests on its own. Perfect "
                    "for hemp."),
                   ("Ajoute de l'engrais liquide pour l'accélérer.",
                    "Add fluid fertilizer to speed it up.")],
             tasks=[("item", "immersiveengineering:cloche")],
             deps=["etabli", "composants"],
             optional=True),
        # --- Multiblocs de production ------------------------------------------------
        dict(key="ingenierie", x=12, y=0, shape="square",
             title=("Blocs d'ingénierie", "Engineering Blocks"),
             desc=[("Les blocs d'ingénierie légère (fer, cuivre) et lourde (acier, électrum) forment le corps des "
                    "grands multiblocs : presse, broyeur, raffinerie, excavatrice...",
                    "Light (iron, copper) and heavy (steel, electrum) engineering blocks form the body of the big "
                    "multiblocks: press, crusher, refinery, excavator..."),
                   ("Fais-en un bon stock, il en faut partout.",
                    "Make a good stock, you need them everywhere.")],
             tasks=[("item", "immersiveengineering:light_engineering", 16), ("item", "immersiveengineering:heavy_engineering", 8)],
             deps=["composants", "alliages"]),
        dict(key="presse", x=14, y=0, shape="hexagon", size=1.25,
             title=("La presse métallique", "Metal Press"),
             desc=[("Un multibloc électrique qui presse les lingots dans un moule : plaques, tiges, fils, engrenages, "
                    "le tout en continu sur un tapis.",
                    "An electric multiblock that presses ingots in a mold: plates, rods, wires, gears, continuously "
                    "on a conveyor."),
                   ("Le plan est dans le manuel. Pose le moule dans la presse avec un clic droit.",
                    "The layout is in the manual. Right-click the mold into the press.")],
             tasks=[("check", ("J'ai formé une presse métallique", "I formed a metal press"))],
             icon="immersiveengineering:mold_plate",
             deps=["ingenierie", "moules"],
             rewards=[("xp", 150)]),
        dict(key="broyeur", x=16, y=0,
             title=("Le broyeur", "Crusher"),
             desc=[("Ce gros multibloc broie un minerai en deux poudres, et la pierre en gravier puis en sable. Les "
                    "poudres se cuisent en lingots : c'est le doublement de minerai d'IE.",
                    "This big multiblock grinds one ore into two dusts, and stone into gravel then sand. Dusts smelt "
                    "into ingots: that is IE's ore doubling."),
                   ("Il broie aussi le coke en poudre, utile pour le graphite.",
                    "It also grinds coke into dust, useful for graphite.")],
             tasks=[("item", "immersiveengineering:dust_coke", 8)],
             deps=["ingenierie"]),
        dict(key="scierie", x=12, y=2,
             title=("La scierie", "Sawmill"),
             desc=[("Elle écorce et découpe les bûches en planches avec un rendement supérieur, et laisse de la "
                    "sciure.",
                    "It strips and cuts logs into planks with a better yield, and leaves sawdust."),
                   ("La sciure se compacte en panneaux de fibres.",
                    "Sawdust can be pressed into fiberboard.")],
             tasks=[("item", "immersiveengineering:sawdust", 16)],
             deps=["ingenierie"],
             optional=True),
        # --- Pétrochimie verte --------------------------------------------------------
        dict(key="presseur", x=14, y=2,
             title=("Presse à graines et fermenteur", "Squeezer and Fermenter"),
             desc=[("La presse à graines tire de l'huile végétale des graines, le fermenteur de l'éthanol du sucre, "
                    "des pommes ou des pommes de terre.",
                    "The squeezer gets plant oil from seeds, the fermenter gets ethanol from sugar, apples or "
                    "potatoes."),
                   ("Ces deux fluides sont la base du biodiesel.",
                    "These two fluids are the base of biodiesel.")],
             tasks=[("item", "immersiveengineering:plantoil_bucket"), ("item", "immersiveengineering:ethanol_bucket")],
             deps=["ingenierie"]),
        dict(key="raffinerie", x=16, y=2,
             title=("La raffinerie", "Refinery"),
             desc=[("Huile végétale + éthanol + un catalyseur au salpêtre donnent du biodiesel. Elle sert aussi à la "
                    "résine phénolique, base du plastique.",
                    "Plant oil + ethanol + a saltpeter catalyst make biodiesel. It also makes phenolic resin, the "
                    "base of plastic.")],
             tasks=[("item", "immersiveengineering:biodiesel_bucket")],
             deps=["presseur"]),
        dict(key="diesel", x=18, y=2, shape="diamond",
             title=("Générateur diesel", "Diesel Generator"),
             desc=[("Le grand générateur d'IE : il brûle le biodiesel et alimente sans broncher un réseau haute "
                    "tension.",
                    "IE's big generator: it burns biodiesel and powers a high-voltage grid with ease."),
                   ("Automatise la chaîne graines → huile → biodiesel avec une cloche ou une ferme, et il ne "
                    "s'arrête jamais.",
                    "Automate the seeds → oil → biodiesel chain with a cloche or a farm, and it never stops.")],
             tasks=[("check", ("J'ai formé un générateur diesel", "I formed a diesel generator"))],
             icon="immersiveengineering:biodiesel_bucket",
             deps=["raffinerie", "mv"],
             rewards=[("xp", 200)]),
        dict(key="melangeur", x=14, y=4,
             title=("Le mélangeur", "Mixer"),
             desc=[("Il dissout des poudres dans un fluide. Avec de l'eau et de la redstone, il produit l'acide de "
                    "redstone des condensateurs.",
                    "It dissolves dusts into a fluid. With water and redstone it makes the redstone acid needed for "
                    "capacitors.")],
             tasks=[("item", "immersiveengineering:redstone_acid_bucket")],
             deps=["ingenierie"]),
        dict(key="capacite", x=16, y=4,
             title=("Condensateurs", "Capacitors"),
             desc=[("Des batteries murales pour stocker le courant. Frappe une face au marteau pour la passer en "
                    "entrée ou en sortie.",
                    "Wall batteries to store power. Hammer each face to switch it between input and output."),
                   ("Un condensateur entre ton générateur et tes machines lisse les pics de consommation.",
                    "A capacitor between your generator and your machines smooths out demand peaks.")],
             tasks=[("item", "immersiveengineering:capacitor_lv"), ("item", "immersiveengineering:capacitor_mv")],
             deps=["melangeur", "mv"]),
        dict(key="graphite", x=18, y=0,
             title=("Électrodes en graphite", "Graphite Electrodes"),
             desc=[("La presse à graines tire du graphite de la poudre de coke. Ensuite, la machine d'embouteillage "
                    "moule ce graphite avec de la créosote en électrodes.",
                    "The squeezer pulls graphite from coke dust. Then the bottling machine molds that graphite with "
                    "creosote into electrodes."),
                   ("Il faut un moule à tige pour l'électrode.",
                    "You need a rod mold for the electrode.")],
             tasks=[("item", "immersiveengineering:dust_hop_graphite", 4), ("item", "immersiveengineering:graphite_electrode", 3)],
             deps=["broyeur", "presseur", "presse"]),
        dict(key="four_arc", x=20, y=0, shape="gear", size=2,
             title=("Le four à arc", "Arc Furnace"),
             desc=[("Le sommet d'IE : trois électrodes de graphite, beaucoup de courant, et il fond tout. Il produit "
                    "de l'acier en masse, des alliages, et recycle les outils et armures en métal.",
                    "IE's crowning machine: three graphite electrodes, lots of power, and it melts anything. It "
                    "mass-produces steel and alloys, and recycles metal tools and armor."),
                   ("Les électrodes s'usent : garde-en d'avance. Une poudre de minerai y rend plus de lingots qu'au "
                    "four classique.",
                    "Electrodes wear out: keep spares. Ore dust yields more ingots here than in a regular furnace.")],
             tasks=[("check", ("J'ai formé un four à arc", "I formed an arc furnace"))],
             icon="immersiveengineering:graphite_electrode",
             deps=["graphite", "hv"],
             rewards=[("xp", 300)]),
        dict(key="duroplast", x=18, y=4,
             title=("Plastique duroplast", "Duroplast"),
             desc=[("La raffinerie change l'éthanol en acétaldéhyde (catalyseur : plaque d'argent), puis "
                    "l'acétaldéhyde et la créosote en résine phénolique. Moulée en plaque, elle donne le duroplast.",
                    "The refinery turns ethanol into acetaldehyde (catalyst: silver plate), then acetaldehyde and "
                    "creosote into phenolic resin. Molded into a plate, it becomes duroplast.")],
             tasks=[("item", "immersiveengineering:plate_duroplast", 4)],
             deps=["raffinerie", "graphite"]),
        dict(key="circuit", x=20, y=4,
             title=("Circuits imprimés", "Circuit Boards"),
             desc=[("Duroplast et plaque de cuivre donnent une carte de circuit. Les composants électroniques "
                    "avancés ajoutent tubes électroniques et fil d'aluminium.",
                    "Duroplast and a copper plate make a circuit board. Advanced electronic components add electron "
                    "tubes and aluminum wire."),
                   ("La table de circuits grave des circuits logiques programmables pour automatiser à la redstone.",
                    "The circuit table etches programmable logic circuits for redstone automation.")],
             tasks=[("item", "immersiveengineering:circuit_board", 2), ("item", "immersiveengineering:component_electronic_adv", 2)],
             deps=["duroplast", "composants_elec"]),
        # --- Minage --------------------------------------------------------------------
        dict(key="echantillon", x=18, y=-2,
             title=("Foreuse à échantillons", "Core Sample Drill"),
             desc=[("Alimente-la en courant : elle creuse jusqu'au fond et rapporte une carotte qui indique le filon "
                    "minéral sous tes pieds.",
                    "Power it: it drills to the bottom and brings back a core sample showing the mineral vein below "
                    "you."),
                   ("Chaque filon contient un mélange de minerais : cherche celui qui t'intéresse avant de "
                    "construire l'excavatrice.",
                    "Each vein holds a mix of ores: find the one you want before building the excavator.")],
             tasks=[("item", "immersiveengineering:sample_drill"), ("item", "immersiveengineering:coresample")],
             deps=["ingenierie"]),
        dict(key="excavatrice", x=20, y=-2, shape="gear", size=1.5,
             title=("L'excavatrice", "Excavator"),
             desc=[("Une roue à godets géante qui extrait le minerai d'un filon sans rien casser autour, à condition "
                    "d'avoir du courant. Les minerais tombent sur un tapis.",
                    "A giant bucket wheel that mines ore out of a vein without breaking anything around it, as long "
                    "as it has power. Ores drop onto a conveyor."),
                   ("Deux multiblocs à former : l'excavatrice puis la roue à godets devant elle.",
                    "Two multiblocks to form: the excavator, then the bucket wheel in front of it.")],
             tasks=[("check", ("J'ai mis en marche une excavatrice", "I got an excavator running"))],
             icon="immersiveengineering:coresample",
             deps=["echantillon", "hv"],
             rewards=[("xp", 300)]),
        # --- Équipement ------------------------------------------------------------------
        dict(key="foreuse", x=14, y=-2,
             title=("La foreuse à moteur", "Mining Drill"),
             desc=[("Un outil diesel qui mine vite. Équipe-la d'une tête de forage (fer ou acier) et remplis son "
                    "réservoir de biodiesel.",
                    "A diesel tool that mines fast. Fit it with a drill head (iron or steel) and fill its tank with "
                    "biodiesel."),
                   ("Des améliorations ajoutent fortune, vitesse ou capacité au réservoir.",
                    "Upgrades add fortune, speed or tank capacity.")],
             tasks=[("item", "immersiveengineering:drill"), ("item", "immersiveengineering:drillhead_steel")],
             deps=["ingenierie"],
             optional=True),
        dict(key="revolver", x=16, y=-2,
             title=("Le revolver", "Revolver"),
             desc=[("Assemble-le à partir de pièces taillées au plan « pièces spécialisées ». Les douilles et les "
                    "balles se fabriquent aussi à l'établi.",
                    "Assemble it from parts carved with the specialized parts blueprint. Casings and bullets are made "
                    "at the workbench too."),
                   ("Il se personnalise avec des améliorations et des shaders.",
                    "It can be customized with upgrades and shaders.")],
             tasks=[("item", "immersiveengineering:revolver")],
             deps=["etabli", "acier"],
             optional=True),
    ],
)
