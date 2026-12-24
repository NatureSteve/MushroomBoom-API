# C_HousingDecor

- **Present in:** all flavors
- **Namespace:** `C_HousingDecor` (functions are called as `C_HousingDecor.Name(...)`)
- **Blizzard system name(s):** HousingDecorUI
- **Source file(s):** `HousingDecorUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AnyDecorPlacedInRoom](#c_housingdecoranydecorplacedinroom) | ✓ | ✓ | · | · | · |
| [CancelActiveEditing](#c_housingdecorcancelactiveediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitDecorMovement](#c_housingdecorcommitdecormovement) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EnterPreviewState](#c_housingdecorenterpreviewstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ExitPreviewState](#c_housingdecorexitpreviewstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllMaxPlacementBudgets](#c_housingdecorgetallmaxplacementbudgets) | ✓ | ✓ | · | · | · |
| [GetAllPlacedDecor](#c_housingdecorgetallplaceddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllSpentPlacementBudgets](#c_housingdecorgetallspentplacementbudgets) | ✓ | ✓ | · | · | · |
| [GetDecorAssignedPetName](#c_housingdecorgetdecorassignedpetname) | ✓ | ✓ | · | · | · |
| [GetDecorCanAttachPet](#c_housingdecorgetdecorcanattachpet) | ✓ | ✓ | · | · | · |
| [GetDecorHyperlink](#c_housingdecorgetdecorhyperlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDecorIcon](#c_housingdecorgetdecoricon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDecorInstanceInfoForGUID](#c_housingdecorgetdecorinstanceinfoforguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDecorName](#c_housingdecorgetdecorname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredDecorInfo](#c_housingdecorgethovereddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxPetPlacementBudget](#c_housingdecorgetmaxpetplacementbudget) | ✓ | ✓ | · | · | · |
| [GetMaxPlacementBudget](#c_housingdecorgetmaxplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDecorPlaced](#c_housingdecorgetnumdecorplaced) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumPreviewDecor](#c_housingdecorgetnumpreviewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedDecorInfo](#c_housingdecorgetselecteddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpentPetPlacementBudget](#c_housingdecorgetspentpetplacementbudget) | ✓ | ✓ | · | · | · |
| [GetSpentPlacementBudget](#c_housingdecorgetspentplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasMaxPlacementBudget](#c_housingdecorhasmaxplacementbudget) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDecorSelected](#c_housingdecorisdecorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsGridVisible](#c_housingdecorisgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorDoorHovered](#c_housingdecorishouseexteriordoorhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorHovered](#c_housingdecorishouseexteriorhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housingdecorishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsModeDisabledForPreviewState](#c_housingdecorismodedisabledforpreviewstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPreviewState](#c_housingdecorispreviewstate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemovePlacedDecorEntry](#c_housingdecorremoveplaceddecorentry) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveSelectedDecor](#c_housingdecorremoveselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetGridVisible](#c_housingdecorsetgridvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlacedDecorEntryHovered](#c_housingdecorsetplaceddecorentryhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPlacedDecorEntrySelected](#c_housingdecorsetplaceddecorentryselected) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingDecor.AnyDecorPlacedInRoom

**Versions:** Forever, Retail `[FR---]`

```lua
isPlaced = C_HousingDecor.AnyDecorPlacedInRoom(roomGUID)
```

> Returns true if any decor objects are placed in a given room

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isPlaced` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.CancelActiveEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.CancelActiveEditing()
```

> Cancels all in-progress editing of the selected target, which will reset any unsaved changes and deselect the active target

### C_HousingDecor.CommitDecorMovement

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.CommitDecorMovement()
```

> Attempt to save the changes made to the currently selected decor instance

### C_HousingDecor.EnterPreviewState

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.EnterPreviewState()
```

### C_HousingDecor.ExitPreviewState

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.ExitPreviewState()
```

### C_HousingDecor.GetAllMaxPlacementBudgets

**Versions:** Forever, Retail `[FR---]`

```lua
interiorMaxBudgets, exteriorMaxBudgets = C_HousingDecor.GetAllMaxPlacementBudgets()
```

> Returns the interior and exterior max decor placement budgets for the current owned house interior or plot; Can be increased via house level

| Return | Type | Notes |
|---|---|---|
| `interiorMaxBudgets` | `number[]?` | Map of budget type to max budget amount; Will be nil if not in an owned House or Plot |
| `exteriorMaxBudgets` | `number[]?` | Map of budget type to max budget amount; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetAllPlacedDecor

**Versions:** all flavors `[FRETM]`

```lua
placedDecor = C_HousingDecor.GetAllPlacedDecor()
```

> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future

