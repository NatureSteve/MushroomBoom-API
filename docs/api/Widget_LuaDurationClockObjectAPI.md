# LuaDurationClockObjectAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** LuaDurationClockObjectAPI
- **Source file(s):** `LuaDurationClockAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetTime](#objgettime) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetTime

**Versions:** all flavors `[FRETM]`

```lua
time = obj:GetTime()
```

> Returns the current time value represented by this clock.

| Return | Type | Notes |
|---|---|---|
| `time` | `FrameTime` |  |
