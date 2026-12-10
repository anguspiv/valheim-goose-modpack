# goose_modpack 2.2.0 config decisions (agreed with Angus 2026-12-08)

## Intent

Combat felt a little too easy in the last world. Fresh characters, mostly one player with one or
two friends sometimes. Make fights tighter, keep dying cheap (the walk back is the only cost),
and keep every chore-removal setting from 2.1.0.

## Approaches considered

- Vanilla world modifier `-modifier combat hard` (enemy damage x1.5, player damage x0.85, bigger
  and faster enemies). Rejected for now: too large a step while the stamina buffs stay.
- ValheimPlus-only trim with a mild enemy bump through `extraPlayerCountNearby`. **Chosen.**
- Both. Held in reserve: if Black Forest still rolls over, add `combat hard` on the server.

## ValheimPlus (`config/org.bepinex.plugins.valheim_plus.cfg`), changes from 2.1.1

Harder:

| Section.key | 2.1.1 | 2.2.0 | Why |
|---|---|---|---|
| Game.extraPlayerCountNearby | 0 | 1 | enemies scale as if one more player: +30% health, +4% damage |
| Stamina.staminaRegen | 100 | 50 | the bar refills slower; drains stay -25, delay stays 0 |
| Food.foodDurationMultiplier | 50 | 25 | plan food for long runs; disableFoodDegradation stays true |
| Experience.* (all 24 skills) | 50 | 25 | slower out-levelling of the biome |
| Player.guardianBuffCooldown | 600 | 1200 | vanilla: forsaken power once per fight |
| StructuralIntegrity.disableDamageToPlayerStructures | true | false | raids and trolls can break walls, at a third of vanilla damage (StructureDamageTweaks, below); boats, carts, weather, snow, lava, integrity unchanged |
| Workbench.workbenchEnemySpawnRange | 0 (= range 50) | 20 | benches stop sterilising 50 m; build range stays 50 |
| Tameable.mortality | 2 (immortal) | 1 (essential) | tames go down and recover, never die |
| Brightness.nightBrightnessMultiplier | 5 | 3 | not a multiplier: V+ says 5 to 10 is roughly double brightness; 3 keeps nights readable, still night |
| Demister.wispLight / wispTorch / mistwalker | 20 / 24 / 10 | 12 / 16 / 8 | mist dangerous at range |
| Inventory.playerInventoryRows | 9 | 7 | some carry decisions |
| Inventory.ironChestRows, blackmetalChestRows, graustenChestRows, cartInventoryRows | 10 | 6 | columns stay 8 |
| Inventory.longboatInventoryRows, drakkarInventoryRows | 15 | 6 | columns stay 8 |

Softer or convenience:

| Section.key | 2.1.1 | 2.2.0 | Why |
|---|---|---|---|
| Player.deathPenaltyMultiplier | 0 | -100 | zero skill loss on death |
| PlayerProjectile.enabled | false | true | |
| PlayerProjectile.playerMinChargeAccuracyMultiplier, playerMaxChargeAccuracyMultiplier | 0 | 50 | bows feel better at skill; velocities stay 0 |
| PlayerProjectile.enableScaleWithSkillLevel | false | true | accuracy bonus grows with Bows skill |
| Turret.enabled, Turret.ignorePlayers | false | true | ballistas never shoot players; other Turret keys stay 0/false |
| Tameable.tameTimeMultiplier | 0 | -50 | faster taming |

Everything else stays as in 2.1.0: x2 gathering, pickables and loot; carry weight 800; durability
200; fall damage -50 (cap 20); all station automation and speeds; farming and breeding; shared map
with 150 m reveal; build conveniences; Armor, Shields, Ward, Time, Chat, FirstPerson, magic and
build-helper sections off; wood chest 5x6, personal chest 4x6, karve 6x4.

## Other mods

- Quick Stack (`config/goldenrevolver.quick_stack_store.cfg`): `QuickStackToNearbyRange` and
  `RestockFromNearbyRange` 10 -> 20, `QuickStackTrophiesIntoSameContainer` false -> true.
- PlantEasily (`config/advize.PlantEasily.cfg`): `UseStamina` true -> false, `HarvestRadius` 3 -> 5,
  `Rows` and `Columns` 2 -> 3.
- PortalStations, TeleportCreatures, TeleportCarts: unchanged.
- **New: StructureDamageTweaks 1.3.2 (Gratak)**, server + client, `config/StructureDamageTweaks.cfg`. Angus asked
  on the PR that non-enemy damage stay off and that builds not be too easy to destroy. ValheimPlus has no
  piece-health knob and its damage switch is all-or-nothing, so this mod multiplies every hit on a
  player-built piece by `0.33` (flat: no boss keys, `GlobalKeysMultipliers = 0.33,0.33`, see the comment in
  the file for why two entries). Tamed creatures do no damage to builds. Rain handling left to ValheimPlus.
  Falling trees, fire and your own swings are also back, at a third. Considered and rejected:
  Rhenn/StructureDamageManager (blocks sources, no multiplier), shudnal/BuildPiecesCustomized (per-piece
  files), Smoothbrain/Building (a grind skill), reverting to invulnerable (raids stay noise).

## Server (anguspiv/valheim-server, `server/fly.toml`)

`SERVER_ARGS = "-modifier deathpenalty casual"`: worn gear stays on the body, the bag drops at the
tombstone; the 1% skill loss that `casual` keeps is zeroed by the V+ value above. Raids stay at the
default. Combat modifier stays Normal.

## Rollout

Tag `v2.2.0` (release workflow publishes to Thunderstore and creates the GitHub release), merge
the server PR, `/valheim update` in Discord (a stopped server picks 2.2.0 up on its next start),
players click Update in r2modman or re-run the install command from `/valheim setup`.

## Expectation

Noticeably tighter, not hard. Next knob if still soft: `-modifier combat hard` in `SERVER_ARGS`.
