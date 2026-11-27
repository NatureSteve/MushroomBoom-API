# C_HousingCustomizeMode

- **Present in:** all flavors
- **Namespace:** `C_HousingCustomizeMode` (functions are called as `C_HousingCustomizeMode.Name(...)`)
- **Blizzard system name(s):** HousingCustomizeModeUI
- **Source file(s):** `HousingCustomizeModeUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ApplyDyeToSelectedDecor](#c_housingcustomizemodeapplydyetoselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplyPetToSelectedDecor](#c_housingcustomizemodeapplypettoselecteddecor) | ✓ | ✓ | · | · | · |
| [ApplyThemeToRoom](#c_housingcustomizemodeapplythemetoroom) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplyThemeToSelectedRoomComponent](#c_housingcustomizemodeapplythemetoselectedroomcomponent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplyWallpaperToAllWalls](#c_housingcustomizemodeapplywallpapertoallwalls) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ApplyWallpaperToSelectedRoomComponent](#c_housingcustomizemodeapplywallpapertoselectedroomcomponent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CancelActiveEditing](#c_housingcustomizemodecancelactiveediting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearDyesForSelectedDecor](#c_housingcustomizemodecleardyesforselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearTargetRoomComponent](#c_housingcustomizemodecleartargetroomcomponent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitDyesForSelectedDecor](#c_housingcustomizemodecommitdyesforselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredDecorInfo](#c_housingcustomizemodegethovereddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHoveredRoomComponentInfo](#c_housingcustomizemodegethoveredroomcomponentinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDyesToRemoveOnSelectedDecor](#c_housingcustomizemodegetnumdyestoremoveonselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumDyesToSpendOnSelectedDecor](#c_housingcustomizemodegetnumdyestospendonselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPreviewDyesOnSelectedDecor](#c_housingcustomizemodegetpreviewdyesonselecteddecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecentlyUsedDyes](#c_housingcustomizemodegetrecentlyuseddyes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecentlyUsedThemeSets](#c_housingcustomizemodegetrecentlyusedthemesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRecentlyUsedWallpapers](#c_housingcustomizemodegetrecentlyusedwallpapers) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedDecorInfo](#c_housingcustomizemodegetselecteddecorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectedDecorPetInfo](#c_housingcustomizemodegetselecteddecorpetinfo) | ✓ | ✓ | · | · | · |
| [GetSelectedRoomComponentInfo](#c_housingcustomizemodegetselectedroomcomponentinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetThemeSetInfo](#c_housingcustomizemodegetthemesetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWallpapersForRoomComponentType](#c_housingcustomizemodegetwallpapersforroomcomponenttype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDecorSelected](#c_housingcustomizemodeisdecorselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHouseExteriorDoorHovered](#c_housingcustomizemodeishouseexteriordoorhovered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringDecor](#c_housingcustomizemodeishoveringdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHoveringRoomComponent](#c_housingcustomizemodeishoveringroomcomponent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRoomComponentSelected](#c_housingcustomizemodeisroomcomponentselected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RoomComponentSupportsVariant](#c_housingcustomizemoderoomcomponentsupportsvariant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RoomConnectionSupportsDoorType](#c_housingcustomizemoderoomconnectionsupportsdoortype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRoomComponentCeilingType](#c_housingcustomizemodesetroomcomponentceilingtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetRoomComponentDoorType](#c_housingcustomizemodesetroomcomponentdoortype) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingCustomizeMode.ApplyDyeToSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ApplyDyeToSelectedDecor(dyeSlotID, dyeColorID?)
```

> If a dyeable decor is selected, applies a specific dye color in a specific slot as a preview; See CommitDyesForSelectedDecor to actually save applied dye changes

| Argument | Type | Notes |
|---|---|---|
| `dyeSlotID` | `number` |  |
| `dyeColorID` | `number?` | If not provided, clears the dye from the specified dye slot, returning that part of the decor asset to its default color |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyPetToSelectedDecor

**Versions:** Forever, Retail `[FR---]`

```lua
C_HousingCustomizeMode.ApplyPetToSelectedDecor(petID?, petBehavior)
```

