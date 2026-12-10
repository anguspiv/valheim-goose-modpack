# Changelog

## 2.2.0 - 2026-12-09

Combat tuning for a fresh start; see `docs/config-decisions-2.2.0.md`.

- Mod list: StructureDamageTweaks 1.3.2 added (server + client). Player-built pieces take a third of the damage from any source; tamed animals do none.

- Enemies scale as if one extra player is nearby (+30% health, +4% damage).
- Stamina regenerates 50% faster instead of 100%; drains unchanged.
- Food lasts 25% longer instead of 50%; buffs still do not fade.
- Skills level 25% faster instead of 50%.
- Forsaken power cooldown back to vanilla (20 min).
- Enemies can damage built structures again, at a third of vanilla damage; boats and carts stay immune.
- Workbenches block spawns within 20 m instead of 50 m; build range stays 50 m.
- Tamed animals are essential (knocked down, not killed) and tame 50% faster.
- Nights a little darker (night brightness modifier 3, was 5; vanilla 0); demister radii 12/16/8 instead of 20/24/10.
- Player inventory 7 rows; iron, blackmetal and grausten chests, carts and longships 8x6.
- No skill loss on death (server also runs the casual death preset: gear stays equipped).
- Bows: +50% accuracy, scaling with skill. Ballistas ignore players.
- Quick Stack reaches 20 m and puts trophies in one chest. PlantEasily: 3x3 grid, no stamina, harvest radius 5.

## 2.1.1 - 2026-11-13

- No gameplay change. Release now publishes to Thunderstore automatically from the GitHub release workflow.

## 2.1.0 - 2026-11-13

- Mod list: TeleportEverything removed (it pulled in TeleportBoats and QuickTeleport); TeleportCreatures and TeleportCarts added directly; Quick Stack Store Sort Trash Restock and PlantEasily added (client only).
- ValheimPlus 10.4.0 config moved to `org.bepinex.plugins.valheim_plus.cfg` with the agreed server settings: 2x gathering, pickables and drops; 2x station speeds with auto fuel and deposit; craft from chests at 50 m; bigger chests and carry weight; no structural integrity; brighter nights; bigger demister; faster breeding and eggs; 25% faster boats.
- PortalStations: teleport anything, personal device needs no fuel, anyone can rename stations.
- TeleportCreatures: only tames that follow you come through portals by default.
- Quick Stack: area stacking into nearby chests enabled. PlantEasily: replant on harvest.
- Installer: `--target` mode for the server image, YAML config support, removes the old `valheim_plus.cfg`.

## 2.0.0 - 2026-11-02

- Valheim 1.0 mod versions; Steam Deck installer.
