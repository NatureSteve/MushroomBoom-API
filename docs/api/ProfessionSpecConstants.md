# ProfessionSpecConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ProfessionSpecConstants
- **Source file(s):** `ProfessionSpecConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ProfTabHighlight

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `description` | `cstring` |  |

### ProfTabInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `rootNodeID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `rootIconID` | `number` |  |
| `highlights` | [`ProfTabHighlight[]`](#proftabhighlight) |  |

### ProfTraitPerkNodeFlags

Lua: `Enum.ProfTraitPerkNodeFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `UnlocksSubpath` | 1 |
| `IsMajorBonus` | 2 |

### ProfessionsSpecPathState

Lua: `Enum.ProfessionsSpecPathState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Locked` | 0 |
| `Progressing` | 1 |
| `Completed` | 2 |

### ProfessionsSpecPerkState

Lua: `Enum.ProfessionsSpecPerkState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unearned` | 0 |
| `Pending` | 1 |
| `Earned` | 2 |

### ProfessionsSpecTabState

Lua: `Enum.ProfessionsSpecTabState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Locked` | 0 |
| `Unlocked` | 1 |
| `Unlockable` | 2 |

### SpecPerkInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `perkID` | `number` |  |
| `isMajorPerk` | `bool` |  |

### SpecializationCurrencyInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `numAvailable` | `number` |  |
| `currencyName` | `cstring` |  |

### SpecializationTabInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `enabled` | `bool` | default `True` |
| `errorReason` | `cstring` |  |
