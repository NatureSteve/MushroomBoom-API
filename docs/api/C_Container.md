# C_Container

- **Present in:** all flavors
- **Namespace:** `C_Container` (functions are called as `C_Container.Name(...)`)
- **Blizzard system name(s):** Container
- **Source file(s):** `ContainerDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CalculateTotalNumberOfFreeBagSlots](#c_containercalculatetotalnumberoffreebagslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContainerIDToInventoryID](#c_containercontaineridtoinventoryid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ContainerRefundItemPurchase](#c_containercontainerrefunditempurchase) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBackpackAutosortDisabled](#c_containergetbackpackautosortdisabled) | ✓ | ✓ | · | · | · |
| [GetBackpackSellJunkDisabled](#c_containergetbackpackselljunkdisabled) | ✓ | ✓ | · | · | · |
| [GetBagName](#c_containergetbagname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBagSlotFlag](#c_containergetbagslotflag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBankAutosortDisabled](#c_containergetbankautosortdisabled) | ✓ | ✓ | · | · | · |
| [GetContainerFreeSlots](#c_containergetcontainerfreeslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemCooldown](#c_containergetcontaineritemcooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemDurability](#c_containergetcontaineritemdurability) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemEquipmentSetInfo](#c_containergetcontaineritemequipmentsetinfo) | ✓ | ✓ | · | · | · |
| [GetContainerItemGems](#c_containergetcontaineritemgems) | · | · | ✓ | ✓ | ✓ |
| [GetContainerItemID](#c_containergetcontaineritemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemInfo](#c_containergetcontaineriteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemLink](#c_containergetcontaineritemlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemPurchaseCurrency](#c_containergetcontaineritempurchasecurrency) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemPurchaseInfo](#c_containergetcontaineritempurchaseinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemPurchaseItem](#c_containergetcontaineritempurchaseitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerItemQuestInfo](#c_containergetcontaineritemquestinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerNumFreeSlots](#c_containergetcontainernumfreeslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetContainerNumSlots](#c_containergetcontainernumslots) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInsertItemsLeftToRight](#c_containergetinsertitemslefttoright) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemCooldown](#c_containergetitemcooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxArenaCurrency](#c_containergetmaxarenacurrency) | ✓ | ✓ | · | · | · |
| [GetSortBagsRightToLeft](#c_containergetsortbagsrighttoleft) | ✓ | ✓ | · | · | · |
| [HasContainerItem](#c_containerhascontaineritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBagSlotFlagEnabledOnOtherBankBags](#c_containerisbagslotflagenabledonotherbankbags) | · | · | ✓ | ✓ | ✓ |
| [IsBattlePayItem](#c_containerisbattlepayitem) | ✓ | ✓ | · | · | · |
| [IsContainerFiltered](#c_containeriscontainerfiltered) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupContainerItem](#c_containerpickupcontaineritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerHasHearthstone](#c_containerplayerhashearthstone) | ✓ | ✓ | · | · | · |
| [SetBackpackAutosortDisabled](#c_containersetbackpackautosortdisabled) | ✓ | ✓ | · | · | · |
| [SetBackpackSellJunkDisabled](#c_containersetbackpackselljunkdisabled) | ✓ | ✓ | · | · | · |
| [SetBagPortraitTexture](#c_containersetbagportraittexture) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBagSlotFlag](#c_containersetbagslotflag) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBankAutosortDisabled](#c_containersetbankautosortdisabled) | ✓ | ✓ | · | · | · |
| [SetInsertItemsLeftToRight](#c_containersetinsertitemslefttoright) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetItemSearch](#c_containersetitemsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSortBagsRightToLeft](#c_containersetsortbagsrighttoleft) | ✓ | ✓ | · | · | · |
| [ShowContainerSellCursor](#c_containershowcontainersellcursor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SocketContainerItem](#c_containersocketcontaineritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SortAccountBankBags](#c_containersortaccountbankbags) | ✓ | ✓ | · | · | · |
| [SortBags](#c_containersortbags) | ✓ | ✓ | · | · | · |
| [SortBank](#c_containersortbank) | ✓ | ✓ | · | · | · |
| [SortBankBags](#c_containersortbankbags) | ✓ | ✓ | · | · | · |
| [SplitContainerItem](#c_containersplitcontaineritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseContainerItem](#c_containerusecontaineritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseHearthstone](#c_containerusehearthstone) | ✓ | ✓ | · | · | · |

### C_Container.CalculateTotalNumberOfFreeBagSlots

**Versions:** all flavors `[FRETM]`

```lua
totalFreeSlots = C_Container.CalculateTotalNumberOfFreeBagSlots()
```

| Return | Type | Notes |
|---|---|---|
| `totalFreeSlots` | `number` |  |

### C_Container.ContainerIDToInventoryID

**Versions:** all flavors `[FRETM]`

```lua
inventoryID = C_Container.ContainerIDToInventoryID(containerID)
```

| Argument | Type | Notes |
|---|---|---|
| `containerID` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `inventoryID` | `luaIndex` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.ContainerRefundItemPurchase

**Versions:** all flavors `[FRETM]`

```lua
C_Container.ContainerRefundItemPurchase(containerIndex, slotIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `isEquipped` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBackpackAutosortDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
isDisabled = C_Container.GetBackpackAutosortDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetBackpackSellJunkDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
isDisabled = C_Container.GetBackpackSellJunkDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetBagName

**Versions:** all flavors `[FRETM]`

```lua
name = C_Container.GetBagName(bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBagSlotFlag

**Versions:** all flavors `[FRETM]`

```lua
isSet = C_Container.GetBagSlotFlag(bagIndex, flag)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `flag` | [`BagSlotFlags`](BagConstants.md#bagslotflags) |  |

| Return | Type | Notes |
|---|---|---|
| `isSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetBankAutosortDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
isDisabled = C_Container.GetBankAutosortDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_Container.GetContainerFreeSlots

**Versions:** all flavors `[FRETM]`

```lua
freeSlots = C_Container.GetContainerFreeSlots(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `freeSlots` | `luaIndex[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemCooldown

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Container.GetContainerItemCooldown(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemDurability

**Versions:** all flavors `[FRETM]`

```lua
durability, maxDurability = C_Container.GetContainerItemDurability(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `durability` | `number` |  |
| `maxDurability` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemEquipmentSetInfo

**Versions:** Forever, Retail `[FR---]`

```lua
inSet, setList = C_Container.GetContainerItemEquipmentSetInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `inSet` | `bool` |  |
| `setList` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemGems

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
numGems = C_Container.GetContainerItemGems(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `numGems` | `number[]` |  |

### C_Container.GetContainerItemID

**Versions:** all flavors `[FRETM]`

```lua
containerID = C_Container.GetContainerItemID(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `containerID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemInfo

**Versions:** all flavors `[FRETM]`

```lua
containerInfo = C_Container.GetContainerItemInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `containerInfo` | [`ContainerItemInfo`](#containeriteminfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemLink

**Versions:** all flavors `[FRETM]`

```lua
itemLink = C_Container.GetContainerItemLink(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseCurrency

**Versions:** all flavors `[FRETM]`

```lua
currencyInfo = C_Container.GetContainerItemPurchaseCurrency(containerIndex, slotIndex, itemIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `itemIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyInfo` | [`ItemPurchaseCurrency`](#itempurchasecurrency) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Container.GetContainerItemPurchaseInfo(containerIndex, slotIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ItemPurchaseInfo`](#itempurchaseinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemPurchaseItem

**Versions:** all flavors `[FRETM]`

```lua
itemInfo = C_Container.GetContainerItemPurchaseItem(containerIndex, slotIndex, itemIndex, isEquipped)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `itemIndex` | `luaIndex` |  |
| `isEquipped` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `itemInfo` | [`ItemPurchaseItem`](#itempurchaseitem) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerItemQuestInfo

**Versions:** all flavors `[FRETM]`

```lua
questInfo = C_Container.GetContainerItemQuestInfo(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questInfo` | [`ItemQuestInfo`](#itemquestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerNumFreeSlots

**Versions:** all flavors `[FRETM]`

```lua
numFreeSlots, bagFamily = C_Container.GetContainerNumFreeSlots(bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `numFreeSlots` | `number` |  |
| `bagFamily` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetContainerNumSlots

**Versions:** all flavors `[FRETM]`

```lua
numSlots = C_Container.GetContainerNumSlots(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `numSlots` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.GetInsertItemsLeftToRight

**Versions:** all flavors `[FRETM]`

```lua
isEnabled = C_Container.GetInsertItemsLeftToRight()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Container.GetItemCooldown

**Versions:** all flavors `[FRETM]`

```lua
startTime, duration, enable = C_Container.GetItemCooldown(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |
| `duration` | `number` |  |
| `enable` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Container.GetMaxArenaCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
maxCurrency = C_Container.GetMaxArenaCurrency()
```

| Return | Type | Notes |
|---|---|---|
| `maxCurrency` | `number` |  |

### C_Container.GetSortBagsRightToLeft

**Versions:** Forever, Retail `[FR---]`

```lua
isEnabled = C_Container.GetSortBagsRightToLeft()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_Container.HasContainerItem

**Versions:** all flavors `[FRETM]`

```lua
hasItem = C_Container.HasContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `hasItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.IsBagSlotFlagEnabledOnOtherBankBags

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isSet = C_Container.IsBagSlotFlagEnabledOnOtherBankBags(bagIndex, flagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `flagIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isSet` | `bool` |  |

### C_Container.IsBattlePayItem

**Versions:** Forever, Retail `[FR---]`

```lua
isBattlePayItem = C_Container.IsBattlePayItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isBattlePayItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.IsContainerFiltered

**Versions:** all flavors `[FRETM]`

```lua
isFiltered = C_Container.IsContainerFiltered(containerIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

| Return | Type | Notes |
|---|---|---|
| `isFiltered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.PickupContainerItem

**Versions:** all flavors `[FRETM]`

```lua
C_Container.PickupContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.PlayerHasHearthstone

**Versions:** Forever, Retail `[FR---]`

```lua
itemID = C_Container.PlayerHasHearthstone()
```

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

### C_Container.SetBackpackAutosortDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SetBackpackAutosortDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBackpackSellJunkDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SetBackpackSellJunkDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBagPortraitTexture

**Versions:** all flavors `[FRETM]`

```lua
C_Container.SetBagPortraitTexture(texture, bagIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `texture` | `SimpleTexture` |  |
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBagSlotFlag

**Versions:** all flavors `[FRETM]`

```lua
C_Container.SetBagSlotFlag(bagIndex, flag, isSet)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `flag` | [`BagSlotFlags`](BagConstants.md#bagslotflags) |  |
| `isSet` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetBankAutosortDisabled

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SetBankAutosortDisabled(disable)
```

| Argument | Type | Notes |
|---|---|---|
| `disable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetInsertItemsLeftToRight

**Versions:** all flavors `[FRETM]`

```lua
C_Container.SetInsertItemsLeftToRight(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetItemSearch

**Versions:** all flavors `[FRETM]`

```lua
C_Container.SetItemSearch(searchString)
```

| Argument | Type | Notes |
|---|---|---|
| `searchString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SetSortBagsRightToLeft

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SetSortBagsRightToLeft(enable)
```

| Argument | Type | Notes |
|---|---|---|
| `enable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.ShowContainerSellCursor

**Versions:** all flavors `[FRETM]`

```lua
C_Container.ShowContainerSellCursor(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SocketContainerItem

**Versions:** all flavors `[FRETM]`

```lua
success = C_Container.SocketContainerItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SortAccountBankBags

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SortAccountBankBags()
```

### C_Container.SortBags

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SortBags()
```

### C_Container.SortBank

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SortBank(bankType)
```

| Argument | Type | Notes |
|---|---|---|
| `bankType` | [`BankType`](ItemConstants.md#banktype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.SortBankBags

**Versions:** Forever, Retail `[FR---]`

```lua
C_Container.SortBankBags()
```

### C_Container.SplitContainerItem

**Versions:** all flavors `[FRETM]`

```lua
C_Container.SplitContainerItem(containerIndex, slotIndex, amount)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.UseContainerItem

**Versions:** all flavors `[FRETM]`

```lua
C_Container.UseContainerItem(containerIndex, slotIndex, unitToken?, bankType?, reagentBankOpen)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `unitToken` | `UnitToken?` |  |
| `bankType` | [`BankType?`](ItemConstants.md#banktype) |  |
| `reagentBankOpen` | `bool` | default `False` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Container.UseHearthstone

**Versions:** Forever, Retail `[FR---]`

```lua
used = C_Container.UseHearthstone()
```

| Return | Type | Notes |
|---|---|---|
| `used` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BAG_CLOSED](#bag_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_CONTAINER_UPDATE](#bag_container_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_NEW_ITEMS_UPDATED](#bag_new_items_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_OPEN](#bag_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_OVERFLOW_WITH_FULL_INVENTORY](#bag_overflow_with_full_inventory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_SLOT_FLAGS_UPDATED](#bag_slot_flags_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_UPDATE](#bag_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_UPDATE_COOLDOWN](#bag_update_cooldown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BAG_UPDATE_DELAYED](#bag_update_delayed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EQUIP_BIND_REFUNDABLE_CONFIRM](#equip_bind_refundable_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EQUIP_BIND_TRADEABLE_CONFIRM](#equip_bind_tradeable_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EXPAND_BAG_BAR_CHANGED](#expand_bag_bar_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INVENTORY_SEARCH_UPDATE](#inventory_search_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_LOCKED](#item_locked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_LOCK_CHANGED](#item_lock_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_UNLOCKED](#item_unlocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [USE_COMBINED_BAGS_CHANGED](#use_combined_bags_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BAG_CLOSED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

Flags: `SynchronousEvent`

### BAG_CONTAINER_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BAG_NEW_ITEMS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BAG_OPEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | `number` |  |

Flags: `SynchronousEvent`

### BAG_OVERFLOW_WITH_FULL_INVENTORY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BAG_SLOT_FLAGS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### BAG_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagID` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |

Flags: `SynchronousEvent`

### BAG_UPDATE_COOLDOWN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### BAG_UPDATE_DELAYED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### EQUIP_BIND_REFUNDABLE_CONFIRM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### EQUIP_BIND_TRADEABLE_CONFIRM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `slot` | `number` |  |

Flags: `SynchronousEvent`

### EXPAND_BAG_BAR_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `expandBagBar` | `bool` |  |

Flags: `SynchronousEvent`

### INVENTORY_SEARCH_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_LOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ITEM_LOCK_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### ITEM_UNLOCKED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagOrSlotIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex?` |  |

Flags: `SynchronousEvent`

### USE_COMBINED_BAGS_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `useCombinedBags` | `bool` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ContainerItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `fileID` |  |
| `stackCount` | `number` |  |
| `isLocked` | `bool` |  |
| `quality` | [`ItemQuality?`](ItemQualities.md#itemquality) |  |
| `isReadable` | `bool` |  |
| `hasLoot` | `bool` |  |
| `hyperlink` | `string` |  |
| `isFiltered` | `bool` |  |
| `hasNoValue` | `bool` |  |
| `itemID` | `number` |  |
| `isBound` | `bool` |  |
| `itemName` | `string` |  |

### ItemPurchaseCurrency

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `number?` |  |
| `currencyCount` | `number` |  |
| `name` | `cstring` |  |

### ItemPurchaseInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `money` | `WOWMONEY` |  |
| `itemCount` | `number` |  |
| `refundSeconds` | `time_t` |  |
| `currencyCount` | `number` |  |
| `hasEnchants` | `bool` |  |

### ItemPurchaseItem

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `iconFileID` | `number?` |  |
| `itemCount` | `number` |  |
| `hyperlink` | `string` |  |

### ItemQuestInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `isQuestItem` | `bool` |  |
| `questID` | `number?` |  |
| `isActive` | `bool` |  |
