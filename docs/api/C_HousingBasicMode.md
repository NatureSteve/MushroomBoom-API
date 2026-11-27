# C_HousingBasicMode

- **Present in:** all flavors
- **Namespace:** `C_HousingBasicMode` (functions are called as `C_HousingBasicMode.Name(...)`)
- **Blizzard system name(s):** HousingBasicModeUI
- **Source file(s):** `HousingBasicModeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CancelActiveEditing](#c_housingbasicmodecancelactiveediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitDecorMovement](#c_housingbasicmodecommitdecormovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitHouseExteriorPosition](#c_housingbasicmodecommithouseexteriorposition) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [FinishPlacingNewDecor](#c_housingbasicmodefinishplacingnewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredDecorInfo](#c_housingbasicmodegethovereddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedDecorInfo](#c_housingbasicmodegetselecteddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDecorSelected](#c_housingbasicmodeisdecorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFreePlaceEnabled](#c_housingbasicmodeisfreeplaceenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGridSnapEnabled](#c_housingbasicmodeisgridsnapenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGridVisible](#c_housingbasicmodeisgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorHovered](#c_housingbasicmodeishouseexteriorhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorSelected](#c_housingbasicmodeishouseexteriorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housingbasicmodeishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPlacingNewDecor](#c_housingbasicmodeisplacingnewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveSelectedDecor](#c_housingbasicmoderemoveselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RotateDecor](#c_housingbasicmoderotatedecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RotateHouseExterior](#c_housingbasicmoderotatehouseexterior) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetFreePlaceEnabled](#c_housingbasicmodesetfreeplaceenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGridSnapEnabled](#c_housingbasicmodesetgridsnapenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGridVisible](#c_housingbasicmodesetgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartPlacingNewDecor](#c_housingbasicmodestartplacingnewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartPlacingPreviewDecor](#c_housingbasicmodestartplacingpreviewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingBasicMode.CancelActiveEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.CancelActiveEditing()
```

> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target; Un-placed decor will be returned to the house chest

### C_HousingBasicMode.CommitDecorMovement

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.CommitDecorMovement()
```

> Attempt to save the changes made to the currently selected decor instance

### C_HousingBasicMode.CommitHouseExteriorPosition

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.CommitHouseExteriorPosition()
```

> Attempt to save the changes made to the House Exterior's position within the plot

### C_HousingBasicMode.FinishPlacingNewDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.FinishPlacingNewDecor()
```

### C_HousingBasicMode.GetHoveredDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingBasicMode.GetHoveredDecorInfo()
```

> Returns info for the placed decor instance currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingBasicMode.GetSelectedDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingBasicMode.GetSelectedDecorInfo()
```

> Returns info for the decor instance that's currently selected, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingBasicMode.IsDecorSelected

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedDecor = C_HousingBasicMode.IsDecorSelected()
```

> Returns true if a decor instance is currently selected and being dragged

| Return | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingBasicMode.IsFreePlaceEnabled

**Versions:** all flavors `[FRETM]`

```lua
freePlaceEnabled = C_HousingBasicMode.IsFreePlaceEnabled()
```

> When free place is enabled, collision checks while dragging decor/the house exterior are ignored

| Return | Type | Notes |
|---|---|---|
| `freePlaceEnabled` | `bool` |  |

### C_HousingBasicMode.IsGridSnapEnabled

**Versions:** all flavors `[FRETM]`

```lua
isGridSnapEnabled = C_HousingBasicMode.IsGridSnapEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

### C_HousingBasicMode.IsGridVisible

**Versions:** all flavors `[FRETM]`

```lua
gridVisible = C_HousingBasicMode.IsGridVisible()
```

| Return | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingBasicMode.IsHouseExteriorHovered

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorHovered = C_HousingBasicMode.IsHouseExteriorHovered()
```

> Returns true if the house's exterior is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingBasicMode.IsHouseExteriorSelected

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorSelected = C_HousingBasicMode.IsHouseExteriorSelected()
```

> Returns true if the house's exterior is currently selected and being moved

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorSelected` | `bool` |  |

### C_HousingBasicMode.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingBasicMode.IsHoveringDecor()
```

> Returns true if a placed decor instance is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingBasicMode.IsPlacingNewDecor

**Versions:** all flavors `[FRETM]`

```lua
hasPendingDecor = C_HousingBasicMode.IsPlacingNewDecor()
```

| Return | Type | Notes |
|---|---|---|
| `hasPendingDecor` | `bool` |  |

### C_HousingBasicMode.RemoveSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.RemoveSelectedDecor()
```

> Attempt to return the currently selected decor instance back to the house chest

### C_HousingBasicMode.RotateDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.RotateDecor(rotDegrees)
```

> Rotates the currently selected decor along a single axis; For wall decor, rotates such that the object stays flat against its current wall; For all other decor, rotates around the Z (vertical) axis

| Argument | Type | Notes |
|---|---|---|
| `rotDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.RotateHouseExterior

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.RotateHouseExterior(rotDegrees)
```

> Rotates the House Exterior around the Z (vertical) axis

| Argument | Type | Notes |
|---|---|---|
| `rotDegrees` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetFreePlaceEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.SetFreePlaceEnabled(freePlaceEnabled)
```

> Set whether free place is enabled; When free place is enabled, collision checks while dragging decor/the house exterior are ignored

| Argument | Type | Notes |
|---|---|---|
| `freePlaceEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetGridSnapEnabled

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.SetGridSnapEnabled(isGridSnapEnabled)
```

| Argument | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.SetGridVisible

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.StartPlacingNewDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.StartPlacingNewDecor(catalogEntryVariantID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogEntryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingBasicMode.StartPlacingPreviewDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingBasicMode.StartPlacingPreviewDecor(decorRecordID, bundleCatalogShopProductID?)
```

| Argument | Type | Notes |
|---|---|---|
| `decorRecordID` | `number` |  |
| `bundleCatalogShopProductID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED](#housing_basic_mode_hovered_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED](#housing_basic_mode_placement_flags_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED](#housing_basic_mode_selected_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED](#housing_decor_free_place_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_GRID_SNAP_OCCURRED](#housing_decor_grid_snap_occurred) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED](#housing_decor_grid_snap_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_BASIC_MODE_HOVERED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingBasicModeTargetType`](#housingbasicmodetargettype) |  |

Flags: `SynchronousEvent`

### HOUSING_BASIC_MODE_PLACEMENT_FLAGS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`HousingBasicModeTargetType`](#housingbasicmodetargettype) |  |
| `activeFlags` | [`HousingDecorPlacementRestriction`](HousingDecorShared.md#housingdecorplacementrestriction) |  |

Flags: `SynchronousEvent`

### HOUSING_BASIC_MODE_SELECTED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingBasicModeTargetType`](#housingbasicmodetargettype) |  |
| `isPreview` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_FREE_PLACE_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isFreePlaceEnabled` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_GRID_SNAP_OCCURRED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_DECOR_GRID_SNAP_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isGridSnapEnabled` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HousingBasicModeTargetType

Lua: `Enum.HousingBasicModeTargetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Decor` | 1 |
| `House` | 2 |
