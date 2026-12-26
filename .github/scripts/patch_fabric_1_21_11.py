from pathlib import Path
import re

root = Path("src")
if not root.exists():
    raise SystemExit("Source directory src/ is missing; refusing to patch an unexpected tree.")

java_files = list(root.rglob("*.java"))
if not java_files:
    raise SystemExit("No Java source files were found.")

# Minecraft 1.21.11 Yarn moved Entity position access to getEntityPos().
# The following receiver names are known HitResult variables, whose getPos()
# method still returns the raycast hit location and must not be changed.
hit_result_receivers = {"h", "hit", "r", "ceiling"}
entity_position_call = re.compile(r"\b([A-Za-z_$][\w$]*)\.getPos\(\)")

changed = []
for path in java_files:
    text = path.read_text(encoding="utf-8")
    original = text

    def replace_entity_position(match):
        receiver = match.group(1)
        return match.group(0) if receiver in hit_result_receivers else f"{receiver}.getEntityPos()"

    text = entity_position_call.sub(replace_entity_position, text)

    # Entity subclasses call the position accessor directly.
    if path.name in {"ForgemasterEntity.java", "LastShogunEntity.java"}:
        text = re.sub(r"(?<![\w$.])getPos\(\)", "getEntityPos()", text)

    text = text.replace(".velocityModified", ".velocityDirty")

    if path.name == "Compat.java":
        text = text.replace(
            "return source.hasPermissionLevel(2);",
            "return source.getPermissions().hasPermission(new net.minecraft.command.permission.Permission.Level("
            + "net.minecraft.command.permission.PermissionLevel.GAMEMASTERS));"
        )

    if path.name == "ForgemasterEntity.java":
        text = re.sub(r"\bsetFlag\(", "setBossFlag(", text)

    # Avoid collision with a stale or conflicting Config type in an injected
    # classpath: rename this mod's config class and every Java reference to it.
    text = re.sub(r"\bConfig\b", "GodConfig", text)

    if text != original:
        path.write_text(text, encoding="utf-8")
        changed.append(str(path))

old_config = root / "main/java/dev/azoolotl/godforged/data/Config.java"
new_config = old_config.with_name("GodConfig.java")
if old_config.exists():
    old_config.rename(new_config)
elif not new_config.exists():
    raise SystemExit("Neither Config.java nor GodConfig.java exists after source patching.")

# Verify that the configuration fields used by boss classes remain defined.
config_text = new_config.read_text(encoding="utf-8")
required_fields = [
    "bossEnabled", "bossHealth", "bossArmor", "bossProtectionLevel",
    "bossDamage", "bossMoveSpeed", "bossKnockbackResistance",
    "bossPlayerScaling", "shogunHealth", "shogunDamage", "damageScale"
]
missing = [field for field in required_fields if not re.search(r"\b" + re.escape(field) + r"\b", config_text)]
if missing:
    raise SystemExit("Required config fields were not found: " + ", ".join(missing))

print(f"Compatibility patch applied to {len(changed)} Java files.")
print(f"Config class renamed to {new_config}.")
