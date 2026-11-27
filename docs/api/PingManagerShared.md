# PingManagerShared

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PingManagerShared
- **Source file(s):** `PingManagerSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### PingCooldownInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `startTimeMs` | `number` |  |
| `endTimeMs` | `number` |  |

### PingMacroInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`PingSubjectType?`](PingConstants.md#pingsubjecttype) |  |
| `targetToken` | `cstring?` |  |
| `spellID` | `number?` |  |
| `itemID` | `number?` |  |
