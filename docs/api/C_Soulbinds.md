# C_Soulbinds

- **Present in:** Forever, Retail
- **Namespace:** `C_Soulbinds` (functions are called as `C_Soulbinds.Name(...)`)
- **Blizzard system name(s):** Soulbinds
- **Source file(s):** `SoulbindsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ActivateSoulbind](#c_soulbindsactivatesoulbind) | ✓ | ✓ | · | · | · |
| [CanActivateSoulbind](#c_soulbindscanactivatesoulbind) | ✓ | ✓ | · | · | · |
| [CanModifySoulbind](#c_soulbindscanmodifysoulbind) | ✓ | ✓ | · | · | · |
| [CanResetConduitsInSoulbind](#c_soulbindscanresetconduitsinsoulbind) | ✓ | ✓ | · | · | · |
| [CanSwitchActiveSoulbindTreeBranch](#c_soulbindscanswitchactivesoulbindtreebranch) | ✓ | ✓ | · | · | · |
| [CloseUI](#c_soulbindscloseui) | ✓ | ✓ | · | · | · |
| [CommitPendingConduitsInSoulbind](#c_soulbindscommitpendingconduitsinsoulbind) | ✓ | ✓ | · | · | · |
| [FindNodeIDActuallyInstalled](#c_soulbindsfindnodeidactuallyinstalled) | ✓ | ✓ | · | · | · |
| [FindNodeIDAppearingInstalled](#c_soulbindsfindnodeidappearinginstalled) | ✓ | ✓ | · | · | · |
| [FindNodeIDPendingInstall](#c_soulbindsfindnodeidpendinginstall) | ✓ | ✓ | · | · | · |
| [FindNodeIDPendingUninstall](#c_soulbindsfindnodeidpendinguninstall) | ✓ | ✓ | · | · | · |
| [GetActiveSoulbindID](#c_soulbindsgetactivesoulbindid) | ✓ | ✓ | · | · | · |
| [GetConduitCollection](#c_soulbindsgetconduitcollection) | ✓ | ✓ | · | · | · |
| [GetConduitCollectionCount](#c_soulbindsgetconduitcollectioncount) | ✓ | ✓ | · | · | · |
| [GetConduitCollectionData](#c_soulbindsgetconduitcollectiondata) | ✓ | ✓ | · | · | · |
| [GetConduitCollectionDataAtCursor](#c_soulbindsgetconduitcollectiondataatcursor) | ✓ | ✓ | · | · | · |
| [GetConduitCollectionDataByVirtualID](#c_soulbindsgetconduitcollectiondatabyvirtualid) | ✓ | ✓ | · | · | · |
| [GetConduitDisplayed](#c_soulbindsgetconduitdisplayed) | ✓ | ✓ | · | · | · |
| [GetConduitHyperlink](#c_soulbindsgetconduithyperlink) | ✓ | ✓ | · | · | · |
| [GetConduitIDPendingInstall](#c_soulbindsgetconduitidpendinginstall) | ✓ | ✓ | · | · | · |
| [GetConduitQuality](#c_soulbindsgetconduitquality) | ✓ | ✓ | · | · | · |
| [GetConduitRank](#c_soulbindsgetconduitrank) | ✓ | ✓ | · | · | · |
| [GetConduitSpellID](#c_soulbindsgetconduitspellid) | ✓ | ✓ | · | · | · |
| [GetInstalledConduitID](#c_soulbindsgetinstalledconduitid) | ✓ | ✓ | · | · | · |
| [GetNode](#c_soulbindsgetnode) | ✓ | ✓ | · | · | · |
| [GetSoulbindData](#c_soulbindsgetsoulbinddata) | ✓ | ✓ | · | · | · |
| [GetSpecsAssignedToSoulbind](#c_soulbindsgetspecsassignedtosoulbind) | ✓ | ✓ | · | · | · |
| [GetTree](#c_soulbindsgettree) | ✓ | ✓ | · | · | · |
| [HasAnyInstalledConduitInSoulbind](#c_soulbindshasanyinstalledconduitinsoulbind) | ✓ | ✓ | · | · | · |
| [HasAnyPendingConduits](#c_soulbindshasanypendingconduits) | ✓ | ✓ | · | · | · |
| [HasPendingConduitsInSoulbind](#c_soulbindshaspendingconduitsinsoulbind) | ✓ | ✓ | · | · | · |
| [IsConduitInstalled](#c_soulbindsisconduitinstalled) | ✓ | ✓ | · | · | · |
| [IsConduitInstalledInSoulbind](#c_soulbindsisconduitinstalledinsoulbind) | ✓ | ✓ | · | · | · |
| [IsItemConduitByItemInfo](#c_soulbindsisitemconduitbyiteminfo) | ✓ | ✓ | · | · | · |
| [IsNodePendingModify](#c_soulbindsisnodependingmodify) | ✓ | ✓ | · | · | · |
| [IsUnselectedConduitPendingInSoulbind](#c_soulbindsisunselectedconduitpendinginsoulbind) | ✓ | ✓ | · | · | · |
| [ModifyNode](#c_soulbindsmodifynode) | ✓ | ✓ | · | · | · |
| [SelectNode](#c_soulbindsselectnode) | ✓ | ✓ | · | · | · |
| [UnmodifyNode](#c_soulbindsunmodifynode) | ✓ | ✓ | · | · | · |

### C_Soulbinds.ActivateSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.ActivateSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanActivateSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result, errorDescription = C_Soulbinds.CanActivateSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `errorDescription` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanModifySoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.CanModifySoulbind()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.CanResetConduitsInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result, errorDescription = C_Soulbinds.CanResetConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |
| `errorDescription` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.CanSwitchActiveSoulbindTreeBranch

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.CanSwitchActiveSoulbindTreeBranch()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.CloseUI

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.CloseUI()
```

