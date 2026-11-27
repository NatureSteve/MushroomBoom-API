# Time

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** Time
- **Source file(s):** `TimeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CalendarTime

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `monthDay` | `luaIndex` |  |
| `month` | `luaIndex` |  |
| `weekday` | `luaIndex` |  |
| `year` | `number` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `day` | `number` |  |
| `monthDay` | `luaIndex` |  |
| `month` | `luaIndex` |  |
| `weekday` | `luaIndex` |  |
| `year` | `number` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |
