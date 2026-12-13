#!/usr/bin/env python3
"""Génère tous les fichiers du jeu à partir de design.py.

Sorties (relatives à la racine du pack) :
  kubejs/startup_scripts/bassecour_registre.js   objets, blocs, fluides
  kubejs/assets/bassecour/textures/...           textures
  kubejs/data/bassecour/machines/*.json          multiblocs
  kubejs/data/bassecour/recipe/**.json           recettes
  kubejs/server_scripts/bassecour_retraits.js    recettes d'origine retirées
  crlib/custom/bassecour.json                    poules ajoutées
  config/ftbquests/quests/**                     quêtes
Usage : python3 tools/gen/generate.py   (échoue si un identifiant référencé n'existe pas)
"""
import json
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
import design as D  # noqa: E402
import en as EN  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
GEN = Path(__file__).parent
KNOWN = set(json.loads((GEN / "known_items.json").read_text())["items"])
GEAR_IDS = [D.B(f"{g['id']}_{pc[0]}") for g in D.GEAR for pc in D.GEAR_PIECES]
OWN_ITEMS = {D.B(i[0]) for i in D.ITEMS} | {D.B(b[0]) for b in D.BLOCKS} | set(GEAR_IDS) | {D.B(i) for i in D.SPECIAL}
VANILLA_JAR = ROOT / ".boot-test/pmc/versions/1.21.1/1.21.1.jar"
OWN_FLUIDS = {D.B(f[0]) for f in D.FLUIDS}
ERRORS = []


def check_item(i, where):
    if i.startswith("#") or i.startswith("~"):
        if i.startswith("~") and i[1:] not in OWN_FLUIDS and i[1:] != "minecraft:water":
            ERRORS.append(f"{where}: fluide inconnu {i}")
        return
    if i not in KNOWN and i not in OWN_ITEMS:
        ERRORS.append(f"{where}: objet inconnu {i}")


