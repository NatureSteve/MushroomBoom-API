# C_TooltipInfo

- **Present in:** all flavors
- **Namespace:** `C_TooltipInfo` (functions are called as `C_TooltipInfo.Name(...)`)
- **Blizzard system name(s):** TooltipInfo
- **Source file(s):** `TooltipInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAchievementByID](#c_tooltipinfogetachievementbyid) | ✓ | ✓ | · | · | · |
| [GetAction](#c_tooltipinfogetaction) | ✓ | ✓ | · | · | · |
| [GetArtifactItem](#c_tooltipinfogetartifactitem) | ✓ | ✓ | · | · | · |
| [GetArtifactPowerByID](#c_tooltipinfogetartifactpowerbyid) | ✓ | ✓ | · | · | · |
| [GetAzeriteEssence](#c_tooltipinfogetazeriteessence) | ✓ | ✓ | · | · | · |
| [GetAzeriteEssenceSlot](#c_tooltipinfogetazeriteessenceslot) | ✓ | ✓ | · | · | · |
| [GetAzeritePower](#c_tooltipinfogetazeritepower) | ✓ | ✓ | · | · | · |
| [GetBackpackToken](#c_tooltipinfogetbackpacktoken) | ✓ | ✓ | · | · | · |
| [GetBagItem](#c_tooltipinfogetbagitem) | ✓ | ✓ | · | · | · |
| [GetBagItemChild](#c_tooltipinfogetbagitemchild) | ✓ | ✓ | · | · | · |
| [GetBuybackItem](#c_tooltipinfogetbuybackitem) | ✓ | ✓ | · | · | · |
| [GetCompanionPet](#c_tooltipinfogetcompanionpet) | ✓ | ✓ | · | · | · |
| [GetConduit](#c_tooltipinfogetconduit) | ✓ | ✓ | · | · | · |
| [GetCurrencyByID](#c_tooltipinfogetcurrencybyid) | ✓ | ✓ | · | · | · |
| [GetCurrencyToken](#c_tooltipinfogetcurrencytoken) | ✓ | ✓ | · | · | · |
| [GetEnhancedConduit](#c_tooltipinfogetenhancedconduit) | ✓ | ✓ | · | · | · |
| [GetEquipmentSet](#c_tooltipinfogetequipmentset) | ✓ | ✓ | · | · | · |
| [GetExistingSocketGem](#c_tooltipinfogetexistingsocketgem) | ✓ | ✓ | · | · | · |
| [GetGuildBankItem](#c_tooltipinfogetguildbankitem) | ✓ | ✓ | · | · | · |
| [GetHeirloomByItemID](#c_tooltipinfogetheirloombyitemid) | ✓ | ✓ | · | · | · |
| [GetHyperlink](#c_tooltipinfogethyperlink) | ✓ | ✓ | · | · | · |
| [GetInboxItem](#c_tooltipinfogetinboxitem) | ✓ | ✓ | · | · | · |
| [GetInstanceLockEncountersComplete](#c_tooltipinfogetinstancelockencounterscomplete) | ✓ | ✓ | · | · | · |
| [GetInventoryItem](#c_tooltipinfogetinventoryitem) | ✓ | ✓ | · | · | · |
| [GetInventoryItemByID](#c_tooltipinfogetinventoryitembyid) | ✓ | ✓ | · | · | · |
| [GetItemByGUID](#c_tooltipinfogetitembyguid) | ✓ | ✓ | · | · | · |
| [GetItemByID](#c_tooltipinfogetitembyid) | ✓ | ✓ | · | · | · |
| [GetItemByItemModifiedAppearanceID](#c_tooltipinfogetitembyitemmodifiedappearanceid) | ✓ | ✓ | · | · | · |
| [GetItemInteractionItem](#c_tooltipinfogetiteminteractionitem) | ✓ | ✓ | · | · | · |
| [GetItemKey](#c_tooltipinfogetitemkey) | ✓ | ✓ | · | · | · |
| [GetLFGDungeonReward](#c_tooltipinfogetlfgdungeonreward) | ✓ | ✓ | · | · | · |
| [GetLFGDungeonShortageReward](#c_tooltipinfogetlfgdungeonshortagereward) | ✓ | ✓ | · | · | · |
| [GetLootCurrency](#c_tooltipinfogetlootcurrency) | ✓ | ✓ | · | · | · |
| [GetLootItem](#c_tooltipinfogetlootitem) | ✓ | ✓ | · | · | · |
| [GetLootRollItem](#c_tooltipinfogetlootrollitem) | ✓ | ✓ | · | · | · |
| [GetMawBuff](#c_tooltipinfogetmawbuff) | · | ✓ | · | · | · |
| [GetMerchantCostItem](#c_tooltipinfogetmerchantcostitem) | ✓ | ✓ | · | · | · |
| [GetMerchantItem](#c_tooltipinfogetmerchantitem) | ✓ | ✓ | · | · | · |
| [GetMinimapMouseover](#c_tooltipinfogetminimapmouseover) | ✓ | ✓ | · | · | · |
| [GetMountBySpellID](#c_tooltipinfogetmountbyspellid) | ✓ | ✓ | · | · | · |
| [GetOutfit](#c_tooltipinfogetoutfit) | ✓ | ✓ | · | · | · |
| [GetOwnedItemByID](#c_tooltipinfogetowneditembyid) | ✓ | ✓ | · | · | · |
| [GetPetAction](#c_tooltipinfogetpetaction) | ✓ | ✓ | · | · | · |
| [GetPossession](#c_tooltipinfogetpossession) | ✓ | ✓ | · | · | · |
| [GetPvpBrawl](#c_tooltipinfogetpvpbrawl) | ✓ | ✓ | · | · | · |
| [GetPvpTalent](#c_tooltipinfogetpvptalent) | ✓ | ✓ | · | · | · |
| [GetQuestCurrency](#c_tooltipinfogetquestcurrency) | ✓ | ✓ | · | · | · |
| [GetQuestItem](#c_tooltipinfogetquestitem) | ✓ | ✓ | · | · | · |
| [GetQuestLogCurrency](#c_tooltipinfogetquestlogcurrency) | ✓ | ✓ | · | · | · |
| [GetQuestLogItem](#c_tooltipinfogetquestlogitem) | ✓ | ✓ | · | · | · |
| [GetQuestLogSpecialItem](#c_tooltipinfogetquestlogspecialitem) | ✓ | ✓ | · | · | · |
| [GetQuestPartyProgress](#c_tooltipinfogetquestpartyprogress) | ✓ | ✓ | · | · | · |
| [GetRecipeRankInfo](#c_tooltipinfogetreciperankinfo) | ✓ | ✓ | · | · | · |
| [GetRecipeReagentItem](#c_tooltipinfogetrecipereagentitem) | ✓ | ✓ | · | · | · |
| [GetRecipeResultItem](#c_tooltipinfogetreciperesultitem) | ✓ | ✓ | · | · | · |
| [GetRecipeResultItemForOrder](#c_tooltipinfogetreciperesultitemfororder) | ✓ | ✓ | · | · | · |
| [GetRuneforgeResultItem](#c_tooltipinfogetruneforgeresultitem) | ✓ | ✓ | · | · | · |
| [GetSendMailItem](#c_tooltipinfogetsendmailitem) | ✓ | ✓ | · | · | · |
| [GetShapeshift](#c_tooltipinfogetshapeshift) | ✓ | ✓ | · | · | · |
| [GetSlottedKeystone](#c_tooltipinfogetslottedkeystone) | ✓ | ✓ | · | · | · |
| [GetSocketGem](#c_tooltipinfogetsocketgem) | ✓ | ✓ | · | · | · |
| [GetSocketedItem](#c_tooltipinfogetsocketeditem) | ✓ | ✓ | · | · | · |
| [GetSocketedRelic](#c_tooltipinfogetsocketedrelic) | ✓ | ✓ | · | · | · |
| [GetSpellBookItem](#c_tooltipinfogetspellbookitem) | ✓ | ✓ | · | · | · |
| [GetSpellByID](#c_tooltipinfogetspellbyid) | ✓ | ✓ | · | · | · |
| [GetTalent](#c_tooltipinfogettalent) | ✓ | ✓ | · | · | · |
| [GetTotem](#c_tooltipinfogettotem) | ✓ | ✓ | · | · | · |
| [GetToyByItemID](#c_tooltipinfogettoybyitemid) | ✓ | ✓ | · | · | · |
| [GetTradePlayerItem](#c_tooltipinfogettradeplayeritem) | ✓ | ✓ | · | · | · |
| [GetTradeTargetItem](#c_tooltipinfogettradetargetitem) | ✓ | ✓ | · | · | · |
| [GetTrainerService](#c_tooltipinfogettrainerservice) | ✓ | ✓ | · | · | · |
| [GetTraitEntry](#c_tooltipinfogettraitentry) | ✓ | ✓ | · | · | · |
| [GetUnit](#c_tooltipinfogetunit) | ✓ | ✓ | · | · | · |
| [GetUnitAura](#c_tooltipinfogetunitaura) | ✓ | ✓ | · | · | · |
| [GetUnitAuraByAuraInstanceID](#c_tooltipinfogetunitaurabyaurainstanceid) | ✓ | ✓ | · | · | · |
| [GetUnitBuff](#c_tooltipinfogetunitbuff) | ✓ | ✓ | · | · | · |
| [GetUnitBuffByAuraInstanceID](#c_tooltipinfogetunitbuffbyaurainstanceid) | ✓ | ✓ | · | · | · |
| [GetUnitDebuff](#c_tooltipinfogetunitdebuff) | ✓ | ✓ | · | · | · |
| [GetUnitDebuffByAuraInstanceID](#c_tooltipinfogetunitdebuffbyaurainstanceid) | ✓ | ✓ | · | · | · |
| [GetUpgradeItem](#c_tooltipinfogetupgradeitem) | ✓ | ✓ | · | · | · |
| [GetWeeklyReward](#c_tooltipinfogetweeklyreward) | ✓ | ✓ | · | · | · |
| [GetWorldCursor](#c_tooltipinfogetworldcursor) | ✓ | ✓ | · | · | · |
| [GetWorldLootObject](#c_tooltipinfogetworldlootobject) | ✓ | ✓ | · | · | · |

### C_TooltipInfo.GetAchievementByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetAchievementByID(achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAction

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetAction(actionID)
```

