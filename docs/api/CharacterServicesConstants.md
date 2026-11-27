# CharacterServicesConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CharacterServicesConstants
- **Source file(s):** `CharacterServicesConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CharacterServiceInfoFlag

Lua: `Enum.CharacterServiceInfoFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `RestrictToRecommendedSpecs` | 1 |
| `AllowMaxLevelBoost` | 2 |

### NoRPEReason

Lua: `Enum.NoRPEReason`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Value |
|---|---|
| `HasRPE` | 0 |
| `LowLevel` | 1 |
| `Timerunner` | 2 |
| `IneligibleMap` | 3 |
| `RecentlyActive` | 4 |
| `RecentlyBoosted` | 5 |
| `UpgradeInProgress` | 6 |
| `FactionOrRaceChange` | 7 |
| `BNetToken` | 8 |
| `PlayerLocked` | 9 |
| `RPEDisabled` | 10 |

**In Retail, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `HasRPE` | 0 |
| `LowLevel` | 1 |
| `Timerunner` | 2 |
| `IneligibleMap` | 3 |
| `RecentlyActive` | 4 |
| `RecentlyBoosted` | 5 |
| `UpgradeInProgress` | 6 |
| `FactionOrRaceChange` | 7 |
| `BNetToken` | 8 |
| `PlayerLocked` | 9 |
