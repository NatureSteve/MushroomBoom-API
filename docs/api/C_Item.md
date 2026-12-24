# C_Item

- **Present in:** all flavors
- **Namespace:** `C_Item` (functions are called as `C_Item.Name(...)`)
- **Blizzard system name(s):** Item
- **Source file(s):** `ItemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActionBindsItem](#c_itemactionbindsitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BindEnchant](#c_itembindenchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanBeRefunded](#c_itemcanberefunded) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanItemTransmogAppearance](#c_itemcanitemtransmogappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanScrapItem](#c_itemcanscrapitem) | ✓ | ✓ | · | · | · |
| [CanViewItemPowers](#c_itemcanviewitempowers) | ✓ | ✓ | · | · | · |
| [ConfirmBindOnUse](#c_itemconfirmbindonuse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmDeleteItem](#c_itemconfirmdeleteitem) | ✓ | ✓ | · | · | · |
| [ConfirmNoRefundOnUse](#c_itemconfirmnorefundonuse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmOnUse](#c_itemconfirmonuse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteItem](#c_itemdeleteitem) | ✓ | ✓ | · | · | · |
| [DoesItemContainSpec](#c_itemdoesitemcontainspec) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesItemExist](#c_itemdoesitemexist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesItemExistByID](#c_itemdoesitemexistbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DoesItemMatchBonusTreeReplacement](#c_itemdoesitemmatchbonustreereplacement) | ✓ | ✓ | · | · | · |
| [DoesItemMatchSpellItemCondition](#c_itemdoesitemmatchspellitemcondition) | ✓ | ✓ | · | · | · |
| [DoesItemMatchTargetEnchantingSpell](#c_itemdoesitemmatchtargetenchantingspell) | ✓ | ✓ | · | · | · |
| [DoesItemMatchTrackJump](#c_itemdoesitemmatchtrackjump) | ✓ | ✓ | · | · | · |
| [DropItemOnUnit](#c_itemdropitemonunit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EndBoundTradeable](#c_itemendboundtradeable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EndRefund](#c_itemendrefund) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EquipItemByName](#c_itemequipitembyname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppliedItemTransmogInfo](#c_itemgetapplieditemtransmoginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseItemTransmogInfo](#c_itemgetbaseitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentItemLevel](#c_itemgetcurrentitemlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentItemTransmogInfo](#c_itemgetcurrentitemtransmoginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDelvePreviewItemLink](#c_itemgetdelvepreviewitemlink) | ✓ | ✓ | · | · | · |
| [GetDelvePreviewItemQuality](#c_itemgetdelvepreviewitemquality) | ✓ | ✓ | · | · | · |
| [GetDetailedItemLevelInfo](#c_itemgetdetaileditemlevelinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFirstTriggeredSpellForItem](#c_itemgetfirsttriggeredspellforitem) | ✓ | ✓ | · | · | · |
| [GetItemChildInfo](#c_itemgetitemchildinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemClassInfo](#c_itemgetitemclassinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemConversionOutputIcon](#c_itemgetitemconversionoutputicon) | ✓ | ✓ | · | · | · |
| [GetItemCooldown](#c_itemgetitemcooldown) | ✓ | ✓ | · | · | · |
| [GetItemCount](#c_itemgetitemcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemCreationContext](#c_itemgetitemcreationcontext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemFamily](#c_itemgetitemfamily) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemGUID](#c_itemgetitemguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemGem](#c_itemgetitemgem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemGemID](#c_itemgetitemgemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemID](#c_itemgetitemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemIDByGUID](#c_itemgetitemidbyguid) | ✓ | ✓ | · | · | · |
| [GetItemIDForItemInfo](#c_itemgetitemidforiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemIcon](#c_itemgetitemicon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemIconByID](#c_itemgetitemiconbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInfo](#c_itemgetiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInfoInstant](#c_itemgetiteminfoinstant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInventorySlotInfo](#c_itemgetiteminventoryslotinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInventorySlotKey](#c_itemgetiteminventoryslotkey) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInventoryType](#c_itemgetiteminventorytype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInventoryTypeByID](#c_itemgetiteminventorytypebyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemLearnTransmogSet](#c_itemgetitemlearntransmogset) | ✓ | ✓ | · | · | · |
| [GetItemLink](#c_itemgetitemlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemLinkByGUID](#c_itemgetitemlinkbyguid) | ✓ | ✓ | · | · | · |
| [GetItemLocation](#c_itemgetitemlocation) | ✓ | ✓ | · | · | · |
| [GetItemMaxStackSize](#c_itemgetitemmaxstacksize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemMaxStackSizeByID](#c_itemgetitemmaxstacksizebyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemName](#c_itemgetitemname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemNameByID](#c_itemgetitemnamebyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemNumAddedSockets](#c_itemgetitemnumaddedsockets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemNumSockets](#c_itemgetitemnumsockets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemQuality](#c_itemgetitemquality) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemQualityByID](#c_itemgetitemqualitybyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemQualityColor](#c_itemgetitemqualitycolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemSetInfo](#c_itemgetitemsetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemSpecInfo](#c_itemgetitemspecinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemSpell](#c_itemgetitemspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemStatDelta](#c_itemgetitemstatdelta) | ✓ | ✓ | · | · | · |
| [GetItemStats](#c_itemgetitemstats) | ✓ | ✓ | · | · | · |
| [GetItemSubClassInfo](#c_itemgetitemsubclassinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUniqueness](#c_itemgetitemuniqueness) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUniquenessByID](#c_itemgetitemuniquenessbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemUpgradeInfo](#c_itemgetitemupgradeinfo) | ✓ | ✓ | · | · | · |
| [GetLimitedCurrencyItemInfo](#c_itemgetlimitedcurrencyiteminfo) | ✓ | ✓ | · | · | · |
| [GetSetBonusesForSpecializationByItemID](#c_itemgetsetbonusesforspecializationbyitemid) | ✓ | ✓ | · | · | · |
| [GetStackCount](#c_itemgetstackcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWeaponEnchantInfo](#c_itemgetweaponenchantinfo) | ✓ | ✓ | · | · | · |
| [IsAnimaItemByID](#c_itemisanimaitembyid) | ✓ | ✓ | · | · | · |
| [IsArtifactPowerItem](#c_itemisartifactpoweritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBound](#c_itemisbound) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBoundToAccountUntilEquip](#c_itemisboundtoaccountuntilequip) | ✓ | ✓ | · | · | · |
| [IsConsumableItem](#c_itemisconsumableitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCorruptedItem](#c_itemiscorrupteditem) | ✓ | ✓ | · | · | · |
| [IsCosmeticItem](#c_itemiscosmeticitem) | ✓ | ✓ | · | · | · |
| [IsCurioItem](#c_itemiscurioitem) | ✓ | ✓ | · | · | · |
| [IsCurrentItem](#c_itemiscurrentitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsDecorItem](#c_itemisdecoritem) | ✓ | ✓ | · | · | · |
| [IsDressableItem](#c_itemisdressableitem) | · | · | ✓ | ✓ | ✓ |
| [IsDressableItemByID](#c_itemisdressableitembyid) | ✓ | ✓ | · | · | · |
| [IsEquippableItem](#c_itemisequippableitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedItem](#c_itemisequippeditem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsEquippedItemType](#c_itemisequippeditemtype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHarmfulItem](#c_itemisharmfulitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsHelpfulItem](#c_itemishelpfulitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemBindToAccount](#c_itemisitembindtoaccount) | ✓ | ✓ | · | · | · |
| [IsItemBindToAccountUntilEquip](#c_itemisitembindtoaccountuntilequip) | ✓ | ✓ | · | · | · |
| [IsItemConduit](#c_itemisitemconduit) | ✓ | ✓ | · | · | · |
| [IsItemConvertibleAndValidForPlayer](#c_itemisitemconvertibleandvalidforplayer) | ✓ | ✓ | · | · | · |
| [IsItemCorrupted](#c_itemisitemcorrupted) | ✓ | ✓ | · | · | · |
| [IsItemCorruptionRelated](#c_itemisitemcorruptionrelated) | ✓ | ✓ | · | · | · |
| [IsItemCorruptionResistant](#c_itemisitemcorruptionresistant) | ✓ | ✓ | · | · | · |
| [IsItemDataCached](#c_itemisitemdatacached) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemDataCachedByID](#c_itemisitemdatacachedbyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemGUIDInInventory](#c_itemisitemguidininventory) | ✓ | ✓ | · | · | · |
| [IsItemInRange](#c_itemisiteminrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsItemKeystoneByID](#c_itemisitemkeystonebyid) | ✓ | ✓ | · | · | · |
| [IsItemSpecificToPlayerClass](#c_itemisitemspecifictoplayerclass) | ✓ | ✓ | · | · | · |
| [IsLocked](#c_itemislocked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsRelicItem](#c_itemisrelicitem) | ✓ | ✓ | · | · | · |
| [IsUsableItem](#c_itemisusableitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ItemHasRange](#c_itemitemhasrange) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LockItem](#c_itemlockitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LockItemByGUID](#c_itemlockitembyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupItem](#c_itempickupitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReplaceEnchant](#c_itemreplaceenchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReplaceTradeEnchant](#c_itemreplacetradeenchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ReplaceTradeskillEnchant](#c_itemreplacetradeskillenchant) | ✓ | ✓ | · | · | · |
| [RequestLoadItemData](#c_itemrequestloaditemdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestLoadItemDataByID](#c_itemrequestloaditemdatabyid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnlockItem](#c_itemunlockitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UnlockItemByGUID](#c_itemunlockitembyguid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UseItemByName](#c_itemuseitembyname) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Item.ActionBindsItem

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ActionBindsItem()
```

