"""Onglet Mekanism (avec Mekanism Generators et Mekanism Tools)."""

CHAPTER = dict(
    id="mekanism",
    group="tech",
    title=("Mekanism", "Mekanism"),
    subtitle=("De l'osmium à la fusion, en passant par la MekaSuit", "From osmium to fusion, by way of the MekaSuit"),
    icon="mekanism:metallurgic_infuser",
    quests=[
        # ---------------------------------------------------------------- tronc : le minerai
        dict(key="osmium", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le métal bleu", "The Blue Metal"),
             desc=[("Tout Mekanism repose sur l'&bosmium&r. Son minerai se trouve dans l'Overworld, à peu près à toutes "
                    "les profondeurs, souvent en grosses veines.",
                    "All of Mekanism rests on &bosmium&r. Its ore is found in the Overworld, at almost any depth, often "
                    "in large veins."),
                   ("Fais-en une bonne réserve : il entre dans l'infuseur, les circuits, les améliorations et le "
                    "compresseur. Si tu en manques, une poule d'osmium au poulailler fera le travail à ta place.",
                    "Stock up: it goes into the infuser, circuits, upgrades and the compressor. If you run short, an "
                    "osmium chicken in the roost will do the work for you.")],
             tasks=[("item", "mekanism:ingot_osmium", 16)],
             rewards=[("xp", 50), ("item", "mekanism:ingot_osmium", 8)]),
        dict(key="paxel", x=0, y=2,
             title=("Trois outils en un", "Three Tools in One"),
             desc=[("Mekanism Tools ajoute la &6pioche-hache-pelle&r (paxel) : un seul outil qui mine pierre, bois et "
                    "terre. Celle en osmium est un bon compromis au début.",
                    "Mekanism Tools adds the &6paxel&r: a single tool that mines stone, wood and dirt. The osmium one "
                    "is a good early compromise."),
                   ("Elle se fabrique à partir de la hache, de la pioche et de la pelle du même matériau. Plus tard, "
                    "les versions en obsidienne raffinée sont parmi les meilleures du mod.",
                    "It is crafted from the axe, pickaxe and shovel of the same material. Later, the refined obsidian "
                    "versions are among the best in the mod.")],
             tasks=[("item", "mekanismtools:osmium_paxel")],
             deps=["osmium"], optional=True),
        dict(key="infuseur", x=2, y=0, shape="gear", size=1.5,
             title=("L'infuseur métallurgique", "The Metallurgic Infuser"),
             desc=[("La première machine, et la plus importante. Elle « infuse » un objet avec une matière : du "
                    "carbone (charbon), de la redstone, du diamant, de l'obsidienne raffinée…",
                    "The first machine, and the most important. It \"infuses\" an item with a material: carbon (coal), "
                    "redstone, diamond, refined obsidian…"),
                   ("Elle ne demande ni circuit ni boîtier : fer, osmium, redstone et un four. Alimente-la avec "
                    "n'importe quelle énergie (FE) du pack, la filière ou un générateur à chaleur.",
                    "It needs neither circuit nor casing: iron, osmium, redstone and a furnace. Power it with any FE "
                    "source in the pack, the line or a heat generator."),
                   ("Astuce : les poudres enrichies (carbone enrichi, redstone enrichie) apportent huit fois plus de "
                    "matière que l'objet brut.",
                    "Tip: enriched materials (enriched carbon, enriched redstone) give eight times more infusion than "
                    "the raw item.")],
             tasks=[("item", "mekanism:metallurgic_infuser")],
             deps=["osmium"],
             rewards=[("xp", 100)]),
        dict(key="circuit", x=4, y=0,
             title=("Circuit de base", "Basic Control Circuit"),
             desc=[("Osmium infusé à la redstone dans l'infuseur : voici le &6circuit de contrôle de base&r. Il est "
                    "dans presque toutes les machines.",
                    "Osmium infused with redstone in the infuser: here is the &6basic control circuit&r. It is in "
                    "almost every machine."),
                   ("Garde une petite pile d'avance, tu vas en consommer beaucoup.",
                    "Keep a small stack in advance, you will burn through a lot of them.")],
             tasks=[("item", "mekanism:basic_control_circuit", 4)],
             deps=["infuseur"]),
        dict(key="acier_mek", x=4, y=-2,
             title=("L'acier de Mekanism", "Mekanism Steel"),
             desc=[("Infuse du fer avec du carbone pour obtenir du fer enrichi, puis encore une fois pour avoir de la "
                    "poudre d'acier, à cuire au four.",
                    "Infuse iron with carbon to get enriched iron, then once more to get steel dust, to be smelted."),
                   ("Cet acier-là sert aux câbles, tuyaux, réservoirs et outils. À ne pas confondre avec l'&6acier "
                    "cémenté&r de la filière, qui, lui, entre dans le boîtier d'acier.",
                    "This steel goes into cables, pipes, tanks and tools. Don't confuse it with the &6carburized "
                    "steel&r from the line, which is what the steel casing needs.")],
             tasks=[("item", "mekanism:ingot_steel", 8)],
             deps=["infuseur"]),
        dict(key="alliage_infuse", x=4, y=2,
             title=("Alliage infusé", "Infused Alloy"),
             desc=[("Du cuivre infusé à la redstone donne l'&6alliage infusé&r, le premier des alliages du mod "
                    "(infusé, renforcé, atomique).",
                    "Copper infused with redstone gives &6infused alloy&r, the first of the mod's alloys (infused, "
                    "reinforced, atomic)."),
                   ("Il sert aux améliorations, aux transmetteurs de niveau avancé et aux circuits avancés.",
                    "It is used for upgrades, advanced-tier transmitters and advanced circuits.")],
             tasks=[("item", "mekanism:alloy_infused", 4)],
             deps=["infuseur"]),
        dict(key="configurateur", x=2, y=2,
             title=("Le configurateur", "The Configurator"),
             desc=[("L'outil à tout faire : il change les faces d'entrée et de sortie des machines, tourne les blocs "
                    "et vide les réservoirs.",
                    "The do-it-all tool: it changes the input and output sides of machines, rotates blocks and empties "
                    "tanks."),
                   ("Shift + clic droit dans le vide pour changer de mode. Le mode « configurer » sur une face "
                    "affiche sa couleur : elle doit correspondre à celle de l'onglet dans l'interface de la machine.",
                    "Shift + right-click in the air to change mode. \"Configurate\" mode on a side shows its color: it "
                    "must match the tab color in the machine's interface.")],
             tasks=[("item", "mekanism:configurator")],
             deps=["acier_mek"]),
        dict(key="boitier", x=6, y=0, shape="diamond", size=1.5,
             title=("Le boîtier d'acier", "The Steel Casing"),
             desc=[("Le cœur de toutes les machines de Mekanism. &cDans ce pack, sa recette change&r : lingots "
                    "d'&6acier cémenté&r, verre et un &6module électrique&r de la filière.",
                    "The heart of every Mekanism machine. &cIn this pack its recipe changes&r: &6carburized steel&r "
                    "ingots, glass and an &6Electrical Module&r from the line."),
                   ("Le module électrique sort de l'atelier électromécanique, au chapitre 3 de « La filière ». Pas "
                    "de raccourci : avance la filière en parallèle.",
                    "The Electrical Module comes out of the Electromechanical Workshop, chapter 3 of \"The Line\". No "
                    "shortcut: push the line forward alongside."),
                   ("Fabrique-en plusieurs d'un coup, chaque machine en consomme un.",
                    "Make several at once, every machine uses one.")],
             tasks=[("item", "mekanism:steel_casing", 2)],
             deps=["circuit", "acier_mek"],
             rewards=[("xp", 150)]),
        dict(key="enrichissement", x=8, y=0, shape="hexagon", size=1.5,
             title=("×2 : la chambre d'enrichissement", "×2: The Enrichment Chamber"),
             desc=[("Premier palier de traitement du minerai : un minerai brut donne &adeux&r poudres, à cuire "
                    "ensuite.",
                    "First ore processing tier: one raw ore gives &atwo&r dusts, to be smelted afterwards."),
                   ("Elle fait aussi le carbone enrichi, la redstone enrichie et le diamant enrichi pour l'infuseur. "
                    "Branche sa sortie directement sur un four électrique pour gagner du temps.",
                    "It also makes enriched carbon, redstone and diamond for the infuser. Pipe its output straight "
                    "into an energized smelter to save time.")],
             tasks=[("item", "mekanism:enrichment_chamber")],
             deps=["boitier"],
             rewards=[("xp", 100)]),
        dict(key="broyeur", x=8, y=-2,
             title=("Le broyeur", "The Crusher"),
             desc=[("Il réduit les lingots en poudre, et surtout les amas et éclats des paliers suivants en poudre "
                    "sale.",
                    "It grinds ingots into dust, and above all the clumps and shards of the next tiers into dirty "
                    "dust."),
                   ("Tu en auras besoin dès le palier ×3 : prépare-le maintenant.",
                    "You will need it from the ×3 tier on: build it now.")],
             tasks=[("item", "mekanism:crusher")],
             deps=["boitier"]),
        dict(key="separateur", x=10, y=-2,
             title=("Séparateur électrolytique", "Electrolytic Separator"),
             desc=[("Il casse l'eau en &ahydrogène&r et &aoxygène&r. L'oxygène nourrit la chambre de purification, "
                    "l'hydrogène peut brûler dans un générateur à gaz ou partir en chlorure d'hydrogène.",
                    "It splits water into &ahydrogen&r and &aoxygen&r. Oxygen feeds the purification chamber, "
                    "hydrogen can burn in a gas-burning generator or become hydrogen chloride."),
                   ("Pompe l'eau avec une pompe électrique ou un tuyau depuis une source infinie. Pense à vider ou "
                    "brûler le gaz que tu n'utilises pas, sinon la machine s'arrête.",
                    "Feed it water with an electric pump or a pipe from an infinite source. Remember to dump or burn "
                    "the gas you don't use, or the machine stops."),
                   ("Avec de la saumure, il donne du chlore et du sodium.",
                    "With brine, it gives chlorine and sodium.")],
             tasks=[("item", "mekanism:electrolytic_separator")],
             deps=["circuit", "alliage_infuse"]),
        dict(key="purification", x=10, y=0, shape="hexagon", size=1.5,
             title=("×3 : la chambre de purification", "×3: The Purification Chamber"),
             desc=[("Minerai + oxygène = trois &6amas&r. Amas au broyeur, poudre sale à la chambre d'enrichissement, "
                    "poudre au four.",
                    "Ore + oxygen = three &6clumps&r. Clumps to the crusher, dirty dust to the enrichment chamber, dust "
                    "to the smelter."),
                   ("Elle se fabrique à partir d'une chambre d'enrichissement et d'un circuit avancé. Branche le "
                    "séparateur sur elle avec un tube pressurisé.",
                    "It is crafted from an enrichment chamber and an advanced circuit. Connect the separator to it "
                    "with a pressurized tube.")],
             tasks=[("item", "mekanism:purification_chamber")],
             deps=["enrichissement", "separateur", "circuit_avance", "broyeur"],
             rewards=[("xp", 150)]),
        dict(key="infuseur_chimique", x=12, y=-2,
             title=("Infuseur chimique", "Chemical Infuser"),
             desc=[("Il mélange deux gaz. Hydrogène + chlore donne le &achlorure d'hydrogène&r du palier ×4.",
                    "It mixes two gases. Hydrogen + chlorine gives the &ahydrogen chloride&r of the ×4 tier."),
                   ("Le chlore vient de la saumure passée au séparateur ; la saumure, du sel au oxydateur chimique ou "
                    "de l'usine d'évaporation thermique.",
                    "Chlorine comes from brine in the separator; brine comes from salt in the chemical oxidizer or "
                    "from the thermal evaporation plant.")],
             tasks=[("item", "mekanism:chemical_infuser")],
             deps=["separateur"]),
        dict(key="injection", x=12, y=0, shape="hexagon", size=1.5,
             title=("×4 : la chambre d'injection", "×4: The Injection Chamber"),
             desc=[("Minerai + chlorure d'hydrogène = quatre &6éclats&r. Éclats à la chambre de purification "
                    "(amas), puis la suite du palier ×3.",
                    "Ore + hydrogen chloride = four &6shards&r. Shards to the purification chamber (clumps), then the "
                    "rest of the ×3 chain."),
                   ("Fabriquée à partir d'une chambre de purification et d'un circuit d'élite. C'est le moment de "
                    "construire une vraie ligne avec des transporteurs plutôt que de tout porter à la main.",
                    "Crafted from a purification chamber and an elite circuit. Time to build a real line with "
                    "transporters instead of carrying everything by hand.")],
             tasks=[("item", "mekanism:chemical_injection_chamber")],
             deps=["purification", "infuseur_chimique", "circuit_elite"],
             rewards=[("xp", 200)]),
        dict(key="oxydateur", x=14, y=-2,
             title=("Oxydateur chimique", "Chemical Oxidizer"),
             desc=[("Il transforme un solide en gaz : soufre en dioxyde de soufre, sel en saumure, poudre de "
                    "lithium en lithium…",
                    "It turns a solid into a gas: sulfur into sulfur dioxide, salt into brine, lithium dust into "
                    "lithium…"),
                   ("Pour l'&aacide sulfurique&r du palier ×5 : dioxyde de soufre + oxygène à l'infuseur chimique, "
                    "puis trioxyde de soufre + vapeur d'eau.",
                    "For the &asulfuric acid&r of the ×5 tier: sulfur dioxide + oxygen in the chemical infuser, then "
                    "sulfur trioxide + water vapor.")],
             tasks=[("item", "mekanism:chemical_oxidizer")],
             deps=["infuseur_chimique", "reservoir"]),
        dict(key="dissolution", x=14, y=0, shape="hexagon", size=1.5,
             title=("×5 : la chambre de dissolution", "×5: The Dissolution Chamber"),
             desc=[("Le palier final. Le minerai fond dans l'acide sulfurique et devient une &6boue&r (slurry) sale.",
                    "The final tier. The ore melts in sulfuric acid and becomes a dirty &6slurry&r."),
                   ("Elle demande un circuit ultime et de l'obsidienne raffinée : c'est un objectif de milieu de "
                    "partie, pas une urgence.",
                    "It needs an ultimate circuit and refined obsidian: it's a mid-game goal, not an emergency.")],
             tasks=[("item", "mekanism:chemical_dissolution_chamber")],
             deps=["injection", "oxydateur", "circuit_ultime"],
             rewards=[("xp", 200)]),
        dict(key="laveur", x=16, y=0,
             title=("Laveur chimique", "Chemical Washer"),
             desc=[("Il rince la boue sale à l'eau pour obtenir une boue propre.",
                    "It rinses the dirty slurry with water to get clean slurry."),
                   ("Il boit énormément d'eau : branche-le sur une pompe ou un réservoir dynamique, pas sur un seau.",
                    "It drinks a lot of water: connect it to a pump or a dynamic tank, not a bucket.")],
             tasks=[("item", "mekanism:chemical_washer")],
             deps=["dissolution"]),
        dict(key="cristalliseur", x=18, y=0, shape="hexagon", size=1.5,
             title=("Cinq lingots par minerai", "Five Ingots per Ore"),
             desc=[("Le &6cristalliseur chimique&r durcit la boue propre en cristaux. Cristaux → injection (éclats) "
                    "→ purification (amas) → broyeur → enrichissement → four.",
                    "The &6chemical crystallizer&r hardens clean slurry into crystals. Crystals → injection (shards) "
                    "→ purification (clumps) → crusher → enrichment → smelter."),
                   ("La chaîne complète est longue : construis-la une fois, proprement, avec des usines et des "
                    "transporteurs, et tous tes minerais rapporteront ×5.",
                    "The full chain is long: build it once, cleanly, with factories and transporters, and all your "
                    "ores will yield ×5.")],
             tasks=[("item", "mekanism:chemical_crystallizer"), ("item", "mekanism:crystal_iron")],
             deps=["laveur"],
             rewards=[("xp", 300)]),
        # ---------------------------------------------------------------- circuits et alliages
        dict(key="circuit_avance", x=6, y=2,
             title=("Circuit avancé", "Advanced Control Circuit"),
             desc=[("Un circuit de base et de l'alliage infusé, et te voilà au palier avancé.",
                    "A basic circuit and infused alloy, and you reach the advanced tier."),
                   ("Il ouvre la chambre de purification, le compresseur à osmium et les installateurs de niveau "
                    "avancé.",
                    "It unlocks the purification chamber, the osmium compressor and advanced tier installers.")],
             tasks=[("item", "mekanism:advanced_control_circuit", 2)],
             deps=["alliage_infuse", "circuit"]),
        dict(key="alliage_renforce", x=8, y=2,
             title=("Alliage renforcé", "Reinforced Alloy"),
             desc=[("De l'alliage infusé infusé au diamant (le diamant enrichi rend l'opération bien moins chère).",
                    "Infused alloy infused with diamond (enriched diamond makes it much cheaper)."),
                   ("Il sert au palier élite : circuits, câbles et usines.",
                    "It is used for the elite tier: circuits, cables and factories.")],
             tasks=[("item", "mekanism:alloy_reinforced", 4)],
             deps=["circuit_avance"]),
        dict(key="circuit_elite", x=10, y=2,
             title=("Circuit d'élite", "Elite Control Circuit"),
             desc=[("Circuit avancé + alliage renforcé. C'est lui qui débloque la chambre d'injection et "
                    "l'activateur à neutrons solaires.",
                    "Advanced circuit + reinforced alloy. It unlocks the injection chamber and the solar neutron "
                    "activator.")],
             tasks=[("item", "mekanism:elite_control_circuit", 2)],
             deps=["alliage_renforce"]),
        dict(key="obsidienne", x=12, y=2,
             title=("Obsidienne raffinée", "Refined Obsidian"),
             desc=[("Poudre d'obsidienne infusée au diamant, puis passée au &6compresseur à osmium&r : tu obtiens le "
                    "lingot le plus solide du mod.",
                    "Obsidian dust infused with diamond, then run through the &6osmium compressor&r: you get the "
                    "toughest ingot in the mod."),
                   ("Il entre dans les machines chimiques du palier ×5, le désintégrateur atomique et le Robit.",
                    "It goes into the ×5 chemical machines, the atomic disassembler and the Robit.")],
             tasks=[("item", "mekanism:ingot_refined_obsidian", 4)],
             deps=["alliage_renforce"]),
        dict(key="alliage_atomique", x=14, y=2,
             title=("Alliage atomique", "Atomic Alloy"),
             desc=[("Alliage renforcé infusé à l'obsidienne raffinée. C'est le dernier alliage courant du mod.",
                    "Reinforced alloy infused with refined obsidian. It's the last common alloy in the mod."),
                   ("On en met dans le noyau de téléportation, le Robit, le mineur numérique et tout le matériel de "
                    "niveau ultime.",
                    "It goes into the teleportation core, the Robit, the digital miner and all ultimate-tier gear.")],
             tasks=[("item", "mekanism:alloy_atomic", 4)],
             deps=["circuit_elite", "obsidienne"]),
        dict(key="circuit_ultime", x=16, y=2, shape="diamond",
             title=("Circuit ultime", "Ultimate Control Circuit"),
             desc=[("Circuit d'élite + alliage atomique. Le sésame pour la fin de partie : chambre de dissolution, "
                    "centrifugeuse, MekaSuit.",
                    "Elite circuit + atomic alloy. The key to the late game: dissolution chamber, centrifuge, "
                    "MekaSuit."),
                   ("Automatise sa production tôt, la fin du mod en dévore.",
                    "Automate it early, the end of the mod eats them up.")],
             tasks=[("item", "mekanism:ultimate_control_circuit", 2)],
             deps=["alliage_atomique"],
             rewards=[("xp", 200)]),
        # ---------------------------------------------------------------- transport
        dict(key="cable", x=6, y=4,
             title=("Câble universel", "Universal Cable"),
             desc=[("Transporte l'énergie (FE) de n'importe quel mod. Acier et redstone.",
                    "Carries power (FE) from any mod. Steel and redstone."),
                   ("Chaque niveau (avancé, élite, ultime) multiplie le débit : améliore un câble existant en le "
                    "recraftant avec l'alliage du niveau suivant.",
                    "Each tier (advanced, elite, ultimate) multiplies throughput: upgrade a cable by recrafting it "
                    "with the next tier's alloy.")],
             tasks=[("item", "mekanism:basic_universal_cable", 16)],
             deps=["acier_mek"]),
        dict(key="transporteur", x=8, y=4,
             title=("Transporteur logistique", "Logistical Transporter"),
             desc=[("Le tuyau à objets de Mekanism. Les objets voyagent visiblement et vont vers la destination "
                    "libre la plus proche.",
                    "Mekanism's item pipe. Items travel visibly and go to the nearest free destination."),
                   ("Clic droit avec le configurateur pour le peindre : une couleur limite les destinations. Le "
                    "&6trieur logistique&r tire les objets d'un coffre selon des filtres.",
                    "Right-click with the configurator to paint it: a color limits the destinations. The &6logistical "
                    "sorter&r pulls items out of a chest according to filters.")],
             tasks=[("item", "mekanism:basic_logistical_transporter", 8)],
             deps=["cable"]),
        dict(key="tuyau", x=10, y=4,
             title=("Tuyau mécanique", "Mechanical Pipe"),
             desc=[("Pour les liquides : eau, lave, saumure, éthylène liquide…",
                    "For liquids: water, lava, brine, liquid ethylene…"),
                   ("Un tuyau ne tire rien tout seul d'un réservoir passif : la machine doit pousser, ou mets la face "
                    "en mode « tirer » avec le configurateur.",
                    "A pipe doesn't pull from a passive tank on its own: the machine has to push, or set the side to "
                    "\"pull\" with the configurator.")],
             tasks=[("item", "mekanism:basic_mechanical_pipe", 8)],
             deps=["transporteur"]),
        dict(key="tube", x=12, y=4,
             title=("Tube pressurisé", "Pressurized Tube"),
             desc=[("Pour les gaz et autres produits chimiques de Mekanism : oxygène, hydrogène, chlore, boues…",
                    "For Mekanism's gases and other chemicals: oxygen, hydrogen, chlorine, slurries…"),
                   ("Un tube ne transporte qu'une substance à la fois : sépare bien tes lignes, sinon tout se bloque.",
                    "A tube carries only one substance at a time: keep your lines apart, or everything jams.")],
             tasks=[("item", "mekanism:basic_pressurized_tube", 8)],
             deps=["tuyau"]),
        dict(key="desintegrateur", x=14, y=4,
             title=("Désintégrateur atomique", "Atomic Disassembler"),
             desc=[("Un outil électrique qui mine tout, coupe tout et peut miner des veines entières selon son mode.",
                    "A powered tool that mines everything, cuts everything and can vein-mine depending on its mode."),
                   ("Recharge-le dans un cube d'énergie ou sur un chargeur. Il sert plus tard à fabriquer le Meka-Tool.",
                    "Recharge it in an energy cube or on a chargepad. Later it's used to craft the Meka-Tool.")],
             tasks=[("item", "mekanism:atomic_disassembler")],
             deps=["alliage_atomique"], optional=True),
        dict(key="jetpack", x=4, y=4,
             title=("Jetpack", "Jetpack"),
             desc=[("Il vole à l'&ahydrogène&r : remplis-le dans un réservoir chimique ou à la sortie du séparateur.",
                    "It flies on &ahydrogen&r: fill it in a chemical tank or at the separator's output."),
                   ("Trois modes : normal, vol stationnaire et désactivé. Le mode stationnaire est parfait pour "
                    "construire en hauteur.",
                    "Three modes: normal, hover and off. Hover mode is perfect for building high up.")],
             tasks=[("item", "mekanism:jetpack")],
             deps=["acier_mek"], optional=True),
        # ---------------------------------------------------------------- usines et stockage
        dict(key="cube", x=6, y=6,
             title=("Cube d'énergie", "Energy Cube"),
             desc=[("Une batterie simple, avec des faces d'entrée et de sortie réglables. Elle recharge aussi les "
                    "outils posés dans ses emplacements.",
                    "A simple battery with configurable input and output sides. It also charges tools placed in its "
                    "slots."),
                   ("Comme les câbles, on la fait monter de niveau avec l'alliage suivant.",
                    "Like cables, you upgrade it with the next alloy.")],
             tasks=[("item", "mekanism:basic_energy_cube")],
             deps=["cable"]),
        dict(key="installateur", x=8, y=6,
             title=("Installateur de niveau", "Tier Installer"),
             desc=[("Clic droit sur une machine posée (four, chambre d'enrichissement, broyeur…) pour la changer en "
                    "&6usine&r, qui traite plusieurs objets à la fois.",
                    "Right-click a placed machine (smelter, enrichment chamber, crusher…) to turn it into a "
                    "&6factory&r, which processes several items at once."),
                   ("Basique (3 emplacements), avancé (5), élite (7), ultime (9) : chaque installateur se pose sur "
                    "l'usine du niveau juste en dessous.",
                    "Basic (3 slots), advanced (5), elite (7), ultimate (9): each installer goes on the factory of the "
                    "tier just below.")],
             tasks=[("item", "mekanism:basic_tier_installer")],
             deps=["enrichissement", "cube"]),
        dict(key="usine", x=10, y=6, shape="square",
             title=("Ma première usine", "My First Factory"),
             desc=[("Une usine de cuisson basique : trois fours en un seul bloc, qui partagent l'énergie et les "
                    "améliorations.",
                    "A basic smelting factory: three smelters in a single block, sharing power and upgrades."),
                   ("Active le tri automatique dans son interface : elle répartira toute seule les objets entre ses "
                    "emplacements.",
                    "Turn on auto-sort in its interface: it will spread items across its slots by itself.")],
             tasks=[("item", "mekanism:basic_smelting_factory")],
             deps=["installateur"]),
        dict(key="vitesse", x=12, y=6,
             title=("Améliorations", "Upgrades"),
             desc=[("L'&6amélioration de vitesse&r accélère une machine, celle d'&6énergie&r réduit sa consommation. "
                    "On en met jusqu'à 8 de chaque.",
                    "The &6speed upgrade&r speeds up a machine, the &6energy upgrade&r cuts its consumption. Up to 8 "
                    "of each."),
                   ("La vitesse fait grimper la consommation très vite : mets toujours quelques améliorations "
                    "d'énergie à côté.",
                    "Speed makes power use climb very fast: always add a few energy upgrades alongside.")],
             tasks=[("item", "mekanism:upgrade_speed", 2), ("item", "mekanism:upgrade_energy", 2)],
             deps=["usine"]),
        dict(key="reservoir", x=14, y=6,
             title=("Réservoir dynamique", "Dynamic Tank"),
             desc=[("Un multibloc creux (de 3×3×3 à 18×18×18) qui stocke un liquide ou un gaz en énorme quantité. "
                    "Ajoute une vanne dynamique pour brancher des tuyaux.",
                    "A hollow multiblock (from 3×3×3 to 18×18×18) that stores a huge amount of one liquid or gas. Add "
                    "a dynamic valve to connect pipes."),
                   ("Idéal comme réserve d'eau pour le laveur et le séparateur. Un bloc de réservoir entre aussi dans "
                    "la recette de l'oxydateur chimique et de la chambre de réaction sous pression.",
                    "Ideal as a water reserve for the washer and the separator. A tank block is also part of the "
                    "chemical oxidizer and pressurized reaction chamber recipes.")],
             tasks=[("item", "mekanism:dynamic_tank", 26), ("item", "mekanism:dynamic_valve")],
             deps=["tuyau"]),
        dict(key="induction", x=6, y=8, shape="octagon",
             title=("La matrice d'induction", "The Induction Matrix"),
             desc=[("Le grand stockage d'énergie de Mekanism : un multibloc de boîtiers d'induction, avec des ports, "
                    "rempli de &6cellules&r (capacité) et de &6fournisseurs&r (débit).",
                    "Mekanism's big energy storage: a multiblock of induction casings, with ports, filled with "
                    "&6cells&r (capacity) and &6providers&r (throughput)."),
                   ("Le cadre extérieur peut être en verre structurel pour voir dedans. Un port se règle en entrée "
                    "ou en sortie avec le configurateur.",
                    "The outer frame can use structural glass so you can see inside. A port is set to input or output "
                    "with the configurator.")],
             tasks=[("item", "mekanism:induction_casing", 8), ("item", "mekanism:induction_port", 2),
                    ("item", "mekanism:basic_induction_cell"), ("item", "mekanism:basic_induction_provider")],
             deps=["cube"],
             rewards=[("xp", 150)]),
        # ---------------------------------------------------------------- mineur numérique
        dict(key="robit", x=16, y=4,
             title=("Le Robit", "The Robit"),
             desc=[("Un petit robot de compagnie qui te suit, ramasse les objets et sait faire fondre ou fabriquer "
                    "des choses pour toi.",
                    "A little companion robot that follows you, picks up items and can smelt or craft for you."),
                   ("Il sert surtout d'ingrédient au mineur numérique. Recharge-le sur un chargeur quand sa batterie "
                    "baisse.",
                    "Mostly it's an ingredient for the digital miner. Recharge it on a chargepad when its battery "
                    "runs low.")],
             tasks=[("item", "mekanism:robit")],
             deps=["alliage_atomique"]),
        dict(key="mineur", x=18, y=4, shape="gear", size=1.5,
             title=("Le mineur numérique", "The Digital Miner"),
             desc=[("Il creuse un rayon autour de lui, ne garde que les blocs filtrés et remplace le vide par ce que "
                    "tu veux. Un filtre sur le tag des minerais suffit pour vider une zone entière de ses minerais.",
                    "It digs a radius around itself, keeps only filtered blocks and can replace them with what you "
                    "want. One filter on the ores tag is enough to strip a whole area of its ores."),
                   ("Il consomme beaucoup : ajoute des améliorations d'énergie et pose un coffre sur sa face de "
                    "sortie. Il doit rester chargé, donc garde le chunk actif.",
                    "It is power hungry: add energy upgrades and put a chest on its output side. It must stay "
                    "loaded, so keep the chunk active.")],
             tasks=[("item", "mekanism:digital_miner")],
             deps=["robit"],
             rewards=[("xp", 300)]),
        # ---------------------------------------------------------------- générateurs
        dict(key="chaleur", x=2, y=-4,
             title=("Générateur à chaleur", "Heat Generator"),
             desc=[("Le générateur de départ de Mekanism Generators : il brûle du combustible solide, ou mieux, de la "
                    "lave qu'il reçoit par tuyau.",
                    "The starter generator of Mekanism Generators: it burns solid fuel, or better, lava piped in."),
                   ("Il produit aussi un peu de chaleur passive s'il touche de la lave dans le monde.",
                    "It also makes a little passive heat if it touches lava in the world.")],
             tasks=[("item", "mekanismgenerators:heat_generator")],
             deps=["infuseur"]),
        dict(key="solaire", x=4, y=-4,
             title=("Générateur solaire", "Solar Generator"),
             desc=[("Gratuit, silencieux, mais seulement le jour, à ciel ouvert, et rien les jours de pluie.",
                    "Free and silent, but only by day, under open sky, and nothing when it rains."),
                   ("Le générateur solaire avancé, plus gros, produit nettement plus : un bon complément pour une "
                    "base qui dort la nuit.",
                    "The bigger advanced solar generator produces much more: a good supplement for a base that sleeps "
                    "at night.")],
             tasks=[("item", "mekanismgenerators:solar_generator", 2)],
             deps=["chaleur"]),
        dict(key="eolienne", x=6, y=-4,
             title=("L'éolienne", "The Wind Generator"),
             desc=[("Plus elle est haute, plus elle produit : place-la le plus haut possible, ciel dégagé au-dessus.",
                    "The higher it is, the more it produces: place it as high as you can, clear sky above."),
                   ("Elle tourne jour et nuit. Plusieurs éoliennes en altitude "
                    "suffisent à faire tourner une petite ligne de minerai.",
                    "It runs day and night. A few wind generators up high are enough "
                    "for a small ore line.")],
             tasks=[("item", "mekanismgenerators:wind_generator", 2)],
             deps=["solaire"]),
        # ---------------------------------------------------------------- nucléaire
        dict(key="evaporation", x=8, y=-4,
             title=("Usine d'évaporation thermique", "Thermal Evaporation Plant"),
             desc=[("Un multibloc (4 de côté, jusqu'à 18 de haut) qui transforme l'eau en &asaumure&r, puis la saumure "
                    "en &alithium&r. Pas d'énergie : il lui faut de la chaleur (soleil, résistances chauffantes).",
                    "A multiblock (4 wide, up to 18 tall) that turns water into &abrine&r, then brine into "
                    "&alithium&r. No power: it needs heat (sunlight, resistive heaters)."),
                   ("Le lithium servira à fabriquer le tritium de la fusion. Plus la tour est haute, plus elle va vite.",
                    "Lithium will be used to make tritium for fusion. The taller the tower, the faster it goes.")],
             tasks=[("item", "mekanism:thermal_evaporation_controller"),
                    ("item", "mekanism:thermal_evaporation_block", 16)],
             deps=["boitier", "circuit_avance"]),
        dict(key="hdpe", x=6, y=-6,
             title=("Plastique HDPE", "HDPE Plastic"),
             desc=[("Le &6substrat&r (issu de l'éthylène) donne, dans la chambre de réaction sous pression, des "
                    "pastilles de PEHD. L'enrichissement les presse en feuilles.",
                    "&6Substrate&r (from ethylene) gives HDPE pellets in the pressurized reaction chamber. Enrichment "
                    "presses them into sheets."),
                   ("Les feuilles entrent dans la MekaSuit, les modules et le SPS : lance la production tôt.",
                    "Sheets go into the MekaSuit, modules and the SPS: start production early.")],
             tasks=[("item", "mekanism:hdpe_sheet", 8)],
             deps=["separateur"]),
        dict(key="hazmat", x=10, y=-4,
             title=("Tenue anti-radiations", "Hazmat Suit"),
             desc=[("Avant de toucher à l'uranium, habille-toi. Les fuites radioactives empoisonnent les gens et la "
                    "zone autour, pour longtemps.",
                    "Before touching uranium, suit up. Radioactive leaks poison people and the surrounding area for a "
                    "long time."),
                   ("Garde un &6compteur Geiger&r sous la main, et ne casse jamais un réservoir qui contient des "
                    "déchets nucléaires.",
                    "Keep a &6Geiger counter&r handy, and never break a tank holding nuclear waste.")],
             tasks=[("item", "mekanism:hazmat_mask"), ("item", "mekanism:hazmat_gown"),
                    ("item", "mekanism:hazmat_pants"), ("item", "mekanism:hazmat_boots")],
             deps=["evaporation"],
             rewards=[("xp", 50), ("item", "mekanism:geiger_counter")]),
        dict(key="centrifugeuse", x=12, y=-4,
             title=("Centrifugeuse isotopique", "Isotopic Centrifuge"),
             desc=[("Uranium → gâteau jaune (enrichissement) → oxyde d'uranium (oxydateur) → hexafluorure d'uranium "
                    "(avec de l'acide fluorhydrique) → &acombustible fissile&r dans la centrifugeuse.",
                    "Uranium → yellow cake (enrichment) → uranium oxide (oxidizer) → uranium hexafluoride (with "
                    "hydrofluoric acid) → &afissile fuel&r in the centrifuge."),
                   ("Elle sert aussi plus tard à tirer du plutonium des déchets nucléaires.",
                    "Later it also pulls plutonium out of nuclear waste.")],
             tasks=[("item", "mekanism:isotopic_centrifuge")],
             deps=["hazmat", "oxydateur", "circuit_ultime"]),
        dict(key="fission", x=14, y=-4, shape="diamond", size=1.5,
             title=("Le réacteur à fission", "The Fission Reactor"),
             desc=[("Un multibloc de boîtiers, de verre de réacteur, de ports, d'&6assemblages de combustible&r et de "
                    "&6barres de contrôle&r. Il chauffe de l'eau (ou du sodium) en vapeur.",
                    "A multiblock of casings, reactor glass, ports, &6fuel assemblies&r and &6control rods&r. It heats "
                    "water (or sodium) into steam."),
                   ("&cRègle d'or&r : commence avec un débit de combustible minuscule, assure le refroidissement et la "
                    "sortie des déchets, et ajoute un adaptateur logique qui coupe tout si la température monte. Un "
                    "réacteur qui fond détruit la zone et la contamine.",
                    "&cGolden rule&r: start with a tiny burn rate, secure cooling and waste output, and add a logic "
                    "adapter that shuts everything down if the temperature rises. A meltdown wrecks the area and "
                    "contaminates it.")],
             tasks=[("item", "mekanismgenerators:fission_reactor_casing", 16),
                    ("item", "mekanismgenerators:fission_fuel_assembly"),
                    ("item", "mekanismgenerators:control_rod_assembly")],
             deps=["centrifugeuse"],
             rewards=[("xp", 300)]),
        dict(key="turbine", x=16, y=-4, shape="gear",
             title=("La turbine industrielle", "The Industrial Turbine"),
             desc=[("Elle change la vapeur du réacteur en énormément d'énergie. Rotor et pales au centre, complexe "
                    "rotatif, bobines électromagnétiques et condenseurs au-dessus.",
                    "It turns the reactor's steam into huge amounts of power. Rotor and blades in the middle, "
                    "rotational complex, electromagnetic coils and condensers on top."),
                   ("Les condenseurs renvoient de l'eau : reboucle-la vers le réacteur et le circuit se suffit à lui-même.",
                    "The condensers give back water: loop it to the reactor and the circuit feeds itself.")],
             tasks=[("item", "mekanismgenerators:turbine_casing", 16), ("item", "mekanismgenerators:turbine_rotor", 2),
                    ("item", "mekanismgenerators:turbine_blade", 4), ("item", "mekanismgenerators:rotational_complex")],
             deps=["fission"],
             rewards=[("xp", 200)]),
        dict(key="activateur", x=12, y=-6,
             title=("Activateur à neutrons solaires", "Solar Neutron Activator"),
             desc=[("Il bombarde un gaz de neutrons du soleil : lithium → &atritium&r, déchets nucléaires → "
                    "&apolonium&r.",
                    "It bombards a gas with solar neutrons: lithium → &atritium&r, nuclear waste → &apolonium&r."),
                   ("Il ne marche que de jour, ciel dégagé : construis-en plusieurs. Le polonium, mis en pastilles "
                    "dans la chambre de réaction, sert à la MekaSuit et au SPS.",
                    "It only works by day under clear sky: build several. Polonium, turned into pellets in the "
                    "reaction chamber, goes into the MekaSuit and the SPS.")],
             tasks=[("item", "mekanism:solar_neutron_activator")],
             deps=["evaporation", "circuit_elite"]),
        dict(key="sps", x=16, y=-6, shape="pentagon",
             title=("Le SPS et l'antimatière", "The SPS and Antimatter"),
             desc=[("Le &6SPS&r (supercritical phase shifter) est un cube de 5×5×5 qui transforme du polonium en "
                    "&dantimatière&r. Il demande des quantités folles d'énergie.",
                    "The &6SPS&r (supercritical phase shifter) is a 5×5×5 cube that turns polonium into "
                    "&dantimatter&r. It demands insane amounts of power."),
                   ("Ses boîtiers se font avec des pastilles de plutonium et de polonium : il faut un réacteur à "
                    "fission qui tourne. Cristallise l'antimatière en pastilles.",
                    "Its casings need plutonium and polonium pellets: you need a running fission reactor. Crystallize "
                    "the antimatter into pellets.")],
             tasks=[("item", "mekanism:sps_casing", 8), ("item", "mekanism:pellet_antimatter")],
             deps=["turbine", "activateur", "hdpe"],
             rewards=[("xp", 300)]),
        dict(key="laser", x=18, y=-4,
             title=("Laser et amplificateur", "Laser and Amplifier"),
             desc=[("Le laser tire un rayon d'énergie ; l'&6amplificateur laser&r l'accumule et le relâche d'un coup.",
                    "The laser fires an energy beam; the &6laser amplifier&r stores it and releases it all at once."),
                   ("Il faut un gros tir pour allumer la fusion : plusieurs lasers vers un amplificateur, réglé pour "
                    "tirer quand il est plein.",
                    "Igniting fusion takes a big shot: several lasers into one amplifier, set to fire when full.")],
             tasks=[("item", "mekanism:laser", 2), ("item", "mekanism:laser_amplifier")],
             deps=["turbine"]),
        dict(key="fusion", x=20, y=-4, shape="gear", size=2,
             title=("Le réacteur à fusion", "The Fusion Reactor"),
             desc=[("Le sommet énergétique du mod. Deutérium (eau lourde au séparateur) + tritium (lithium à "
                    "l'activateur) donnent le combustible D-T.",
                    "The mod's energy peak. Deuterium (heavy water in the separator) + tritium (lithium in the "
                    "activator) give D-T fuel."),
                   ("Remplis un &6hohlraum&r de combustible, place-le dans le contrôleur, et allume avec l'amplificateur "
                    "laser à travers la matrice de focalisation. Une fois lancé, il s'auto-entretient tant qu'on le "
                    "nourrit.",
                    "Fill a &6hohlraum&r with fuel, put it in the controller, and ignite it with the laser amplifier "
                    "through the focus matrix. Once running, it sustains itself as long as you feed it.")],
             tasks=[("item", "mekanismgenerators:fusion_reactor_controller"),
                    ("item", "mekanismgenerators:fusion_reactor_frame", 16),
                    ("item", "mekanismgenerators:laser_focus_matrix"), ("item", "mekanismgenerators:hohlraum")],
             deps=["laser", "activateur"],
             rewards=[("xp", 500)]),
        # ---------------------------------------------------------------- MekaSuit
        dict(key="mekasuit", x=18, y=-8, shape="hexagon", size=1.5,
             title=("La MekaSuit", "The MekaSuit"),
             desc=[("L'armure ultime de Mekanism : chaque pièce part d'une pièce en netherite, avec feuilles de PEHD, "
                    "circuits ultimes, pastilles de polonium et une cellule d'induction.",
                    "Mekanism's ultimate armor: each piece starts from a netherite piece, with HDPE sheets, ultimate "
                    "circuits, polonium pellets and an induction cell."),
                   ("Elle fonctionne à l'énergie : sans charge, elle ne protège presque plus. Fabrique la "
                    "&6station de modification&r pour lui ajouter des modules.",
                    "It runs on power: without charge it barely protects you. Craft the &6modification station&r to "
                    "add modules to it.")],
             tasks=[("item", "mekanism:mekasuit_helmet"), ("item", "mekanism:mekasuit_bodyarmor"),
                    ("item", "mekanism:mekasuit_pants"), ("item", "mekanism:mekasuit_boots")],
             deps=["activateur", "circuit_ultime", "hdpe"],
             rewards=[("xp", 500)]),
        dict(key="modules", x=20, y=-8,
             title=("Station de modification", "Modification Station"),
             desc=[("Pose la pièce d'armure (ou le Meka-Tool) dedans et glisse les modules. Chaque module s'empile "
                    "jusqu'à un certain niveau et se règle ensuite avec la touche de configuration.",
                    "Put the armor piece (or the Meka-Tool) in and slide modules in. Each module stacks up to a "
                    "given level and is then tuned with the configuration key."),
                   ("Commence par le module d'énergie (plus de batterie) et le servo motorisé. Le module de "
                    "modulation gravitationnelle (vol libre) demande de l'antimatière et une étoile du Nether.",
                    "Start with the energy unit (more battery) and the motorized servo. The gravitational modulating "
                    "unit (free flight) needs antimatter and a nether star.")],
             tasks=[("item", "mekanism:modification_station"), ("item", "mekanism:module_energy_unit")],
             deps=["mekasuit"]),
        dict(key="vol", x=22, y=-8, shape="heart",
             title=("Voler sans ailes", "Flying Without Wings"),
             desc=[("Le module de modulation gravitationnelle donne le vol créatif à la MekaSuit, en dévorant "
                    "l'énergie.",
                    "The gravitational modulating unit gives the MekaSuit creative flight, devouring power as it "
                    "goes."),
                   ("Ajoute quelques modules d'énergie et garde de quoi te recharger à la base pour ne pas tomber "
                    "en panne en plein ciel.",
                    "Add a few energy units, and keep a way to recharge at home so you don't run dry mid-air.")],
             tasks=[("item", "mekanism:module_gravitational_modulating_unit")],
             deps=["modules", "sps"],
             rewards=[("xp", 300)]),
        dict(key="mekatool", x=20, y=-10,
             title=("Le Meka-Tool", "The Meka-Tool"),
             desc=[("Le désintégrateur atomique et le configurateur fusionnés en un outil modulaire. Avec les modules "
                    "d'excavation, de minage de veine et de téléportation, il remplace tout ton inventaire d'outils.",
                    "The atomic disassembler and the configurator merged into a modular tool. With the excavation, "
                    "vein mining and teleportation units, it replaces your whole toolbox."),
                   ("Comme la MekaSuit, il ne vaut rien sans énergie.",
                    "Like the MekaSuit, it's worthless without power.")],
             tasks=[("item", "mekanism:meka_tool")],
             deps=["modules", "desintegrateur"], optional=True),
        dict(key="circuits_filiere", x=-2, y=0, optional=True, shape="pentagon",
             title=("Des circuits à la chaîne", "Circuits by the Batch"),
             desc=[("Ajout du pack : l'&6Assembleuse de précision&r de la filière (chapitre 5) fabrique les circuits de "
                    "contrôle par deux. Une puce gravée, de l'osmium et de la redstone pour le circuit de base ; un "
                    "processeur et deux alliages (infusé, renforcé ou atomique) pour les paliers suivants.",
                    "Pack addition: the &6Precision Assembler&r of the line (chapter 5) makes control circuits two at a "
                    "time. An etched chip, osmium and redstone for the basic circuit; a processor and two alloys "
                    "(infused, reinforced or atomic) for the next tiers."),
                   ("Dans l'autre sens, le lingot d'acier cémenté devient de l'acier ordinaire au tailleur de pierre, et la "
                    "plaque de polymère une feuille de PEHD.",
                    "The other way round, a carburized steel ingot becomes ordinary steel at the stonecutter, and a "
                    "polymer sheet becomes an HDPE sheet.")],
             tasks=[("item", "mekanism:ultimate_control_circuit", 4)],
             deps=["circuit"], rewards=[("xp", 150)]),
    ],
)
