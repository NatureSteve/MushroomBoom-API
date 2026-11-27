# HousingUIShared

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** HousingUIShared
- **Source file(s):** `HousingUISharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### HouseInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `plotID` | `number` |  |
| `houseName` | `string?` |  |
| `ownerName` | `string?` |  |
| `plotCost` | `number?` |  |
| `neighborhoodName` | `string?` |  |
| `moveOutTime` | `time_t?` |  |
| `plotReserved` | `bool?` |  |
| `neighborhoodGUID` | `WOWGUID?` |  |
| `houseGUID` | `WOWGUID?` |  |

### HouseLevelFavor

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `houseGUID` | `WOWGUID?` |  |
| `houseLevel` | `number` |  |
| `houseFavor` | `number` |  |

### HouseLevelInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `level` | `number` | This specific house's current level, determined/increasesd by earning house xp |
| `interiorDecorPlacementBudget` | `number` | Current max decor placement budget for inside the house; Can be increased via house level |
| `exteriorDecorPlacementBudget` | `number` | Current max decor placement budget for the house exterior/in the house's plot; Can be increased via house level |
| `roomPlacementBudget` | `number` | Current max room placement budget for the house; Can be increased via house level |
| `exteriorFixtureBudget` | `number` |  |

### HouseLevelReward

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `type` | [`HouseLevelRewardType`](#houselevelrewardtype) |  |
| `asset` | `ModelAsset?` |  |
| `iconTexture` | `FileAsset?` |  |
| `iconAtlas` | `textureAtlas?` |  |
| `objectName` | `string?` |  |
| `tooltipText` | `string?` |  |
| `valueType` | [`HouseLevelRewardValueType?`](#houselevelrewardvaluetype) |  |
| `oldValue` | `number?` |  |
| `newValue` | `number?` |  |

### HouseLevelRewardType

Lua: `Enum.HouseLevelRewardType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Value` | 0 |
| `Object` | 1 |

### HouseLevelRewardValueType

Lua: `Enum.HouseLevelRewardValueType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `ExteriorDecor` | 0 |
| `InteriorDecor` | 1 |
| `Rooms` | 2 |
| `Fixtures` | 3 |

### HouseOwnerCharacterInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `characterName` | `string` |  |
| `classID` | `number` |  |
| `error` | [`HouseOwnerError`](PlayerHousingConstants.md#houseownererror) |  |
| `playerGUID` | `WOWGUID` |  |

### HouseVisitType

Lua: `Enum.HouseVisitType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Unknown` | 0 |
| `Friend` | 1 |
| `Guild` | 2 |
| `Party` | 3 |

### HouseholdMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `characterName` | `string` |  |
| `classID` | `number` |  |

### NeighborhoodInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `neighborhoodType` | `NeighborhoodType` |  |
| `neighborhoodOwnerType` | `NeighborhoodOwnerType` | default `None` |
| `neighborhoodName` | `string` |  |
| `neighborhoodGUID` | `WOWGUID` |  |
| `ownerGUID` | `WOWGUID` |  |
| `suggestionReason` | [`HouseFinderSuggestionReason?`](PlayerHousingConstants.md#housefindersuggestionreason) |  |
| `ownerName` | `string?` |  |
| `locationName` | `string?` |  |

### NeighborhoodPlotMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapPosition` | `vector2 (Vector2DMixin)` |  |
| `plotDataID` | `number` |  |
| `plotID` | `number` |  |
| `ownerType` | [`HousingPlotOwnerType`](PlayerHousingConstants.md#housingplotownertype) | default `None` |
| `plotCost` | `number?` |  |
| `ownerName` | `string?` |  |

### NeighborhoodRosterMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |
| `residentName` | `string` |  |
| `residentType` | `ResidentType` |  |
| `isOnline` | `bool` |  |
| `plotID` | `number` |  |
| `subdivision` | `number?` |  |

### NeighborhoodRosterMemberUpdateInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `playerGUID` | `WOWGUID` |  |
| `residentType` | `ResidentType` |  |
| `isOnline` | `bool` |  |