> If a decor is selected that supports pets, applies a specific petID to be shown on that decor

| Argument | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID?` |  |
| `petBehavior` | [`HousingPetBehaviorType`](PlayerHousingConstants.md#housingpetbehaviortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyThemeToRoom

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ApplyThemeToRoom(themeSetID)
```

> Attempt to apply a specific theme set (aka style) to all applicable room components in the current room

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ApplyThemeToSelectedRoomComponent(themeSetID)
```

> Attempt to apply a specific theme set (aka style) to the currently selected room component only

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyWallpaperToAllWalls

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ApplyWallpaperToAllWalls(roomComponentTextureRecID)
```

> Attempt to apply a specific wallpaper (aka material/texture) to all applicable room components in the current room

| Argument | Type | Notes |
|---|---|---|
| `roomComponentTextureRecID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ApplyWallpaperToSelectedRoomComponent(roomComponentTextureRecID)
```

> Attempt to apply a specific wallpaper (aka material/texture) to the currently selected room component only

| Argument | Type | Notes |
|---|---|---|
| `roomComponentTextureRecID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.CancelActiveEditing

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.CancelActiveEditing()
```

> Cancels all in-progress editing of the selected target, which will reset any unapplied customization changes and deselect the active target

### C_HousingCustomizeMode.ClearDyesForSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ClearDyesForSelectedDecor()
```

> Clears all previewed dye changes on the selected decor; Does not clear any already saved dyes that were previously applied

### C_HousingCustomizeMode.ClearTargetRoomComponent

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.ClearTargetRoomComponent()
```

> Deselect the currently selected room component, if there is one

### C_HousingCustomizeMode.CommitDyesForSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
hasChanges = C_HousingCustomizeMode.CommitDyesForSelectedDecor()
```

> Attempt to save all previewed dye changes made to the selected decor

| Return | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` | True if there were any changes to save |

### C_HousingCustomizeMode.GetHoveredDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCustomizeMode.GetHoveredDecorInfo()
```

> Returns info for the placed decor instance currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingCustomizeMode.GetHoveredRoomComponentInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCustomizeMode.GetHoveredRoomComponentInfo()
```

> Returns info for the room component currently being hovered, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingRoomComponentInstanceInfo?`](#housingroomcomponentinstanceinfo) |  |

### C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
numDyesToRemove = C_HousingCustomizeMode.GetNumDyesToRemoveOnSelectedDecor()
```

> If a dyeable decor instance is selected, returns how many dye slots would be cleared on applying all currently previewed dye changes

| Return | Type | Notes |
|---|---|---|
| `numDyesToRemove` | `number` |  |

### C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
numDyesToSpend = C_HousingCustomizeMode.GetNumDyesToSpendOnSelectedDecor()
```

> If a dyeable decor instance is selected, returns how many dye items would be spent on applying all currently previewed dye changes

| Return | Type | Notes |
|---|---|---|
| `numDyesToSpend` | `number` |  |

### C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor

**Versions:** all flavors `[FRETM]`

```lua
previewDyes = C_HousingCustomizeMode.GetPreviewDyesOnSelectedDecor()
```

> If a dyeable decor instance is selected, returns info structs for each new/changed dye currently being previewed

| Return | Type | Notes |
|---|---|---|
| `previewDyes` | [`PreviewDyeSlotInfo[]`](#previewdyeslotinfo) |  |

### C_HousingCustomizeMode.GetRecentlyUsedDyes

**Versions:** all flavors `[FRETM]`

```lua
recentDyes = C_HousingCustomizeMode.GetRecentlyUsedDyes()
```

> Returns a list of ids for the dyes most recently applied by the player, if any

| Return | Type | Notes |
|---|---|---|
| `recentDyes` | `number[]` |  |

### C_HousingCustomizeMode.GetRecentlyUsedThemeSets

**Versions:** all flavors `[FRETM]`

```lua
recentThemeSets = C_HousingCustomizeMode.GetRecentlyUsedThemeSets()
```

> Returns a list of ids for the theme sets (aka styles) most recently applied by the player, if any

| Return | Type | Notes |
|---|---|---|
| `recentThemeSets` | `number[]` |  |

### C_HousingCustomizeMode.GetRecentlyUsedWallpapers

**Versions:** all flavors `[FRETM]`

```lua
recentWallpapers = C_HousingCustomizeMode.GetRecentlyUsedWallpapers()
```

> Returns a list of ids for the wallpapers most recently applied by the player, if any

| Return | Type | Notes |
|---|---|---|
| `recentWallpapers` | `number[]` |  |

### C_HousingCustomizeMode.GetSelectedDecorInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCustomizeMode.GetSelectedDecorInfo()
```

