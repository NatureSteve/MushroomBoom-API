# CraftingOrderUIShared

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CraftingOrderUIShared
- **Source file(s):** `CraftingOrderUISharedDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CraftingOrderBucketInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `spellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |
| `tipAmountAvg` | `WOWMONEY` |  |
| `tipAmountMax` | `WOWMONEY` |  |
| `numAvailable` | `number` |  |

### CraftingOrderClaimsRemainingInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `claimsRemaining` | `number` | default `0` |
| `secondsToRecharge` | `number?` |  |

### CraftingOrderCustomerCategory

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `categoryName` | `string` |  |
| `categoryID` | `number` |  |
| `uiSortOrder` | `number` |  |
| `primaryCategorySortOrder` | `number?` |  |
| `secondaryCategorySortOrder` | `number?` |  |
| `type` | [`CraftingOrderCustomerCategoryType`](CraftingOrderUIConstants.md#craftingordercustomercategorytype) |  |

### CraftingOrderCustomerCategoryFilters

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `primaryCategoryID` | `number?` |  |
| `secondaryCategoryID` | `number?` |  |
| `tertiaryCategoryID` | `number?` |  |

### CraftingOrderCustomerOptionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `professionID` | `number` |  |
| `skillUpSkillLineID` | `number` |  |
| `spellID` | `number` |  |
| `itemID` | `number` |  |
| `itemName` | `string` |  |
| `primaryCategoryID` | `number` |  |
| `iLvlMin` | `number` |  |
| `iLvlMax` | `number?` |  |
| `canUse` | `bool` |  |
| `bindOnPickup` | `bool` |  |
| `qualityIlvlBonuses` | `number[]?` |  |
| `craftingQualityIDs` | `number[]?` |  |
| `quality` | [`ItemQuality?`](ItemQualities.md#itemquality) |  |
| `slots` | `number?` |  |
| `level` | `number?` |  |
| `skill` | `number?` |  |
| `secondaryCategoryID` | `number?` |  |
| `tertiaryCategoryID` | `number?` |  |
| `expansionID` | `number?` |  |

### CraftingOrderCustomerSearchParams

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `categoryFilters` | [`CraftingOrderCustomerCategoryFilters`](#craftingordercustomercategoryfilters) |  |
| `searchText` | `string?` |  |
| `minLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `uncollectedOnly` | `bool` |  |
| `usableOnly` | `bool` |  |
| `upgradesOnly` | `bool` |  |
| `currentExpansionOnly` | `bool` |  |
| `includePoor` | `bool` |  |
| `includeCommon` | `bool` |  |
| `includeUncommon` | `bool` |  |
| `includeRare` | `bool` |  |
| `includeEpic` | `bool` |  |
| `includeLegendary` | `bool` |  |
| `includeArtifact` | `bool` |  |
| `isFavoritesSearch` | `bool` |  |

### CraftingOrderCustomerSearchResults

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `options` | [`CraftingOrderCustomerOptionInfo[]`](#craftingordercustomeroptioninfo) |  |
| `extraColumnType` | [`AuctionHouseExtraColumn?`](AuctionHouseEnums.md#auctionhouseextracolumn) |  |

### CraftingOrderInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `itemID` | `number` |  |
| `spellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |
| `orderType` | [`CraftingOrderType`](ProfessionConstants.md#craftingordertype) |  |
| `orderState` | [`CraftingOrderState`](ProfessionConstants.md#craftingorderstate) |  |
| `expirationTime` | `time_t` |  |
| `claimEndTime` | `time_t` |  |
| `minQuality` | `number` |  |
| `tipAmount` | `WOWMONEY` |  |
| `consortiumCut` | `WOWMONEY` |  |
| `isRecraft` | `bool` |  |
| `isFulfillable` | `bool` |  |
| `reagentState` | [`CraftingOrderReagentsType`](CraftingOrderUIConstants.md#craftingorderreagentstype) |  |
| `customerGuid` | `WOWGUID?` |  |
| `customerName` | `string?` |  |
| `crafterGuid` | `WOWGUID?` |  |
| `crafterName` | `string?` |  |
| `npcCustomerCreatureID` | `number?` |  |
| `customerNotes` | `string` |  |
| `reagents` | [`CraftingOrderReagentInfo[]`](#craftingorderreagentinfo) |  |
| `outputItemHyperlink` | `string?` |  |
| `outputItemGUID` | `WOWGUID?` |  |
| `recraftItemHyperlink` | `string?` |  |
| `npcOrderRewards` | [`CraftingOrderRewardInfo[]`](#craftingorderrewardinfo) |  |
| `npcCraftingOrderSetID` | `number` |  |
| `npcTreasureID` | `number` |  |

### CraftingOrderMailInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `reason` | [`RcoCloseReason`](ProfessionConstants.md#rcoclosereason) |  |
| `recipeName` | `string` |  |
| `commissionPaid` | `WOWMONEY?` |  |
| `crafterNote` | `string?` |  |
| `crafterGUID` | `WOWGUID?` |  |
| `crafterName` | `string?` |  |
| `customerGUID` | `WOWGUID?` |  |
| `customerName` | `string?` |  |

### CraftingOrderPersonalOrdersInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |
| `numPersonalOrders` | `number` |  |
| `professionName` | `cstring` |  |

### CraftingOrderReagentInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `reagentInfo` | [`CraftingReagentInfo`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `slotIndex` | `luaIndex` |  |
| `source` | [`CraftingOrderReagentSource`](ProfessionConstants.md#craftingorderreagentsource) |  |
| `isBasicReagent` | `bool` |  |

### CraftingOrderRequestCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(result: CraftingOrderResult, orderType: CraftingOrderType, displayBuckets: bool, expectMoreRows: bool, offset: number, isSorted: bool)
```

### CraftingOrderRequestMyOrdersCallback

*CallbackType* · **Versions:** Forever, Retail `[FR---]`

```lua
function(result: CraftingOrderResult, expectMoreRows: bool, offset: number, isSorted: bool)
```

### CraftingOrderRewardInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `itemLink` | `string?` |  |
| `currencyType` | `number?` |  |
| `count` | `number` |  |

### CraftingOrderSortInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `sortType` | [`CraftingOrderSortType`](ProfessionConstants.md#craftingordersorttype) |  |
| `reversed` | `bool` |  |

### NewCraftingOrderInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `orderType` | [`CraftingOrderType`](ProfessionConstants.md#craftingordertype) |  |
| `orderDuration` | [`CraftingOrderDuration`](ProfessionConstants.md#craftingorderduration) |  |
| `tipAmount` | `WOWMONEY` |  |
| `customerNotes` | `string` |  |
| `reagentInfos` | [`RegularReagentInfo[]`](TradeSkillUITypes.md#regularreagentinfo) |  |
| `craftingReagentItems` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `minCraftingQualityID` | `number?` |  |
| `orderTarget` | `string?` |  |
| `recraftItem` | `WOWGUID?` |  |
