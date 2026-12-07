# Erreurs connues au démarrage (sans effet en jeu)

- `RecipeManager: Parsing error loading recipe everycomp:…/malum:…/farmersdelight:integration…` : recettes de compatibilité visant des objets de mods absents ou renommés. Les recettes concernées n'existent simplement pas.
- `LootDataType: Couldn't parse … wares:… / idas:…` et `TagLoader … idas:has_structure/byg…` : tables de butin et étiquettes prévues pour des mods absents (Wares, BYG).
- `AlmostUnified: forbidden_arcanus:stella_arcanum is bound to multiple stone variant tags` : avertissement, le minerai reste utilisable.
- `enderio:xpjuice … data map` : fluide optionnel absent.
- Côté client, à la connexion : `smallships … Cannot call getFullPath() on non-file config` et `Error executing task on Client` (synchronisation de la config de Small Ships), `UGJEIPlugin undergarden:jei` (page JEI d'Undergarden), `GeckoLib: Unable to parse animation`, `Tips: Failed to load tip aether:…` : défauts des mods eux-mêmes, le client entre et joue normalement (vérifié par `tools/client_test.sh`).
