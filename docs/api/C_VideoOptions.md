# C_VideoOptions

- **Present in:** all flavors
- **Namespace:** `C_VideoOptions` (functions are called as `C_VideoOptions.Name(...)`)
- **Blizzard system name(s):** Video
- **Source file(s):** `VideoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AreHighResTexturesAvailable](#c_videooptionsarehighrestexturesavailable) | ✓ | ✓ | · | · | · |
| [GetCurrentGameWindowSize](#c_videooptionsgetcurrentgamewindowsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDefaultGameWindowSize](#c_videooptionsgetdefaultgamewindowsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGameWindowSizes](#c_videooptionsgetgamewindowsizes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGxAdapterInfo](#c_videooptionsgetgxadapterinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsLinearEnabledOnStart](#c_videooptionsislinearenabledonstart) | ✓ | ✓ | · | · | · |
| [IsOutlineModeSupported](#c_videooptionsisoutlinemodesupported) | ✓ | ✓ | · | · | · |
| [IsPBRWaterSupported](#c_videooptionsispbrwatersupported) | ✓ | ✓ | · | · | · |
| [IsSecondaryLightingSupported](#c_videooptionsissecondarylightingsupported) | ✓ | ✓ | · | · | · |
| [IsSpellVisualDensitySystemSupported](#c_videooptionsisspellvisualdensitysystemsupported) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGameWindowSize](#c_videooptionssetgamewindowsize) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_VideoOptions.AreHighResTexturesAvailable

**Versions:** Forever, Retail `[FR---]`

```lua
areAvailable = C_VideoOptions.AreHighResTexturesAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `areAvailable` | `bool` |  |

### C_VideoOptions.GetCurrentGameWindowSize

**Versions:** all flavors `[FRETM]`

```lua
size = C_VideoOptions.GetCurrentGameWindowSize()
```

| Return | Type | Notes |
|---|---|---|
| `size` | `vector2 (Vector2DMixin)` |  |

### C_VideoOptions.GetDefaultGameWindowSize

**Versions:** all flavors `[FRETM]`

```lua
size = C_VideoOptions.GetDefaultGameWindowSize(monitor)
```

| Argument | Type | Notes |
|---|---|---|
| `monitor` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `size` | `vector2 (Vector2DMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VideoOptions.GetGameWindowSizes

**Versions:** all flavors `[FRETM]`

```lua
sizes = C_VideoOptions.GetGameWindowSizes(monitor, fullscreen)
```

| Argument | Type | Notes |
|---|---|---|
| `monitor` | `number` |  |
| `fullscreen` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `sizes` | `vector2[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_VideoOptions.GetGxAdapterInfo

**Versions:** all flavors `[FRETM]`

```lua
adapters = C_VideoOptions.GetGxAdapterInfo()
```

| Return | Type | Notes |
|---|---|---|
| `adapters` | [`GxAdapterInfoDetails[]`](#gxadapterinfodetails) |  |

### C_VideoOptions.IsLinearEnabledOnStart

**Versions:** Forever, Retail `[FR---]`

```lua
isEnabled = C_VideoOptions.IsLinearEnabledOnStart()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_VideoOptions.IsOutlineModeSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isSupported = C_VideoOptions.IsOutlineModeSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsPBRWaterSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isSupported = C_VideoOptions.IsPBRWaterSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsSecondaryLightingSupported

**Versions:** Forever, Retail `[FR---]`

```lua
isSupported = C_VideoOptions.IsSecondaryLightingSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.IsSpellVisualDensitySystemSupported

**Versions:** all flavors `[FRETM]`

```lua
isSupported = C_VideoOptions.IsSpellVisualDensitySystemSupported()
```

| Return | Type | Notes |
|---|---|---|
| `isSupported` | `bool` |  |

### C_VideoOptions.SetGameWindowSize

**Versions:** all flavors `[FRETM]`

```lua
C_VideoOptions.SetGameWindowSize(x, y)
```

| Argument | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ADAPTER_LIST_CHANGED](#adapter_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISPLAY_SIZE_CHANGED](#display_size_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLUE_SCREENSHOT_FAILED](#glue_screenshot_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLUE_SCREENSHOT_STARTED](#glue_screenshot_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GLUE_SCREENSHOT_SUCCEEDED](#glue_screenshot_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GX_RESTARTED](#gx_restarted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCREENSHOT_FAILED](#screenshot_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCREENSHOT_STARTED](#screenshot_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SCREENSHOT_SUCCEEDED](#screenshot_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ADAPTER_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### DISPLAY_SIZE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GLUE_SCREENSHOT_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GLUE_SCREENSHOT_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GLUE_SCREENSHOT_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GX_RESTARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCREENSHOT_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCREENSHOT_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SCREENSHOT_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GraphicsValidationResult

Lua: `Enum.GraphicsValidationResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Supported` | 0 |
| `Illegal` | 1 |
| `Unsupported` | 2 |
| `Graphics` | 3 |
| `DualCore` | 4 |
| `QuadCore` | 5 |
| `CpuMem_2` | 6 |
| `CpuMem_4` | 7 |
| `CpuMem_8` | 8 |
| `Needs_5_0` | 9 |
| `Needs_6_0` | 10 |
| `NeedsRt` | 11 |
| `NeedsDx12` | 12 |
| `NeedsDx12Vrs2` | 13 |
| `NeedsAppleGpu` | 14 |
| `NeedsAmdGpu` | 15 |
| `NeedsIntelGpu` | 16 |
| `NeedsNvidiaGpu` | 17 |
| `NeedsQualcommGpu` | 18 |
| `NeedsMacOs_10_13` | 19 |
| `NeedsMacOs_10_14` | 20 |
| `NeedsMacOs_10_15` | 21 |
| `NeedsMacOs_11_0` | 22 |
| `NeedsMacOs_12_0` | 23 |
| `NeedsMacOs_13_0` | 24 |
| `NeedsWindows_10` | 25 |
| `NeedsWindows_11` | 26 |
| `MacOsUnsupported` | 27 |
| `WindowsUnsupported` | 28 |
| `LegacyUnsupported` | 29 |
| `Dx11Unsupported` | 30 |
| `Dx12Win7Unsupported` | 31 |
| `RemoteDesktopUnsupported` | 32 |
| `WineUnsupported` | 33 |
| `NvapiWineUnsupported` | 34 |
| `AppleGpuUnsupported` | 35 |
| `AmdGpuUnsupported` | 36 |
| `IntelGpuUnsupported` | 37 |
| `NvidiaGpuUnsupported` | 38 |
| `QualcommGpuUnsupported` | 39 |
| `GpuDriver` | 40 |
| `CompatMode` | 41 |
| `Unknown` | 42 |

### GxAdapterInfoDetails

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `isLowPower` | `bool` |  |
| `isExternal` | `bool` |  |