| Return | Type | Notes |
|---|---|---|
| `placedDecor` | [`HousingDecorInstanceListEntry[]`](#housingdecorinstancelistentry) |  |

Flags: `HasRestrictions`

### C_HousingDecor.GetAllSpentPlacementBudgets

**Versions:** Forever, Retail `[FR---]`

```lua
interiorSpentBudgets, exteriorSpentBudgets = C_HousingDecor.GetAllSpentPlacementBudgets()
```

> Returns how much of the interior and exterior placement budgets for the current owned house interior or plot's decor budget have been spent

| Return | Type | Notes |
|---|---|---|
| `interiorSpentBudgets` | `number[]?` | Map of budget type to spent budget amount; Will be nil if not in an owned House or Plot |
| `exteriorSpentBudgets` | `number[]?` | Map of budget type to spent budget amount; Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetDecorAssignedPetName

**Versions:** Forever, Retail `[FR---]`

```lua
name = C_HousingDecor.GetDecorAssignedPetName(decorGUID)
```

> Returns pet name for the placed decor instance associated with the passed Decor GUID, if there is one

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorCanAttachPet

**Versions:** Forever, Retail `[FR---]`

```lua
canAttachPet = C_HousingDecor.GetDecorCanAttachPet(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canAttachPet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorHyperlink

**Versions:** all flavors `[FRETM]`

```lua
hyperLink = C_HousingDecor.GetDecorHyperlink(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hyperLink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorIcon

**Versions:** all flavors `[FRETM]`

```lua
icon = C_HousingDecor.GetDecorIcon(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `icon` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorInstanceInfoForGUID

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingDecor.GetDecorInstanceInfoForGUID(decorGUID)
```

> Returns info for the placed decor instance associated with the passed Decor GUID, if there is one

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetDecorName

**Versions:** all flavors `[FRETM]`

```lua
name = C_HousingDecor.GetDecorName(decorID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.GetHoveredDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingDecor.GetHoveredDecorInfo()
```

> Returns info for the placed decor instance currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingDecor.GetMaxPetPlacementBudget

**Versions:** Forever, Retail `[FR---]`

```lua
maxBudget = C_HousingDecor.GetMaxPetPlacementBudget()
```

> Returns the max pet decor placement budget for the current owned house interior or plot

| Return | Type | Notes |
|---|---|---|
| `maxBudget` | `number?` | Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetMaxPlacementBudget

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
maxBudget = C_HousingDecor.GetMaxPlacementBudget()
```

> Returns the max decor placement budget for the current owned house interior or plot; Can be increased via house level

| Return | Type | Notes |
|---|---|---|
| `maxBudget` | `number?` | Will be nil if not in an owned House or Plot |

**Signature in Era, TBC, MoP:**

```lua
maxBudget = C_HousingDecor.GetMaxPlacementBudget()
```

> Returns the max decor placement budget for the current house interior or plot; Can be increased via house level

| Return | Type | Notes |
|---|---|---|
| `maxBudget` | `number` |  |

### C_HousingDecor.GetNumDecorPlaced

**Versions:** all flavors `[FRETM]`

```lua
numPlaced = C_HousingDecor.GetNumDecorPlaced()
```

> Returns the number of individual decor objects placed in the current house or plot; This is NOT the value used in placement budget calculations, see GetSpentPlacementBudget for that

| Return | Type | Notes |
|---|---|---|
| `numPlaced` | `number` |  |

### C_HousingDecor.GetNumPreviewDecor

**Versions:** all flavors `[FRETM]`

```lua
numDecor = C_HousingDecor.GetNumPreviewDecor()
```

| Return | Type | Notes |
|---|---|---|
| `numDecor` | `number` |  |

### C_HousingDecor.GetSelectedDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingDecor.GetSelectedDecorInfo()
```

> Returns info for the placed decor instance that's currently selected, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingDecor.GetSpentPetPlacementBudget

**Versions:** Forever, Retail `[FR---]`

```lua
totalCost = C_HousingDecor.GetSpentPetPlacementBudget()
```

> Returns how much of the current owned house interior or plot's pet decor placement budget has been spent

| Return | Type | Notes |
|---|---|---|
| `totalCost` | `number?` | Will be nil if not in an owned House or Plot |

### C_HousingDecor.GetSpentPlacementBudget

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

```lua
totalCost = C_HousingDecor.GetSpentPlacementBudget()
```

> Returns how much of the current owned house interior or plot's decor placement budget has been spent; Different kinds of decor take up different budget amounts, so this value isn't an individual decor count, see GetNumDecorPlaced for that

| Return | Type | Notes |
|---|---|---|
| `totalCost` | `number?` | Will be nil if not in an owned House or Plot |

**Signature in Era, TBC, MoP:**

```lua
totalCost = C_HousingDecor.GetSpentPlacementBudget()
```

> Returns how much of the current house interior or plot's decor placement budget has been spent; Different kinds of decor take up different budget amounts, so this value isn't an individual decor count, see GetNumDecorPlaced for that

| Return | Type | Notes |
|---|---|---|
| `totalCost` | `number` |  |

### C_HousingDecor.HasMaxPlacementBudget

**Versions:** all flavors `[FRETM]`

```lua
hasMaxBudget = C_HousingDecor.HasMaxPlacementBudget()
```

> Returns whether there's a max decor placement budget available and active for the current player, in the current house interior or plot

| Return | Type | Notes |
|---|---|---|
| `hasMaxBudget` | `bool` |  |

### C_HousingDecor.IsDecorSelected

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedDecor = C_HousingDecor.IsDecorSelected()
```

> Returns true if a placed decor instance is currently selected

| Return | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingDecor.IsGridVisible

**Versions:** all flavors `[FRETM]`

```lua
gridVisible = C_HousingDecor.IsGridVisible()
```

| Return | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

### C_HousingDecor.IsHouseExteriorDoorHovered

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorDoorHovered = C_HousingDecor.IsHouseExteriorDoorHovered()
```

> Returns true if the entry door of the house's exterior is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorDoorHovered` | `bool` |  |

### C_HousingDecor.IsHouseExteriorHovered

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorHovered = C_HousingDecor.IsHouseExteriorHovered()
```

> Returns true if the house's exterior is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorHovered` | `bool` |  |

### C_HousingDecor.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingDecor.IsHoveringDecor()
```

> Returns true if a placed decor instance is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingDecor.IsModeDisabledForPreviewState

**Versions:** all flavors `[FRETM]`

```lua
isModeDisabled = C_HousingDecor.IsModeDisabledForPreviewState(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | [`HouseEditorMode`](PlayerHousingConstants.md#houseeditormode) |  |

| Return | Type | Notes |
|---|---|---|
| `isModeDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.IsPreviewState

**Versions:** all flavors `[FRETM]`

```lua
isPreviewState = C_HousingDecor.IsPreviewState()
```

| Return | Type | Notes |
|---|---|---|
| `isPreviewState` | `bool` |  |

### C_HousingDecor.RemovePlacedDecorEntry

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.RemovePlacedDecorEntry(decorGUID)
```

> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingDecor.RemoveSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.RemoveSelectedDecor()
```

> Attempt to return the currently selected decor instance back to the house chest

### C_HousingDecor.SetGridVisible

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.SetGridVisible(gridVisible)
```

| Argument | Type | Notes |
|---|---|---|
| `gridVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingDecor.SetPlacedDecorEntryHovered

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.SetPlacedDecorEntryHovered(decorGUID, hovered)
```

> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `hovered` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingDecor.SetPlacedDecorEntrySelected

**Versions:** all flavors `[FRETM]`

```lua
C_HousingDecor.SetPlacedDecorEntrySelected(decorGUID, selected)
```

> Placed Decor List APIs currently restricted due to being potentially very expensive operations, may be reworked & opened up in the future

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `selected` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSE_DECOR_ADDED_TO_CHEST](#house_decor_added_to_chest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_EXTERIOR_POSITION_FAILURE](#house_exterior_position_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSE_EXTERIOR_POSITION_SUCCESS](#house_exterior_position_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED](#housing_decor_grid_visibility_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PLACE_FAILURE](#housing_decor_place_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PLACE_SUCCESS](#housing_decor_place_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PREVIEW_STATE_CHANGED](#housing_decor_preview_state_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_REMOVED](#housing_decor_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_SELECT_RESPONSE](#housing_decor_select_response) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_NEW_DECOR_PLACE_COMPLETE](#housing_new_decor_place_complete) | ✓ | ✓ | · | · | · |
| [HOUSING_NUM_DECOR_PLACED_CHANGED](#housing_num_decor_placed_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSE_DECOR_ADDED_TO_CHEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `decorID` | `number` |  |

Flags: `SynchronousEvent`

### HOUSE_EXTERIOR_POSITION_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `housingResult` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSE_EXTERIOR_POSITION_SUCCESS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_DECOR_GRID_VISIBILITY_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isGridVisible` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PLACE_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `housingResult` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PLACE_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `size` | [`HousingCatalogEntrySize`](HousingCatalogConstants.md#housingcatalogentrysize) |  |
| `isNew` | `bool` | Will be true if the decor is newly placed from storage, false if it was already placed and just moved |
| `isPreview` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PREVIEW_STATE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isPreviewState` | `bool` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_SELECT_RESPONSE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_NEW_DECOR_PLACE_COMPLETE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### HOUSING_NUM_DECOR_PLACED_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HousingDecorInstanceListEntry

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `name` | `cstring` |  |

> Smaller structs with the minimum fields from HousingDecorInstanceInfo needed to identify/display a slim list of placed decor
### LightRadiusIndicatorType

Lua: `Enum.LightRadiusIndicatorType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Always` | 0 |
| `Overlap` | 1 |
| `Never` | 2 |
