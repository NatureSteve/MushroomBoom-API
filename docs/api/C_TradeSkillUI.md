# C_TradeSkillUI

- **Present in:** all flavors
- **Namespace:** `C_TradeSkillUI` (functions are called as `C_TradeSkillUI.Name(...)`)
- **Blizzard system name(s):** TradeSkillUI
- **Source file(s):** `TradeSkillUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanStoreEnchantInItem](#c_tradeskilluicanstoreenchantinitem) | ✓ | · | · | · |
| [CancelProfessionRespec](#c_tradeskilluicancelprofessionrespec) | ✓ | · | · | · |
| [CheckRespecNPC](#c_tradeskilluicheckrespecnpc) | ✓ | · | · | · |
| [CloseTradeSkill](#c_tradeskilluiclosetradeskill) | ✓ | · | · | · |
| [ConfirmProfessionRespec](#c_tradeskilluiconfirmprofessionrespec) | ✓ | · | · | · |
| [CraftEnchant](#c_tradeskilluicraftenchant) | ✓ | · | · | · |
| [CraftRecipe](#c_tradeskilluicraftrecipe) | ✓ | · | · | · |
| [CraftSalvage](#c_tradeskilluicraftsalvage) | ✓ | · | · | · |
| [DoesRecraftingRecipeAcceptItem](#c_tradeskilluidoesrecraftingrecipeacceptitem) | ✓ | · | · | · |
| [GetAllProfessionTradeSkillLines](#c_tradeskilluigetallprofessiontradeskilllines) | ✓ | · | · | · |
| [GetBaseProfessionInfo](#c_tradeskilluigetbaseprofessioninfo) | ✓ | · | · | · |
| [GetChildProfessionInfo](#c_tradeskilluigetchildprofessioninfo) | ✓ | · | · | · |
| [GetChildProfessionInfos](#c_tradeskilluigetchildprofessioninfos) | ✓ | · | · | · |
| [GetConcentrationCurrencyID](#c_tradeskilluigetconcentrationcurrencyid) | ✓ | · | · | · |
| [GetCraftableCount](#c_tradeskilluigetcraftablecount) | ✓ | · | · | · |
| [GetCraftingOperationInfo](#c_tradeskilluigetcraftingoperationinfo) | ✓ | · | · | · |
| [GetCraftingOperationInfoForOrder](#c_tradeskilluigetcraftingoperationinfofororder) | ✓ | · | · | · |
| [GetCraftingReagentBonusText](#c_tradeskilluigetcraftingreagentbonustext) | ✓ | · | · | · |
| [GetCraftingTargetItems](#c_tradeskilluigetcraftingtargetitems) | ✓ | · | · | · |
| [GetDependentReagents](#c_tradeskilluigetdependentreagents) | ✓ | · | · | · |
| [GetEnchantItems](#c_tradeskilluigetenchantitems) | ✓ | · | · | · |
| [GetFactionSpecificOutputItem](#c_tradeskilluigetfactionspecificoutputitem) | ✓ | · | · | · |
| [GetGatheringOperationInfo](#c_tradeskilluigetgatheringoperationinfo) | ✓ | · | · | · |
| [GetHideUnownedFlags](#c_tradeskilluigethideunownedflags) | ✓ | · | · | · |
| [GetItemCraftedQualityByItemInfo](#c_tradeskilluigetitemcraftedqualitybyiteminfo) | ✓ | · | · | · |
| [GetItemCraftedQualityInfo](#c_tradeskilluigetitemcraftedqualityinfo) | ✓ | · | · | · |
| [GetItemReagentQualityByItemInfo](#c_tradeskilluigetitemreagentqualitybyiteminfo) | ✓ | · | · | · |
| [GetItemReagentQualityInfo](#c_tradeskilluigetitemreagentqualityinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetItemSlotModifications](#c_tradeskilluigetitemslotmodifications) | ✓ | · | · | · |
| [GetItemSlotModificationsForOrder](#c_tradeskilluigetitemslotmodificationsfororder) | ✓ | · | · | · |
| [GetOriginalCraftRecipeID](#c_tradeskilluigetoriginalcraftrecipeid) | ✓ | · | · | · |
| [GetProfessionByInventorySlot](#c_tradeskilluigetprofessionbyinventoryslot) | ✓ | · | · | · |
| [GetProfessionChildSkillLineID](#c_tradeskilluigetprofessionchildskilllineid) | ✓ | · | · | · |
| [GetProfessionForCursorItem](#c_tradeskilluigetprofessionforcursoritem) | ✓ | · | · | · |
| [GetProfessionInfoByRecipeID](#c_tradeskilluigetprofessioninfobyrecipeid) | ✓ | · | · | · |
| [GetProfessionInfoBySkillLineID](#c_tradeskilluigetprofessioninfobyskilllineid) | ✓ | · | · | · |
| [GetProfessionInventorySlots](#c_tradeskilluigetprofessioninventoryslots) | ✓ | · | · | · |
| [GetProfessionNameForSkillLineAbility](#c_tradeskilluigetprofessionnameforskilllineability) | ✓ | · | · | · |
| [GetProfessionSkillLineID](#c_tradeskilluigetprofessionskilllineid) | ✓ | · | · | · |
| [GetProfessionSlots](#c_tradeskilluigetprofessionslots) | ✓ | · | · | · |
| [GetProfessionSpells](#c_tradeskilluigetprofessionspells) | ✓ | · | · | · |
| [GetQualitiesForRecipe](#c_tradeskilluigetqualitiesforrecipe) | ✓ | · | · | · |
| [GetReagentDifficultyText](#c_tradeskilluigetreagentdifficultytext) | ✓ | · | · | · |
| [GetReagentSlotStatus](#c_tradeskilluigetreagentslotstatus) | ✓ | · | · | · |
| [GetRecipeDescription](#c_tradeskilluigetrecipedescription) | ✓ | · | · | · |
| [GetRecipeInfo](#c_tradeskilluigetrecipeinfo) | ✓ | · | · | · |
| [GetRecipeInfoForSkillLineAbility](#c_tradeskilluigetrecipeinfoforskilllineability) | ✓ | · | · | · |
| [GetRecipeItemQualityInfo](#c_tradeskilluigetrecipeitemqualityinfo) | ✓ | · | · | · |
| [GetRecipeOutputItemData](#c_tradeskilluigetrecipeoutputitemdata) | ✓ | · | · | · |
| [GetRecipeQualityItemIDs](#c_tradeskilluigetrecipequalityitemids) | ✓ | · | · | · |
| [GetRecipeQualityReagentLink](#c_tradeskilluigetrecipequalityreagentlink) | ✓ | · | · | · |
| [GetRecipeRequirements](#c_tradeskilluigetreciperequirements) | ✓ | · | · | · |
| [GetRecipeSchematic](#c_tradeskilluigetrecipeschematic) | ✓ | · | · | · |
| [GetRecipesTracked](#c_tradeskilluigetrecipestracked) | ✓ | · | · | · |
| [GetRecraftItems](#c_tradeskilluigetrecraftitems) | ✓ | · | · | · |
| [GetRecraftRemovalWarnings](#c_tradeskilluigetrecraftremovalwarnings) | ✓ | · | · | · |
| [GetRemainingRecasts](#c_tradeskilluigetremainingrecasts) | ✓ | · | · | · |
| [GetSalvagableItemIDs](#c_tradeskilluigetsalvagableitemids) | ✓ | · | · | · |
| [GetShowLearned](#c_tradeskilluigetshowlearned) | ✓ | · | · | · |
| [GetShowUnlearned](#c_tradeskilluigetshowunlearned) | ✓ | · | · | · |
| [GetSkillLineForGear](#c_tradeskilluigetskilllineforgear) | ✓ | · | · | · |
| [GetSourceTypeFilter](#c_tradeskilluigetsourcetypefilter) | ✓ | · | · | · |
| [GetTradeSkillDisplayName](#c_tradeskilluigettradeskilldisplayname) | ✓ | ✓ | ✓ | ✓ |
| [GetTradeSkillTexture](#c_tradeskilluigettradeskilltexture) | · | ✓ | ✓ | ✓ |
| [HasFavoriteOrderRecipes](#c_tradeskilluihasfavoriteorderrecipes) | ✓ | · | · | · |
| [IsEnchantTargetValid](#c_tradeskilluiisenchanttargetvalid) | ✓ | · | · | · |
| [IsGuildTradeSkillsEnabled](#c_tradeskilluiisguildtradeskillsenabled) | ✓ | ✓ | ✓ | ✓ |
| [IsNPCCrafting](#c_tradeskilluiisnpccrafting) | ✓ | · | · | · |
| [IsNearProfessionSpellFocus](#c_tradeskilluiisnearprofessionspellfocus) | ✓ | · | · | · |
| [IsOriginalCraftRecipeLearned](#c_tradeskilluiisoriginalcraftrecipelearned) | ✓ | · | · | · |
| [IsRecipeFirstCraft](#c_tradeskilluiisrecipefirstcraft) | ✓ | · | · | · |
| [IsRecipeInBaseSkillLine](#c_tradeskilluiisrecipeinbaseskillline) | ✓ | · | · | · |
| [IsRecipeInSkillLine](#c_tradeskilluiisrecipeinskillline) | ✓ | · | · | · |
| [IsRecipeProfessionLearned](#c_tradeskilluiisrecipeprofessionlearned) | ✓ | · | · | · |
| [IsRecipeTracked](#c_tradeskilluiisrecipetracked) | ✓ | · | · | · |
| [IsRecraftItemEquipped](#c_tradeskilluiisrecraftitemequipped) | ✓ | · | · | · |
| [IsRecraftReagentValid](#c_tradeskilluiisrecraftreagentvalid) | ✓ | · | · | · |
| [IsRuneforging](#c_tradeskilluiisruneforging) | ✓ | · | · | · |
| [OpenRecipe](#c_tradeskilluiopenrecipe) | ✓ | · | · | · |
| [OpenTradeSkill](#c_tradeskilluiopentradeskill) | ✓ | · | · | · |
| [RecraftLimitCategoryValid](#c_tradeskilluirecraftlimitcategoryvalid) | ✓ | · | · | · |
| [RecraftRecipe](#c_tradeskilluirecraftrecipe) | ✓ | · | · | · |
| [RecraftRecipeForOrder](#c_tradeskilluirecraftrecipefororder) | ✓ | · | · | · |
| [SetOnlyShowAvailableForOrders](#c_tradeskilluisetonlyshowavailablefororders) | ✓ | · | · | · |
| [SetProfessionChildSkillLineID](#c_tradeskilluisetprofessionchildskilllineid) | ✓ | · | · | · |
| [SetRecipeTracked](#c_tradeskilluisetrecipetracked) | ✓ | · | · | · |
| [SetShowLearned](#c_tradeskilluisetshowlearned) | ✓ | · | · | · |
| [SetShowUnlearned](#c_tradeskilluisetshowunlearned) | ✓ | · | · | · |
| [SetSourceTypeFilter](#c_tradeskilluisetsourcetypefilter) | ✓ | · | · | · |

### C_TradeSkillUI.CanStoreEnchantInItem

**Versions:** Retail `[R---]`

```lua
canStore = C_TradeSkillUI.CanStoreEnchantInItem(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `canStore` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CancelProfessionRespec

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.CancelProfessionRespec()
```

### C_TradeSkillUI.CheckRespecNPC

**Versions:** Retail `[R---]`

```lua
canInteract = C_TradeSkillUI.CheckRespecNPC()
```

| Return | Type | Notes |
|---|---|---|
| `canInteract` | `bool` |  |

### C_TradeSkillUI.CloseTradeSkill

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.CloseTradeSkill()
```

### C_TradeSkillUI.ConfirmProfessionRespec

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.ConfirmProfessionRespec()
```

### C_TradeSkillUI.CraftEnchant

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.CraftEnchant(recipeSpellID, numCasts, craftingReagents?, itemTarget?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `itemTarget` | `ItemLocation (ItemLocationMixin)?` |  |
| `applyConcentration` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CraftRecipe

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.CraftRecipe(recipeSpellID, numCasts, craftingReagents?, recipeLevel?, orderID?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `recipeLevel` | `luaIndex?` |  |
| `orderID` | `BigUInteger?` |  |
| `applyConcentration` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CraftSalvage

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.CraftSalvage(recipeSpellID, numCasts, itemTarget, craftingReagents?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `numCasts` | `number` | default `1` |
| `itemTarget` | `ItemLocation (ItemLocationMixin)` |  |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `applyConcentration` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.DoesRecraftingRecipeAcceptItem

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.DoesRecraftingRecipeAcceptItem(itemLocation, recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetAllProfessionTradeSkillLines

**Versions:** Retail `[R---]`

```lua
skillLineID = C_TradeSkillUI.GetAllProfessionTradeSkillLines()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number[]` |  |

### C_TradeSkillUI.GetBaseProfessionInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetBaseProfessionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetChildProfessionInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetChildProfessionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetChildProfessionInfos

**Versions:** Retail `[R---]`

```lua
infos = C_TradeSkillUI.GetChildProfessionInfos()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`ProfessionInfo[]`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetConcentrationCurrencyID

**Versions:** Retail `[R---]`

```lua
currencyType = C_TradeSkillUI.GetConcentrationCurrencyID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftableCount

**Versions:** Retail `[R---]`

```lua
numAvailable = C_TradeSkillUI.GetCraftableCount(recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `numAvailable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingOperationInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetCraftingOperationInfo(recipeID, craftingReagents, allocationItemGUID?, applyConcentration)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `allocationItemGUID` | `WOWGUID?` |  |
| `applyConcentration` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingOperationInfo?`](TradeSkillUITypes.md#craftingoperationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingOperationInfoForOrder

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetCraftingOperationInfoForOrder(recipeID, craftingReagents, orderID, applyConcentration)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `orderID` | `BigUInteger` |  |
| `applyConcentration` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingOperationInfo?`](TradeSkillUITypes.md#craftingoperationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingReagentBonusText

**Versions:** Retail `[R---]`

```lua
bonusText = C_TradeSkillUI.GetCraftingReagentBonusText(recipeSpellID, craftingReagentIndex, craftingReagents, allocationItemGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `craftingReagentIndex` | `luaIndex` |  |
| `craftingReagents` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `allocationItemGUID` | `WOWGUID?` |  |

| Return | Type | Notes |
|---|---|---|
| `bonusText` | `string[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetCraftingTargetItems

**Versions:** Retail `[R---]`

```lua
items = C_TradeSkillUI.GetCraftingTargetItems(itemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `items` | [`CraftingTargetItem[]`](TradeSkillUITypes.md#craftingtargetitem) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetDependentReagents

**Versions:** Retail `[R---]`

```lua
reagents = C_TradeSkillUI.GetDependentReagents(reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](TradeSkillUITypes.md#craftingreagent) |  |

| Return | Type | Notes |
|---|---|---|
| `reagents` | [`CraftingReagent[]`](TradeSkillUITypes.md#craftingreagent) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetEnchantItems

**Versions:** Retail `[R---]`

```lua
items = C_TradeSkillUI.GetEnchantItems(recipeID, craftingReagents?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `items` | `WOWGUID[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetFactionSpecificOutputItem

**Versions:** Retail `[R---]`

```lua
itemID = C_TradeSkillUI.GetFactionSpecificOutputItem(recipeSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetGatheringOperationInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetGatheringOperationInfo(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`GatheringOperationInfo?`](TradeSkillUITypes.md#gatheringoperationinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetHideUnownedFlags

**Versions:** Retail `[R---]`

```lua
cannotModifyHideUnowned, alwaysShowUnowned = C_TradeSkillUI.GetHideUnownedFlags(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `cannotModifyHideUnowned` | `bool` |  |
| `alwaysShowUnowned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemCraftedQualityByItemInfo

**Versions:** Retail `[R---]`

```lua
quality = C_TradeSkillUI.GetItemCraftedQualityByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `quality` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemCraftedQualityInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetItemCraftedQualityInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo?`](TradeSkillUITypes.md#craftingqualityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemReagentQualityByItemInfo

**Versions:** Retail `[R---]`

```lua
quality = C_TradeSkillUI.GetItemReagentQualityByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `quality` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemReagentQualityInfo

**Versions:** all flavors `[RETM]`

**Signature in Retail:**

```lua
info = C_TradeSkillUI.GetItemReagentQualityInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo?`](TradeSkillUITypes.md#craftingqualityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Era, TBC, MoP:**

```lua
info = C_TradeSkillUI.GetItemReagentQualityInfo(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo?`](TradeSkillUITypes.md#craftingqualityinfo) |  |

### C_TradeSkillUI.GetItemSlotModifications

**Versions:** Retail `[R---]`

```lua
slotMods = C_TradeSkillUI.GetItemSlotModifications(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `slotMods` | [`CraftingItemSlotModification[]`](TradeSkillUITypes.md#craftingitemslotmodification) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetItemSlotModificationsForOrder

**Versions:** Retail `[R---]`

```lua
slotMods = C_TradeSkillUI.GetItemSlotModificationsForOrder(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

| Return | Type | Notes |
|---|---|---|
| `slotMods` | [`CraftingItemSlotModification[]`](TradeSkillUITypes.md#craftingitemslotmodification) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetOriginalCraftRecipeID

**Versions:** Retail `[R---]`

```lua
recipeID, skillLineAbilityID = C_TradeSkillUI.GetOriginalCraftRecipeID(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `recipeID` | `number?` |  |
| `skillLineAbilityID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionByInventorySlot

**Versions:** Retail `[R---]`

```lua
profession = C_TradeSkillUI.GetProfessionByInventorySlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `profession` | [`Profession?`](ProfessionConstants.md#profession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionChildSkillLineID

**Versions:** Retail `[R---]`

```lua
skillLineID = C_TradeSkillUI.GetProfessionChildSkillLineID()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

### C_TradeSkillUI.GetProfessionForCursorItem

**Versions:** Retail `[R---]`

```lua
profession = C_TradeSkillUI.GetProfessionForCursorItem()
```

| Return | Type | Notes |
|---|---|---|
| `profession` | [`Profession?`](ProfessionConstants.md#profession) |  |

### C_TradeSkillUI.GetProfessionInfoByRecipeID

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetProfessionInfoByRecipeID(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionInfoBySkillLineID

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetProfessionInfoBySkillLineID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionInventorySlots

**Versions:** Retail `[R---]`

```lua
invSlots = C_TradeSkillUI.GetProfessionInventorySlots()
```

| Return | Type | Notes |
|---|---|---|
| `invSlots` | `InventorySlots[]` |  |

### C_TradeSkillUI.GetProfessionNameForSkillLineAbility

**Versions:** Retail `[R---]`

```lua
professionNmae = C_TradeSkillUI.GetProfessionNameForSkillLineAbility(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `professionNmae` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSkillLineID

**Versions:** Retail `[R---]`

```lua
skillLineID = C_TradeSkillUI.GetProfessionSkillLineID(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSlots

**Versions:** Retail `[R---]`

```lua
slots = C_TradeSkillUI.GetProfessionSlots(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

| Return | Type | Notes |
|---|---|---|
| `slots` | `luaIndex[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetProfessionSpells

**Versions:** Retail `[R---]`

```lua
knownSpells = C_TradeSkillUI.GetProfessionSpells(professionID, skillLineID?)
```

| Argument | Type | Notes |
|---|---|---|
| `professionID` | `number` |  |
| `skillLineID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `knownSpells` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetQualitiesForRecipe

**Versions:** Retail `[R---]`

```lua
qualityIDs = C_TradeSkillUI.GetQualitiesForRecipe(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `qualityIDs` | `number[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetReagentDifficultyText

**Versions:** Retail `[R---]`

```lua
bonusText = C_TradeSkillUI.GetReagentDifficultyText(craftingReagentIndex, craftingReagents)
```

| Argument | Type | Notes |
|---|---|---|
| `craftingReagentIndex` | `luaIndex` |  |
| `craftingReagents` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `bonusText` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetReagentSlotStatus

**Versions:** Retail `[R---]`

```lua
locked, lockedReason = C_TradeSkillUI.GetReagentSlotStatus(mcrSlotID, recipeSpellID, skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `mcrSlotID` | `number` |  |
| `recipeSpellID` | `number` |  |
| `skillLineAbilityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `locked` | `bool` |  |
| `lockedReason` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeDescription

**Versions:** Retail `[R---]`

```lua
description = C_TradeSkillUI.GetRecipeDescription(recipeID, craftingReagents, allocationItemGUID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `craftingReagents` | [`CraftingReagentInfo[]`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `allocationItemGUID` | `WOWGUID?` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeInfo

**Versions:** Retail `[R---]`

```lua
recipeInfo = C_TradeSkillUI.GetRecipeInfo(recipeSpellID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `recipeInfo` | [`TradeSkillRecipeInfo?`](TradeSkillUITypes.md#tradeskillrecipeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeInfoForSkillLineAbility

**Versions:** Retail `[R---]`

```lua
recipeInfo = C_TradeSkillUI.GetRecipeInfoForSkillLineAbility(skillLineAbilityID, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `recipeInfo` | [`TradeSkillRecipeInfo?`](TradeSkillUITypes.md#tradeskillrecipeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeItemQualityInfo

**Versions:** Retail `[R---]`

```lua
info = C_TradeSkillUI.GetRecipeItemQualityInfo(recipeID, quality)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `quality` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingQualityInfo?`](TradeSkillUITypes.md#craftingqualityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeOutputItemData

**Versions:** Retail `[R---]`

```lua
outputInfo = C_TradeSkillUI.GetRecipeOutputItemData(recipeSpellID, reagents?, allocationItemGUID?, overrideQualityID?, recraftOrderID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `reagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `allocationItemGUID` | `WOWGUID?` |  |
| `overrideQualityID` | `number?` |  |
| `recraftOrderID` | `BigUInteger?` |  |

| Return | Type | Notes |
|---|---|---|
| `outputInfo` | [`CraftingRecipeOutputInfo`](TradeSkillUITypes.md#craftingrecipeoutputinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeQualityItemIDs

**Versions:** Retail `[R---]`

```lua
qualityItemIDs = C_TradeSkillUI.GetRecipeQualityItemIDs(recipeSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `qualityItemIDs` | `number[]?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeQualityReagentLink

**Versions:** Retail `[R---]`

```lua
link = C_TradeSkillUI.GetRecipeQualityReagentLink(recipeID, dataSlotIndex, qualityIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `dataSlotIndex` | `luaIndex` |  |
| `qualityIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeRequirements

**Versions:** Retail `[R---]`

```lua
requirements = C_TradeSkillUI.GetRecipeRequirements(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `requirements` | [`CraftingRecipeRequirement[]`](TradeSkillUITypes.md#craftingreciperequirement) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipeSchematic

**Versions:** Retail `[R---]`

```lua
schematic = C_TradeSkillUI.GetRecipeSchematic(recipeSpellID, isRecraft, recipeLevel?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |
| `isRecraft` | `bool` |  |
| `recipeLevel` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `schematic` | [`CraftingRecipeSchematic`](TradeSkillUITypes.md#craftingrecipeschematic) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecipesTracked

**Versions:** Retail `[R---]`

```lua
recipeIDs = C_TradeSkillUI.GetRecipesTracked(isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `isRecraft` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `recipeIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecraftItems

**Versions:** Retail `[R---]`

```lua
items = C_TradeSkillUI.GetRecraftItems(recipeID?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `items` | `WOWGUID[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRecraftRemovalWarnings

**Versions:** Retail `[R---]`

```lua
warnings = C_TradeSkillUI.GetRecraftRemovalWarnings(itemGUID, replacedReagents)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `replacedReagents` | [`CraftingReagent[]`](TradeSkillUITypes.md#craftingreagent) |  |

| Return | Type | Notes |
|---|---|---|
| `warnings` | `cstring[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetRemainingRecasts

**Versions:** Retail `[R---]`

```lua
remaining = C_TradeSkillUI.GetRemainingRecasts()
```

| Return | Type | Notes |
|---|---|---|
| `remaining` | `number` |  |

### C_TradeSkillUI.GetSalvagableItemIDs

**Versions:** Retail `[R---]`

```lua
itemIDs = C_TradeSkillUI.GetSalvagableItemIDs(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetShowLearned

**Versions:** Retail `[R---]`

```lua
flag = C_TradeSkillUI.GetShowLearned()
```

| Return | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetShowUnlearned

**Versions:** Retail `[R---]`

```lua
flag = C_TradeSkillUI.GetShowUnlearned()
```

| Return | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetSkillLineForGear

**Versions:** Retail `[R---]`

```lua
skillLineID = C_TradeSkillUI.GetSkillLineForGear(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetSourceTypeFilter

**Versions:** Retail `[R---]`

```lua
sourceTypeFilter = C_TradeSkillUI.GetSourceTypeFilter()
```

| Return | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

### C_TradeSkillUI.GetTradeSkillDisplayName

**Versions:** all flavors `[RETM]`

```lua
professionDisplayName = C_TradeSkillUI.GetTradeSkillDisplayName(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `professionDisplayName` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.GetTradeSkillTexture

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
tradeSkillTexture = C_TradeSkillUI.GetTradeSkillTexture(tradeSkillID)
```

| Argument | Type | Notes |
|---|---|---|
| `tradeSkillID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `tradeSkillTexture` | `number?` |  |

### C_TradeSkillUI.HasFavoriteOrderRecipes

**Versions:** Retail `[R---]`

```lua
hasFavorites = C_TradeSkillUI.HasFavoriteOrderRecipes()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_TradeSkillUI.IsEnchantTargetValid

**Versions:** Retail `[R---]`

```lua
valid = C_TradeSkillUI.IsEnchantTargetValid(recipeID, itemGUID, craftingReagents?)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsGuildTradeSkillsEnabled

**Versions:** all flavors `[RETM]`

```lua
enabled = C_TradeSkillUI.IsGuildTradeSkillsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TradeSkillUI.IsNPCCrafting

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.IsNPCCrafting()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.IsNearProfessionSpellFocus

**Versions:** Retail `[R---]`

```lua
nearFocus = C_TradeSkillUI.IsNearProfessionSpellFocus(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

| Return | Type | Notes |
|---|---|---|
| `nearFocus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsOriginalCraftRecipeLearned

**Versions:** Retail `[R---]`

```lua
learned = C_TradeSkillUI.IsOriginalCraftRecipeLearned(itemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `learned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeFirstCraft

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.IsRecipeFirstCraft(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeInBaseSkillLine

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.IsRecipeInBaseSkillLine(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeInSkillLine

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.IsRecipeInSkillLine(recipeID, skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeProfessionLearned

**Versions:** Retail `[R---]`

```lua
recipeProfessionLearned = C_TradeSkillUI.IsRecipeProfessionLearned(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `recipeProfessionLearned` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecipeTracked

**Versions:** Retail `[R---]`

```lua
tracked = C_TradeSkillUI.IsRecipeTracked(recipeID, isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `isRecraft` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `tracked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecraftItemEquipped

**Versions:** Retail `[R---]`

```lua
isEquipped = C_TradeSkillUI.IsRecraftItemEquipped(recraftItemGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `recraftItemGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isEquipped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRecraftReagentValid

**Versions:** Retail `[R---]`

```lua
valid = C_TradeSkillUI.IsRecraftReagentValid(itemGUID, reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `reagent` | [`CraftingReagent`](TradeSkillUITypes.md#craftingreagent) |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsRuneforging

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.IsRuneforging()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.OpenRecipe

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.OpenRecipe(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.OpenTradeSkill

**Versions:** Retail `[R---]`

```lua
opened = C_TradeSkillUI.OpenTradeSkill(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `opened` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftLimitCategoryValid

**Versions:** Retail `[R---]`

```lua
recraftValid = C_TradeSkillUI.RecraftLimitCategoryValid(reagent)
```

| Argument | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](TradeSkillUITypes.md#craftingreagent) |  |

| Return | Type | Notes |
|---|---|---|
| `recraftValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftRecipe

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.RecraftRecipe(itemGUID, craftingReagents?, removedModifications?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `removedModifications` | [`CraftingItemSlotModification[]?`](TradeSkillUITypes.md#craftingitemslotmodification) |  |
| `applyConcentration` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.RecraftRecipeForOrder

**Versions:** Retail `[R---]`

```lua
result = C_TradeSkillUI.RecraftRecipeForOrder(orderID, itemGUID, craftingReagents?, removedModifications?, applyConcentration?)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `itemGUID` | `WOWGUID` |  |
| `craftingReagents` | [`CraftingReagentInfo[]?`](TradeSkillUITypes.md#craftingreagentinfo) |  |
| `removedModifications` | [`CraftingItemSlotModification[]?`](TradeSkillUITypes.md#craftingitemslotmodification) |  |
| `applyConcentration` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetOnlyShowAvailableForOrders

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetOnlyShowAvailableForOrders(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetProfessionChildSkillLineID

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetProfessionChildSkillLineID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetRecipeTracked

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetRecipeTracked(recipeID, tracked, isRecraft)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `tracked` | `bool` |  |
| `isRecraft` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetShowLearned

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetShowLearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetShowUnlearned

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetShowUnlearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetSourceTypeFilter

**Versions:** Retail `[R---]`

```lua
C_TradeSkillUI.SetSourceTypeFilter(sourceTypeFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CRAFTING_DETAILS_UPDATE](#crafting_details_update) | ✓ | · | · | · |
| [NEW_RECIPE_LEARNED](#new_recipe_learned) | ✓ | ✓ | ✓ | ✓ |
| [OBLITERUM_FORGE_PENDING_ITEM_CHANGED](#obliterum_forge_pending_item_changed) | ✓ | ✓ | ✓ | ✓ |
| [OPEN_RECIPE_RESPONSE](#open_recipe_response) | ✓ | · | · | · |
| [PROFESSION_RESPEC_CONFIRMATION](#profession_respec_confirmation) | ✓ | · | · | · |
| [TRACKED_RECIPE_UPDATE](#tracked_recipe_update) | ✓ | · | · | · |
| [TRADE_SKILL_CLOSE](#trade_skill_close) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED](#trade_skill_crafting_reagent_bonus_text_updated) | ✓ | · | · | · |
| [TRADE_SKILL_CRAFT_BEGIN](#trade_skill_craft_begin) | ✓ | · | · | · |
| [TRADE_SKILL_CURRENCY_REWARD_RESULT](#trade_skill_currency_reward_result) | ✓ | · | · | · |
| [TRADE_SKILL_DATA_SOURCE_CHANGED](#trade_skill_data_source_changed) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_DATA_SOURCE_CHANGING](#trade_skill_data_source_changing) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_DETAILS_UPDATE](#trade_skill_details_update) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_FAVORITES_CHANGED](#trade_skill_favorites_changed) | ✓ | · | · | · |
| [TRADE_SKILL_FILTER_UPDATE](#trade_skill_filter_update) | · | ✓ | ✓ | ✓ |
| [TRADE_SKILL_ITEM_CRAFTED_RESULT](#trade_skill_item_crafted_result) | ✓ | · | · | · |
| [TRADE_SKILL_ITEM_UPDATE](#trade_skill_item_update) | ✓ | · | · | · |
| [TRADE_SKILL_LIST_UPDATE](#trade_skill_list_update) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_NAME_UPDATE](#trade_skill_name_update) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_SHOW](#trade_skill_show) | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_UPDATE](#trade_skill_update) | · | ✓ | ✓ | ✓ |
| [UPDATE_TRADESKILL_CAST_STOPPED](#update_tradeskill_cast_stopped) | ✓ | · | · | · |
| [UPDATE_TRADESKILL_RECAST](#update_tradeskill_recast) | · | ✓ | ✓ | ✓ |

### CRAFTING_DETAILS_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### NEW_RECIPE_LEARNED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |
| `baseRecipeID` | `number?` |  |

Flags: `SynchronousEvent`

### OBLITERUM_FORGE_PENDING_ITEM_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### OPEN_RECIPE_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `skillLineID` | `number` |  |
| `expansionSkillLineID` | `number` |  |

Flags: `SynchronousEvent`

### PROFESSION_RESPEC_CONFIRMATION

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `skillName` | `cstring` |  |

Flags: `SynchronousEvent`

### TRACKED_RECIPE_UPDATE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `tracked` | `bool` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CLOSE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CRAFT_BEGIN

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CURRENCY_REWARD_RESULT

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingCurrencyResultData`](TradeSkillUITypes.md#craftingcurrencyresultdata) |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_DATA_SOURCE_CHANGED

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_DATA_SOURCE_CHANGING

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_DETAILS_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_FAVORITES_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `recipeSpellID` | `number` |  |

Flags: `UniqueEvent`

### TRADE_SKILL_FILTER_UPDATE

**Versions:** Era, TBC, MoP `[-ETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_ITEM_CRAFTED_RESULT

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingItemResultData`](TradeSkillUITypes.md#craftingitemresultdata) |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_ITEM_UPDATE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_LIST_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_NAME_UPDATE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_SHOW

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_UPDATE

**Versions:** Era, TBC, MoP `[-ETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_TRADESKILL_CAST_STOPPED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `isScrapping` | `bool` |  |

Flags: `UniqueEvent`

### UPDATE_TRADESKILL_RECAST

**Versions:** Era, TBC, MoP `[-ETM]`

No payload.

Flags: `UniqueEvent`
