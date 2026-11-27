# C_TimerunningUI

- **Present in:** Forever, Retail
- **Namespace:** `C_TimerunningUI` (functions are called as `C_TimerunningUI.Name(...)`)
- **Blizzard system name(s):** TimerunningUI
- **Source file(s):** `TimerunningUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActiveTimerunningSeasonID](#c_timerunninguigetactivetimerunningseasonid) | ✓ | ✓ | · | · | · |

### C_TimerunningUI.GetActiveTimerunningSeasonID

**Versions:** Forever, Retail `[FR---]`

```lua
activeTimerunningSeasonID = C_TimerunningUI.GetActiveTimerunningSeasonID()
```

| Return | Type | Notes |
|---|---|---|
| `activeTimerunningSeasonID` | `number` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [REMIX_END_OF_EVENT](#remix_end_of_event) | ✓ | ✓ | · | · | · |

### REMIX_END_OF_EVENT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`
