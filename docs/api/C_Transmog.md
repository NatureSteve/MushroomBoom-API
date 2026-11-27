# C_Transmog

- **Present in:** all flavors
- **Namespace:** `C_Transmog` (functions are called as `C_Transmog.Name(...)`)
- **Blizzard system name(s):** Transmogrify
- **Source file(s):** `TransmogDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanHaveSecondaryAppearanceForSlotID](#c_transmogcanhavesecondaryappearanceforslotid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ExtractTransmogIDList](#c_transmogextracttransmogidlist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllSetAppearancesByID](#c_transmoggetallsetappearancesbyid) | ✓ | ✓ | · | · | · |
| [GetItemIDForSource](#c_transmoggetitemidforsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSlotForInventoryType](#c_transmoggetslotforinventorytype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSlotVisualInfo](#c_transmoggetslotvisualinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAtTransmogNPC](#c_transmogisattransmognpc) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Transmog.CanHaveSecondaryAppearanceForSlotID

**Versions:** all flavors `[FRETM]`

```lua
canHaveSecondaryAppearance = C_Transmog.CanHaveSecondaryAppearanceForSlotID(slotID)
```

| Argument | Type | Notes |
|---|---|---|
| `slotID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `canHaveSecondaryAppearance` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.ExtractTransmogIDList

**Versions:** all flavors `[FRETM]`

```lua
transmogIDList = C_Transmog.ExtractTransmogIDList(input)
```

| Argument | Type | Notes |
|---|---|---|
| `input` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `transmogIDList` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetAllSetAppearancesByID

**Versions:** Forever, Retail `[FR---]`

```lua
setItems = C_Transmog.GetAllSetAppearancesByID(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `setItems` | [`TransmogSetItemInfo[]?`](#transmogsetiteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetItemIDForSource

**Versions:** all flavors `[FRETM]`

```lua
itemID = C_Transmog.GetItemIDForSource(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetSlotForInventoryType

**Versions:** all flavors `[FRETM]`

```lua
slot = C_Transmog.GetSlotForInventoryType(inventoryType)
```

| Argument | Type | Notes |
|---|---|---|
| `inventoryType` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Transmog.GetSlotVisualInfo

**Versions:** all flavors `[FRETM]`

```lua
slotVisualInfo = C_Transmog.GetSlotVisualInfo(transmogLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `slotVisualInfo` | [`TransmogSlotVisualInfo`](#transmogslotvisualinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Transmog.IsAtTransmogNPC

**Versions:** all flavors `[FRETM]`

```lua
isAtNPC = C_Transmog.IsAtTransmogNPC()
```

| Return | Type | Notes |
|---|---|---|
| `isAtNPC` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [TRANSMOGRIFY_CLOSE](#transmogrify_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOGRIFY_ITEM_UPDATE](#transmogrify_item_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOGRIFY_OPEN](#transmogrify_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOGRIFY_SUCCESS](#transmogrify_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOGRIFY_UPDATE](#transmogrify_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_CAMERA_UPDATE](#transmog_collection_camera_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE](#transmog_collection_item_favorite_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_ITEM_UPDATE](#transmog_collection_item_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_SOURCE_ADDED](#transmog_collection_source_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_SOURCE_REMOVED](#transmog_collection_source_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COLLECTION_UPDATED](#transmog_collection_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED](#transmog_cosmetic_collection_source_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_SEARCH_UPDATED](#transmog_search_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_SETS_UPDATE_FAVORITE](#transmog_sets_update_favorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRANSMOG_SOURCE_COLLECTABILITY_UPDATE](#transmog_source_collectability_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### TRANSMOGRIFY_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOGRIFY_ITEM_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRANSMOGRIFY_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOGRIFY_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)` |  |

Flags: `SynchronousEvent`

### TRANSMOGRIFY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)?` |  |
| `action` | `cstring?` |  |

Flags: `SynchronousEvent`

### TRANSMOG_COLLECTION_CAMERA_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOG_COLLECTION_ITEM_FAVORITE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SynchronousEvent`

### TRANSMOG_COLLECTION_ITEM_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRANSMOG_COLLECTION_SOURCE_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent`

### TRANSMOG_COLLECTION_SOURCE_REMOVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent`

### TRANSMOG_COLLECTION_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `collectionIndex` | `luaIndex?` |  |
| `modID` | `number?` |  |
| `itemAppearanceID` | `number?` |  |
| `reason` | `cstring?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### TRANSMOG_COSMETIC_COLLECTION_SOURCE_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

Flags: `SynchronousEvent`

### TRANSMOG_SEARCH_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |
| `collectionType` | [`TransmogCollectionType?`](TransmogShared.md#transmogcollectiontype) |  |

Flags: `SynchronousEvent`

### TRANSMOG_SETS_UPDATE_FAVORITE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRANSMOG_SOURCE_COLLECTABILITY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |
| `collectable` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### TransmogApplyWarningInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemLink` | `string` |  |
| `text` | `string` |  |

### TransmogPendingType

Lua: `Enum.TransmogPendingType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Apply` | 0 |
| `Revert` | 1 |
| `ToggleOn` | 2 |
| `ToggleOff` | 3 |

### TransmogSetItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `invSlot` | `number` |  |
| `invType` | `string` |  |

### TransmogSlotInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isTransmogrified` | `bool` |  |
| `hasPending` | `bool` |  |
| `isPendingCollected` | `bool` |  |
| `canTransmogrify` | `bool` |  |
| `cannotTransmogrifyReason` | `number` |  |
| `hasUndo` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `texture` | `fileID?` |  |

### TransmogSlotVisualInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `baseSourceID` | `number` |  |
| `baseVisualID` | `number` |  |
| `appliedSourceID` | `number` |  |
| `appliedVisualID` | `number` |  |
| `pendingSourceID` | `number` |  |
| `pendingVisualID` | `number` |  |
| `hasUndo` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `itemSubclass` | `number` |  |
