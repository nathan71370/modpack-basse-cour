"""Onglet Mahou Tsukai (magie de sang, parchemins et armes légendaires)."""

CHAPTER = dict(
    id="mahoutsukai",
    group="magie",
    title="Mahou Tsukai",
    subtitle=("Cercles de sang, parchemins et lames légendaires", "Blood circles, scrolls and legendary blades"),
    icon="mahoutsukai:guidebook",
    quests=[
        # ------------------------------------------------------------ bases
        dict(key="guide", x=0, y=0, shape="hexagon", size=1.5,
             title=("Le compendium", "The Knowledge Compendium"),
             desc=[("Cuir, papier et colorant rouge : le guide du mod. Il explique chaque sort, son coût en mana et sa recette.",
                    "Leather, paper and red dye: the mod's guide. It explains every spell, its mana cost and its recipe."),
                   ("Les combinaisons exactes de poudres pour chaque sort sont aussi visibles dans JEI, catégories "
                    "« Mahoujin » et « Mahou Scrolls ».",
                    "The exact powder combinations for each spell are also shown in JEI, under the "
                    "\"Mahoujin\" and \"Mahou Scrolls\" categories.")],
             tasks=[("item", "mahoutsukai:guidebook")],
             rewards=[("xp", 50), ("item", "minecraft:paper", 8)]),
        dict(key="dague", x=2, y=0,
             title=("Le premier cercle de sang", "The First Blood Circle"),
             desc=[("Un mage dessine avec son propre sang : prends un coup, puis appuie vite sur la touche du mod pour tracer "
                    "un cercle au sol. Une barre « Mahou » apparaît alors : c'est ta mana.",
                    "A mage draws with their own blood: take a hit, then quickly press the mod's keybind to draw "
                    "a circle on the ground. A \"Mahou\" bar appears: that's your mana."),
                   ("La dague sert à te blesser proprement plutôt que de sauter d'une falaise. Vérifie la touche dans les contrôles.",
                    "The dagger lets you hurt yourself cleanly instead of jumping off a cliff. Check the keybind in the controls.")],
             tasks=[("item", "mahoutsukai:dagger"),
                    ("check", ("J'ai tracé un cercle de sang", "I drew a blood circle"))],
             deps=["guide"]),
        dict(key="marteau", x=4, y=-1.5,
             title=("Le marteau", "The Hammer"),
             desc=[("La magie demande trois catalyseurs en poudre. Le marteau (pierre, ficelle, bâtons) écrase un lingot, une gemme "
                    "ou une perle en une poudre.",
                    "Magic needs three powdered catalysts. The hammer (cobblestone, string, sticks) crushes an ingot, a gem "
                    "or a pearl into one powder."),
                   ("Commence par la poudre de fer et la poudre d'or, les moins chères.",
                    "Start with iron and gold powder, the cheapest ones.")],
             tasks=[("item", "mahoutsukai:hammer"), ("item", "mahoutsukai:powdered_iron", 3),
                    ("item", "mahoutsukai:powdered_gold", 3)],
             deps=["dague"]),
        dict(key="mortier", x=6, y=-3,
             title=("Mortier et pilon", "Mortar and Pestle"),
             desc=[("Le mortier (briques et diamant) et le pilon (diamants et bâtons) assemblés donnent deux poudres par objet "
                    "au lieu d'une. Il coûte quatre diamants, mais il est vite rentabilisé sur la poudre de diamant.",
                    "The mortar (bricks and a diamond) and pestle (diamonds and sticks) combined give two powders per item "
                    "instead of one. It costs four diamonds, but pays off quickly on diamond powder."),
                   ("Il ne s'use pas : c'est un achat définitif.",
                    "It doesn't wear out: a one-time purchase.")],
             tasks=[("item", "mahoutsukai:mortar_and_pestle")],
             deps=["marteau"],
             rewards=[("xp", 100)]),
        dict(key="ecoles", x=6, y=0, shape="diamond", size=1.25,
             title=("Les sept écoles", "The Seven Schools"),
             desc=[("Chaque catalyseur correspond à une école : fer pour les frontières, perle de l'Ender pour le déplacement, "
                    "diamant pour la projection, émeraude pour l'échange, or pour le mystique, quartz pour l'intelligence, "
                    "œil de l'Ender pour les yeux mystiques.",
                    "Each catalyst matches a school: iron for boundaries, ender pearl for displacement, diamond for projection, "
                    "emerald for exchange, gold for mystic, quartz for intelligence, eye of ender for mystic eyes."),
                   ("Un sort se lance en posant trois poudres dans un cercle de sang (clic droit avec la poudre sur le cercle).",
                    "A spell is cast by putting three powders into a blood circle (right-click the circle with the powder).")],
             tasks=[("item", "mahoutsukai:powdered_ender"), ("item", "mahoutsukai:powdered_diamond"),
                    ("item", "mahoutsukai:powdered_emerald"), ("item", "mahoutsukai:powdered_quartz"),
                    ("item", "mahoutsukai:powdered_eye")],
             deps=["marteau"],
             rewards=[("xp", 100)]),
        dict(key="tissu", x=8, y=0, shape="gear", size=1.5,
             title=("Tissu à sorts et premier parchemin", "Spell Cloth and First Scroll"),
             desc=[("Laine blanche et dague donnent quatre tissus à sorts. Pose un tissu au sol, trace ton cercle de sang dessus, "
                    "ajoute les trois poudres : tu obtiens un parchemin que tu peux lancer plus tard.",
                    "White wool and a dagger give four spell cloths. Lay a cloth on the ground, draw your blood circle on it, "
                    "add the three powders: you get a scroll you can cast later."),
                   ("Sans tissu, le sort devient un cercle fixe posé au sol. Commence par le Renforcement : il rend l'objet du premier "
                    "emplacement temporairement incassable et plus puissant, et ouvre plusieurs armes secrètes.",
                    "Without cloth, the spell becomes a fixed circle on the floor. Start with Strengthening: it makes the item in your "
                    "first slot temporarily unbreakable and stronger, and unlocks several secret weapons.")],
             tasks=[("item", "mahoutsukai:spell_cloth", 4), ("item", "mahoutsukai:scroll_strengthening")],
             deps=["ecoles"],
             rewards=[("xp", 150), ("item", "minecraft:white_wool", 8)]),
        dict(key="mana", x=8, y=3,
             title=("Faire grandir sa mana", "Growing Your Mana"),
             desc=[("Utiliser de la mana augmente ta réserve maximale, comme un muscle. Elle se recharge doucement selon ta faim, "
                    "et beaucoup pendant le sommeil : dors souvent.",
                    "Using mana raises your maximum pool, like a muscle. It refills slowly depending on your hunger, "
                    "and a lot while sleeping: sleep often."),
                   ("L'accordeur (or et lapis) combiné à un diamant ou une émeraude donne une gemme accordée : clic droit pour y "
                    "stocker de la mana, que les sorts puisent automatiquement.",
                    "The attuner (gold and lapis) combined with a diamond or emerald gives an attuned gem: right-click to store "
                    "mana in it, which spells draw from automatically.")],
             tasks=[("item", "mahoutsukai:attuned_diamond")],
             deps=["tissu"]),
        dict(key="codex_mystique", x=10, y=1.5,
             title=("Code mystique", "Mystic Code"),
             desc=[("Il range trois piles de parchemins. Accroupi + clic droit ouvre l'inventaire, la touche du mod change de parchemin, "
                    "clic droit lance celui sélectionné.",
                    "It holds three stacks of scrolls. Sneak + right-click opens it, the mod's keybind switches scrolls, "
                    "right-click casts the selected one."),
                   ("Plus de parchemins éparpillés dans la barre rapide : c'est la baguette du mage pressé.",
                    "No more scrolls scattered across your hotbar: the busy mage's wand.")],
             tasks=[("item", "mahoutsukai:mystic_code")],
             deps=["tissu"]),

        # ------------------------------------------------------------ fées et circuits
        dict(key="vue_fee", x=10, y=-3,
             title=("Yeux de la vue féerique", "Mystic Eyes of Fay Sight"),
             desc=[("Ce parchemin te fait voir les lignes telluriques et les fées, invisibles autrement. Près d'une ligne ou d'un nœud, "
                    "ta mana se régénère bien plus vite.",
                    "This scroll lets you see leylines and the Fae, otherwise invisible. Near a leyline or leypoint, "
                    "your mana regenerates much faster."),
                   ("Note les nœuds proches de ta base : c'est là qu'il faut faire ta magie.",
                    "Note the leypoints near your base: that's where to do your magic.")],
             tasks=[("item", "mahoutsukai:scroll_fay_sight")],
             deps=["tissu"]),
        dict(key="fees", x=12, y=-3,
             title=("Essence de fée", "Fae Essence"),
             desc=[("Les fées rôdent près des lignes telluriques et adorent la magie pratiquée sur un nœud. Abats-en une pour son essence.",
                    "The Fae roam near leylines and love magic performed on a leypoint. Take one down for its essence."),
                   ("Un cercle tracé avec de l'essence de fée peut être utilisé par n'importe quel joueur : pratique pour partager un sort "
                    "avec tes amis. Évite le gâteau de fée si tu veux encore en croiser.",
                    "A circle drawn with fae essence can be used by any player: handy to share a spell with your friends. "
                    "Avoid the faecake if you still want to meet them.")],
             tasks=[("kill", "mahoutsukai:fae_entity"), ("item", "mahoutsukai:fae_essence", 9)],
             deps=["vue_fee"]),
        dict(key="circuit", x=14, y=-3, shape="diamond",
             title=("Circuit de mana", "Mana Circuit"),
             desc=[("Huit essences de fée autour d'une poudre d'émeraude. Ce bloc stocke de la mana utilisable quand tu es à côté. "
                    "Le premier qui fait clic droit dessus en devient propriétaire ; clic droit pour le remplir, accroupi pour l'allumer.",
                    "Eight fae essence around an emerald powder. This block stores mana you can use while nearby. "
                    "The first player to right-click it owns it; right-click to fill it, sneak to toggle it."),
                   ("Clic droit avec une essence de fée l'ouvre aux autres joueurs.",
                    "Right-click with fae essence to open it to other players.")],
             tasks=[("item", "mahoutsukai:mana_circuit")],
             deps=["fees"],
             rewards=[("xp", 150)]),
        dict(key="magitech", x=16, y=-3,
             title=("Circuit magitech", "Magitech Mana Circuit"),
             desc=[("La version technique du circuit : fer et poudre d'émeraude, sans essence de fée.",
                    "The technical take on the circuit: iron and emerald powder, no fae essence."),
                   ("Pratique pour une batterie de mana près d'un nœud tellurique. Les vers de kodoku brûlés à côté la remplissent.",
                    "Handy for a mana battery near a leypoint. Kodoku worms burned nearby fill it up.")],
             tasks=[("item", "mahoutsukai:mana_circuit_magitech")],
             deps=["circuit"]),
        dict(key="premier_sort", x=14, y=-5.5,
             title=("Code mystique - Première Sorcellerie", "Mystic Code - First Sorcery"),
             desc=[("Variante du code mystique qui a une durabilité, mais permet de réutiliser les parchemins qu'il contient au lieu de les consommer.",
                    "A variant of the mystic code with limited durability, but it reuses the scrolls it holds instead of consuming them."),
                   ("Garnis-le de tes sorts les plus chers : chaque lancer économisé vaut son pesant de diamants.",
                    "Load it with your most expensive spells: every saved cast is worth its weight in diamonds.")],
             tasks=[("item", "mahoutsukai:mystic_code_first_sorcery")],
             deps=["fees", "codex_mystique", "mortier"],
             rewards=[("xp", 200)]),

        # ------------------------------------------------------------ écoles
        dict(key="frontiere", x=4, y=4,
             title=("Frontières", "Boundaries"),
             desc=[("École du fer : des sorts de zone autour d'un cercle posé, qui drainent ta mana tant qu'ils sont actifs. "
                    "Clic droit pour les allumer ou les éteindre, un signal de redstone inverse leur état.",
                    "Iron school: area spells around a placed circle, draining your mana while active. "
                    "Right-click to toggle them, a redstone signal inverts their state."),
                   ("La frontière d'absorption de vie draine les monstres proches et te rend vie, faim puis mana : idéale pour une ferme.",
                    "The drain life boundary saps nearby mobs and gives you health, hunger then mana: ideal for a mob farm.")],
             tasks=[("item", "mahoutsukai:scroll_boundary_drain_life")],
             deps=["tissu"]),
        dict(key="deplacement", x=4, y=6,
             title=("Déplacement", "Displacement"),
             desc=[("École de la perle de l'Ender : téléportation. L'Ascension t'envoie au plus haut bloc solide au-dessus de toi, "
                    "parfait pour sortir d'une mine.",
                    "Ender pearl school: teleportation. Ascension sends you to the highest solid block above you, "
                    "perfect to get out of a mine."),
                   ("Le déplacement de projectile te téléporte à ta dernière flèche : un arc devient un grappin.",
                    "Projectile displacement teleports you to your last arrow: a bow becomes a grappling hook.")],
             tasks=[("item", "mahoutsukai:scroll_ascension")],
             deps=["tissu"]),
        dict(key="projection", x=6, y=6,
             title=("Projection", "Projection"),
             desc=[("École du diamant. Le premier usage du parchemin mémorise l'outil ou l'arme que tu regardes ; les suivants t'en "
                    "donnent une copie à durabilité limitée.",
                    "Diamond school. The scroll's first use memorizes the tool or weapon you are looking at; later uses give you "
                    "a copy with limited durability."),
                   ("Mémorise ta meilleure épée enchantée : tu ne seras plus jamais désarmé.",
                    "Memorize your best enchanted sword: you'll never be unarmed again.")],
             tasks=[("item", "mahoutsukai:scroll_projection")],
             deps=["tissu"]),
        dict(key="tresor", x=6, y=8, shape="diamond",
             title=("Projection du trésor", "Treasury Projection"),
             desc=[("Le parchemin donne un gantelet qui projette les armes et outils de ton inventaire et de ton coffre de l'Ender "
                    "vers le bloc visé. Accroupi + clic droit change de mode : tir en zone ou chaînes qui ligotent la cible.",
                    "The scroll gives a gauntlet that hurls the weapons and tools in your inventory and ender chest "
                    "at the targeted block. Sneak + right-click switches mode: area barrage or chains that bind the target."),
                   ("Chaque arme projetée coûte de la mana : remplis tes gemmes avant un combat de boss.",
                    "Each projected weapon costs mana: fill your gems before a boss fight.")],
             tasks=[("item", "mahoutsukai:treasury_projection_gauntlet")],
             deps=["projection", "mana"],
             rewards=[("xp", 200)]),
        dict(key="echange", x=8, y=6,
             title=("Échange", "Exchange"),
             desc=[("École de l'émeraude : des échanges qui rendent ou produisent de la mana. L'échange de dégâts convertit "
                    "un certain nombre de coups reçus en mana.",
                    "Emerald school: trades that refund or generate mana. Damage exchange converts "
                    "a set number of hits you take into mana."),
                   ("L'échange d'immunité annule les dégâts répétés d'une même source mais double ceux d'une source différente : "
                    "parfait contre un boss qui n'a qu'une attaque.",
                    "Immunity exchange cancels repeated damage from one source but doubles damage from a new one: "
                    "perfect against a boss with a single attack.")],
             tasks=[("item", "mahoutsukai:scroll_damage_exchange")],
             deps=["tissu"]),
        dict(key="mystique", x=10, y=6,
             title=("Mystique : Gandr", "Mystic: Gandr"),
             desc=[("École de l'or. Le Gandr est une malédiction primitive qui puise un pourcentage de ta réserve : plus tu as de mana, "
                    "plus le tir fait mal. Il purge aussi tes effets négatifs.",
                    "Gold school. Gandr is a primeval curse that draws a share of your pool: the more mana you have, "
                    "the harder it hits. It also cleanses your negative effects."),
                   ("Le sort qui grandit avec toi : garde-le dans ton code mystique.",
                    "The spell that grows with you: keep it in your mystic code.")],
             tasks=[("item", "mahoutsukai:scroll_gandr")],
             deps=["tissu"]),
        dict(key="baton", x=10, y=8, shape="diamond",
             title=("Bâton de condensation explosive", "Mystic Staff of Explosive Mana Condensation"),
             desc=[("Le parchemin invoque un bâton à longue charge qui provoque une énorme explosion. Accroupi + clic droit passe en mode "
                    "explosions multiples, puis en mode rayon qui détruit les blocs touchés.",
                    "The scroll summons a staff with a long charge that causes a huge explosion. Sneak + right-click switches to "
                    "multiple explosions, then to a beam mode that destroys the blocks it touches."),
                   ("À ne jamais utiliser près de la base. Jamais.",
                    "Never use it near the base. Never.")],
             tasks=[("item", "mahoutsukai:mystic_staff")],
             deps=["mystique", "mana"],
             rewards=[("xp", 200)]),
        dict(key="rho_aias", x=12, y=6,
             title=("Rho Aias", "Rho Aias"), same_title=True,
             desc=[("Un grand bouclier apparaît devant toi : les monstres rebondissent dessus et la plupart des projectiles disparaissent.",
                    "A large shield appears in front of you: mobs bounce off it and most projectiles vanish."),
                   ("Accroupi, tu peux toi-même rebondir dessus. Indispensable contre un mur de squelettes.",
                    "Sneaking, you can bounce on it yourself. A must against a wall of skeletons.")],
             tasks=[("item", "mahoutsukai:scroll_rho_aias")],
             deps=["mystique"]),
        dict(key="intelligence", x=12, y=4,
             title=("Intelligence : familier", "Intelligence: Familiar"),
             desc=[("École du quartz. Le familier invoqué te signale les joueurs, monstres et blocs intéressants qu'il voit, "
                    "et garde chargés les tronçons autour de lui.",
                    "Quartz school. The summoned familiar reports interesting players, mobs and blocks it sees, "
                    "and keeps the chunks around it loaded."),
                   ("Clic droit sur lui avec un bloc pour qu'il ne signale que ce bloc : un détecteur de minerai ambulant.",
                    "Right-click it with a block so it only reports that block: a walking ore detector.")],
             tasks=[("item", "mahoutsukai:scroll_summon_familiar")],
             deps=["tissu"]),
        dict(key="yeux", x=14, y=4, shape="diamond",
             title=("Yeux mystiques", "Mystic Eyes"),
             desc=[("École de l'œil de l'Ender. Les yeux de l'entrave figent toute créature qui croise ton regard ; un joueur peut "
                    "s'échapper en détournant les yeux.",
                    "Eye of ender school. The eyes of binding freeze any creature that meets your gaze; a player can "
                    "escape by looking away."),
                   ("D'autres yeux suivent : clairvoyance, réversion (retire les protections des monstres), flamme noire, collecte de la mort.",
                    "More eyes follow: clairvoyance, reversion (strips mobs' protections), black flame, death collection.")],
             tasks=[("item", "mahoutsukai:scroll_mystic_eyes")],
             deps=["tissu"]),
        dict(key="yeux_mort", x=16, y=4,
             title=("Yeux de la collecte de la mort", "Eyes of Death Collection"),
             desc=[("Actifs, ils collectent des âmes à chaque mort que tu regardes. Avec assez d'âmes, ta propre mort est évitée, "
                    "même quand les yeux sont éteints.",
                    "While active, they collect souls from every death you watch. With enough souls, your own death is prevented, "
                    "even when the eyes are off."),
                   ("Un totem d'immortalité rechargeable : active-les devant ta ferme à monstres.",
                    "A rechargeable totem of undying: switch them on in front of your mob farm.")],
             tasks=[("item", "mahoutsukai:scroll_death_collection")],
             deps=["yeux"]),

        # ------------------------------------------------------------ armes légendaires
        dict(key="caliburn", x=12, y=0, shape="hexagon", size=1.5,
             title=("Caliburn", "Caliburn"), same_title=True,
             desc=[("Le cercle de consolidation du pouvoir, posé au sol, fait grandir un lac (chaque croissance coûte de la mana). "
                    "Lac plein, jettes-y une épée enchantée : elle en ressort Caliburn, épée sainte dont les dégâts suivent ses enchantements.",
                    "The power consolidation circle, placed on the floor, grows a lake (each growth costs mana). "
                    "Once the lake is full, throw in an enchanted sword: it comes back as Caliburn, a holy sword whose damage follows its enchantments."),
                   ("Les morts-vivants la fuient. Plus l'épée est « sainte », mieux c'est ; on peut la ré-enchanter et recommencer.",
                    "The undead flee from it. The holier the sword, the better; you can re-enchant it and repeat.")],
             tasks=[("item", "mahoutsukai:caliburn")],
             deps=["tissu", "mana"],
             rewards=[("xp", 300)]),
        dict(key="morgan", x=14, y=0, optional=True,
             title=("Morgan", "Morgan"), same_title=True,
             desc=[("La version corrompue de Caliburn : elle naît quand on tue avec Caliburn son compagnon le plus fidèle. "
                    "Elle se renforce ensuite en tuant des innocents, villageois en tête.",
                    "The corrupted version of Caliburn: it is born when you kill your most loyal companion with Caliburn. "
                    "It then grows stronger by killing innocents, villagers first."),
                   ("Puissante, mais ton chien t'en voudra. Quête facultative, et franchement déconseillée.",
                    "Powerful, but your dog will hold a grudge. Optional quest, and honestly not recommended.")],
             tasks=[("item", "mahoutsukai:morgan")],
             deps=["caliburn"]),
        dict(key="clarent", x=14, y=-1.5,
             title=("Clarent", "Clarent"), same_title=True,
             desc=[("Fais clic droit avec une épée renforcée en te tenant dans le souffle du dragon. Clarent frappe avec les dégâts "
                    "de l'arme de son adversaire, pare les coups et les rend à l'attaque suivante.",
                    "Right-click with a strengthened sword while standing in dragon's breath. Clarent deals the damage "
                    "of its opponent's weapon, blocks blows and returns them on the next attack."),
                   ("Ses blessures mortelles font souffrir la cible si elle bouge trop vite. Prévois la sortie dans l'End.",
                    "Its mortal wounds hurt the target if it moves too fast. Plan it for your End trip.")],
             tasks=[("item", "mahoutsukai:clarent")],
             deps=["caliburn"],
             rewards=[("xp", 250)]),
        dict(key="emrys", x=16, y=1.5,
             title=("Emrys", "Emrys"), same_title=True,
             desc=[("Fais-toi frapper par la foudre en tenant un bâton renforcé. Emrys se tient dans la main secondaire et électrise "
                    "ta main vide, tes armes de mêlée et certains projectiles.",
                    "Get struck by lightning while holding a strengthened stick. Emrys goes in the off-hand and electrifies "
                    "your empty hand, melee weapons and some projectiles."),
                   ("Un trident Canalisation pendant un orage fera l'affaire pour la foudre.",
                    "A Channeling trident during a thunderstorm will provide the lightning.")],
             tasks=[("item", "mahoutsukai:staff_emrys")],
             deps=["tissu"],
             rewards=[("xp", 200)]),
        dict(key="nobu", x=16, y=-1, optional=True,
             title=("Nobu", "Nobu"), same_title=True,
             desc=[("Touche un ennemi situé à 200 blocs avec un arc renforcé. Nobu verrouille plusieurs cibles et invoque des escouades "
                    "d'armes qui tirent à ta place.",
                    "Hit an enemy 200 blocks away with a strengthened bow. Nobu locks onto several targets and summons squads "
                    "of guns that fire for you."),
                   ("Chaque balle coûte de la mana. Une plaine plate et un monstre immobile aident beaucoup.",
                    "Each bullet costs mana. A flat plain and a motionless mob help a lot.")],
             tasks=[("item", "mahoutsukai:nobu")],
             deps=["emrys"]),
        dict(key="rippers", x=18, y=4, optional=True,
             title=("Les Rippers", "The Rippers"),
             desc=[("Le parchemin de dissimulation de présence donne deux lames faites pour être maniées à deux mains. "
                    "Clic droit crée un épais brouillard ; frapper dans le dos inflige un bonus de dégâts.",
                    "The presence concealment scroll gives two blades meant for dual wielding. "
                    "Right-click creates a thick fog; striking from behind deals bonus damage."),
                   ("Ton invisibilité saute brièvement à chaque attaque, puis revient.",
                    "Your invisibility drops briefly after each attack, then comes back.")],
             tasks=[("item", "mahoutsukai:theripper")],
             deps=["intelligence"]),
        dict(key="kodoku", x=18, y=-3, optional=True,
             title=("Kodoku", "Kodoku"), same_title=True,
             desc=[("Terre, carotte, pommes de terre, chair et verrue : un pot de vers de kodoku. Chaque monstre qui tue gagne en kodoku ; "
                    "les vers absorbent l'essence des plus forts.",
                    "Dirt, carrot, potatoes, flesh and wart: a pot of kodoku worms. Every mob that kills grows its kodoku; "
                    "the worms absorb the essence of the strongest."),
                   ("Brûlés près d'un circuit, les vers donnent de la mana ; sous un cercle de divination, ils alimentent la magie sympathique.",
                    "Burned near a circuit, the worms give mana; under a scrying circle, they fuel sympathetic magic.")],
             tasks=[("item", "mahoutsukai:kodoku")],
             deps=["magitech"]),
        dict(key="william", x=18, y=-5.5, optional=True,
             title=("La plume a du pouvoir", "The Pen Has Power"),
             desc=[("Écris un livre, renforce-le et pose-le sur un pupitre : il devient un artefact dont la force dépend du style "
                    "(mots, ponctuation, variété) et de la renommée (lu par d'autres joueurs, échangé avec des villageois).",
                    "Write a book, strengthen it and place it on a lectern: it becomes an artifact whose strength depends on its style "
                    "(words, punctuation, variety) and fame (read by other players, traded with villagers)."),
                   ("Un bon style donne William, qui nourrit les circuits ; un mauvais donne un artefact qui draine la mana de tous. "
                    "Soigne ta prose.",
                    "Good style gives William, which feeds circuits; bad style gives an artifact that drains everyone's mana. "
                    "Mind your prose.")],
             tasks=[("item", "mahoutsukai:william")],
             deps=["kodoku"]),
        dict(key="marble", x=20, y=0, shape="octagon", size=1.5,
             title=("Le Reality Marble", "The Reality Marble"),
             desc=[("Le sommet de la magie : ce parchemin t'emmène, toi et la cible que tu regardes, dans ton propre monde. "
                    "Avec une cible, l'un des deux doit mourir pour que l'autre ressorte ; seul, il suffit de prendre un coup.",
                    "The peak of magic: this scroll takes you, and the target you are looking at, into your own world. "
                    "With a target, one of you must die for the other to leave; alone, taking a hit is enough."),
                   ("Un duel sans fuite possible. Prépare ta mana, ta Caliburn et tes yeux de la collecte avant de lancer.",
                    "A duel with no escape. Prepare your mana, your Caliburn and your death collection eyes before casting.")],
             tasks=[("item", "mahoutsukai:scroll_reality_marble"), ("dim", "mahoutsukai:reality_marble")],
             deps=["caliburn", "yeux_mort", "premier_sort"],
             rewards=[("xp", 500)]),
        dict(key="projecteur", x=2, y=3, optional=True,
             title=("Projecteur de mahoujin", "Mahoujin Projector"),
             desc=[("Bloc décoratif qui affiche un cercle magique et des runes réglables (taille, angle, couleur, vitesse).",
                    "A decorative block showing an adjustable magic circle and runes (size, angle, colour, speed)."),
                   ("Clic droit avec une pièce d'armure pour la faire briller avec le même cercle : effet garanti en multijoueur.",
                    "Right-click with a piece of armour to make it glow with the same circle: guaranteed effect in multiplayer.")],
             tasks=[("item", "mahoutsukai:mahoujin_projector")],
             deps=["marteau"]),
    ],
)
