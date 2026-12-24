# C_AuctionHouse

- **Present in:** all flavors
- **Namespace:** `C_AuctionHouse` (functions are called as `C_AuctionHouse.Name(...)`)
- **Blizzard system name(s):** AuctionHouse
- **Source file(s):** `AuctionHouseDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CalculateCommodityDeposit](#c_auctionhousecalculatecommoditydeposit) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CalculateItemDeposit](#c_auctionhousecalculateitemdeposit) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CanCancelAuction](#c_auctionhousecancancelauction) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CancelAuction](#c_auctionhousecancelauction) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CancelCommoditiesPurchase](#c_auctionhousecancelcommoditiespurchase) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CancelSell](#c_auctionhousecancelsell) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [CloseAuctionHouse](#c_auctionhousecloseauctionhouse) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [ConfirmCommoditiesPurchase](#c_auctionhouseconfirmcommoditiespurchase) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [ConfirmPostCommodity](#c_auctionhouseconfirmpostcommodity) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [ConfirmPostItem](#c_auctionhouseconfirmpostitem) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [FavoritesAreAvailable](#c_auctionhousefavoritesareavailable) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetAuctionInfoByID](#c_auctionhousegetauctioninfobyid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetAuctionItemSubClasses](#c_auctionhousegetauctionitemsubclasses) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetAvailablePostCount](#c_auctionhousegetavailablepostcount) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetBidInfo](#c_auctionhousegetbidinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetBidType](#c_auctionhousegetbidtype) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetBids](#c_auctionhousegetbids) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetBrowseResults](#c_auctionhousegetbrowseresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetCancelCost](#c_auctionhousegetcancelcost) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetCommoditySearchResultInfo](#c_auctionhousegetcommoditysearchresultinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetCommoditySearchResultsQuantity](#c_auctionhousegetcommoditysearchresultsquantity) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetExtraBrowseInfo](#c_auctionhousegetextrabrowseinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetFilterGroups](#c_auctionhousegetfiltergroups) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemCommodityStatus](#c_auctionhousegetitemcommoditystatus) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemKeyFromItem](#c_auctionhousegetitemkeyfromitem) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemKeyInfo](#c_auctionhousegetitemkeyinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemKeyRequiredLevel](#c_auctionhousegetitemkeyrequiredlevel) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemKeySampleLink](#c_auctionhousegetitemkeysamplelink) | ✓ | ✓ | · | · | · |
| [GetItemSearchResultInfo](#c_auctionhousegetitemsearchresultinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetItemSearchResultsQuantity](#c_auctionhousegetitemsearchresultsquantity) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxBidItemBid](#c_auctionhousegetmaxbiditembid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxBidItemBuyout](#c_auctionhousegetmaxbiditembuyout) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxCommoditySearchResultPrice](#c_auctionhousegetmaxcommoditysearchresultprice) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxItemSearchResultBid](#c_auctionhousegetmaxitemsearchresultbid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxItemSearchResultBuyout](#c_auctionhousegetmaxitemsearchresultbuyout) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxOwnedAuctionBid](#c_auctionhousegetmaxownedauctionbid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetMaxOwnedAuctionBuyout](#c_auctionhousegetmaxownedauctionbuyout) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumBidTypes](#c_auctionhousegetnumbidtypes) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumBids](#c_auctionhousegetnumbids) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumCommoditySearchResults](#c_auctionhousegetnumcommoditysearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumItemSearchResults](#c_auctionhousegetnumitemsearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumOwnedAuctionTypes](#c_auctionhousegetnumownedauctiontypes) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumOwnedAuctions](#c_auctionhousegetnumownedauctions) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetNumReplicateItems](#c_auctionhousegetnumreplicateitems) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetOwnedAuctionInfo](#c_auctionhousegetownedauctioninfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetOwnedAuctionType](#c_auctionhousegetownedauctiontype) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetOwnedAuctions](#c_auctionhousegetownedauctions) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetQuoteDurationRemaining](#c_auctionhousegetquotedurationremaining) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetReplicateItemBattlePetInfo](#c_auctionhousegetreplicateitembattlepetinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetReplicateItemInfo](#c_auctionhousegetreplicateiteminfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetReplicateItemLink](#c_auctionhousegetreplicateitemlink) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetReplicateItemTimeLeft](#c_auctionhousegetreplicateitemtimeleft) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [GetTimeLeftBandInfo](#c_auctionhousegettimeleftbandinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFavorites](#c_auctionhousehasfavorites) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFullBidResults](#c_auctionhousehasfullbidresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFullBrowseResults](#c_auctionhousehasfullbrowseresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFullCommoditySearchResults](#c_auctionhousehasfullcommoditysearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFullItemSearchResults](#c_auctionhousehasfullitemsearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasFullOwnedAuctionResults](#c_auctionhousehasfullownedauctionresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasMaxFavorites](#c_auctionhousehasmaxfavorites) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [HasSearchResults](#c_auctionhousehassearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [IsFavoriteItem](#c_auctionhouseisfavoriteitem) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [IsSellItemValid](#c_auctionhouseissellitemvalid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [IsThrottledMessageSystemReady](#c_auctionhouseisthrottledmessagesystemready) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [MakeItemKey](#c_auctionhousemakeitemkey) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [PlaceBid](#c_auctionhouseplacebid) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [PostCommodity](#c_auctionhousepostcommodity) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [PostItem](#c_auctionhousepostitem) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [QueryBids](#c_auctionhousequerybids) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [QueryOwnedAuctions](#c_auctionhousequeryownedauctions) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RefreshCommoditySearchResults](#c_auctionhouserefreshcommoditysearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RefreshItemSearchResults](#c_auctionhouserefreshitemsearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [ReplicateItems](#c_auctionhousereplicateitems) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RequestMoreBrowseResults](#c_auctionhouserequestmorebrowseresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RequestMoreCommoditySearchResults](#c_auctionhouserequestmorecommoditysearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RequestMoreItemSearchResults](#c_auctionhouserequestmoreitemsearchresults) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [RequestOwnedAuctionBidderInfo](#c_auctionhouserequestownedauctionbidderinfo) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SearchForFavorites](#c_auctionhousesearchforfavorites) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SearchForItemKeys](#c_auctionhousesearchforitemkeys) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SendBrowseQuery](#c_auctionhousesendbrowsequery) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SendSearchQuery](#c_auctionhousesendsearchquery) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SendSellSearchQuery](#c_auctionhousesendsellsearchquery) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SetFavoriteItem](#c_auctionhousesetfavoriteitem) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [ShouldAutoPopulatePrice](#c_auctionhouseshouldautopopulateprice) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [StartCommoditiesPurchase](#c_auctionhousestartcommoditiespurchase) | ✓ | ✓ | ◦ | ◦ | ✓ |
| [SupportsCopperValues](#c_auctionhousesupportscoppervalues) | ✓ | ✓ | ◦ | ◦ | ✓ |

### C_AuctionHouse.CalculateCommodityDeposit

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
depositCost = C_AuctionHouse.CalculateCommodityDeposit(itemID, duration, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `depositCost` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CalculateItemDeposit

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
depositCost = C_AuctionHouse.CalculateItemDeposit(item, duration, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `depositCost` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CanCancelAuction

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
canCancelAuction = C_AuctionHouse.CanCancelAuction(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canCancelAuction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.CancelAuction

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.CancelAuction(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.CancelCommoditiesPurchase

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.CancelCommoditiesPurchase()
```