### C_Item.BindEnchant

**Versions:** all flavors `[FRETM]`

```lua
C_Item.BindEnchant()
```

### C_Item.CanBeRefunded

**Versions:** all flavors `[FRETM]`

```lua
canBeRefunded = C_Item.CanBeRefunded(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canBeRefunded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanItemTransmogAppearance

**Versions:** all flavors `[FRETM]`

```lua
canTransmog, errorCode = C_Item.CanItemTransmogAppearance(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canTransmog` | `bool` |  |
| `errorCode` | [`TransmogOutfitSlotError`](TransmogOutfitConstants.md#transmogoutfitsloterror) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanScrapItem

**Versions:** Forever, Retail `[FR---]`

```lua
canBeScrapped = C_Item.CanScrapItem(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canBeScrapped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.CanViewItemPowers

**Versions:** Forever, Retail `[FR---]`

```lua
isItemViewable = C_Item.CanViewItemPowers(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemViewable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ConfirmBindOnUse

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ConfirmBindOnUse()
```

### C_Item.ConfirmDeleteItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_Item.ConfirmDeleteItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Item.ConfirmNoRefundOnUse

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ConfirmNoRefundOnUse()
```

### C_Item.ConfirmOnUse

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ConfirmOnUse()
```

### C_Item.DeleteItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_Item.DeleteItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemContainSpec

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.DoesItemContainSpec(itemInfo, classID, specID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `classID` | `number` |  |
| `specID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemExist

**Versions:** all flavors `[FRETM]`

```lua
itemExists = C_Item.DoesItemExist(emptiableItemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `emptiableItemLocation` | `EmptiableItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemExistByID

**Versions:** all flavors `[FRETM]`

```lua
itemExists = C_Item.DoesItemExistByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemExists` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchBonusTreeReplacement

**Versions:** Forever, Retail `[FR---]`

```lua
matchesBonusTree = C_Item.DoesItemMatchBonusTreeReplacement(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `matchesBonusTree` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchSpellItemCondition

**Versions:** Forever, Retail `[FR---]`

```lua
matches = C_Item.DoesItemMatchSpellItemCondition(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `matches` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchTargetEnchantingSpell

**Versions:** Forever, Retail `[FR---]`

```lua
matchesTargetEnchantingSpell = C_Item.DoesItemMatchTargetEnchantingSpell(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `matchesTargetEnchantingSpell` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DoesItemMatchTrackJump

**Versions:** Forever, Retail `[FR---]`

```lua
matchesTrackJump = C_Item.DoesItemMatchTrackJump(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `matchesTrackJump` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.DropItemOnUnit

**Versions:** all flavors `[FRETM]`

```lua
C_Item.DropItemOnUnit(unitGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `unitGUID` | `UnitToken` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EndBoundTradeable

**Versions:** all flavors `[FRETM]`

```lua
C_Item.EndBoundTradeable(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EndRefund

**Versions:** all flavors `[FRETM]`

```lua
C_Item.EndRefund(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.EquipItemByName

**Versions:** all flavors `[FRETM]`

```lua
C_Item.EquipItemByName(itemInfo, dstSlot?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `dstSlot` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetAppliedItemTransmogInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Item.GetAppliedItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo (ItemTransmogInfoMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetBaseItemTransmogInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Item.GetBaseItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo (ItemTransmogInfoMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetCurrentItemLevel

**Versions:** all flavors `[FRETM]`

```lua
currentItemLevel = C_Item.GetCurrentItemLevel(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `currentItemLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetCurrentItemTransmogInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_Item.GetCurrentItemTransmogInfo(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | `ItemTransmogInfo (ItemTransmogInfoMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDelvePreviewItemLink

**Versions:** Forever, Retail `[FR---]`

```lua
itemLink = C_Item.GetDelvePreviewItemLink(itemID, context)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `context` | `ItemCreationContext` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDelvePreviewItemQuality

**Versions:** Forever, Retail `[FR---]`

```lua
itemQuality = C_Item.GetDelvePreviewItemQuality(itemID, context)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `context` | `ItemCreationContext` |  |

| Return | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetDetailedItemLevelInfo

**Versions:** all flavors `[FRETM]`

```lua
actualItemLevel, previewLevel, sparseItemLevel = C_Item.GetDetailedItemLevelInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `actualItemLevel` | `number` |  |
| `previewLevel` | `bool` |  |
| `sparseItemLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetFirstTriggeredSpellForItem

**Versions:** Forever, Retail `[FR---]`

```lua
spellID = C_Item.GetFirstTriggeredSpellForItem(itemID, itemQuality)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemQuality` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemChildInfo

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemChildInfo(itemInfo, slotID?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `slotID` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemClassInfo

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemClassInfo(itemClassID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemClassID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemConversionOutputIcon

**Versions:** Forever, Retail `[FR---]`

```lua
icon = C_Item.GetItemConversionOutputIcon(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `icon` | `fileID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCooldown

**Versions:** Forever, Retail `[FR---]`

```lua
startTimeSeconds, durationSeconds, enableCooldownTimer = C_Item.GetItemCooldown(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `startTimeSeconds` | `number` |  |
| `durationSeconds` | `number` |  |
| `enableCooldownTimer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCount

**Versions:** all flavors `[FRETM]`

```lua
count = C_Item.GetItemCount(itemInfo, includeBank, includeUses, includeReagentBank, includeAccountBank)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `includeBank` | `bool` | default `False` |
| `includeUses` | `bool` | default `False` |
| `includeReagentBank` | `bool` | default `False` |
| `includeAccountBank` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemCreationContext

**Versions:** all flavors `[FRETM]`

```lua
itemID, creationContext = C_Item.GetItemCreationContext(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `creationContext` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemFamily

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemFamily(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGUID

**Versions:** all flavors `[FRETM]`

```lua
itemGUID = C_Item.GetItemGUID(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGem

**Versions:** all flavors `[FRETM]`

```lua
gemName, gemLink = C_Item.GetItemGem(hyperlink, index)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `gemName` | `string` |  |
| `gemLink` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemGemID

**Versions:** all flavors `[FRETM]`

```lua
gemID = C_Item.GetItemGemID(itemInfo, index)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `gemID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemID

**Versions:** all flavors `[FRETM]`

```lua
itemID = C_Item.GetItemID(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIDByGUID

**Versions:** Forever, Retail `[FR---]`

```lua
itemID = C_Item.GetItemIDByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIDForItemInfo

**Versions:** all flavors `[FRETM]`

```lua
itemID = C_Item.GetItemIDForItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIcon

**Versions:** all flavors `[FRETM]`

```lua
icon = C_Item.GetItemIcon(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `icon` | `fileID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemIconByID

**Versions:** all flavors `[FRETM]`

```lua
icon = C_Item.GetItemIconByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `icon` | `fileID?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInfo

**Versions:** all flavors `[FRETM]`

```lua
itemName, itemLink, itemQuality, itemLevel, itemMinLevel, itemType, itemSubType, itemStackCount, itemEquipLoc, itemTexture, sellPrice, classID, subclassID, bindType, expansionID, setID, isCraftingReagent, itemDescription = C_Item.GetItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `itemQuality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
| `itemLevel` | `number` |  |
| `itemMinLevel` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemStackCount` | `number` |  |
| `itemEquipLoc` | `cstring` |  |
| `itemTexture` | `fileID` |  |
| `sellPrice` | `number` |  |
| `classID` | `number` |  |
| `subclassID` | `number` |  |
| `bindType` | `number` |  |
| `expansionID` | `number` |  |
| `setID` | `number?` |  |
| `isCraftingReagent` | `bool` |  |
| `itemDescription` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInfoInstant

**Versions:** all flavors `[FRETM]`

```lua
itemID, itemType, itemSubType, itemEquipLoc, icon, classID, subClassID = C_Item.GetItemInfoInstant(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemEquipLoc` | `cstring` |  |
| `icon` | `fileID` |  |
| `classID` | `number` |  |
| `subClassID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventorySlotInfo

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemInventorySlotInfo(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventorySlotKey

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemInventorySlotKey(inventorySlot)
```

| Argument | Type | Notes |
|---|---|---|
| `inventorySlot` | [`InventoryType`](ItemConstants.md#inventorytype) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventoryType

**Versions:** all flavors `[FRETM]`

```lua
inventoryType = C_Item.GetItemInventoryType(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType?`](ItemConstants.md#inventorytype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemInventoryTypeByID

**Versions:** all flavors `[FRETM]`

```lua
inventoryType = C_Item.GetItemInventoryTypeByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `inventoryType` | [`InventoryType?`](ItemConstants.md#inventorytype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLearnTransmogSet

**Versions:** Forever, Retail `[FR---]`

```lua
setID = C_Item.GetItemLearnTransmogSet(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `setID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLink

**Versions:** all flavors `[FRETM]`

```lua
itemLink = C_Item.GetItemLink(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLinkByGUID

**Versions:** Forever, Retail `[FR---]`

```lua
itemLink = C_Item.GetItemLinkByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLink` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemLocation

**Versions:** Forever, Retail `[FR---]`

```lua
itemLocation = C_Item.GetItemLocation(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemMaxStackSize

**Versions:** all flavors `[FRETM]`

```lua
stackSize = C_Item.GetItemMaxStackSize(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `stackSize` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemMaxStackSizeByID

**Versions:** all flavors `[FRETM]`

```lua
stackSize = C_Item.GetItemMaxStackSizeByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `stackSize` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemName

**Versions:** all flavors `[FRETM]`

```lua
itemName = C_Item.GetItemName(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemName` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNameByID

**Versions:** all flavors `[FRETM]`

```lua
itemName = C_Item.GetItemNameByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemName` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNumAddedSockets

**Versions:** all flavors `[FRETM]`

```lua
socketCount = C_Item.GetItemNumAddedSockets(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `socketCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemNumSockets

**Versions:** all flavors `[FRETM]`

```lua
socketCount = C_Item.GetItemNumSockets(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `socketCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQuality

**Versions:** all flavors `[FRETM]`

```lua
itemQuality = C_Item.GetItemQuality(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality?`](ItemQualities.md#itemquality) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQualityByID

**Versions:** all flavors `[FRETM]`

```lua
itemQuality = C_Item.GetItemQualityByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemQuality` | [`ItemQuality?`](ItemQualities.md#itemquality) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemQualityColor

**Versions:** all flavors `[FRETM]`

```lua
colorRGBR, colorRGBG, colorRGBB, qualityString = C_Item.GetItemQualityColor(quality)
```

| Argument | Type | Notes |
|---|---|---|
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

| Return | Type | Notes |
|---|---|---|
| `colorRGBR` | `number` |  |
| `colorRGBG` | `number` |  |
| `colorRGBB` | `number` |  |
| `qualityString` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSetInfo

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.GetItemSetInfo(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSpecInfo

**Versions:** all flavors `[FRETM]`

```lua
specTable = C_Item.GetItemSpecInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `specTable` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSpell

**Versions:** all flavors `[FRETM]`

```lua
spellName, spellID = C_Item.GetItemSpell(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `spellName` | `cstring` |  |
| `spellID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemStatDelta

**Versions:** Forever, Retail `[FR---]`

```lua
statTable = C_Item.GetItemStatDelta(itemLink1, itemLink2)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLink1` | `cstring` |  |
| `itemLink2` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `statTable` | `LuaValueVariant` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemStats

**Versions:** Forever, Retail `[FR---]`

```lua
statTable = C_Item.GetItemStats(itemLink)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `statTable` | `LuaValueVariant` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemSubClassInfo

**Versions:** all flavors `[FRETM]`

```lua
subClassName, subClassUsesInvType = C_Item.GetItemSubClassInfo(itemClassID, itemSubClassID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemClassID` | `number` |  |
| `itemSubClassID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `subClassName` | `cstring` |  |
| `subClassUsesInvType` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUniqueness

**Versions:** all flavors `[FRETM]`

```lua
limitCategory, limitMax = C_Item.GetItemUniqueness(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `limitCategory` | `number` |  |
| `limitMax` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUniquenessByID

**Versions:** all flavors `[FRETM]`

```lua
isUnique, limitCategoryName, limitCategoryCount, limitCategoryID = C_Item.GetItemUniquenessByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnique` | `bool` |  |
| `limitCategoryName` | `cstring?` |  |
| `limitCategoryCount` | `number?` |  |
| `limitCategoryID` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetItemUpgradeInfo

**Versions:** Forever, Retail `[FR---]`

```lua
itemUpgradeInfo = C_Item.GetItemUpgradeInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemUpgradeInfo` | [`ItemUpgradeInfo?`](#itemupgradeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetLimitedCurrencyItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
name, icon, quantity, maxQuantity, totalEarned = C_Item.GetLimitedCurrencyItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `quantity` | `number` |  |
| `maxQuantity` | `number` |  |
| `totalEarned` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetSetBonusesForSpecializationByItemID

**Versions:** Forever, Retail `[FR---]`

```lua
itemSetSpellIDs = C_Item.GetSetBonusesForSpecializationByItemID(specID, itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `specID` | `number` |  |
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemSetSpellIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Item.GetStackCount

**Versions:** all flavors `[FRETM]`

```lua
stackCount = C_Item.GetStackCount(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `stackCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.GetWeaponEnchantInfo

**Versions:** Forever, Retail `[FR---]`

```lua
enchants = C_Item.GetWeaponEnchantInfo(weaponSlot)
```

| Argument | Type | Notes |
|---|---|---|
| `weaponSlot` | [`WeaponSlot`](ItemConstants.md#weaponslot) |  |

| Return | Type | Notes |
|---|---|---|
| `enchants` | [`WeaponEnchantInfo[]`](#weaponenchantinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsAnimaItemByID

**Versions:** Forever, Retail `[FR---]`

```lua
isAnimaItem = C_Item.IsAnimaItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isAnimaItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsArtifactPowerItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsArtifactPowerItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsBound

**Versions:** all flavors `[FRETM]`

```lua
isBound = C_Item.IsBound(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isBound` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsBoundToAccountUntilEquip

**Versions:** Forever, Retail `[FR---]`

```lua
isBoundToAccountUntilEquip = C_Item.IsBoundToAccountUntilEquip(itemLocation)
```

> You can use IsItemBindToAccountUntilEquip instead if the item is not in your inventory

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isBoundToAccountUntilEquip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsConsumableItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsConsumableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCorruptedItem

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Item.IsCorruptedItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCosmeticItem

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Item.IsCosmeticItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCurioItem

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Item.IsCurioItem(itemInfo)
```

> Returns whether the item is a consumable curio that can be applied to a delves companion.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsCurrentItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsCurrentItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsDecorItem

**Versions:** Forever, Retail `[FR---]`

```lua
isDecor = C_Item.IsDecorItem(itemInfo)
```

> Returns whether the item is a consumable decor item.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isDecor` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsDressableItem

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
result = C_Item.IsDressableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Item.IsDressableItemByID

**Versions:** Forever, Retail `[FR---]`

```lua
isDressableItem = C_Item.IsDressableItemByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isDressableItem` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippableItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsEquippableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippedItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsEquippedItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsEquippedItemType

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsEquippedItemType(type)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsHarmfulItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsHarmfulItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsHelpfulItem

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsHelpfulItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemBindToAccount

**Versions:** Forever, Retail `[FR---]`

```lua
isItemBindToAccount = C_Item.IsItemBindToAccount(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemBindToAccount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemBindToAccountUntilEquip

**Versions:** Forever, Retail `[FR---]`

```lua
isItemBindToAccountUntilEquip = C_Item.IsItemBindToAccountUntilEquip(itemInfo)
```

> You can use IsBoundToAccountUntilEquip instead if the item exists in your inventory

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemBindToAccountUntilEquip` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemConduit

**Versions:** Forever, Retail `[FR---]`

```lua
isConduit = C_Item.IsItemConduit(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isConduit` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemConvertibleAndValidForPlayer

**Versions:** Forever, Retail `[FR---]`

```lua
isItemConvertibleAndValidForPlayer = C_Item.IsItemConvertibleAndValidForPlayer(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemConvertibleAndValidForPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorrupted

**Versions:** Forever, Retail `[FR---]`

```lua
isCorrupted = C_Item.IsItemCorrupted(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isCorrupted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorruptionRelated

**Versions:** Forever, Retail `[FR---]`

```lua
isCorruptionRelated = C_Item.IsItemCorruptionRelated(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isCorruptionRelated` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemCorruptionResistant

**Versions:** Forever, Retail `[FR---]`

```lua
isCorruptionResistant = C_Item.IsItemCorruptionResistant(itemLoc)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLoc` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isCorruptionResistant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemDataCached

**Versions:** all flavors `[FRETM]`

```lua
isCached = C_Item.IsItemDataCached(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemDataCachedByID

**Versions:** all flavors `[FRETM]`

```lua
isCached = C_Item.IsItemDataCachedByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isCached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemGUIDInInventory

**Versions:** Forever, Retail `[FR---]`

```lua
valid = C_Item.IsItemGUIDInInventory(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemInRange

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.IsItemInRange(itemInfo, targetToken)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `targetToken` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemKeystoneByID

**Versions:** Forever, Retail `[FR---]`

```lua
isKeystone = C_Item.IsItemKeystoneByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isKeystone` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsItemSpecificToPlayerClass

**Versions:** Forever, Retail `[FR---]`

```lua
isItemSpecificToPlayerClass = C_Item.IsItemSpecificToPlayerClass(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isItemSpecificToPlayerClass` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsLocked

**Versions:** all flavors `[FRETM]`

```lua
isLocked = C_Item.IsLocked(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `isLocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsRelicItem

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Item.IsRelicItem(itemInfo)
```

> Returns whether the item is a consumable relic  that can be applied to an artifact weapon.

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.IsUsableItem

**Versions:** all flavors `[FRETM]`

```lua
usable, noMana = C_Item.IsUsableItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `usable` | `bool` |  |
| `noMana` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ItemHasRange

**Versions:** all flavors `[FRETM]`

```lua
result = C_Item.ItemHasRange(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.LockItem

**Versions:** all flavors `[FRETM]`

```lua
C_Item.LockItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.LockItemByGUID

**Versions:** all flavors `[FRETM]`

```lua
C_Item.LockItemByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.PickupItem

**Versions:** all flavors `[FRETM]`

```lua
C_Item.PickupItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.ReplaceEnchant

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ReplaceEnchant()
```

### C_Item.ReplaceTradeEnchant

**Versions:** all flavors `[FRETM]`

```lua
C_Item.ReplaceTradeEnchant()
```

### C_Item.ReplaceTradeskillEnchant

**Versions:** Forever, Retail `[FR---]`

```lua
C_Item.ReplaceTradeskillEnchant()
```

### C_Item.RequestLoadItemData

**Versions:** all flavors `[FRETM]`

```lua
C_Item.RequestLoadItemData(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.RequestLoadItemDataByID

**Versions:** all flavors `[FRETM]`

```lua
C_Item.RequestLoadItemDataByID(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UnlockItem

**Versions:** all flavors `[FRETM]`

```lua
C_Item.UnlockItem(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UnlockItemByGUID

**Versions:** all flavors `[FRETM]`

```lua
C_Item.UnlockItemByGUID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Item.UseItemByName

**Versions:** all flavors `[FRETM]`

```lua
C_Item.UseItemByName(itemInfo, target?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `target` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTION_WILL_BIND_ITEM](#action_will_bind_item) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BIND_ENCHANT](#bind_enchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHARACTER_ITEM_FIXUP_NOTIFICATION](#character_item_fixup_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_BEFORE_USE](#confirm_before_use) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM](#convert_to_bind_to_account_confirm) | ✓ | ✓ | · | · | · |
| [DELETE_ITEM_CONFIRM](#delete_item_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [END_BOUND_TRADEABLE](#end_bound_tradeable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GET_ITEM_INFO_RECEIVED](#get_item_info_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_CHANGED](#item_changed) | ✓ | ✓ | · | · | · |
| [ITEM_CONVERSION_DATA_READY](#item_conversion_data_ready) | ✓ | ✓ | · | · | · |
| [ITEM_COUNT_CHANGED](#item_count_changed) | ✓ | ✓ | · | · | · |
| [ITEM_DATA_LOAD_RESULT](#item_data_load_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL](#merchant_confirm_trade_timer_removal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REPLACE_ENCHANT](#replace_enchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [REPLACE_TRADESKILL_ENCHANT](#replace_tradeskill_enchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_REPLACE_ENCHANT](#trade_replace_enchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [USE_BIND_CONFIRM](#use_bind_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [USE_NO_REFUND_CONFIRM](#use_no_refund_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WEAPON_ENCHANT_CHANGED](#weapon_enchant_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ACTION_WILL_BIND_ITEM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BIND_ENCHANT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHARACTER_ITEM_FIXUP_NOTIFICATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `fixupVersion` | `number` |  |

Flags: `SynchronousEvent`

### CONFIRM_BEFORE_USE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CONVERT_TO_BIND_TO_ACCOUNT_CONFIRM

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### DELETE_ITEM_CONFIRM

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `qualityID` | `number` |  |
| `bonding` | `number` |  |
| `questWarn` | `number` |  |
| `itemGUID` | `WOWGUID?` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `qualityID` | `number` |  |
| `bonding` | `number` |  |
| `questWarn` | `number` |  |

Flags: `SynchronousEvent`

### END_BOUND_TRADEABLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `reason` | `cstring` |  |

Flags: `SynchronousEvent`

### GET_ITEM_INFO_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### ITEM_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `previousHyperlink` | `string` |  |
| `newHyperlink` | `string` |  |

Flags: `SynchronousEvent`

### ITEM_CONVERSION_DATA_READY

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### ITEM_COUNT_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `UniqueEvent`

### ITEM_DATA_LOAD_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### MERCHANT_CONFIRM_TRADE_TIMER_REMOVAL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent`

### REPLACE_ENCHANT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `existingStr` | `cstring` |  |
| `replacementStr` | `cstring` |  |

Flags: `SynchronousEvent`

### REPLACE_TRADESKILL_ENCHANT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `existing` | `cstring` |  |
| `replacement` | `cstring` |  |

Flags: `SynchronousEvent`

### TRADE_REPLACE_ENCHANT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `existing` | `cstring` |  |
| `replacement` | `cstring` |  |

Flags: `SynchronousEvent`

### USE_BIND_CONFIRM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### USE_NO_REFUND_CONFIRM

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WEAPON_ENCHANT_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### ItemInfoResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemName` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `itemQuality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
| `itemLevel` | `number` |  |
| `itemMinLevel` | `number` |  |
| `itemType` | `cstring` |  |
| `itemSubType` | `cstring` |  |
| `itemStackCount` | `number` |  |
| `itemEquipLoc` | `cstring` |  |
| `itemTexture` | `fileID` |  |
| `sellPrice` | `number` |  |
| `classID` | `number` |  |
| `subclassID` | `number` |  |
| `bindType` | `number` |  |
| `expansionID` | `number` |  |
| `setID` | `number?` |  |
| `isCraftingReagent` | `bool` |  |
| `itemDescription` | `cstring` |  |

### ItemUpgradeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `currentLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `maxItemLevel` | `number` |  |
| `trackString` | `cstring?` |  |
| `trackStringID` | `number?` |  |

### WeaponEnchantInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `hasEnchant` | `bool` |  |
| `enchantType` | [`ItemEnchantType`](ItemConstants.md#itemenchanttype) |  |
| `timeLeft` | `number` |  |
| `charges` | `number` |  |
| `enchantID` | `number` |  |
| `enchantIconID` | `number` |  |
