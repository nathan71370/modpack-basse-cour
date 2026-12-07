// Relevé des identifiants du pack (serveur de test uniquement, copié par tools/dump_registries.sh) :
// objets, créatures, dimensions. Sert à valider les quêtes.
ServerEvents.loaded(function (event) {
  try {
    var BIR = Java.loadClass('net.minecraft.core.registries.BuiltInRegistries')
    var items = [], ents = [], dims = []
    BIR.ITEM.keySet().forEach(function (k) { items.push(String(k)) })
    BIR.ENTITY_TYPE.keySet().forEach(function (k) { ents.push(String(k)) })
    event.server.levelKeys().forEach(function (k) { dims.push(String(k.location())) })
    JsonIO.write('kubejs/exported/registres.json', { items: items, entities: ents, dimensions: dims })
    console.log('DUMP ' + items.length + ' objets, ' + ents.length + ' creatures, ' + dims.length + ' dimensions')
  } catch (e) { console.log('DUMP echec ' + e) }
})
