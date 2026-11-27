# NamePlateConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** NamePlateConstants
- **Source file(s):** `NamePlateConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### NamePlateCastBarDisplay

Lua: `Enum.NamePlateCastBarDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `SpellName` | 1 |
| `SpellIcon` | 2 |
| `SpellTarget` | 3 |
| `HighlightImportantCasts` | 4 |
| `HighlightWhenCastTarget` | 5 |

### NamePlateEnemyNpcAuraDisplay

Lua: `Enum.NamePlateEnemyNpcAuraDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Buffs` | 1 |
| `Debuffs` | 2 |
| `CrowdControl` | 3 |

### NamePlateEnemyPlayerAuraDisplay

Lua: `Enum.NamePlateEnemyPlayerAuraDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Buffs` | 1 |
| `Debuffs` | 2 |
| `LossOfControl` | 3 |

### NamePlateFriendlyPlayerAuraDisplay

Lua: `Enum.NamePlateFriendlyPlayerAuraDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Buffs` | 1 |
| `Debuffs` | 2 |
| `LossOfControl` | 3 |

### NamePlateInfoDisplay

Lua: `Enum.NamePlateInfoDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `CurrentHealthPercent` | 1 |
| `CurrentHealthValue` | 2 |
| `RarityIcon` | 3 |

### NamePlateSimplifiedType

Lua: `Enum.NamePlateSimplifiedType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Minion` | 1 |
| `MinusMob` | 2 |
| `FriendlyPlayer` | 3 |
| `FriendlyNpc` | 4 |

### NamePlateSize

Lua: `Enum.NamePlateSize`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Small` | 1 |
| `Medium` | 2 |
| `Large` | 3 |
| `ExtraLarge` | 4 |
| `Huge` | 5 |

### NamePlateStackType

Lua: `Enum.NamePlateStackType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Enemy` | 1 |
| `Friendly` | 2 |

### NamePlateStyle

Lua: `Enum.NamePlateStyle`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Modern` | 0 |
| `Thin` | 1 |
| `Block` | 2 |
| `HealthFocus` | 3 |
| `CastFocus` | 4 |
| `Legacy` | 5 |
| `Classic` | 6 |

### NamePlateThreatDisplay

Lua: `Enum.NamePlateThreatDisplay`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Progressive` | 1 |
| `Flash` | 2 |
| `HealthBarColor` | 3 |

### NamePlateType

Lua: `Enum.NamePlateType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Friendly` | 0 |
| `Enemy` | 1 |
