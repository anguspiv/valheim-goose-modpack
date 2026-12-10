# tests/test_config_values.py
import os, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VPLUS = os.path.join(ROOT, "config", "org.bepinex.plugins.valheim_plus.cfg")
QUICK = os.path.join(ROOT, "config", "goldenrevolver.quick_stack_store.cfg")
PLANT = os.path.join(ROOT, "config", "advize.PlantEasily.cfg")

def load_ini(path):
    data, sec = {}, None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line.startswith("[") and line.endswith("]"):
                sec = line[1:-1]; data.setdefault(sec, {}); continue
            if not line or line.startswith("#") or sec is None or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[sec][k.strip()] = v.strip()
    return data

EXPECTED_VPLUS = {
    "Game": {"extraPlayerCountNearby": "1"},
    "Stamina": {"staminaRegen": "50", "staminaRegenDelay": "0", "runStaminaDrain": "-25"},
    "StaminaUsage": {"swords": "-25", "axes": "-25", "hammer": "-25"},
    "Food": {"foodDurationMultiplier": "25", "disableFoodDegradation": "true"},
    "Player": {"guardianBuffCooldown": "1200", "guardianBuffDuration": "300",
               "deathPenaltyMultiplier": "-100", "baseMaximumWeight": "800",
               "fallDamageScalePercent": "-50", "maxFallDamage": "20"},
    "StructuralIntegrity": {"disableDamageToPlayerStructures": "false",
                            "disableDamageToPlayerBoats": "true", "disableStructuralIntegrity": "true"},
    "Workbench": {"workbenchEnemySpawnRange": "20", "workbenchRange": "50"},
    "Tameable": {"mortality": "1", "tameTimeMultiplier": "-50"},
    "Brightness": {"nightBrightnessMultiplier": "3"},
    "Demister": {"wispLight": "12", "wispTorch": "16", "mistwalker": "8"},
    "Inventory": {"playerInventoryRows": "7",
                  "ironChestColumns": "8", "ironChestRows": "6",
                  "blackmetalChestColumns": "8", "blackmetalChestRows": "6",
                  "graustenChestColumns": "8", "graustenChestRows": "6",
                  "cartInventoryColumns": "8", "cartInventoryRows": "6",
                  "longboatInventoryColumns": "8", "longboatInventoryRows": "6",
                  "drakkarInventoryColumns": "8", "drakkarInventoryRows": "6",
                  "woodChestColumns": "5", "woodChestRows": "6",
                  "personalChestColumns": "4", "personalChestRows": "6",
                  "karveInventoryColumns": "6", "karveInventoryRows": "4"},
    "PlayerProjectile": {"enabled": "true", "playerMinChargeVelocityMultiplier": "0",
                         "playerMaxChargeVelocityMultiplier": "0",
                         "playerMinChargeAccuracyMultiplier": "50",
                         "playerMaxChargeAccuracyMultiplier": "50",
                         "enableScaleWithSkillLevel": "true"},
    "Turret": {"enabled": "true", "ignorePlayers": "true", "unlimitedAmmo": "false",
               "turnRate": "0", "attackCooldown": "0", "viewDistance": "0", "projectileVelocity": "0"},
    "Armor": {"enabled": "false"}, "Shields": {"enabled": "false"}, "Ward": {"enabled": "false"},
    "Time": {"enabled": "false"}, "MonsterProjectile": {"enabled": "false"},
}

class ValheimPlusValues(unittest.TestCase):
    def test_agreed_values(self):
        cfg = load_ini(VPLUS)
        for sec, keys in EXPECTED_VPLUS.items():
            for k, v in keys.items():
                with self.subTest(section=sec, key=k):
                    self.assertEqual(cfg[sec][k], v)

    def test_every_skill_gains_25_percent(self):
        exp = load_ini(VPLUS)["Experience"]
        skills = {k: v for k, v in exp.items() if k != "enabled"}
        self.assertEqual(len(skills), 24)
        self.assertEqual(set(skills.values()), {"25"})

class OtherModValues(unittest.TestCase):
    def test_quick_stack(self):
        cfg = load_ini(QUICK)
        self.assertEqual(cfg["2.1 - Quick Stacking"]["QuickStackToNearbyRange"], "20")
        self.assertEqual(cfg["2.1 - Quick Stacking"]["QuickStackTrophiesIntoSameContainer"], "true")
        self.assertEqual(cfg["2.2 - Quick Restocking"]["RestockFromNearbyRange"], "20")
        self.assertEqual(cfg["2 - Quick Stacking and Restocking"]["AllowAreaStackingInMultiplayerWithoutMUC"], "true")

    def test_plant_easily(self):
        cfg = load_ini(PLANT)
        self.assertEqual(cfg["Difficulty"]["UseStamina"], "false")
        self.assertEqual(cfg["Harvesting"]["HarvestRadius"], "5")
        self.assertEqual(cfg["Harvesting"]["ReplantOnHarvest"], "true")
        self.assertEqual(cfg["General"]["Rows"], "3")
        self.assertEqual(cfg["General"]["Columns"], "3")


SDT = os.path.join(ROOT, "config", "StructureDamageTweaks.cfg")


class StructureDamageTweaksValues(unittest.TestCase):
    def test_pack_ships_the_mod_on_server_and_clients(self):
        import json
        with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as fh:
            deps = json.load(fh)["dependencies"]
        self.assertIn("Gratak-StructureDamageTweaks-1.3.2", deps)
        with open(os.path.join(ROOT, "server.json"), encoding="utf-8") as fh:
            client_only = json.load(fh)["client_only"]
        self.assertNotIn("Gratak-StructureDamageTweaks", client_only)

    def test_builds_take_a_third_of_the_damage_from_everything(self):
        cfg = load_ini(SDT)
        self.assertEqual(cfg["Category"]["NumberOfCategories"], "0")
        self.assertEqual(cfg["CategoryDefault"]["GlobalKeysNames"], "")
        # Two entries on purpose: the mod appends a trailing 1 when the two lists
        # are the same length, and an empty name list still counts as one name.
        self.assertEqual(cfg["CategoryDefault"]["GlobalKeysMultipliers"], "0.33,0.33")
        self.assertEqual(cfg["CategoryDefault"]["OnlyPlayerStructures"], "true")
        self.assertEqual(cfg["TamedCreatures"]["PreventTamedDamage"], "true")
        self.assertEqual(cfg["Rain"]["PreventRainDamage"], "false")
        self.assertEqual(cfg["AutoRepair"]["Timer"], "0")