### C_Soulbinds.CommitPendingConduitsInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.CommitPendingConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDActuallyInstalled

**Versions:** Forever, Retail `[FR---]`

```lua
nodeID = C_Soulbinds.FindNodeIDActuallyInstalled(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDAppearingInstalled

**Versions:** Forever, Retail `[FR---]`

```lua
nodeID = C_Soulbinds.FindNodeIDAppearingInstalled(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDPendingInstall

**Versions:** Forever, Retail `[FR---]`

```lua
nodeID = C_Soulbinds.FindNodeIDPendingInstall(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.FindNodeIDPendingUninstall

**Versions:** Forever, Retail `[FR---]`

```lua
nodeID = C_Soulbinds.FindNodeIDPendingUninstall(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetActiveSoulbindID

**Versions:** Forever, Retail `[FR---]`

```lua
soulbindID = C_Soulbinds.GetActiveSoulbindID()
```

| Return | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

### C_Soulbinds.GetConduitCollection

**Versions:** Forever, Retail `[FR---]`

```lua
collectionData = C_Soulbinds.GetConduitCollection(conduitType)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitType` | [`SoulbindConduitType`](SoulbindsConstants.md#soulbindconduittype) |  |

| Return | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData[]`](#conduitcollectiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitCollectionCount

**Versions:** Forever, Retail `[FR---]`

```lua
count = C_Soulbinds.GetConduitCollectionCount()
```

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_Soulbinds.GetConduitCollectionData

**Versions:** Forever, Retail `[FR---]`

```lua
collectionData = C_Soulbinds.GetConduitCollectionData(conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData?`](#conduitcollectiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitCollectionDataAtCursor

**Versions:** Forever, Retail `[FR---]`

```lua
collectionData = C_Soulbinds.GetConduitCollectionDataAtCursor()
```

| Return | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData?`](#conduitcollectiondata) |  |

### C_Soulbinds.GetConduitCollectionDataByVirtualID

**Versions:** Forever, Retail `[FR---]`

```lua
collectionData = C_Soulbinds.GetConduitCollectionDataByVirtualID(virtualID)
```

| Argument | Type | Notes |
|---|---|---|
| `virtualID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData?`](#conduitcollectiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitDisplayed

**Versions:** Forever, Retail `[FR---]`

```lua
conduitID = C_Soulbinds.GetConduitDisplayed(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitHyperlink

**Versions:** Forever, Retail `[FR---]`

```lua
link = C_Soulbinds.GetConduitHyperlink(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `link` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitIDPendingInstall

**Versions:** Forever, Retail `[FR---]`

```lua
conduitID = C_Soulbinds.GetConduitIDPendingInstall(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitQuality

**Versions:** Forever, Retail `[FR---]`

```lua
quality = C_Soulbinds.GetConduitQuality(conduitID, rank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `rank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `quality` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitRank

**Versions:** Forever, Retail `[FR---]`

```lua
conduitRank = C_Soulbinds.GetConduitRank(conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `conduitRank` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetConduitSpellID

**Versions:** Forever, Retail `[FR---]`

```lua
spellID = C_Soulbinds.GetConduitSpellID(conduitID, conduitRank)
```

| Argument | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetInstalledConduitID

**Versions:** Forever, Retail `[FR---]`

```lua
conduitID = C_Soulbinds.GetInstalledConduitID(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetNode

**Versions:** Forever, Retail `[FR---]`

```lua
node = C_Soulbinds.GetNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `node` | [`SoulbindNode`](#soulbindnode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetSoulbindData

**Versions:** Forever, Retail `[FR---]`

```lua
data = C_Soulbinds.GetSoulbindData(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`SoulbindData`](#soulbinddata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetSpecsAssignedToSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
specIDs = C_Soulbinds.GetSpecsAssignedToSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.GetTree

**Versions:** Forever, Retail `[FR---]`

```lua
tree = C_Soulbinds.GetTree(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `tree` | [`SoulbindTree`](#soulbindtree) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.HasAnyInstalledConduitInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.HasAnyInstalledConduitInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.HasAnyPendingConduits

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.HasAnyPendingConduits()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_Soulbinds.HasPendingConduitsInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.HasPendingConduitsInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsConduitInstalled

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.IsConduitInstalled(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsConduitInstalledInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.IsConduitInstalledInSoulbind(soulbindID, conduitID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |
| `conduitID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsItemConduitByItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.IsItemConduitByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsNodePendingModify

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.IsNodePendingModify(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.IsUnselectedConduitPendingInSoulbind

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_Soulbinds.IsUnselectedConduitPendingInSoulbind(soulbindID)
```

| Argument | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.ModifyNode

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.ModifyNode(nodeID, conduitID, type)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `conduitID` | `number` |  |
| `type` | [`SoulbindConduitTransactionType`](SoulbindsConstants.md#soulbindconduittransactiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.SelectNode

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.SelectNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Soulbinds.UnmodifyNode

**Versions:** Forever, Retail `[FR---]`

```lua
C_Soulbinds.UnmodifyNode(nodeID)
```

| Argument | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SOULBIND_ACTIVATED](#soulbind_activated) | ✓ | ✓ | · | · | · |
| [SOULBIND_CONDUIT_COLLECTION_CLEARED](#soulbind_conduit_collection_cleared) | ✓ | ✓ | · | · | · |
| [SOULBIND_CONDUIT_COLLECTION_REMOVED](#soulbind_conduit_collection_removed) | ✓ | ✓ | · | · | · |
| [SOULBIND_CONDUIT_COLLECTION_UPDATED](#soulbind_conduit_collection_updated) | ✓ | ✓ | · | · | · |
| [SOULBIND_CONDUIT_INSTALLED](#soulbind_conduit_installed) | ✓ | ✓ | · | · | · |
| [SOULBIND_CONDUIT_UNINSTALLED](#soulbind_conduit_uninstalled) | ✓ | ✓ | · | · | · |
| [SOULBIND_FORGE_INTERACTION_ENDED](#soulbind_forge_interaction_ended) | ✓ | ✓ | · | · | · |
| [SOULBIND_FORGE_INTERACTION_STARTED](#soulbind_forge_interaction_started) | ✓ | ✓ | · | · | · |
| [SOULBIND_NODE_LEARNED](#soulbind_node_learned) | ✓ | ✓ | · | · | · |
| [SOULBIND_NODE_UNLEARNED](#soulbind_node_unlearned) | ✓ | ✓ | · | · | · |
| [SOULBIND_NODE_UPDATED](#soulbind_node_updated) | ✓ | ✓ | · | · | · |
| [SOULBIND_PATH_CHANGED](#soulbind_path_changed) | ✓ | ✓ | · | · | · |
| [SOULBIND_PENDING_CONDUIT_CHANGED](#soulbind_pending_conduit_changed) | ✓ | ✓ | · | · | · |

### SOULBIND_ACTIVATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `soulbindID` | `number` |  |

Flags: `SynchronousEvent`

### SOULBIND_CONDUIT_COLLECTION_CLEARED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SOULBIND_CONDUIT_COLLECTION_REMOVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |

Flags: `SynchronousEvent`

### SOULBIND_CONDUIT_COLLECTION_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `collectionData` | [`ConduitCollectionData`](#conduitcollectiondata) |  |

Flags: `SynchronousEvent`

### SOULBIND_CONDUIT_INSTALLED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `data` | [`SoulbindConduitData`](#soulbindconduitdata) |  |

Flags: `SynchronousEvent`

### SOULBIND_CONDUIT_UNINSTALLED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `data` | [`SoulbindConduitData`](#soulbindconduitdata) |  |

Flags: `SynchronousEvent`

### SOULBIND_FORGE_INTERACTION_ENDED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SOULBIND_FORGE_INTERACTION_STARTED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SOULBIND_NODE_LEARNED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent`

### SOULBIND_NODE_UNLEARNED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent`

### SOULBIND_NODE_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SynchronousEvent`

### SOULBIND_PATH_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SOULBIND_PENDING_CONDUIT_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |
| `conduitID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ConduitCollectionData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |
| `conduitItemLevel` | `number` |  |
| `conduitType` | [`SoulbindConduitType`](SoulbindsConstants.md#soulbindconduittype) |  |
| `conduitSpecSetID` | `number` |  |
| `conduitSpecIDs` | `number[]` |  |
| `conduitSpecName` | `cstring?` |  |
| `covenantID` | `number?` |  |
| `conduitItemID` | `number` |  |

### SoulbindConduitData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |

### SoulbindData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `covenantID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `textureKit` | `textureKit` |  |
| `unlocked` | `bool` |  |
| `cvarIndex` | `luaIndex` |  |
| `tree` | [`SoulbindTree`](#soulbindtree) |  |
| `modelSceneData` | [`SoulbindModelSceneData`](#soulbindmodelscenedata) |  |
| `activationSoundKitID` | `number` |  |
| `playerConditionReason` | `cstring?` |  |

### SoulbindModelSceneData

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |
| `modelSceneActorID` | `number` |  |

### SoulbindNode

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `row` | `number` |  |
| `column` | `number` |  |
| `icon` | `fileID` |  |
| `spellID` | `number` |  |
| `playerConditionReason` | `cstring?` |  |
| `conduitID` | `number` |  |
| `conduitRank` | `number` |  |
| `state` | [`SoulbindNodeState`](SoulbindsConstants.md#soulbindnodestate) |  |
| `conduitType` | [`SoulbindConduitType?`](SoulbindsConstants.md#soulbindconduittype) |  |
| `parentNodeIDs` | `number[]` |  |
| `failureRenownRequirement` | `number?` |  |
| `socketEnhanced` | `bool?` |  |

### SoulbindTree

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `editable` | `bool` |  |
| `nodes` | [`SoulbindNode[]`](#soulbindnode) |  |
