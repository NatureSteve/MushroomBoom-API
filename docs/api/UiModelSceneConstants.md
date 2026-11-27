# UiModelSceneConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** UiModelSceneConstants
- **Source file(s):** `UiModelSceneConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### UIModelSceneContext

Lua: `Enum.UIModelSceneContext`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | -1 |
| `PerksProgram` | 0 |

### UIModelSceneFlags

Lua: `Enum.UIModelSceneFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `SheatheWeapon` | 1 |
| `HideWeapon` | 2 |
| `Autodress` | 4 |
| `NoCameraSpin` | 8 |