def wjson(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")


# ------------------------------------------------------------------ textures
def shade(c, f):
    r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
    return tuple(max(0, min(255, int(v * f))) for v in (r, g, b)) + (255,)


def tex_item(kind, color):
    im = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    base, lite, dark, line = shade(color, 1), shade(color, 1.3), shade(color, 0.7), shade(color, 0.4)
    if kind == "ingot":
        d.polygon([(2, 9), (6, 5), (13, 5), (13, 9), (9, 12), (2, 12)], fill=base, outline=line)
        d.line([(6, 6), (12, 6)], fill=lite); d.line([(3, 11), (8, 11)], fill=dark)
    elif kind == "plate":
        d.rectangle([2, 3, 13, 12], fill=base, outline=line)
        d.line([(3, 4), (12, 4)], fill=lite); d.line([(3, 11), (12, 11)], fill=dark)
        for p in [(4, 5), (11, 5), (4, 10), (11, 10)]:
            d.point(p, fill=dark)
    elif kind == "rod":
        d.line([(3, 12), (12, 3)], fill=line, width=4); d.line([(3, 12), (12, 3)], fill=base, width=2)
        d.line([(4, 10), (10, 4)], fill=lite)
    elif kind == "gear":
        for a, b in [((7, 1), (8, 14)), ((1, 7), (14, 8)), ((3, 3), (4, 4)), ((11, 3), (12, 4)), ((3, 11), (4, 12)), ((11, 11), (12, 12))]:
            d.rectangle([a, b], fill=dark)
        d.ellipse([3, 3, 12, 12], fill=base, outline=line); d.ellipse([6, 6, 9, 9], fill=(0, 0, 0, 0), outline=line)
        d.arc([4, 4, 11, 11], 180, 270, fill=lite)
    elif kind in ("dust", "crushed"):
        pts = [(4, 11), (6, 8), (8, 6), (10, 8), (12, 11), (8, 12), (5, 12), (11, 12)] if kind == "dust" else \
              [(3, 10), (6, 6), (10, 5), (12, 9), (8, 11), (5, 12), (11, 12)]
        d.polygon([(2, 12), (5, 7), (8, 5), (11, 7), (13, 12)], fill=base, outline=line)
        for i, p in enumerate(pts):
            d.point(p, fill=lite if i % 2 else dark)
        if kind == "crushed":
            d.rectangle([6, 8, 7, 9], fill=lite); d.rectangle([9, 9, 10, 10], fill=dark)
    elif kind == "brick":
        d.rectangle([2, 5, 13, 11], fill=base, outline=line)
        d.line([(3, 6), (12, 6)], fill=lite); d.line([(3, 10), (12, 10)], fill=dark); d.line([(7, 7), (7, 9)], fill=dark)
    elif kind == "gem":
        d.polygon([(8, 2), (13, 7), (8, 13), (3, 7)], fill=base, outline=line)
        d.line([(8, 3), (4, 7)], fill=lite); d.line([(8, 12), (12, 7)], fill=dark); d.line([(4, 7), (12, 7)], fill=lite)
    elif kind == "wire":
        d.arc([2, 2, 13, 13], 0, 300, fill=line, width=3); d.arc([3, 3, 12, 12], 0, 300, fill=base, width=1)
        d.line([(11, 4), (14, 1)], fill=base)
    elif kind == "coil":
        d.rectangle([4, 2, 11, 13], fill=shade(0x6A6A70, 1), outline=line)
        for y in range(4, 12, 2):
            d.line([(3, y), (12, y)], fill=base); d.line([(3, y + 1), (12, y + 1)], fill=dark)
    elif kind == "module":
        d.rectangle([2, 2, 13, 13], fill=shade(0x3A3D45, 1), outline=line)
        d.rectangle([4, 4, 11, 11], fill=base, outline=dark)
        d.rectangle([6, 6, 9, 9], fill=lite)
        for p in [(3, 3), (12, 3), (3, 12), (12, 12)]:
            d.point(p, fill=shade(0xC0C0C8, 1))
    elif kind == "ring":
        d.ellipse([2, 2, 13, 13], fill=base, outline=line); d.ellipse([5, 5, 10, 10], fill=(0, 0, 0, 0), outline=line)
        d.arc([3, 3, 12, 12], 180, 270, fill=lite)
    elif kind == "disc":
        d.ellipse([2, 2, 13, 13], fill=base, outline=line)
        d.arc([3, 3, 12, 12], 180, 280, fill=lite); d.line([(5, 13), (10, 13)], fill=line)
        for x in range(5, 11, 2):
            d.line([(x, 5), (x, 10)], fill=dark)
    elif kind == "chip":
        for x in (4, 7, 10):
            d.line([(x, 2), (x, 13)], fill=shade(0xC8B060, 1))
        d.rectangle([3, 4, 12, 11], fill=shade(0x2A2D33, 1), outline=line)
        d.rectangle([5, 6, 10, 9], fill=base); d.point((6, 7), fill=lite)
    elif kind == "egg":
        d.ellipse([4, 2, 11, 13], fill=base, outline=line)
        d.arc([5, 3, 10, 10], 180, 270, fill=(255, 255, 255, 255))
        for p in [(8, 6), (6, 9), (9, 10)]:
            d.point(p, fill=shade(0xE0A020, 1))
    else:
        d.rectangle([3, 3, 12, 12], fill=base, outline=line)
    return im


def tex_block(kind, color):
    im = Image.new("RGBA", (16, 16), shade(color, 1))
    d = ImageDraw.Draw(im)
    lite, dark, line = shade(color, 1.2), shade(color, 0.78), shade(color, 0.55)
    if kind == "bricks":
        for y in (0, 4, 8, 12):
            d.line([(0, y + 3), (15, y + 3)], fill=line)
            off = 0 if (y // 4) % 2 == 0 else 4
            for x in (off + 3, off + 11):
                d.line([(x % 16, y), (x % 16, y + 2)], fill=line)
            d.line([(0, y), (15, y)], fill=lite)
    elif kind == "coilblock":
        im.paste(shade(0x55585F, 1), (0, 0, 16, 16))
        for y in range(1, 15, 2):
            d.line([(1, y), (14, y)], fill=shade(color, 1)); d.line([(1, y + 1), (14, y + 1)], fill=dark)
        d.rectangle([0, 0, 15, 15], outline=shade(0x2E3036, 1))
    else:  # casing
        d.rectangle([0, 0, 15, 15], outline=line)
        d.line([(1, 1), (14, 1)], fill=lite); d.line([(1, 1), (1, 14)], fill=lite)
        d.line([(1, 14), (14, 14)], fill=dark); d.line([(14, 1), (14, 14)], fill=dark)
        d.rectangle([4, 4, 11, 11], outline=dark)
        for p in [(2, 2), (13, 2), (2, 13), (13, 13)]:
            d.point(p, fill=line)
    return im


def recolor(im, color):
    """Reteinte les pixels gris (le métal) d'une texture de fer ; les pixels colorés (manche) sont gardés."""
    im = im.convert("RGBA")
    r0, g0, b0 = (color >> 16) & 255, (color >> 8) & 255, color & 255
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a and max(r, g, b) - min(r, g, b) < 28:
                f = (r + g + b) / 3 / 190
                px[x, y] = tuple(max(0, min(255, int(v * f))) for v in (r0, g0, b0)) + (a,)
    return im


def gear_textures():
    """Textures d'équipement : celles du fer du jeu, reteintes. Nécessite le jeu installé par les tests ;
    sinon on garde les textures déjà générées."""
    import io
    import zipfile
    out = {}
    if VANILLA_JAR.exists():
        z = zipfile.ZipFile(VANILLA_JAR)
        for g in D.GEAR:
            for suffix, *_ in D.GEAR_PIECES:
                src = Image.open(io.BytesIO(z.read(f"assets/minecraft/textures/item/iron_{suffix}.png")))
                out[f"item/{g['id']}_{suffix}.png"] = recolor(src, g["color"])
            for n in (1, 2):
                src = Image.open(io.BytesIO(z.read(f"assets/minecraft/textures/models/armor/iron_layer_{n}.png")))
                out[f"models/armor/{g['id']}_layer_{n}.png"] = recolor(src, g["color"])
        for sid, o in D.SPECIAL.items():
            src = Image.open(io.BytesIO(z.read(f"assets/minecraft/textures/item/{o['tex']}.png")))
            out[f"item/{sid}.png"] = recolor(src, o["color"])
    else:
        base = ROOT / "kubejs/assets/bassecour/textures"
        for g in D.GEAR:
            names = [f"item/{g['id']}_{pc[0]}.png" for pc in D.GEAR_PIECES] + [f"models/armor/{g['id']}_layer_{n}.png" for n in (1, 2)]
            if g is D.GEAR[0]:
                names += [f"item/{sid}.png" for sid in D.SPECIAL]
            for name in names:
                if not (base / name).exists():
                    ERRORS.append(f"texture d'équipement absente et jeu non installé : {name}")
                else:
                    out[name] = Image.open(base / name).copy()
    return out


def gen_assets():
    tdir = ROOT / "kubejs/assets/bassecour/textures"
    gear = gear_textures()
    shutil.rmtree(ROOT / "kubejs/assets/bassecour", ignore_errors=True)
    (tdir / "item").mkdir(parents=True); (tdir / "block").mkdir(parents=True); (tdir / "models/armor").mkdir(parents=True)
    for name, im in gear.items():
        im.save(tdir / name)
    for iid, _, kind, color in D.ITEMS:
        tex_item(kind, color).save(tdir / "item" / f"{iid}.png")
    for bid, _, color, kind in D.BLOCKS:
        tex_block(kind, color).save(tdir / "block" / f"{bid}.png")


# ------------------------------------------------------------------ registre KubeJS
def js(s):
    return json.dumps(s, ensure_ascii=False)


def gen_registry():
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "StartupEvents.registry('item', event => {"]
    for iid, name, _, _ in D.ITEMS:
        extra = ".maxStackSize(1).glow(true)" if iid == "oeuf_stellaire" else ""
        L.append(f"  event.create({js(D.B(iid))}).displayName({js(EN.ITEMS[iid])}){extra}")
    base_dur = {"helmet": 11, "chestplate": 16, "leggings": 15, "boots": 13}
    for g in D.GEAR:
        for suffix, kind, _, en, _p in D.GEAR_PIECES:
            iid, name = D.B(f"{g['id']}_{suffix}"), f"{g['en']} {en}"
            fire = ".fireResistant()" if g["id"] in ("composite", "stellarite") else ""
            rare = ".rarity('epic')" if g["id"] == "stellarite" else ""
            if suffix in base_dur:
                L.append(f"  event.create({js(iid)}, {js(kind)}).material({js(D.B(g['id']))}).maxDamage({base_dur[suffix] * g['dur']})"
                         f".displayName({js(name)}){fire}{rare}")
            else:
                L.append(f"  event.create({js(iid)}, {js(kind)}).tier({js('bassecour_' + g['id'])}).displayName({js(name)}){fire}{rare}")
    for sid, o in D.SPECIAL.items():
        kind = f", {js(o['kind'])}" if o.get("kind") else ""
        L.append(f"  event.create({js(D.B(sid))}{kind}).displayName({js(o['en'])}){o['reg']}.rarity('rare')")
    L += ["})", "", "ItemEvents.toolTierRegistry(event => {"]
    for g in D.GEAR:
        L += [f"  event.add({js('bassecour_' + g['id'])}, tier => {{",
              f"    tier.uses = {g['uses']}; tier.speed = {g['speed']}; tier.attackDamageBonus = {g['dmg']}; tier.enchantmentValue = {g['ench']}",
              f"    tier.incorrectBlocksForDropsTag = 'minecraft:incorrect_for_{g['level']}_tool'",
              f"    tier.repairIngredient = {js('#bassecour:reparation/' + g['id'])}",
              "  })"]
    L += ["})", "", "StartupEvents.registry('armor_material', event => {"]
    for g in D.GEAR:
        a = g["armor"]
        L.append(f"  event.create({js(D.B(g['id']))}).defense({{ helmet: {a[0]}, chestplate: {a[1]}, leggings: {a[2]}, boots: {a[3]}, body: {a[1]} }})"
                 f".toughness({g['tough']}).knockbackResistance({g['kb']}).enchantmentValue({g['ench']})"
                 f".equipSound('minecraft:item.armor.equip_{g['sound']}').repairIngredient(() => Ingredient.of({js('#bassecour:reparation/' + g['id'])}))")
    L += ["})", "", "StartupEvents.registry('block', event => {"]
    for bid, name, _, _ in D.BLOCKS:
        L.append(f"  event.create({js(D.B(bid))}).displayName({js(EN.BLOCKS[bid])}).soundType('metal').hardness(3).resistance(8)"
                 ".requiresTool(true).tagBlock('minecraft:mineable/pickaxe')")
    L += ["})", "", "StartupEvents.registry('fluid', event => {"]
    for fid, name, color in D.FLUIDS:
        kind = "thick" if fid in ("goudron", "resine", "lubrifiant") else "thin"
        L.append(f"  bcFluid(event, {js(D.B(fid))}, {js(EN.FLUIDS[fid])}, 0x{color:06X}, {js(kind)})")
    L += ["})", "",
          "function bcFluid(event, id, name, color, kind) {",
          "  let f = event.create(id, kind)",
          "  f.displayName(name)",
          "  if (f.tint) f.tint(color)",
          "  else if (f.thinTexture) f.thinTexture(color)",
          "}", ""]
    p = ROOT / "kubejs/startup_scripts/bassecour_registre.js"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(L))
    gen_lang()
    gen_flight()
    gen_eras()


