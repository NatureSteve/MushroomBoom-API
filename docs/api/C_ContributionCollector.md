# C_ContributionCollector

- **Present in:** all flavors
- **Namespace:** `C_ContributionCollector` (functions are called as `C_ContributionCollector.Name(...)`)
- **Blizzard system name(s):** ContributionCollector
- **Source file(s):** `ContributionCollectorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [Close](#c_contributioncollectorclose) | ✓ | ✓ | · | · | · |
| [Contribute](#c_contributioncollectorcontribute) | ✓ | ✓ | · | · | · |
| [GetActive](#c_contributioncollectorgetactive) | ✓ | ✓ | · | · | · |
| [GetAtlases](#c_contributioncollectorgetatlases) | ✓ | ✓ | · | · | · |
| [GetBuffs](#c_contributioncollectorgetbuffs) | ✓ | ✓ | · | · | · |
| [GetContributionAppearance](#c_contributioncollectorgetcontributionappearance) | ✓ | ✓ | · | · | · |
| [GetContributionCollectorsForMap](#c_contributioncollectorgetcontributioncollectorsformap) | ✓ | ✓ | · | · | · |
| [GetContributionResult](#c_contributioncollectorgetcontributionresult) | ✓ | ✓ | · | · | · |
| [GetDescription](#c_contributioncollectorgetdescription) | ✓ | ✓ | · | · | · |
| [GetManagedContributionsForCreatureID](#c_contributioncollectorgetmanagedcontributionsforcreatureid) | ✓ | ✓ | · | · | · |
| [GetName](#c_contributioncollectorgetname) | ✓ | ✓ | · | · | · |
| [GetOrderIndex](#c_contributioncollectorgetorderindex) | ✓ | ✓ | · | · | · |
| [GetRequiredContributionCurrency](#c_contributioncollectorgetrequiredcontributioncurrency) | ✓ | ✓ | · | · | · |
| [GetRequiredContributionItem](#c_contributioncollectorgetrequiredcontributionitem) | ✓ | ✓ | · | · | · |
| [GetRewardQuestID](#c_contributioncollectorgetrewardquestid) | ✓ | ✓ | · | · | · |
| [GetState](#c_contributioncollectorgetstate) | ✓ | ✓ | · | · | · |
| [HasPendingContribution](#c_contributioncollectorhaspendingcontribution) | ✓ | ✓ | · | · | · |
| [IsAwaitingRewardQuestData](#c_contributioncollectorisawaitingrewardquestdata) | ✓ | ✓ | · | · | · |

### C_ContributionCollector.Close

**Versions:** Forever, Retail `[FR---]`

```lua
C_ContributionCollector.Close()
```

### C_ContributionCollector.Contribute

**Versions:** Forever, Retail `[FR---]`

```lua
C_ContributionCollector.Contribute(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetActive

**Versions:** Forever, Retail `[FR---]`

```lua
contributionID, ... = C_ContributionCollector.GetActive()
```

| Return | Type | Notes |
|---|---|---|
| `contributionID` | `number` | stride 1 |

### C_ContributionCollector.GetAtlases

**Versions:** Forever, Retail `[FR---]`

```lua
atlasName = C_ContributionCollector.GetAtlases(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `atlasName` | `textureAtlas[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetBuffs

**Versions:** Forever, Retail `[FR---]`

```lua
spellID, ... = C_ContributionCollector.GetBuffs(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellID` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetContributionAppearance

**Versions:** Forever, Retail `[FR---]`

```lua
appearance = C_ContributionCollector.GetContributionAppearance(contributionID, contributionState)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |
| `contributionState` | [`ContributionState`](GarrisonConstants.md#contributionstate) |  |

| Return | Type | Notes |
|---|---|---|
| `appearance` | [`ContributionAppearance?`](#contributionappearance) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetContributionCollectorsForMap

**Versions:** Forever, Retail `[FR---]`

```lua
contributionCollectors = C_ContributionCollector.GetContributionCollectorsForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `contributionCollectors` | [`ContributionMapInfo[]`](#contributionmapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetContributionResult

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_ContributionCollector.GetContributionResult(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | [`ContributionResult`](#contributionresult) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetDescription

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_ContributionCollector.GetDescription(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `description` | `cstring` | default `` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetManagedContributionsForCreatureID

**Versions:** Forever, Retail `[FR---]`

```lua
contributionID, ... = C_ContributionCollector.GetManagedContributionsForCreatureID(creatureID)
```

| Argument | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `contributionID` | `number` | stride 1 |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetName

**Versions:** Forever, Retail `[FR---]`

```lua
name = C_ContributionCollector.GetName(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` | default `` |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetOrderIndex

**Versions:** Forever, Retail `[FR---]`

```lua
orderIndex = C_ContributionCollector.GetOrderIndex(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `orderIndex` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRequiredContributionCurrency

**Versions:** Forever, Retail `[FR---]`

```lua
currencyID, currencyAmount = C_ContributionCollector.GetRequiredContributionCurrency(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number` | default `0` |
| `currencyAmount` | `number` | default `0` |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRequiredContributionItem

**Versions:** Forever, Retail `[FR---]`

```lua
itemID, itemCount = C_ContributionCollector.GetRequiredContributionItem(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` | default `0` |
| `itemCount` | `number` | default `0` |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetRewardQuestID

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_ContributionCollector.GetRewardQuestID(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.GetState

**Versions:** Forever, Retail `[FR---]`

```lua
contributionState, contributionPercentageComplete, timeOfNextStateChange, startTime = C_ContributionCollector.GetState(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `contributionState` | [`ContributionState`](GarrisonConstants.md#contributionstate) | default `None` |
| `contributionPercentageComplete` | `number` |  |
| `timeOfNextStateChange` | `time_t?` |  |
| `startTime` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.HasPendingContribution

**Versions:** Forever, Retail `[FR---]`

```lua
hasPending = C_ContributionCollector.HasPendingContribution(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasPending` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ContributionCollector.IsAwaitingRewardQuestData

**Versions:** Forever, Retail `[FR---]`

```lua
awaitingData = C_ContributionCollector.IsAwaitingRewardQuestData(contributionID)
```

| Argument | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `awaitingData` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CONTRIBUTION_CHANGED](#contribution_changed) | ✓ | ✓ | · | · | · |
| [CONTRIBUTION_COLLECTOR_PENDING](#contribution_collector_pending) | ✓ | ✓ | · | · | · |
| [CONTRIBUTION_COLLECTOR_UPDATE](#contribution_collector_update) | ✓ | ✓ | · | · | · |
| [CONTRIBUTION_COLLECTOR_UPDATE_SINGLE](#contribution_collector_update_single) | ✓ | ✓ | · | · | · |

### CONTRIBUTION_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `state` | [`ContributionState`](GarrisonConstants.md#contributionstate) |  |
| `result` | [`ContributionResult`](#contributionresult) |  |
| `name` | `string` |  |
| `contributionID` | `number` | stride 1 |

Flags: `SynchronousEvent`

### CONTRIBUTION_COLLECTOR_PENDING

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |
| `isPending` | `bool` |  |
| `result` | `number` |  |

Flags: `SynchronousEvent`

### CONTRIBUTION_COLLECTOR_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### CONTRIBUTION_COLLECTOR_UPDATE_SINGLE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `contributionID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ContributionAppearance

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `stateName` | `cstring` |  |
| `stateColor` | `colorRGB (ColorMixin)` |  |
| `tooltipLine` | `cstring` |  |
| `tooltipUseTimeRemaining` | `bool` |  |
| `statusBarAtlas` | `textureAtlas` |  |
| `borderAtlas` | `textureAtlas` |  |
| `bannerAtlas` | `textureAtlas` |  |

### ContributionMapInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `areaPoiID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `string` |  |
| `collectorCreatureID` | `number` |  |

### ContributionResult

Lua: `Enum.ContributionResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `MustBeNearNpc` | 1 |
| `IncorrectState` | 2 |
| `InvalidID` | 3 |
| `QuestDataMissing` | 4 |
| `FailedConditionCheck` | 5 |
| `UnableToCompleteTurnIn` | 6 |
| `InternalError` | 7 |
