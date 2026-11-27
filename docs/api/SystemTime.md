# SystemTime

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SystemTime
- **Source file(s):** `SystemTimeDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetGameTime](#getgametime) | ✓ | · | · | · |
| [GetLocalGameTime](#getlocalgametime) | ✓ | · | · | · |
| [GetServerTime](#getservertime) | ✓ | · | · | · |
| [GetSessionTime](#getsessiontime) | ✓ | · | · | · |
| [GetTickTime](#getticktime) | ✓ | · | · | · |
| [GetTime](#gettime) | ✓ | · | · | · |
| [IsUsingFixedTimeStep](#isusingfixedtimestep) | ✓ | · | · | · |

### GetGameTime

**Versions:** Retail `[R---]`

```lua
hour, minute = GetGameTime()
```

| Return | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

### GetLocalGameTime

**Versions:** Retail `[R---]`

```lua
hour, minute = GetLocalGameTime()
```

| Return | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

### GetServerTime

**Versions:** Retail `[R---]`

```lua
time = GetServerTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetSessionTime

**Versions:** Retail `[R---]`

```lua
time = GetSessionTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetTickTime

**Versions:** Retail `[R---]`

```lua
time = GetTickTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetTime

**Versions:** Retail `[R---]`

```lua
time = GetTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### IsUsingFixedTimeStep

**Versions:** Retail `[R---]`

```lua
isUsingFixedTimeStep = IsUsingFixedTimeStep()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingFixedTimeStep` | `bool` |  |
