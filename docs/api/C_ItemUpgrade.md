# C_ItemUpgrade

- **Present in:** all flavors
- **Namespace:** `C_ItemUpgrade` (functions are called as `C_ItemUpgrade.Name(...)`)
- **Blizzard system name(s):** ItemUpgrade
- **Source file(s):** `ItemUpgradeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanUpgradeItem](#c_itemupgradecanupgradeitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearItemUpgrade](#c_itemupgradeclearitemupgrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseItemUpgrade](#c_itemupgradecloseitemupgrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetHighWatermarkForItem](#c_itemupgradegethighwatermarkforitem) | ✓ | ✓ | · | · | · |
| [GetHighWatermarkForSlot](#c_itemupgradegethighwatermarkforslot) | ✓ | ✓ | · | · | · |
| [GetHighWatermarkSlotForItem](#c_itemupgradegethighwatermarkslotforitem) | ✓ | ✓ | · | · | · |
| [GetItemHyperlink](#c_itemupgradegetitemhyperlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUpgradeCurrentLevel](#c_itemupgradegetitemupgradecurrentlevel) | ✓ | ✓ | · | · | · |
| [GetItemUpgradeEffect](#c_itemupgradegetitemupgradeeffect) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUpgradeItemInfo](#c_itemupgradegetitemupgradeiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUpgradePvpItemLevelDeltaValues](#c_itemupgradegetitemupgradepvpitemleveldeltavalues) | ✓ | ✓ | · | · | · |
| [GetNumItemUpgradeEffects](#c_itemupgradegetnumitemupgradeeffects) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemBound](#c_itemupgradeisitembound) | ✓ | ✓ | · | · | · |
| [SetItemUpgradeFromCursorItem](#c_itemupgradesetitemupgradefromcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetItemUpgradeFromLocation](#c_itemupgradesetitemupgradefromlocation) | ✓ | ✓ | · | · | · |
| [UpgradeItem](#c_itemupgradeupgradeitem) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_ItemUpgrade.CanUpgradeItem

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_ItemUpgrade.CanUpgradeItem(baseItem)
```

| Argument | Type | Notes |
|---|---|---|
| `baseItem` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.ClearItemUpgrade

**Versions:** all flavors `[FRETM]`

```lua
C_ItemUpgrade.ClearItemUpgrade()
```

### C_ItemUpgrade.CloseItemUpgrade

**Versions:** all flavors `[FRETM]`

```lua
C_ItemUpgrade.CloseItemUpgrade()
```

### C_ItemUpgrade.GetHighWatermarkForItem

**Versions:** Forever, Retail `[FR---]`

