# C_EndOfMatchUI

- **Present in:** all flavors
- **Namespace:** `C_EndOfMatchUI` (functions are called as `C_EndOfMatchUI.Name(...)`)
- **Blizzard system name(s):** EndOfMatchUI
- **Source file(s):** `EndOfMatchUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetEndOfMatchDetails](#c_endofmatchuigetendofmatchdetails) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_EndOfMatchUI.GetEndOfMatchDetails

**Versions:** all flavors `[FRETM]`

```lua
matchDetails = C_EndOfMatchUI.GetEndOfMatchDetails()
```

| Return | Type | Notes |
|---|---|---|
| `matchDetails` | [`MatchDetails?`](#matchdetails) |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SHOW_END_OF_MATCH_UI](#show_end_of_match_ui) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SHOW_END_OF_MATCH_UI

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EndOfMatchType

Lua: `Enum.EndOfMatchType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Plunderstorm` | 1 |

### MatchDetail

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`MatchDetailType`](#matchdetailtype) |  |
| `value` | `number` |  |

### MatchDetailType

Lua: `Enum.MatchDetailType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Placement` | 0 |
| `Kills` | 1 |
| `PlunderAcquired` | 2 |

### MatchDetails

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `matchType` | [`EndOfMatchType`](#endofmatchtype) |  |
| `matchEnded` | `bool` |  |
| `detailsList` | [`MatchDetail[]`](#matchdetail) |  |
