"""Noms et textes anglais du contenu maison (le français est dans design.py).

Chaque table est indexée par l'identifiant court. generate.py échoue si une entrée manque.
"""

ITEMS = {
    "argile_refractaire": "Fireclay", "brique_refractaire": "Firebrick",
    "fer_concasse": "Crushed Iron", "cuivre_concasse": "Crushed Copper", "or_concasse": "Crushed Gold",
    "laitier": "Slag", "fonte_ingot": "Cast Iron Ingot", "fonte_plate": "Cast Iron Plate",
    "fonte_rod": "Cast Iron Rod", "fonte_gear": "Cast Iron Gear",
    "matrice_plaque": "Plate Die", "matrice_tige": "Rod Die", "matrice_engrenage": "Gear Die", "matrice_fil": "Wire Die",
    "acier_brut": "Crude Steel", "coke_bc": "Metallurgical Coke", "brai": "Pitch",
    "acier_ingot": "Carburized Steel Ingot", "acier_plate": "Carburized Steel Plate",
    "acier_rod": "Carburized Steel Rod", "acier_gear": "Carburized Steel Gear",
    "module_mecanique": "Mechanical Module",
    "cupralite_ingot": "Cupralite Ingot", "cupralite_plate": "Cupralite Plate", "cupralite_wire": "Cupralite Wire",
    "bobine": "Cupralite Coil", "moteur": "Electric Motor", "module_electrique": "Electrical Module",
    "polymere": "Polymer Pellets", "polymere_plate": "Polymer Sheet", "joint": "Gasket",
    "cable_isole": "Insulated Cable", "fibre_carbone": "Carbon Fiber", "module_chimique": "Chemical Module",
    "silicium_pur": "Purified Silicon", "lingot_monocristal": "Monocrystalline Boule", "galette": "Silicon Wafer",
    "puce": "Etched Chip", "processeur": "Processor", "module_logique": "Logic Module",
    "matiere_exotique": "Exotic Matter", "stellarite_ingot": "Stellarite Ingot", "stellarite_plate": "Stellarite Plate",
    "module_stellaire": "Stellar Module", "oeuf_stellaire": "Stellar Egg",
}

BLOCKS = {
    "briques_refractaires": "Firebricks", "carter_fonte": "Cast Iron Casing",
    "carter_acier": "Carburized Steel Casing", "carter_cupralite": "Cupralite Casing",
    "carter_polymere": "Cleanroom Casing", "carter_composite": "Composite Casing",
    "carter_stellaire": "Stellar Casing", "bloc_bobine": "Coil Block",
}

FLUIDS = {
    "vapeur": "Steam", "goudron": "Tar", "huile_legere": "Light Oil", "electrolyte": "Electrolyte",
    "naphta": "Naphtha", "resine": "Resin", "lubrifiant": "Lubricant", "plasma": "Plasma",
}

CHAPTERS = {
    1: ("Earth and Fire", "Clay, charcoal and ore: the first kilns are built from firebricks."),
    2: ("Steel and Steam", "Cast iron becomes steel, coal becomes coke and tar, and steam drives the workshops."),
    3: ("The Current", "Steam becomes electricity. A new alloy, cupralite, carries the current through the whole plant."),
    4: ("Petrochemistry", "The tar from the coke ovens hides naphtha, resin and polymers. Time for heavy chemistry."),
    5: ("Silicon", "From quartz to processor: purify, pull a crystal, saw it, etch it. The cleanroom awaits."),
    6: ("The Stars", "Accelerate matter, ignite a plasma, forge stellarite… and hatch the Stellar Egg."),
}