def gen_lang():
    """Noms dans les deux langues. L'anglais des objets vient du registre ; ici le français, plus les
    noms des multiblocs (clé bassecour.<id>) et des poules dans les deux langues."""
    fr, en = [], []
    for iid, name, _, _ in D.ITEMS:
        fr.append(("bassecour", f"item.bassecour.{iid}", name))
    for g in D.GEAR:
        for suffix, _, pfr, _, _p in D.GEAR_PIECES:
            fr.append(("bassecour", f"item.bassecour.{g['id']}_{suffix}", f"{pfr} {g['fr']}"))
    for sid, o in D.SPECIAL.items():
        fr.append(("bassecour", f"item.bassecour.{sid}", o["fr"]))
        fr.append(("bassecour", f"tooltip.bassecour.{sid}", o["effect"][0].replace("&6", "").replace("&r", "")))
        en.append(("bassecour", f"tooltip.bassecour.{sid}", o["effect"][1].replace("&6", "").replace("&r", "")))
    for c, b in D.BOSSES.items():
        fr.append(("bassecour", f"entity.bassecour.boss_{c}", b["fr"]))
        en.append(("bassecour", f"entity.bassecour.boss_{c}", b["en"]))
        fr.append(("bassecour", f"tooltip.bassecour.appeau_{c}", "Clic droit : invoque le boss devant toi. Choisis un terrain dégagé."))
        en.append(("bassecour", f"tooltip.bassecour.appeau_{c}", "Right-click: summons the boss in front of you. Pick open ground."))
    for bid, name, _, _ in D.BLOCKS:
        fr.append(("bassecour", f"block.bassecour.{bid}", name))
    for fid, name, _ in D.FLUIDS:
        for key in (f"fluid.bassecour.{fid}", f"fluid_type.bassecour.{fid}", f"block.bassecour.{fid}"):
            fr.append(("bassecour", key, name))
        fr.append(("bassecour", f"item.bassecour.{fid}_bucket", f"Seau de {name.lower()}"))
        for key in (f"fluid.bassecour.{fid}", f"fluid_type.bassecour.{fid}", f"block.bassecour.{fid}"):
            en.append(("bassecour", key, EN.FLUIDS[fid]))
        en.append(("bassecour", f"item.bassecour.{fid}_bucket", f"{EN.FLUIDS[fid]} Bucket"))
    for m in D.MACHINES:
        fr.append(("bassecour", f"bassecour.{m['id']}", m["name"]))
        en.append(("bassecour", f"bassecour.{m['id']}", EN.MACHINES[m["id"]][0]))
    for cid, name, *_ in D.CHICKENS:
        for key in (f"item.chicken_roost.{cid}", f"entity.chicken_roost.{cid}"):
            fr.append(("chicken_roost", key, name))
            en.append(("chicken_roost", key, EN.CHICKENS[cid]))
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main."]
    tips = list(D.SPECIAL) + [f"appeau_{c}" for c in D.BOSSES]
    L += ["ItemEvents.modifyTooltips(event => {"]
    L += [f"  event.add({js(D.B(t))}, Text.translate({js('tooltip.bassecour.' + t)}).gray())" for t in tips]
    L += ["})", ""]
    for lang, rows in (("fr_fr", fr), ("en_us", en)):
        L.append(f"ClientEvents.lang({js(lang)}, event => {{")
        L += [f"  event.add({js(ns)}, {js(k)}, {js(v)})" for ns, k, v in rows]
        L += ["})", ""]
    p = ROOT / "kubejs/client_scripts/bassecour_langue.js"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(L))


