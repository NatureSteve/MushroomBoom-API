# TimedSignalMapAPI

- **Present in:** Forever, Retail
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** TimedSignalMapAPI
- **Source file(s):** `TimedSignalMapAPIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelAllSignals](#objcancelallsignals) | ✓ | ✓ | · | · | · |
| [CancelSignal](#objcancelsignal) | ✓ | ✓ | · | · | · |
| [GetNextSignal](#objgetnextsignal) | ✓ | ✓ | · | · | · |
| [GetSignalCount](#objgetsignalcount) | ✓ | ✓ | · | · | · |
| [GetSignalTime](#objgetsignaltime) | ✓ | ✓ | · | · | · |
| [HasSignal](#objhassignal) | ✓ | ✓ | · | · | · |
| [SignalAfter](#objsignalafter) | ✓ | ✓ | · | · | · |
| [SignalAt](#objsignalat) | ✓ | ✓ | · | · | · |

### CancelAllSignals

**Versions:** Forever, Retail `[FR---]`

```lua
obj:CancelAllSignals()
```

> Cancels all scheduled signals.

Flags: `RequiresTimedSignalMapAccess`

### CancelSignal

**Versions:** Forever, Retail `[FR---]`

```lua
obj:CancelSignal(key)
```

> Cancels the scheduled signal for the specified key, if one exists.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to cancel. No effect if the key is not scheduled. |

Flags: `RequiresTimedSignalMapAccess`, `SecretArguments=AllowedWhenUntainted`

### GetNextSignal

**Versions:** Forever, Retail `[FR---]`

```lua
key, time = obj:GetNextSignal()
```

> Returns the next key due to signal along with its scheduled time.

| Return | Type | Notes |
|---|---|---|
| `key` | `number` | The key that has been scheduled. |
| `time` | `FrameTime` | Absolute time, on the same clock as GetTime(), at which the key is scheduled to signal. |

Flags: `RequiresTimedSignalMapAccess`

### GetSignalCount

**Versions:** Forever, Retail `[FR---]`

```lua
count = obj:GetSignalCount()
```

> Returns the number of keys currently scheduled to signal.

| Return | Type | Notes |
|---|---|---|
| `count` | `size` | Count of scheduled keys. |

Flags: `RequiresTimedSignalMapAccess`

### GetSignalTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = obj:GetSignalTime(key)
```

> Returns the absolute time at which the specified key is scheduled to signal.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to query. |

| Return | Type | Notes |
|---|---|---|
| `time` | `FrameTime?` | Absolute time the key will signal; nil if not scheduled. |

Flags: `RequiresTimedSignalMapAccess`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### HasSignal

**Versions:** Forever, Retail `[FR---]`

```lua
hasSignal = obj:HasSignal(key)
```

> Returns whether the specified key is currently scheduled to signal.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to test. |

| Return | Type | Notes |
|---|---|---|
| `hasSignal` | `bool` | True if the key is scheduled to signal. |

Flags: `RequiresTimedSignalMapAccess`, `ConstSecretAccessor`, `SecretArguments=AllowedWhenUntainted`

### SignalAfter

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SignalAfter(key, secondsFromNow)
```

> Schedules the specified key to signal after a delay from the current time, replacing any existing schedule for that key.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to signal. Re-scheduling an existing key replaces its time. |
| `secondsFromNow` | `Seconds` | Delay in seconds from now, converted to an absolute time when scheduled. |

Flags: `RequiresTimedSignalMapAccess`, `SecretArguments=AllowedWhenUntainted`

### SignalAt

**Versions:** Forever, Retail `[FR---]`

```lua
obj:SignalAt(key, time)
```

> Schedules the specified key to signal at an absolute time, replacing any existing schedule for that key.

| Argument | Type | Notes |
|---|---|---|
| `key` | `number` | Key to signal. Re-scheduling an existing key replaces its time. |
| `time` | `FrameTime` | Absolute time at which to signal, on the same clock as GetTime(). |

Flags: `RequiresTimedSignalMapAccess`, `SecretArguments=AllowedWhenUntainted`
