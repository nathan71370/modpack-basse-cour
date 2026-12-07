// Sonde de test côté serveur (à copier à la main dans .boot-test/kubejs/server_scripts, jamais livrée) :
// `tag <joueur> add bc_test_masse` fait casser au joueur le bloc 3 201 0 comme s'il le minait.
PlayerEvents.tick(function (event) {
  var p = event.player
  if (!p.tags.contains('bc_test_masse')) return
  p.removeTag('bc_test_masse')
  var etape = 'position'
  try {
    var pos = new BlockPos(3, 201, 0)
    etape = 'mode de jeu'
    var gm = p.gameMode
    etape = 'casse (' + gm + ')'
    console.log('SONDE masse : ' + gm.destroyBlock(pos))
  } catch (x) { console.error('SONDE masse, étape ' + etape + ' : ' + x) }
})
