# AuctionHouseEnums

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** AuctionHouseEnums
- **Source file(s):** `AuctionHouseEnumsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AuctionHouseCommoditySortOrder

Lua: `Enum.AuctionHouseCommoditySortOrder`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `UnitPrice` | 0 |
| `Quantity` | 1 |

### AuctionHouseError

Lua: `Enum.AuctionHouseError`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Value |
|---|---|
| `NotEnoughMoney` | 0 |
| `HigherBid` | 1 |
| `BidIncrement` | 2 |
| `BidOwn` | 3 |
| `ItemNotFound` | 4 |
| `RestrictedAccountTrial` | 5 |
| `HasRestriction` | 6 |
| `IsBusy` | 7 |
| `Unavailable` | 8 |
| `ItemHasQuote` | 9 |
| `DatabaseError` | 10 |
| `MinBid` | 11 |
| `NotEnoughItems` | 12 |
| `RepairItem` | 13 |
| `UsedCharges` | 14 |
| `QuestItem` | 15 |
| `BoundItem` | 16 |
| `ConjuredItem` | 17 |
| `LimitedDurationItem` | 18 |
| `IsBag` | 19 |
| `EquippedBag` | 20 |
| `WrappedItem` | 21 |
| `LootItem` | 22 |
| `DoubleBid` | 23 |
| `FavoritesMaxed` | 24 |
| `ItemNotAvailable` | 25 |
| `ItemBoundToAccountUntilEquip` | 26 |

**In Retail:**

| Name | Value |
|---|---|
| `NotEnoughMoney` | 0 |
| `HigherBid` | 1 |
| `BidIncrement` | 2 |
| `BidOwn` | 3 |
| `ItemNotFound` | 4 |
| `RestrictedAccountTrial` | 5 |
| `HasRestriction` | 6 |
| `IsBusy` | 7 |
| `Unavailable` | 8 |
| `ItemHasQuote` | 9 |
| `DatabaseError` | 10 |
| `MinBid` | 11 |
| `NotEnoughItems` | 12 |
| `RepairItem` | 13 |
| `UsedCharges` | 14 |
| `QuestItem` | 15 |
| `BoundItem` | 16 |
| `ConjuredItem` | 17 |
| `LimitedDurationItem` | 18 |
| `IsBag` | 19 |
| `EquippedBag` | 20 |
| `WrappedItem` | 21 |
| `LootItem` | 22 |
| `DoubleBid` | 23 |
| `FavoritesMaxed` | 24 |
| `ItemNotAvailable` | 25 |
| `ItemBoundToAccountUntilEquip` | 26 |
| `SelfFound` | 27 |

### AuctionHouseExtraColumn

Lua: `Enum.AuctionHouseExtraColumn`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Ilvl` | 1 |
| `Slots` | 2 |
| `Level` | 3 |
| `Skill` | 4 |

### AuctionHouseFilter

Lua: `Enum.AuctionHouseFilter`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `UncollectedOnly` | 1 |
| `UsableOnly` | 2 |
| `CurrentExpansionOnly` | 3 |
| `UpgradesOnly` | 4 |
| `ExactMatch` | 5 |
| `PoorQuality` | 6 |
| `CommonQuality` | 7 |
| `UncommonQuality` | 8 |
| `RareQuality` | 9 |
| `EpicQuality` | 10 |
| `LegendaryQuality` | 11 |
| `ArtifactQuality` | 12 |
| `LegendaryCraftedItemOnly` | 13 |

### AuctionHouseItemSortOrder

Lua: `Enum.AuctionHouseItemSortOrder`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Bid` | 0 |
| `Buyout` | 1 |

### AuctionHouseNotification

Lua: `Enum.AuctionHouseNotification`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `BidPlaced` | 0 |
| `AuctionRemoved` | 1 |
| `AuctionWon` | 2 |
| `AuctionOutbid` | 3 |
| `AuctionSold` | 4 |
| `AuctionExpired` | 5 |

### AuctionHouseSortOrder

Lua: `Enum.AuctionHouseSortOrder`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Price` | 0 |
| `Name` | 1 |
| `Level` | 2 |
| `Bid` | 3 |
| `Buyout` | 4 |
| `TimeRemaining` | 5 |

### AuctionHouseTimeLeftBand

Lua: `Enum.AuctionHouseTimeLeftBand`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Short` | 0 |
| `Medium` | 1 |
| `Long` | 2 |
| `VeryLong` | 3 |
