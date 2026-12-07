// Test en jeu (serveur de test uniquement, copié par tools/ingame_test.sh).
// Pour CHAQUE recette de multibloc : construit la machine dans le ciel, pose les trappes,
// fournit exactement les ingrédients, le fluide et le courant, puis vérifie les sorties.
// Le plan (kubejs/data/bassecour/_plan.json) est écrit par tools/ingame_test.sh depuis design.py.
var BC_Y = 200
var BC_MMR = 'modular_machinery_reborn:'

ServerEvents.loaded(function (event) {
  var server = event.server
  var run = function (c) { server.runCommandSilent(c) }
  var plan = JsonIO.read('kubejs/data/bassecour/_plan.json')
  var recs = []
  plan.recettes.forEach(function (r) { recs.push(r) })
  var tEnd = Number(plan.fin), tLong = Number(plan.fin_longue)
  console.log('TEST debut ' + recs.length + ' recettes')
  // forceload : 256 tronçons au plus par commande
  for (var cx = 0; cx < recs.length * 16 + 16; cx += 1600) run('forceload add ' + cx + ' 0 ' + Math.min(cx + 1599, recs.length * 16 + 16) + ' 31')
  var built = []
  server.scheduleInTicks(60, function () {
    for (var n = 0; n < recs.length; n++) built.push(bcBuild(run, recs[n], n))
    console.log('TEST construction faite')
  })
  server.scheduleInTicks(120, function () {
    var lvl = server.overworld()
    for (var n = 0; n < recs.length; n++) bcFeed(lvl, recs[n], built[n])
    console.log('TEST ingredients poses')
  })
  var charge = function () {
    var lvl = server.overworld()
    for (var n = 0; n < recs.length; n++) if (built[n] && built[n].ein) bcCharge(lvl, built[n].ein)
  }
  for (var t = 120; t < tLong; t += 5) server.scheduleInTicks(t, charge)
  var verify = function (longues) {
    var lvl = server.overworld()
    var ok = 0, total = 0
    for (var n = 0; n < recs.length; n++) {
      var isLong = Number(recs[n].temps) + 300 > tEnd
      if (isLong != longues) continue
      total++
      if (bcCheck(lvl, recs[n], built[n])) ok++
    }
    console.log('TEST bilan ' + (longues ? 'longues' : 'courtes') + ' ' + ok + '/' + total)
    if (longues) console.log('TEST fin')
  }
  server.scheduleInTicks(tEnd, function () { verify(false) })
  server.scheduleInTicks(tLong, function () { verify(true) })
})

function bcBuild(run, r, n) {
  var id = String(r.machine)
  var def = JsonIO.read('kubejs/data/bassecour/machines/' + id + '.json')
  var pat = def.structure.pattern, keys = def.structure.keys
  var casing = String(keys.a)
  var x0 = n * 16 + 2, z0 = 4
  var faces = [], ctrl = null
  var y, z, x, rows, row, ch, pos
  for (y = 0; y < pat.size(); y++) {
    rows = pat.get(y)
    for (z = 0; z < rows.size(); z++) {
      row = String(rows.get(z))
      for (x = 0; x < row.length; x++) {
        ch = row.charAt(x)
        pos = (x0 + x) + ' ' + (BC_Y + y) + ' ' + (z0 + z)
        if (ch == 'm') ctrl = [x0 + x, BC_Y + y, z0 + z]
        else if (ch == 'a') run('setblock ' + pos + ' ' + casing)
        else if (ch == 'c') { faces.push([x0 + x, BC_Y + y, z0 + z]); run('setblock ' + pos + ' ' + casing) }
        else if (ch == 'x') run('setblock ' + pos + ' ' + String(keys.x))
        else if (ch == 'k') run('setblock ' + pos + ' ' + String(keys.k))
      }
    }
  }
  var b = { ctrl: ctrl, fin: [], fout: [] }
  var f = 0, tier = String(r.palier)
  var place = function (kind) { var p = faces[f++]; run('setblock ' + p.join(' ') + ' ' + BC_MMR + kind + '_' + tier); return p }
  if (r.objets_in.size() > 0) b.inp = place('inputbus')
  if (r.objets_out.size() > 0) b.out = place('outputbus')
  var i
  for (i = 0; i < r.fluides_in.size(); i++) b.fin.push(place('fluidinputhatch'))
  for (i = 0; i < r.fluides_out.size(); i++) b.fout.push(place('fluidoutputhatch'))
  if (Number(r.courant) > 0) b.ein = place('energyinputhatch')
  if (Number(r.courant) < 0) b.eout = place('energyoutputhatch')
  run('setblock ' + ctrl.join(' ') + ' ' + BC_MMR + 'controller[facing=north]{machine:"bassecour:' + id + '"}')
  return b
}

function bcCap(lvl, capClass, p) {
  var pos = lvl.getBlock(p[0], p[1], p[2]).pos
  var dirs = Java.loadClass('net.minecraft.core.Direction').values()
  var cap = lvl.getCapability(capClass.BLOCK, pos, null)
  for (var di = 0; di < dirs.length && !cap; di++) cap = lvl.getCapability(capClass.BLOCK, pos, dirs[di])
  return cap
}

