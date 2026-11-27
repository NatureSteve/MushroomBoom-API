# C_HousingExpertMode

- **Present in:** all flavors
- **Namespace:** `C_HousingExpertMode` (functions are called as `C_HousingExpertMode.Name(...)`)
- **Blizzard system name(s):** HousingExpertModeUI
- **Source file(s):** `HousingExpertModeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelActiveEditing](#c_housingexpertmodecancelactiveediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitDecorMovement](#c_housingexpertmodecommitdecormovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitHouseExteriorPosition](#c_housingexpertmodecommithouseexteriorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredDecorInfo](#c_housingexpertmodegethovereddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPrecisionSubmode](#c_housingexpertmodegetprecisionsubmode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPrecisionSubmodeRestriction](#c_housingexpertmodegetprecisionsubmoderestriction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedDecorInfo](#c_housingexpertmodegetselecteddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDecorSelected](#c_housingexpertmodeisdecorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGridVisible](#c_housingexpertmodeisgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorHovered](#c_housingexpertmodeishouseexteriorhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorSelected](#c_housingexpertmodeishouseexteriorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housingexpertmodeishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveSelectedDecor](#c_housingexpertmoderemoveselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetPrecisionChanges](#c_housingexpertmoderesetprecisionchanges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectNextRotationAxis](#c_housingexpertmodeselectnextrotationaxis) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGridVisible](#c_housingexpertmodesetgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPrecisionIncrementingActive](#c_housingexpertmodesetprecisionincrementingactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPrecisionSubmode](#c_housingexpertmodesetprecisionsubmode) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingExpertMode.CancelActiveEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.CancelActiveEditing()
```

> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Will not reset any already-applied changes

### C_HousingExpertMode.CommitDecorMovement

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.CommitDecorMovement()
```

> Attempt to save the changes made to the currently selected decor instance

### C_HousingExpertMode.CommitHouseExteriorPosition

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.CommitHouseExteriorPosition()
```

> Attempt to save the changes made to the House Exterior's position within the plot

### C_HousingExpertMode.GetHoveredDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingExpertMode.GetHoveredDecorInfo()
```

> Returns info for the placed decor instance currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingExpertMode.GetPrecisionSubmode

**Versions:** all flavors `[FRETM]`

```lua
activeSubMode = C_HousingExpertMode.GetPrecisionSubmode()
```

> Returns the currently active Expert submode, if there is one

| Return | Type | Notes |
|---|---|---|
| `activeSubMode` | [`HousingPrecisionSubmode?`](#housingprecisionsubmode) |  |

### C_HousingExpertMode.GetPrecisionSubmodeRestriction

**Versions:** all flavors `[FRETM]`

```lua
restriction = C_HousingExpertMode.GetPrecisionSubmodeRestriction(subMode)
```

> Returns the type of restriction currently active on the submode; Will return HousingExpertSubmodeRestriction:None if submode is not currently restricted

| Argument | Type | Notes |
|---|---|---|
| `subMode` | [`HousingPrecisionSubmode`](#housingprecisionsubmode) |  |

| Return | Type | Notes |
|---|---|---|
| `restriction` | [`HousingExpertSubmodeRestriction`](#housingexpertsubmoderestriction) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.GetSelectedDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingExpertMode.GetSelectedDecorInfo()
```

> Returns info for the placed decor instance that's currently selected, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingExpertMode.IsDecorSelected

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedDecor = C_HousingExpertMode.IsDecorSelected()
```

> Returns true if a placed decor instance is currently selected

| Return | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingExpertMode.IsGridVisible

**Versions:** all flavors `[FRETM]`

```lua
gridVisible = C_HousingExpertMode.IsGridVisible()
```

| Return | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingExpertMode.IsHouseExteriorHovered

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorHovered = C_HousingExpertMode.IsHouseExteriorHovered()
```

> Returns true if the house's exterior is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingExpertMode.IsHouseExteriorSelected

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorSelected = C_HousingExpertMode.IsHouseExteriorSelected()
```

> Returns true if the house's exterior is currently selected

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorSelected` | `bool` |  |

