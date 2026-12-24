# C_Traits

- **Present in:** all flavors
- **Namespace:** `C_Traits` (functions are called as `C_Traits.Name(...)`)
- **Blizzard system name(s):** SharedTraits
- **Source file(s):** `SharedTraitsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanEditConfig](#c_traitscaneditconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanPurchaseRank](#c_traitscanpurchaserank) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanRefundRank](#c_traitscanrefundrank) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CascadeRepurchaseRanks](#c_traitscascaderepurchaseranks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearCascadeRepurchaseHistory](#c_traitsclearcascaderepurchasehistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CloseTraitSystemInteraction](#c_traitsclosetraitsysteminteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CommitConfig](#c_traitscommitconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfigHasStagedChanges](#c_traitsconfighasstagedchanges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GenerateImportString](#c_traitsgenerateimportstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GenerateInspectImportString](#c_traitsgenerateinspectimportstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConditionInfo](#c_traitsgetconditioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfigIDBySystemID](#c_traitsgetconfigidbysystemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfigIDByTreeID](#c_traitsgetconfigidbytreeid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfigInfo](#c_traitsgetconfiginfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfigVariationID](#c_traitsgetconfigvariationid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetConfigsByType](#c_traitsgetconfigsbytype) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDefinitionInfo](#c_traitsgetdefinitioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEntryInfo](#c_traitsgetentryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetGroupCurrencyInfo](#c_traitsgetgroupcurrencyinfo) | ✓ | ✓ | · | · | · |
| [GetGroupDisplayInfoByTreeID](#c_traitsgetgroupdisplayinfobytreeid) | ✓ | ✓ | · | · | · |
| [GetIncreasedTraitData](#c_traitsgetincreasedtraitdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLoadoutSerializationVersion](#c_traitsgetloadoutserializationversion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxAvailableTraitCurrency](#c_traitsgetmaxavailabletraitcurrency) | ✓ | ✓ | · | · | · |
| [GetNodeCost](#c_traitsgetnodecost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNodeInfo](#c_traitsgetnodeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStagedChanges](#c_traitsgetstagedchanges) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetStagedChangesCost](#c_traitsgetstagedchangescost) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSubTreeInfo](#c_traitsgetsubtreeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSystemIDByTreeID](#c_traitsgetsystemidbytreeid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTraitCurrencyForAchievement](#c_traitsgettraitcurrencyforachievement) | ✓ | ✓ | · | · | · |
| [GetTraitCurrencyInfo](#c_traitsgettraitcurrencyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTraitDescription](#c_traitsgettraitdescription) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTraitSystemFlags](#c_traitsgettraitsystemflags) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTraitSystemWidgetSetID](#c_traitsgettraitsystemwidgetsetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTreeCurrencyInfo](#c_traitsgettreecurrencyinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTreeHash](#c_traitsgettreehash) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTreeInfo](#c_traitsgettreeinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTreeNodes](#c_traitsgettreenodes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasValidInspectData](#c_traitshasvalidinspectdata) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsReadyForCommit](#c_traitsisreadyforcommit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PurchaseAllRanks](#c_traitspurchaseallranks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PurchaseRank](#c_traitspurchaserank) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefundAllRanks](#c_traitsrefundallranks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefundRank](#c_traitsrefundrank) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetTree](#c_traitsresettree) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetTreeByCurrency](#c_traitsresettreebycurrency) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RollbackConfig](#c_traitsrollbackconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSelection](#c_traitssetselection) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StageConfig](#c_traitsstageconfig) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TalentTestUnlearnSpells](#c_traitstalenttestunlearnspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryPurchaseAllRanks](#c_traitstrypurchaseallranks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryPurchaseToNode](#c_traitstrypurchasetonode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TryRefundToNode](#c_traitstryrefundtonode) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Traits.CanEditConfig

**Versions:** all flavors `[FRETM]`

```lua
canEdit, errorMessage = C_Traits.CanEditConfig(configID)
```

> Returns whether the player can make changes to the specified talent config.

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canEdit` | `bool` |  |
| `errorMessage` | `cstring` | If canEdit is false, this will be filled out with text explaining why the player can not make changes. |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CanPurchaseRank

**Versions:** all flavors `[FRETM]`