function bcFeed(lvl, r, b) {
  try {
    var FH = Java.loadClass('net.neoforged.neoforge.capabilities.Capabilities$FluidHandler')
    var FA = Java.loadClass('net.neoforged.neoforge.fluids.capability.IFluidHandler$FluidAction')
    var i, e, iid
    if (b.inp) {
      var inv = lvl.getBlock(b.inp[0], b.inp[1], b.inp[2]).inventory
      for (i = 0; i < r.objets_in.size(); i++) {
        e = r.objets_in.get(i); iid = String(e.get(0))
        if (iid.charAt(0) == '#') {
          // la DERNIÈRE variante de l'étiquette : prouve que la recette n'exige pas l'objet « préféré »
          var ids = Ingredient.of(iid).itemIds.toArray()
          if (ids.length == 0) { console.log('TEST ' + r.nom + ' ECHEC etiquette vide ' + iid); continue }
          iid = String(ids[ids.length - 1])
        }
        var left = inv.insertItem(Item.of(iid, Number(e.get(1))), false)
        if (left && !left.isEmpty()) console.log('TEST ' + r.nom + ' ECHEC insertion ' + iid)
      }
    }
    for (i = 0; i < r.fluides_in.size(); i++) {
      e = r.fluides_in.get(i)
      var cap = bcCap(lvl, FH, b.fin[i])
      var got = cap ? cap.fill(Fluid.of(String(e.get(0)), Number(e.get(1))), FA.EXECUTE) : -1
      if (got != Number(e.get(1))) console.log('TEST ' + r.nom + ' ECHEC remplissage ' + e.get(0) + ' = ' + got)
    }
  } catch (x) { console.log('TEST ' + r.nom + ' ECHEC alimentation ' + x) }
}

function bcCharge(lvl, p) {
  try {
    var EH = Java.loadClass('net.neoforged.neoforge.capabilities.Capabilities$EnergyStorage')
    var cap = bcCap(lvl, EH, p)
    if (cap) for (var k = 0; k < 4; k++) cap.receiveEnergy(1000000, false)
  } catch (x) { }
}

function bcCount(nbt, id) {
  // nombre total de l'objet ou du fluide `id` dans le NBT d'une trappe
  var s = String(nbt), total = 0, at = 0, key = 'id:"' + id + '"'
  while ((at = s.indexOf(key, at)) >= 0) {
    var before = s.substring(Math.max(0, at - 30), at)
    var m = before.match(/count:(\d+),$/)
    total += m ? Number(m[1]) : 1
    at += key.length
  }
  return total
}

function bcCheck(lvl, r, b) {
  var pb = [], i, e, n
  try {
    var st = String(lvl.getBlock(b.ctrl[0], b.ctrl[1], b.ctrl[2]).entityData.get('status'))
    for (i = 0; i < r.objets_out.size(); i++) {
      e = r.objets_out.get(i)
      n = bcCount(lvl.getBlock(b.out[0], b.out[1], b.out[2]).entityData, String(e.get(0)))
      if (n < Number(e.get(1))) pb.push(e.get(0) + ' ' + n + '/' + e.get(1))
    }
    for (i = 0; i < r.fluides_out.size(); i++) {
      e = r.fluides_out.get(i)
      n = 0  // la machine choisit elle-même la trappe de sortie : on compte dans toutes
      for (var k = 0; k < b.fout.length; k++) n += bcCount(lvl.getBlock(b.fout[k][0], b.fout[k][1], b.fout[k][2]).entityData, String(e.get(0)))
      if (n < Number(e.get(1))) pb.push(e.get(0) + ' ' + n + '/' + e.get(1) + ' mB')
    }
    if (b.eout) {
      var en = String(lvl.getBlock(b.eout[0], b.eout[1], b.eout[2]).entityData).match(/energy:(\d+)L/)
      if (!en || Number(en[1]) <= 0) pb.push('aucun courant produit')
    }
    // les entrées doivent avoir été consommées
    if (b.inp) {
      var inNbt = lvl.getBlock(b.inp[0], b.inp[1], b.inp[2]).entityData
      var rest = String(inNbt).match(/item:\{/g)
      var kept = r.gardes.size()
      if ((rest ? rest.length : 0) != kept) pb.push('entrées restantes ' + (rest ? rest.length : 0) + ' au lieu de ' + kept)
      for (i = 0; i < kept; i++) if (bcCount(inNbt, String(r.gardes.get(i))) != 1) pb.push('matrice consommée ' + r.gardes.get(i))
    }
    if (pb.length) console.log('TEST ' + r.nom + ' ECHEC ' + pb.join(' ; ') + ' (état ' + st.substring(0, 90) + ')')
    else console.log('TEST ' + r.nom + ' OK')
  } catch (x) { console.log('TEST ' + r.nom + ' ECHEC verification ' + x); return false }
  return pb.length == 0
}
