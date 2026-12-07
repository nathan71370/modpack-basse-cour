// Sonde de test (copiée dans l'instance de test par tools/client_test.sh, jamais livrée) :
// écrit dans le journal KubeJS du client le nom affiché de quelques objets, dans la langue du jeu.
ClientEvents.loggedIn(function (event) {
  var keys = ['item.bassecour.fonte_ingot', 'item.bassecour.stellarite_chestplate', 'block.bassecour.carter_fonte',
    'bassecour.malaxeur', 'bassecour.couveuse_stellaire', 'item.chicken_roost.c_bc_fonte', 'item.bassecour.vapeur_bucket']
  keys.forEach(function (k) {
    try { console.log('SONDE ' + k + ' = ' + Text.translate(k).getString()) } catch (x) { console.log('SONDE ' + k + ' ERREUR ' + x) }
  })
  try { console.log('SONDE fluide = ' + Fluid.of('bassecour:vapeur', 1000).getHoverName().getString()) } catch (x) { console.log('SONDE fluide ERREUR ' + x) }
  try { console.log('SONDE langue = ' + Client.options.languageCode) } catch (x) { console.log('SONDE langue ERREUR ' + x) }
})