```lua
canPurchase = C_Traits.CanPurchaseRank(configID, nodeID, nodeEntryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `nodeEntryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canPurchase` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CanRefundRank

**Versions:** all flavors `[FRETM]`

```lua
canRefund = C_Traits.CanRefundRank(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canRefund` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CascadeRepurchaseRanks

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.CascadeRepurchaseRanks(configID, nodeID, entryID?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `entryID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ClearCascadeRepurchaseHistory

**Versions:** all flavors `[FRETM]`

```lua
C_Traits.ClearCascadeRepurchaseHistory(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.CloseTraitSystemInteraction

**Versions:** all flavors `[FRETM]`

```lua
C_Traits.CloseTraitSystemInteraction()
```

### C_Traits.CommitConfig

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.CommitConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ConfigHasStagedChanges

**Versions:** all flavors `[FRETM]`

```lua
hasChanges = C_Traits.ConfigHasStagedChanges(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasChanges` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GenerateImportString

**Versions:** all flavors `[FRETM]`

```lua
importString = C_Traits.GenerateImportString(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `importString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GenerateInspectImportString

**Versions:** all flavors `[FRETM]`

```lua
importString = C_Traits.GenerateInspectImportString(target)
```

| Argument | Type | Notes |
|---|---|---|
| `target` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `importString` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConditionInfo

**Versions:** all flavors `[FRETM]`

```lua
condInfo = C_Traits.GetConditionInfo(configID, condID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `condID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `condInfo` | [`TraitCondInfo`](#traitcondinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigIDBySystemID

**Versions:** all flavors `[FRETM]`

```lua
configID = C_Traits.GetConfigIDBySystemID(systemID)
```

| Argument | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigIDByTreeID

**Versions:** all flavors `[FRETM]`

```lua
configID = C_Traits.GetConfigIDByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigInfo

**Versions:** all flavors `[FRETM]`

```lua
configInfo = C_Traits.GetConfigInfo(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `configInfo` | [`TraitConfigInfo`](#traitconfiginfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigVariationID

**Versions:** all flavors `[FRETM]`

```lua
variationID = C_Traits.GetConfigVariationID(systemID)
```

| Argument | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `variationID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetConfigsByType

**Versions:** all flavors `[FRETM]`

```lua
configIDs = C_Traits.GetConfigsByType(configType)
```

| Argument | Type | Notes |
|---|---|---|
| `configType` | [`TraitConfigType`](TraitConstants.md#traitconfigtype) |  |

| Return | Type | Notes |
|---|---|---|
| `configIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetDefinitionInfo

**Versions:** all flavors `[FRETM]`

```lua
definitionInfo = C_Traits.GetDefinitionInfo(definitionID)
```

| Argument | Type | Notes |
|---|---|---|
| `definitionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `definitionInfo` | [`TraitDefinitionInfo`](#traitdefinitioninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetEntryInfo

**Versions:** all flavors `[FRETM]`

```lua
entryInfo = C_Traits.GetEntryInfo(configID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `entryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `entryInfo` | [`TraitEntryInfo`](#traitentryinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetGroupCurrencyInfo

**Versions:** Forever, Retail `[FR---]`

```lua
groupCurrencyInfos = C_Traits.GetGroupCurrencyInfo(configID, groupIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `groupIDs` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `groupCurrencyInfos` | [`GroupCurrencyInfo[]`](#groupcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetGroupDisplayInfoByTreeID

**Versions:** Forever, Retail `[FR---]`

```lua
displayInfos = C_Traits.GetGroupDisplayInfoByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `displayInfos` | [`TraitGroupDisplayInfo[]`](#traitgroupdisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetIncreasedTraitData

**Versions:** all flavors `[FRETM]`

```lua
itemName = C_Traits.GetIncreasedTraitData(nodeID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `entryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemName` | [`IncreasedTraitData[]`](#increasedtraitdata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetLoadoutSerializationVersion

**Versions:** all flavors `[FRETM]`

```lua
serializationVersion = C_Traits.GetLoadoutSerializationVersion()
```

| Return | Type | Notes |
|---|---|---|
| `serializationVersion` | `number` |  |

### C_Traits.GetMaxAvailableTraitCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
maxAvailable = C_Traits.GetMaxAvailableTraitCurrency(traitCurrencyID, limitBySourcedMax)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `limitBySourcedMax` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `maxAvailable` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetNodeCost

**Versions:** all flavors `[FRETM]`

```lua
costs = C_Traits.GetNodeCost(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `costs` | [`TraitCurrencyCost[]`](#traitcurrencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetNodeInfo

**Versions:** all flavors `[FRETM]`

```lua
nodeInfo = C_Traits.GetNodeInfo(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeInfo` | [`TraitNodeInfo`](#traitnodeinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetStagedChanges

**Versions:** all flavors `[FRETM]`

```lua
nodeIDsWithPurchases, nodeIDsWithRefunds, nodeIDsWithSelectionSwaps = C_Traits.GetStagedChanges(configID)
```

> Returns IDs of Trait Nodes with pending changes, grouped by the type of change; Returns nothing if there are no pending changes

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeIDsWithPurchases` | `number[]` |  |
| `nodeIDsWithRefunds` | `number[]` |  |
| `nodeIDsWithSelectionSwaps` | `number[]` | Selection nodes that had a previously committed selected entry, and now have a different selected entry pending |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetStagedChangesCost

**Versions:** all flavors `[FRETM]`

```lua
costs = C_Traits.GetStagedChangesCost(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `costs` | [`TraitCurrencyCost[]`](#traitcurrencycost) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetSubTreeInfo

**Versions:** all flavors `[FRETM]`

```lua
subTreeInfo = C_Traits.GetSubTreeInfo(configID, subTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `subTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `subTreeInfo` | [`TraitSubTreeInfo`](#traitsubtreeinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetSystemIDByTreeID

**Versions:** all flavors `[FRETM]`

```lua
systemID = C_Traits.GetSystemIDByTreeID(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `systemID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitCurrencyForAchievement

**Versions:** Forever, Retail `[FR---]`

```lua
amount = C_Traits.GetTraitCurrencyForAchievement(traitCurrencyID, achievementID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `achievementID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitCurrencyInfo

**Versions:** all flavors `[FRETM]`

```lua
flags, type, currencyTypesID, icon = C_Traits.GetTraitCurrencyInfo(traitCurrencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `flags` | `number` |  |
| `type` | `number` |  |
| `currencyTypesID` | `number?` |  |
| `icon` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitDescription

**Versions:** all flavors `[FRETM]`

```lua
description = C_Traits.GetTraitDescription(entryID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitSystemFlags

**Versions:** all flavors `[FRETM]`

```lua
flags = C_Traits.GetTraitSystemFlags(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `flags` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTraitSystemWidgetSetID

**Versions:** all flavors `[FRETM]`

```lua
uiWidgetSetID = C_Traits.GetTraitSystemWidgetSetID(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiWidgetSetID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeCurrencyInfo

**Versions:** all flavors `[FRETM]`

```lua
treeCurrencyInfo = C_Traits.GetTreeCurrencyInfo(configID, treeID, excludeStagedChanges)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |
| `excludeStagedChanges` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `treeCurrencyInfo` | [`TreeCurrencyInfo[]`](#treecurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeHash

**Versions:** all flavors `[FRETM]`

```lua
result = C_Traits.GetTreeHash(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeInfo

**Versions:** all flavors `[FRETM]`

```lua
treeInfo = C_Traits.GetTreeInfo(configID, treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `treeInfo` | [`TraitTreeInfo`](#traittreeinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.GetTreeNodes

**Versions:** all flavors `[FRETM]`

```lua
nodeIDs = C_Traits.GetTreeNodes(treeID)
```

> Returns a list of nodeIDs, sorted ascending, for a given treeID. Contains nodes for all class specializations.

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Traits.HasValidInspectData

**Versions:** all flavors `[FRETM]`

```lua
hasValidInspectData = C_Traits.HasValidInspectData()
```

| Return | Type | Notes |
|---|---|---|
| `hasValidInspectData` | `bool` |  |

### C_Traits.IsReadyForCommit

**Versions:** all flavors `[FRETM]`

```lua
isReadyForCommit = C_Traits.IsReadyForCommit()
```

| Return | Type | Notes |
|---|---|---|
| `isReadyForCommit` | `bool` |  |

### C_Traits.PurchaseAllRanks

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.PurchaseAllRanks(configID, nodeID, ignoreCost)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `ignoreCost` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.PurchaseRank

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.PurchaseRank(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RefundAllRanks

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.RefundAllRanks(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RefundRank

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.RefundRank(configID, nodeID, clearEdges?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `clearEdges` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ResetTree

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.ResetTree(configID, treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.ResetTreeByCurrency

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.ResetTreeByCurrency(configID, treeID, traitCurrencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `treeID` | `number` |  |
| `traitCurrencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.RollbackConfig

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.RollbackConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.SetSelection

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.SetSelection(configID, nodeID, nodeEntryID?, clearEdges?)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `nodeEntryID` | `number?` |  |
| `clearEdges` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.StageConfig

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.StageConfig(configID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TalentTestUnlearnSpells

**Versions:** all flavors `[FRETM]`

```lua
C_Traits.TalentTestUnlearnSpells()
```

### C_Traits.TryPurchaseAllRanks

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.TryPurchaseAllRanks(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TryPurchaseToNode

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.TryPurchaseToNode(configID, nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Traits.TryRefundToNode

**Versions:** all flavors `[FRETM]`

```lua
success = C_Traits.TryRefundToNode(configID, nodeID, entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `configID` | `number` |  |
| `nodeID` | `number` |  |
| `entryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CONFIG_COMMIT_FAILED](#config_commit_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_COND_INFO_CHANGED](#trait_cond_info_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_CONFIG_CREATED](#trait_config_created) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_CONFIG_DELETED](#trait_config_deleted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_CONFIG_LIST_UPDATED](#trait_config_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_CONFIG_UPDATED](#trait_config_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_NODE_CHANGED](#trait_node_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_NODE_CHANGED_PARTIAL](#trait_node_changed_partial) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_NODE_ENTRY_UPDATED](#trait_node_entry_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_SUB_TREE_CHANGED](#trait_sub_tree_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_SYSTEM_INTERACTION_STARTED](#trait_system_interaction_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_SYSTEM_NPC_CLOSED](#trait_system_npc_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_TREE_CHANGED](#trait_tree_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRAIT_TREE_CURRENCY_INFO_UPDATED](#trait_tree_currency_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS](#try_purchase_to_node_partial_success) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CONFIG_COMMIT_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_COND_INFO_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `condID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_CONFIG_CREATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `configInfo` | [`TraitConfigInfo`](#traitconfiginfo) |  |

Flags: `SynchronousEvent`

### TRAIT_CONFIG_DELETED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_CONFIG_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAIT_CONFIG_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `configID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_NODE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_NODE_CHANGED_PARTIAL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `info` | [`TraitNodeInfoPartial`](#traitnodeinfopartial) |  |

Flags: `SynchronousEvent`

### TRAIT_NODE_ENTRY_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `nodeEntryID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_SUB_TREE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `subTreeID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_SYSTEM_INTERACTION_STARTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_SYSTEM_NPC_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRAIT_TREE_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent`

### TRAIT_TREE_CURRENCY_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SynchronousEvent`

### TRY_PURCHASE_TO_NODE_PARTIAL_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `nodeFinishedOn` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### GroupCurrencyInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `traitNodeGroupID` | `number` |  |
| `currencyInfos` | [`TreeCurrencyInfo[]`](#treecurrencyinfo) |  |

### IncreasedTraitData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `itemNameIncreasing` | `string` |  |
| `itemQualityIncreasing` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
| `numPointsIncreased` | `number` |  |

### TraitCondInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `condID` | `number` |  |
| `ranksGranted` | `number?` |  |
| `isAlwaysMet` | `bool` |  |
| `isMet` | `bool` | True if the source for the condition has been fulfilled. |
| `isGate` | `bool` |  |
| `isSufficient` | `bool` | True if meeting the requirements for the condition means any nodes using this condition are considered fulfilled if the condition is met. |
| `type` | `number` | The value from the TraitConditionType enum the condition uses. |
| `questID` | `number?` |  |
| `achievementID` | `number?` |  |
| `specSetID` | `number?` |  |
| `playerLevel` | `number?` |  |
| `traitCurrencyID` | `number?` |  |
| `spentAmountRequired` | `number?` |  |
| `tooltipFormat` | `string?` |  |
| `traitCondAccountElementID` | `number?` |  |

### TraitConfigInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `type` | [`TraitConfigType`](TraitConstants.md#traitconfigtype) |  |
| `name` | `string` |  |
| `treeIDs` | `number[]` |  |
| `usesSharedActionBars` | `bool` |  |

### TraitCurrencyCost

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `amount` | `number` |  |

### TraitDefinitionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `spellID` | `number?` |  |
| `overrideName` | `string?` |  |
| `overrideSubtext` | `string?` |  |
| `overrideDescription` | `string?` |  |
| `overrideIcon` | `number?` |  |
| `overriddenSpellID` | `number?` |  |
| `subType` | [`TraitDefinitionSubType?`](TraitConstants.md#traitdefinitionsubtype) |  |

### TraitEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `definitionID` | `number?` | Nil on SubTreeSelection Node Entries |
| `subTreeID` | `number?` | Populated only on SubTreeSelection Node Entries; This is the SubTree that is activated if this Entry is chosen |
| `type` | [`TraitNodeEntryType`](TraitConstants.md#traitnodeentrytype) |  |
| `maxRanks` | `number` |  |
| `isAvailable` | `bool` |  |
| `isDisplayError` | `bool` | True if this entry fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `conditionIDs` | `number[]` |  |

### TraitEntryRankInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `entryID` | `number` |  |
| `rank` | `number` |  |

### TraitGateInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `topLeftNodeID` | `number` |  |
| `conditionID` | `number` |  |

### TraitGroupDisplayInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `treeID` | `number` |  |
| `skillLineID` | `number` |  |
| `orderIndex` | `number` |  |
| `displayName` | `cstring` |  |
| `icon` | `number` |  |

### TraitNodeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `posX` | `number` |  |
| `posY` | `number` |  |
| `flags` | `number` |  |
| `entryIDs` | `number[]` |  |
| `entryIDsWithCommittedRanks` | `number[]` |  |
| `canPurchaseRank` | `bool` |  |
| `canRefundRank` | `bool` |  |
| `isAvailable` | `bool` |  |
| `isVisible` | `bool` |  |
| `isDisplayError` | `bool` | True if this node fails the TRAIT_CONDITION_TYPE_DISPLAY_ERROR condition check. Used to communicate a problem with the node to the player (e.g. A prerequisite node has not been purchased.) but will not prevent the player from spending points on the node. |
| `ranksPurchased` | `number` |  |
| `ranksIncreased` | `number` |  |
| `entryIDToRanksIncreased` | `LuaValueVariant` | A map of the entry IDs on this node to the number of ranks increased. This covers all entries on the node, which is important in the case of selection nodes where we have more than one option that could be increased. |
| `activeRank` | `number` |  |
| `currentRank` | `number` |  |
| `activeEntry` | [`TraitEntryRankInfo?`](#traitentryrankinfo) |  |
| `nextEntry` | [`TraitEntryRankInfo?`](#traitentryrankinfo) |  |
| `maxRanks` | `number` |  |
| `totalMaxRanks` | `number` |  |
| `type` | [`TraitNodeType`](TraitConstants.md#traitnodetype) |  |
| `visibleEdges` | [`TraitOutEdgeInfo[]`](#traitoutedgeinfo) |  |
| `meetsEdgeRequirements` | `bool` |  |
| `groupIDs` | `number[]` |  |
| `conditionIDs` | `number[]` |  |
| `isCascadeRepurchasable` | `bool` |  |
| `cascadeRepurchaseEntryID` | `number?` |  |
| `subTreeID` | `number?` | The SubTree this Node belongs to; Nil if it is not part of a SubTree |
| `subTreeActive` | `bool?` | True if this node has a SubTreeID, and the SubTree is chosen or staged; May be nil if not part of a SubTree at all |

### TraitNodeInfoPartial

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `canPurchaseRank` | `bool?` |  |
| `canRefundRank` | `bool?` |  |
| `isAvailable` | `bool?` |  |
| `isVisible` | `bool?` |  |
| `ranksPurchased` | `number?` |  |
| `activeRank` | `number?` |  |
| `currentRank` | `number?` |  |
| `meetsEdgeRequirements` | `bool?` |  |
| `isCascadeRepurchasable` | `bool?` |  |
| `activeEntryID` | `number?` |  |
| `subTreeActive` | `bool?` |  |

### TraitOutEdgeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `targetNode` | `number` |  |
| `type` | `number` |  |
| `visualStyle` | `number` |  |
| `isActive` | `bool` |  |

### TraitSubTreeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `string?` |  |
| `description` | `string?` |  |
| `iconElementID` | `textureAtlas?` |  |
| `traitCurrencyID` | `number?` |  |
| `isActive` | `bool` |  |
| `subTreeSelectionNodeIDs` | `number[]` | SubTreeSelectionNodes whose choice entries include this SubTree |
| `posX` | `number` | Center X node position calculated from the posX values of all of this subTree's nodes |
| `posY` | `number` | Topmost Y node position taken from the posY values of all of this subTree's nodes |

### TraitTreeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `gates` | [`TraitGateInfo[]`](#traitgateinfo) |  |
| `hideSingleRankNumbers` | `bool` |  |
| `cannotRefund` | `bool` |  |
| `rootNodeID` | `number?` |  |
| `uiTextureKit` | `textureKit` |  |
| `titleText` | `string?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `gates` | [`TraitGateInfo[]`](#traitgateinfo) |  |
| `hideSingleRankNumbers` | `bool` |  |
| `rootNodeID` | `number?` |  |
| `uiTextureKit` | `textureKit` |  |
| `titleText` | `string?` |  |

### TreeCurrencyInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `quantity` | `number` |  |
| `maxQuantity` | `number?` |  |
| `spent` | `number` |  |
| `spentInTree` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `traitCurrencyID` | `number` |  |
| `quantity` | `number` |  |
| `maxQuantity` | `number?` |  |
| `spent` | `number` |  |
