# MountConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** MountConstants
- **Source file(s):** `MountConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### MountDynamicFlightConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `TRAIT_SYSTEM_ID` | `number` | `1` |
| `TREE_ID` | `number` | `672` |

### MountType

Lua: `Enum.MountType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Ground` | 0 |
| `Flying` | 1 |
| `Aquatic` | 2 |
| `Dragonriding` | 3 |
| `RideAlong` | 4 |

### MountTypeFlag

Lua: `Enum.MountTypeFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IsFlyingMount` | 1 |
| `IsAquaticMount` | 2 |
| `IsDragonRidingMount` | 4 |
| `IsRideAlongMount` | 8 |
