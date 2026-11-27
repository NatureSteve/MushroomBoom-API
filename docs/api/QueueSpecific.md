# QueueSpecific

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** QueueSpecific
- **Source file(s):** `QueueSpecificDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### QueueSpecificInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `queueType` | `cstring` |  |
| `lfgIDs` | `number[]?` |  |
| `lfgListID` | `number?` |  |
| `activityID` | `number?` |  |
| `battlefieldType` | `cstring?` |  |
| `listID` | `number?` |  |
| `mapName` | `cstring?` |  |
| `rated` | `bool?` |  |
| `isBrawl` | `bool?` |  |
| `teamSize` | `number?` |  |
