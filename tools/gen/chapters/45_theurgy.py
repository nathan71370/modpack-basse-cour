"""Onglet Theurgy : spagyrie (sel, soufre, mercure), multiplication des minerais, transmutation et logistique."""

T = "theurgy:"

CHAPTER = dict(
    id="theurgy",
    group="magie",
    title=("Theurgy", "Theurgy"),
    subtitle=("L'alchimie classique : séparer, purifier, recombiner", "Classical alchemy: separate, purify, recombine"),
    icon=T + "incubator",
    quests=[
        # --- Premiers pas -------------------------------------------------------------
        dict(key="baguette", x=0, y=0, shape="hexagon", size=1.5,
             title=("Baguette de sourcier", "Divination Rod"),
             desc=[("Du verre et des bâtons donnent une &ebaguette de sourcier&r. Accroupi + clic droit sur un bloc pour "
                    "l'accorder, puis maintiens le clic droit : elle cherche le bloc le plus proche du même type.",
                    "Glass and sticks make a &eDivination Rod&r. Sneak + right-click a block to attune it, then hold "
                    "right-click: it searches for the nearest block of that type."),
                   ("Fabrique aussi l'&6Hermetica&r (un livre et deux sables) : c'est le guide du mod, très bien fait.",
                    "Also craft &6The Hermetica&r (a book and two sand): it's the mod's guide, and a very good one.")],
             tasks=[("item", T + "divination_rod_t1")],
             rewards=[("xp", 50), ("item", "minecraft:glass", 4)]),
        dict(key="baguette_amethyste", x=-2, y=-2.5,
             title=("Chercheuse d'améthyste", "Amethyst Finder"),
             desc=[("Cette baguette est pré-accordée aux blocs d'améthyste bourgeonnante. Les baguettes avancées "
                    "demandent toutes des éclats d'améthyste : trouve une géode et fais le plein.",
                    "This rod is pre-attuned to budding amethyst. Every advanced rod needs amethyst shards: find a "
                    "geode and stock up.")],
             tasks=[("item", T + "amethyst_divination_rod")],
             deps=["baguette"]),
        dict(key="baguette_t2", x=0, y=-2.5,
             title=("Baguette améliorée", "Improved Rod"),
             desc=[("Avec de l'améthyste et une pépite d'or, la baguette tient plus longtemps et repère l'or et les "
                    "minerais de rang « rare ».",
                    "With amethyst and a gold nugget, the rod lasts longer and finds gold and other 'rare' tier ores.")],
             tasks=[("item", T + "divination_rod_t2")],
             deps=["baguette", "baguette_amethyste"]),
        dict(key="baguette_t3", x=0, y=-4.5,
             title=("Baguette de quartz", "Quartz Rod"),
             desc=[("Diamant, quartz et améthyste : cette baguette trouve les minerais précieux comme le diamant, "
                    "et s'use bien moins vite.",
                    "Diamond, quartz and amethyst: this rod finds precious ores such as diamond and wears out much "
                    "more slowly.")],
             tasks=[("item", T + "divination_rod_t3")],
             deps=["baguette_t2"]),
        dict(key="baguette_t4", x=0, y=-6.5, optional=True,
             title=("Baguette ultime", "Ultimate Rod"),
             desc=[("Le sommet des baguettes accordables : tige de blaze et débris antique. Elle détecte tous les "
                    "minerais et dure presque indéfiniment.",
                    "The top attunable rod: blaze rod and ancient debris. It detects every ore and lasts almost forever.")],
             tasks=[("item", T + "divination_rod_t4")],
             deps=["baguette_t3"]),
        dict(key="brasero", x=2, y=0,
             title=("Braseros pyromantiques", "Pyromantic Braziers"),
             desc=[("Cuivre et pierre donnent un &6brasero pyromantique&r. Il chauffe l'appareil posé dessus ; "
                    "alimente-le en charbon, bois ou charbon de bois (une trémie convient).",
                    "Copper and stone make a &6Pyromantic Brazier&r. It heats the apparatus placed on top; feed it "
                    "coal, wood or charcoal (a hopper works)."),
                   ("Il en faut quatre pour la chaîne de base : liquéfaction, calcination, distillation et incubation.",
                    "You need four for the basic chain: liquefaction, calcination, distillation and incubation.")],
             tasks=[("item", T + "pyromantic_brazier", 4)],
             deps=["baguette"]),
        dict(key="cristal_sal", x=2, y=-2.5,
             title=("Sel ammoniac", "Sal Ammoniac"),
             desc=[("Le minerai de sel ammoniac se trouve sous terre ; il donne des &bcristaux de sel ammoniac&r. "
                    "Ta baguette de sourcier t'aide à le repérer.",
                    "Sal ammoniac ore is found underground and drops &bSal Ammoniac Crystals&r. "
                    "Your divination rod helps you find it."),
                   ("Le cristal n'est pas obligatoire, mais il accélère énormément la production de solvant.",
                    "The crystal isn't required, but it speeds up solvent production enormously.")],
             tasks=[("item", T + "sal_ammoniac_crystal", 2)],
             deps=["baguette"]),
        dict(key="solvant", x=4, y=-2.5, shape="square",
             title=("Le solvant", "The Solvent"),
             desc=[("Pose l'&baccumulateur de sel ammoniac&r sur un &breservoir&r, remplis-le d'eau (jusqu'à 10 seaux) "
                    "et ajoute un cristal. Le sel ammoniac liquide s'accumule dans le réservoir.",
                    "Place the &bSal Ammoniac Accumulator&r on a &bSal Ammoniac Tank&r, fill it with water (up to 10 "
                    "buckets) and add a crystal. Liquid sal ammoniac builds up in the tank."),
                   ("Récupère-le avec un seau vide. Un seau de sel ammoniac fabriqué seul redonne un cristal.",
                    "Take it out with an empty bucket. A sal ammoniac bucket crafted on its own gives a crystal back.")],
             tasks=[("item", T + "sal_ammoniac_accumulator"), ("item", T + "sal_ammoniac_tank"),
                    ("item", T + "sal_ammoniac_bucket")],
             deps=["cristal_sal"]),
        # --- Spagyrie -----------------------------------------------------------------
        dict(key="liquefaction", x=6, y=-2.5, shape="diamond",
             title=("Liquéfaction : le soufre", "Liquefaction: Sulfur"),
             desc=[("Le &echaudron de liquéfaction&r, posé sur un brasero et rempli de sel ammoniac, dissout un objet et "
                    "en garde le &esoufre alchimique&r, l'« âme » de la matière.",
                    "The &eLiquefaction Cauldron&r, on a brazier and filled with sal ammoniac, dissolves an item and "
                    "keeps its &eAlchemical Sulfur&r, the 'soul' of matter."),
                   ("Un fer brut donne 3 soufres de fer, un minerai de fer 5 : c'est là que naît la multiplication.",
                    "One raw iron gives 3 iron sulfur, one iron ore gives 5: this is where multiplication starts.")],
             tasks=[("item", T + "liquefaction_cauldron"), ("item", T + "alchemical_sulfur_iron", 3)],
             deps=["solvant", "brasero"]),
        dict(key="calcination", x=4, y=0,
             title=("Calcination : le sel", "Calcination: Salt"),
             desc=[("Le &7four de calcination&r, sur un brasero, réduit un objet en &7sel alchimique&r, son « corps ». "
                    "Les minerais, métaux et lingots donnent du sel minéral.",
                    "The &7Calcination Oven&r, on a brazier, reduces an item to &7Alchemical Salt&r, its 'body'. "
                    "Ores, metals and ingots give mineral salt."),
                   ("Le type de sel doit correspondre au soufre : du sel minéral pour les métaux et les gemmes.",
                    "The salt type must match the sulfur: mineral salt for metals and gems.")],
             tasks=[("item", T + "calcination_oven"), ("item", T + "alchemical_salt_mineral", 4)],
             deps=["brasero"]),
        dict(key="distillation", x=4, y=2.5,
             title=("Distillation : le mercure", "Distillation: Mercury"),
             desc=[("Le &bdistillateur&r, sur un brasero, tire des &béclats de mercure&r de presque tout : cultures, "
                    "nourriture, minerais, pierre, sable…",
                    "The &bDistiller&r, on a brazier, pulls &bMercury Shards&r out of almost anything: crops, food, "
                    "ores, stone, sand…"),
                   ("Les objets de faible valeur donnent peu : insère-les par paquets avec une trémie.",
                    "Low-value items give little: feed them in bulk with a hopper.")],
             tasks=[("item", T + "distiller"), ("item", T + "mercury_shard", 8)],
             deps=["brasero"],
             rewards=[("xp", 50), ("item", T + "mercury_shard", 4)]),
        dict(key="sel_strates", x=2, y=2.5,
             title=("Recycler les strates", "Strata Recycling"),
             desc=[("Brûler des lingots pour faire du sel minéral coûte cher. Calcine plutôt de la pierre, du sable ou "
                    "du gravier : tu obtiens du &7sel de strates&r.",
                    "Burning ingots for mineral salt is expensive. Calcinate stone, sand or gravel instead: you get "
                    "&7Strata Salt&r."),
                   ("Recalciné par cinq, le sel de strates donne un peu de sel minéral. Une pierre infinie suffit à "
                    "nourrir toute ta chaîne.",
                    "Calcinated again five at a time, strata salt gives a little mineral salt. A cobblestone generator "
                    "is enough to feed your whole chain.")],
             tasks=[("item", T + "alchemical_salt_strata", 10)],
             deps=["calcination"]),
        dict(key="lave", x=2, y=4.5, optional=True,
             title=("Lave cristallisée", "Crystallized Lava"),
             desc=[("Un sel alchimique et un seau de lave donnent de la &clave cristallisée&r. Dans l'accumulateur, "
                    "elle produit de la lave au lieu du sel ammoniac.",
                    "Any alchemical salt and a lava bucket make &cCrystallized Lava&r. In the accumulator it produces "
                    "lava instead of sal ammoniac."),
                   ("Pratique pour une source de lave sans aller dans le Nether. L'eau cristallisée fonctionne pareil.",
                    "Handy for a lava source without a trip to the Nether. Crystallized water works the same way.")],
             tasks=[("item", T + "crystallized_lava")],
             deps=["sel_strates", "solvant"]),
        dict(key="incubateur", x=8, y=0, shape="gear", size=1.75,
             title=("L'incubateur", "The Incubator"),
             desc=[("L'&6incubateur&r se pose sur un brasero avec ses trois récipients autour : sel, soufre et mercure. "
                    "Remplis chacun, il recombine les trois principes en objet.",
                    "The &6Incubator&r sits on a brazier with its three vessels around it: salt, sulfur and mercury. "
                    "Fill each one and it recombines the three principles into an item."),
                   ("Un fer brut → 3 soufres de fer → 3 lingots de fer. Félicitations, tu viens de tripler ton minerai.",
                    "One raw iron → 3 iron sulfur → 3 iron ingots. Congratulations, you just tripled your ore.")],
             tasks=[("item", T + "incubator"), ("item", T + "incubator_salt_vessel"),
                    ("item", T + "incubator_sulfur_vessel"), ("item", T + "incubator_mercury_vessel")],
             deps=["liquefaction", "calcination", "distillation"],
             rewards=[("xp", 200)]),
        dict(key="multiplication", x=10, y=0, shape="hexagon",
             title=("Multiplier les minerais", "Ore Multiplication"),
             desc=[("Fais passer tes autres minerais par la même chaîne : chaque minerai donne plusieurs soufres, donc "
                    "plusieurs lingots. Vérifie les rendements dans JEI.",
                    "Run your other ores through the same chain: each ore gives several sulfurs, so several ingots. "
                    "Check yields in JEI."),
                   ("Automatise avec des trémies pour l'entrée et le combustible, puis passe à la logistique mercurielle "
                    "quand la chaîne grandit.",
                    "Automate inputs and fuel with hoppers, then move to mercurial logistics as the chain grows.")],
             tasks=[("item", T + "alchemical_sulfur_copper", 6), ("item", T + "alchemical_sulfur_gold", 3)],
             deps=["incubateur"]),
        dict(key="baguette_soufre", x=6, y=-4.5,
             title=("Baguette pré-accordée", "Pre-Attuned Rod"),
             desc=[("Fabriquée avec un soufre alchimique, une baguette est accordée pour toujours à ce minerai et "
                    "dure bien plus longtemps qu'une baguette accordable.",
                    "Crafted with an alchemical sulfur, a rod is permanently attuned to that ore and lasts much longer "
                    "than an attunable one."),
                   ("Il existe quatre rangs (abondant, commun, rare, précieux) : la version précieuse avec un soufre de "
                    "diamant est la meilleure chercheuse de diamants du pack.",
                    "There are four ranks (abundant, common, rare, precious): the precious one with diamond sulfur is "
                    "the best diamond finder in the pack.")],
             tasks=[("item", T + "sulfur_attuned_divination_rod_common")],
             deps=["liquefaction", "baguette_t2"]),
        # --- Flux de mercure ----------------------------------------------------------
        dict(key="cristal_mercure", x=8, y=2.5,
             title=("Cristal de mercure", "Mercury Crystal"),
             desc=[("Quatre éclats de mercure font un &bcristal de mercure&r, quatre fois plus dense en énergie.",
                    "Four mercury shards make a &bMercury Crystal&r, four times denser in energy."),
                   ("Le mercure est aussi la source d'énergie du mod : on le transforme en flux dans le catalyseur.",
                    "Mercury is also the mod's energy source: the catalyst turns it into flux.")],
             tasks=[("item", T + "mercury_crystal", 2)],
             deps=["distillation"]),
        dict(key="catalyseur", x=10, y=2.5, shape="square",
             title=("Catalyseur de mercure", "Mercury Catalyst"),
             desc=[("Le &bcatalyseur de mercure&r convertit lentement éclats et cristaux en &bflux de mercure&r, qu'il "
                    "transmet aux émetteurs posés dessus.",
                    "The &bMercury Catalyst&r slowly converts shards and crystals into &bMercury Flux&r, which it "
                    "passes to emitters placed on it."),
                   ("Un cristal tient quatre fois plus longtemps qu'un éclat. Un signal de redstone le coupe.",
                    "A crystal lasts four times as long as a shard. A redstone signal turns it off.")],
             tasks=[("item", T + "mercury_catalyst")],
             deps=["cristal_mercure"]),
        dict(key="calorique", x=10, y=4.5,
             title=("Émetteur de flux calorique", "Caloric Flux Emitter"),
             desc=[("Le charbon, c'est barbare. L'&cémetteur de flux calorique&r, posé sur un catalyseur, chauffe à "
                    "distance (8 blocs) un appareil que tu as désigné avec l'émetteur en main.",
                    "Coal is barbaric. The &cCaloric Flux Emitter&r, placed on a catalyst, heats an apparatus up to "
                    "8 blocks away that you marked with the emitter in hand."),
                   ("Clique d'abord l'appareil cible avec l'émetteur, puis pose-le : plus besoin de braseros.",
                    "Click the target apparatus with the emitter first, then place it: no more braziers needed.")],
             tasks=[("item", T + "caloric_flux_emitter")],
             deps=["catalyseur"]),
        # --- Réformation et transmutation --------------------------------------------
        dict(key="socles", x=12, y=0,
             title=("Socles de réformation", "Reformation Pedestals"),
             desc=[("Trois socles : la &asource&r (soufre consommé), la &acible&r (soufre que tu veux multiplier, "
                    "jamais consommé) et le &arésultat&r (où arrive le nouveau soufre).",
                    "Three pedestals: the &aSource&r (sulfur that gets used up), the &aTarget&r (sulfur you want more "
                    "of, never used up) and the &aResult&r (where the new sulfur appears)."),
                   ("Pas de structure fixe : il suffit de les poser à quelques blocs les uns des autres.",
                    "No fixed layout: just place them within a few blocks of each other.")],
             tasks=[("item", T + "reformation_source_pedestal"), ("item", T + "reformation_target_pedestal"),
                    ("item", T + "reformation_result_pedestal")],
             deps=["multiplication"]),
        dict(key="emetteur", x=14, y=0, shape="square",
             title=("Émetteur de flux sulfurique", "Sulfuric Flux Emitter"),
             desc=[("Clique chaque socle avec l'&eémetteur de flux sulfurique&r en main, puis pose-le sur le catalyseur "
                    "(portée 8 blocs). Il pilote toute la matrice de réformation.",
                    "Click each pedestal with the &eSulfuric Flux Emitter&r in hand, then place it on the catalyst "
                    "(8-block range). It drives the whole reformation array."),
                   ("Clic droit sur l'émetteur posé pour savoir s'il est bien relié. Sinon, casse-le et recommence.",
                    "Right-click the placed emitter to check it's linked. If not, break it and redo the links.")],
             tasks=[("item", T + "sulfuric_flux_emitter")],
             deps=["socles", "catalyseur"]),
        dict(key="reformation", x=16, y=0, shape="hexagon", size=1.5,
             title=("Réformation", "Reformation"),
             desc=[("Un soufre peut devenir un autre soufre du même type et du même rang : du lapis en quartz, du "
                    "diamant en émeraude… Lapis sur la source, quartz sur la cible, et le flux fait le reste.",
                    "A sulfur can turn into another sulfur of the same type and rank: lapis into quartz, diamond into "
                    "emerald… Lapis on the source, quartz on the target, and the flux does the rest."),
                   ("JEI indique combien de soufres source chaque recette consomme.",
                    "JEI shows how many source sulfurs each recipe uses.")],
             tasks=[("item", T + "alchemical_sulfur_quartz", 2)],
             deps=["emetteur"],
             rewards=[("xp", 150)]),
        dict(key="fermentation", x=18, y=0,
             title=("Fermentation : le nitre", "Fermentation: Niter"),
             desc=[("La &acuve de fermentation&r change un soufre en &anitre alchimique&r, une version plus malléable "
                    "qui ne retient que le type et le rang (« gemme commune », « métal rare »…).",
                    "The &aFermentation Vat&r turns a sulfur into &aAlchemical Niter&r, a more malleable form that only "
                    "keeps the type and rank ('common gem', 'rare metal'…)."),
                   ("Mets le soufre, une culture ou du sucre et de l'eau, puis accroupi + clic droit main vide pour "
                    "fermer la cuve. Elle ne travaille que fermée.",
                    "Add the sulfur, a crop or sugar and water, then sneak + right-click with an empty hand to close "
                    "the vat. It only works while closed.")],
             tasks=[("item", T + "fermentation_vat"), ("item", T + "alchemical_niter_gems_common", 2)],
             deps=["reformation"]),
        dict(key="starter", x=18, y=-2.5, optional=True,
             title=("Levain alchimique", "Fermentation Starter"),
             desc=[("Fermenter beaucoup de nitre dévore cultures et sucre. Le &alevain&r, préparé une fois, en donne "
                    "un gros lot qui remplace la culture dans chaque fermentation.",
                    "Fermenting lots of niter eats crops and sugar. The &aFermentation Starter&r, made once, comes in a "
                    "large batch that replaces the crop in each fermentation.")],
             tasks=[("item", T + "fermentation_starter", 8)],
             deps=["fermentation"]),
        dict(key="transmutation", x=20, y=0, shape="diamond",
             title=("Transmutation", "Transmutation"),
             desc=[("Change de type : le nitre de gemmes communes se réforme en nitre de métaux communs, qui se réforme "
                    "à son tour en soufre de fer. Du quartz devient du fer.",
                    "Change the type: common gem niter reforms into common metal niter, which reforms into iron sulfur. "
                    "Quartz becomes iron."),
                   ("En gros, 2 métaux valent 1 gemme et 2 « autres minéraux » valent 1 métal : vise les conversions "
                    "qui t'arrangent.",
                    "Roughly, 2 metals equal 1 gem and 2 'other minerals' equal 1 metal: aim for conversions that suit "
                    "you.")],
             tasks=[("item", T + "alchemical_niter_metals_common", 2)],
             deps=["fermentation"],
             rewards=[("xp", 200)]),
        dict(key="charbon", x=20, y=2.5, optional=True,
             title=("Or renouvelable", "Renewable Gold"),
             desc=[("Le charbon de bois compte comme un minéral : son soufre de charbon peut, transmutation et "
                    "exaltation aidant, finir en or ou en diamant.",
                    "Charcoal counts as a mineral: its coal sulfur can, through transmutation and exaltation, end up "
                    "as gold or diamond."),
                   ("Une ferme à arbres devient ainsi une mine d'or. Lent, mais infini.",
                    "A tree farm becomes a gold mine. Slow, but endless.")],
             tasks=[("item", T + "alchemical_sulfur_coals", 4)],
             deps=["transmutation"]),
        dict(key="digestion", x=20, y=-2.5,
             title=("Cuve de digestion et or purifié", "Digestion Vat and Purified Gold"),
             desc=[("La &6cuve de digestion&r change le rang d'un nitre. Son catalyseur est l'&6or purifié&r, obtenu "
                    "en digérant un lingot d'or avec n'importe quel sel alchimique dans de l'eau (20 d'un coup).",
                    "The &6Digestion Vat&r changes a niter's rank. Its catalyst is &6Purified Gold&r, made by digesting "
                    "a gold ingot with any alchemical salt in water (20 at once)."),
                   ("Comme la cuve de fermentation, elle ne travaille que fermée (accroupi + clic droit main vide).",
                    "Like the fermentation vat, it only works while closed (sneak + right-click with an empty hand).")],
             tasks=[("item", T + "digestion_vat"), ("item", T + "purified_gold", 2)],
             deps=["transmutation"]),
        dict(key="exaltation", x=22, y=0, shape="hexagon", size=1.5,
             title=("Exaltation", "Exaltation"),
             desc=[("Quatre nitres de métaux communs et de l'or purifié digèrent en un &6nitre de métaux rares&r. "
                    "L'inverse ne demande pas d'or, et rend quatre nitres pour un.",
                    "Four common metal niter and purified gold digest into one &6Rare Metal Niter&r. "
                    "The reverse needs no gold and gives four niter for one."),
                   ("C'est coûteux : multiplie d'abord ton soufre de fer avant de l'exalter.",
                    "It's expensive: multiply your iron sulfur first before exalting it.")],
             tasks=[("item", T + "alchemical_niter_metals_rare")],
             deps=["digestion"],
             rewards=[("xp", 300)]),
        dict(key="grand_oeuvre", x=22, y=2.5, shape="gear", size=2,
             title=("Le Grand Œuvre", "The Great Work"),
             desc=[("Réforme le nitre de métaux rares en soufre d'or, puis incube-le : du fer est devenu de l'or. "
                    "Tu maîtrises désormais la création de n'importe quelle matière à partir d'une autre.",
                    "Reform rare metal niter into gold sulfur, then incubate it: iron has become gold. "
                    "You now master creating any matter from any other."),
                   ("Pour le reste du pack, rappelle-toi : n'importe quel minerai, n'importe quelle gemme, à partir "
                    "de presque rien.",
                    "For the rest of the pack, remember: any ore, any gem, from almost nothing.")],
             tasks=[("item", T + "alchemical_sulfur_gold", 8)],
             deps=["exaltation"],
             rewards=[("xp", 500)]),
        dict(key="diamant", x=24, y=2.5, optional=True,
             title=("Gemmes précieuses", "Precious Gems"),
             desc=[("Même logique côté gemmes : le nitre de gemmes précieuses se réforme en soufre de diamant ou "
                    "d'émeraude.",
                    "Same logic for gems: precious gem niter reforms into diamond or emerald sulfur.")],
             tasks=[("item", T + "alchemical_niter_gems_precious")],
             deps=["grand_oeuvre"]),
        # --- Logistique mercurielle --------------------------------------------------
        dict(key="fil", x=8, y=6.5,
             title=("Fil de cuivre", "Copper Wire"),
             desc=[("Deux lingots de cuivre et un éclat de mercure donnent 10 &6fils de cuivre&r. "
                    "La matière y circule sous forme d'énergie mercurielle.",
                    "Two copper ingots and a mercury shard give 10 &6Copper Wires&r. "
                    "Matter travels along them as mercurial energy."),
                   ("Clic droit sur un bloc logistique puis sur un autre pour tirer un fil entre eux.",
                    "Right-click one logistics block then another to run a wire between them.")],
             tasks=[("item", T + "copper_wire", 10)],
             deps=["distillation"]),
        dict(key="extracteur", x=10, y=6.5,
             title=("Extracteur d'objets", "Item Extractor"),
             desc=[("L'&cextracteur&r (bande rouge) se fixe sur un inventaire et en tire les objets vers le réseau.",
                    "The &cExtractor&r (red band) attaches to an inventory and pulls items into the network."),
                   ("Fixé sous un four, il prend la sortie ; la baguette mercurielle permet de changer la face visée.",
                    "Attached under a furnace it takes the output; the mercurial wand changes the targeted face.")],
             tasks=[("item", T + "logistics_item_extractor", 2)],
             deps=["fil"]),
        dict(key="inserteur", x=12, y=6.5,
             title=("Inserteur d'objets", "Item Inserter"),
             desc=[("L'&ainserteur&r (bande verte) dépose les objets du réseau dans le bloc où il est fixé.",
                    "The &aInserter&r (green band) puts network items into the block it's attached to."),
                   ("Premier réseau : extracteur sur un coffre, inserteur sur le dessus d'un four, un fil entre les "
                    "deux. Avec plusieurs inserteurs, les objets sont répartis à tour de rôle.",
                    "First network: extractor on a chest, inserter on top of a furnace, a wire between them. With "
                    "several inserters, items are shared round-robin.")],
             tasks=[("item", T + "logistics_item_inserter", 2)],
             deps=["extracteur"]),
        dict(key="baguette_merc", x=14, y=6.5,
             title=("Baguette mercurielle", "Mercurial Wand"),
             desc=[("Accroupi + molette pour changer de mode : activer/désactiver, choisir la face, choisir la "
                    "fréquence.",
                    "Sneak + scroll to switch modes: enable/disable, select face, select frequency."),
                   ("Les fréquences créent des sous-réseaux sur un même fil : un seul câblage pour toute la base.",
                    "Frequencies create sub-networks on the same wire: one wiring job for the whole base.")],
             tasks=[("item", T + "mercurial_wand")],
             deps=["inserteur"]),
        dict(key="filtre", x=16, y=6.5,
             title=("Filtre à liste", "List Filter"),
             desc=[("Clic droit avec le filtre pour y placer les objets autorisés (ou interdits), puis clic droit sur un "
                    "inserteur ou un extracteur pour l'y poser.",
                    "Right-click with the filter to set allowed (or denied) items, then right-click an inserter or "
                    "extractor to apply it."),
                   ("Idéal pour envoyer chaque soufre vers le bon socle ou le bon incubateur.",
                    "Perfect for sending each sulfur to the right pedestal or incubator.")],
             tasks=[("item", T + "list_filter")],
             deps=["baguette_merc"]),
        dict(key="filtre_attr", x=18, y=6.5, optional=True,
             title=("Filtre à attributs", "Attribute Filter"),
             desc=[("Ce filtre trie selon un attribut : étiquette, dégâts, enchantements… "
                    "Un seul filtre « soufres alchimiques » vaut mieux que cinquante entrées dans une liste.",
                    "This filter sorts by attribute: tag, damage, enchantments… "
                    "One 'alchemical sulfurs' filter beats fifty entries in a list.")],
             tasks=[("item", T + "attribute_filter")],
             deps=["filtre"]),
        dict(key="fluides", x=14, y=8.5,
             title=("Logistique des fluides", "Fluid Logistics"),
             desc=[("Même principe pour les liquides : extracteur et inserteur de fluides. Branche ton réservoir de "
                    "sel ammoniac directement sur les chaudrons et les cuves.",
                    "Same idea for liquids: fluid extractor and inserter. Wire your sal ammoniac tank straight to the "
                    "cauldrons and vats."),
                   ("Combiné à la redstone des cuves (elles se ferment seules si une recette est prête), toute la "
                    "chaîne tourne sans toi.",
                    "Combined with vat redstone (they close by themselves when a recipe is ready), the whole chain runs "
                    "without you.")],
             tasks=[("item", T + "logistics_fluid_extractor"), ("item", T + "logistics_fluid_inserter")],
             deps=["baguette_merc"]),
        dict(key="noeud", x=12, y=8.5, optional=True,
             title=("Nœud de connexion", "Connection Node"),
             desc=[("Le &7nœud&r se colle sur n'importe quel bloc et relaie les fils sur de longues distances sans "
                    "insérer ni extraire.",
                    "The &7Node&r sticks to any block and relays wires over long distances without inserting or "
                    "extracting.")],
             tasks=[("item", T + "logistics_connector_node", 4)],
             deps=["inserteur"]),
    ],
)
