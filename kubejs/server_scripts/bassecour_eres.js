// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.
// Boss maison : un appeau (clic droit) invoque une créature renforcée ; à sa mort elle lâche son trophée.
var BC_BOSS = {
  1: { ent: "mutantmonsters:mutant_zombie", hp: 300, scale: 1.3, dmg: 0.25, drops: 4 },
  2: { ent: "mutantmonsters:mutant_skeleton", hp: 400, scale: 1.3, dmg: 0.4, drops: 4 },
  3: { ent: "mowziesmobs:ferrous_wroughtnaut", hp: 160, scale: 1.25, dmg: 0.5, drops: 4 },
  4: { ent: "cataclysm:netherite_monstrosity", hp: 600, scale: 1.15, dmg: 0.3, drops: 4 },
  5: { ent: "cataclysm:the_prowler", hp: 500, scale: 1.3, dmg: 0.5, drops: 4 },
  6: { ent: "cataclysm:ender_guardian", hp: 900, scale: 1.3, dmg: 0.6, drops: 6 },
}
function bcSummon(server, who, n) {
  var b = BC_BOSS[n], tag = 'bassecour_boss_' + n, sel = '@e[tag=' + tag + ',tag=!bc_pret,sort=nearest,limit=1]'
  var at = 'execute as ' + who + ' at @s positioned ^ ^ ^5 run '
  var nom = JSON.stringify(JSON.stringify({ translate: 'entity.bassecour.boss_' + n, color: 'gold' }))
  server.runCommandSilent(at + 'summon ' + b.ent + ' ~ ~1 ~ {Tags:[' + tag + '],PersistenceRequired:1b,CustomName:' + nom + '}')
  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.max_health base set ' + b.hp)
  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.scale base set ' + b.scale)
  server.runCommandSilent(at + 'attribute ' + sel + ' minecraft:generic.attack_damage modifier add bassecour:boss ' + b.dmg + ' add_multiplied_total')
  server.runCommandSilent(at + 'data merge entity ' + sel + ' {Health:' + b.hp + 'f}')
  server.runCommandSilent(at + 'tag ' + sel + ' add bc_pret')
  server.runCommandSilent(at + 'playsound minecraft:entity.wither.spawn hostile @a[distance=..48] ~ ~ ~ 1 0.7')
}
ItemEvents.rightClicked("bassecour:appeau_1", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 1)
  if (!event.player.creative) event.item.count--
})
ItemEvents.rightClicked("bassecour:appeau_2", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 2)
  if (!event.player.creative) event.item.count--
})
ItemEvents.rightClicked("bassecour:appeau_3", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 3)
  if (!event.player.creative) event.item.count--
})
ItemEvents.rightClicked("bassecour:appeau_4", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 4)
  if (!event.player.creative) event.item.count--
})
ItemEvents.rightClicked("bassecour:appeau_5", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 5)
  if (!event.player.creative) event.item.count--
})
ItemEvents.rightClicked("bassecour:appeau_6", event => {
  if (event.level.clientSide) return
  bcSummon(event.server, event.player.username, 6)
  if (!event.player.creative) event.item.count--
})
EntityEvents.death(event => {
  var e = event.entity
  if (e.level.clientSide) return
  for (var n in BC_BOSS) {
    if (!e.tags.contains('bassecour_boss_' + n)) continue
    console.log('Boss maison ' + n + ' vaincu en ' + e.level.dimension)
    event.server.runCommandSilent('execute in ' + e.level.dimension + ' positioned ' + e.x + ' ' + e.y + ' ' + e.z + ' run summon item ~ ~0.5 ~ {Item:{id:"bassecour:trophee_' + n + '",count:' + BC_BOSS[n].drops + '},Glowing:1b,PickupDelay:20}')
  }
})
ServerEvents.commandRegistry(event => {
  var C = event.commands, A = event.arguments
  event.register(C.literal('bcboss').requires(s => s.hasPermission(2))
    .then(C.argument('joueur', A.STRING.create(event)).then(C.argument('n', A.INTEGER.create(event))
      .executes(ctx => { bcSummon(ctx.source.server, A.STRING.getResult(ctx, 'joueur'), A.INTEGER.getResult(ctx, 'n')); return 1 }))))
})

