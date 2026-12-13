"""Livre de quêtes : onglets générés depuis design.py (bienvenue, les six chapitres de la filière,
la basse-cour), puis les onglets écrits à la main de tools/gen/chapters/*.py.

Tous les textes sont des couples (français, anglais).
"""
import json
from pathlib import Path

import book
import design as D
import en as EN
from names import FOREIGN

MMR = D.MMR
B = D.B

# ------------------------------------------------------------------ noms
OWN = {}
for _i, _n, *_ in D.ITEMS:
    OWN[B(_i)] = (_n, EN.ITEMS[_i])
for _i, _n, *_ in D.BLOCKS:
    OWN[B(_i)] = (_n, EN.BLOCKS[_i])
for _i, _n, _c in D.FLUIDS:
    OWN[B(_i)] = (_n, EN.FLUIDS[_i])
for _g in D.GEAR:
    for _s, _k, _fr, _en, _p in D.GEAR_PIECES:
        OWN[B(f"{_g['id']}_{_s}")] = (f"{_fr} {_g['fr']}", f"{_g['en']} {_en}")
for _sid, _o in D.SPECIAL.items():
    OWN[B(_sid)] = (_o["fr"], _o["en"])
MISSING = set()


def nm(i):
    """Identifiant -> (nom français, nom anglais)."""
    i = i.lstrip("~")
    if i in OWN:
        return OWN[i]
    if i in FOREIGN:
        return FOREIGN[i]
    if i == "minecraft:water":
        return ("Eau", "Water")
    MISSING.add(i)
    s = i.lstrip("#").split(":")[-1].replace("_", " ").replace("/", " ")
    return (s, s)


def T(fr, en, **kw):
    """Formate les deux langues avec des arguments eux-mêmes bilingues."""
    a = {k: (v[0] if isinstance(v, tuple) else v) for k, v in kw.items()}
    b = {k: (v[1] if isinstance(v, tuple) else v) for k, v in kw.items()}
    return (fr.format(**a), en.format(**b))


def join(parts, sep=" + "):
    return (sep.join(p[0] for p in parts), sep.join(p[1] for p in parts))


def describe(e):
    iid, n = e[0], e[1]
    name = nm(iid)
    if iid.startswith("~"):
        return (f"{n} mB {name[0]}", f"{n} mB {name[1]}")
    fr, en_ = f"{n} × {name[0]}", f"{n} × {name[1]}"
    if len(e) > 2:
        if e[2] == 0:
            fr, en_ = fr + " (non consommée)", en_ + " (not consumed)"
        else:
            fr, en_ = fr + f" ({int(e[2] * 100)} %)", en_ + f" ({int(e[2] * 100)}%)"
    return (fr, en_)


def recipe_line(r):
    ins, outs = join([describe(e) for e in r["ins"]]), join([describe(e) for e in r["outs"]])
    if not r["outs"]:
        outs = ("courant", "power")
    fe = ""
    if r["energy"] > 0:
        fe = f" ({r['energy']} FE/t)"
    elif r["energy"] < 0:
        outs = (f"{-r['energy']} FE/t", f"{-r['energy']} FE/t")
    secs = r["time"] / 20
    t = f"{secs:g} s"
    return (f"&7{ins[0]} → {outs[0]}{fe} · {t}&r", f"&7{ins[1]} → {outs[1]}{fe} · {t}&r")


MACHINE_NAME = {m["id"]: (m["name"], EN.MACHINES[m["id"]][0]) for m in D.MACHINES}


def uses_of(item):
    """À quoi sert un objet maison : machines qui le consomment, carters, équipement, contrôleurs."""
    out = []
    for m in D.MACHINES:
        if any(e[0].lstrip("~") == item for r in D.RECIPES if r["machine"] == m["id"] for e in r["ins"]):
            out.append(MACHINE_NAME[m["id"]])
    ctrl = [MACHINE_NAME[m["id"]] for m in D.MACHINES if item in list(m["ctrl"]) + [m["center"]]]
    if ctrl:
        c = join(ctrl[:4], ", ")
        more = ("…", "…") if len(ctrl) > 4 else ("", "")
        out.append((f"contrôleurs ({c[0]}{more[0]})", f"controllers ({c[1]}{more[1]})"))
    for res, _, _, keys in D.SHAPED:
        if item in keys.values() and res != f"{MMR}:blueprint":
            out.append(nm(res))
    for c, p in D.PLATE.items():
        if B(p) == item and c in D.HATCH_TIER:
            out.append(("trappes du palier suivant", "next-tier hatches"))
    for g in D.GEAR:
        if item in (g["plate"], g.get("core")):
            out.append((f"équipement {g['fr']}", f"{g['en']} gear"))
    for src, dst in D.STONECUT:
        if src == item:
            out.append(nm(dst))
    seen, uniq = set(), []
    for o in out:
        if o not in seen:
            seen.add(o); uniq.append(o)
    return uniq


# notes écrites à la main sur les produits clés
NOTES = {
    "fer_concasse": ("Deux portions par minerai brut : le concasseur double déjà ton fer. Le fer concassé se cuit aussi au four ordinaire en lingot de fer.",
                     "Two portions per raw ore: the crusher already doubles your iron. Crushed iron also smelts into a regular iron ingot."),
    "laitier": ("Ne le jette pas : le haut fourneau en redemande, le concasseur le change en gravier, et la cuve d'électrolyse (chapitre 3) en tire du quartz.",
                "Do not void it: the hot-blast furnace wants it back, the crusher turns it into gravel, and the electrolysis cell (chapter 3) gets quartz out of it."),
    "fonte_ingot": ("La fonte est cassante : inutile de l'essayer dans les recettes qui veulent du fer. Elle se forge au Martinet.",
                    "Cast iron is brittle: it will not replace iron in other recipes. Forge it in the Trip Hammer."),
    "acier_brut": ("Le premier produit qui exige la pièce maîtresse. Garde la calcite : une poule de calcite évite d'aller en chercher sous terre.",
                   "The first product that needs the centerpiece. Keep calcite coming: a calcite chicken saves trips underground."),
    "coke_bc": ("Brûle deux fois mieux que le charbon dans la chaudière, et il en faut partout ensuite : four à arc, autoclave, purification du silicium.",
                "Burns twice as well as coal in the boiler, and it is needed everywhere later: arc furnace, autoclave, silicon purification."),
    "goudron": ("Le sous-produit qui devient la matière première de tout le chapitre 4. Stocke-le dans une grande cuve dès maintenant.",
                "The by-product that becomes the feedstock of all of chapter 4. Store it in a big tank right now."),
    "vapeur": ("La vapeur ne se transporte pas en seau dans la vraie vie, mais ici si. En pratique : un tuyau de fluide de la chaudière aux trappes d'entrée.",
               "Steam does not travel in buckets in real life, but here it does. In practice: a fluid pipe from the boiler to the input hatches."),
    "brai": ("Combustible correct pour la chaudière en attendant. Au chapitre 4, la colonne de fractionnement en tire la fibre de carbone.",
             "A decent boiler fuel for now. In chapter 4 the fractionating column turns it into carbon fiber."),
    "module_mecanique": ("Le premier module. Il entre dans les contrôleurs du chapitre 3 et dans la première trappe de parallélisme.",
                         "The first module. It goes into the chapter 3 controllers and the first parallel hatch."),
    "cupralite_ingot": ("Cuivre, zinc et nickel. Le zinc vient de Create, le nickel d'Immersive Engineering ou d'Oritech… ou de leurs poules.",
                        "Copper, zinc and nickel. Zinc comes from Create, nickel from Immersive Engineering or Oritech… or from their chickens."),
    "module_electrique": ("Ouvre Mekanism (boîtier d'acier) et Applied Energistics 2 (contrôleur). Prévois-en plusieurs.",
                          "Unlocks Mekanism (steel casing) and Applied Energistics 2 (controller). Plan for several."),
    "electrolyte": ("Sert au module électrique, au recyclage du laitier, et plus tard au tirage des monocristaux.",
                    "Used for the electrical module, slag recycling, and later for pulling monocrystals."),
    "naphta": ("Aussi un excellent carburant : 100 mB dans la turbine donnent autant qu'une douzaine de seaux de vapeur.",
               "Also an excellent fuel: 100 mB in the turbine is worth about a dozen buckets of steam."),
    "polymere_plate": ("Au tailleur de pierre, la plaque de polymère devient le plastique d'Industrial Foregoing, de PneumaticCraft, de Mekanism, ou le duroplast.",
                       "At the stonecutter, a polymer sheet becomes the plastic of Industrial Foregoing, PneumaticCraft or Mekanism, or duroplast."),
    "fibre_carbone": ("Légère et très résistante : carters composites, trappes géantes et toute la gamme d'équipement composite.",
                      "Light and very strong: composite casings, huge hatches and the whole composite gear line."),
    "module_chimique": ("Ouvre Ad Astra (établi de la NASA) et tout le chapitre du silicium.",
                        "Unlocks Ad Astra (NASA workbench) and the whole silicon chapter."),
    "lingot_monocristal": ("Une minute par cristal, pas moins. Monte plusieurs tireuses, ou une trappe de parallélisme.",
                           "One minute per crystal, no less. Build several pullers, or add a parallel hatch."),
    "galette": ("Le graveur en fait des puces, mais aussi les processeurs d'Applied Energistics 2 : plus besoin de presses.",
                "The etcher turns them into chips, and also into Applied Energistics 2 processors: no more presses."),
    "processeur": ("L'assembleuse en tire aussi les circuits de contrôle de Mekanism, du basique à l'ultime.",
                   "The assembler also turns them into Mekanism control circuits, from basic to ultimate."),
    "matiere_exotique": ("Outre le plasma, l'accélérateur s'en sert pour transmuter : charbon en diamant, or en débris de netherite, crâne en étoile du Nether.",
                         "Besides plasma, the accelerator uses it to transmute: coal to diamond, gold to netherite scrap, a skull to a nether star."),
    "plasma": ("100 mB dans la turbine donnent 15 000 FE par tick pendant cinq secondes. Il faut une trappe de sortie d'énergie énorme.",
               "100 mB in the turbine gives 15,000 FE per tick for five seconds. You need a huge energy output hatch."),
    "stellarite_ingot": ("Le métal des astres. Carter stellaire, trappes ultimes, et la dernière gamme d'équipement.",
                         "The metal of the stars. Stellar casing, ultimate hatches, and the last gear line."),
    "module_stellaire": ("Huit pour l'Œuf, deux pour le contrôleur de la couveuse, un pour le plastron qui fait voler, un pour la trappe de parallélisme ultime.",
                         "Eight for the Egg, two for the incubator controller, one for the chestplate that makes you fly, one for the ultimate parallel hatch."),
}

