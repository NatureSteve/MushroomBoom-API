# MythicPlusInfoShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** MythicPlusInfoShared
- **Source file(s):** `MythicPlusInfoSharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### MythicPlusAffixScoreInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `score` | `number` |  |
| `level` | `number` |  |
| `durationSec` | `number` |  |
| `overTime` | `bool` |  |

> Information about a specific M+ run
### MythicPlusLeaderboardPlayerResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |
| `specID` | `number` |  |

### MythicPlusLeaderboardResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `completionTime` | `number` |  |
| `players` | [`MythicPlusLeaderboardPlayerResult[]`](#mythicplusleaderboardplayerresult) |  |

### MythicPlusRatingLinkInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `level` | `number` |  |
| `completedInTime` | `number` |  |
| `dungeonScore` | `number` |  |
| `name` | `string` |  |
