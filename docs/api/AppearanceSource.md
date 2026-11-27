# AppearanceSource

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** AppearanceSource
- **Source file(s):** `AppearanceSourceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AppearanceSourceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `sourceID` | `number` |  |
| `isCollected` | `bool` |  |
| `itemID` | `number` |  |
| `itemModID` | `number` |  |
| `invType` | `luaIndex` | default `0` |
| `categoryID` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) | default `None` |
| `playerCanCollect` | `bool` |  |
| `isValidSourceForPlayer` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `inventorySlot` | `number?` |  |
| `sourceType` | `luaIndex?` |  |
| `name` | `string?` |  |
| `quality` | `number?` |  |
| `useError` | `string?` |  |
| `useErrorType` | [`TransmogUseErrorType?`](TransmogShared.md#transmoguseerrortype) |  |
| `meetsTransmogPlayerCondition` | `bool?` |  |
| `isHideVisual` | `bool?` |  |
| `isValidForEquippedItem` | `bool?` |  |

**In Retail, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `sourceID` | `number` |  |
| `isCollected` | `bool` |  |
| `itemID` | `number` |  |
| `itemModID` | `number` |  |
| `invType` | `luaIndex` | default `0` |
| `categoryID` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) | default `None` |
| `playerCanCollect` | `bool` |  |
| `isValidSourceForPlayer` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `inventorySlot` | `number?` |  |
| `sourceType` | `luaIndex?` |  |
| `name` | `string?` |  |
| `quality` | `number?` |  |
| `useError` | `string?` |  |
| `useErrorType` | [`TransmogUseErrorType?`](TransmogShared.md#transmoguseerrortype) |  |
| `meetsTransmogPlayerCondition` | `bool?` |  |
| `isHideVisual` | `bool?` |  |