# conseils de chapitre : (clé, x, y, objet-icône, titre, paragraphes)
TIPS = {
    1: [("structure", -7, 2, "minecraft:spyglass", ("Lire une structure", "Reading a Structure"),
         [("Dans JEI, cherche « contrôleur » puis ouvre la catégorie &6Multibloc&r : la structure tourne en 3D, couche par couche.",
           "In JEI, look up \"controller\" and open the &6Multiblock&r category: the structure spins in 3D, layer by layer."),
          ("Règle commune à toutes les machines : les &6arêtes&r sont toujours en carter, les &6faces&r acceptent un carter ou une trappe, l'intérieur est le cœur. Le contrôleur est au centre de la face avant, au deuxième niveau.",
           "The rule for every machine: &6edges&r are always casing, &6faces&r take a casing or a hatch, the inside is the core. The controller sits in the middle of the front face, on the second level."),
          ("Quand la structure est bonne, l'interface du contrôleur l'indique. Sinon elle dit quel bloc manque.",
           "When the structure is right, the controller screen says so. Otherwise it tells you which block is missing.")]),
        ("tuyaux", -7, 4, "minecraft:hopper", ("Relier les machines", "Linking Machines"),
         [("Un bus d'entrée ou de sortie est un simple inventaire : entonnoirs, tuyaux de Pipez, tapis de Create, tout fonctionne.",
           "An input or output bus is a plain inventory: hoppers, Pipez pipes, Create belts, anything works."),
          ("Mets un coffre tampon entre deux machines : si la suivante est pleine, la précédente ne se bloque pas.",
           "Put a buffer chest between two machines: if the next one is full, the previous one does not stall."),
          ("L'onglet « Tuyaux et réseaux » compare les solutions de transport.",
           "The \"Pipes and Networks\" tab compares the transport options.")])],
    2: [("vapeur_conseil", -7, 2, "minecraft:campfire", ("Une boucle de vapeur", "A Steam Loop"),
         [("Une chaudière au coke alimente à peu près quatre ateliers. Garde une cuve de vapeur en tampon entre la chaudière et les machines.",
           "One coke-fired boiler feeds about four workshops. Keep a steam tank as a buffer between the boiler and the machines."),
          ("L'eau : un évier de Cooking for Blockheads, une pompe de Create sur une source infinie ou un accumulateur aqueux font l'affaire.",
           "Water: a Cooking for Blockheads sink, a Create pump on an infinite source or an aqueous accumulator will do."),
          ("Le goudron brûle aussi dans la chaudière : pratique tant que tu n'as pas encore de colonne de distillation.",
           "Tar also burns in the boiler: handy until you have a distillation column.")])],
    3: [("courant_conseil", -7, 2, "minecraft:lightning_rod", ("Brancher le courant", "Wiring Power"),
         [("Les trappes d'énergie parlent le FE, l'énergie commune à presque tous les mods : n'importe quel câble (Mekanism, Powah, Pipez, Immersive Engineering…) s'y branche.",
           "Energy hatches speak FE, the energy shared by nearly every mod: any cable (Mekanism, Powah, Pipez, Immersive Engineering…) plugs in."),
          ("Une turbine donne 120 FE par tick avec la vapeur. Compte une turbine pour deux ou trois machines du chapitre.",
           "One turbine gives 120 FE per tick on steam. Count one turbine for two or three machines of this chapter."),
          ("Rien ne t'oblige à produire le courant avec la turbine : un générateur d'un autre mod alimente très bien les trappes.",
           "Nothing forces you to make power with the turbine: a generator from another mod feeds the hatches just as well.")])],
    4: [("fluides_conseil", -7, 2, "minecraft:bucket", ("Six fluides à la fois", "Six Fluids at Once"),
         [("Goudron, vapeur, huile légère, naphta, résine, lubrifiant : donne une cuve à chacun et étiquette-les.",
           "Tar, steam, light oil, naphtha, resin, lubricant: give each its own tank and label them."),
          ("Une machine choisit elle-même la trappe de sortie de chaque fluide. Pose autant de trappes de sortie que de fluides produits, sinon elle se bloque.",
           "A machine picks the output hatch for each fluid by itself. Place as many output hatches as fluids produced, or it stalls."),
          ("La raffinerie remplace à elle seule la colonne de distillation, le craqueur et la colonne de fractionnement.",
           "The refinery alone replaces the distillation column, the cracker and the fractionating column.")])],
    5: [("salle_blanche", -7, 2, "minecraft:white_concrete", ("La salle blanche", "The Cleanroom"),
         [("Les machines du silicium consomment 300 à 1 200 FE par tick chacune. Passe la turbine au naphta, ou branche un vrai réacteur.",
           "The silicon machines draw 300 to 1,200 FE per tick each. Switch the turbine to naphtha, or hook up a real reactor."),
          ("La chaîne est longue : quartz, silicium, monocristal, galette, puce, processeur. Automatise chaque maillon avant de passer au suivant.",
           "The chain is long: quartz, silicon, monocrystal, wafer, chip, processor. Automate each link before moving on."),
          ("Pas de quartz ? Le four de purification en tire du sable, la cuve d'électrolyse du laitier.",
           "No quartz? The purification furnace makes it from sand, the electrolysis cell from slag.")])],
    6: [("grand_courant", -7, 2, "minecraft:beacon", ("Des dizaines de milliers de FE", "Tens of Thousands of FE"),
         [("L'accélérateur demande 4 000 FE par tick, la forge 12 000, la couveuse 40 000. C'est le moment des réacteurs de Mekanism, de Powah ou d'un mur de turbines au plasma.",
           "The accelerator needs 4,000 FE per tick, the forge 12,000, the incubator 40,000. Time for Mekanism or Powah reactors, or a wall of plasma turbines."),
          ("Les trappes d'énergie ont un débit maximal par palier : une machine à 40 000 FE par tick exige une trappe ludique ou ultime.",
           "Energy hatches have a maximum rate per tier: a 40,000 FE per tick machine needs a ludicrous or ultimate hatch."),
          ("La couvée dure dix minutes et ne se met pas en pause : assure le courant avant de lancer.",
           "The hatching takes ten minutes and does not pause: secure the power before you start.")])],
}

MILESTONE = {
    1: [("fonte_plate", 64), ("fonte_gear", 16), ("acier_brut", 32)],
    2: [("module_mecanique", 4), ("acier_plate", 64)],
    3: [("module_electrique", 4), ("cupralite_plate", 64)],
    4: [("module_chimique", 4), ("fibre_carbone", 16)],
    5: [("module_logique", 4), ("processeur", 8)],
}
MILESTONE_REWARD = {1: ("minecraft:diamond", 4), 2: ("minecraft:emerald", 8), 3: ("minecraft:ender_pearl", 8),
                    4: ("minecraft:netherite_scrap", 2), 5: ("minecraft:nether_star", 1)}
HATCH_NAME = {"tiny": ("minuscules", "Tiny"), "small": ("petites", "Small"), "normal": ("normales", "Normal"),
              "reinforced": ("renforcées", "Reinforced"), "big": ("grandes", "Big"), "huge": ("énormes", "Huge"),
              "ludicrous": ("ludiques", "Ludicrous")}