### C_AuctionHouse.CancelSell

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.CancelSell()
```

### C_AuctionHouse.CloseAuctionHouse

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.CloseAuctionHouse()
```

### C_AuctionHouse.ConfirmCommoditiesPurchase

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.ConfirmCommoditiesPurchase(itemID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ConfirmPostCommodity

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.ConfirmPostCommodity(item, duration, quantity, unitPrice)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.ConfirmPostItem

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.ConfirmPostItem(item, duration, quantity, bid?, buyout?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `bid` | `BigUInteger?` |  |
| `buyout` | `BigUInteger?` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.FavoritesAreAvailable

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
favoritesAreAvailable = C_AuctionHouse.FavoritesAreAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `favoritesAreAvailable` | `bool` |  |

### C_AuctionHouse.GetAuctionInfoByID

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
priceInfo = C_AuctionHouse.GetAuctionInfoByID(auctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `priceInfo` | [`AuctionInfo?`](#auctioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetAuctionItemSubClasses

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
subClasses = C_AuctionHouse.GetAuctionItemSubClasses(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `subClasses` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetAvailablePostCount

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
listCount = C_AuctionHouse.GetAvailablePostCount(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `listCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBidInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
bid = C_AuctionHouse.GetBidInfo(bidIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bidIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `bid` | [`BidInfo?`](#bidinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBidType

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
typeItemKey = C_AuctionHouse.GetBidType(bidTypeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bidTypeIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `typeItemKey` | [`ItemKey?`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetBids

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
bids = C_AuctionHouse.GetBids()
```

| Return | Type | Notes |
|---|---|---|
| `bids` | [`BidInfo[]`](#bidinfo) |  |

### C_AuctionHouse.GetBrowseResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
browseResults = C_AuctionHouse.GetBrowseResults()
```

| Return | Type | Notes |
|---|---|---|
| `browseResults` | [`BrowseResultInfo[]`](#browseresultinfo) |  |

### C_AuctionHouse.GetCancelCost

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
cancelCost = C_AuctionHouse.GetCancelCost(ownedAuctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `cancelCost` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetCommoditySearchResultInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
result = C_AuctionHouse.GetCommoditySearchResultInfo(itemID, commoditySearchResultIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `commoditySearchResultIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`CommoditySearchResultInfo?`](#commoditysearchresultinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetCommoditySearchResultsQuantity

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
totalQuantity = C_AuctionHouse.GetCommoditySearchResultsQuantity(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `totalQuantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetExtraBrowseInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
extraInfo = C_AuctionHouse.GetExtraBrowseInfo(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `extraInfo` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetFilterGroups

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
filterGroups = C_AuctionHouse.GetFilterGroups()
```

| Return | Type | Notes |
|---|---|---|
| `filterGroups` | [`AuctionHouseFilterGroup[]`](#auctionhousefiltergroup) |  |

### C_AuctionHouse.GetItemCommodityStatus

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
isCommodity = C_AuctionHouse.GetItemCommodityStatus(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isCommodity` | [`ItemCommodityStatus`](#itemcommoditystatus) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyFromItem

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
itemKey = C_AuctionHouse.GetItemKeyFromItem(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
itemKeyInfo = C_AuctionHouse.GetItemKeyInfo(itemKey, restrictQualityToFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `restrictQualityToFilter` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `itemKeyInfo` | [`ItemKeyInfo?`](#itemkeyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeyRequiredLevel

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
requiredLevel = C_AuctionHouse.GetItemKeyRequiredLevel(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `requiredLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemKeySampleLink

**Versions:** Forever, Retail `[FR---]`

```lua
sampleItemLink = C_AuctionHouse.GetItemKeySampleLink(itemKey)
```

> Returns a link for an item in this key's results with player-applied enchants, gems and reforges stripped

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `sampleItemLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemSearchResultInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
result = C_AuctionHouse.GetItemSearchResultInfo(itemKey, itemSearchResultIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemSearchResultIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ItemSearchResultInfo?`](#itemsearchresultinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetItemSearchResultsQuantity

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
totalQuantity = C_AuctionHouse.GetItemSearchResultsQuantity(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `totalQuantity` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxBidItemBid

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBid = C_AuctionHouse.GetMaxBidItemBid()
```

| Return | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger?` |  |

### C_AuctionHouse.GetMaxBidItemBuyout

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBuyout = C_AuctionHouse.GetMaxBidItemBuyout()
```

| Return | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger?` |  |

### C_AuctionHouse.GetMaxCommoditySearchResultPrice

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxUnitPrice = C_AuctionHouse.GetMaxCommoditySearchResultPrice(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `maxUnitPrice` | `BigUInteger?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxItemSearchResultBid

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBid = C_AuctionHouse.GetMaxItemSearchResultBid(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxItemSearchResultBuyout

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBuyout = C_AuctionHouse.GetMaxItemSearchResultBuyout(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetMaxOwnedAuctionBid

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBid = C_AuctionHouse.GetMaxOwnedAuctionBid()
```

| Return | Type | Notes |
|---|---|---|
| `maxBid` | `BigUInteger?` |  |

### C_AuctionHouse.GetMaxOwnedAuctionBuyout

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
maxBuyout = C_AuctionHouse.GetMaxOwnedAuctionBuyout()
```

| Return | Type | Notes |
|---|---|---|
| `maxBuyout` | `BigUInteger?` |  |

### C_AuctionHouse.GetNumBidTypes

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numBidTypes = C_AuctionHouse.GetNumBidTypes()
```

| Return | Type | Notes |
|---|---|---|
| `numBidTypes` | `number` |  |

### C_AuctionHouse.GetNumBids

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numBids = C_AuctionHouse.GetNumBids()
```

| Return | Type | Notes |
|---|---|---|
| `numBids` | `number` |  |

### C_AuctionHouse.GetNumCommoditySearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numSearchResults = C_AuctionHouse.GetNumCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `numSearchResults` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetNumItemSearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numItemSearchResults = C_AuctionHouse.GetNumItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `numItemSearchResults` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetNumOwnedAuctionTypes

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numOwnedAuctionTypes = C_AuctionHouse.GetNumOwnedAuctionTypes()
```

| Return | Type | Notes |
|---|---|---|
| `numOwnedAuctionTypes` | `number` |  |

### C_AuctionHouse.GetNumOwnedAuctions

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numOwnedAuctions = C_AuctionHouse.GetNumOwnedAuctions()
```

| Return | Type | Notes |
|---|---|---|
| `numOwnedAuctions` | `number` |  |

### C_AuctionHouse.GetNumReplicateItems

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
numReplicateItems = C_AuctionHouse.GetNumReplicateItems()
```

| Return | Type | Notes |
|---|---|---|
| `numReplicateItems` | `number` |  |

### C_AuctionHouse.GetOwnedAuctionInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
ownedAuction = C_AuctionHouse.GetOwnedAuctionInfo(ownedAuctionIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `ownedAuction` | [`OwnedAuctionInfo?`](#ownedauctioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetOwnedAuctionType

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
typeItemKey = C_AuctionHouse.GetOwnedAuctionType(ownedAuctionTypeIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `ownedAuctionTypeIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `typeItemKey` | [`ItemKey?`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetOwnedAuctions

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
ownedAuctions = C_AuctionHouse.GetOwnedAuctions()
```

| Return | Type | Notes |
|---|---|---|
| `ownedAuctions` | [`OwnedAuctionInfo[]`](#ownedauctioninfo) |  |

### C_AuctionHouse.GetQuoteDurationRemaining

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
quoteDurationSeconds = C_AuctionHouse.GetQuoteDurationRemaining()
```

| Return | Type | Notes |
|---|---|---|
| `quoteDurationSeconds` | `number` |  |

### C_AuctionHouse.GetReplicateItemBattlePetInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
creatureID, displayID = C_AuctionHouse.GetReplicateItemBattlePetInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `displayID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
name, texture, count, qualityID, usable, level, levelType, minBid, minIncrement, buyoutPrice, bidAmount, highBidder, bidderFullName, owner, ownerFullName, saleStatus, itemID, hasAllInfo = C_AuctionHouse.GetReplicateItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `texture` | `fileID?` |  |
| `count` | `number` |  |
| `qualityID` | `number` |  |
| `usable` | `bool?` |  |
| `level` | `number` |  |
| `levelType` | `string?` |  |
| `minBid` | `BigUInteger` |  |
| `minIncrement` | `BigUInteger` |  |
| `buyoutPrice` | `BigUInteger` |  |
| `bidAmount` | `BigUInteger` |  |
| `highBidder` | `string?` |  |
| `bidderFullName` | `string?` |  |
| `owner` | `string?` |  |
| `ownerFullName` | `string?` |  |
| `saleStatus` | `number` |  |
| `itemID` | `number` |  |
| `hasAllInfo` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemLink

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
itemLink = C_AuctionHouse.GetReplicateItemLink(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetReplicateItemTimeLeft

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
timeLeft = C_AuctionHouse.GetReplicateItemTimeLeft(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `timeLeft` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.GetTimeLeftBandInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
timeLeftMinSeconds, timeLeftMaxSeconds = C_AuctionHouse.GetTimeLeftBandInfo(timeLeftBand)
```

| Argument | Type | Notes |
|---|---|---|
| `timeLeftBand` | [`AuctionHouseTimeLeftBand`](AuctionHouseEnums.md#auctionhousetimeleftband) |  |

| Return | Type | Notes |
|---|---|---|
| `timeLeftMinSeconds` | `number` |  |
| `timeLeftMaxSeconds` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFavorites

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFavorites = C_AuctionHouse.HasFavorites()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_AuctionHouse.HasFullBidResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullBidResults = C_AuctionHouse.HasFullBidResults()
```

| Return | Type | Notes |
|---|---|---|
| `hasFullBidResults` | `bool` |  |

### C_AuctionHouse.HasFullBrowseResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullBrowseResults = C_AuctionHouse.HasFullBrowseResults()
```

| Return | Type | Notes |
|---|---|---|
| `hasFullBrowseResults` | `bool` |  |

### C_AuctionHouse.HasFullCommoditySearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullResults = C_AuctionHouse.HasFullCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFullItemSearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullResults = C_AuctionHouse.HasFullItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.HasFullOwnedAuctionResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullOwnedAuctionResults = C_AuctionHouse.HasFullOwnedAuctionResults()
```

| Return | Type | Notes |
|---|---|---|
| `hasFullOwnedAuctionResults` | `bool` |  |

### C_AuctionHouse.HasMaxFavorites

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasMaxFavorites = C_AuctionHouse.HasMaxFavorites()
```

| Return | Type | Notes |
|---|---|---|
| `hasMaxFavorites` | `bool` |  |

### C_AuctionHouse.HasSearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasSearchResults = C_AuctionHouse.HasSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `hasSearchResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsFavoriteItem

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
isFavorite = C_AuctionHouse.IsFavoriteItem(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsSellItemValid

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
valid = C_AuctionHouse.IsSellItemValid(item, displayError)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `displayError` | `bool` | default `True` |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.IsThrottledMessageSystemReady

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
canSendThrottledMessage = C_AuctionHouse.IsThrottledMessageSystemReady()
```

| Return | Type | Notes |
|---|---|---|
| `canSendThrottledMessage` | `bool` |  |

### C_AuctionHouse.MakeItemKey

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
itemKey = C_AuctionHouse.MakeItemKey(itemID, itemLevel, itemSuffix, battlePetSpeciesID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` | default `0` |
| `itemSuffix` | `number` | default `0` |
| `battlePetSpeciesID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.PlaceBid

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.PlaceBid(auctionID, bidAmount)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `bidAmount` | `BigUInteger` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.PostCommodity

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
needsConfirmation = C_AuctionHouse.PostCommodity(item, duration, quantity, unitPrice)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |

| Return | Type | Notes |
|---|---|---|
| `needsConfirmation` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.PostItem

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
needsConfirmation = C_AuctionHouse.PostItem(item, duration, quantity, bid?, buyout?)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |
| `duration` | `luaIndex` |  |
| `quantity` | `number` |  |
| `bid` | `BigUInteger?` |  |
| `buyout` | `BigUInteger?` |  |

| Return | Type | Notes |
|---|---|---|
| `needsConfirmation` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *blocked* when called by an addon without a click or key press.**

### C_AuctionHouse.QueryBids

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.QueryBids(sorts, auctionIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |
| `auctionIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.QueryOwnedAuctions

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.QueryOwnedAuctions(sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RefreshCommoditySearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.RefreshCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RefreshItemSearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.RefreshItemSearchResults(itemKey, minLevelFilter?, maxLevelFilter?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `minLevelFilter` | `number?` |  |
| `maxLevelFilter` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ReplicateItems

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.ReplicateItems()
```

> This function should be used in place of an 'allItem' QueryAuctionItems call to query the entire auction house.

### C_AuctionHouse.RequestMoreBrowseResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.RequestMoreBrowseResults()
```

### C_AuctionHouse.RequestMoreCommoditySearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullResults = C_AuctionHouse.RequestMoreCommoditySearchResults(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RequestMoreItemSearchResults

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
hasFullResults = C_AuctionHouse.RequestMoreItemSearchResults(itemKey)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

| Return | Type | Notes |
|---|---|---|
| `hasFullResults` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.RequestOwnedAuctionBidderInfo

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
bidderName = C_AuctionHouse.RequestOwnedAuctionBidderInfo(auctionID)
```

| Argument | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bidderName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SearchForFavorites

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SearchForFavorites(sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SearchForItemKeys

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SearchForItemKeys(itemKeys, sorts)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKeys` | [`ItemKey[]`](#itemkey) |  |
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendBrowseQuery

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SendBrowseQuery(query)
```

| Argument | Type | Notes |
|---|---|---|
| `query` | [`AuctionHouseBrowseQuery`](#auctionhousebrowsequery) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendSearchQuery

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SendSearchQuery(itemKey, sorts, separateOwnerItems, minLevelFilter, maxLevelFilter)
```

> Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |
| `separateOwnerItems` | `bool` |  |
| `minLevelFilter` | `number` | default `0` |
| `maxLevelFilter` | `number` | default `0` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SendSellSearchQuery

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SendSellSearchQuery(itemKey, sorts, separateOwnerItems)
```

> Search queries are restricted to 100 calls per minute. These should not be used to query the entire auction house. See ReplicateItems. ItemKey should have its iLVL and suffix cleared before calling.

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |
| `separateOwnerItems` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SetFavoriteItem

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.SetFavoriteItem(itemKey, setFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `setFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.ShouldAutoPopulatePrice

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
shouldAutoPopulatePrice = C_AuctionHouse.ShouldAutoPopulatePrice()
```

| Return | Type | Notes |
|---|---|---|
| `shouldAutoPopulatePrice` | `bool` |  |

### C_AuctionHouse.StartCommoditiesPurchase

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
C_AuctionHouse.StartCommoditiesPurchase(itemID, quantity)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_AuctionHouse.SupportsCopperValues

**Versions:** Forever, Retail, MoP (also listed in Blizzard's export for Era, TBC, but not found in that client's function dump, so treat it as unavailable there) `[FRetM]`

```lua
supportsCopperValues = C_AuctionHouse.SupportsCopperValues()
```

| Return | Type | Notes |
|---|---|---|
| `supportsCopperValues` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AUCTION_BIDDER_LIST_UPDATE](#auction_bidder_list_update) | · | · | ✓ | ✓ | ✓ |
| [AUCTION_CANCELED](#auction_canceled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_AUCTIONS_EXPIRED](#auction_house_auctions_expired) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_AUCTION_CREATED](#auction_house_auction_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_BROWSE_FAILURE](#auction_house_browse_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_BROWSE_RESULTS_ADDED](#auction_house_browse_results_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_BROWSE_RESULTS_UPDATED](#auction_house_browse_results_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_CLOSED](#auction_house_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_DISABLED](#auction_house_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_FAVORITES_UPDATED](#auction_house_favorites_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE](#auction_house_item_delivery_delay_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_NEW_BID_RECEIVED](#auction_house_new_bid_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_NEW_RESULTS_RECEIVED](#auction_house_new_results_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_POST_ERROR](#auction_house_post_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_POST_WARNING](#auction_house_post_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_PURCHASE_COMPLETED](#auction_house_purchase_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SCRIPT_DEPRECATED](#auction_house_script_deprecated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SHOW](#auction_house_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION](#auction_house_show_commodity_won_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SHOW_ERROR](#auction_house_show_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION](#auction_house_show_formatted_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_SHOW_NOTIFICATION](#auction_house_show_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED](#auction_house_throttled_message_dropped) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED](#auction_house_throttled_message_queued) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED](#auction_house_throttled_message_response_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_THROTTLED_MESSAGE_SENT](#auction_house_throttled_message_sent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_HOUSE_THROTTLED_SYSTEM_READY](#auction_house_throttled_system_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_ITEM_LIST_UPDATE](#auction_item_list_update) | · | · | ✓ | ✓ | ✓ |
| [AUCTION_MULTISELL_FAILURE](#auction_multisell_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_MULTISELL_START](#auction_multisell_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_MULTISELL_UPDATE](#auction_multisell_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AUCTION_OWNED_LIST_UPDATE](#auction_owned_list_update) | · | · | ✓ | ✓ | ✓ |
| [BIDS_UPDATED](#bids_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BID_ADDED](#bid_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_PRICE_UNAVAILABLE](#commodity_price_unavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_PRICE_UNAVAILABLE_SELF_FOUND](#commodity_price_unavailable_self_found) | · | ✓ | · | · | · |
| [COMMODITY_PRICE_UPDATED](#commodity_price_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_PURCHASED](#commodity_purchased) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_PURCHASE_FAILED](#commodity_purchase_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_PURCHASE_SUCCEEDED](#commodity_purchase_succeeded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_SEARCH_RESULTS_ADDED](#commodity_search_results_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_SEARCH_RESULTS_RECEIVED](#commodity_search_results_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [COMMODITY_SEARCH_RESULTS_UPDATED](#commodity_search_results_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EXTRA_BROWSE_INFO_RECEIVED](#extra_browse_info_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_KEY_ITEM_INFO_RECEIVED](#item_key_item_info_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_PURCHASED](#item_purchased) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_SEARCH_RESULTS_ADDED](#item_search_results_added) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_SEARCH_RESULTS_UPDATED](#item_search_results_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NEW_AUCTION_UPDATE](#new_auction_update) | · | · | ✓ | ✓ | ✓ |
| [OWNED_AUCTIONS_UPDATED](#owned_auctions_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OWNED_AUCTION_BIDDER_INFO_RECEIVED](#owned_auction_bidder_info_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REPLICATE_ITEM_LIST_UPDATE](#replicate_item_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AUCTION_BIDDER_LIST_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_CANCELED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_AUCTIONS_EXPIRED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_AUCTION_CREATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

> This signal is not used in the base UI but is included for AddOn ease-of-use.
Flags: `SynchronousEvent`

### AUCTION_HOUSE_BROWSE_FAILURE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_BROWSE_RESULTS_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `addedBrowseResults` | [`BrowseResultInfo[]`](#browseresultinfo) |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_BROWSE_RESULTS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_FAVORITES_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_ITEM_DELIVERY_DELAY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `purchasedItemDeliveryDelay` | `number` |  |
| `cancelledItemDeliveryDelay` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_NEW_BID_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_NEW_RESULTS_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey?`](#itemkey) |  |

> This signal is not used in the base UI but is included for AddOn ease-of-use. Payload is nil for browse queries.
Flags: `SynchronousEvent`

### AUCTION_HOUSE_POST_ERROR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_POST_WARNING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_PURCHASE_COMPLETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SCRIPT_DEPRECATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SHOW_COMMODITY_WON_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `commodityName` | `string` |  |
| `commodityQuantity` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SHOW_ERROR

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `error` | [`AuctionHouseError`](AuctionHouseEnums.md#auctionhouseerror) |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SHOW_FORMATTED_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `notification` | [`AuctionHouseNotification`](AuctionHouseEnums.md#auctionhousenotification) |  |
| `text` | `string` |  |
| `auctionID` | `number?` |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_SHOW_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `notification` | [`AuctionHouseNotification`](AuctionHouseEnums.md#auctionhousenotification) |  |

Flags: `SynchronousEvent`

### AUCTION_HOUSE_THROTTLED_MESSAGE_DROPPED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_THROTTLED_MESSAGE_QUEUED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_THROTTLED_MESSAGE_RESPONSE_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_THROTTLED_MESSAGE_SENT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_HOUSE_THROTTLED_SYSTEM_READY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_ITEM_LIST_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_MULTISELL_FAILURE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AUCTION_MULTISELL_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `numRepetitions` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_MULTISELL_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `createdCount` | `number` |  |
| `totalToCreate` | `number` |  |

Flags: `SynchronousEvent`

### AUCTION_OWNED_LIST_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### BIDS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BID_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bidID` | `number` |  |

Flags: `SynchronousEvent`

### COMMODITY_PRICE_UNAVAILABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMODITY_PRICE_UNAVAILABLE_SELF_FOUND

**Versions:** Retail `[-R---]`

No payload.

Flags: `SynchronousEvent`

### COMMODITY_PRICE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `updatedUnitPrice` | `BigUInteger` |  |
| `updatedTotalPrice` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### COMMODITY_PURCHASED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent`

### COMMODITY_PURCHASE_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMODITY_PURCHASE_SUCCEEDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### COMMODITY_SEARCH_RESULTS_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### COMMODITY_SEARCH_RESULTS_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### COMMODITY_SEARCH_RESULTS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `UniqueEvent`

### EXTRA_BROWSE_INFO_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### ITEM_KEY_ITEM_INFO_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### ITEM_PURCHASED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### ITEM_SEARCH_RESULTS_ADDED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |

Flags: `SynchronousEvent`

### ITEM_SEARCH_RESULTS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `newAuctionID` | `number?` |  |

Flags: `UniqueEvent`

### NEW_AUCTION_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### OWNED_AUCTIONS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### OWNED_AUCTION_BIDDER_INFO_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `bidderName` | `cstring` |  |

Flags: `SynchronousEvent`

### REPLICATE_ITEM_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AuctionHouseBrowseQuery

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `searchString` | `string` |  |
| `sorts` | [`AuctionHouseSortType[]`](#auctionhousesorttype) |  |
| `minLevel` | `number?` |  |
| `maxLevel` | `number?` |  |
| `filters` | [`AuctionHouseFilter[]?`](AuctionHouseEnums.md#auctionhousefilter) |  |
| `itemClassFilters` | [`AuctionHouseItemClassFilter[]?`](#auctionhouseitemclassfilter) |  |

### AuctionHouseFilterCategory

Lua: `Enum.AuctionHouseFilterCategory`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Uncategorized` | 0 |
| `Equipment` | 1 |
| `Rarity` | 2 |

### AuctionHouseFilterGroup

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `category` | [`AuctionHouseFilterCategory`](#auctionhousefiltercategory) |  |
| `filters` | [`AuctionHouseFilter[]`](AuctionHouseEnums.md#auctionhousefilter) |  |

### AuctionHouseItemClassFilter

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `classID` | `number` |  |
| `subClassID` | `number?` |  |
| `inventoryType` | [`InventoryType?`](ItemConstants.md#inventorytype) |  |

### AuctionHouseSortType

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `sortOrder` | [`AuctionHouseSortOrder`](AuctionHouseEnums.md#auctionhousesortorder) |  |
| `reverseSort` | `bool` |  |

### AuctionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string?` |  |
| `minBid` | `WOWMONEY?` |  |
| `bidAmount` | `WOWMONEY?` |  |
| `buyoutAmount` | `WOWMONEY?` |  |
| `bidder` | `WOWGUID?` |  |

### AuctionStatus

Lua: `Enum.AuctionStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Active` | 0 |
| `Sold` | 1 |

### BidInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string?` |  |
| `timeLeft` | [`AuctionHouseTimeLeftBand`](AuctionHouseEnums.md#auctionhousetimeleftband) |  |
| `minBid` | `BigUInteger?` |  |
| `bidAmount` | `BigUInteger?` |  |
| `buyoutAmount` | `BigUInteger?` |  |
| `bidder` | `WOWGUID?` |  |

### BrowseResultInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `appearanceLink` | `string?` |  |
| `totalQuantity` | `number` |  |
| `minPrice` | `BigUInteger` |  |
| `containsOwnerItem` | `bool` |  |

### CommoditySearchResultInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |
| `unitPrice` | `BigUInteger` |  |
| `auctionID` | `number` |  |
| `owners` | `string[]` |  |
| `totalNumberOfOwners` | `number` |  |
| `timeLeftSeconds` | `number?` |  |
| `numOwnerItems` | `number` |  |
| `containsOwnerItem` | `bool` |  |
| `containsAccountItem` | `bool` |  |

### ItemCommodityStatus

Lua: `Enum.ItemCommodityStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Unknown` | 0 |
| `Item` | 1 |
| `Commodity` | 2 |

### ItemKey

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` | default `0` |
| `itemSuffix` | `number` | default `0` |
| `battlePetSpeciesID` | `number` | default `0` |

### ItemKeyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `battlePetSpeciesID` | `number` |  |
| `itemName` | `string` |  |
| `battlePetLink` | `string?` |  |
| `appearanceLink` | `string?` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
| `iconFileID` | `number` |  |
| `isPet` | `bool` |  |
| `isCommodity` | `bool` |  |
| `isEquipment` | `bool` |  |

### ItemSearchResultInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `owners` | `string[]` |  |
| `totalNumberOfOwners` | `number` |  |
| `timeLeft` | [`AuctionHouseTimeLeftBand`](AuctionHouseEnums.md#auctionhousetimeleftband) |  |
| `auctionID` | `number` |  |
| `quantity` | `number` |  |
| `itemLink` | `string?` |  |
| `containsOwnerItem` | `bool` |  |
| `containsAccountItem` | `bool` |  |
| `containsSocketedItem` | `bool` |  |
| `bidder` | `WOWGUID?` |  |
| `minBid` | `BigUInteger?` |  |
| `bidAmount` | `BigUInteger?` |  |
| `buyoutAmount` | `BigUInteger?` |  |
| `timeLeftSeconds` | `number?` |  |

### OwnedAuctionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `auctionID` | `number` |  |
| `itemKey` | [`ItemKey`](#itemkey) |  |
| `itemLink` | `string?` |  |
| `status` | [`AuctionStatus`](#auctionstatus) |  |
| `quantity` | `number` |  |
| `timeLeftSeconds` | `number?` |  |
| `timeLeft` | [`AuctionHouseTimeLeftBand?`](AuctionHouseEnums.md#auctionhousetimeleftband) |  |
| `bidAmount` | `BigUInteger?` |  |
| `buyoutAmount` | `BigUInteger?` |  |
| `bidder` | `string?` |  |

### ReplicateItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `texture` | `fileID?` |  |
| `count` | `number` |  |
| `qualityID` | `number` |  |
| `usable` | `bool?` |  |
| `level` | `number` |  |
| `levelType` | `string?` |  |
| `minBid` | `BigUInteger` |  |
| `minIncrement` | `BigUInteger` |  |
| `buyoutPrice` | `BigUInteger` |  |
| `bidAmount` | `BigUInteger` |  |
| `highBidder` | `string?` |  |
| `bidderFullName` | `string?` |  |
| `owner` | `string?` |  |
| `ownerFullName` | `string?` |  |
| `saleStatus` | `number` |  |
| `itemID` | `number` |  |
| `hasAllInfo` | `bool?` |  |