| Argument | Type | Notes |
|---|---|---|
| `actionID` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetArtifactItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetArtifactItem()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetArtifactPowerByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetArtifactPowerByID(powerID)
```

| Argument | Type | Notes |
|---|---|---|
| `powerID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeriteEssence

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetAzeriteEssence(essenceID, rank?)
```

| Argument | Type | Notes |
|---|---|---|
| `essenceID` | `number` |  |
| `rank` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeriteEssenceSlot

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetAzeriteEssenceSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | [`AzeriteEssenceSlot`](AzeriteConstants.md#azeriteessenceslot) |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetAzeritePower

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetAzeritePower(itemID, itemLevel, powerID, owningItemLink?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` |  |
| `powerID` | `number` |  |
| `owningItemLink` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBackpackToken

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetBackpackToken(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBagItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetBagItem(bagIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBagItemChild

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetBagItemChild(bagIndex, slotIndex, equipSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `bagIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |
| `equipSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetBuybackItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetBuybackItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCompanionPet

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetCompanionPet(petGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `petGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetConduit

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetConduit(conduitID, conduitRank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCurrencyByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetCurrencyByID(currencyID, amount?)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `amount` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetCurrencyToken

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetCurrencyToken(tokenIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `tokenIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetEnhancedConduit

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetEnhancedConduit(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetEquipmentSet

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetEquipmentSet(setID)
```

| Argument | Type | Notes |
|---|---|---|
| `setID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetExistingSocketGem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetExistingSocketGem(index, toDestroy?)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `toDestroy` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetGuildBankItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetGuildBankItem(tab, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `tab` | `luaIndex` |  |
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetHeirloomByItemID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetHeirloomByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetHyperlink

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetHyperlink(hyperlink, optionalArg1?, optionalArg2?, hideVendorPrice?)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |
| `optionalArg1` | `number?` |  |
| `optionalArg2` | `number?` |  |
| `hideVendorPrice` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInboxItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetInboxItem(messageIndex, attachmentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `messageIndex` | `luaIndex` |  |
| `attachmentIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInstanceLockEncountersComplete

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetInstanceLockEncountersComplete(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInventoryItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetInventoryItem(unit, slot, hideUselessStats?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `slot` | `luaIndex` |  |
| `hideUselessStats` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetInventoryItemByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetInventoryItemByID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByGUID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetItemByGUID(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetItemByID(itemID, quality?, itemContext?, treasureContextLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quality` | `number?` |  |
| `itemContext` | `number?` |  |
| `treasureContextLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemByItemModifiedAppearanceID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetItemByItemModifiedAppearanceID(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetItemInteractionItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetItemInteractionItem()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetItemKey

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetItemKey(itemID, itemLevel, itemSuffix, requiredLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemLevel` | `number` |  |
| `itemSuffix` | `number` |  |
| `requiredLevel` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLFGDungeonReward

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetLFGDungeonReward(dungeonID, lootIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `lootIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLFGDungeonShortageReward

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetLFGDungeonShortageReward(dungeonID, shortageSeverity, lootIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `dungeonID` | `number` |  |
| `shortageSeverity` | `luaIndex` |  |
| `lootIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetLootCurrency(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetLootItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetLootRollItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetLootRollItem(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMawBuff

**Versions:** Retail `[-R---]`

```lua
data = C_TooltipInfo.GetMawBuff(index)
```

> Returns tooltip data for the player's MAW buff at the given index.

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMerchantCostItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetMerchantCostItem(slot, costIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |
| `costIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMerchantItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetMerchantItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetMinimapMouseover

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetMinimapMouseover()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetMountBySpellID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetMountBySpellID(spellID, checkIndoors?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `checkIndoors` | `bool?` | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_TooltipInfo.GetOutfit

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetOutfit(outfitID)
```

| Argument | Type | Notes |
|---|---|---|
| `outfitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetOwnedItemByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetOwnedItemByID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPetAction

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetPetAction(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPossession

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetPossession(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPvpBrawl

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetPvpBrawl(isSpecial?)
```

| Argument | Type | Notes |
|---|---|---|
| `isSpecial` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetPvpTalent

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetPvpTalent(talentID, isInspect?, groupIndex?, talentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `isInspect` | `bool?` |  |
| `groupIndex` | `luaIndex?` |  |
| `talentIndex` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestCurrency(type, currencyIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `currencyIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestItem(type, itemIndex, allowCollectionText?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `itemIndex` | `luaIndex` |  |
| `allowCollectionText` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestLogCurrency(type, currencyIndex, questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `currencyIndex` | `luaIndex` |  |
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestLogItem(type, itemIndex, questID?, allowCollectionText?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `cstring` |  |
| `itemIndex` | `luaIndex` |  |
| `questID` | `number?` |  |
| `allowCollectionText` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestLogSpecialItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestLogSpecialItem(questIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetQuestPartyProgress

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetQuestPartyProgress(questID, omitTitle?, ignoreActivePlayer?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `omitTitle` | `bool?` |  |
| `ignoreActivePlayer` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeRankInfo

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetRecipeRankInfo(recipeID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeReagentItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetRecipeReagentItem(recipeSpellID, dataSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `dataSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeResultItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetRecipeResultItem(recipeID, reagentInfos?, recraftItemGUID?, recipeLevel?, overrideQualityID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `reagentInfos` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `recraftItemGUID` | `WOWGUID?` |  |
| `recipeLevel` | `luaIndex?` |  |
| `overrideQualityID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRecipeResultItemForOrder

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetRecipeResultItemForOrder(recipeID, reagentInfos?, orderID?, recipeLevel?, overrideQualityID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `reagentInfos` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `orderID` | `BigUInteger?` |  |
| `recipeLevel` | `luaIndex?` |  |
| `overrideQualityID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetRuneforgeResultItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetRuneforgeResultItem(itemGUID, itemLevel, powerID?, modifiers?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `itemLevel` | `number` |  |
| `powerID` | `number?` |  |
| `modifiers` | `number[]?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSendMailItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSendMailItem(attachmentIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `attachmentIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetShapeshift

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetShapeshift(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSlottedKeystone

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSlottedKeystone()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetSocketGem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSocketGem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSocketedItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSocketedItem()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetSocketedRelic

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSocketedRelic(slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSpellBookItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSpellBookItem(spellBookItemSlotIndex, spellBookItemSpellBank)
```

| Argument | Type | Notes |
|---|---|---|
| `spellBookItemSlotIndex` | `luaIndex` |  |
| `spellBookItemSpellBank` | [`SpellBookSpellBank`](SpellBookConstants.md#spellbookspellbank) |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetSpellByID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetSpellByID(spellID, isPet?, showSubtext?, dontOverride?, difficultyID?, isLink?)
```

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `isPet` | `bool?` | NeverSecret |
| `showSubtext` | `bool?` | NeverSecret |
| `dontOverride` | `bool?` | NeverSecret |
| `difficultyID` | `number?` | NeverSecret |
| `isLink` | `bool?` | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenTainted`

### C_TooltipInfo.GetTalent

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTalent(talentID, isInspect?, groupIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |
| `isInspect` | `bool?` |  |
| `groupIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTotem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTotem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetToyByItemID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetToyByItemID(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTradePlayerItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTradePlayerItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTradeTargetItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTradeTargetItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTrainerService

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTrainerService(serviceIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `serviceIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetTraitEntry

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetTraitEntry(entryID, rank?)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnit

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnit(unit, hideStatus?)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitTokenPvPRestrictedForAddOns` |  |
| `hideStatus` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitAura

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitAura(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` | NeverSecret |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitAuraByAuraInstanceID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitAuraByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

> Obtains aura info like other functions with the caveat that the filters will always at least include the typically mutually exclusive HELPFUL|HARMFUL regardless of what the argument value is set to

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitBuff

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitBuff(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitBuffByAuraInstanceID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitBuffByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitDebuff

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitDebuff(unitToken, index, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `index` | `luaIndex` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUnitDebuffByAuraInstanceID

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUnitDebuffByAuraInstanceID(unitToken, auraInstanceID, filter?)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitTokenRestrictedForAddOns` |  |
| `auraInstanceID` | `number` |  |
| `filter` | `AuraFilters?` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `RequiresUnitAuraAccess`, `SecretWhenUnitAuraRestricted`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetUpgradeItem

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetUpgradeItem()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetWeeklyReward

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetWeeklyReward(itemDBID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemDBID` | `WeeklyRewardItemDBID` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipInfo.GetWorldCursor

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetWorldCursor()
```

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`

### C_TooltipInfo.GetWorldLootObject

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_TooltipInfo.GetWorldLootObject(unitTokenString)
```

| Argument | Type | Notes |
|---|---|---|
| `unitTokenString` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | `TooltipData` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HIDE_HYPERLINK_TOOLTIP](#hide_hyperlink_tooltip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_HYPERLINK_TOOLTIP](#show_hyperlink_tooltip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOOLTIP_DATA_UPDATE](#tooltip_data_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HIDE_HYPERLINK_TOOLTIP

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SHOW_HYPERLINK_TOOLTIP

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |

Flags: `SynchronousEvent`

### TOOLTIP_DATA_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `dataInstanceID` | `number?` |  |

> Sends an update to the UI that a sparse or cache lookup has resolved
Flags: `UniqueEvent`
