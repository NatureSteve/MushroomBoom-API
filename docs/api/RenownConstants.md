# RenownConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RenownConstants
- **Source file(s):** `RenownConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### RenownRewardDisplayType

Lua: `Enum.RenownRewardDisplayType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Item` | 1 |
| `Spell` | 2 |
| `Mount` | 3 |
| `Transmog` | 4 |
| `TransmogSet` | 5 |
| `TransmogIllusion` | 6 |
| `Title` | 7 |
| `GarrFollower` | 8 |
| `Currency` | 9 |

### RenownRewardsFlags

Lua: `Enum.RenownRewardsFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Milestone` | 1 |
| `Capstone` | 2 |
| `Hidden` | 4 |
| `AccountUnlock` | 8 |