# id -> (nom, description)
MACHINES = {
    "malaxeur": ("Pug Mill", "Mixes clay, sand and water into fireclay, in bulk."),
    "four_chamotte": ("Grog Kiln", "Fires fireclay into firebricks, much faster than a regular furnace."),
    "concasseur": ("Jaw Crusher", "Crushes raw ore: each chunk gives two portions of crushed ore."),
    "bas_fourneau": ("Bloomery", "Reduces crushed iron with charcoal to cast iron. Slag is a useful by-product."),
    "martinet": ("Trip Hammer", "A mechanical hammer: forges cast iron plates, rods and gears."),
    "haut_fourneau": ("Hot-Blast Furnace", "Centerpiece of the chapter. Casts iron in bulk and makes crude steel. "
                      "Its controller needs a scale from the Naga, guardian of the Twilight Forest."),
    "cokerie": ("Coke Oven", "Distils coal away from air: coke on one side, tar on the other."),
    "chaudiere": ("Tube Boiler", "Burns coke to turn water into steam. Steam drives the workshops of this chapter."),
    "convertisseur": ("Converter", "Blows steam through crude steel to get carburized steel."),
    "laminoir": ("Rolling Mill", "Squeezes steel between its rolls: plates, rods and gears."),
    "colonne_distillation": ("Distillation Column", "Splits tar: light oil at the top, solid pitch at the bottom."),
    "acierie": ("Steelworks", "Centerpiece of the chapter. Makes steel in bulk and assembles mechanical modules. "
                "Its controller seals in the Lich's trophy."),
    "turbine": ("Steam Turbine", "Turns steam into electricity: the first power source of the line, to build before the "
                "electric machines. Later it also burns naphtha, then plasma, for far more power (use a higher-tier "
                "energy output hatch then)."),
    "four_arc": ("Arc Furnace", "Melts copper, zinc and nickel under an electric arc to create cupralite."),
    "trefilerie": ("Wire Mill", "Draws cupralite into wire and rolls it into plates."),
    "bobineuse": ("Coil Winder", "Winds wire into coils and assembles electric motors."),
    "cuve_electrolyse": ("Electrolysis Cell", "Prepares electrolyte and recycles slag into useful materials."),
    "atelier_electromecanique": ("Electromechanical Workshop", "Centerpiece of the chapter. Assembles electrical modules, "
                                 "the key to many other mods. Its controller needs a forgotten ingot, torn from the "
                                 "Forgotten Guardian of the Undergarden."),
    "craqueur": ("Cracker", "Cracks light oil with steam to get naphtha."),
    "reacteur_chimique": ("Chemical Reactor", "Reacts naphtha into resin."),
    "autoclave": ("Autoclave", "Cures resin under pressure: polymer pellets."),
    "extrudeuse": ("Extruder", "Shapes polymer: sheets, gaskets and cable sheaths."),
    "colonne_fractionnement": ("Fractionating Column", "A very tall column that draws lubricant and carbon fiber out of pitch."),
    "raffinerie": ("Refinery", "Centerpiece of the chapter. Processes tar in one go and assembles chemical modules. "
                   "Its controller needs an ignitium ingot, taken from Ignis."),
    "purificateur": ("Purification Furnace", "Reduces quartz with coke to get purified silicon."),
    "tireuse_cristal": ("Crystal Puller", "Slowly pulls one giant crystal out of molten silicon."),
    "scie_diamant": ("Diamond Wire Saw", "Slices the monocrystalline boule into wafers."),
    "graveur": ("Photolithography Etcher", "Etches circuits onto wafers with light."),
    "assembleuse": ("Precision Assembler", "Mounts chips on their carrier: here is the processor."),
    "fonderie_puces": ("Chip Foundry", "Centerpiece of the chapter. A large cleanroom that mass-produces processors and "
                       "logic modules. Its controller needs a Heart of the Deep, left by the Warden."),
    "accelerateur": ("Linear Accelerator", "A long tunnel of magnets: it tears exotic matter out of ordinary matter."),
    "chambre_plasma": ("Plasma Chamber", "Confines and ignites plasma. Very power hungry."),
    "forge_stellaire": ("Stellar Forge", "Forges stellarite in plasma. Its controller needs a witherite ingot, taken from the Harbinger."),
    "couveuse_stellaire": ("Stellar Incubator", "The Great Work of the farmyard: a giant cube of stellar casing where the "
                           "Stellar Egg hatches. It demands the output of every chapter and the trophies of the greatest bosses."),
}

CHICKENS = {
    "c_bc_fonte": "Cast Iron Chicken", "c_bc_coke": "Coke Chicken", "c_bc_acier": "Carburized Steel Chicken",
    "c_bc_cupralite": "Cupralite Chicken", "c_bc_polymere": "Polymer Chicken", "c_bc_silicium": "Silicon Chicken",
    "c_bc_exotique": "Exotic Chicken", "c_bc_stellarite": "Stellarite Chicken",
    "c_bc_ironwood": "Ironwood Chicken", "c_bc_steeleaf": "Steeleaf Chicken", "c_bc_knightmetal": "Knightmetal Chicken",
    "c_bc_carminite": "Carminite Chicken", "c_bc_ambrosium": "Ambrosium Chicken", "c_bc_zanite": "Zanite Chicken",
    "c_bc_gravitite": "Gravitite Chicken", "c_bc_skyjade": "Skyjade Chicken", "c_bc_cloggrum": "Cloggrum Chicken",
    "c_bc_froststeel": "Froststeel Chicken", "c_bc_utherium": "Utherium Chicken", "c_bc_regalium": "Regalium Chicken",
    "c_bc_resonarium": "Resonarium Chicken", "c_bc_source": "Source Chicken", "c_bc_arcane": "Arcane Chicken",
    "c_bc_fluorite": "Fluorite Chicken", "c_bc_fluix": "Fluix Chicken", "c_bc_skystone": "Sky Stone Chicken",
    "c_bc_calcite": "Calcite Chicken",
}

# chapitre -> (nom du boss, texte)
GATES = {
    1: ("the Naga", "Throw a diamond into a pool ringed with flowers to open the portal to the Twilight Forest. "
        "The Naga lives in a stone courtyard; its scales hold the heat of the hot-blast furnace."),
    2: ("the Lich", "The Lich rules from the top of its tower in the Twilight Forest. Send its projectiles back. "
        "Its trophy seals the steelworks controller."),
    3: ("the Forgotten Guardian", "The Undergarden opens through a stone brick frame lit with a catalyst. "
        "The Forgotten Guardian guards the forgotten metal the workshop needs. It drops nuggets: nine make an ingot, "
        "so a second guardian is sometimes needed."),
    4: ("Ignis", "Ignis waits in the Burning Arena of the Nether. Bring fire resistance. "
        "Its ignitium withstands the heat of the refinery."),
    5: ("the Warden", "Defeat a Warden to get its heart. That heart goes into the foundry controller: opening the "
        "Otherside portal, in an ancient city, consumes another one. The Heart of the Deep sets the pace of the chip foundry's clocks."),
    6: ("the Harbinger and the Dragon", "The Harbinger sleeps in an ancient factory underground and drops a witherite block, "
        "to be split into ingots; the Dragon's egg rests in the End (there is only one, keep it for the incubator controller). "
        "You need both to light the stars."),
}

import design as _D  # noms anglais des objets des ères (pièces, appeaux, trophées, objets d'ère)
ITEMS.update(_D.EN_EXTRA)
