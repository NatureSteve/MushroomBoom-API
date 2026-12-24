# C_AddOnProfiler

- **Present in:** all flavors
- **Namespace:** `C_AddOnProfiler` (functions are called as `C_AddOnProfiler.Name(...)`)
- **Blizzard system name(s):** AddOnProfiler
- **Source file(s):** `AddOnProfilerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddMeasuredCallEvent](#c_addonprofileraddmeasuredcallevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AddPerformanceMessageShown](#c_addonprofileraddperformancemessageshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CheckForPerformanceMessage](#c_addonprofilercheckforperformancemessage) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAddOnMetric](#c_addonprofilergetaddonmetric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetApplicationMetric](#c_addonprofilergetapplicationmetric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOverallMetric](#c_addonprofilergetoverallmetric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTicksPerSecond](#c_addonprofilergettickspersecond) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTopKAddOnsForMetric](#c_addonprofilergettopkaddonsformetric) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEnabled](#c_addonprofilerisenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MeasureCall](#c_addonprofilermeasurecall) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_AddOnProfiler.AddMeasuredCallEvent

**Versions:** all flavors `[FRETM]`

```lua
C_AddOnProfiler.AddMeasuredCallEvent(name)
```

> Adds a measured event to any ongoing measured calls. If no such calls are currently taking place, this function does nothing.

| Argument | Type | Notes |
|---|---|---|
| `name` | `stringView` | User-defined string describing the measured event. This should be kept under 48 bytes to avoid memory allocations. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.AddPerformanceMessageShown

**Versions:** all flavors `[FRETM]`

```lua
C_AddOnProfiler.AddPerformanceMessageShown(msg)
```

> Internal API for telemetry.

| Argument | Type | Notes |
|---|---|---|
| `msg` | [`AddOnPerformanceMessage`](#addonperformancemessage) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_AddOnProfiler.CheckForPerformanceMessage

**Versions:** all flavors `[FRETM]`

```lua
msg = C_AddOnProfiler.CheckForPerformanceMessage()
```

> Optimized check for determining if AddOns are severely impacting UI performance.

| Return | Type | Notes |
|---|---|---|
| `msg` | [`AddOnPerformanceMessage`](#addonperformancemessage) |  |

Flags: `MayReturnNothing`

### C_AddOnProfiler.GetAddOnMetric

**Versions:** all flavors `[FRETM]`

```lua
result = C_AddOnProfiler.GetAddOnMetric(name, metric)
```

> Gets an AddOn profiler value - all times returned are in milliseconds.

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `metric` | [`AddOnProfilerMetric`](AddOnProfilerConstants.md#addonprofilermetric) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetApplicationMetric

**Versions:** all flavors `[FRETM]`

```lua
result = C_AddOnProfiler.GetApplicationMetric(metric)
```

> Overall profiling data for the entire application (not just the UI)

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](AddOnProfilerConstants.md#addonprofilermetric) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetOverallMetric

**Versions:** all flavors `[FRETM]`

```lua
result = C_AddOnProfiler.GetOverallMetric(metric)
```

> Overall profiling data for all addons

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](AddOnProfilerConstants.md#addonprofilermetric) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.GetTicksPerSecond

**Versions:** all flavors `[FRETM]`

```lua
frequency = C_AddOnProfiler.GetTicksPerSecond()
```

> Returns the number of profiling clock ticks that occur within a single real-time second.

| Return | Type | Notes |
|---|---|---|
| `frequency` | `BigInteger` |  |

### C_AddOnProfiler.GetTopKAddOnsForMetric

**Versions:** all flavors `[FRETM]`

```lua
results = C_AddOnProfiler.GetTopKAddOnsForMetric(metric, k)
```

> Gets top K AddOns for a given metric.

| Argument | Type | Notes |
|---|---|---|
| `metric` | [`AddOnProfilerMetric`](AddOnProfilerConstants.md#addonprofilermetric) |  |
| `k` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `results` | [`AddOnProfilerResult[]`](#addonprofilerresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AddOnProfiler.IsEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_AddOnProfiler.IsEnabled()
```

> AddOn profiler will be enabled for all users, but this will return false if it ever isn't

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_AddOnProfiler.MeasureCall

**Versions:** all flavors `[FRETM]`

```lua
results, returns, ... = C_AddOnProfiler.MeasureCall(func, arguments)
```

> Performs a profiled measurement of a single function call with any supplied arguments.

| Argument | Type | Notes |
|---|---|---|
| `func` | `LuaValueVariant` |  |
| `arguments` | `LuaValueVariant` | stride 1 |

| Return | Type | Notes |
|---|---|---|
| `results` | [`AddOnProfilerCallResults`](#addonprofilercallresults) |  |
| `returns` | `LuaValueVariant` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### AddOnPerformanceMessage

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`AddOnPerformanceMessageType`](AddOnProfilerConstants.md#addonperformancemessagetype) |  |
| `metric` | [`AddOnProfilerMetric`](AddOnProfilerConstants.md#addonprofilermetric) |  |
| `addOnName` | `string?` |  |
| `metricValue` | `number` |  |
| `thresholdValue` | `number` |  |

### AddOnProfilerCallEvent

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` | User-defined string describing the measured event. |
| `allocatedBytes` | `BigUInteger` | Snapshot of the allocated byte count when this event was recorded. |
| `deallocatedBytes` | `BigUInteger` | Snapshot of the deallocated byte count when this event was recorded. |
| `elapsedMilliseconds` | `number` | Snapshot of the elapsed milliseconds when this event was recorded. |
| `elapsedTicks` | `BigInteger` | Snapshot of the elapsed tick count when this event was recorded. |

### AddOnProfilerCallResults

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `elapsedMilliseconds` | `number` | Total number of milliseconds spent executing the function. |
| `elapsedTicks` | `BigInteger` | Total number of profiling clock ticks spent executing the function. |
| `allocatedBytes` | `BigUInteger` | Total number of bytes allocated during call execution. |
| `deallocatedBytes` | `BigUInteger` | Total number of bytes deallocated during call execution. |
| `events` | [`AddOnProfilerCallEvent[]`](#addonprofilercallevent) | Events recorded by any AddMeasuredCallEvent calls that took place during function execution. |

### AddOnProfilerResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `addOnName` | `cstring` |  |
| `metricValue` | `number` |  |
