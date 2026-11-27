# SystemTime

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** SystemTime
- **Source file(s):** `SystemTimeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetGameTime](#getgametime) | ✓ | ✓ | · | · | · |
| [GetLocalGameTime](#getlocalgametime) | ✓ | ✓ | · | · | · |
| [GetServerTime](#getservertime) | ✓ | ✓ | · | · | · |
| [GetSessionTime](#getsessiontime) | ✓ | ✓ | · | · | · |
| [GetTickTime](#getticktime) | ✓ | ✓ | · | · | · |
| [GetTime](#gettime) | ✓ | ✓ | · | · | · |
| [IsUsingFixedTimeStep](#isusingfixedtimestep) | ✓ | ✓ | · | · | · |

### GetGameTime

**Versions:** Forever, Retail `[FR---]`

```lua
hour, minute = GetGameTime()
```

| Return | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

### GetLocalGameTime

**Versions:** Forever, Retail `[FR---]`

```lua
hour, minute = GetLocalGameTime()
```

| Return | Type | Notes |
|---|---|---|
| `hour` | `number` |  |
| `minute` | `number` |  |

### GetServerTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = GetServerTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetSessionTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = GetSessionTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetTickTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = GetTickTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### GetTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = GetTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### IsUsingFixedTimeStep

**Versions:** Forever, Retail `[FR---]`

```lua
isUsingFixedTimeStep = IsUsingFixedTimeStep()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingFixedTimeStep` | `bool` |  |
