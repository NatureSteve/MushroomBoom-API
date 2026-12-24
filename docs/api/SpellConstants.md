# SpellConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SpellConstants
- **Source file(s):** `SpellConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ConfirmationPromptUIType

Lua: `Enum.ConfirmationPromptUIType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `StaticText` | 0 |
| `BonusRoll` | 1 |
| `SimpleWarning` | 2 |
| `StaticTextAlert` | 3 |
| `SimpleWarningAlert` | 4 |

### SpellAuraVisibilityType

Lua: `Enum.SpellAuraVisibilityType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `RaidInCombat` | 0 |
| `RaidOutOfCombat` | 1 |
| `EnemyTarget` | 2 |

### SpellCooldownConsts

*Constants* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Type | Value |
|---|---|---|
| `GLOBAL_RECOVERY_CATEGORY` | `number` | `133` |
| `COMBAT_POTION_CATEGORY` | `number` | `4` |
| `HEALTH_POTION_CATEGORY` | `number` | `30` |
| `HEALTHSTONE_CATEGORY` | `number` | `1711` |

**In Era, TBC, MoP:**

| Name | Type | Value |
|---|---|---|
| `GLOBAL_RECOVERY_CATEGORY` | `number` | `133` |

### SpellUIConsts

*Constants* · **Versions:** Retail `[-R---]`

| Name | Type | Value |
|---|---|---|
| `CONFIRMATION_PROMPT_HIDE_ON_ESCAPE` | `bool` | `True` |
