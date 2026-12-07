// Fichier généré par tools/gen/generate.py — ne pas modifier à la main.
ServerEvents.recipes(event => {
  event.remove({ output: "mekanism:steel_casing", not: { id: /^bassecour:/ } })
  event.remove({ output: "ae2:controller", not: { id: /^bassecour:/ } })
  event.remove({ output: "ad_astra:nasa_workbench", not: { id: /^bassecour:/ } })
  event.remove({ output: "industrialforegoing:machine_frame_pity", not: { id: /^bassecour:/ } })
  event.remove({ output: "powah:energizing_orb", not: { id: /^bassecour:/ } })
  event.remove({ output: "oritech:machine_core_1", not: { id: /^bassecour:/ } })
  event.remove({ id: /^modular_machinery_reborn:/ })
})
