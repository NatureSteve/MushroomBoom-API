# C_DurationUtil

- **Present in:** all flavors
- **Namespace:** `C_DurationUtil` (functions are called as `C_DurationUtil.Name(...)`)
- **Blizzard system name(s):** DurationUtil
- **Source file(s):** `DurationUtilDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateDuration](#c_durationutilcreateduration) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateDurationTextBinding](#c_durationutilcreatedurationtextbinding) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CreateManualClock](#c_durationutilcreatemanualclock) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_DurationUtil.CreateDuration

**Versions:** all flavors `[FRETM]`

```lua
duration = C_DurationUtil.CreateDuration()
```

> Creates a zero duration container that can represent a time span.

| Return | Type | Notes |
|---|---|---|
| `duration` | `LuaDurationObject` |  |

### C_DurationUtil.CreateDurationTextBinding

**Versions:** all flavors `[FRETM]`

```lua
binding = C_DurationUtil.CreateDurationTextBinding()
```

> Creates a duration text binding, which automatically updates a font string with formatted text derived from a duration object.

| Return | Type | Notes |
|---|---|---|
| `binding` | `DurationTextBinding` |  |

### C_DurationUtil.CreateManualClock

**Versions:** all flavors `[FRETM]`

```lua
clock = C_DurationUtil.CreateManualClock()
```

> Creates a manually driven time source for use with duration objects.

| Return | Type | Notes |
|---|---|---|
| `clock` | `LuaDurationManualClock` |  |
