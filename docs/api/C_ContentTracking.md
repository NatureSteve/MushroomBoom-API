# C_ContentTracking

- **Present in:** Forever, Retail
- **Namespace:** `C_ContentTracking` (functions are called as `C_ContentTracking.Name(...)`)
- **Blizzard system name(s):** ContentTracking
- **Source file(s):** `ContentTrackingDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetBestMapForTrackable](#c_contenttrackinggetbestmapfortrackable) | ✓ | ✓ | · | · | · |
| [GetCollectableSourceTrackingEnabled](#c_contenttrackinggetcollectablesourcetrackingenabled) | ✓ | ✓ | · | · | · |
| [GetCollectableSourceTypes](#c_contenttrackinggetcollectablesourcetypes) | ✓ | ✓ | · | · | · |
| [GetCurrentTrackingTarget](#c_contenttrackinggetcurrenttrackingtarget) | ✓ | ✓ | · | · | · |
| [GetEncounterTrackingInfo](#c_contenttrackinggetencountertrackinginfo) | ✓ | ✓ | · | · | · |
| [GetNextWaypointForTrackable](#c_contenttrackinggetnextwaypointfortrackable) | ✓ | ✓ | · | · | · |
| [GetObjectiveText](#c_contenttrackinggetobjectivetext) | ✓ | ✓ | · | · | · |
| [GetTitle](#c_contenttrackinggettitle) | ✓ | ✓ | · | · | · |
| [GetTrackablesOnMap](#c_contenttrackinggettrackablesonmap) | ✓ | ✓ | · | · | · |
| [GetTrackedIDs](#c_contenttrackinggettrackedids) | ✓ | ✓ | · | · | · |
| [GetVendorTrackingInfo](#c_contenttrackinggetvendortrackinginfo) | ✓ | ✓ | · | · | · |
| [GetWaypointText](#c_contenttrackinggetwaypointtext) | ✓ | ✓ | · | · | · |
| [IsNavigable](#c_contenttrackingisnavigable) | ✓ | ✓ | · | · | · |
| [IsTrackable](#c_contenttrackingistrackable) | ✓ | ✓ | · | · | · |
| [IsTracking](#c_contenttrackingistracking) | ✓ | ✓ | · | · | · |
| [StartTracking](#c_contenttrackingstarttracking) | ✓ | ✓ | · | · | · |
| [StopTracking](#c_contenttrackingstoptracking) | ✓ | ✓ | · | · | · |
| [ToggleTracking](#c_contenttrackingtoggletracking) | ✓ | ✓ | · | · | · |

### C_ContentTracking.GetBestMapForTrackable

**Versions:** Forever, Retail `[FR---]`

```lua
result, mapID = C_ContentTracking.GetBestMapForTrackable(trackableType, trackableID, ignoreWaypoint)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |
| `ignoreWaypoint` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](ContentTrackingTypes.md#contenttrackingresult) |  |
| `mapID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetCollectableSourceTrackingEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isEnabled = C_ContentTracking.GetCollectableSourceTrackingEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ContentTracking.GetCollectableSourceTypes

**Versions:** Forever, Retail `[FR---]`

```lua
collectableSourceTypes = C_ContentTracking.GetCollectableSourceTypes()
```

| Return | Type | Notes |
|---|---|---|
| `collectableSourceTypes` | [`ContentTrackingType[]`](ContentTrackingTypes.md#contenttrackingtype) |  |

### C_ContentTracking.GetCurrentTrackingTarget

**Versions:** Forever, Retail `[FR---]`

```lua
targetType, targetID = C_ContentTracking.GetCurrentTrackingTarget(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](ContentTrackingTypes.md#contenttrackingtargettype) |  |
| `targetID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetEncounterTrackingInfo

**Versions:** Forever, Retail `[FR---]`

```lua
trackingInfo = C_ContentTracking.GetEncounterTrackingInfo(journalEncounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `journalEncounterID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `trackingInfo` | [`EncounterTrackingInfo`](ContentTrackingTypes.md#encountertrackinginfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetNextWaypointForTrackable

**Versions:** Forever, Retail `[FR---]`

```lua
result, mapInfo = C_ContentTracking.GetNextWaypointForTrackable(trackableType, trackableID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](ContentTrackingTypes.md#contenttrackingresult) |  |
| `mapInfo` | [`ContentTrackingMapInfo?`](ContentTrackingTypes.md#contenttrackingmapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetObjectiveText

**Versions:** Forever, Retail `[FR---]`

```lua
objectiveText = C_ContentTracking.GetObjectiveText(targetType, targetID, includeHyperlinks)
```

| Argument | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](ContentTrackingTypes.md#contenttrackingtargettype) |  |
| `targetID` | `number` |  |
| `includeHyperlinks` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `objectiveText` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTitle

**Versions:** Forever, Retail `[FR---]`

```lua
title = C_ContentTracking.GetTitle(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTrackablesOnMap

**Versions:** Forever, Retail `[FR---]`

```lua
result, trackableMapInfos = C_ContentTracking.GetTrackablesOnMap(trackableType, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](ContentTrackingTypes.md#contenttrackingresult) |  |
| `trackableMapInfos` | [`ContentTrackingMapInfo[]`](ContentTrackingTypes.md#contenttrackingmapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetTrackedIDs

**Versions:** Forever, Retail `[FR---]`

```lua
entryIDs = C_ContentTracking.GetTrackedIDs(trackableType)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |

| Return | Type | Notes |
|---|---|---|
| `entryIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetVendorTrackingInfo

**Versions:** Forever, Retail `[FR---]`

```lua
vendorTrackingInfo = C_ContentTracking.GetVendorTrackingInfo(collectableEntryID)
```

| Argument | Type | Notes |
|---|---|---|
| `collectableEntryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `vendorTrackingInfo` | [`VendorTrackingInfo`](ContentTrackingTypes.md#vendortrackinginfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.GetWaypointText

**Versions:** Forever, Retail `[FR---]`

```lua
waypointText = C_ContentTracking.GetWaypointText(trackableType, trackableID)
```

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `waypointText` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsNavigable

**Versions:** Forever, Retail `[FR---]`

```lua
result, isNavigable = C_ContentTracking.IsNavigable(trackableType, trackableID)
```

> If successful, returns if the trackable is either on your current map, or if we're able to determine a route to that map from your location via waypoints.

| Argument | Type | Notes |
|---|---|---|
| `trackableType` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `trackableID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ContentTrackingResult`](ContentTrackingTypes.md#contenttrackingresult) |  |
| `isNavigable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsTrackable

**Versions:** Forever, Retail `[FR---]`

```lua
isTrackable = C_ContentTracking.IsTrackable(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTrackable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.IsTracking

**Versions:** Forever, Retail `[FR---]`

```lua
isTracking = C_ContentTracking.IsTracking(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTracking` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.StartTracking

**Versions:** Forever, Retail `[FR---]`

```lua
error = C_ContentTracking.StartTracking(type, id)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `error` | [`ContentTrackingError?`](ContentTrackingTypes.md#contenttrackingerror) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.StopTracking

**Versions:** Forever, Retail `[FR---]`

```lua
C_ContentTracking.StopTracking(type, id, stopType)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |
| `stopType` | [`ContentTrackingStopType`](ContentTrackingTypes.md#contenttrackingstoptype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContentTracking.ToggleTracking

**Versions:** Forever, Retail `[FR---]`

```lua
error = C_ContentTracking.ToggleTracking(type, id, stopType)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |
| `stopType` | [`ContentTrackingStopType`](ContentTrackingTypes.md#contenttrackingstoptype) |  |

| Return | Type | Notes |
|---|---|---|
| `error` | [`ContentTrackingError?`](ContentTrackingTypes.md#contenttrackingerror) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CONTENT_TRACKING_IS_ENABLED_UPDATE](#content_tracking_is_enabled_update) | ✓ | ✓ | · | · | · |
| [CONTENT_TRACKING_LIST_UPDATE](#content_tracking_list_update) | ✓ | ✓ | · | · | · |
| [CONTENT_TRACKING_UPDATE](#content_tracking_update) | ✓ | ✓ | · | · | · |
| [TRACKABLE_INFO_UPDATE](#trackable_info_update) | ✓ | ✓ | · | · | · |
| [TRACKING_TARGET_INFO_UPDATE](#tracking_target_info_update) | ✓ | ✓ | · | · | · |

### CONTENT_TRACKING_IS_ENABLED_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

Flags: `SynchronousEvent`

### CONTENT_TRACKING_LIST_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CONTENT_TRACKING_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |
| `isTracked` | `bool` |  |

Flags: `SynchronousEvent`

### TRACKABLE_INFO_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `type` | [`ContentTrackingType`](ContentTrackingTypes.md#contenttrackingtype) |  |
| `id` | `number` |  |

Flags: `SynchronousEvent`

### TRACKING_TARGET_INFO_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `targetType` | [`ContentTrackingTargetType`](ContentTrackingTypes.md#contenttrackingtargettype) |  |
| `targetID` | `number` |  |

Flags: `SynchronousEvent`