> Returns info for the decor instance that's currently selected, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingDecorInstanceInfo?`](HousingDecorShared.md#housingdecorinstanceinfo) |  |

### C_HousingCustomizeMode.GetSelectedDecorPetInfo

**Versions:** Forever, Retail `[FR---]`

```lua
petID, petBehavior = C_HousingCustomizeMode.GetSelectedDecorPetInfo()
```

> If a decor is selected that supports pets, gets petID and behavior type from decor

| Return | Type | Notes |
|---|---|---|
| `petID` | `WOWGUID?` |  |
| `petBehavior` | [`HousingPetBehaviorType`](PlayerHousingConstants.md#housingpetbehaviortype) |  |

### C_HousingCustomizeMode.GetSelectedRoomComponentInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCustomizeMode.GetSelectedRoomComponentInfo()
```

> Returns info for the currently selected room component, if there is one

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingRoomComponentInstanceInfo?`](#housingroomcomponentinstanceinfo) |  |

### C_HousingCustomizeMode.GetThemeSetInfo

**Versions:** all flavors `[FRETM]`

```lua
name = C_HousingCustomizeMode.GetThemeSetInfo(themeSetID)
```

> Returns the name of the specified theme set (aka style) if it exists

| Argument | Type | Notes |
|---|---|---|
| `themeSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.GetWallpapersForRoomComponentType

**Versions:** all flavors `[FRETM]`

```lua
availableWallpapers = C_HousingCustomizeMode.GetWallpapersForRoomComponentType(type)
```

> Get all wallpapers (aka materials/textures) available for the selected room component type, if any

| Argument | Type | Notes |
|---|---|---|
| `type` | [`HousingRoomComponentType`](PlayerHousingConstants.md#housingroomcomponenttype) |  |

| Return | Type | Notes |
|---|---|---|
| `availableWallpapers` | [`RoomComponentWallpaper[]`](#roomcomponentwallpaper) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.IsDecorSelected

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedDecor = C_HousingCustomizeMode.IsDecorSelected()
```

> Returns true if a decor instance is currently selected for customization

| Return | Type | Notes |
|---|---|---|
| `hasSelectedDecor` | `bool` |  |

### C_HousingCustomizeMode.IsHouseExteriorDoorHovered

**Versions:** all flavors `[FRETM]`

```lua
isHouseExteriorDoorHovered = C_HousingCustomizeMode.IsHouseExteriorDoorHovered()
```

> Returns true if the entry door of the house's exterior is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHouseExteriorDoorHovered` | `bool` |  |

### C_HousingCustomizeMode.IsHoveringDecor

**Versions:** all flavors `[FRETM]`

```lua
isHoveringDecor = C_HousingCustomizeMode.IsHoveringDecor()
```

> Returns true if a placed decor instance is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHoveringDecor` | `bool` |  |

### C_HousingCustomizeMode.IsHoveringRoomComponent

**Versions:** all flavors `[FRETM]`

```lua
isHovering = C_HousingCustomizeMode.IsHoveringRoomComponent()
```

> Returns true if a room component is currently being hovered

| Return | Type | Notes |
|---|---|---|
| `isHovering` | `bool` |  |

### C_HousingCustomizeMode.IsRoomComponentSelected

**Versions:** all flavors `[FRETM]`

```lua
hasSelectedComponent = C_HousingCustomizeMode.IsRoomComponentSelected()
```

> Returns true if a room component is currently selected for customization

| Return | Type | Notes |
|---|---|---|
| `hasSelectedComponent` | `bool` |  |

### C_HousingCustomizeMode.RoomComponentSupportsVariant

**Versions:** all flavors `[FRETM]`

```lua
variantSupported = C_HousingCustomizeMode.RoomComponentSupportsVariant(componentID, variant)
```

> Check whether a specific room component supports a particular variant; What kind of id or enum 'variant' equates to is complicated, as it depends on the component type

| Argument | Type | Notes |
|---|---|---|
| `componentID` | `number` |  |
| `variant` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `variantSupported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.RoomConnectionSupportsDoorType

**Versions:** all flavors `[FRETM]`

```lua
doorTypeSupported = C_HousingCustomizeMode.RoomConnectionSupportsDoorType(roomGUID, componentID, newDoortype)
```

> Check whether a specific room component, within a specific room, supports a particular doorType

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newDoortype` | [`HousingRoomComponentDoorType`](PlayerHousingConstants.md#housingroomcomponentdoortype) |  |

| Return | Type | Notes |
|---|---|---|
| `doorTypeSupported` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.SetRoomComponentCeilingType

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.SetRoomComponentCeilingType(roomGUID, componentID, ceilingType)
```

> Attempt to set a specific ceiling component, within a specific room, to a specific new ceiling type

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `ceilingType` | [`HousingRoomComponentCeilingType`](PlayerHousingConstants.md#housingroomcomponentceilingtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCustomizeMode.SetRoomComponentDoorType

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCustomizeMode.SetRoomComponentDoorType(roomGUID, componentID, newDoortype)
```

> Attempt to set a specific door component, within a specific room, to a specific new door type

| Argument | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `newDoortype` | [`HousingRoomComponentDoorType`](PlayerHousingConstants.md#housingroomcomponentdoortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED](#housing_customize_mode_hovered_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED](#housing_customize_mode_selected_target_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_CUSTOMIZATION_CHANGED](#housing_decor_customization_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_DYE_FAILURE](#housing_decor_dye_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED](#housing_room_component_customization_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED](#housing_room_component_customization_change_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_CUSTOMIZE_MODE_HOVERED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasHoveredTarget` | `bool` |  |
| `targetType` | [`HousingCustomizeModeTargetType`](#housingcustomizemodetargettype) |  |

Flags: `SynchronousEvent`

### HOUSING_CUSTOMIZE_MODE_SELECTED_TARGET_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hasSelectedTarget` | `bool` |  |
| `targetType` | [`HousingCustomizeModeTargetType`](#housingcustomizemodetargettype) |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_CUSTOMIZATION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_DYE_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `housingResult` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

### HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |

Flags: `SynchronousEvent`

### HOUSING_ROOM_COMPONENT_CUSTOMIZATION_CHANGE_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `componentID` | `number` |  |
| `housingResult` | [`HousingResult`](PlayerHousingConstants.md#housingresult) |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### HousingCustomizeModeTargetType

Lua: `Enum.HousingCustomizeModeTargetType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Decor` | 1 |
| `RoomComponent` | 2 |
| `ExteriorHouse` | 3 |

### HousingRoomComponentInstanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `roomGUID` | `WOWGUID` |  |
| `type` | [`HousingRoomComponentType`](PlayerHousingConstants.md#housingroomcomponenttype) |  |
| `componentID` | `number` |  |
| `canBeCustomized` | `bool` |  |
| `currentThemeSet` | `number?` |  |
| `availableThemeSets` | `number[]` |  |
| `currentWallpaper` | `number?` |  |
| `currentRoomComponentTextureRecID` | `number?` |  |
| `ceilingType` | [`HousingRoomComponentCeilingType`](PlayerHousingConstants.md#housingroomcomponentceilingtype) |  |
| `doorType` | [`HousingRoomComponentDoorType`](PlayerHousingConstants.md#housingroomcomponentdoortype) |  |

### PreviewDyeSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `dyeColorID` | `number` |  |
| `dyeSlotID` | `number` |  |

### RoomComponentWallpaper

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `roomComponentTextureRecID` | `number` |  |
