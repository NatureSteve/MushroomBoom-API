# C_Timer

- **Present in:** all flavors
- **Namespace:** `C_Timer` (functions are called as `C_Timer.Name(...)`)
- **Blizzard system name(s):** UITimer
- **Source file(s):** `UITimerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [After](#c_timerafter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NewTicker](#c_timernewticker) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NewTimedSignalMap](#c_timernewtimedsignalmap) | ✓ | ✓ | · | · | · |
| [NewTimer](#c_timernewtimer) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Timer.After

**Versions:** all flavors `[FRETM]`

```lua
C_Timer.After(seconds, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TimerCallback`](#timercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTicker

**Versions:** all flavors `[FRETM]`

```lua
cbObject = C_Timer.NewTicker(seconds, callback, iterations?)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TickerCallback`](#tickercallback) |  |
| `iterations` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `cbObject` | [`TickerCallback`](#tickercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTimedSignalMap

**Versions:** Forever, Retail `[FR---]`

```lua
signalMap = C_Timer.NewTimedSignalMap(callback)
```

> Creates a new timed signal map that invokes the supplied callback with each key as it becomes due.

| Argument | Type | Notes |
|---|---|---|
| `callback` | [`TimedSignalMapCallback`](TimedSignalMapShared.md#timedsignalmapcallback) | Callback to execute when each entry becomes due. |

| Return | Type | Notes |
|---|---|---|
| `signalMap` | `TimedSignalMap` | The newly created timed signal map. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Timer.NewTimer

**Versions:** all flavors `[FRETM]`

```lua
cbObject = C_Timer.NewTimer(seconds, callback)
```

| Argument | Type | Notes |
|---|---|---|
| `seconds` | `number` |  |
| `callback` | [`TickerCallback`](#tickercallback) |  |

| Return | Type | Notes |
|---|---|---|
| `cbObject` | [`TickerCallback`](#tickercallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### TickerCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function(cb: TimerCallback)
```

### TimerCallback

*CallbackType* · **Versions:** all flavors `[FRETM]`

```lua
function()
```
