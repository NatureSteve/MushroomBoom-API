# PerformanceScript

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** PerformanceScript
- **Source file(s):** `PerformanceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAddOnCPUUsage](#getaddoncpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnMemoryUsage](#getaddonmemoryusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEventCPUUsage](#geteventcpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFrameCPUUsage](#getframecpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFunctionCPUUsage](#getfunctioncpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetScriptCPUUsage](#getscriptcpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetCPUUsage](#resetcpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateAddOnCPUUsage](#updateaddoncpuusage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateAddOnMemoryUsage](#updateaddonmemoryusage) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GetAddOnCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
result = GetAddOnCPUUsage(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetAddOnMemoryUsage

**Versions:** all flavors `[FRETM]`

```lua
result = GetAddOnMemoryUsage(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `uiAddon` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetEventCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
call_time, call_count = GetEventCPUUsage()
```

| Return | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

### GetFrameCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
call_time, call_count = GetFrameCPUUsage(frame, includeChildren)
```

| Argument | Type | Notes |
|---|---|---|
| `frame` | `SimpleFrame` |  |
| `includeChildren` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFunctionCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
call_time, call_count = GetFunctionCPUUsage()
```

| Return | Type | Notes |
|---|---|---|
| `call_time` | `number` |  |
| `call_count` | `number` |  |

### GetScriptCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
result = GetScriptCPUUsage()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

### ResetCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
ResetCPUUsage()
```

### UpdateAddOnCPUUsage

**Versions:** all flavors `[FRETM]`

```lua
UpdateAddOnCPUUsage()
```

### UpdateAddOnMemoryUsage

**Versions:** all flavors `[FRETM]`

```lua
UpdateAddOnMemoryUsage()
```
