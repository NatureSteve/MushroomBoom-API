# C_HousingCleanupMode

- **Present in:** all flavors
- **Namespace:** `C_HousingCleanupMode` (functions are called as `C_HousingCleanupMode.Name(...)`)
- **Blizzard system name(s):** HousingCleanupModeUI
- **Source file(s):** `HousingCleanupModeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetHoveredDecorInfo](#c_housingcleanupmodegethovereddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housingcleanupmodeishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveSelectedDecor](#c_housingcleanupmoderemoveselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingCleanupMode.GetHoveredDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCleanupMode.GetHoveredDecorInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingCleanupMode.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingCleanupMode.IsHoveringDecor()
```

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingCleanupMode.RemoveSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCleanupMode.RemoveSelectedDecor()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED](#housing_cleanup_mode_hovered_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_CLEANUP_MODE_TARGET_SELECTED](#housing_cleanup_mode_target_selected) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_CLEANUP_MODE_HOVERED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingCleanupModeTargetType`](#housingcleanupmodetargettype) |  |

Flags: `SynchronousEvent`

### HOUSING_CLEANUP_MODE_TARGET_SELECTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HousingCleanupModeTargetType

Lua: `Enum.HousingCleanupModeTargetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Decor` | 1 |
| `HouseExterior` | 2 |
