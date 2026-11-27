# TradeSkillUITypes

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** TradeSkillUITypes
- **Source file(s):** `TradeSkillUITypesDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CraftingCurrencyResultData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyID` | `number` | default `0` |
| `quantity` | `number` | default `0` |
| `operationID` | `number` | default `0` |
| `firstCraftReward` | `bool` | default `False` |
| `showCurrencyText` | `bool` | default `True` |

### CraftingItemResultData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `resourcesReturned` | [`CraftingResourceReturnInfo[]?`](#craftingresourcereturninfo) |  |
| `craftingQuality` | `number?` |  |
| `qualityProgress` | `number` | default `0` |
| `itemID` | `number` | default `0` |
| `itemGUID` | `WOWGUID` |  |
| `quantity` | `number` | default `0` |
| `hyperlink` | `string` |  |
| `isCrit` | `bool` | default `False` |
| `critBonusSkill` | `number` | default `0` |
| `recraftable` | `bool` | default `False` |
| `bonusCraft` | `bool` | default `False` |
| `multicraft` | `number` | default `0` |
| `operationID` | `number` | default `0` |
| `firstCraftReward` | `bool` | default `False` |
| `isEnchant` | `bool` | default `False` |
| `hasIngenuityProc` | `bool` | default `False` |
| `concentrationCurrencyID` | `number` | default `0` |
| `concentrationSpent` | `number` | default `0` |
| `ingenuityRefund` | `number` | default `0` |

### CraftingItemSlotModification

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `dataSlotIndex` | `luaIndex` |  |
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |

### CraftingOperationBonusStatInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `bonusStatName` | `string` |  |
| `bonusStatValue` | `number` |  |
| `ratingDescription` | `string` |  |
| `ratingPct` | `number` |  |
| `bonusRatingPct` | `number` |  |

### CraftingOperationInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `baseDifficulty` | `number` |  |
| `bonusDifficulty` | `number` |  |
| `baseSkill` | `number` |  |
| `bonusSkill` | `number` |  |
| `isQualityCraft` | `bool` |  |
| `quality` | `number` |  |
| `craftingQuality` | `number` |  |
| `craftingQualityID` | `number` |  |
| `craftingDataID` | `number` |  |
| `lowerSkillThreshold` | `number` |  |
| `upperSkillTreshold` | `number` |  |
| `guaranteedCraftingQualityID` | `number` |  |
| `bonusStats` | [`CraftingOperationBonusStatInfo[]`](#craftingoperationbonusstatinfo) |  |
| `concentrationCurrencyID` | `number` |  |
| `concentrationCost` | `number` |  |
| `ingenuityRefund` | `number` |  |

### CraftingQualityInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `quality` | `number` |  |
| `icon` | `textureAtlas` |  |
| `iconSmall` | `textureAtlas` |  |
| `iconInventory` | `textureAtlas` |  |
| `iconMixed` | `textureAtlas` |  |
| `iconAppear` | `textureAtlas` |  |
| `iconDissolve` | `textureAtlas` |  |
| `barFill` | `textureAtlas` |  |
| `barBackground` | `textureAtlas` |  |
| `barBackgroundCap` | `textureAtlas` |  |
| `barHighlight` | `textureAtlas` |  |
| `iconChat` | `textureAtlas` |  |
| `iconQuestObjective` | `textureAtlas` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `quality` | `number` |  |
| `icon` | `textureAtlas` |  |
| `iconSmall` | `textureAtlas` |  |
| `iconInventory` | `textureAtlas` |  |
| `iconMixed` | `textureAtlas` |  |
| `iconAppear` | `textureAtlas` |  |
| `iconDissolve` | `textureAtlas` |  |
| `barFill` | `textureAtlas` |  |
| `barBackground` | `textureAtlas` |  |
| `barBackgroundCap` | `textureAtlas` |  |
| `barHighlight` | `textureAtlas` |  |
| `iconChat` | `textureAtlas` |  |

### CraftingReagent

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `currencyID` | `number?` |  |

### CraftingReagentInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `dataSlotIndex` | `luaIndex` |  |
| `quantity` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `slot` | `number` |  |
| `quantity` | `number` |  |

### CraftingReagentItemFlag

Lua: `Enum.CraftingReagentItemFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `TooltipShowsAsStatModifications` | 1 |

### CraftingReagentSlotInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `mcrSlotID` | `number` |  |
| `requiredSkillRank` | `number` |  |
| `slotText` | `cstring?` |  |

### CraftingReagentSlotSchematic

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `reagents` | [`CraftingReagent[]`](#craftingreagent) |  |
| `reagentType` | [`CraftingReagentType`](ProfessionConstants.md#craftingreagenttype) |  |
| `variableQuantities` | [`CraftingVariableQuantities[]`](#craftingvariablequantities) |  |
| `quantityRequired` | `number` |  |
| `slotInfo` | [`CraftingReagentSlotInfo?`](#craftingreagentslotinfo) |  |
| `dataSlotType` | [`TradeskillSlotDataType`](#tradeskillslotdatatype) | default `Reagent` |
| `dataSlotIndex` | `luaIndex` |  |
| `slotIndex` | `luaIndex` |  |
| `orderSource` | [`CraftingOrderReagentSource?`](ProfessionConstants.md#craftingorderreagentsource) |  |
| `required` | `bool` |  |
| `hiddenInCraftingForm` | `bool` |  |

### CraftingRecipeOutputInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `icon` | `number` |  |
| `hyperlink` | `cstring?` |  |
| `itemID` | `number?` |  |

### CraftingRecipeRequirement

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `met` | `bool` |  |
| `type` | [`RecipeRequirementType`](#reciperequirementtype) |  |

### CraftingRecipeSchematic

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `icon` | `number` |  |
| `quantityMin` | `number` |  |
| `quantityMax` | `number` |  |
| `name` | `cstring` |  |
| `recipeType` | [`TradeskillRecipeType`](#tradeskillrecipetype) | default `Item` |
| `productQuality` | `number?` |  |
| `outputItemID` | `number?` |  |
| `reagentSlotSchematics` | [`CraftingReagentSlotSchematic[]`](#craftingreagentslotschematic) |  |
| `isRecraft` | `bool` |  |
| `hasCraftingOperationInfo` | `bool` |  |

### CraftingRecipeSkillLineInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `professionSkillLineID` | `number` |  |
| `expansionSkillLineID` | `number` |  |

### CraftingResourceReturnInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `quantity` | `number` |  |

### CraftingTargetItem

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemGUID` | `WOWGUID` |  |
| `hyperlink` | `string?` |  |
| `quantity` | `number` |  |

### CraftingVariableQuantities

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `quantity` | `number` |  |

### GatheringOperationBonusStatInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `bonusStatName` | `string` |  |
| `bonusStatValue` | `number` |  |
| `ratingDescription` | `string` |  |
| `ratingPct` | `number` |  |
| `bonusRatingPct` | `number` |  |

### GatheringOperationInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |
| `maxDifficulty` | `number` |  |
| `baseSkill` | `number` |  |
| `bonusSkill` | `number` |  |
| `bonusStats` | [`GatheringOperationBonusStatInfo[]`](#gatheringoperationbonusstatinfo) |  |

### ProfessionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `profession` | [`Profession?`](ProfessionConstants.md#profession) |  |
| `professionID` | `number` |  |
| `sourceCounter` | `number` |  |
| `professionName` | `cstring` |  |
| `expansionName` | `cstring` |  |
| `skillLevel` | `number` |  |
| `maxSkillLevel` | `number` |  |
| `skillModifier` | `number` |  |
| `isPrimaryProfession` | `bool` |  |
| `parentProfessionID` | `number?` |  |
| `parentProfessionName` | `cstring?` |  |

### RecipeRequirementType

Lua: `Enum.RecipeRequirementType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `SpellFocus` | 0 |
| `Totem` | 1 |
| `Area` | 2 |

### RegularReagentInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `reagent` | [`CraftingReagent`](#craftingreagent) |  |
| `quantity` | `number` |  |

### TradeSkillReagentInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `reagentName` | `cstring?` |  |
| `reagentFileID` | `fileID?` |  |
| `itemID` | `number` |  |
| `reagentCount` | `number` |  |
| `playerReagentCount` | `number` |  |

### TradeSkillRecipeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `name` | `cstring` |  |
| `relativeDifficulty` | [`TradeskillRelativeDifficulty?`](#tradeskillrelativedifficulty) |  |
| `maxTrivialLevel` | `number` |  |
| `itemLevel` | `number` |  |
| `alternateVerb` | `cstring?` |  |
| `numSkillUps` | `number` |  |
| `canSkillUp` | `bool` |  |
| `firstCraft` | `bool` |  |
| `sourceType` | `number?` |  |
| `learned` | `bool` |  |
| `disabled` | `bool` |  |
| `favorite` | `bool` |  |
| `supportsQualities` | `bool` |  |
| `craftable` | `bool` | default `True` |
| `disabledReason` | `cstring?` |  |
| `recipeID` | `number` |  |
| `skillLineAbilityID` | `number` |  |
| `previousRecipeID` | `number?` |  |
| `nextRecipeID` | `number?` |  |
| `icon` | `number?` |  |
| `hyperlink` | `cstring?` |  |
| `currentRecipeExperience` | `number?` |  |
| `nextLevelRecipeExperience` | `number?` |  |
| `unlockedRecipeLevel` | `number?` |  |
| `earnedExperience` | `number?` |  |
| `supportsCraftingStats` | `bool` | default `False` |
| `hasSingleItemOutput` | `bool` | default `False` |
| `qualityItemIDs` | `number[]?` |  |
| `qualityIlvlBonuses` | `number[]?` |  |
| `alwaysUsesLowestQuality` | `bool` | default `False` |
| `maxQuality` | `number?` |  |
| `qualityIDs` | `number[]?` |  |
| `canCreateMultiple` | `bool` | default `True` |
| `abilityVerb` | `cstring?` |  |
| `abilityAllVerb` | `cstring?` |  |
| `isRecraft` | `bool` | default `False` |
| `isDummyRecipe` | `bool` | default `False` |
| `isGatheringRecipe` | `bool` | default `False` |
| `isEnchantingRecipe` | `bool` | default `False` |
| `isSalvageRecipe` | `bool` | default `False` |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `type` | `string` | default `recipe` |
| `categoryID` | `number` |  |
| `name` | `cstring` |  |
| `difficulty` | `cstring?` |  |
| `relativeDifficulty` | [`TradeskillRelativeDifficulty?`](#tradeskillrelativedifficulty) |  |
| `maxTrivialLevel` | `number` |  |
| `itemLevel` | `number` |  |
| `numAvailable` | `number` |  |
| `alternateVerb` | `cstring?` |  |
| `numSkillUps` | `number` |  |
| `numIndents` | `number` |  |
| `sourceType` | `number?` |  |
| `learned` | `bool` |  |
| `disabled` | `bool` |  |
| `favorite` | `bool` |  |
| `hiddenUnlessLearned` | `bool` |  |
| `craftable` | `bool` | default `True` |
| `disabledReason` | `cstring?` |  |
| `recipeID` | `number` |  |
| `previousRecipeID` | `number?` |  |
| `nextRecipeID` | `number?` |  |
| `icon` | `number?` |  |
| `productQuality` | `number?` |  |
| `currentRecipeExperience` | `number?` |  |
| `nextLevelRecipeExperience` | `number?` |  |
| `unlockedRecipeLevel` | `number?` |  |
| `earnedExperience` | `number?` |  |

### TradeskillOrderDuration

Lua: `Enum.TradeskillOrderDuration`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Short` | 1 |
| `Medium` | 2 |
| `Long` | 3 |

### TradeskillOrderRecipient

Lua: `Enum.TradeskillOrderRecipient`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Public` | 1 |
| `Guild` | 2 |
| `Private` | 3 |

### TradeskillOrderStatus

Lua: `Enum.TradeskillOrderStatus`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Unclaimed` | 1 |
| `Started` | 2 |
| `Completed` | 3 |
| `Expired` | 4 |

### TradeskillRecipeType

Lua: `Enum.TradeskillRecipeType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Item` | 1 |
| `Salvage` | 2 |
| `Enchant` | 3 |
| `Gathering` | 4 |

### TradeskillRelativeDifficulty

Lua: `Enum.TradeskillRelativeDifficulty`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Optimal` | 0 |
| `Medium` | 1 |
| `Easy` | 2 |
| `Trivial` | 3 |

### TradeskillSlotDataType

Lua: `Enum.TradeskillSlotDataType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Reagent` | 1 |
| `ModifiedReagent` | 2 |
| `Currency` | 3 |
