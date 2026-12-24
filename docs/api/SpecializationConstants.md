# SpecializationConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SpecializationConstants
- **Source file(s):** `SpecializationConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### ChrSpecializationFlags

Lua: `Enum.ChrSpecializationFlags`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `IsCaster` | 1 |
| `IsRanged` | 2 |
| `IsMelee` | 4 |
| `ChallengeModeSpiritAsHit` | 8 |
| `SheatheInvertedForDualWield` | 16 |
| `OverrideSpec` | 32 |
| `RecommendedSpec` | 64 |
| `DisabledForTesting` | 128 |
| `AllowedSpecForBoost` | 256 |

### SpecGroup

Lua: `Enum.SpecGroup`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Primary` | 0 |
| `Secondary` | 1 |

### SpecializationSpellsFlag

Lua: `Enum.SpecializationSpellsFlag`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `DevOnly` | 1 |