// Objets d'ère : ils agissent depuis l'inventaire.
function bcHas(p, id) { return p.inventory.count(id) > 0 }
function bcAttr(p, on, attr, id, v, op) { if (on) p.modifyAttribute(attr, id, v, op); else p.removeAttribute(attr, id) }
PlayerEvents.tick(event => {
  var p = event.player
  if (p.tickCount % 10 != 0) return
  var exo = bcHas(p, 'bassecour:exosquelette')
  bcAttr(p, exo, 'minecraft:generic.step_height', 'bassecour:exo_pas', 0.6, 'add_value')
  bcAttr(p, exo, 'minecraft:generic.movement_speed', 'bassecour:exo_vitesse', 0.15, 'add_multiplied_base')
  bcAttr(p, exo, 'minecraft:generic.attack_damage', 'bassecour:exo_force', 3, 'add_value')
  bcAttr(p, exo, 'minecraft:generic.knockback_resistance', 'bassecour:exo_appui', 0.5, 'add_value')
  var gant = bcHas(p, 'bassecour:gant_telemanipulateur')
  bcAttr(p, gant, 'minecraft:player.block_interaction_range', 'bassecour:gant_blocs', 4, 'add_value')
  bcAttr(p, gant, 'minecraft:player.entity_interaction_range', 'bassecour:gant_coups', 2, 'add_value')
  bcAttr(p, gant, 'minecraft:player.block_break_speed', 'bassecour:gant_minage', 0.3, 'add_multiplied_base')
  if (bcHas(p, 'bassecour:aimant_induction') && !p.crouching)
    event.server.runCommandSilent('execute as ' + p.username + ' at @s run tp @e[type=minecraft:item,distance=..8] @s')
  if (p.tickCount % 20 != 0) return
  var plein = null, inv = p.inventory
  for (var i = 0; i < inv.containerSize; i++) {
    var st = inv.getItem(i)
    if (st.id == 'bassecour:reacteur_dorsal' && st.damageValue < st.maxDamage - 1) { plein = st; break }
  }
  bcAttr(p, plein != null, 'neoforge:creative_flight', 'bassecour:reacteur', 1, 'add_value')
  if (plein != null && p.abilities.flying && !p.creative && !p.spectator && !bcSet(p, 'stellarite')) plein.damageValue = plein.damageValue + 1
})

// Masse du fondeur : mine en 3×3 dans le plan de la face visée (un seul bloc si le joueur est accroupi).
var bcMasse = false
function bcSledge(player, block) {
  if (bcMasse || player.crouching || player.mainHandItem.id != 'bassecour:masse_fondeur') return 0
  var pitch = player.pitch, yaw = ((player.yaw % 360) + 360) % 360, n = 0
  var plan = Math.abs(pitch) > 50 ? 'y' : ((yaw > 45 && yaw < 135) || (yaw > 225 && yaw < 315)) ? 'x' : 'z'
  bcMasse = true
  try {
    for (var a = -1; a <= 1; a++) for (var b = -1; b <= 1; b++) {
      if (a == 0 && b == 0) continue
      var o = plan == 'y' ? block.offset(a, 0, b) : plan == 'x' ? block.offset(0, a, b) : block.offset(a, b, 0)
      if (o.hasTag('minecraft:mineable/pickaxe') && player.mainHandItem.id == 'bassecour:masse_fondeur' && player.gameMode.destroyBlock(o.pos)) n++
    }
  } finally { bcMasse = false }
  return n
}
BlockEvents.broken(event => { if (event.player && !event.level.clientSide) bcSledge(event.player, event.block) })
