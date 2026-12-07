"""Onglet Énergie : Powah, Solar Flux Reborn, RFTools Power."""

CHAPTER = dict(
    id="energie",
    group="tech",
    title=("Énergie", "Power"),
    subtitle=("Produire et stocker du courant hors de la filière", "Making and storing power outside the Line"),
    icon="powah:energy_cell_basic",
    quests=[
        # ------------------------------------------------------------------ départ
        dict(key="depart", x=0, y=0, shape="hexagon", size=1.5,
             title=("Du courant en libre-service", "Power, Self-Service"),
             icon="powah:energy_cell_starter",
             desc=[("Presque toutes les machines du pack mangent des FE (Forge Energy). La filière en produit, mais "
                    "trois mods t'offrent d'autres chemins : &6Powah&r (générateurs, cristaux, réacteur), "
                    "&eSolar Flux&r (panneaux solaires à paliers) et &bRFTools Power&r (charbon, générateurs à "
                    "baguettes de blaze et l'endergénique, pour les joueurs pointilleux).",
                    "Almost every machine in the pack eats FE (Forge Energy). The Line makes some, but three mods "
                    "give you other routes: &6Powah&r (generators, crystals, reactor), &eSolar Flux&r (tiered solar "
                    "panels) and &bRFTools Power&r (coal, blaze rod generators and the endergenic, for picky players)."),
                   ("Les trois branches sont indépendantes : commence par celle qui te tente. Les câbles de n'importe "
                    "quel mod transportent les FE des autres.",
                    "The three branches are independent: start with whichever you like. Cables from any mod carry "
                    "the others' FE.")],
             tasks=[("check", ("J'ai compris, on branche !", "Got it, let's plug in!"))],
             rewards=[("xp", 50)]),

        # ------------------------------------------------------------------ Powah
        dict(key="p_pate", x=2, y=-3,
             title=("Pâte diélectrique", "Dielectric Paste"),
             desc=[("La base de tout Powah. Trois charbons (ou charbons de bois), deux boules d'argile et un seau de "
                    "lave donnent 24 pâtes ; la variante avec de la poudre de blaze en donne 16 sans seau.",
                    "The base of all of Powah. Three coal (or charcoal), two clay balls and a lava bucket make 24 "
                    "pastes; the blaze powder variant makes 16 without a bucket."),
                   ("Fais-en une bonne pile : elle sert aux tiges, aux condensateurs et à presque tous les blocs "
                    "de départ.",
                    "Make a big stack: it goes into rods, capacitors and almost every starter block.")],
             tasks=[("item", "powah:dielectric_paste", 32)],
             deps=["depart"],
             rewards=[("xp", 50), ("item", "minecraft:clay_ball", 8)]),
        dict(key="p_condo", x=4, y=-5.5,
             title=("Condensateurs", "Capacitors"),
             desc=[("Le condensateur de base se fait avec du fer, de la pâte et un bloc de redstone. Passé seul "
                    "dans la grille, il se coupe en deux &epetits condensateurs&r, ceux que réclament les blocs "
                    "de départ.",
                    "The basic capacitor takes iron, paste and a redstone block. Put alone in the grid, it splits "
                    "into two &etiny capacitors&r, which the starter blocks ask for."),
                   ("Chaque palier de Powah a son condensateur : plus tard, l'acier énergisé et les cristaux "
                    "donneront les versions durcie, flamboyante, niotique, spirituelle et nitro.",
                    "Each Powah tier has its capacitor: later on, energized steel and crystals give the hardened, "
                    "blazing, niotic, spirited and nitro versions.")],
             tasks=[("item", "powah:capacitor_basic", 2), ("item", "powah:capacitor_basic_tiny", 4)],
             deps=["p_pate"]),
        dict(key="p_boitier", x=4, y=-3,
             title=("Boîtier diélectrique", "Dielectric Casing"),
             desc=[("Des tiges diélectriques (pâte et barreaux de fer, ×8 par recette) et du fer donnent le "
                    "boîtier, le châssis de toutes les machines Powah.",
                    "Dielectric rods (paste and iron bars, ×8 per craft) plus iron make the casing, the frame of "
                    "every Powah machine."),
                   ("Garde quelques tiges horizontales en réserve : il en faut deux par boîtier.",
                    "Keep a few horizontal rods around: each casing needs two.")],
             tasks=[("item", "powah:dielectric_casing", 4)],
             deps=["p_pate"]),
        dict(key="p_furnator", x=6, y=-5.5,
             title=("Furnator", "Furnator"),
             desc=[("Le premier générateur : il brûle tout ce qui va dans un four (charbon, bois, blocs de "
                    "charbon) et en tire des FE.",
                    "The first generator: it burns anything a furnace would (coal, wood, coal blocks) and turns "
                    "it into FE."),
                   ("Branche-le sur une cellule d'énergie pour ne rien perdre la nuit. Un tapis de cannes à sucre "
                    "ou une ferme à arbres derrière, et il tourne tout seul.",
                    "Hook it to an energy cell so nothing goes to waste. A sugar cane or tree farm behind it and "
                    "it runs by itself.")],
             tasks=[("item", "powah:furnator_starter")],
             deps=["p_boitier", "p_condo"],
             rewards=[("xp", 75), ("item", "minecraft:coal_block", 4)]),
        dict(key="p_cellule", x=6, y=-8,
             title=("Cellule d'énergie", "Energy Cell"),
             desc=[("Une batterie en bloc. La cellule de départ suffit pour lisser un générateur ; les paliers "
                    "suivants stockent beaucoup plus.",
                    "A battery block. The starter cell is enough to smooth out a generator; later tiers hold "
                    "much more."),
                   ("Clé Powah en main, tu choisis quelles faces entrent et sortent. Une cellule cassée garde son "
                    "énergie.",
                    "With the Powah wrench you pick which sides take power in and which push it out. A broken "
                    "cell keeps its charge.")],
             tasks=[("item", "powah:energy_cell_starter")],
             deps=["p_boitier", "p_condo"]),
        dict(key="p_thermo", x=8, y=-5.5,
             title=("Générateur thermoélectrique", "Thermo Generator"),
             desc=[("Posé au-dessus d'une source de chaleur (lave, magma, bloc de cristal flamboyant…) et "
                    "alimenté en eau comme liquide de refroidissement, il produit sans carburant solide.",
                    "Placed above a heat source (lava, magma, blazing crystal block…) and fed water as coolant, "
                    "it produces power without solid fuel."),
                   ("Une pompe ou un bloc d'eau infinie à côté, une source de lave dessous, et c'est réglé pour "
                    "des heures. JEI liste les sources de chaleur et leur rendement.",
                    "A pump or infinite water next to it, lava below, and you're set for hours. JEI lists the "
                    "heat sources and their output.")],
             tasks=[("item", "powah:thermo_generator_starter")],
             deps=["p_furnator"]),
        dict(key="p_tige", x=6, y=-3,
             title=("Tige énergisante", "Energizing Rod"),
             desc=[("Les tiges envoient leur énergie dans l'orbe énergisant. Il en faut au moins une, posée à "
                    "quelques blocs de l'orbe ; plusieurs tiges vont plus vite.",
                    "Rods beam their energy into the energizing orb. You need at least one, placed a few blocks "
                    "from the orb; more rods go faster."),
                   ("Chaque tige doit être alimentée (câble ou cellule collée). Les paliers supérieurs de tiges "
                    "transfèrent bien plus vite : à refaire quand les cristaux arrivent.",
                    "Each rod needs power (cable or an adjacent cell). Higher rod tiers transfer much faster: "
                    "upgrade them once crystals arrive.")],
             tasks=[("item", "powah:energizing_rod_starter", 2)],
             deps=["p_boitier", "p_condo"]),
        dict(key="p_orbe", x=8.5, y=-3, shape="hexagon", size=1.5,
             title=("Orbe énergisant", "Energizing Orb"),
             desc=[("Le cœur de Powah : on y dépose des objets, les tiges le chargent, et il les transforme "
                    "(acier énergisé, cristaux, noyau d'Ender…).",
                    "The heart of Powah: drop items in, the rods charge it, and it transforms them (energized "
                    "steel, crystals, ender core…)."),
                   ("&cRecette du pack&r : verre, un diamant et des &6plaques de cupralite&r, produites au "
                    "chapitre 3 de « La filière ». Pas de cupralite, pas d'orbe.",
                    "&cPack recipe&r: glass, a diamond and &6Cupralite Plates&r, made in chapter 3 of \"The "
                    "Line\". No cupralite, no orb."),
                   ("Place l'orbe à portée de tes tiges, regarde-le avec JEI : chaque recette affiche l'énergie "
                    "demandée.",
                    "Put the orb within reach of your rods and look it up in JEI: each recipe shows the energy "
                    "it needs.")],
             tasks=[("item", "powah:energizing_orb")],
             deps=["p_tige"],
             rewards=[("xp", 150)]),
        dict(key="p_acier", x=11, y=-3,
             title=("Acier énergisé", "Energized Steel"),
             desc=[("Un lingot de fer et un lingot d'or dans l'orbe donnent deux lingots d'acier énergisé, pour "
                    "10 000 FE seulement.",
                    "One iron and one gold ingot in the orb make two energized steel ingots for just 10,000 FE."),
                   ("C'est le palier « durci » : condensateurs, tiges et cellules durcies l'utilisent. Une petite "
                    "chaîne fer + or automatisée vers l'orbe vaut le coup.",
                    "This is the \"hardened\" tier: hardened capacitors, rods and cells use it. A small automated "
                    "iron + gold line into the orb pays off.")],
             tasks=[("item", "powah:steel_energized", 16)],
             deps=["p_orbe"],
             rewards=[("xp", 75), ("item", "minecraft:gold_ingot", 4)]),
        dict(key="p_blaze", x=11, y=-5.5,
             title=("Cristal flamboyant", "Blazing Crystal"),
             desc=[("Quatre poudres de blaze dans l'orbe (120 000 FE) donnent un cristal flamboyant, le "
                    "palier suivant.",
                    "Four blaze powders in the orb (120,000 FE) make a blazing crystal, the next tier."),
                   ("Un bloc de cristaux flamboyants est aussi une excellente source de chaleur pour le "
                    "générateur thermoélectrique. Une poule à blaze t'évite des allers-retours dans le Nether.",
                    "A block of blazing crystals is also a great heat source for the thermo generator. A blaze "
                    "chicken saves you trips to the Nether.")],
             tasks=[("item", "powah:crystal_blazing", 8)],
             deps=["p_orbe"]),
        dict(key="p_niotic", x=13.5, y=-5.5,
             title=("Cristal niotique", "Niotic Crystal"),
             desc=[("Un diamant dans l'orbe, 300 000 FE, un cristal niotique. Ça commence à demander de vraies "
                    "tiges : passe-les au palier durci ou flamboyant.",
                    "One diamond in the orb, 300,000 FE, one niotic crystal. Now you need proper rods: bring "
                    "them up to hardened or blazing."),
                   ("Les diamants pondus par les poules du pack font très bien l'affaire.",
                    "Diamonds laid by the pack's chickens work just fine.")],
             tasks=[("item", "powah:crystal_niotic", 8)],
             deps=["p_blaze"]),
        dict(key="p_spirited", x=16, y=-5.5,
             title=("Cristal spirituel", "Spirited Crystal"),
             desc=[("Une émeraude, un million de FE : voilà un cristal spirituel. Les villageois te paient en "
                    "émeraudes, profites-en.",
                    "One emerald, a million FE: there's your spirited crystal. Villagers pay in emeralds, use "
                    "that."),
                   ("À ce stade, un générateur thermoélectrique ou un réacteur devient presque obligatoire pour "
                    "suivre.",
                    "By now a thermo generator or a reactor is almost required to keep up.")],
             tasks=[("item", "powah:crystal_spirited", 8)],
             deps=["p_niotic"]),
        dict(key="p_nitro", x=18.5, y=-5.5, shape="diamond", size=1.5,
             title=("Cristal nitro", "Nitro Crystal"),
             desc=[("Le sommet de Powah : une étoile du Nether, deux blocs de redstone et un bloc de cristaux "
                    "flamboyants, 20 millions de FE, et tu repars avec 16 cristaux nitro.",
                    "Powah's peak: a nether star, two redstone blocks and a blazing crystal block, 20 million FE, "
                    "and you walk away with 16 nitro crystals."),
                   ("Garde-les pour les blocs nitro qui comptent : réacteur, cellules et tiges.",
                    "Save them for the nitro blocks that matter: reactor, cells and rods.")],
             tasks=[("item", "powah:crystal_nitro", 16)],
             deps=["p_spirited"],
             rewards=[("xp", 300)]),
        dict(key="p_cellule_nitro", x=21, y=-5.5, shape="octagon",
             title=("La cellule nitro", "The Nitro Cell"),
             desc=[("La plus grosse batterie de Powah (hors créatif). Une ou deux suffisent à encaisser la "
                    "production d'une base entière.",
                    "Powah's biggest battery (creative aside). One or two can absorb a whole base's output."),
                   ("Pense à monter aussi tes câbles au palier nitro, sinon ils deviennent le goulot "
                    "d'étranglement.",
                    "Upgrade your cables to nitro too, or they become the bottleneck.")],
             tasks=[("item", "powah:energy_cell_nitro")],
             deps=["p_nitro"],
             rewards=[("xp", 250)]),
        dict(key="p_uraninite", x=13.5, y=-8,
             title=("Uraninite", "Uraninite"),
             desc=[("Le minerai d'uraninite se trouve sous terre, en versions pauvre, normale et dense (la dense "
                    "rapporte le plus). C'est le combustible du réacteur.",
                    "Uraninite ore sits underground in poor, normal and dense variants (dense yields the most). "
                    "It's the reactor's fuel."),
                   ("L'uraninite brute fondue donne un lingot, mais passée dans l'orbe elle en donne deux.",
                    "Smelting raw uraninite gives one, but the orb gives two.")],
             tasks=[("item", "powah:uraninite", 16)],
             deps=["p_orbe"]),
        dict(key="p_reacteur", x=16, y=-8, shape="gear", size=1.5,
             title=("Réacteur", "Reactor"),
             desc=[("Le réacteur Powah est une structure de 3×3 blocs sur 4 de haut, soit 36 blocs de réacteur du "
                    "même palier. Une fois complète, elle se forme toute seule.",
                    "The Powah reactor is a 3×3 structure, 4 blocks tall: 36 reactor blocks of the same tier. "
                    "Once complete, it forms on its own."),
                   ("Nourris-le d'uraninite ; du charbon le pousse, de la redstone le fait durer, et un "
                    "liquide de refroidissement (eau, ou mieux glace sèche) l'empêche de chauffer.",
                    "Feed it uraninite; carbon boosts it, redstone stretches it, and a coolant (water, or better, "
                    "dry ice) keeps the heat down."),
                   ("Construis-le dans un coin dégagé et surveille sa température les premières minutes.",
                    "Build it somewhere open and keep an eye on its temperature for the first few minutes.")],
             tasks=[("item", "powah:reactor_starter", 36)],
             deps=["p_uraninite"],
             rewards=[("xp", 200), ("item", "powah:dry_ice", 8)]),
        dict(key="p_ender", x=13.5, y=-3,
             title=("Réseau d'Ender", "Ender Network"),
             desc=[("Un œil d'Ender, un boîtier et un petit condensateur dans l'orbe donnent un &5noyau "
                    "d'Ender&r. Avec de l'obsidienne, il devient une cellule d'Ender.",
                    "An eye of ender, a casing and a tiny capacitor in the orb make an &5Ender Core&r. With "
                    "obsidian it becomes an ender cell."),
                   ("Toutes les cellules d'Ender réglées sur le même canal partagent leur énergie, même d'une "
                    "dimension à l'autre. Parfait pour alimenter un avant-poste sans tirer de câble.",
                    "All ender cells on the same channel share their energy, even across dimensions. Perfect "
                    "to power an outpost without running cables.")],
             tasks=[("item", "powah:ender_cell_starter", 2)],
             deps=["p_acier"]),
        dict(key="p_transmetteur", x=16, y=-3, optional=True,
             title=("Recharge à distance", "Remote Charging"),
             desc=[("Le transmetteur de joueur recharge les objets de ton inventaire où que tu sois. Lie-le "
                    "avec une carte de liaison (clic droit sur toi, puis dans le transmetteur).",
                    "The player transmitter charges the items in your inventory wherever you are. Link it with "
                    "a binding card (right-click yourself, then put it in the transmitter)."),
                   ("Idéal pour les outils électriques et les jetpacks d'autres mods.",
                    "Great for powered tools and jetpacks from other mods.")],
             tasks=[("item", "powah:player_transmitter_starter")],
             deps=["p_ender"]),

        # ------------------------------------------------------------------ Solar Flux
        dict(key="sf_1", x=2, y=2.5,
             title=("Premier panneau solaire", "First Solar Panel"),
             desc=[("Solar Flux ajoute huit paliers de panneaux, du modeste au déraisonnable. Le premier ne "
                    "produit presque rien, mais il ne coûte presque rien et ne demande aucun entretien.",
                    "Solar Flux adds eight tiers of panels, from humble to unreasonable. The first barely "
                    "produces anything, but it costs next to nothing and needs no upkeep."),
                   ("Des panneaux identiques posés côte à côte se relient et partagent leur énergie : une rangée "
                    "suffit d'une seule sortie.",
                    "Identical panels placed side by side connect and share their energy: a whole row needs a "
                    "single output.")],
             tasks=[("item", "solarflux:sp_1", 4)],
             deps=["depart"]),
        dict(key="sf_2", x=4.5, y=2.5,
             title=("Miroirs et deuxième palier", "Mirrors and Tier Two"),
             desc=[("Le &emiroir&r sert dans presque toutes les recettes de Solar Flux. Les panneaux du palier "
                    "suivant se fabriquent à partir de ceux du palier d'avant : rien n'est perdu.",
                    "The &emirror&r goes into nearly every Solar Flux recipe. Each tier's panels are crafted "
                    "from the previous tier's: nothing is wasted."),
                   ("Ils ne marchent que de jour et sous le ciel : la pluie et la nuit les ralentissent ou les "
                    "arrêtent.",
                    "They only work by day under open sky: rain and night slow or stop them.")],
             tasks=[("item", "solarflux:mirror", 4), ("item", "solarflux:sp_2", 2)],
             deps=["sf_1"]),
        dict(key="sf_3", x=7, y=2.5,
             title=("Panneau de palier III", "Tier III Panel"),
             desc=[("Chaque palier produit plusieurs fois plus que le précédent. Le troisième commence à "
                    "compter pour une petite base.",
                    "Each tier produces several times more than the one before. The third starts to matter for "
                    "a small base."),
                   ("Regarde le rendement exact dans l'infobulle du panneau ; il peut dépendre de la "
                    "configuration du serveur.",
                    "Check the exact output in the panel's tooltip; it can depend on the server config.")],
             tasks=[("item", "solarflux:sp_3", 2)],
             deps=["sf_2"]),
        dict(key="sf_cellule", x=9.5, y=2.5,
             title=("Cellule photovoltaïque", "Photovoltaic Cell"),
             desc=[("À partir du quatrième palier, les panneaux demandent des cellules photovoltaïques, elles "
                    "aussi en plusieurs niveaux.",
                    "From tier four, panels need photovoltaic cells, which come in levels as well."),
                   ("Regarde dans JEI quelle cellule va avec quel panneau avant de lancer une fournée.",
                    "Check in JEI which cell goes with which panel before starting a batch.")],
             tasks=[("item", "solarflux:photovoltaic_cell_1", 2)],
             deps=["sf_3"]),
        dict(key="sf_4", x=12, y=2.5,
             title=("Panneau de palier IV", "Tier IV Panel"),
             desc=[("Le milieu de gamme : quelques panneaux IV valent une rangée de générateurs à charbon, sans "
                    "jamais réclamer de combustible.",
                    "Mid-range: a few tier IV panels are worth a row of coal generators, with no fuel ever."),
                   ("Un toit plein de panneaux sur ta base, une cellule en dessous, et tes machines de jour sont "
                    "réglées.",
                    "A roof full of panels on your base, a cell beneath, and your daytime machines are sorted.")],
             tasks=[("item", "solarflux:sp_4", 2)],
             deps=["sf_cellule"]),
        dict(key="sf_5", x=14.5, y=2.5,
             title=("Paliers V et VI", "Tiers V and VI"),
             desc=[("Les cellules photovoltaïques supérieures entrent en jeu. Le coût grimpe vite, la production "
                    "aussi.",
                    "Higher photovoltaic cells come in. The cost climbs fast, and so does the output."),
                   ("Une poignée de panneaux VI peut tenir une usine moyenne de jour : stocke le surplus pour la "
                    "nuit.",
                    "A handful of tier VI panels can run a mid-size factory by day: store the surplus for the "
                    "night.")],
             tasks=[("item", "solarflux:sp_5"), ("item", "solarflux:sp_6")],
             deps=["sf_4"]),
        dict(key="sf_8", x=17, y=2.5, shape="diamond", size=1.5,
             title=("Le soleil en boîte", "The Sun in a Box"),
             desc=[("Le palier VIII est le panneau le plus puissant de Solar Flux, après un détour par le VII.",
                    "Tier VIII is Solar Flux's strongest panel, after a stop at tier VII."),
                   ("Avec des améliorations d'efficacité et de capacité, quelques-uns suffisent à remplacer une "
                    "centrale entière.",
                    "With efficiency and capacity upgrades, a few of them can replace a whole power plant.")],
             tasks=[("item", "solarflux:sp_8")],
             deps=["sf_5"],
             rewards=[("xp", 300)]),
        dict(key="sf_amelio", x=12, y=0.5,
             title=("Améliorations de panneau", "Panel Upgrades"),
             desc=[("Une base d'amélioration vierge, puis la version voulue : efficacité (plus de production), "
                    "capacité, vitesse de transfert, ou chargement des blocs voisins.",
                    "A blank upgrade base, then the one you want: efficiency (more output), capacity, transfer "
                    "rate, or charging nearby blocks."),
                   ("Clic droit sur le panneau pour ouvrir son interface et glisser les améliorations.",
                    "Right-click the panel to open it and slot the upgrades in.")],
             tasks=[("item", "solarflux:blank_upgrade"), ("item", "solarflux:efficiency_upgrade")],
             deps=["sf_4"]),
        dict(key="sf_traversee", x=14.5, y=0.5, optional=True,
             title=("Amélioration de traversée", "Traversal Upgrade"),
             desc=[("Elle fait passer l'énergie du panneau à travers une chaîne de blocs reliés (câbles, "
                    "machines) au lieu de seulement le bloc voisin.",
                    "It pushes the panel's energy through a chain of connected blocks (cables, machines) instead "
                    "of only the adjacent block."),
                   ("Pratique pour un toit solaire sans câble apparent.",
                    "Handy for a solar roof with no visible cabling.")],
             tasks=[("item", "solarflux:traversal_upgrade")],
             deps=["sf_amelio"]),

        # ------------------------------------------------------------------ RFTools Power
        dict(key="rf_eclat", x=2, y=6,
             title=("Éclats dimensionnels", "Dimensional Shards"),
             desc=[("Le minerai d'éclats dimensionnels existe dans l'Overworld, le Nether et l'End. Ces éclats "
                    "servent dans toutes les machines avancées de RFTools.",
                    "Dimensional shard ore exists in the Overworld, the Nether and the End. Shards go into every "
                    "advanced RFTools machine."),
                   ("Mine-le avec Fortune si tu peux, tu en voudras beaucoup.",
                    "Mine it with Fortune if you can, you'll want plenty.")],
             tasks=[("item", "rftoolsbase:dimensionalshard", 16)],
             deps=["depart"]),
        dict(key="rf_cadre", x=4.5, y=6,
             title=("Cadre de machine", "Machine Frame"),
             desc=[("Fer, pépites d'or et teinture bleue : le cadre de machine est la base de tous les blocs "
                    "RFTools. La base de machine (pierre et pépites d'or) sert aux moniteurs et indicateurs.",
                    "Iron, gold nuggets and blue dye: the machine frame is the base of every RFTools block. The "
                    "machine base (stone and gold nuggets) is used for monitors and gauges.")],
             tasks=[("item", "rftoolsbase:machine_frame", 4)],
             deps=["rf_eclat"]),
        dict(key="rf_charbon", x=4.5, y=8.5,
             title=("Générateur à charbon", "Coal Generator"),
             desc=[("Charbon, torches de redstone et un cadre : un générateur simple qui charge aussi les objets "
                    "posés dans son emplacement.",
                    "Coal, redstone torches and a frame: a simple generator that also charges items placed in "
                    "its slot."),
                   ("Bon dépannage au début, mais vise vite mieux.",
                    "A fine stopgap early on, but aim higher soon.")],
             tasks=[("item", "rftoolspower:coalgenerator")],
             deps=["rf_cadre"]),
        dict(key="rf_infuseur", x=7, y=6,
             title=("Infuseur de machine", "Machine Infuser"),
             desc=[("Il infuse des éclats dimensionnels dans un diamant ou une perle de l'Ender, avec de "
                    "l'énergie. Il te faut les deux versions infusées pour la suite.",
                    "It infuses dimensional shards into a diamond or an ender pearl, using power. You'll need "
                    "both infused versions later."),
                   ("Chaque objet demande plusieurs éclats : prévois-en une réserve.",
                    "Each item takes several shards: keep a stock.")],
             tasks=[("item", "rftoolsbase:machine_infuser")],
             deps=["rf_cadre"]),
        dict(key="rf_diamant", x=9.5, y=6,
             title=("Diamant et perle infusés", "Infused Diamond and Pearl"),
             desc=[("Le diamant infusé sert aux cellules dimensionnelles avancées et au générateur flamboyant ; "
                    "la perle infusée, au générateur endergénique.",
                    "The infused diamond goes into advanced dimensional cells and the blazing generator; the "
                    "infused pearl into the endergenic generator.")],
             tasks=[("item", "rftoolsbase:infused_diamond", 2), ("item", "rftoolsbase:infused_enderpearl", 2)],
             deps=["rf_infuseur"]),
        dict(key="rf_coeur", x=7, y=8.5,
             title=("Noyau d'énergie", "Power Core"),
             desc=[("Diamant et redstone donnent le premier noyau ; les noyaux II et III ajoutent émeraudes et "
                    "éclats dimensionnels.",
                    "Diamond and redstone make the first core; cores II and III add emeralds and dimensional "
                    "shards."),
                   ("Ils ne servent qu'aux cellules d'énergie, mais il en faut quatre par cellule.",
                    "They're only for power cells, but each cell needs four.")],
             tasks=[("item", "rftoolspower:power_core1", 4)],
             deps=["rf_cadre"]),
        dict(key="rf_cellule", x=9.5, y=8.5,
             title=("Cellule d'énergie RFTools", "RFTools Power Cell"),
             desc=[("Les cellules posées les unes contre les autres forment un seul grand stockage, de "
                    "n'importe quelle forme. Une cellule se configure face par face.",
                    "Cells placed against each other form a single large storage, of any shape. Each cell is "
                    "configured face by face."),
                   ("Le palier II se fabrique à partir du I (et le III à partir du II) en gardant l'énergie "
                    "stockée.",
                    "Tier II is crafted from tier I (and III from II), keeping the stored energy.")],
             tasks=[("item", "rftoolspower:cell1", 2)],
             deps=["rf_coeur"]),
        dict(key="rf_cellule3", x=12, y=8.5, optional=True,
             title=("Cellule de palier III", "Tier III Cell"),
             desc=[("Noyaux III, cellule II, et tu obtiens la plus grosse cellule de RFTools Power. Un mur de "
                    "ces cellules encaisse n'importe quel réacteur.",
                    "Tier III cores plus a tier II cell give RFTools Power's biggest cell. A wall of them can "
                    "absorb any reactor.")],
             tasks=[("item", "rftoolspower:cell3")],
             deps=["rf_cellule"]),
        dict(key="rf_dimcell", x=12, y=6,
             title=("Cellules dimensionnelles", "Dimensional Cells"),
             desc=[("Une cellule dimensionnelle stocke de l'énergie, et avec une &bcarte de cellule&r "
                    "(papier, pépites d'or, redstone) plusieurs cellules partagent la même réserve, même dans "
                    "d'autres dimensions.",
                    "A dimensional cell stores energy, and with a &bpower cell card&r (paper, gold nuggets, "
                    "redstone) several cells share the same pool, even across dimensions."),
                   ("Les envois lointains perdent un peu d'énergie en route : garde le gros du stockage là où "
                    "tu produis.",
                    "Long-distance sends lose some energy: keep most of your storage where you produce.")],
             tasks=[("item", "rftoolspower:dimensionalcell"), ("item", "rftoolspower:powercell_card", 2)],
             deps=["rf_diamant"]),
        dict(key="rf_agitateur", x=12, y=4.5,
             title=("Agitateur flamboyant", "Blazing Agitator"),
             desc=[("Il transforme les baguettes de blaze ordinaires en &6baguettes flamboyantes&r, le "
                    "carburant du générateur flamboyant.",
                    "It turns ordinary blaze rods into &6blazing rods&r, the blazing generator's fuel."),
                   ("Une poule à blaze ou une ferme à blazes rend cette branche presque gratuite.",
                    "A blaze chicken or a blaze farm makes this branch nearly free.")],
             tasks=[("item", "rftoolspower:blazing_agitator"), ("item", "rftoolspower:blazing_rod", 4)],
             deps=["rf_diamant"]),
        dict(key="rf_infuseur_blaze", x=14.5, y=4.5,
             title=("Infuseur flamboyant", "Blazing Infuser"),
             desc=[("Il imprègne les baguettes flamboyantes d'autres objets pour améliorer leur puissance, leur "
                    "durée ou leur qualité. JEI liste les ingrédients et leur effet.",
                    "It infuses blazing rods with other items to raise their power, duration or quality. JEI "
                    "lists the ingredients and their effect."),
                   ("Une baguette bien infusée vaut plusieurs baguettes brutes.",
                    "One well-infused rod is worth several plain ones.")],
             tasks=[("item", "rftoolspower:blazing_infuser")],
             deps=["rf_agitateur"]),
        dict(key="rf_generateur", x=17, y=4.5, shape="hexagon", size=1.5,
             title=("Générateur flamboyant", "Blazing Generator"),
             desc=[("Il brûle les baguettes flamboyantes, plusieurs à la fois, pour une production élevée et "
                    "régulière.",
                    "It burns blazing rods, several at once, for high, steady output."),
                   ("Automatise la chaîne agitateur → infuseur → générateur avec des tuyaux d'objets et tu as une "
                    "centrale qui tourne seule.",
                    "Automate the agitator → infuser → generator chain with item pipes and you have a plant "
                    "that runs on its own.")],
             tasks=[("item", "rftoolspower:blazing_generator")],
             deps=["rf_infuseur_blaze"],
             rewards=[("xp", 200)]),
        dict(key="rf_endergenique", x=14.5, y=6.5,
             title=("Générateur endergénique", "Endergenic Generator"),
             desc=[("Le plus étrange des générateurs : il « tient » une perle de l'Ender chargée et la relâche "
                    "au bon moment pour produire beaucoup d'énergie. Un injecteur de perles le fournit.",
                    "The strangest generator: it \"holds\" a charged ender pearl and releases it at the right "
                    "moment for a lot of power. A pearl injector feeds it."),
                   ("Tout est question de minutage par redstone ; le moniteur Ender émet un signal selon ce qui "
                    "arrive aux perles. Construis-le en suivant le manuel de RFTools, pas au hasard.",
                    "It's all about redstone timing; the ender monitor outputs a signal depending on what happens "
                    "to the pearls. Build it following the RFTools manual, not by guesswork.")],
             tasks=[("item", "rftoolspower:endergenic"), ("item", "rftoolspower:pearl_injector"),
                    ("item", "rftoolspower:ender_monitor")],
             deps=["rf_dimcell"]),
        dict(key="rf_moniteur", x=14.5, y=8.5, optional=True,
             title=("Surveiller son réseau", "Watching the Grid"),
             desc=[("Le moniteur d'énergie émet un signal de redstone selon le remplissage du bloc qu'il "
                    "surveille. L'indicateur de niveau l'affiche.",
                    "The power monitor outputs a redstone signal based on how full the watched block is. The "
                    "power level gauge displays it."),
                   ("Branche-le pour allumer tes générateurs seulement quand la réserve baisse : tu économises du "
                    "carburant.",
                    "Wire it to start your generators only when storage runs low: you'll save fuel.")],
             tasks=[("item", "rftoolspower:power_monitor")],
             deps=["rf_cellule"]),
    ],
)
