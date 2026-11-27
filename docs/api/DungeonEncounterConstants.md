# DungeonEncounterConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** DungeonEncounterConstants
- **Source file(s):** `DungeonEncounterConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### EncounterEventCastState

Lua: `Enum.EncounterEventCastState`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Casting` | 1 |
| `NotCasting` | 2 |
| `Expired` | 3 |

### EncounterEventIconmask

Lua: `Enum.EncounterEventIconmask`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DeadlyEffect` | 1 |
| `EnrageEffect` | 2 |
| `BleedEffect` | 4 |
| `MagicEffect` | 8 |
| `DiseaseEffect` | 16 |
| `CurseEffect` | 32 |
| `PoisonEffect` | 64 |
| `TankRole` | 128 |
| `HealerRole` | 256 |
| `DpsRole` | 512 |

### EncounterEventSeverity

Lua: `Enum.EncounterEventSeverity`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Low` | 0 |
| `Medium` | 1 |
| `High` | 2 |