def gen_flight():
    """Bonus d'armure complète : effets par gamme, et vol libre pour la stellarite."""
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "// Bonus d'armure complète de chaque gamme ; la stellarite permet en plus de voler.",
         "function bcSet(p, g) {",
         "  return p.headArmorItem.id == 'bassecour:' + g + '_helmet' && p.chestArmorItem.id == 'bassecour:' + g + '_chestplate'",
         "    && p.legsArmorItem.id == 'bassecour:' + g + '_leggings' && p.feetArmorItem.id == 'bassecour:' + g + '_boots'",
         "}",
         "PlayerEvents.tick(event => {",
         "  var p = event.player",
         "  if (p.tickCount % 20 != 0) return"]
    for g in D.GEAR:
        for eff, amp in g.get("bonus", []):
            L.append(f"  if (bcSet(p, {js(g['id'])})) p.potionEffects.add({js(eff)}, 300, {amp}, true, false)")
    L += ["  if (bcSet(p, 'stellarite')) p.modifyAttribute('neoforge:creative_flight', 'bassecour:vol_stellaire', 1, 'add_value')",
          "  else p.removeAttribute('neoforge:creative_flight', 'bassecour:vol_stellaire')",
          "})", ""]
    p = ROOT / "kubejs/server_scripts/bassecour_vol.js"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(L))


