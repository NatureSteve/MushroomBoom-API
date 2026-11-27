# C_MythicPlus

- **Present in:** all flavors
- **Namespace:** `C_MythicPlus` (functions are called as `C_MythicPlus.Name(...)`)
- **Blizzard system name(s):** MythicPlusInfo
- **Source file(s):** `MythicPlusInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentAffixes](#c_mythicplusgetcurrentaffixes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentSeason](#c_mythicplusgetcurrentseason) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentSeasonValues](#c_mythicplusgetcurrentseasonvalues) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCurrentUIDisplaySeason](#c_mythicplusgetcurrentuidisplayseason) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetEndOfRunGearSequenceLevel](#c_mythicplusgetendofrungearsequencelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLastWeeklyBestInformation](#c_mythicplusgetlastweeklybestinformation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOwnedKeystoneChallengeMapID](#c_mythicplusgetownedkeystonechallengemapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOwnedKeystoneLevel](#c_mythicplusgetownedkeystonelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOwnedKeystoneMapID](#c_mythicplusgetownedkeystonemapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRewardLevelForDifficultyLevel](#c_mythicplusgetrewardlevelfordifficultylevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRewardLevelFromKeystoneLevel](#c_mythicplusgetrewardlevelfromkeystonelevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRunHistory](#c_mythicplusgetrunhistory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSeasonBestAffixScoreInfoForMap](#c_mythicplusgetseasonbestaffixscoreinfoformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSeasonBestForMap](#c_mythicplusgetseasonbestformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSeasonBestMythicRatingFromThisExpansion](#c_mythicplusgetseasonbestmythicratingfromthisexpansion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSeasonTimesForMap](#c_mythicplusgetseasontimesformap) | · | · | ✓ | ✓ | ✓ |
| [GetWeeklyBestForMap](#c_mythicplusgetweeklybestformap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetWeeklyChestRewardLevel](#c_mythicplusgetweeklychestrewardlevel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsMythicPlusActive](#c_mythicplusismythicplusactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestCurrentAffixes](#c_mythicplusrequestcurrentaffixes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestMapInfo](#c_mythicplusrequestmapinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestRewards](#c_mythicplusrequestrewards) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_MythicPlus.GetCurrentAffixes

**Versions:** all flavors `[FRETM]`

```lua
affixIDs = C_MythicPlus.GetCurrentAffixes()
```

| Return | Type | Notes |
|---|---|---|
| `affixIDs` | [`MythicPlusKeystoneAffix[]`](#mythicpluskeystoneaffix) |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetCurrentSeason

**Versions:** all flavors `[FRETM]`

```lua
seasonID = C_MythicPlus.GetCurrentSeason()
```

| Return | Type | Notes |
|---|---|---|
| `seasonID` | `number` |  |

### C_MythicPlus.GetCurrentSeasonValues

**Versions:** all flavors `[FRETM]`

```lua
displaySeasonID, milestoneSeasonID, rewardSeasonID = C_MythicPlus.GetCurrentSeasonValues()
```

| Return | Type | Notes |
|---|---|---|
| `displaySeasonID` | `number` |  |
| `milestoneSeasonID` | `number` |  |
| `rewardSeasonID` | `number` |  |

### C_MythicPlus.GetCurrentUIDisplaySeason

**Versions:** all flavors `[FRETM]`

```lua
seasonID = C_MythicPlus.GetCurrentUIDisplaySeason()
```

| Return | Type | Notes |
|---|---|---|
| `seasonID` | `number?` |  |

### C_MythicPlus.GetEndOfRunGearSequenceLevel

**Versions:** all flavors `[FRETM]`

```lua
sequenceLevel = C_MythicPlus.GetEndOfRunGearSequenceLevel(keystoneLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `keystoneLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sequenceLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetLastWeeklyBestInformation

**Versions:** all flavors `[FRETM]`

```lua
challengeMapId, level = C_MythicPlus.GetLastWeeklyBestInformation()
```

| Return | Type | Notes |
|---|---|---|
| `challengeMapId` | `number` |  |
| `level` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneChallengeMapID

**Versions:** all flavors `[FRETM]`

```lua
challengeMapID = C_MythicPlus.GetOwnedKeystoneChallengeMapID()
```

| Return | Type | Notes |
|---|---|---|
| `challengeMapID` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneLevel

**Versions:** all flavors `[FRETM]`

```lua
keyStoneLevel = C_MythicPlus.GetOwnedKeystoneLevel()
```

| Return | Type | Notes |
|---|---|---|
| `keyStoneLevel` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetOwnedKeystoneMapID

**Versions:** all flavors `[FRETM]`

```lua
mapID = C_MythicPlus.GetOwnedKeystoneMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetRewardLevelForDifficultyLevel

**Versions:** all flavors `[FRETM]`

```lua
weeklyRewardLevel, endOfRunRewardLevel = C_MythicPlus.GetRewardLevelForDifficultyLevel(difficultyLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `difficultyLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `weeklyRewardLevel` | `number` |  |
| `endOfRunRewardLevel` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetRewardLevelFromKeystoneLevel

**Versions:** all flavors `[FRETM]`

```lua
rewardLevel = C_MythicPlus.GetRewardLevelFromKeystoneLevel(keystoneLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `keystoneLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rewardLevel` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetRunHistory

**Versions:** all flavors `[FRETM]`

```lua
runs = C_MythicPlus.GetRunHistory(includePreviousWeeks, includeIncompleteRuns, currentSeasonOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `includePreviousWeeks` | `bool` | default `False` |
| `includeIncompleteRuns` | `bool` | default `False` |
| `currentSeasonOnly` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `runs` | [`MythicPlusRunInfo[]`](#mythicplusruninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestAffixScoreInfoForMap

**Versions:** all flavors `[FRETM]`

```lua
affixScores, bestOverAllScore = C_MythicPlus.GetSeasonBestAffixScoreInfoForMap(mapChallengeModeID)
```

> Gets the active players best runs by the seasonal tracked affixes as well as their overall score for the current season.

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `affixScores` | [`MythicPlusAffixScoreInfo[]`](MythicPlusInfoShared.md#mythicplusaffixscoreinfo) |  |
| `bestOverAllScore` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestForMap

**Versions:** all flavors `[FRETM]`

```lua
intimeInfo, overtimeInfo = C_MythicPlus.GetSeasonBestForMap(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `intimeInfo` | [`MapSeasonBestInfo?`](#mapseasonbestinfo) |  |
| `overtimeInfo` | [`MapSeasonBestInfo?`](#mapseasonbestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion

**Versions:** all flavors `[FRETM]`

```lua
bestSeasonScore, bestSeason = C_MythicPlus.GetSeasonBestMythicRatingFromThisExpansion()
```

| Return | Type | Notes |
|---|---|---|
| `bestSeasonScore` | `number` |  |
| `bestSeason` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetSeasonTimesForMap

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
timeInfo = C_MythicPlus.GetSeasonTimesForMap(mapChallengeModeID)
```

> Gets the active player's best and last time for a map.

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `timeInfo` | [`SeasonTimeInfo`](#seasontimeinfo) |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetWeeklyBestForMap

**Versions:** all flavors `[FRETM]`

**Signature in Forever, Retail, Era, TBC:**

```lua
durationSec, level, completionDate, affixIDs, members, dungeonScore = C_MythicPlus.GetWeeklyBestForMap(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`CalendarTime`](Time.md#calendartime) |  |
| `affixIDs` | `number[]` |  |
| `members` | [`MythicPlusMember[]`](#mythicplusmember) |  |
| `dungeonScore` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in MoP:**

```lua
durationSec, level, completionDate, affixIDs, members, dungeonScore = C_MythicPlus.GetWeeklyBestForMap(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`MythicPlusDate`](#mythicplusdate) |  |
| `affixIDs` | `number[]` |  |
| `members` | [`MythicPlusMember[]`](#mythicplusmember) |  |
| `dungeonScore` | `number` |  |

Flags: `MayReturnNothing`

### C_MythicPlus.GetWeeklyChestRewardLevel

**Versions:** all flavors `[FRETM]`

```lua
currentWeekBestLevel, weeklyRewardLevel, nextDifficultyWeeklyRewardLevel, nextBestLevel = C_MythicPlus.GetWeeklyChestRewardLevel()
```

| Return | Type | Notes |
|---|---|---|
| `currentWeekBestLevel` | `number` |  |
| `weeklyRewardLevel` | `number` |  |
| `nextDifficultyWeeklyRewardLevel` | `number` |  |
| `nextBestLevel` | `number` |  |

### C_MythicPlus.IsMythicPlusActive

**Versions:** all flavors `[FRETM]`

```lua
isMythicPlusActive = C_MythicPlus.IsMythicPlusActive()
```

| Return | Type | Notes |
|---|---|---|
| `isMythicPlusActive` | `bool` |  |

### C_MythicPlus.RequestCurrentAffixes

**Versions:** all flavors `[FRETM]`

```lua
C_MythicPlus.RequestCurrentAffixes()
```

### C_MythicPlus.RequestMapInfo

**Versions:** all flavors `[FRETM]`

```lua
C_MythicPlus.RequestMapInfo()
```

### C_MythicPlus.RequestRewards

**Versions:** all flavors `[FRETM]`

```lua
C_MythicPlus.RequestRewards()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MYTHIC_PLUS_CURRENT_AFFIX_UPDATE](#mythic_plus_current_affix_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MYTHIC_PLUS_NEW_WEEKLY_RECORD](#mythic_plus_new_weekly_record) | ✓ | ✓ | ✓ | ✓ | ✓ |

### MYTHIC_PLUS_CURRENT_AFFIX_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MYTHIC_PLUS_NEW_WEEKLY_RECORD

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `completionMilliseconds` | `number` |  |
| `level` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MapSeasonBestInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail, Era, TBC:**

| Field | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`CalendarTime`](Time.md#calendartime) |  |
| `affixIDs` | `number[]` |  |
| `members` | [`MythicPlusMember[]`](#mythicplusmember) |  |
| `dungeonScore` | `number` |  |

**In MoP:**

| Field | Type | Notes |
|---|---|---|
| `durationSec` | `number` |  |
| `level` | `number` |  |
| `completionDate` | [`MythicPlusDate`](#mythicplusdate) |  |
| `affixIDs` | `number[]` |  |
| `members` | [`MythicPlusMember[]`](#mythicplusmember) |  |
| `dungeonScore` | `number` |  |

### MythicPlusDate

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `year` | `number` |  |
| `month` | `number` |  |
| `day` | `number` |  |
| `hour` | `number` |  |
| `minute` | `number` |  |
| `weekday` | `luaIndex` |  |

### MythicPlusKeystoneAffix

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `seasonID` | `number` |  |

### MythicPlusMember

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `specID` | `number` |  |
| `classID` | `number` |  |

### MythicPlusRunInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail, Era, TBC:**

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `level` | `number` |  |
| `thisWeek` | `bool` |  |
| `completed` | `bool` |  |
| `runScore` | `number` |  |
| `durationSec` | `number` |  |
| `completionDate` | [`CalendarTime`](Time.md#calendartime) |  |
| `season` | `number` |  |

**In MoP:**

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `level` | `number` |  |
| `thisWeek` | `bool` |  |
| `completed` | `bool` |  |
| `runScore` | `number` |  |
| `durationSec` | `number` |  |
| `completionDate` | [`MythicPlusDate`](#mythicplusdate) |  |
| `season` | `number` |  |

### SeasonTimeInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `bestTime` | `number` |  |
| `lastTime` | `number` |  |
| `medal` | `number` |  |
