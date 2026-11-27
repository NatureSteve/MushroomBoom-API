# RecentAlliesConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** RecentAlliesConstants
- **Source file(s):** `RecentAlliesConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### RecentAlliesConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `PIN_EXPIRATION_WARNING_DAYS` | `number` | `5` |

### RecentAlliesFriendTag

Lua: `Enum.RecentAlliesFriendTag`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Professions` | 0 |
| `PvP` | 1 |
| `Raiding` | 2 |
| `Dungeons` | 3 |
| `Delves` | 4 |
| `Questing` | 5 |

### RecentAlliesInteractionCategoryFilter

Lua: `Enum.RecentAlliesInteractionCategoryFilter`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `Professions` | 0 |
| `PvP` | 1 |
| `Raiding` | 2 |
| `Dungeons` | 3 |
| `Delves` | 4 |
| `Questing` | 5 |

### RecentAllyPinResult

Lua: `Enum.RecentAllyPinResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `ServerError` | 1 |