# ------------------------------------------------------------------ multiblocs
def gen_eras():
    """Appeaux et boss maison, trophées, effets des objets d'ère, liens avec les machines des autres mods."""
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "// Boss maison : un appeau (clic droit) invoque une créature renforcée ; à sa mort elle lâche son trophée.",
         "var BC_BOSS = {"]
    for c, b in D.BOSSES.items():
        L.append(f"  {c}: {{ ent: {js(b['ent'])}, hp: {b['hp']}, scale: {b['scale']}, dmg: {b['dmg']}, drops: {b['drops']} }},")
    L += ["}",
          "function bcSummon(server, who, n) {",
          "  var b = BC_BOSS[n], tag = 'bassecour_boss_' + n, sel = '@e[tag=' + tag + ',tag=!bc_pret,sort=nearest,limit=1]'",
          "  var at = 'execute as ' + who + ' at @s positioned ^ ^ ^5 run '",
          "  var nom = JSON.stringify(JSON.stringify({ translate: 'entity.bassecour.boss_' + n, color: 'gold' }))",
          "  server.runCommandSilent(at + 'summon ' + b.ent + ' ~ ~1 ~ {Tags:[' + tag + '],PersistenceRequired:1b,CustomName:' + nom + '}')",
          "  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.max_health base set ' + b.hp)",
          "  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.scale base set ' + b.scale)",
          "  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.attack_damage modifier add bassecour:boss ' + b.dmg + ' add_multiplied_total')",
          "  server.runCommandSilent(at + 'data merge entity ' + sel + ' {Health:' + b.hp + 'f}')",
          "  server.runCommandSilent(at + 'tag ' + sel + ' add bc_pret')",
          "  server.runCommandSilent(at + 'playsound minecraft:entity.wither.spawn hostile @a[distance=..48] ~ ~ ~ 1 0.7')",
          "}"]
    for c in D.BOSSES:
        L += [f"ItemEvents.rightClicked({js(D.B(f'appeau_{c}'))}, event => {{",
              "  if (event.level.clientSide) return",
              f"  bcSummon(event.server, event.player.username, {c})",
              "  if (!event.player.creative) event.item.count--",
              "})"]
    L += ["EntityEvents.death(event => {",
          "  var e = event.entity",
          "  if (e.level.clientSide) return",
          "  for (var n in BC_BOSS) {",
          "    if (!e.tags.contains('bassecour_boss_' + n)) continue",
          "    console.log('Boss maison ' + n + ' vaincu en ' + e.level.dimension)",
          "    event.server.runCommandSilent('execute in ' + e.level.dimension + ' positioned ' + e.x + ' ' + e.y + ' ' + e.z"
          " + ' run summon item ~ ~0.5 ~ {Item:{id:\"bassecour:trophee_' + n + '\",count:' + BC_BOSS[n].drops + '},Glowing:1b,PickupDelay:20}')",
          "  }",
          "})",
          "ServerEvents.commandRegistry(event => {",
          "  var C = event.commands, A = event.arguments",
          "  event.register(C.literal('bcboss').requires(s => s.hasPermission(2))",
          "    .then(C.argument('joueur', A.STRING.create(event)).then(C.argument('n', A.INTEGER.create(event))",
          "      .executes(ctx => { bcSummon(ctx.source.server, A.STRING.getResult(ctx, 'joueur'), A.INTEGER.getResult(ctx, 'n')); return 1 }))))",
          "})",
          "",
          "// Objets d'ère : ils agissent depuis l'inventaire.",
          "function bcHas(p, id) { return p.inventory.count(id) > 0 }",
          "function bcAttr(p, on, attr, id, v, op) { if (on) p.modifyAttribute(attr, id, v, op); else p.removeAttribute(attr, id) }",
          "PlayerEvents.tick(event => {",
          "  var p = event.player",
          "  if (p.tickCount % 10 != 0) return",
          "  var exo = bcHas(p, 'bassecour:exosquelette')",
          "  bcAttr(p, exo, 'minecraft:generic.step_height', 'bassecour:exo_pas', 0.6, 'add_value')",
          "  bcAttr(p, exo, 'minecraft:generic.movement_speed', 'bassecour:exo_vitesse', 0.15, 'add_multiplied_base')",
          "  bcAttr(p, exo, 'minecraft:generic.attack_damage', 'bassecour:exo_force', 3, 'add_value')",
          "  bcAttr(p, exo, 'minecraft:generic.knockback_resistance', 'bassecour:exo_appui', 0.5, 'add_value')",
          "  var gant = bcHas(p, 'bassecour:gant_telemanipulateur')",
          "  bcAttr(p, gant, 'minecraft:player.block_interaction_range', 'bassecour:gant_blocs', 4, 'add_value')",
          "  bcAttr(p, gant, 'minecraft:player.entity_interaction_range', 'bassecour:gant_coups', 2, 'add_value')",
          "  bcAttr(p, gant, 'minecraft:player.block_break_speed', 'bassecour:gant_minage', 0.3, 'add_multiplied_base')",
          "  if (bcHas(p, 'bassecour:aimant_induction') && !p.crouching)",
          "    event.server.runCommandSilent('execute as ' + p.username + ' at @s run tp @e[type=minecraft:item,distance=..8] @s')",
          "  if (p.tickCount % 20 != 0) return",
          "  var plein = null, inv = p.inventory",
          "  for (var i = 0; i < inv.containerSize; i++) {",
          "    var st = inv.getItem(i)",
          "    if (st.id == 'bassecour:reacteur_dorsal' && st.damageValue < st.maxDamage - 1) { plein = st; break }",
          "  }",
          "  bcAttr(p, plein != null, 'neoforge:creative_flight', 'bassecour:reacteur', 1, 'add_value')",
          "  if (plein != null && p.abilities.flying && !p.creative && !p.spectator && !bcSet(p, 'stellarite')) plein.damageValue = plein.damageValue + 1",
          "})",
          "",
          "// Masse du fondeur : mine en 3×3 dans le plan de la face visée (un seul bloc si le joueur est accroupi).",
          "var bcMasse = false",
          "function bcSledge(player, block) {",
          "  if (bcMasse || player.crouching || player.mainHandItem.id != 'bassecour:masse_fondeur') return 0",
          "  var pitch = player.pitch, yaw = ((player.yaw % 360) + 360) % 360, n = 0",
          "  var plan = Math.abs(pitch) > 50 ? 'y' : ((yaw > 45 && yaw < 135) || (yaw > 225 && yaw < 315)) ? 'x' : 'z'",
          "  bcMasse = true",
          "  try {",
          "    for (var a = -1; a <= 1; a++) for (var b = -1; b <= 1; b++) {",
          "      if (a == 0 && b == 0) continue",
          "      var o = plan == 'y' ? block.offset(a, 0, b) : plan == 'x' ? block.offset(0, a, b) : block.offset(a, b, 0)",
          "      if (o.hasTag('minecraft:mineable/pickaxe') && player.mainHandItem.id == 'bassecour:masse_fondeur' && player.gameMode.destroyBlock(o.pos)) n++",
          "    }",
          "  } finally { bcMasse = false }",
          "  return n",
          "}",
          "BlockEvents.broken(event => { if (event.player && !event.level.clientSide) bcSledge(event.player, event.block) })",
          ""]
    (ROOT / "kubejs/server_scripts/bassecour_eres.js").write_text("\n".join(L))
    # liens : la recette d'origine garde sa forme, un ingrédient devient une pièce de la filière
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "// Machines des autres mods qui demandent une pièce de la filière.",
         "ServerEvents.recipes(event => {",
         "  function lien(sortie, ancien, piece) {",
         "    event.replaceInput({ output: sortie }, ancien, piece)",
         "    var n = event.countRecipes({ output: sortie, input: piece })",
         "    console.log('LIEN ' + (n > 0 ? 'ok' : 'ECHEC') + ' ' + sortie + ' <- ' + piece)",
         "  }"]
    for c, out_, old, new in D.LINKS:
        check_item(out_, "lien")
        L.append(f"  lien({js(out_)}, {js(old)}, {js(D.B(new))})")
    L += ["})", ""]
    (ROOT / "kubejs/server_scripts/bassecour_liens.js").write_text("\n".join(L))


HATCH_TAGS = ["itembus", "fluidhatch", "energyhatch", "parallelhatch"]


def casing_of(m):
    return D.B(m.get("casing") or D.CASING[m["ch"]])


def build_pattern(m):
    w, h, d = m["shape"]
    layers = []
    for y in range(h):
        rows = []
        for z in range(d):
            row = ""
            for x in range(w):
                ext = [x in (0, w - 1), y in (0, h - 1), z in (0, d - 1)]
                n = sum(ext)
                if y == 1 and z == 0 and x == w // 2:
                    row += "m"
                elif n >= 2:
                    row += "a"
                elif n == 1:
                    row += "c"
                else:
                    row += "x" if m.get("core") else " "
            rows.append(row)
        layers.append(rows)
    if m.get("top"):
        for _ in range(m["top"][1]):
            layers.append([("".join("k" if (x == w // 2 and z == d // 2) else " " for x in range(w))) for z in range(d)])
    return layers


def gen_machines():
    out = ROOT / "kubejs/data/bassecour/machines"
    shutil.rmtree(out, ignore_errors=True)
    for m in D.MACHINES:
        casing = casing_of(m)
        keys = {
            "a": casing,
            "c": {"not": False, "ingredient": [casing] + [f"#{D.MMR}:{t}" for t in HATCH_TAGS]},
        }
        if m.get("core"):
            keys["x"] = m["core"]
        if m.get("top"):
            keys["k"] = m["top"][0]
        for b in [casing, m.get("core"), (m.get("top") or [None])[0]]:
            if b:
                check_item(b, f"machine {m['id']}")
        color = next(c for bid, _, c, _ in D.BLOCKS if D.B(bid) == casing)
        wjson(out / f"{m['id']}.json", {
            "registryName": D.B(m["id"]),
            "localizedName": EN.MACHINES[m["id"]][0],
            "color": f"#FF{color:06X}",
            "structure": {"machine_key": "m", "pattern": build_pattern(m), "keys": keys},
        })


def block_count(m):
    """Nombre de blocs de carter (arêtes + faces, trappes comprises) et de blocs de cœur."""
    flat = "".join("".join(r) for layer in build_pattern(m) for r in layer)
    return flat.count("a") + flat.count("c"), flat.count("x"), flat.count("k")


# ------------------------------------------------------------------ recettes
def ingredient(i):
    return {"tag": i[1:]} if i.startswith("#") else {"item": i}


WRAPPED = {}


def own_tag(i):
    """MMR remplace d'office une étiquette gérée par Almost Unified par le seul objet préféré,
    ce qui refuserait les autres variantes (lingots des poules…). On passe donc par une
    étiquette à nous qui reprend l'étiquette d'origine."""
    name = i[1:].replace(":", "_").replace("/", "_")
    WRAPPED[name] = i
    return {"tag": f"bassecour:r/{name}"}


def gen_wrapped_tags():
    tdir = ROOT / "kubejs/data/bassecour/tags/item/r"
    if tdir.exists():
        for f in tdir.glob("*.json"):
            f.unlink()
    for name, orig in sorted(WRAPPED.items()):
        wjson(tdir / f"{name}.json", {"replace": False, "values": [orig]})


def mmr_requirements(r):
    req = []
    xi = xo = 0
    for mode, entries in (("input", r["ins"]), ("output", r["outs"])):
        for e in entries:
            iid, n = e[0], e[1]
            chance = e[2] if len(e) > 2 else None
            check_item(iid, f"recette {r['machine']}")
            if mode == "input":
                pos = {"x": 8 + 18 * (xi % 4), "y": 8 + 18 * (xi // 4)}; xi += 1
            else:
                pos = {"x": 116 + 18 * (xo % 3), "y": 8 + 18 * (xo // 3)}; xo += 1
            if iid.startswith("~"):
                q = {"type": f"{D.MMR}:fluid", "mode": mode, "fluid": {"fluid": iid[1:], "amount": n}, "position": pos}
            else:
                if mode == "output" and iid.startswith("#"):
                    ERRORS.append(f"recette {r['machine']}: une sortie ne peut pas être une étiquette ({iid})")
                q = {"type": f"{D.MMR}:item", "mode": mode,
                     "sizedIngredient": {"ingredient": own_tag(iid) if iid.startswith("#") else ingredient(iid),
                                         "count": n}, "position": pos}
            if chance is not None:
                q["chance"] = chance
            req.append(q)
    if r["energy"]:
        req.append({"type": f"{D.MMR}:energy_per_tick", "mode": "input" if r["energy"] > 0 else "output",
                    "amount": abs(r["energy"]), "position": {"x": 8, "y": 66}})
    return req, xi


def shaped(result, count, pattern, keys, components=None):
    res = {"id": result, "count": count}
    if components:
        res["components"] = components
    for v in keys.values():
        check_item(v, f"établi {result}")
    check_item(result, "établi")
    return {"type": "minecraft:crafting_shaped", "category": "misc", "pattern": pattern,
            "key": {k: ingredient(v) for k, v in keys.items()}, "result": res}


def shapeless(result, count, ings):
    for v in ings + [result]:
        check_item(v, f"établi {result}")
    return {"type": "minecraft:crafting_shapeless", "category": "misc",
            "ingredients": [ingredient(v) for v in ings], "result": {"id": result, "count": count}}


def gen_recipes():
    out = ROOT / "kubejs/data/bassecour/recipe"
    shutil.rmtree(out, ignore_errors=True)
    ids = {m["id"] for m in D.MACHINES}
    n = {}
    for r in D.RECIPES:
        assert r["machine"] in ids, r["machine"]
        n[r["machine"]] = n.get(r["machine"], 0) + 1
        req, xi = mmr_requirements(r)
        wjson(out / "machine" / f"{r['machine']}_{n[r['machine']]}.json", {
            "type": f"{D.MMR}:machine_recipe", "machine": D.B(r["machine"]), "time": r["time"],
            "width": 176, "height": 90, "priority": len(r["ins"]),
            "progressData": {"position": {"x": 86, "y": 10}}, "requirements": req})
    # deux recettes d'une même machine avec exactement les mêmes entrées : la machine ne peut pas choisir
    seen = {}
    for r in D.RECIPES:
        key = (r["machine"], frozenset(e[0] for e in r["ins"]))
        if key in seen:
            ERRORS.append(f"recettes indiscernables dans {r['machine']} : mêmes entrées {sorted(key[1])}")
        seen[key] = True
    for m in D.MACHINES:
        if m["id"] not in n:
            ERRORS.append(f"multibloc sans recette : {m['id']}")
        c = m["ctrl"]
        wjson(out / "controleur" / f"{m['id']}.json", shaped(
            f"{D.MMR}:controller", 1, ["C0C", "3X1", "C2C"],
            {"C": casing_of(m), "0": c[0], "1": c[1], "2": c[2], "3": c[3], "X": m["center"]},
            {f"{D.MMR}:machine": D.B(m["id"])}))
    for i, (res, cnt, pat, keys) in enumerate(D.SHAPED):
        wjson(out / "etabli" / f"forme_{i}.json", shaped(res, cnt, pat, keys))
    for i, (res, cnt, ings) in enumerate(D.SHAPELESS):
        wjson(out / "etabli" / f"libre_{i}.json", shapeless(res, cnt, ings))
    for i, (src, dst) in enumerate(D.SMELT):
        check_item(src, "four"); check_item(dst, "four")
        for typ, t in (("smelting", 200), ("blasting", 100)):
            wjson(out / "four" / f"{typ}_{i}.json", {"type": f"minecraft:{typ}", "category": "misc", "ingredient": ingredient(src),
                                                     "result": {"id": dst}, "experience": 0.1, "cookingtime": t})
    for g in D.GEAR:
        for suffix, _, _, _, pat in D.GEAR_PIECES:
            keys = {"P": g["plate"], "R": g["rod"], "M": g.get("core")}
            pat = [row if keys["M"] else row.replace("M", " ") for row in pat]
            used = {k: v for k, v in keys.items() if v and any(k in row for row in pat)}
            wjson(out / "equipement" / f"{g['id']}_{suffix}.json", shaped(D.B(f"{g['id']}_{suffix}"), 1, pat, used))
    for g in D.GEAR:  # étiquette de réparation : le registre ne peut pas nommer un objet pas encore créé
        wjson(ROOT / f"kubejs/data/bassecour/tags/item/reparation/{g['id']}.json", {"replace": False, "values": [g["plate"]]})
    for i, (src, dst) in enumerate(D.STONECUT):
        check_item(src, "tailleur"); check_item(dst, "tailleur")
        wjson(out / "tailleur" / f"passerelle_{i}.json", {"type": "minecraft:stonecutting", "ingredient": ingredient(src),
                                                         "result": {"id": dst, "count": 1}})
    # trappes : minuscules à la main, puis un palier par chapitre
    base = D.B("briques_refractaires")
    tiny = {"inputbus": ["minecraft:hopper"], "outputbus": ["#c:chests/wooden"],
            "fluidinputhatch": ["minecraft:bucket", "minecraft:hopper"], "fluidoutputhatch": ["minecraft:bucket", "#c:chests/wooden"],
            "energyinputhatch": ["minecraft:redstone_block", "minecraft:hopper"],
            "energyoutputhatch": ["minecraft:redstone_block", "#c:chests/wooden"]}
    steps = [("small", "tiny", D.B("brique_refractaire"))] + \
            [(D.HATCH_TIER[c], D.HATCH_PREV[D.HATCH_TIER[c]], D.B(D.PLATE[c])) for c in range(2, 7)]
    for fam, extra in tiny.items():
        wjson(out / "trappe" / f"{fam}_tiny.json", shapeless(f"{D.MMR}:{fam}_tiny", 1, [base] + extra))
        for tier, prev, plate in steps:
            wjson(out / "trappe" / f"{fam}_{tier}.json", shapeless(f"{D.MMR}:{fam}_{tier}", 1, [f"{D.MMR}:{fam}_{prev}"] + [plate] * 4))
    for tier, module, plate, prev in D.PARALLEL:
        wjson(out / "trappe" / f"parallele_{tier}.json", shaped(f"{D.MMR}:parallel_hatch_{tier}", 1, [" M ", "PHP", " P "],
                                                              {"M": D.B(module), "P": D.B(plate), "H": prev}))
    for fam in ("energyinputhatch", "energyoutputhatch"):
        wjson(out / "trappe" / f"{fam}_ultimate.json",
              shapeless(f"{D.MMR}:{fam}_ultimate", 1, [f"{D.MMR}:{fam}_ludicrous"] + [D.B("stellarite_plate")] * 4))
    # retraits
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "ServerEvents.recipes(event => {"]
    for o in D.REMOVE_OUTPUT:
        check_item(o, "retrait")
        L.append(f"  event.remove({{ output: {js(o)}, not: {{ mod: 'kubejs' }} }})")
    for rid in D.REMOVE_IDS:
        L.append(f"  event.remove({{ id: {js(rid)} }})")
    # trappes et carters d'origine de MMR : remplacés par les nôtres (un palier par chapitre)
    L.append("  event.remove({ id: /^modular_machinery_reborn:/ })")
    L += ["})", ""]
    # les recettes du datapack kubejs/data ont l'espace de noms bassecour : on ne retire que les autres
    txt = "\n".join(L).replace("not: { mod: 'kubejs' }", "not: { id: /^bassecour:/ }")
    p = ROOT / "kubejs/server_scripts/bassecour_retraits.js"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(txt)


# ------------------------------------------------------------------ atteignabilité
def check_reachability():
    """Chaque multibloc doit pouvoir être bâti avec ce qui existe déjà : les objets des autres
    mods sont supposés disponibles, les objets maison seulement s'ils sortent d'un établi, d'un
    four ou d'une machine déjà bâtie. Attrape les cercles (machine qui a besoin de son produit)."""
    own = lambda i: i.lstrip("#~").startswith("bassecour:")
    have, built = set(D.SEEDS), set()
    crafts = [(res, [v for v in keys.values()]) for res, _, _, keys in D.SHAPED]
    crafts += [(res, list(ings)) for res, _, ings in D.SHAPELESS]
    crafts += [(dst, [src]) for src, dst in D.SMELT]
    crafts += [(D.B(f"{g['id']}_{pc[0]}"), [g["plate"], g["rod"]] + ([g["core"]] if g.get("core") else [])) for g in D.GEAR for pc in D.GEAR_PIECES]
    ok = lambda i: (not own(i)) or i.lstrip("~") in have
    changed = True
    while changed:
        changed = False
        for res, ins in crafts:
            if res not in have and all(ok(i) for i in ins):
                have.add(res); changed = True
        for m in D.MACHINES:
            if m["id"] in built:
                continue
            need = [casing_of(m), m["center"]] + list(m["ctrl"]) + ([m["core"]] if m.get("core") else [])
            if all(ok(i) for i in need):
                built.add(m["id"]); changed = True
        for r in D.RECIPES:
            if r["machine"] in built and all(ok(e[0]) for e in r["ins"]):
                for e in r["outs"]:
                    o = e[0].lstrip("~")
                    if o not in have:
                        have.add(o); changed = True
    for m in D.MACHINES:
        if m["id"] not in built:
            need = [casing_of(m), m["center"]] + list(m["ctrl"]) + ([m["core"]] if m.get("core") else [])
            ERRORS.append(f"multibloc impossible à bâtir : {m['id']} (manque {sorted(i for i in need if not ok(i))})")
    for i in sorted(OWN_ITEMS):
        if i not in have and i.startswith("bassecour:"):
            ERRORS.append(f"objet maison impossible à obtenir : {i}")


# ------------------------------------------------------------------ poules
def gen_hidden_chickens():
    """Poules d'origine dont l'objet pondu vient d'un mod absent du pack : masquées dans JEI."""
    defaults = json.loads((Path(__file__).parent / "roost_defaults.json").read_text())
    dead = sorted(f"chicken_roost:{c['id']}" for c in defaults if c["dropitem"] not in KNOWN)
    L = ["// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.",
         "// Poules d'origine qui pondent un objet d'un mod absent du pack : inutiles, donc masquées.",
         "RecipeViewerEvents.removeEntries('item', event => {"]
    L += [f"  event.remove({js(i)})" for i in dead + D.HIDE_ITEMS if i in KNOWN]
    L += ["})", ""]
    p = ROOT / "kubejs/client_scripts/bassecour_masques.js"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(L))


def gen_chickens():
    defaults = {c["id"]: c for c in json.loads((GEN / "roost_defaults.json").read_text())}
    conf = []
    out = ROOT / "kubejs/data/bassecour/recipe"
    tags = {}
    for cid, name, drop, tier, basec in D.CHICKENS:
        check_item(drop, f"poule {cid}")
        if basec not in defaults:
            ERRORS.append(f"poule {cid}: poule de base inconnue {basec}"); continue
        b = defaults[basec]
        e = dict(b); e.update({"ChickenName": EN.CHICKENS[cid], "id": cid, "dropitem": drop, "tier": tier, "eggtime": 600})
        conf.append(e)
        item = f"chicken_roost:{cid}"
        wjson(out / "poule" / f"creer_{cid}.json", {
            "type": "minecraft:crafting_shapeless", "category": "misc",
            "ingredients": [{"item": f"chicken_roost:{basec}"}] + [ingredient(drop)] * 8, "result": {"id": item, "count": 1}})
        wjson(out / "poule" / f"elevage_{cid}.json", {
            "type": "chicken_roost:basic_breeding", "food": {"tag": f"c:seeds/tier{tier}orup"},
            "left-chicken": {"item": item}, "right-chicken": {"item": item}, "time": 20, "output": {"item": item}})
        wjson(out / "poule" / f"ponte_{cid}.json", {
            "type": "chicken_roost:roost_output", "food": {"tag": f"c:seeds/tier{tier}orup"},
            "chicken": {"item": item}, "time": 20, "output": {"item": drop}})
        tags.setdefault(tier, []).append(item)
    for cid, res in D.WILD.items():
        wjson(out / "poule" / f"sauvage_{cid}.json", shapeless(f"chicken_roost:{cid}", 1, ["minecraft:egg", res]))
    wjson(ROOT / "crlib/custom/bassecour.json", conf)
    tdir = ROOT / "kubejs/data/c/tags/item/roost"
    shutil.rmtree(tdir, ignore_errors=True)
    allc = []
    for tier, items in tags.items():
        wjson(tdir / f"tier{tier}.json", {"replace": False, "values": [{"id": i, "required": False} for i in items]})
        allc += items
    wjson(tdir / "tiered.json", {"replace": False, "values": [{"id": i, "required": False} for i in allc]})


def main():
    gen_assets()
    gen_registry()
    gen_machines()
    gen_recipes()
    check_reachability()
    gen_wrapped_tags()
    gen_chickens()
    gen_hidden_chickens()
    from mainline import build_book  # noqa: E402
    stats = build_book(ROOT, GEN, ERRORS, block_count, casing_of)
    if ERRORS:
        print("\n".join(sorted(set(ERRORS))))
        print(f"{len(set(ERRORS))} erreur(s)")
        return 1
    print(f"OK : {len(D.ITEMS)} objets, {len(D.BLOCKS)} blocs, {len(D.FLUIDS)} fluides, {len(D.MACHINES)} multiblocs, "
          f"{len(D.RECIPES)} recettes de multibloc, {len(D.CHICKENS)} poules, {stats}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