### C_HousingExpertMode.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingExpertMode.IsHoveringDecor()
```

> Returns true if a placed decor instance is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingExpertMode.RemoveSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.RemoveSelectedDecor()
```

> Attempt to return the currently selected decor instance back to the house chest

### C_HousingExpertMode.ResetPrecisionChanges

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.ResetPrecisionChanges(activeSubmodeOnly)
```

> Reset the selected target's transform back to default values; This is NOT an undo, meaning it will completely reset the transform value to default, NOT just recently-made changes

| Argument | Type | Notes |
|---|---|---|
| `activeSubmodeOnly` | `bool` | If true, only transform values associated with the currently active submode with be reset (ex: in Scale submode, only target's scale will be reset); If false, all transform values will be reset |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SelectNextRotationAxis

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.SelectNextRotationAxis()
```

> In the rotation submode, swaps the selected axis to the next available one, in order of X -> Y -> Z (wrapping back around to X again, etc); If no axis is selected, selects the first available one, also in that order

### C_HousingExpertMode.SetGridVisible

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SetPrecisionIncrementingActive

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.SetPrecisionIncrementingActive(incrementType, active)
```

> Sets a specific type of incremental change active or inactive; Whilever that type is active and target stays selected, incremental changes of that type will continue to be made every frame

| Argument | Type | Notes |
|---|---|---|
| `incrementType` | [`HousingIncrementType`](#housingincrementtype) |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingExpertMode.SetPrecisionSubmode

**Versions:** all flavors `[FRETM]`

```lua
C_HousingExpertMode.SetPrecisionSubmode(subMode)
```

> Activate a specific Expert submode

| Argument | Type | Notes |
|---|---|---|
| `subMode` | [`HousingPrecisionSubmode`](#housingprecisionsubmode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_DECOR_PRECISION_MANIPULATION_EVENT](#housing_decor_precision_manipulation_event) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED](#housing_decor_precision_manipulation_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PRECISION_SUBMODE_CHANGED](#housing_decor_precision_submode_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED](#housing_expert_mode_hovered_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED](#housing_expert_mode_placement_flags_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED](#housing_expert_mode_selected_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_DECOR_PRECISION_MANIPULATION_EVENT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `event` | [`TransformManipulatorEvent`](TransformManipulatorConstants.md#transformmanipulatorevent) |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PRECISION_MANIPULATION_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isManipulatingSelection` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PRECISION_SUBMODE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `activeSubmode` | [`HousingPrecisionSubmode?`](#housingprecisionsubmode) |  |

Flags: `SynchronousEvent`

### HOUSING_EXPERT_MODE_HOVERED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingExpertModeTargetType`](#housingexpertmodetargettype) |  |

Flags: `SynchronousEvent`

### HOUSING_EXPERT_MODE_PLACEMENT_FLAGS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`HousingExpertModeTargetType`](#housingexpertmodetargettype) |  |
| `activeFlags` | [`HousingDecorPlacementRestriction`](HousingDecorShared.md#housingdecorplacementrestriction) |  |

Flags: `SynchronousEvent`

### HOUSING_EXPERT_MODE_SELECTED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingExpertModeTargetType`](#housingexpertmodetargettype) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HousingExpertModeTargetType

Lua: `Enum.HousingExpertModeTargetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Decor` | 1 |
| `House` | 2 |

### HousingExpertSubmodeRestriction

Lua: `Enum.HousingExpertSubmodeRestriction`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `NotInExpertMode` | 1 |
| `NoHouseExteriorScale` | 2 |
| `NoWMOScale` | 3 |

### HousingIncrementType

Lua: `Enum.HousingIncrementType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Left` | 1 |
| `Right` | 2 |
| `Forward` | 4 |
| `Back` | 8 |
| `Up` | 16 |
| `Down` | 32 |
| `RotateLeft` | 64 |
| `RotateRight` | 128 |
| `ScaleUp` | 256 |
| `ScaleDown` | 512 |

### HousingPrecisionSubmode

Lua: `Enum.HousingPrecisionSubmode`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Translate` | 0 |
| `Rotate` | 1 |
| `Scale` | 2 |
