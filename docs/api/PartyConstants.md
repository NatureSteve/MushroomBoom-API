# PartyConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PartyConstants
- **Source file(s):** `PartyConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AvgItemLevelCategories

Lua: `Enum.AvgItemLevelCategories`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Base` | 0 |
| `EquippedBase` | 1 |
| `EquippedEffective` | 2 |
| `PvP` | 3 |
| `PvPWeighted` | 4 |
| `EquippedEffectiveWeighted` | 5 |

### PartyCountdownConstants

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `MaxCountdownSeconds` | `number` | `3600` |

### PartyRequestJoinRelation

Lua: `Enum.PartyRequestJoinRelation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Friend` | 1 |
| `Guild` | 2 |
| `Club` | 3 |
| `RecentAllies` | 4 |

### RestrictPingsTo

Lua: `Enum.RestrictPingsTo`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Lead` | 1 |
| `Assist` | 2 |
| `TankHealer` | 3 |
