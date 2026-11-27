# C_WeeklyRewards

- **Present in:** Retail
- **Namespace:** `C_WeeklyRewards` (functions are called as `C_WeeklyRewards.Name(...)`)
- **Blizzard system name(s):** WeeklyRewards
- **Source file(s):** `WeeklyRewardsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreRewardsForCurrentRewardPeriod](#c_weeklyrewardsarerewardsforcurrentrewardperiod) | ✓ | · | · | · |
| [CanClaimRewards](#c_weeklyrewardscanclaimrewards) | ✓ | · | · | · |
| [ClaimReward](#c_weeklyrewardsclaimreward) | ✓ | · | · | · |
| [CloseInteraction](#c_weeklyrewardscloseinteraction) | ✓ | · | · | · |
| [GetActivities](#c_weeklyrewardsgetactivities) | ✓ | · | · | · |
| [GetActivityEncounterInfo](#c_weeklyrewardsgetactivityencounterinfo) | ✓ | · | · | · |
| [GetConquestWeeklyProgress](#c_weeklyrewardsgetconquestweeklyprogress) | ✓ | · | · | · |
| [GetDifficultyIDForActivityTier](#c_weeklyrewardsgetdifficultyidforactivitytier) | ✓ | · | · | · |
| [GetExampleRewardItemHyperlinks](#c_weeklyrewardsgetexamplerewarditemhyperlinks) | ✓ | · | · | · |
| [GetItemHyperlink](#c_weeklyrewardsgetitemhyperlink) | ✓ | · | · | · |
| [GetNextActivitiesIncrease](#c_weeklyrewardsgetnextactivitiesincrease) | ✓ | · | · | · |
| [GetNextMythicPlusIncrease](#c_weeklyrewardsgetnextmythicplusincrease) | ✓ | · | · | · |
| [GetNumCompletedDungeonRuns](#c_weeklyrewardsgetnumcompleteddungeonruns) | ✓ | · | · | · |
| [GetSortedProgressForActivity](#c_weeklyrewardsgetsortedprogressforactivity) | ✓ | · | · | · |
| [HasAvailableRewards](#c_weeklyrewardshasavailablerewards) | ✓ | · | · | · |
| [HasGeneratedRewards](#c_weeklyrewardshasgeneratedrewards) | ✓ | · | · | · |
| [HasInteraction](#c_weeklyrewardshasinteraction) | ✓ | · | · | · |
| [IsWeeklyChestRetired](#c_weeklyrewardsisweeklychestretired) | ✓ | · | · | · |
| [OnUIInteract](#c_weeklyrewardsonuiinteract) | ✓ | · | · | · |
| [ShouldShowFinalRetirementMessage](#c_weeklyrewardsshouldshowfinalretirementmessage) | ✓ | · | · | · |
| [ShouldShowRetirementMessage](#c_weeklyrewardsshouldshowretirementmessage) | ✓ | · | · | · |

### C_WeeklyRewards.AreRewardsForCurrentRewardPeriod

**Versions:** Retail `[R---]`

```lua
isCurrentPeriod = C_WeeklyRewards.AreRewardsForCurrentRewardPeriod()
```

| Return | Type | Notes |
|---|---|---|
| `isCurrentPeriod` | `bool` |  |

### C_WeeklyRewards.CanClaimRewards

**Versions:** Retail `[R---]`

```lua
canClaimRewards = C_WeeklyRewards.CanClaimRewards()
```

| Return | Type | Notes |
|---|---|---|
| `canClaimRewards` | `bool` |  |

### C_WeeklyRewards.ClaimReward

**Versions:** Retail `[R---]`

```lua
C_WeeklyRewards.ClaimReward(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.CloseInteraction

**Versions:** Retail `[R---]`

```lua
C_WeeklyRewards.CloseInteraction()
```

### C_WeeklyRewards.GetActivities

**Versions:** Retail `[R---]`

```lua
activities = C_WeeklyRewards.GetActivities(type?)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType?` |  |

| Return | Type | Notes |
|---|---|---|
| `activities` | [`WeeklyRewardActivityInfo[]`](#weeklyrewardactivityinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetActivityEncounterInfo

**Versions:** Retail `[R---]`

```lua
info = C_WeeklyRewards.GetActivityEncounterInfo(type, index)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`WeeklyRewardActivityEncounterInfo[]`](#weeklyrewardactivityencounterinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetConquestWeeklyProgress

**Versions:** Retail `[R---]`

```lua
weeklyProgress = C_WeeklyRewards.GetConquestWeeklyProgress()
```

| Return | Type | Notes |
|---|---|---|
| `weeklyProgress` | [`ConquestWeeklyProgress`](#conquestweeklyprogress) |  |

### C_WeeklyRewards.GetDifficultyIDForActivityTier

**Versions:** Retail `[R---]`

```lua
difficultyID = C_WeeklyRewards.GetDifficultyIDForActivityTier(activityTierID)
```

| Argument | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `difficultyID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetExampleRewardItemHyperlinks

**Versions:** Retail `[R---]`

```lua
hyperlink, upgradeHyperlink = C_WeeklyRewards.GetExampleRewardItemHyperlinks(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hyperlink` | `string` |  |
| `upgradeHyperlink` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetItemHyperlink

**Versions:** Retail `[R---]`

```lua
hyperlink = C_WeeklyRewards.GetItemHyperlink(itemDBID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemDBID` | `WeeklyRewardItemDBID` |  |

| Return | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNextActivitiesIncrease

**Versions:** Retail `[R---]`

```lua
hasSeasonData, nextActivityTierID, nextLevel, itemLevel = C_WeeklyRewards.GetNextActivitiesIncrease(activityTierID, level)
```

| Argument | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSeasonData` | `bool` |  |
| `nextActivityTierID` | `number?` |  |
| `nextLevel` | `number?` |  |
| `itemLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNextMythicPlusIncrease

**Versions:** Retail `[R---]`

```lua
hasSeasonData, nextMythicPlusLevel, itemLevel = C_WeeklyRewards.GetNextMythicPlusIncrease(mythicPlusLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `mythicPlusLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasSeasonData` | `bool` |  |
| `nextMythicPlusLevel` | `number?` |  |
| `itemLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.GetNumCompletedDungeonRuns

**Versions:** Retail `[R---]`

```lua
numHeroic, numMythic, numMythicPlus = C_WeeklyRewards.GetNumCompletedDungeonRuns()
```

| Return | Type | Notes |
|---|---|---|
| `numHeroic` | `number` |  |
| `numMythic` | `number` |  |
| `numMythicPlus` | `number` |  |

### C_WeeklyRewards.GetSortedProgressForActivity

**Versions:** Retail `[R---]`

```lua
progress = C_WeeklyRewards.GetSortedProgressForActivity(type, combineSharedDifficulty)
```

| Argument | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `combineSharedDifficulty` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `progress` | [`WeeklyRewardActivityTierProgress[]`](#weeklyrewardactivitytierprogress) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_WeeklyRewards.HasAvailableRewards

**Versions:** Retail `[R---]`

```lua
hasAvailableRewards = C_WeeklyRewards.HasAvailableRewards()
```

| Return | Type | Notes |
|---|---|---|
| `hasAvailableRewards` | `bool` |  |

### C_WeeklyRewards.HasGeneratedRewards

**Versions:** Retail `[R---]`

```lua
hasGeneratedRewards = C_WeeklyRewards.HasGeneratedRewards()
```

| Return | Type | Notes |
|---|---|---|
| `hasGeneratedRewards` | `bool` |  |

### C_WeeklyRewards.HasInteraction

**Versions:** Retail `[R---]`

```lua
isInteracting = C_WeeklyRewards.HasInteraction()
```

| Return | Type | Notes |
|---|---|---|
| `isInteracting` | `bool` |  |

### C_WeeklyRewards.IsWeeklyChestRetired

**Versions:** Retail `[R---]`

```lua
isRetired = C_WeeklyRewards.IsWeeklyChestRetired()
```

| Return | Type | Notes |
|---|---|---|
| `isRetired` | `bool` |  |

### C_WeeklyRewards.OnUIInteract

**Versions:** Retail `[R---]`

```lua
C_WeeklyRewards.OnUIInteract()
```

### C_WeeklyRewards.ShouldShowFinalRetirementMessage

**Versions:** Retail `[R---]`

```lua
showRetirementMessage = C_WeeklyRewards.ShouldShowFinalRetirementMessage()
```

| Return | Type | Notes |
|---|---|---|
| `showRetirementMessage` | `bool` |  |

### C_WeeklyRewards.ShouldShowRetirementMessage

**Versions:** Retail `[R---]`

```lua
showRetirementMessage = C_WeeklyRewards.ShouldShowRetirementMessage()
```

| Return | Type | Notes |
|---|---|---|
| `showRetirementMessage` | `bool` |  |

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [WEEKLY_REWARDS_ITEM_CHANGED](#weekly_rewards_item_changed) | ✓ | · | · | · |
| [WEEKLY_REWARDS_UPDATE](#weekly_rewards_update) | ✓ | · | · | · |

### WEEKLY_REWARDS_ITEM_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### WEEKLY_REWARDS_UPDATE

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ConquestProgressBarDisplayType

Lua: `Enum.ConquestProgressBarDisplayType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `FirstChest` | 0 |
| `AdditionalChest` | 1 |
| `Seasonal` | 2 |

### ConquestWeeklyProgress

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `progress` | `number` |  |
| `maxProgress` | `number` |  |
| `displayType` | [`ConquestProgressBarDisplayType`](#conquestprogressbardisplaytype) |  |
| `unlocksCompleted` | `number` |  |
| `maxUnlocks` | `number` |  |
| `sampleItemHyperlink` | `string` |  |

### WeeklyRewardActivityEncounterInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `bestDifficulty` | `number` |  |
| `uiOrder` | `number` |  |
| `instanceID` | `number` |  |

### WeeklyRewardActivityInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `type` | `WeeklyRewardChestThresholdType` |  |
| `index` | `luaIndex` |  |
| `threshold` | `number` |  |
| `progress` | `number` |  |
| `id` | `number` |  |
| `activityTierID` | `number` |  |
| `level` | `number` |  |
| `claimID` | `number?` |  |
| `raidString` | `cstring?` |  |
| `rewards` | [`WeeklyRewardActivityRewardInfo[]`](#weeklyrewardactivityrewardinfo) |  |

### WeeklyRewardActivityRewardInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `type` | `CachedRewardType` |  |
| `id` | `number` |  |
| `quantity` | `number` |  |
| `itemDBID` | `WeeklyRewardItemDBID?` |  |

### WeeklyRewardActivityTierProgress

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `activityTierID` | `number` |  |
| `difficulty` | `number` |  |
| `numPoints` | `number` |  |