```lua
characterHighWatermark, accountHighWatermark = C_ItemUpgrade.GetHighWatermarkForItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | Item ID, Link, or Name |

| Return | Type | Notes |
|---|---|---|
| `characterHighWatermark` | `number` |  |
| `accountHighWatermark` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetHighWatermarkForSlot

**Versions:** Forever, Retail `[FR---]`

```lua
characterHighWatermark, accountHighWatermark = C_ItemUpgrade.GetHighWatermarkForSlot(itemRedundancySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `itemRedundancySlot` | `number` | Must be an Enum.ItemRedundancySlot value |

| Return | Type | Notes |
|---|---|---|
| `characterHighWatermark` | `number` |  |
| `accountHighWatermark` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetHighWatermarkSlotForItem

**Versions:** Forever, Retail `[FR---]`

```lua
itemRedundancySlot = C_ItemUpgrade.GetHighWatermarkSlotForItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | Item ID, Link, or Name |

| Return | Type | Notes |
|---|---|---|
| `itemRedundancySlot` | `number` | Enum.ItemRedundancySlot value |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetItemHyperlink

**Versions:** all flavors `[FRETM]`

```lua
link = C_ItemUpgrade.GetItemHyperlink()
```

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradeCurrentLevel

**Versions:** Forever, Retail `[FR---]`

```lua
itemLevel, isPvpItemLevel = C_ItemUpgrade.GetItemUpgradeCurrentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `itemLevel` | `number` |  |
| `isPvpItemLevel` | `bool` |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradeEffect

**Versions:** all flavors `[FRETM]`

```lua
outBaseEffect, outUpgradedEffect = C_ItemUpgrade.GetItemUpgradeEffect(effectIndex, numUpgradeLevels?)
```

| Argument | Type | Notes |
|---|---|---|
| `effectIndex` | `number` |  |
| `numUpgradeLevels` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `outBaseEffect` | `string` |  |
| `outUpgradedEffect` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetItemUpgradeItemInfo

**Versions:** all flavors `[FRETM]`

```lua
itemInfo = C_ItemUpgrade.GetItemUpgradeItemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `itemInfo` | [`ItemUpgradeItemInfo`](#itemupgradeiteminfo) |  |

Flags: `MayReturnNothing`

### C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues

**Versions:** Forever, Retail `[FR---]`

```lua
currentPvPItemLevel, upgradedPvPItemLevel = C_ItemUpgrade.GetItemUpgradePvpItemLevelDeltaValues(numUpgradeLevels)
```

| Argument | Type | Notes |
|---|---|---|
| `numUpgradeLevels` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currentPvPItemLevel` | `number` |  |
| `upgradedPvPItemLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.GetNumItemUpgradeEffects

**Versions:** all flavors `[FRETM]`

```lua
numItemUpgradeEffects = C_ItemUpgrade.GetNumItemUpgradeEffects()
```

| Return | Type | Notes |
|---|---|---|
| `numItemUpgradeEffects` | `number` |  |

### C_ItemUpgrade.IsItemBound

**Versions:** Forever, Retail `[FR---]`

```lua
isBound = C_ItemUpgrade.IsItemBound()
```

| Return | Type | Notes |
|---|---|---|
| `isBound` | `bool` |  |

### C_ItemUpgrade.SetItemUpgradeFromCursorItem

**Versions:** all flavors `[FRETM]`

```lua
C_ItemUpgrade.SetItemUpgradeFromCursorItem()
```

### C_ItemUpgrade.SetItemUpgradeFromLocation

**Versions:** Forever, Retail `[FR---]`

```lua
C_ItemUpgrade.SetItemUpgradeFromLocation(itemToSet)
```

| Argument | Type | Notes |
|---|---|---|
| `itemToSet` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ItemUpgrade.UpgradeItem

**Versions:** all flavors `[FRETM]`

```lua
C_ItemUpgrade.UpgradeItem(numUpgrades)
```

| Argument | Type | Notes |
|---|---|---|
| `numUpgrades` | `number` | default `1` |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ITEM_UPGRADE_FAILED](#item_upgrade_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_UPGRADE_MASTER_SET_ITEM](#item_upgrade_master_set_item) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_UPGRADE_MASTER_UPDATE](#item_upgrade_master_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ITEM_UPGRADE_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_UPGRADE_MASTER_SET_ITEM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_UPGRADE_MASTER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ItemUpgradeCostDiscountInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isDiscounted` | `bool` |  |
| `discountHighWatermark` | `number` |  |
| `isPartialTwoHandDiscount` | `bool` |  |
| `isAccountWideDiscount` | `bool` |  |
| `doesCurrentCharacterMeetHighWatermark` | `bool` | Reflects whether current character meets discount's high watermark, even if discount itself is account-wide |

### ItemUpgradeCurrencyCost

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `currencyID` | `number` |  |
| `discountInfo` | [`ItemUpgradeCostDiscountInfo`](#itemupgradecostdiscountinfo) |  |

### ItemUpgradeItemCost

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `cost` | `number` |  |
| `itemID` | `number` |  |
| `discountInfo` | [`ItemUpgradeCostDiscountInfo`](#itemupgradecostdiscountinfo) |  |

### ItemUpgradeItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconID` | `number` |  |
| `name` | `string` |  |
| `itemUpgradeable` | `bool` |  |
| `displayQuality` | `number` |  |
| `highWatermarkSlot` | `number` |  |
| `currUpgrade` | `number` |  |
| `maxUpgrade` | `number` |  |
| `minItemLevel` | `number` |  |
| `maxItemLevel` | `number` |  |
| `upgradeLevelInfos` | [`ItemUpgradeLevelInfo[]`](#itemupgradelevelinfo) |  |
| `customUpgradeString` | `string?` |  |
| `upgradeCostTypesForSeason` | [`ItemUpgradeSeasonalCostType[]`](#itemupgradeseasonalcosttype) |  |

### ItemUpgradeLevelInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `upgradeLevel` | `number` |  |
| `displayQuality` | `number` |  |
| `itemLevelIncrement` | `number` |  |
| `levelStats` | [`ItemUpgradeStat[]`](#itemupgradestat) |  |
| `currencyCostsToUpgrade` | [`ItemUpgradeCurrencyCost[]`](#itemupgradecurrencycost) |  |
| `itemCostsToUpgrade` | [`ItemUpgradeItemCost[]`](#itemupgradeitemcost) |  |
| `moneyCost` | `WOWMONEY?` |  |
| `failureMessage` | `string?` |  |

### ItemUpgradeSeasonalCostType

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `currencyID` | `number?` |  |
| `orderIndex` | `number` |  |
| `sourceString` | `string?` |  |

> Costs are made up of either an Item OR a Currency, so either itemID or currencyID will be nil
### ItemUpgradeStat

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `displayString` | `string` |  |
| `statValue` | `number` |  |
| `active` | `bool` |  |
