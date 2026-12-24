# C_TradeSkillUI

- **Present in:** all flavors
- **Namespace:** `C_TradeSkillUI` (functions are called as `C_TradeSkillUI.Name(...)`)
- **Blizzard system name(s):** TradeSkillUI
- **Source file(s):** `TradeSkillUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanStoreEnchantInItem](#c_tradeskilluicanstoreenchantinitem) | ✓ | ✓ | · | · | · |
| [CanTradeSkillShowCraftingUI](#c_tradeskilluicantradeskillshowcraftingui) | ✓ | ✓ | · | · | · |
| [CancelProfessionRespec](#c_tradeskilluicancelprofessionrespec) | ✓ | ✓ | · | · | · |
| [CheckRespecNPC](#c_tradeskilluicheckrespecnpc) | ✓ | ✓ | · | · | · |
| [CloseTradeSkill](#c_tradeskilluiclosetradeskill) | ✓ | ✓ | · | · | · |
| [ConfirmProfessionRespec](#c_tradeskilluiconfirmprofessionrespec) | ✓ | ✓ | · | · | · |
| [CraftEnchant](#c_tradeskilluicraftenchant) | ✓ | ✓ | · | · | · |
| [CraftRecipe](#c_tradeskilluicraftrecipe) | ✓ | ✓ | · | · | · |
| [CraftSalvage](#c_tradeskilluicraftsalvage) | ✓ | ✓ | · | · | · |
| [DoesRecraftingRecipeAcceptItem](#c_tradeskilluidoesrecraftingrecipeacceptitem) | ✓ | ✓ | · | · | · |
| [GetAllProfessionTradeSkillLines](#c_tradeskilluigetallprofessiontradeskilllines) | ✓ | ✓ | · | · | · |
| [GetBaseProfessionInfo](#c_tradeskilluigetbaseprofessioninfo) | ✓ | ✓ | · | · | · |
| [GetChildProfessionInfo](#c_tradeskilluigetchildprofessioninfo) | ✓ | ✓ | · | · | · |
| [GetChildProfessionInfos](#c_tradeskilluigetchildprofessioninfos) | ✓ | ✓ | · | · | · |
| [GetConcentrationCurrencyID](#c_tradeskilluigetconcentrationcurrencyid) | ✓ | ✓ | · | · | · |
| [GetCraftableCount](#c_tradeskilluigetcraftablecount) | ✓ | ✓ | · | · | · |
| [GetCraftingOperationInfo](#c_tradeskilluigetcraftingoperationinfo) | ✓ | ✓ | · | · | · |
| [GetCraftingOperationInfoForOrder](#c_tradeskilluigetcraftingoperationinfofororder) | ✓ | ✓ | · | · | · |
| [GetCraftingReagentBonusText](#c_tradeskilluigetcraftingreagentbonustext) | ✓ | ✓ | · | · | · |
| [GetCraftingTargetItems](#c_tradeskilluigetcraftingtargetitems) | ✓ | ✓ | · | · | · |
| [GetDependentReagents](#c_tradeskilluigetdependentreagents) | ✓ | ✓ | · | · | · |
| [GetEnchantItems](#c_tradeskilluigetenchantitems) | ✓ | ✓ | · | · | · |
| [GetFactionSpecificOutputItem](#c_tradeskilluigetfactionspecificoutputitem) | ✓ | ✓ | · | · | · |
| [GetGatheringOperationInfo](#c_tradeskilluigetgatheringoperationinfo) | ✓ | ✓ | · | · | · |
| [GetHideUnownedFlags](#c_tradeskilluigethideunownedflags) | ✓ | ✓ | · | · | · |
| [GetItemCraftedQualityByItemInfo](#c_tradeskilluigetitemcraftedqualitybyiteminfo) | ✓ | ✓ | · | · | · |
| [GetItemCraftedQualityInfo](#c_tradeskilluigetitemcraftedqualityinfo) | ✓ | ✓ | · | · | · |
| [GetItemReagentQualityByItemInfo](#c_tradeskilluigetitemreagentqualitybyiteminfo) | ✓ | ✓ | · | · | · |
| [GetItemReagentQualityInfo](#c_tradeskilluigetitemreagentqualityinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemSlotModifications](#c_tradeskilluigetitemslotmodifications) | ✓ | ✓ | · | · | · |
| [GetItemSlotModificationsForOrder](#c_tradeskilluigetitemslotmodificationsfororder) | ✓ | ✓ | · | · | · |
| [GetOriginalCraftRecipeID](#c_tradeskilluigetoriginalcraftrecipeid) | ✓ | ✓ | · | · | · |
| [GetProfessionByInventorySlot](#c_tradeskilluigetprofessionbyinventoryslot) | ✓ | ✓ | · | · | · |
| [GetProfessionChildSkillLineID](#c_tradeskilluigetprofessionchildskilllineid) | ✓ | ✓ | · | · | · |
| [GetProfessionForCursorItem](#c_tradeskilluigetprofessionforcursoritem) | ✓ | ✓ | · | · | · |
| [GetProfessionInfoByRecipeID](#c_tradeskilluigetprofessioninfobyrecipeid) | ✓ | ✓ | · | · | · |
| [GetProfessionInfoBySkillLineID](#c_tradeskilluigetprofessioninfobyskilllineid) | ✓ | ✓ | · | · | · |
| [GetProfessionInventorySlots](#c_tradeskilluigetprofessioninventoryslots) | ✓ | ✓ | · | · | · |
| [GetProfessionNameForSkillLineAbility](#c_tradeskilluigetprofessionnameforskilllineability) | ✓ | ✓ | · | · | · |
| [GetProfessionSkillLineID](#c_tradeskilluigetprofessionskilllineid) | ✓ | ✓ | · | · | · |
| [GetProfessionSlots](#c_tradeskilluigetprofessionslots) | ✓ | ✓ | · | · | · |
| [GetProfessionSpells](#c_tradeskilluigetprofessionspells) | ✓ | ✓ | · | · | · |
| [GetQualitiesForRecipe](#c_tradeskilluigetqualitiesforrecipe) | ✓ | ✓ | · | · | · |
| [GetReagentDifficultyText](#c_tradeskilluigetreagentdifficultytext) | ✓ | ✓ | · | · | · |
| [GetReagentSlotStatus](#c_tradeskilluigetreagentslotstatus) | ✓ | ✓ | · | · | · |
| [GetRecipeDescription](#c_tradeskilluigetrecipedescription) | ✓ | ✓ | · | · | · |
| [GetRecipeInfo](#c_tradeskilluigetrecipeinfo) | ✓ | ✓ | · | · | · |
| [GetRecipeInfoForSkillLineAbility](#c_tradeskilluigetrecipeinfoforskilllineability) | ✓ | ✓ | · | · | · |
| [GetRecipeItemQualityInfo](#c_tradeskilluigetrecipeitemqualityinfo) | ✓ | ✓ | · | · | · |
| [GetRecipeOutputItemData](#c_tradeskilluigetrecipeoutputitemdata) | ✓ | ✓ | · | · | · |
| [GetRecipeQualityItemIDs](#c_tradeskilluigetrecipequalityitemids) | ✓ | ✓ | · | · | · |
| [GetRecipeQualityReagentLink](#c_tradeskilluigetrecipequalityreagentlink) | ✓ | ✓ | · | · | · |
| [GetRecipeRequirements](#c_tradeskilluigetreciperequirements) | ✓ | ✓ | · | · | · |
| [GetRecipeSchematic](#c_tradeskilluigetrecipeschematic) | ✓ | ✓ | · | · | · |
| [GetRecipesTracked](#c_tradeskilluigetrecipestracked) | ✓ | ✓ | · | · | · |
| [GetRecraftItems](#c_tradeskilluigetrecraftitems) | ✓ | ✓ | · | · | · |
| [GetRecraftRemovalWarnings](#c_tradeskilluigetrecraftremovalwarnings) | ✓ | ✓ | · | · | · |
| [GetRemainingRecasts](#c_tradeskilluigetremainingrecasts) | ✓ | ✓ | · | · | · |
| [GetSalvagableItemIDs](#c_tradeskilluigetsalvagableitemids) | ✓ | ✓ | · | · | · |
| [GetShowLearned](#c_tradeskilluigetshowlearned) | ✓ | ✓ | · | · | · |
| [GetShowUnlearned](#c_tradeskilluigetshowunlearned) | ✓ | ✓ | · | · | · |
| [GetSkillLineForGear](#c_tradeskilluigetskilllineforgear) | ✓ | ✓ | · | · | · |
| [GetSourceTypeFilter](#c_tradeskilluigetsourcetypefilter) | ✓ | ✓ | · | · | · |
| [GetTradeSkillDisplayName](#c_tradeskilluigettradeskilldisplayname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTradeSkillTexture](#c_tradeskilluigettradeskilltexture) | · | · | ✓ | ✓ | ✓ |
| [HasFavoriteOrderRecipes](#c_tradeskilluihasfavoriteorderrecipes) | ✓ | ✓ | · | · | · |
| [HasNoReagentCost](#c_tradeskilluihasnoreagentcost) | ✓ | ✓ | · | · | · |
| [IsEnchantTargetValid](#c_tradeskilluiisenchanttargetvalid) | ✓ | ✓ | · | · | · |
| [IsGuildTradeSkillsEnabled](#c_tradeskilluiisguildtradeskillsenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNPCCrafting](#c_tradeskilluiisnpccrafting) | ✓ | ✓ | · | · | · |
| [IsNearProfessionSpellFocus](#c_tradeskilluiisnearprofessionspellfocus) | ✓ | ✓ | · | · | · |
| [IsOriginalCraftRecipeLearned](#c_tradeskilluiisoriginalcraftrecipelearned) | ✓ | ✓ | · | · | · |
| [IsRecipeFirstCraft](#c_tradeskilluiisrecipefirstcraft) | ✓ | ✓ | · | · | · |
| [IsRecipeInBaseSkillLine](#c_tradeskilluiisrecipeinbaseskillline) | ✓ | ✓ | · | · | · |
| [IsRecipeInSkillLine](#c_tradeskilluiisrecipeinskillline) | ✓ | ✓ | · | · | · |
| [IsRecipeProfessionLearned](#c_tradeskilluiisrecipeprofessionlearned) | ✓ | ✓ | · | · | · |
| [IsRecipeTracked](#c_tradeskilluiisrecipetracked) | ✓ | ✓ | · | · | · |
| [IsRecraftItemEquipped](#c_tradeskilluiisrecraftitemequipped) | ✓ | ✓ | · | · | · |
| [IsRecraftReagentValid](#c_tradeskilluiisrecraftreagentvalid) | ✓ | ✓ | · | · | · |
| [IsRuneforging](#c_tradeskilluiisruneforging) | ✓ | ✓ | · | · | · |
| [OpenRecipe](#c_tradeskilluiopenrecipe) | ✓ | ✓ | · | · | · |
| [OpenTradeSkill](#c_tradeskilluiopentradeskill) | ✓ | ✓ | · | · | · |
| [RecraftLimitCategoryValid](#c_tradeskilluirecraftlimitcategoryvalid) | ✓ | ✓ | · | · | · |
| [RecraftRecipe](#c_tradeskilluirecraftrecipe) | ✓ | ✓ | · | · | · |
| [RecraftRecipeForOrder](#c_tradeskilluirecraftrecipefororder) | ✓ | ✓ | · | · | · |
| [SetOnlyShowAvailableForOrders](#c_tradeskilluisetonlyshowavailablefororders) | ✓ | ✓ | · | · | · |
| [SetProfessionChildSkillLineID](#c_tradeskilluisetprofessionchildskilllineid) | ✓ | ✓ | · | · | · |
| [SetRecipeTracked](#c_tradeskilluisetrecipetracked) | ✓ | ✓ | · | · | · |
| [SetShowLearned](#c_tradeskilluisetshowlearned) | ✓ | ✓ | · | · | · |
| [SetShowUnlearned](#c_tradeskilluisetshowunlearned) | ✓ | ✓ | · | · | · |
| [SetSourceTypeFilter](#c_tradeskilluisetsourcetypefilter) | ✓ | ✓ | · | · | · |

### C_TradeSkillUI.CanStoreEnchantInItem

**Versions:** Forever, Retail `[FR---]`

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

### C_TradeSkillUI.CanTradeSkillShowCraftingUI

**Versions:** Forever, Retail `[FR---]`

```lua
canShow = C_TradeSkillUI.CanTradeSkillShowCraftingUI(tradeSkillSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `tradeSkillSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.CancelProfessionRespec

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.CancelProfessionRespec()
```

### C_TradeSkillUI.CheckRespecNPC

**Versions:** Forever, Retail `[FR---]`

```lua
canInteract = C_TradeSkillUI.CheckRespecNPC()
```

| Return | Type | Notes |
|---|---|---|
| `canInteract` | `bool` |  |

### C_TradeSkillUI.CloseTradeSkill

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.CloseTradeSkill()
```

### C_TradeSkillUI.ConfirmProfessionRespec

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.ConfirmProfessionRespec()
```

### C_TradeSkillUI.CraftEnchant

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineID = C_TradeSkillUI.GetAllProfessionTradeSkillLines()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number[]` |  |

### C_TradeSkillUI.GetBaseProfessionInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_TradeSkillUI.GetBaseProfessionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetChildProfessionInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_TradeSkillUI.GetChildProfessionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ProfessionInfo`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetChildProfessionInfos

**Versions:** Forever, Retail `[FR---]`

```lua
infos = C_TradeSkillUI.GetChildProfessionInfos()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`ProfessionInfo[]`](TradeSkillUITypes.md#professioninfo) |  |

### C_TradeSkillUI.GetConcentrationCurrencyID

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail:**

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
skillLineID = C_TradeSkillUI.GetProfessionChildSkillLineID()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

### C_TradeSkillUI.GetProfessionForCursorItem

**Versions:** Forever, Retail `[FR---]`

```lua
profession = C_TradeSkillUI.GetProfessionForCursorItem()
```

| Return | Type | Notes |
|---|---|---|
| `profession` | [`Profession?`](ProfessionConstants.md#profession) |  |

### C_TradeSkillUI.GetProfessionInfoByRecipeID

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
invSlots = C_TradeSkillUI.GetProfessionInventorySlots()
```

| Return | Type | Notes |
|---|---|---|
| `invSlots` | `InventorySlots[]` |  |

### C_TradeSkillUI.GetProfessionNameForSkillLineAbility

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
remaining = C_TradeSkillUI.GetRemainingRecasts()
```

| Return | Type | Notes |
|---|---|---|
| `remaining` | `number` |  |

### C_TradeSkillUI.GetSalvagableItemIDs

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
flag = C_TradeSkillUI.GetShowLearned()
```

| Return | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetShowUnlearned

**Versions:** Forever, Retail `[FR---]`

```lua
flag = C_TradeSkillUI.GetShowUnlearned()
```

| Return | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

### C_TradeSkillUI.GetSkillLineForGear

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
sourceTypeFilter = C_TradeSkillUI.GetSourceTypeFilter()
```

| Return | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

### C_TradeSkillUI.GetTradeSkillDisplayName

**Versions:** all flavors `[FRETM]`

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

**Versions:** Era, TBC, MoP `[--ETM]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
hasFavorites = C_TradeSkillUI.HasFavoriteOrderRecipes()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_TradeSkillUI.HasNoReagentCost

**Versions:** Forever, Retail `[FR---]`

```lua
hasNoReagentCost = C_TradeSkillUI.HasNoReagentCost(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasNoReagentCost` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.IsEnchantTargetValid

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_TradeSkillUI.IsGuildTradeSkillsEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_TradeSkillUI.IsNPCCrafting

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_TradeSkillUI.IsNPCCrafting()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.IsNearProfessionSpellFocus

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_TradeSkillUI.IsRuneforging()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_TradeSkillUI.OpenRecipe

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.OpenRecipe(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.OpenTradeSkill

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.SetOnlyShowAvailableForOrders(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetProfessionChildSkillLineID

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.SetProfessionChildSkillLineID(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetRecipeTracked

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.SetShowLearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetShowUnlearned

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.SetShowUnlearned(flag)
```

| Argument | Type | Notes |
|---|---|---|
| `flag` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TradeSkillUI.SetSourceTypeFilter

**Versions:** Forever, Retail `[FR---]`

```lua
C_TradeSkillUI.SetSourceTypeFilter(sourceTypeFilter)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceTypeFilter` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CRAFTING_DETAILS_UPDATE](#crafting_details_update) | ✓ | ✓ | · | · | · |
| [NEW_RECIPE_LEARNED](#new_recipe_learned) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OBLITERUM_FORGE_PENDING_ITEM_CHANGED](#obliterum_forge_pending_item_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OPEN_RECIPE_RESPONSE](#open_recipe_response) | ✓ | ✓ | · | · | · |
| [PROFESSION_RESPEC_CONFIRMATION](#profession_respec_confirmation) | ✓ | ✓ | · | · | · |
| [TRACKED_RECIPE_UPDATE](#tracked_recipe_update) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_CLOSE](#trade_skill_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED](#trade_skill_crafting_reagent_bonus_text_updated) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_CRAFT_BEGIN](#trade_skill_craft_begin) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_CURRENCY_REWARD_RESULT](#trade_skill_currency_reward_result) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_DATA_SOURCE_CHANGED](#trade_skill_data_source_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_DATA_SOURCE_CHANGING](#trade_skill_data_source_changing) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_DETAILS_UPDATE](#trade_skill_details_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_FAVORITES_CHANGED](#trade_skill_favorites_changed) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_FILTER_UPDATE](#trade_skill_filter_update) | · | · | ✓ | ✓ | ✓ |
| [TRADE_SKILL_ITEM_CRAFTED_RESULT](#trade_skill_item_crafted_result) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_ITEM_UPDATE](#trade_skill_item_update) | ✓ | ✓ | · | · | · |
| [TRADE_SKILL_LIST_UPDATE](#trade_skill_list_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_NAME_UPDATE](#trade_skill_name_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_SHOW](#trade_skill_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SKILL_UPDATE](#trade_skill_update) | · | · | ✓ | ✓ | ✓ |
| [UPDATE_TRADESKILL_CAST_STOPPED](#update_tradeskill_cast_stopped) | ✓ | ✓ | · | · | · |
| [UPDATE_TRADESKILL_RECAST](#update_tradeskill_recast) | · | · | ✓ | ✓ | ✓ |

### CRAFTING_DETAILS_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### NEW_RECIPE_LEARNED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `recipeLevel` | `luaIndex?` |  |
| `baseRecipeID` | `number?` |  |

Flags: `SynchronousEvent`

### OBLITERUM_FORGE_PENDING_ITEM_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### OPEN_RECIPE_RESPONSE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `skillLineID` | `number` |  |
| `expansionSkillLineID` | `number` |  |

Flags: `SynchronousEvent`

### PROFESSION_RESPEC_CONFIRMATION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `skillName` | `cstring` |  |

Flags: `SynchronousEvent`

### TRACKED_RECIPE_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `tracked` | `bool` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_CRAFTING_REAGENT_BONUS_TEXT_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CRAFT_BEGIN

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `recipeSpellID` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_CURRENCY_REWARD_RESULT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingCurrencyResultData`](TradeSkillUITypes.md#craftingcurrencyresultdata) |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_DATA_SOURCE_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_DATA_SOURCE_CHANGING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_DETAILS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_FAVORITES_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `recipeSpellID` | `number` |  |

Flags: `UniqueEvent`

### TRADE_SKILL_FILTER_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_ITEM_CRAFTED_RESULT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`CraftingItemResultData`](TradeSkillUITypes.md#craftingitemresultdata) |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_ITEM_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### TRADE_SKILL_LIST_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### TRADE_SKILL_NAME_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SKILL_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_TRADESKILL_CAST_STOPPED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `isScrapping` | `bool` |  |

Flags: `UniqueEvent`

### UPDATE_TRADESKILL_RECAST

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `UniqueEvent`
