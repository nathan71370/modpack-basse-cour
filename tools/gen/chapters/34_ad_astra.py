"""Onglet Ad Astra : fusées, oxygène et planètes."""

CHAPTER = dict(
    id="ad_astra",
    group="tech",
    title=("Ad Astra", "Ad Astra"),
    subtitle=("Des fusées, de l'oxygène et quatre planètes", "Rockets, oxygen and four planets"),
    icon="ad_astra:tier_1_rocket",
    quests=[
        # ------------------------------------------------------------------ préparatifs
        dict(key="generateur", x=0, y=0, shape="hexagon", size=1.5,
             title=("Compte à rebours", "Countdown"),
             desc=[("Ad Astra t'emmène sur la Lune, Mars, Vénus, Mercure et jusqu'à Glacio, autour d'une autre "
                    "étoile. Mais avant de décoller, il faut de l'acier, de l'énergie et beaucoup de plaques.",
                    "Ad Astra takes you to the Moon, Mars, Venus, Mercury and on to Glacio, around another star. "
                    "But before liftoff you need steel, power and a lot of plates."),
                   ("Le générateur à charbon d'Ad Astra (fer, blocs de charbon, four) suffit pour démarrer ; "
                    "n'importe quelle source de FE du pack fait aussi l'affaire.",
                    "Ad Astra's coal generator (iron, coal blocks, a furnace) is enough to start; any FE source "
                    "in the pack works too.")],
             tasks=[("item", "ad_astra:coal_generator")],
             rewards=[("xp", 50), ("item", "minecraft:coal_block", 4)]),
        dict(key="compresseur", x=2, y=0,
             title=("Compresseur", "Compressor"),
             desc=[("Il presse lingots et blocs en plaques, avec de l'énergie. Toutes les recettes d'Ad Astra "
                    "réclament des plaques : fer, acier, desh, ostrum, calorite.",
                    "It presses ingots and blocks into plates, using power. Every Ad Astra recipe wants plates: "
                    "iron, steel, desh, ostrum, calorite."),
                   ("Un bloc donne plus de plaques d'un coup qu'un lingot : vérifie dans JEI.",
                    "A block gives more plates per operation than an ingot: check JEI.")],
             tasks=[("item", "ad_astra:compressor")],
             deps=["generateur"]),
        dict(key="plaques_fer", x=4, y=0,
             title=("Plaques de fer", "Iron Plates"),
             desc=[("Premières plaques, pour le haut fourneau étrionique, et plus tard par dizaines pour la "
                    "station spatiale.",
                    "First plates, for the etrionic blast furnace, and later by the dozen for the space "
                    "station.")],
             tasks=[("item", "ad_astra:iron_plate", 8)],
             deps=["compresseur"]),
        dict(key="haut_fourneau", x=6, y=0,
             title=("Haut fourneau étrionique", "Etrionic Blast Furnace"),
             desc=[("Un haut fourneau électrique à quatre cases, avec deux modes : fonte et alliage.",
                    "An electric blast furnace with four slots and two modes: blasting and alloying."),
                   ("En mode alliage, un lingot de fer et un charbon donnent un lingot d'&7acier Ad Astra&r. "
                    "Passe le mode dans son interface.",
                    "In alloying mode, an iron ingot and a coal make an &7Ad Astra steel ingot&r. Switch the mode "
                    "in its GUI.")],
             tasks=[("item", "ad_astra:etrionic_blast_furnace")],
             deps=["plaques_fer"]),
        dict(key="acier", x=8, y=0, shape="hexagon",
             title=("Acier", "Steel"),
             desc=[("La fusée de palier 1 est faite d'acier de bout en bout : six blocs pour la coque, plus des "
                    "plaques et des tiges partout. Compte large.",
                    "The tier 1 rocket is steel from top to bottom: six blocks for the hull, plus plates and rods "
                    "everywhere. Plan big."),
                   ("Automatise le haut fourneau avec une entrée fer + charbon : tu gagneras des heures.",
                    "Automate the furnace with an iron + coal input: you'll save hours.")],
             tasks=[("item", "ad_astra:steel_ingot", 32)],
             deps=["haut_fourneau"],
             rewards=[("xp", 100)]),
        dict(key="plaques_acier", x=10, y=0,
             title=("Plaques et tiges d'acier", "Steel Plates and Rods"),
             desc=[("Plaques au compresseur, tiges à l'établi. Elles servent aux réservoirs, au moteur, aux "
                    "ailerons, à la rampe et à la combinaison.",
                    "Plates from the compressor, rods at the crafting table. They go into tanks, the engine, "
                    "fins, the launch pad and the suit.")],
             tasks=[("item", "ad_astra:steel_plate", 16), ("item", "ad_astra:steel_rod", 8)],
             deps=["acier"]),
        dict(key="condensateur", x=6, y=-2.5, optional=True,
             title=("Condensateur étrionique", "Etrionic Capacitor"),
             desc=[("Un petit stockage d'énergie portatif. Clic droit pour l'activer, accroupi + clic droit pour "
                    "changer la façon dont il distribue.",
                    "A small portable energy store. Right-click to toggle it, sneak + right-click to change how "
                    "it distributes."),
                   ("Il entre aussi dans la recette de la combinaison à réaction et du normalisateur de gravité.",
                    "It also goes into the jet suit and the gravity normalizer.")],
             tasks=[("item", "ad_astra:etrionic_capacitor")],
             deps=["haut_fourneau"]),

        # ------------------------------------------------------------------ oxygène
        dict(key="reservoir_gaz", x=10, y=-2.5,
             title=("Réservoir de gaz", "Gas Tank"),
             desc=[("Le réservoir de gaz garde l'oxygène. Il entre dans la combinaison spatiale et le chargeur "
                    "d'oxygène.",
                    "The gas tank holds oxygen. It goes into the space suit and the oxygen loader.")],
             tasks=[("item", "ad_astra:gas_tank", 2)],
             deps=["plaques_acier"]),
        dict(key="equip_oxygene", x=12, y=-2.5,
             title=("Équipement à oxygène", "Oxygen Gear"),
             desc=[("Le cœur respiratoire de la combinaison, et une pièce du distributeur d'oxygène plus tard.",
                    "The suit's breathing heart, and later a part of the oxygen distributor."),
                   ("Fabrique aussi un ventilateur : il en faut dans le moteur et dans le chargeur.",
                    "Make a fan too: the engine and the loader need them.")],
             tasks=[("item", "ad_astra:oxygen_gear"), ("item", "ad_astra:fan", 2)],
             deps=["reservoir_gaz"]),
        dict(key="chargeur_oxygene", x=14, y=-2.5,
             title=("Chargeur d'oxygène", "Oxygen Loader"),
             desc=[("Il transforme l'eau en oxygène avec de l'énergie, puis remplit les combinaisons et les "
                    "réservoirs posés dans ses cases.",
                    "It turns water into oxygen with power, then fills suits and tanks placed in its slots."),
                   ("Branche-le sur une source d'eau infinie : tu ne veux jamais tomber à court là-haut.",
                    "Hook it to an infinite water source: you never want to run dry up there.")],
             tasks=[("item", "ad_astra:oxygen_loader")],
             deps=["equip_oxygene"]),
        dict(key="combinaison", x=16, y=-2.5, shape="hexagon",
             title=("Combinaison spatiale", "Space Suit"),
             desc=[("Casque, plastron, pantalon et bottes : la tenue complète te fournit de l'oxygène et te protège "
                    "du froid de l'espace.",
                    "Helmet, chestplate, pants and boots: the full set supplies oxygen and protects you from the "
                    "cold of space."),
                   ("Remplis le plastron au chargeur avant chaque voyage, et emporte un réservoir plein en "
                    "secours.",
                    "Fill the chestplate at the loader before every trip, and carry a full spare tank.")],
             tasks=[("item", "ad_astra:space_helmet"), ("item", "ad_astra:space_suit"),
                    ("item", "ad_astra:space_pants"), ("item", "ad_astra:space_boots")],
             deps=["chargeur_oxygene"],
             rewards=[("xp", 150)]),

        # ------------------------------------------------------------------ carburant
        dict(key="petrole", x=8, y=-5,
             title=("Pétrole", "Oil"),
             desc=[("Les puits de pétrole jaillissent dans les océans de l'Overworld. Un seau suffit à "
                    "remplir le premier réservoir, mais tu en voudras beaucoup plus.",
                    "Oil wells gush out of the Overworld's oceans. One bucket starts you off, but you'll want "
                    "far more."),
                   ("Une pompe d'un autre mod ou la base laser à fluide d'Industrial Foregoing peuvent aussi en "
                    "produire.",
                    "A pump from another mod or Industrial Foregoing's fluid laser base can produce it too.")],
             tasks=[("item", "ad_astra:oil_bucket")],
             deps=["generateur"]),
        dict(key="raffinerie", x=10, y=-5,
             title=("Raffinerie de carburant", "Fuel Refinery"),
             desc=[("Elle raffine le pétrole en carburant de fusée, volume pour volume, avec de l'énergie.",
                    "It refines oil into rocket fuel, one for one, using power."),
                   ("Clic droit sur une fusée accroupi pour ouvrir son réservoir et la remplir.",
                    "Sneak + right-click a rocket to open its tank and fill it.")],
             tasks=[("item", "ad_astra:fuel_refinery")],
             deps=["petrole", "plaques_acier"]),
        dict(key="carburant", x=12, y=-5,
             title=("Plein de carburant", "Full Tank"),
             desc=[("Remplis quelques seaux de carburant. Un aller-retour demande un plein, et la fusée ne "
                    "décolle pas à vide.",
                    "Fill a few buckets of fuel. Each trip needs a full load, and the rocket won't lift off "
                    "empty."),
                   ("Garde du carburant de réserve sur place : si tu te poses loin, tu repartiras de là.",
                    "Keep spare fuel on hand: if you land far away, you'll leave from there.")],
             tasks=[("item", "ad_astra:fuel_bucket", 3)],
             deps=["raffinerie"]),

        # ------------------------------------------------------------------ fusée 1
        dict(key="rampe", x=6, y=2.5,
             title=("Rampe de lancement", "Launch Pad"),
             desc=[("La fusée ne décolle que posée sur une rampe. Un signal de redstone lance automatiquement la "
                    "fusée qui s'y trouve.",
                    "A rocket only lifts off from a launch pad. A redstone signal launches the rocket on it "
                    "automatically."),
                   ("Pose-la en plein air, loin de tout ce qui brûle.",
                    "Put it in the open, away from anything flammable.")],
             tasks=[("item", "ad_astra:launch_pad")],
             deps=["plaques_acier"]),
        dict(key="coiffe", x=8, y=2.5,
             title=("Coiffe de fusée", "Rocket Nose Cone"),
             desc=[("Plaques d'acier et paratonnerre. Une seule par fusée, quel que soit le palier.",
                    "Steel plates and a lightning rod. One per rocket, whatever the tier.")],
             tasks=[("item", "ad_astra:rocket_nose_cone")],
             deps=["plaques_acier"]),
        dict(key="aileron", x=10, y=2.5,
             title=("Ailerons", "Rocket Fins"),
             desc=[("Quatre ailerons par fusée. Ils servent à tous les paliers : fais-en quelques-uns d'avance.",
                    "Four fins per rocket. They're used at every tier: make a few extra.")],
             tasks=[("item", "ad_astra:rocket_fin", 4)],
             deps=["plaques_acier"]),
        dict(key="moteur", x=12, y=2.5,
             title=("Moteur en acier", "Steel Engine"),
             desc=[("Un cadre de moteur (tiges et plaque d'acier), des plaques et un ventilateur. Chaque palier "
                    "de fusée a son moteur : acier, desh, ostrum, calorite.",
                    "An engine frame (steel rods and a plate), plates and a fan. Each rocket tier has its "
                    "engine: steel, desh, ostrum, calorite.")],
             tasks=[("item", "ad_astra:steel_engine")],
             deps=["plaques_acier", "equip_oxygene"]),
        dict(key="reservoir", x=14, y=2.5,
             title=("Réservoirs d'acier", "Steel Tanks"),
             desc=[("Deux réservoirs par fusée. Comme le moteur, ils changent de métal à chaque palier.",
                    "Two tanks per rocket. Like the engine, they change metal at each tier.")],
             tasks=[("item", "ad_astra:steel_tank", 2)],
             deps=["plaques_acier"]),
        dict(key="etabli", x=12, y=0, shape="gear",
             title=("Établi de la NASA", "NASA Workbench"),
             desc=[("C'est là qu'on assemble les fusées, pièce par pièce, selon le schéma affiché.",
                    "This is where rockets are assembled, piece by piece, following the shown layout."),
                   ("&cRecette du pack&r : &6plaques d'acier cémenté&r, levier, établi et un &6module "
                    "chimique&r, celui du chapitre 4 de « La filière ». La filière d'abord, l'espace ensuite.",
                    "&cPack recipe&r: &6Carburized Steel Plates&r, a lever, a crafting table and a &6Chemical "
                    "Module&r from chapter 4 of \"The Line\". The Line first, space second.")],
             tasks=[("item", "ad_astra:nasa_workbench")],
             deps=["plaques_acier"],
             rewards=[("xp", 150)]),
        dict(key="fusee_1", x=15.5, y=0, shape="gear", size=2,
             title=("Fusée de palier 1", "Tier 1 Rocket"),
             desc=[("Coiffe, six blocs d'acier, quatre ailerons, deux réservoirs et un moteur dans l'établi de la "
                    "NASA. Elle va jusqu'à la Lune et à l'orbite terrestre.",
                    "Nose cone, six steel blocks, four fins, two tanks and an engine in the NASA workbench. It "
                    "reaches the Moon and Earth orbit."),
                   ("Pose-la sur la rampe, fais le plein, monte dedans et appuie sur la touche de lancement. Ne "
                    "pars pas sans combinaison remplie !",
                    "Place it on the pad, fuel it, climb in and press the launch key. Don't leave without a "
                    "filled suit!")],
             tasks=[("item", "ad_astra:tier_1_rocket")],
             deps=["etabli", "coiffe", "aileron", "moteur", "reservoir"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ Lune
        dict(key="lune", x=18.5, y=0, shape="hexagon", size=1.5,
             title=("La Lune", "The Moon"),
             desc=[("Faible gravité, aucun air, un froid mortel : la combinaison est obligatoire. L'atterrissage "
                    "se fait en capsule, sous parachute.",
                    "Low gravity, no air, deadly cold: the suit is mandatory. You land in a capsule, under a "
                    "parachute."),
                   ("Note les coordonnées de ta fusée en arrivant et pose un coffre de survie près d'elle.",
                    "Write down your rocket's coordinates on arrival and leave a survival chest next to it.")],
             tasks=[("dim", "ad_astra:moon")],
             deps=["fusee_1", "combinaison", "carburant"],
             rewards=[("xp", 300)]),
        dict(key="glace", x=18.5, y=-2.5, optional=True,
             title=("Éclats de glace", "Ice Shards"),
             desc=[("Le minerai d'éclats de glace se trouve sur la Lune et sur Mars. Ces éclats deviennent du "
                    "carburant cryogénique plus tard.",
                    "Ice shard ore shows up on the Moon and Mars. The shards become cryo fuel later."),
                   ("Au passage, goûte le fromage lunaire : il existe vraiment.",
                    "While you're there, try the moon cheese: it's real.")],
             tasks=[("item", "ad_astra:ice_shard", 16)],
             deps=["lune"]),
        dict(key="desh", x=21, y=0,
             title=("Desh", "Desh"),
             desc=[("Le métal de la Lune. Fonds le desh brut pour obtenir des lingots, puis passe-les au "
                    "compresseur.",
                    "The Moon's metal. Smelt raw desh into ingots, then put them in the compressor."),
                   ("Il sert à la fusée de palier 2, aux distributeurs d'oxygène et à la station spatiale : "
                    "remplis bien tes poches avant de rentrer.",
                    "It goes into the tier 2 rocket, oxygen distributors and the space station: fill your "
                    "pockets before heading home.")],
             tasks=[("item", "ad_astra:desh_ingot", 32), ("item", "ad_astra:desh_plate", 8)],
             deps=["lune"],
             same_title=True),
        dict(key="station", x=21, y=-2.5,
             title=("Station spatiale", "Space Station"),
             desc=[("Depuis l'écran de choix des planètes, une orbite permet de construire une station : en "
                    "orbite terrestre, il faut 64 plaques de fer, 32 lingots d'acier, 32 lingots et 32 plaques "
                    "de desh dans ton inventaire.",
                    "From the planet selection screen, an orbit lets you build a station: in Earth orbit you need "
                    "64 iron plates, 32 steel ingots, 32 desh ingots and 32 desh plates in your inventory."),
                   ("Elle apparaît à la position indiquée et devient une halte où te poser ensuite.",
                    "It appears at the shown position and becomes a stop you can land on afterwards.")],
             tasks=[("dim", "ad_astra:earth_orbit"),
                    ("check", ("J'ai construit ma station", "I built my station"))],
             deps=["desh"],
             rewards=[("xp", 200)]),
        dict(key="distributeur", x=23.5, y=-2.5,
             title=("Distributeur d'oxygène", "Oxygen Distributor"),
             desc=[("Il remplit d'oxygène une pièce close et en règle la température. Plus de combinaison à "
                    "l'intérieur de ta base lunaire.",
                    "It fills a sealed room with oxygen and regulates its temperature. No more suit inside your "
                    "moon base."),
                   ("La pièce doit être parfaitement étanche : une seule fuite et il n'y arrive pas. Le capteur "
                    "d'oxygène et les conduits Ad Astra aident à tout vérifier.",
                    "The room must be fully sealed: one leak and it can't keep up. The oxygen sensor and Ad "
                    "Astra ducts help check everything.")],
             tasks=[("item", "ad_astra:oxygen_distributor")],
             deps=["desh"]),
        dict(key="gravite", x=23.5, y=-5, optional=True,
             title=("Normalisateur de gravité", "Gravity Normalizer"),
             desc=[("Il règle la gravité dans une zone close. Finis les sauts de trois blocs dans ta cuisine "
                    "lunaire.",
                    "It sets the gravity in a sealed area. No more three-block jumps in your lunar kitchen.")],
             tasks=[("item", "ad_astra:gravity_normalizer")],
             deps=["distributeur"]),
        dict(key="rover", x=21, y=-5, optional=True,
             title=("Rover", "Rover"),
             desc=[("Un véhicule tout-terrain à moteur de desh, avec radio. Pratique pour fouiller la Lune sans "
                    "s'épuiser à pied.",
                    "An all-terrain vehicle with a desh engine and a radio. Handy for exploring the Moon without "
                    "wearing yourself out."),
                   ("Il roule au carburant : fais le plein avant de partir.",
                    "It runs on fuel: fill it up before heading out.")],
             tasks=[("item", "ad_astra:tier_1_rover")],
             deps=["desh"],
             same_title=True),

        # ------------------------------------------------------------------ Mars
        dict(key="fusee_2", x=23.5, y=0, shape="gear", size=1.5,
             title=("Fusée de palier 2", "Tier 2 Rocket"),
             desc=[("Même plan que la première, mais en desh : six blocs de desh, deux réservoirs et un moteur "
                    "en desh. Direction Mars.",
                    "Same layout as the first, but in desh: six desh blocks, two desh tanks and a desh engine. "
                    "Next stop: Mars.")],
             tasks=[("item", "ad_astra:tier_2_rocket")],
             deps=["desh"],
             rewards=[("xp", 300)]),
        dict(key="mars", x=23.5, y=3.5, shape="hexagon", size=1.5,
             title=("Mars", "Mars"),
             desc=[("Sable rouge, tempêtes, pas d'air et des raptors martiens peu accueillants. Garde la "
                    "combinaison.",
                    "Red sand, storms, no air and unfriendly martian raptors. Keep the suit on."),
                   ("Cherche l'ostrum dans la roche martienne : c'est lui qui t'ouvrira le palier suivant.",
                    "Look for ostrum in the martian rock: it unlocks the next tier.")],
             tasks=[("dim", "ad_astra:mars")],
             deps=["fusee_2"],
             same_title=True,
             rewards=[("xp", 300)]),
        dict(key="ostrum", x=21, y=3.5,
             title=("Ostrum", "Ostrum"),
             desc=[("Le métal violet de Mars. Lingots et plaques d'ostrum pour la fusée de palier 3, la "
                    "combinaison en netherite et le congélateur cryogénique.",
                    "Mars' purple metal. Ostrum ingots and plates for the tier 3 rocket, the netherite suit and "
                    "the cryo freezer.")],
             tasks=[("item", "ad_astra:ostrum_ingot", 32), ("item", "ad_astra:ostrum_plate", 8)],
             deps=["mars"],
             same_title=True),
        dict(key="cryo", x=21, y=5.5, optional=True,
             title=("Carburant cryogénique", "Cryo Fuel"),
             desc=[("Le congélateur cryogénique transforme glace, glace compacte ou éclats de glace en "
                    "carburant cryogénique, trois fois plus efficace que le carburant ordinaire.",
                    "The cryo freezer turns ice, packed ice or ice shards into cryo fuel, three times as "
                    "efficient as regular fuel."),
                   ("Idéal pour les longs voyages vers Glacio.",
                    "Ideal for the long trips to Glacio.")],
             tasks=[("item", "ad_astra:cryo_freezer"), ("item", "ad_astra:cryo_fuel_bucket")],
             deps=["ostrum"]),
        dict(key="fusee_3", x=18.5, y=3.5, shape="gear", size=1.5,
             title=("Fusée de palier 3", "Tier 3 Rocket"),
             desc=[("La version ostrum : blocs, réservoirs et moteur en ostrum. Elle atteint Vénus et Mercure, "
                    "les deux fournaises du système.",
                    "The ostrum version: ostrum blocks, tanks and engine. It reaches Venus and Mercury, the "
                    "system's two furnaces.")],
             tasks=[("item", "ad_astra:tier_3_rocket")],
             deps=["ostrum"],
             rewards=[("xp", 300)]),

        # ------------------------------------------------------------------ Vénus et Mercure
        dict(key="netherite", x=16, y=5.5,
             title=("Combinaison en netherite", "Netherite Space Suit"),
             desc=[("Sur Vénus et Mercure, la chaleur tue en quelques secondes. La combinaison en netherite "
                    "(pièces de netherite, plaques d'ostrum, grand réservoir) t'en protège.",
                    "On Venus and Mercury, the heat kills in seconds. The netherite suit (netherite pieces, "
                    "ostrum plates, a large gas tank) protects you."),
                   ("Fabrique les quatre pièces avant de partir : une seule manquante suffit à rôtir.",
                    "Craft all four pieces before you go: one missing is enough to roast.")],
             tasks=[("item", "ad_astra:netherite_space_helmet"), ("item", "ad_astra:netherite_space_suit"),
                    ("item", "ad_astra:netherite_space_pants"), ("item", "ad_astra:netherite_space_boots")],
             deps=["ostrum"],
             rewards=[("xp", 150)]),
        dict(key="venus", x=18.5, y=7, shape="hexagon", size=1.5,
             title=("Vénus", "Venus"),
             desc=[("Plus de 400 °C, une gravité proche de la Terre et une faune hostile (creepers soufrés, "
                    "pygros…). Combinaison en netherite obligatoire.",
                    "Over 400 °C, near-Earth gravity and hostile wildlife (sulfur creepers, pygros…). Netherite "
                    "suit required."),
                   ("Vénus cache la calorite, le métal du dernier palier.",
                    "Venus hides calorite, the last tier's metal.")],
             tasks=[("dim", "ad_astra:venus")],
             deps=["fusee_3", "netherite"],
             rewards=[("xp", 300)]),
        dict(key="calorite", x=21, y=8,
             title=("Calorite", "Calorite"),
             desc=[("Le métal rouge de Vénus, pour la fusée de palier 4 et la combinaison à réaction.",
                    "Venus' red metal, for the tier 4 rocket and the jet suit."),
                   ("Ramène de quoi faire six blocs, deux réservoirs et un moteur, plus une marge.",
                    "Bring back enough for six blocks, two tanks and an engine, plus a margin.")],
             tasks=[("item", "ad_astra:calorite_ingot", 32), ("item", "ad_astra:calorite_plate", 8)],
             deps=["venus"],
             same_title=True),
        dict(key="mercure", x=16, y=8, optional=True,
             title=("Mercure", "Mercury"),
             desc=[("Brûlante et désolée, mais baignée de soleil : les panneaux solaires y produisent bien plus "
                    "qu'ailleurs.",
                    "Scorching and barren, but bathed in sunlight: solar panels produce far more there than "
                    "anywhere else."),
                   ("Même tenue que pour Vénus, et un aller simple ne pardonne pas : prends du carburant pour "
                    "le retour.",
                    "Same outfit as Venus, and a one-way trip is unforgiving: bring fuel for the way back.")],
             tasks=[("dim", "ad_astra:mercury")],
             deps=["fusee_3", "netherite"],
             rewards=[("xp", 250)]),

        # ------------------------------------------------------------------ Glacio
        dict(key="fusee_4", x=23.5, y=8, shape="gear", size=1.5,
             title=("Fusée de palier 4", "Tier 4 Rocket"),
             desc=[("La fusée en calorite, la seule capable de quitter le système solaire.",
                    "The calorite rocket, the only one able to leave the solar system.")],
             tasks=[("item", "ad_astra:tier_4_rocket")],
             deps=["calorite"],
             rewards=[("xp", 300)]),
        dict(key="glacio", x=23.5, y=10, shape="diamond", size=1.5,
             title=("Glacio", "Glacio"),
             desc=[("Une planète glacée autour de Proxima du Centaure. Bonne nouvelle : l'air y est respirable. "
                    "Mauvaise : il fait froid et les béliers glaciens ne plaisantent pas.",
                    "An icy planet around Proxima Centauri. Good news: the air is breathable. Bad news: it's cold "
                    "and glacian rams don't joke around."),
                   ("Ses minerais sont ceux de l'Overworld version givrée : une bonne base pour une colonie.",
                    "Its ores are the Overworld's, frozen over: a fine spot for a colony.")],
             tasks=[("dim", "ad_astra:glacio")],
             deps=["fusee_4"],
             same_title=True,
             rewards=[("xp", 500)]),
        dict(key="jet", x=18.5, y=10, shape="octagon",
             title=("Combinaison à réaction", "Jet Suit"),
             desc=[("La combinaison ultime : plaques de calorite, moteur et réservoir en calorite, condensateurs "
                    "étrioniques, montée sur la combinaison en netherite. Elle te propulse dans les airs.",
                    "The ultimate suit: calorite plates, a calorite engine and tank, etrionic capacitors, built "
                    "on the netherite suit. It propels you through the air."),
                   ("Elle fonctionne à l'énergie : recharge-la avant chaque sortie.",
                    "It runs on power: charge it before every outing.")],
             tasks=[("item", "ad_astra:jet_suit")],
             deps=["calorite"],
             rewards=[("xp", 300)]),
    ],
)