PARALLEL = {2: "basic", 3: "medium", 4: "advanced", 5: "max", 6: "ultimate"}


def qty(item):
    s = item.split(":")[1]
    if "module" in s or s in ("lingot_monocristal", "moteur", "bloc_bobine"):
        return 1 if "module" in s or s == "lingot_monocristal" else 4
    for suf, n in (("_ingot", 32), ("_plate", 32), ("_rod", 16), ("_gear", 8), ("_wire", 32)):
        if s.endswith(suf):
            return n
    return 16


def chapter_data(c, block_count, casing_of, seen):
    title, icon, intro = D.CHAPTERS[c]
    etitle, eintro = EN.CHAPTERS[c]
    casing = B(D.CASING[c])
    Q = []

    def q(**kw):
        Q.append(kw)
        return kw["key"]

    deps0 = [f"filiere_{c - 1}/bilan"] if c > 1 else ["bienvenue/depart"]
    q(key="intro", x=-7, y=0, shape="hexagon", size=1.5, title=(title, etitle),
      desc=[(intro, eintro),
            T("Les machines de ce chapitre se bâtissent en &6{c}&r. Suis la ligne du milieu de gauche à droite ; au-dessus, la préparation de chaque machine et l'expédition ; en dessous, ce qu'elle produit.",
              "The machines of this chapter are built from &6{c}&r. Follow the middle row from left to right; above it, each machine's preparation and the expedition; below it, what the machine makes.",
              c=nm(casing))],
      tasks=[("check", ("Compris", "Got it"))], deps=deps0, rewards=[("xp", 100)], icon=icon)

    # ---- carter
    if c == 1:
        q(key="argile", x=-7, y=-2, title=nm(B("argile_refractaire")),
          desc=[("Dans l'établi, sans forme : 2 boules d'argile, 1 sable et 1 gravier donnent 2 argiles réfractaires.",
                 "In the crafting grid, shapeless: 2 clay balls, 1 sand and 1 gravel give 2 fireclay."),
                ("C'est lent à la main, et c'est voulu : le Malaxeur en produit six d'un coup.",
                 "It is slow by hand, on purpose: the Pug Mill makes six at a time.")],
          tasks=[("item", B("argile_refractaire"), 8)], deps=["intro"])
        q(key="brique", x=-5, y=-2, title=nm(B("brique_refractaire")),
          desc=[("Cuis l'argile réfractaire dans un four ordinaire. Il en faut beaucoup : chaque machine du chapitre en demande plusieurs dizaines.",
                 "Smelt fireclay in a regular furnace. You need a lot: each machine of the chapter takes several dozen.")],
          tasks=[("item", B("brique_refractaire"), 16)], deps=["argile"])
        q(key="carter", x=-3, y=-2, shape="square", title=nm(casing),
          desc=[("Quatre briques réfractaires en carré donnent deux blocs. C'est le « carter » du chapitre : les murs de toutes ses machines.",
                 "Four firebricks in a square give two blocks. This is the chapter's \"casing\": the walls of all its machines.")],
          tasks=[("item", casing, 16)], deps=["brique"])
        q(key="matrices", x=-9, y=-2, title=("Les matrices", "Dies"), icon=B("matrice_plaque"),
          desc=[("Le Martinet, puis le Laminoir, la Tréfilerie et l'Extrudeuse fabriquent plusieurs formes avec le même lingot. C'est la &6matrice&r posée dans le bus d'entrée qui choisit : plaque, tige, engrenage ou fil.",
                 "The Trip Hammer, then the Rolling Mill, the Wire Mill and the Extruder make several shapes from the same ingot. The &6die&r sitting in the input bus picks which: plate, rod, gear or wire."),
                ("Une matrice n'est &6jamais consommée&r. Trois briques réfractaires dans l'établi : en ligne pour la plaque, en colonne pour la tige, en losange (quatre briques) pour l'engrenage, en diagonale pour le fil.",
                 "A die is &6never consumed&r. Three firebricks in the crafting grid: in a row for the plate, in a column for the rod, in a diamond (four bricks) for the gear, on the diagonal for the wire."),
                ("&cUne seule matrice par machine&r : avec deux matrices dans le même bus, la machine choisit au hasard. Bâtis une machine par forme, ou change la matrice à la main.",
                 "&cOne die per machine&r: with two dies in the same bus the machine picks at random. Build one machine per shape, or swap the die by hand.")],
          tasks=[("item", B("matrice_plaque")), ("item", B("matrice_tige")), ("item", B("matrice_engrenage"))], deps=["brique"])
        q(key="plan", x=-9, y=2, title=("Le plan", "The Blueprint"),
          desc=[("Clic droit sur un contrôleur posé, le plan en main : la structure apparaît en hologramme, à l'échelle.",
                 "Right-click a placed controller with the blueprint in hand: the structure appears as a full-size hologram."),
                ("L'interface du contrôleur peut aussi poser les blocs à ta place si tu les as sur toi.",
                 "The controller screen can also place the blocks for you if you carry them.")],
          tasks=[("item", f"{MMR}:blueprint")], deps=["intro"], rewards=[("xp", 20)])
    else:
        prev_casing, plate = B(D.CASING[c - 1]), B(D.PLATE[c])
        q(key="carter", x=-3, y=-2, shape="square", title=nm(casing),
          desc=[T("Quatre « {p} » autour d'un « {k} » donnent quatre carters. Les machines du chapitre en demandent des centaines : c'est la première chose à automatiser.",
                  "Four \"{p}\" around one \"{k}\" give four casings. The machines of this chapter need hundreds: automate this first.",
                  p=nm(plate), k=nm(prev_casing))],
          tasks=[("item", casing, 16)], deps=["intro"])
    q(key="carter_stock", x=-3, y=-4, optional=True, title=T("Un stock de {c}", "A stockpile of {c}", c=nm(casing)),
      desc=[("Avec ça tu peux bâtir plusieurs machines sans retourner à l'établi. Un établi automatique (Create, AE2, routeur modulaire…) te fera gagner des heures.",
             "With this you can build several machines without going back to the crafting table. An automatic crafter (Create, AE2, modular router…) will save you hours.")],
      tasks=[("item", casing, 128)], deps=["carter"], rewards=[("xp", 100)])

    # ---- trappes
    tier = "tiny" if c == 1 else D.HATCH_TIER[c]
    hn = HATCH_NAME[tier]
    how = ("Une trappe minuscule : un bloc de briques réfractaires et un entonnoir (entrée) ou un coffre (sortie), sans forme."
           if c == 1 else "Sans forme : la trappe du palier précédent et quatre plaques du chapitre.")
    ehow = ("A tiny hatch: one firebricks block and a hopper (input) or a chest (output), shapeless."
            if c == 1 else "Shapeless: the previous tier's hatch and four plates of this chapter.")
    q(key="bus", x=-5, y=2, title=T("Bus {n}", "{n} Buses", n=hn), icon=f"{MMR}:inputbus_{tier}",
      desc=[("Les trappes sont les portes des machines : elles remplacent un bloc de carter d'une &6face&r (jamais d'une arête). Les bus font entrer et sortir les objets.",
             "Hatches are the doors of the machines: they replace a casing block on a &6face&r (never on an edge). Buses move items in and out."),
            (how, ehow),
            ("Plus le palier est haut, plus la trappe a de cases : les grosses recettes des pièces maîtresses n'entrent pas dans une petite trappe.",
             "The higher the tier, the more slots: the big recipes of the centerpieces do not fit in a small hatch.")],
      tasks=[("item", f"{MMR}:inputbus_{tier}"), ("item", f"{MMR}:outputbus_{tier}")], deps=["carter"])
    q(key="fluides", x=-3, y=2, title=T("Trappes à fluide {n}", "{n} Fluid Hatches", n=hn), icon=f"{MMR}:fluidinputhatch_{tier}",
      desc=[("Une trappe d'entrée par fluide consommé, une trappe de sortie par fluide produit. Elles se vident et se remplissent au seau ou au tuyau.",
             "One input hatch per fluid consumed, one output hatch per fluid produced. Fill and drain them by bucket or by pipe."),
            ("Capacités du pack : 1 000 mB pour la minuscule, puis 4 000, 8 000, 16 000, 32 000, 64 000 et 128 000 mB.",
             "Capacities in this pack: 1,000 mB for tiny, then 4,000, 8,000, 16,000, 32,000, 64,000 and 128,000 mB.")],
      tasks=[("item", f"{MMR}:fluidinputhatch_{tier}"), ("item", f"{MMR}:fluidoutputhatch_{tier}")], deps=["bus"])
    if c == 1:
        q(key="bus_petits", x=-5, y=4, title=("Petits bus", "Small Buses"), icon=f"{MMR}:inputbus_small",
          desc=[("La trappe minuscule et quatre briques réfractaires. Plus de cases : indispensable pour le haut fourneau.",
                 "The tiny hatch and four firebricks. More slots: required for the hot-blast furnace.")],
          tasks=[("item", f"{MMR}:inputbus_small"), ("item", f"{MMR}:outputbus_small")], deps=["bus"])
    if c >= 3:
        tasks = [("item", f"{MMR}:energyinputhatch_{tier}")]
        if c == 3:
            tasks.append(("item", f"{MMR}:energyoutputhatch_{tier}"))
        q(key="energie", x=-3, y=4, title=T("Trappes d'énergie {n}", "{n} Energy Hatches", n=hn), icon=f"{MMR}:energyinputhatch_{tier}",
          desc=[("La trappe d'entrée alimente la machine, la trappe de sortie récupère le courant d'une turbine. Débit maximal : 2 048 FE par tick pour la renforcée, 8 192 pour la grande, 32 768 pour l'énorme, 131 072 pour la ludique.",
                 "The input hatch powers the machine, the output hatch collects a turbine's power. Maximum rate: 2,048 FE per tick for reinforced, 8,192 for big, 32,768 for huge, 131,072 for ludicrous."),
                ("La première se fabrique en partant de la trappe minuscule : un bloc de briques réfractaires, un bloc de redstone et un entonnoir (entrée) ou un coffre (sortie), puis un palier par chapitre.",
                 "The first one starts from the tiny hatch: a firebricks block, a redstone block and a hopper (input) or a chest (output), then one tier per chapter.")],
          tasks=tasks, deps=["bus"])
    if c >= 2:
        ph = f"{MMR}:parallel_hatch_{PARALLEL[c]}"
        mod = {2: "module_mecanique", 3: "module_electrique", 4: "module_chimique", 5: "module_logique", 6: "module_stellaire"}[c]
        q(key="parallele", x=-5, y=4, optional=True, shape="pentagon", title=nm(ph),
          desc=[T("Posée sur une face comme une trappe, elle fait tourner &6plusieurs recettes à la fois&r dans la même machine, si les entrées et le courant suivent. Elle demande un « {m} ».",
                  "Placed on a face like any hatch, it runs &6several recipes at once&r in the same machine, as long as inputs and power keep up. It needs a \"{m}\".", m=nm(B(mod))),
                ("C'est la meilleure façon d'accélérer une machine lente sans la rebâtir en dix exemplaires.",
                 "It is the best way to speed up a slow machine without building ten copies of it.")],
          tasks=[("item", ph)], deps=["bus"], rewards=[("xp", 150)])
    for key, x, y, ic, t, desc in TIPS.get(c, []):
        q(key=key, x=x, y=y, title=t, desc=desc, tasks=[("check", ("Lu", "Read"))], deps=["intro"], icon=ic, rewards=[("xp", 20)])

    # ---- machines
    machines = [m for m in D.MACHINES if m["ch"] == c]
    prev = "carter"
    last_ctrl = None
    for n, m in enumerate(machines):
        x0 = n * 4
        key = m["id"]
        w, h, d = m["shape"]
        nc, nx, nk = block_count(m)
        mcasing = casing_of(m)
        name = MACHINE_NAME[key]
        # préparation
        ptasks = [("item", mcasing, nc)]
        plines = [T("Il te faut &6{n} × {c}&r (chaque trappe posée en remplace un).", "You need &6{n} × {c}&r (each hatch you place replaces one).", n=nc, c=nm(mcasing))]
        if nx:
            ptasks.append(("item", m["core"], nx))
            plines.append(T("Le cœur : &6{n} × {c}&r, à l'intérieur.", "The core: &6{n} × {c}&r, inside.", n=nx, c=nm(m["core"])))
        if nk:
            ptasks.append(("item", m["top"][0], nk))
            plines.append(T("La cheminée : &6{n} × {c}&r, empilés au centre du toit.", "The chimney: &6{n} × {c}&r, stacked on the middle of the roof.", n=nk, c=nm(m["top"][0])))
        plines.append(T("Dimensions : {w} de large, {h} de haut, {d} de profondeur.", "Size: {w} wide, {h} tall, {d} deep.", w=w, h=h, d=d))
        q(key=f"{key}_blocs", x=x0, y=-2, title=T("Chantier : {m}", "Site: {m}", m=name), desc=plines, tasks=ptasks,
          deps=[prev], icon=mcasing, rewards=[("xp", 40)])
        # expédition (porte)
        deps = [f"{key}_blocs"]
        gate = D.GATES[c]
        if gate[3] in [m["center"]] + list(m["ctrl"]) or (c == 6 and key == "couveuse_stellaire"):
            deps.append(gate_quests(q, c, x0, key))
        # contrôleur
        lines = [(m["desc"], EN.MACHINES[key][1]),
                 T("&6Contrôleur&r : quatre « {c} » aux coins, « {x} » au centre, et autour : {i}.",
                   "&6Controller&r: four \"{c}\" in the corners, \"{x}\" in the middle, and around it: {i}.",
                   c=nm(mcasing), x=nm(m["center"]), i=join([nm(i) for i in dict.fromkeys(m["ctrl"])], ", "))]
        if m.get("energy"):
            lines.append(("&6Énergie&r : il lui faut une trappe d'entrée d'énergie.", "&6Power&r: it needs an energy input hatch."))
        if m.get("energy_out"):
            lines.append(("&6Énergie&r : pose une trappe de sortie d'énergie pour récupérer le courant.", "&6Power&r: place an energy output hatch to collect the power."))
        recs = [r for r in D.RECIPES if r["machine"] == key]
        lines += [recipe_line(r) for r in recs]
        q(key=key, x=x0, y=0, shape="gear" if m.get("piece") else "rsquare", size=2.0 if m.get("piece") else 1.5, title=name,
          desc=lines, tasks=[("item", f"{MMR}:controller", 1, {f"{MMR}:machine": B(key)})], deps=deps,
          rewards=[("xp", 250 if m.get("piece") else 80)], icon=m.get("core") or mcasing)
        # produits
        slot = 0
        foreign = []
        for r in recs:
            for e in r["outs"]:
                o = e[0].lstrip("~")
                if o == B("oeuf_stellaire") or o.split(":")[1] in D.SPECIAL or o in [x[1] for x in D.CREATIVE]:
                    continue
                if not o.startswith("bassecour:"):
                    if o.split(":")[0] != "minecraft" or o in ("minecraft:nether_star", "minecraft:diamond", "minecraft:netherite_scrap", "minecraft:quartz"):
                        if o not in foreign:
                            foreign.append(o)
                    continue
                if o in seen:
                    continue
                seen.add(o)
                short = o.split(":")[1]
                fluid = e[0].startswith("~")
                desc = [recipe_line(r)]
                if short in NOTES:
                    desc.append(NOTES[short])
                u = uses_of(o)
                if u:
                    j = join(u[:7], ", ")
                    desc.append((f"&6Sert à&r : {j[0]}.", f"&6Used for&r: {j[1]}."))
                task = ("item", o + "_bucket") if fluid else ("item", o, qty(o))
                if fluid:
                    desc.append(("Remplis un seau dans la trappe de sortie pour valider.", "Fill a bucket from the output hatch to complete this."))
                q(key=f"p_{short}", x=x0 + (slot % 2) * 1.5, y=2 + (slot // 2) * 1.5, title=nm(o), desc=desc, tasks=[task],
                  deps=[key], rewards=[("xp", 100 if "module" in short else 30)], shape="diamond" if "module" in short else None)
                slot += 1
        if foreign:
            j = join([nm(f) for f in foreign], ", ")
            q(key=f"{key}_autres", x=x0 + (slot % 2) * 1.5, y=2 + (slot // 2) * 1.5, optional=True, shape="pentagon",
              title=T("{m} : pour les autres mods", "{m}: for other mods", m=name),
              desc=[(f"Cette machine fabrique aussi : {j[0]}.", f"This machine also makes: {j[1]}."),
                    ("Les recettes sont dans JEI, sur le contrôleur.", "The recipes are in JEI, on the controller.")],
              tasks=[("item", foreign[0])], deps=[key], rewards=[("xp", 60)])
        prev = key
        last_ctrl = key

    # ---- bloc de droite : bilan, équipement, passerelles, poules
    xr = len(machines) * 4
    if c < 6:
        tasks = [("item", B(i), n) for i, n in MILESTONE[c]]
        ri, rn = MILESTONE_REWARD[c]
        q(key="bilan", x=xr, y=0, shape="octagon", size=2.0, title=T("Bilan : {t}", "Milestone: {t}", t=(title, etitle)),
          desc=[("Ce stock prouve que le chapitre tourne tout seul. Si tu l'as rempli à la main, le chapitre suivant va faire mal : automatise d'abord.",
                 "This stockpile proves the chapter runs on its own. If you filled it by hand, the next chapter will hurt: automate first."),
                ("Le chapitre suivant s'ouvre ici.", "The next chapter opens here.")],
          tasks=tasks, deps=[last_ctrl, "objectif"], rewards=[("xp", 500), ("item", ri, rn)], icon=B(MILESTONE[c][0][0]))
    else:
        q(key="oeuf", x=xr, y=0, shape="hexagon", size=3.0, title=nm(B("oeuf_stellaire")),
          desc=[("Tu as couvé une étoile. La basse-cour n'a plus rien à t'apprendre.", "You hatched a star. The farmyard has nothing left to teach you."),
                ("&6Bravo, la filière est terminée.&r Il reste les autres onglets : tout ce que tu n'as pas encore bâti, exploré ou vaincu.",
                 "&6Well done, the line is complete.&r The other tabs remain: everything you have not built, explored or defeated yet.")],
          tasks=[("item", B("oeuf_stellaire"))], deps=[last_ctrl], rewards=[("xp", 5000), ("item", "minecraft:nether_star", 4)])
    for g in D.GEAR:
        if g["ch"] != c:
            continue
        gid = g["id"]
        a = g["armor"]
        dep = [f"p_{g['plate'].split(':')[1]}"]
        stats = T("Durabilité {u}, vitesse {s}, dégâts +{d}.", "Durability {u}, speed {s}, damage +{d}.", u=g["uses"], s=g["speed"], d=g["dmg"])
        q(key=f"{gid}_outils", x=xr, y=-2.5, title=T("Outils {g}", "{g} Tools", g=(g["fr"], g["en"])),
          desc=[T("Pioche, hache, pelle et houe : des plaques « {p} » à la place des lingots, des tiges « {r} » à la place des bâtons.",
                  "Pickaxe, axe, shovel and hoe: \"{p}\" instead of ingots, \"{r}\" instead of sticks.", p=nm(g["plate"]), r=nm(g["rod"])),
                stats],
          tasks=[("item", B(f"{gid}_{s}")) for s in ("pickaxe", "axe", "shovel", "hoe")], deps=dep, rewards=[("xp", 100)])
        q(key=f"{gid}_epee", x=xr + 2, y=-2.5, title=nm(B(f"{gid}_sword")),
          desc=[T("Deux plaques « {p} » et une tige. De quoi préparer l'expédition du chapitre.", "Two \"{p}\" and a rod. Enough to get ready for this chapter's expedition.", p=nm(g["plate"])),
                stats],
          tasks=[("item", B(f"{gid}_sword"))], deps=dep, rewards=[("xp", 60)])
        ad = [T("Armure complète : {a} points d'armure, robustesse {t}.", "Full set: {a} armor points, toughness {t}.", a=sum(a), t=g["tough"])]
        if g.get("bonus"):
            ad.append(T("&6Bonus d'armure complète&r : {b}.", "&6Full set bonus&r: {b}.", b=(g["bonus_fr"], g["bonus_en"])))
        if g.get("core"):
            ad.append(("Le plastron demande un module stellaire. &6L'armure complète permet de voler&r, comme en mode créatif.",
                       "The chestplate needs a stellar module. &6The full set lets you fly&r, as in creative mode."))
        if gid in ("composite", "stellarite"):
            ad.append(("Elle ne brûle pas dans la lave.", "It does not burn in lava."))
        q(key=f"{gid}_armure", x=xr + 4, y=-2.5, shape="heart", size=1.5, title=T("Armure {g}", "{g} Armor", g=(g["fr"], g["en"])), desc=ad,
          tasks=[("item", B(f"{gid}_{s}")) for s in ("helmet", "chestplate", "leggings", "boots")], deps=dep, rewards=[("xp", 200)])
    era_quests(q, c, xr)
    cuts = [(s, d) for s, d in D.STONECUT if s.split(":")[1] in seen_in_chapter(c)]
    if cuts:
        lines = [("Au &6tailleur de pierre&r, les produits de la filière deviennent ceux qu'attendent les autres mods :",
                  "At the &6stonecutter&r, products of the line become what other mods expect:")]
        lines += [T("&7{a} → {b}&r", "&7{a} → {b}&r", a=nm(s), b=nm(d)) for s, d in cuts]
        lines.append(("La scie mécanique de Create applique ces recettes toute seule.", "Create's mechanical saw applies these recipes on its own."))
        q(key="passerelles", x=xr, y=2.5, optional=True, shape="pentagon", title=("Passerelles", "Bridges"), desc=lines,
          tasks=[("item", cuts[0][1])], deps=[f"p_{cuts[0][0].split(':')[1]}"], rewards=[("xp", 60)])
    i = 0
    for cid, cname, drop, ctier, base in D.CHICKENS:
        if not drop.startswith("bassecour:") and not (c == 1 and cid == "c_bc_calcite"):
            continue
        short = drop.split(":")[1]
        if cid != "c_bc_calcite" and short not in seen_in_chapter(c):
            continue
        q(key=f"poule_{cid[5:]}", x=xr + 2 + 2 * i, y=2.5, optional=True, shape="circle", title=(cname, EN.CHICKENS[cid]),
          desc=[T("Une poule de base et huit « {d} » dans l'établi. Dans un perchoir, elle pond sa ressource sans machine ni courant.",
                  "A base chicken and eight \"{d}\" in the crafting grid. In a roost it lays its resource with no machine and no power.", d=nm(drop)),
                ("Elle ne remplace pas l'usine, elle la soulage : parfaite pour garder un stock pendant que tu bâtis la suite.",
                 "It does not replace the plant, it takes the load off: perfect for keeping a stock while you build what comes next.")],
          tasks=[("item", f"chicken_roost:{cid}")], deps=[f"p_{short}"] if cid != "c_bc_calcite" else ["intro"], rewards=[("xp", 80)])
        i += 1
    return dict(id=f"filiere_{c}", group="filiere", title=(f"{c}. {title}", f"{c}. {etitle}"), subtitle=(intro, eintro), icon=icon, quests=Q)


def era_quests(q, c, xr):
    """Rangée de l'ère : pièces venues des autres mods, appeau, boss maison, objet d'ère, machines liées."""
    y = 5
    if c in D.PIECES:
        module = next(m for m, e in D.MODULE_ERA.items() if e == c)
        for i, kind in enumerate(("tech", "arcane")):
            pid, fr, en_, _, opts = D.PIECES[c][kind]
            lines = [T("Le « {m} » de ce chapitre en demande un. La filière ne le fabrique pas : il vient &6d'un autre mod, au choix&r.",
                       "This chapter's \"{m}\" needs one. The line does not make it: it comes &6from another mod, your pick&r.", m=nm(B(module))),
                     T("Dans l'établi, avec une « {p} » :", "In the crafting grid, with one \"{p}\":", p=nm(B(D.PLATE[c])))]
            lines += [T("&7• {n} × {o}&r", "&7• {n} × {o}&r", n=n, o=nm(o)) for o, n in opts]
            lines.append(("Une seule voie suffit. Prends celle du mod que tu as déjà lancé, ou profites-en pour en ouvrir un : chaque mod a son onglet.",
                          "One route is enough. Take the mod you already started, or use this as a reason to open one: each mod has its tab.")
                         if kind == "tech" else
                         ("C'est la part de magie de l'usine. Les onglets « Magie » expliquent chaque voie depuis le début.",
                          "This is the plant's share of magic. The \"Magic\" tabs explain each route from the start."))
            q(key=f"piece_{kind}", x=xr + i * 1.5, y=y, shape="diamond", title=(fr, en_), desc=lines,
              tasks=[("item", B(pid))], deps=["intro"], rewards=[("xp", 150)])
    b = D.BOSSES[c]
    q(key="appeau", x=xr + 3.5, y=y, shape="square", title=nm(B(f"appeau_{c}")),
      desc=[T("Quatre « {p} » autour d'un appât ({a}) dans l'établi.", "Four \"{p}\" around a bait ({a}) in the crafting grid.", p=nm(B(b["plate"])), a=nm(b["bait"])),
            T("&6Clic droit&r : {b} apparaît à cinq blocs devant toi. L'appeau est consommé ; tu peux en refaire autant que tu veux.",
              "&6Right-click&r: {b} appears five blocks in front of you. The lure is used up; you can craft as many as you like.", b=(b["fr"], b["en"])),
            ("Choisis un terrain plat et dégagé, loin de tes machines, et viens équipé.", "Pick flat, open ground, far from your machines, and come geared up.")],
      tasks=[("item", B(f"appeau_{c}"))], deps=[f"p_{b['plate']}"] if c > 1 or b["plate"] else ["intro"], rewards=[("xp", 100)])
    q(key="boss_maison", x=xr + 5.5, y=y, shape="octagon", size=1.5, title=(b["fr"], b["en"]), icon=B(f"trophee_{c}"),
      desc=[("Un boss que tu ne trouveras nulle part ailleurs : il ne vient que si tu l'appelles.", "A boss you will find nowhere else: it only comes when called."),
            b["tip"],
            T("Il lâche {n} « {t} ». Un seul suffit pour l'objet d'ère ; le reste est pour tes coéquipiers.",
              "It drops {n} \"{t}\". One is enough for the era item; the rest is for your teammates.", n=b["drops"], t=nm(B(f"trophee_{c}")))],
      tasks=[("item", B(f"trophee_{c}"))], deps=["appeau"], rewards=[("xp", 400)])
    if c in D.OBJECTIVES:
        o = D.OBJECTIVES[c]
        r = next(r for r in D.RECIPES if r["outs"] and r["outs"][0][0] == B(o["id"]))
        q(key="objectif", x=xr + 7.5, y=y, shape="hexagon", size=2.0, title=T("Objectif : {o}", "Goal: {o}", o=(o["fr"], o["en"])),
          desc=[("&6L'objectif de l'ère.&r Le bilan du chapitre ne se valide qu'avec lui.", "&6The goal of the era.&r The chapter milestone only completes with it."),
                o["effect"], recipe_line(r)],
          tasks=[("item", B(o["id"]))], deps=["boss_maison", D.OBJECTIVES[c]["machine"]], rewards=[("xp", 600)])
    else:
        for i, (base, cre) in enumerate(D.CREATIVE):
            r = next(r for r in D.RECIPES if r["outs"] and r["outs"][0][0] == cre)
            q(key=f"creatif_{i}", x=xr + 7.5 + i * 1.5, y=y, shape="hexagon", optional=True, title=nm(cre),
              desc=[("La récompense de la fin : une source &6infinie&r. Chaque objet créatif demande un éclat d'astre mort, donc un combat.",
                     "The endgame payoff: an &6infinite&r source. Each creative item needs a dead star shard, so one fight."),
                    recipe_line(r)],
              tasks=[("item", cre)], deps=["boss_maison", "forge_stellaire"], rewards=[("xp", 1000)])
    links = [(out_, new) for e, out_, old, new in D.LINKS if e == c]
    if links:
        lines = [("La filière nourrit les autres mods : ces machines demandent maintenant une pièce de ce chapitre.",
                  "The line feeds the other mods: these machines now need a part from this chapter."),
                 ("La recette garde sa forme, un ingrédient change (JEI montre la bonne version) :",
                  "The recipe keeps its shape, one ingredient changes (JEI shows the right version):")]
        lines += [T("&7• {m} ← {p}&r", "&7• {m} ← {p}&r", m=nm(out_), p=nm(B(new))) for out_, new in links]
        q(key="liens", x=xr, y=y + 2, optional=True, shape="pentagon", title=("Pour les autres mods", "For the Other Mods"), desc=lines,
          tasks=[("check", ("Vu", "Seen"))], deps=["intro"], rewards=[("xp", 40)], icon=links[0][0])


_SEEN_BY_CH = {}


def seen_in_chapter(c):
    """Objets maison produits pour la première fois par une machine du chapitre c."""
    if not _SEEN_BY_CH:
        seen = set()
        for m in D.MACHINES:
            for r in D.RECIPES:
                if r["machine"] != m["id"]:
                    continue
                for e in r["outs"]:
                    o = e[0].lstrip("~")
                    if o.startswith("bassecour:") and o not in seen:
                        seen.add(o)
                        _SEEN_BY_CH.setdefault(m["ch"], set()).add(o.split(":")[1])
    return _SEEN_BY_CH.get(c, set())


def gate_quests(q, c, x0, mkey):
    """Expédition d'un chapitre : dimension, boss, butin. Renvoie la clé de la quête à relier au contrôleur."""
    dim, boss, entity, gitem, gtext = D.GATES[c]
    eboss, etext = EN.GATES[c]
    if c == 6 and mkey == "couveuse_stellaire":
        troph = ["twilightforest:hydra_trophy", "twilightforest:ur_ghast_trophy", "twilightforest:snow_queen_trophy",
                 "cataclysm:cursium_ingot", "mowziesmobs:ice_crystal"]
        q(key="dragon", x=x0, y=-5.5, shape="diamond", title=("L'œuf du Dragon", "The Dragon Egg"),
          desc=[("Il n'y en a qu'un par monde : il apparaît sur le portail de sortie quand le Dragon tombe. Pousse-le avec un piston ou fais-le tomber sur une torche pour le ramasser.",
                 "There is only one per world: it appears on the exit portal when the Dragon falls. Push it with a piston or drop it onto a torch to pick it up."),
                ("Il va au centre du contrôleur de la couveuse.", "It goes in the middle of the incubator controller.")],
          tasks=[("kill", "minecraft:ender_dragon"), ("item", "minecraft:dragon_egg")], deps=["intro"], rewards=[("xp", 500)])
        q(key="trophees", x=x0, y=-4, shape="diamond", size=1.5, title=("Les trophées de la couvée", "The Trophies of the Brood"),
          desc=[("La recette finale veut une preuve de chaque grande chasse : les trophées de l'Hydre, de l'Ur-Ghast et de la Reine des neiges (Forêt du Crépuscule), un lingot de cursium (Maledictus, dans sa crypte gelée) et un cristal de glace (Gueule-de-givre, dans les plaines enneigées).",
                 "The final recipe wants proof of every great hunt: the trophies of the Hydra, the Ur-Ghast and the Snow Queen (Twilight Forest), a cursium ingot (Maledictus, in its frozen crypt) and an ice crystal (Frostmaw, in the snowy plains)."),
                ("Un seul exemplaire de chaque suffit pour toute l'équipe. Les onglets « Aventure » détaillent chaque combat.",
                 "One of each is enough for the whole team. The \"Adventure\" tabs detail each fight.")],
          tasks=[("item", t) for t in troph], deps=["dragon"], rewards=[("xp", 1000)])
        return "trophees"
    parts = gtext.split(". ")
    eparts = etext.split(". ")
    q(key="expedition", x=x0, y=-7, shape="diamond", title=T("Expédition : {b}", "Expedition: {b}", b=(boss, eboss)),
      desc=[(gtext, etext),
            ("Les onglets « Aventure » détaillent la dimension et le combat. L'équipement du chapitre précédent est fait pour ça.",
             "The \"Adventure\" tabs detail the dimension and the fight. The previous chapter's gear is made for this.")],
      tasks=[("dim", dim)] if c != 5 else [("check", ("Trouver une cité antique", "Find an ancient city"))], deps=["intro"], rewards=[("xp", 100)],
      icon=gitem)
    q(key="boss", x=x0, y=-5.5, shape="diamond", size=1.5, title=T("Vaincre {b}", "Defeat {b}", b=(boss, eboss)),
      desc=[(parts[0] + ".", eparts[0] + "."),
            ("La quête compte pour toute l'équipe : un seul d'entre vous doit porter le coup de grâce.",
             "The quest counts for the whole team: only one of you has to land the killing blow.")],
      tasks=[("kill", entity)], deps=["expedition"], rewards=[("xp", 400)])
    q(key="butin", x=x0, y=-4, shape="diamond", title=nm(gitem),
      desc=[T("Le butin dont le contrôleur « {m} » a besoin. Un seul suffit.", "The loot the \"{m}\" controller needs. One is enough.", m=MACHINE_NAME[mkey])],
      tasks=[("item", gitem)], deps=["boss"], rewards=[("xp", 200)])
    return "butin"


# ------------------------------------------------------------------ bienvenue
def welcome():
    Q = [
        dict(key="depart", x=0, y=0, shape="hexagon", size=2.0, title=("Bienvenue dans Basse-Cour", "Welcome to Basse-Cour"),
             desc=[("Un pack technique… où l'on peut lâcher les machines quand on veut.",
                    "A tech pack… where you can drop the machines whenever you like."),
                   ("&6La filière&r (six chapitres) est une industrie inventée pour ce pack : 34 multiblocs que tu n'as jamais vus, du premier four en briques jusqu'à l'Œuf stellaire, avec leurs outils, leurs armures et leurs passerelles vers les autres mods.",
                    "&6The Line&r (six chapters) is an industry invented for this pack: 34 multiblocks you have never seen, from the first brick kiln to the Stellar Egg, with their tools, armor and bridges to the other mods."),
                   ("&6Les autres onglets&r détaillent chaque grand mod du pack : technique, magie, aventure, vie de la base. Aucun n'est obligatoire.",
                    "&6The other tabs&r detail every major mod of the pack: tech, magic, adventure, base life. None is mandatory."),
                   ("Chaque chapitre de la filière demande un butin ramené d'une dimension ou d'un boss : ceux qui explorent font avancer ceux qui construisent.",
                    "Each chapter of the line needs loot brought back from a dimension or a boss: explorers move the builders forward.")],
             tasks=[("check", ("C'est parti", "Let's go"))], rewards=[("item", "minecraft:bread", 16), ("xp", 20)], icon="minecraft:egg"),
        dict(key="recettes", x=3, y=-3, title=("Trouver une recette", "Finding a Recipe"), icon="minecraft:book",
             desc=[("Survole un objet et appuie sur &eR&r pour voir comment le fabriquer, &eU&r pour voir à quoi il sert.",
                    "Hover an item and press &eR&r to see how to make it, &eU&r to see what it is used for."),
                   ("Chaque multibloc de la filière a deux catégories : ses recettes, et « Multibloc » qui montre la structure couche par couche.",
                    "Every multiblock of the line has two categories: its recipes, and \"Multiblock\" which shows the structure layer by layer.")],
             tasks=[("check", ("Lu", "Read"))], deps=["depart"], rewards=[("xp", 10)]),
        dict(key="equipe", x=3, y=-1.5, title=("Jouer en équipe", "Playing as a Team"), icon="minecraft:player_head",
             desc=[("Ouvre l'écran des équipes (bouton en haut à gauche de l'inventaire) pour inviter tes amis.",
                    "Open the team screen (button at the top left of the inventory) to invite your friends."),
                   ("Les quêtes sont partagées dans l'équipe : un seul trophée de boss suffit pour tout le monde.",
                    "Quests are shared within the team: one boss trophy is enough for everyone.")],
             tasks=[("check", ("Lu", "Read"))], deps=["depart"], rewards=[("xp", 10)]),
        dict(key="base", x=3, y=0, title=("Protéger sa base", "Protecting Your Base"), icon="minecraft:filled_map",
             desc=[("Ouvre la carte (touche &eM&r), puis clique-glisse pour réclamer des tronçons.",
                    "Open the map (&eM&r key), then click and drag to claim chunks."),
                   ("Depuis le même écran, tu peux forcer le chargement d'un tronçon réclamé : il reste actif quand tu t'éloignes. Pratique pour l'usine.",
                    "From the same screen you can force-load a claimed chunk: it stays active when you walk away. Handy for the plant.")],
             tasks=[("check", ("Lu", "Read"))], deps=["depart"], rewards=[("xp", 10)]),
        dict(key="langue", x=3, y=1.5, title=("Français ou anglais", "French or English"), icon="minecraft:writable_book",
             desc=[("Le livre de quêtes et tout le contenu maison existent en français et en anglais : ils suivent la langue du jeu (Options → Langue).",
                    "The quest book and all the custom content exist in French and English: they follow the game language (Options → Language).")],
             tasks=[("check", ("Lu", "Read"))], deps=["depart"], rewards=[("xp", 10)]),
        dict(key="poules", x=3, y=3, title=("Des poules, pas des graines", "Chickens, Not Seeds"), icon="chicken_roost:roost",
             desc=[("Ici, les ressources s'automatisent avec des &6poules&r. Une poule de fer pond du fer, une poule de diamant pond du diamant, une poule à étoile du Nether pond… oui.",
                    "Here resources are automated with &6chickens&r. An iron chicken lays iron, a diamond chicken lays diamonds, a nether star chicken lays… yes."),
                   ("L'onglet « La basse-cour » explique tout. Ce n'est pas la seule voie : foreuses, mineurs et fermes à monstres des autres mods existent aussi.",
                    "The \"Farmyard\" tab explains everything. It is not the only way: drills, miners and mob farms from the other mods exist too.")],
             tasks=[("item", "minecraft:egg")], deps=["depart"], rewards=[("item", "minecraft:wheat_seeds", 32), ("xp", 20)]),
        dict(key="bois", x=-3, y=-1.5, title=("Les premiers jours", "The First Days"), icon="minecraft:oak_log",
             desc=[("Du bois, de la pierre, un lit, de quoi manger. Rien de nouveau… sauf que le monde a des centaines de biomes et de structures en plus.",
                    "Wood, stone, a bed, food. Nothing new… except the world has hundreds of extra biomes and structures."),
                   ("Les coffres de butin sont partagés : chacun y trouve son propre contenu.",
                    "Loot chests are shared: everyone finds their own contents.")],
             tasks=[("item", "minecraft:crafting_table"), ("item", "minecraft:furnace")], deps=["depart"], rewards=[("item", "minecraft:torch", 32)]),
        dict(key="fer", x=-3, y=0, title=("Du fer et de l'argile", "Iron and Clay"), icon="minecraft:raw_iron",
             desc=[("La filière commence avec du fer brut, du charbon de bois, du sable, du gravier et de l'&6argile&r : repère une rivière ou un marais.",
                    "The line starts with raw iron, charcoal, sand, gravel and &6clay&r: look for a river or a swamp.")],
             tasks=[("item", "minecraft:raw_iron", 16), ("item", "minecraft:clay_ball", 32)], deps=["bois"], rewards=[("xp", 50)]),
        dict(key="sac", x=-3, y=1.5, title=("Un sac à dos", "A Backpack"), icon="sophisticatedbackpacks:backpack",
             desc=[("Du cuir, de la ficelle et un coffre. Il s'améliore ensuite : aimant, tri, établi portatif. Voir l'onglet « Rangement ».",
                    "Leather, string and a chest. It upgrades later: magnet, sorting, portable crafting. See the \"Storage\" tab.")],
             tasks=[("item", "sophisticatedbackpacks:backpack")], deps=["bois"], rewards=[("xp", 50)]),
        dict(key="filiere", x=0, y=3, shape="gear", size=1.5, title=("La filière", "The Line"), icon="minecraft:bricks",
             desc=[("Prêt ? Ouvre l'onglet « 1. Terre et feu ». Chaque chapitre a la même forme : la ligne des machines au milieu, leur chantier au-dessus, leurs produits en dessous, et à droite le bilan qui ouvre le chapitre suivant.",
                    "Ready? Open the \"1. Earth and Fire\" tab. Every chapter has the same shape: the row of machines in the middle, their building site above, their products below, and on the right the milestone that opens the next chapter.")],
             tasks=[("check", ("J'y vais", "On my way"))], deps=["depart"], rewards=[("xp", 10)]),
    ]
    return dict(id="bienvenue", group="", title=("Bienvenue", "Welcome"), subtitle=("Par où commencer", "Where to start"),
                icon="minecraft:egg", quests=Q)


# ------------------------------------------------------------------ la basse-cour
TIER_NOTE = {1: ("pierre, bois, sable, teintures", "stone, wood, sand, dyes"), 2: ("fer, redstone, charbon", "iron, redstone, coal"),
             3: ("cuivre, or, lapis", "copper, gold, lapis"), 4: ("diamant, obsidienne, étain", "diamond, obsidian, tin"),
             5: ("émeraude, perle de l'Ender", "emerald, ender pearl"), 6: ("œil de l'Ender, uranium", "ender eye, uranium"),
             7: ("netherite, étoile du Nether", "netherite, nether star"), 8: ("iridium", "iridium"), 9: ("le sommet", "the top")}
STARS = [("c_vanilla", 1), ("c_cobble", 1), ("c_sand", 1), ("c_flint", 1), ("c_quartz", 1), ("c_bone", 1),
         ("c_iron", 2), ("c_coal", 2), ("c_redstone", 2), ("c_glowstone", 2), ("c_string", 2), ("c_tnt", 2), ("c_nickel", 2),
         ("c_copper", 3), ("c_gold", 3), ("c_lapis", 3), ("c_clay", 3), ("c_leather", 3), ("c_osmium", 3),
         ("c_diamond", 4), ("c_obsidian", 4), ("c_slime", 4), ("c_tin", 4), ("c_zinc", 4), ("c_blazerod", 4),
         ("c_emerald", 5), ("c_enderpearl", 5), ("c_ghasttear", 5), ("c_breeze", 5),
         ("c_endereye", 6), ("c_certusquartz", 6), ("c_uranium", 6), ("c_xp", 6),
         ("c_netherite", 7), ("c_netherstar", 7), ("c_amethystshard", 7)]


def farmyard(defaults):
    cr = "chicken_roost:"
    Q = [
        dict(key="baton", x=0, y=0, shape="hexagon", size=1.5, title=("Attraper une poule", "Catching a Chicken"),
             desc=[("Frappe une poule avec le &6bâton à poules&r : elle devient un objet, à ranger dans un coffre ou à glisser dans une machine.",
                    "Hit a chicken with the &6chicken stick&r: it becomes an item you can store in a chest or slot into a machine."),
                   ("Les poules de base (sable, pierre, silex, bois, os...) vivent dans la nature, chacune dans son biome. Plus simple : un &6œuf&r et leur ressource à l'établi, par exemple œuf + sable = poule de sable.",
                    "Base chickens (sand, stone, flint, wood, bone...) live in the wild, each in its own biome. Easier: an &6egg&r and their resource in a crafting table, e.g. egg + sand = sand chicken."),
                   ("Toutes les autres s'obtiennent par croisement ou à l'établi.",
                    "All the others come from breeding or from the crafting table.")],
             tasks=[("item", cr + "chicken_stick")], rewards=[("item", "minecraft:wheat_seeds", 16)]),
        dict(key="perchoir", x=2, y=0, shape="rsquare", size=1.5, title=("Le perchoir", "The Roost"),
             desc=[("Une poule dans un perchoir, des graines du bon palier : elle pond sa ressource, sans courant et sans bruit.",
                    "A chicken in a roost, seeds of the right tier: it lays its resource, with no power and no noise."),
                   ("Plus son niveau monte, plus elle pond. Les objets sortent par le bas : un entonnoir ou un tuyau dessous suffit.",
                    "The higher its level, the more it lays. Items come out the bottom: a hopper or a pipe underneath is enough.")],
             tasks=[("item", cr + "roost")], deps=["baton"]),
        dict(key="eleveur", x=4, y=0, shape="rsquare", size=1.5, title=("L'éleveur", "The Breeder"),
             desc=[("Deux poules et des graines dans l'éleveur donnent une nouvelle espèce. JEI montre tous les croisements : cherche la poule que tu veux et appuie sur &eR&r.",
                    "Two chickens and seeds in the breeder give a new species. JEI shows every cross: look up the chicken you want and press &eR&r."),
                   ("Deux poules identiques donnent la même espèce : c'est comme ça qu'on en multiplie une.",
                    "Two identical chickens give the same species: that is how you multiply one.")],
             tasks=[("item", cr + "breeder")], deps=["perchoir"]),
        dict(key="entraineur", x=6, y=0, shape="rsquare", size=1.5, title=("L'entraîneur", "The Trainer"),
             desc=[("Fait monter le niveau d'une poule en la gavant de graines. Une poule de haut niveau pond bien plus vite.",
                    "Raises a chicken's level by feeding it seeds. A high-level chicken lays much faster."),
                   ("Les graines de palier supérieur donnent plus d'expérience.", "Higher-tier seeds give more experience.")],
             tasks=[("item", cr + "trainer")], deps=["eleveur"]),
        dict(key="extracteur", x=8, y=0, shape="rsquare", size=1.5, title=("L'extracteur d'âme", "The Soul Extractor"),
             desc=[("Change une poule en &6essence&r de son palier. L'essence sert à fabriquer les graines du palier suivant.",
                    "Turns a chicken into the &6essence&r of its tier. Essence is used to craft the next tier's seeds."),
                   ("Tes poules en trop ont enfin une utilité.", "Your surplus chickens finally have a use.")],
             tasks=[("item", cr + "soul_extractor")], deps=["entraineur"]),
        dict(key="nourrisseur", x=2, y=-1.5, title=("Nourrir sans y penser", "Feeding on Autopilot"),
             desc=[("Le nourrisseur distribue les graines aux perchoirs voisins, le collecteur ramasse ce qu'ils pondent.",
                    "The feeder hands seeds to nearby roosts, the collector gathers what they lay."),
                   ("Avec les deux, une rangée de perchoirs tourne toute seule.", "With both, a row of roosts runs by itself.")],
             tasks=[("item", cr + "feeder"), ("item", cr + "collector")], deps=["perchoir"]),
        dict(key="rangement", x=4, y=-1.5, title=("Le poulailler de stockage", "Chicken Storage"),
             desc=[("Un bloc qui range toutes tes poules en trop, triées par espèce.", "A block that stores all your spare chickens, sorted by species.")],
             tasks=[("item", cr + "chickenstorage")], deps=["eleveur"], optional=True),
        dict(key="tuyaux", x=6, y=-1.5, title=("Tuyaux à poules", "Chicken Pipes"),
             desc=[("Les tuyaux du mod relient perchoirs, éleveurs et coffres. Quatre paliers, de plus en plus rapides. N'importe quel autre tuyau fonctionne aussi.",
                    "The mod's pipes link roosts, breeders and chests. Four tiers, each faster. Any other pipe works too.")],
             tasks=[("item", cr + "pipe_tier1")], deps=["nourrisseur"], optional=True),
    ]
    # graines et essences par palier
    for t in range(1, 10):
        Q.append(dict(key=f"graines_{t}", x=(t - 1) * 2, y=2, shape="square", title=(f"Graines de palier {t}", f"Tier {t} Seeds"),
                      desc=[(f"Nourrissent les poules de palier {t} et moins ({TIER_NOTE[t][0]})." + (" Elles se fabriquent avec des graines ordinaires." if t == 1 else f" Il faut de l'essence de palier {t - 1}, tirée de l'extracteur d'âme."),
                             f"Feed chickens of tier {t} and below ({TIER_NOTE[t][1]})." + (" Crafted from ordinary seeds." if t == 1 else f" They need tier {t - 1} essence, from the soul extractor.")),
                            ("Une poule refuse les graines d'un palier inférieur au sien.", "A chicken refuses seeds of a tier lower than its own.")],
                      tasks=[("item", f"{cr}chicken_food_tier_{t}", 16)], deps=["perchoir" if t == 1 else f"graines_{t - 1}"] + (["extracteur"] if t == 2 else []),
                      rewards=[("xp", 30 * t)]))
    # poules marquantes du mod, par palier
    by_id = {c["id"]: c for c in defaults}
    col = {}
    for cid, t in STARS:
        if cid not in by_id:
            continue
        n = col.get(t, 0); col[t] = n + 1
        drop = by_id[cid]["dropitem"]
        Q.append(dict(key=cid[2:], x=(t - 1) * 2, y=3.5 + n * 1.5, title=nm(cr + cid),
                      desc=[T("Pond : {d}. Palier {t}.", "Lays: {d}. Tier {t}.", d=nm(drop), t=t),
                            ("Le croisement qui la donne est dans JEI (touche &eR&r sur la poule).", "The cross that gives it is in JEI (press &eR&r on the chicken).")],
                      tasks=[("item", cr + cid)], deps=[f"graines_{t}"], rewards=[("xp", 20 * t)]))
    # poules du pack
    own = [c for c in D.CHICKENS]
    for i, (cid, cname, drop, t, base) in enumerate(own):
        Q.append(dict(key="bc_" + cid[5:], x=20 + (i % 4) * 2, y=-4 + (i // 4) * 1.5, shape="pentagon", title=(cname, EN.CHICKENS[cid]),
                      desc=[T("Poule du pack. Dans l'établi, sans forme : une « {b} » et huit « {d} ». Palier {t}.",
                              "A chicken of this pack. In the crafting grid, shapeless: one \"{b}\" and eight \"{d}\". Tier {t}.",
                              b=nm(cr + base), d=nm(drop), t=t),
                            ("Deux de ces poules dans l'éleveur en donnent une troisième.", "Two of these chickens in the breeder give a third one.")],
                      tasks=[("item", cr + cid)], deps=["packs"], rewards=[("xp", 20 * t)]))
    Q.append(dict(key="packs", x=18, y=0, shape="hexagon", size=1.5, title=("Les poules du pack", "The Pack's Chickens"), icon="minecraft:nether_star",
                  desc=[("Le pack ajoute 27 poules : celles de la filière (fonte, coke, acier, cupralite, polymère, silicium, matière exotique, stellarite) et celles des dimensions (Forêt du Crépuscule, Aether, Jardin souterrain, Autre-côté) et de la magie.",
                         "The pack adds 27 chickens: those of the line (cast iron, coke, steel, cupralite, polymer, silicon, exotic matter, stellarite), those of the dimensions (Twilight Forest, Aether, Undergarden, Otherside) and of magic."),
                        ("Elles ne se croisent pas : il faut d'abord avoir obtenu huit exemplaires de la ressource, donc être allé la chercher une fois.",
                         "They cannot be bred from others: you first need eight of the resource, so you must have fetched it once."),
                        ("&6Tout ce qu'une recette consomme peut s'automatiser&r : c'est la règle du pack. Seuls les trophées uniques des boss se gagnent à la main.",
                         "&6Everything a recipe consumes can be automated&r: that is the rule of this pack. Only the one-off boss trophies are earned by hand.")],
                  tasks=[("check", ("Compris", "Got it"))], deps=["extracteur"], rewards=[("xp", 50)]))
    return dict(id="basse_cour", group="vie", title=("La basse-cour", "The Farmyard"),
                subtitle=("Des poules pour chaque ressource", "Chickens for every resource"), icon="chicken_roost:roost", quests=Q)


# ------------------------------------------------------------------ assemblage
def build_book(ROOT: Path, GEN: Path, ERRORS, block_count, casing_of):
    defaults = json.loads((GEN / "roost_defaults.json").read_text())
    for c in defaults:
        en_name = c["ChickenName"]
        FOREIGN.setdefault("chicken_roost:" + c["id"], (en_name, en_name))
    b = book.new_book(GEN)
    b.items |= set(OWN) | {B(f[0]) + "_bucket" for f in D.FLUIDS}
    b.chapter(welcome())
    seen = set()
    for c in sorted(D.CHAPTERS):
        b.chapter(chapter_data(c, block_count, casing_of, seen))
    hand = book.load_chapters(GEN / "chapters")
    fy = farmyard(defaults)
    for ch in hand:
        if ch["group"] == "vie" and fy:
            b.chapter(fy); fy = None
        b.chapter(ch)
    if fy:
        b.chapter(fy)
    b.write(ROOT, ("Basse-Cour", "Basse-Cour"))
    ERRORS.extend("quêtes : " + e for e in b.errors)
    if MISSING:
        ERRORS.append("noms manquants dans names.py : " + ", ".join(sorted(MISSING)))
    return f"{len(b.chapters)} onglets, {b.count} quêtes"
