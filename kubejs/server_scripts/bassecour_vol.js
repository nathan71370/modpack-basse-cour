// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.
// Bonus d'armure complète de chaque gamme ; la stellarite permet en plus de voler.
function bcSet(p, g) {
  return p.headArmorItem.id == 'bassecour:' + g + '_helmet' && p.chestArmorItem.id == 'bassecour:' + g + '_chestplate'
    && p.legsArmorItem.id == 'bassecour:' + g + '_leggings' && p.feetArmorItem.id == 'bassecour:' + g + '_boots'
}
PlayerEvents.tick(event => {
  var p = event.player
  if (p.tickCount % 20 != 0) return
  if (bcSet(p, "cupralite")) p.potionEffects.add("minecraft:haste", 300, 0, true, false)
  if (bcSet(p, "composite")) p.potionEffects.add("minecraft:speed", 300, 0, true, false)
  if (bcSet(p, "composite")) p.potionEffects.add("minecraft:fire_resistance", 300, 0, true, false)
  if (bcSet(p, "stellarite")) p.potionEffects.add("minecraft:fire_resistance", 300, 0, true, false)
  if (bcSet(p, "stellarite")) p.potionEffects.add("minecraft:night_vision", 300, 0, true, false)
  if (bcSet(p, 'stellarite')) p.modifyAttribute('neoforge:creative_flight', 'bassecour:vol_stellaire', 1, 'add_value')
  else p.removeAttribute('neoforge:creative_flight', 'bassecour:vol_stellaire')
})
