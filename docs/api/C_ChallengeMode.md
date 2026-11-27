# C_ChallengeMode

- **Present in:** all flavors
- **Namespace:** `C_ChallengeMode` (functions are called as `C_ChallengeMode.Name(...)`)
- **Blizzard system name(s):** ChallengeModeInfo
- **Source file(s):** `ChallengeModeInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanUseKeystoneInCurrentMap](#c_challengemodecanusekeystoneincurrentmap) | ✓ | ✓ | · | · | · |
| [ClearKeystone](#c_challengemodeclearkeystone) | ✓ | ✓ | · | · | · |
| [CloseKeystoneFrame](#c_challengemodeclosekeystoneframe) | ✓ | ✓ | · | · | · |
| [GetActiveChallengeMapID](#c_challengemodegetactivechallengemapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveKeystoneInfo](#c_challengemodegetactivekeystoneinfo) | ✓ | ✓ | · | · | · |
| [GetAffixInfo](#c_challengemodegetaffixinfo) | ✓ | ✓ | · | · | · |
| [GetChallengeBestTime](#c_challengemodegetchallengebesttime) | · | · | ✓ | ✓ | ✓ |
| [GetChallengeCompletionInfo](#c_challengemodegetchallengecompletioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetChallengeGuildBestTimeInfo](#c_challengemodegetchallengeguildbesttimeinfo) | · | · | ✓ | ✓ | ✓ |
| [GetChallengeMapRewardInfo](#c_challengemodegetchallengemaprewardinfo) | · | · | ✓ | ✓ | ✓ |
| [GetChallengeModeMapTimes](#c_challengemodegetchallengemodemaptimes) | · | · | ✓ | ✓ | ✓ |
| [GetChallengeRealmBestTimeInfo](#c_challengemodegetchallengerealmbesttimeinfo) | · | · | ✓ | ✓ | ✓ |
| [GetDeathCount](#c_challengemodegetdeathcount) | ✓ | ✓ | · | · | · |
| [GetDungeonScoreRarityColor](#c_challengemodegetdungeonscoreraritycolor) | ✓ | ✓ | · | · | · |
| [GetGuildLeaders](#c_challengemodegetguildleaders) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetKeystoneLevelRarityColor](#c_challengemodegetkeystonelevelraritycolor) | ✓ | ✓ | · | · | · |
| [GetLeaverPenaltyWarningTimeLeft](#c_challengemodegetleaverpenaltywarningtimeleft) | ✓ | ✓ | · | · | · |
| [GetMapScoreInfo](#c_challengemodegetmapscoreinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapTable](#c_challengemodegetmaptable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMapUIInfo](#c_challengemodegetmapuiinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumChallengeMapRewards](#c_challengemodegetnumchallengemaprewards) | · | · | ✓ | ✓ | ✓ |
| [GetNumMedals](#c_challengemodegetnummedals) | · | · | ✓ | ✓ | ✓ |
| [GetOverallDungeonScore](#c_challengemodegetoveralldungeonscore) | ✓ | ✓ | · | · | · |
| [GetPowerLevelDamageHealthMod](#c_challengemodegetpowerleveldamagehealthmod) | ✓ | ✓ | · | · | · |
| [GetSlottedKeystoneInfo](#c_challengemodegetslottedkeystoneinfo) | ✓ | ✓ | · | · | · |
| [GetSpecificDungeonOverallScoreRarityColor](#c_challengemodegetspecificdungeonoverallscoreraritycolor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSpecificDungeonScoreRarityColor](#c_challengemodegetspecificdungeonscoreraritycolor) | ✓ | ✓ | · | · | · |
| [GetStartTime](#c_challengemodegetstarttime) | ✓ | ✓ | · | · | · |
| [HasSlottedKeystone](#c_challengemodehasslottedkeystone) | ✓ | ✓ | · | · | · |
| [IsChallengeModeActive](#c_challengemodeischallengemodeactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsChallengeModeEnabled](#c_challengemodeischallengemodeenabled) | · | · | ✓ | ✓ | ✓ |
| [IsChallengeModeResettable](#c_challengemodeischallengemoderesettable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveKeystone](#c_challengemoderemovekeystone) | ✓ | ✓ | · | · | · |
| [RequestChallengeModeLeaderboard](#c_challengemoderequestchallengemodeleaderboard) | · | · | ✓ | ✓ | ✓ |
| [RequestLeaders](#c_challengemoderequestleaders) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [Reset](#c_challengemodereset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SlotKeystone](#c_challengemodeslotkeystone) | ✓ | ✓ | · | · | · |
| [StartChallengeMode](#c_challengemodestartchallengemode) | ✓ | ✓ | · | · | · |

### C_ChallengeMode.CanUseKeystoneInCurrentMap

**Versions:** Forever, Retail `[FR---]`

```lua
canUse = C_ChallengeMode.CanUseKeystoneInCurrentMap(itemLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `itemLocation` | `ItemLocation (ItemLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `canUse` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.ClearKeystone

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChallengeMode.ClearKeystone()
```

### C_ChallengeMode.CloseKeystoneFrame

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChallengeMode.CloseKeystoneFrame()
```

### C_ChallengeMode.GetActiveChallengeMapID

**Versions:** all flavors `[FRETM]`

```lua
mapChallengeModeID = C_ChallengeMode.GetActiveChallengeMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number?` |  |

### C_ChallengeMode.GetActiveKeystoneInfo

**Versions:** Forever, Retail `[FR---]`

```lua
activeKeystoneLevel, activeAffixIDs, wasActiveKeystoneCharged = C_ChallengeMode.GetActiveKeystoneInfo()
```

| Return | Type | Notes |
|---|---|---|
| `activeKeystoneLevel` | `number` |  |
| `activeAffixIDs` | `number[]` |  |
| `wasActiveKeystoneCharged` | `bool` |  |

### C_ChallengeMode.GetAffixInfo

**Versions:** Forever, Retail `[FR---]`

```lua
name, description, filedataid = C_ChallengeMode.GetAffixInfo(affixID)
```

| Argument | Type | Notes |
|---|---|---|
| `affixID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `filedataid` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetChallengeBestTime

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
guildBestTime, realmBestTime = C_ChallengeMode.GetChallengeBestTime(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `guildBestTime` | `number?` |  |
| `realmBestTime` | `number?` |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetChallengeCompletionInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_ChallengeMode.GetChallengeCompletionInfo()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`ChallengeCompletionInfo`](#challengecompletioninfo) |  |

### C_ChallengeMode.GetChallengeGuildBestTimeInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
guildBestTime = C_ChallengeMode.GetChallengeGuildBestTimeInfo(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `guildBestTime` | [`ChallengeModeBestTime`](#challengemodebesttime) |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetChallengeMapRewardInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
itemID, name, iconID, quantity, isCurrency = C_ChallengeMode.GetChallengeMapRewardInfo(mapID, medal, index)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `medal` | `number` |  |
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `name` | `cstring` |  |
| `iconID` | `number` |  |
| `quantity` | `number` |  |
| `isCurrency` | `bool` |  |

### C_ChallengeMode.GetChallengeModeMapTimes

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
mapTimes = C_ChallengeMode.GetChallengeModeMapTimes(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapTimes` | `number[]` |  |

### C_ChallengeMode.GetChallengeRealmBestTimeInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
guildBestTime = C_ChallengeMode.GetChallengeRealmBestTimeInfo(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `guildBestTime` | [`ChallengeModeBestTime`](#challengemodebesttime) |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetDeathCount

**Versions:** Forever, Retail `[FR---]`

```lua
numDeaths, timeLost = C_ChallengeMode.GetDeathCount()
```

| Return | Type | Notes |
|---|---|---|
| `numDeaths` | `number` |  |
| `timeLost` | `number` |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetDungeonScoreRarityColor

**Versions:** Forever, Retail `[FR---]`

```lua
scoreColor = C_ChallengeMode.GetDungeonScoreRarityColor(dungeonScore)
```

> Returns a color value from the passed in overall season M+ rating.

| Argument | Type | Notes |
|---|---|---|
| `dungeonScore` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `scoreColor` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetGuildLeaders

**Versions:** all flavors `[FRETM]`

```lua
topAttempt = C_ChallengeMode.GetGuildLeaders()
```

| Return | Type | Notes |
|---|---|---|
| `topAttempt` | [`ChallengeModeGuildTopAttempt[]`](#challengemodeguildtopattempt) |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetKeystoneLevelRarityColor

**Versions:** Forever, Retail `[FR---]`

```lua
levelScore = C_ChallengeMode.GetKeystoneLevelRarityColor(level)
```

> Returns a color value from the passed in keystone level.

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `levelScore` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft

**Versions:** Forever, Retail `[FR---]`

```lua
timeLeftSeconds = C_ChallengeMode.GetLeaverPenaltyWarningTimeLeft()
```

> Returns how much time is left before player is automatically flagged as a leaver (and removed from the group) for exiting a restricted challenge mode instance

| Return | Type | Notes |
|---|---|---|
| `timeLeftSeconds` | `number` | default `0` |

### C_ChallengeMode.GetMapScoreInfo

**Versions:** all flavors `[FRETM]`

```lua
displayScores = C_ChallengeMode.GetMapScoreInfo()
```

| Return | Type | Notes |
|---|---|---|
| `displayScores` | [`MythicPlusRatingLinkInfo[]`](MythicPlusInfoShared.md#mythicplusratinglinkinfo) |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetMapTable

**Versions:** all flavors `[FRETM]`

```lua
mapChallengeModeIDs = C_ChallengeMode.GetMapTable()
```

| Return | Type | Notes |
|---|---|---|
| `mapChallengeModeIDs` | `number[]` |  |

### C_ChallengeMode.GetMapUIInfo

**Versions:** all flavors `[FRETM]`

```lua
name, id, timeLimit, texture, backgroundTexture, mapID = C_ChallengeMode.GetMapUIInfo(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `id` | `number` |  |
| `timeLimit` | `number` |  |
| `texture` | `number?` |  |
| `backgroundTexture` | `number` |  |
| `mapID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetNumChallengeMapRewards

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
numRewards = C_ChallengeMode.GetNumChallengeMapRewards(mapID, medal)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `medal` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `numRewards` | `number` |  |

### C_ChallengeMode.GetNumMedals

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
numMedals = C_ChallengeMode.GetNumMedals(mapID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `numMedals` | `number` |  |

### C_ChallengeMode.GetOverallDungeonScore

**Versions:** Forever, Retail `[FR---]`

```lua
overallDungeonScore = C_ChallengeMode.GetOverallDungeonScore()
```

> Gets the overall season mythic+ rating for the player.

| Return | Type | Notes |
|---|---|---|
| `overallDungeonScore` | `number` |  |

### C_ChallengeMode.GetPowerLevelDamageHealthMod

**Versions:** Forever, Retail `[FR---]`

```lua
damageMod, healthMod = C_ChallengeMode.GetPowerLevelDamageHealthMod(powerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `powerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `damageMod` | `number` |  |
| `healthMod` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetSlottedKeystoneInfo

**Versions:** Forever, Retail `[FR---]`

```lua
mapChallengeModeID, affixIDs, keystoneLevel = C_ChallengeMode.GetSlottedKeystoneInfo()
```

| Return | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `affixIDs` | `number[]` |  |
| `keystoneLevel` | `number` |  |

Flags: `MayReturnNothing`

### C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor

**Versions:** all flavors `[FRETM]`

```lua
specificDungeonOverallScoreColor = C_ChallengeMode.GetSpecificDungeonOverallScoreRarityColor(specificDungeonOverallScore)
```

> Returns a color value from the passed in mythic+ rating from the combined affix scores for a specific dungeon

| Argument | Type | Notes |
|---|---|---|
| `specificDungeonOverallScore` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specificDungeonOverallScoreColor` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetSpecificDungeonScoreRarityColor

**Versions:** Forever, Retail `[FR---]`

```lua
specificDungeonScoreColor = C_ChallengeMode.GetSpecificDungeonScoreRarityColor(specificDungeonScore)
```

> Returns a color value from the passed in mythic+ rating for a specific dungeon.

| Argument | Type | Notes |
|---|---|---|
| `specificDungeonScore` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `specificDungeonScoreColor` | `colorRGB (ColorMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.GetStartTime

**Versions:** Forever, Retail `[FR---]`

```lua
startTime = C_ChallengeMode.GetStartTime()
```

| Return | Type | Notes |
|---|---|---|
| `startTime` | `number` |  |

### C_ChallengeMode.HasSlottedKeystone

**Versions:** Forever, Retail `[FR---]`

```lua
hasSlottedKeystone = C_ChallengeMode.HasSlottedKeystone()
```

| Return | Type | Notes |
|---|---|---|
| `hasSlottedKeystone` | `bool` |  |

### C_ChallengeMode.IsChallengeModeActive

**Versions:** all flavors `[FRETM]`

```lua
challengeModeActive = C_ChallengeMode.IsChallengeModeActive()
```

| Return | Type | Notes |
|---|---|---|
| `challengeModeActive` | `bool` |  |

### C_ChallengeMode.IsChallengeModeEnabled

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
isEnabled = C_ChallengeMode.IsChallengeModeEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |

### C_ChallengeMode.IsChallengeModeResettable

**Versions:** all flavors `[FRETM]`

```lua
canReset = C_ChallengeMode.IsChallengeModeResettable()
```

| Return | Type | Notes |
|---|---|---|
| `canReset` | `bool` |  |

### C_ChallengeMode.RemoveKeystone

**Versions:** Forever, Retail `[FR---]`

```lua
removalSuccessful = C_ChallengeMode.RemoveKeystone()
```

| Return | Type | Notes |
|---|---|---|
| `removalSuccessful` | `bool` |  |

### C_ChallengeMode.RequestChallengeModeLeaderboard

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_ChallengeMode.RequestChallengeModeLeaderboard(mapID, challengeModeID, page)
```

> Request a page of challenge mode leaderboards that will be returned in a 'CHALLENGE_MODE_LEADERBOARD_RESULT' event

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `challengeModeID` | `number` |  |
| `page` | `number` |  |

### C_ChallengeMode.RequestLeaders

**Versions:** all flavors `[FRETM]`

```lua
C_ChallengeMode.RequestLeaders(mapChallengeModeID)
```

| Argument | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ChallengeMode.Reset

**Versions:** all flavors `[FRETM]`

```lua
C_ChallengeMode.Reset()
```

### C_ChallengeMode.SlotKeystone

**Versions:** Forever, Retail `[FR---]`

```lua
C_ChallengeMode.SlotKeystone()
```

### C_ChallengeMode.StartChallengeMode

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_ChallengeMode.StartChallengeMode()
```

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CHALLENGE_MODE_COMPLETED](#challenge_mode_completed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_COMPLETED_REWARDS](#challenge_mode_completed_rewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_DEATH_COUNT_UPDATED](#challenge_mode_death_count_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN](#challenge_mode_keystone_receptable_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_KEYSTONE_SLOTTED](#challenge_mode_keystone_slotted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_LEADERBOARD_RESULT](#challenge_mode_leaderboard_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_LEADERS_UPDATE](#challenge_mode_leaders_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_LEAVER_TIMER_ENDED](#challenge_mode_leaver_timer_ended) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_LEAVER_TIMER_STARTED](#challenge_mode_leaver_timer_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_MAPS_UPDATE](#challenge_mode_maps_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_MEMBER_INFO_UPDATED](#challenge_mode_member_info_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_NEW_RECORD](#challenge_mode_new_record) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_RESET](#challenge_mode_reset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CHALLENGE_MODE_START](#challenge_mode_start) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CHALLENGE_MODE_COMPLETED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_COMPLETED_REWARDS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `medal` | `number` |  |
| `timeMS` | `number` |  |
| `money` | `number` |  |
| `rewards` | [`ChallengeModeReward[]`](#challengemodereward) |  |

Flags: `SynchronousEvent`

### CHALLENGE_MODE_DEATH_COUNT_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_KEYSTONE_RECEPTABLE_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_KEYSTONE_SLOTTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `keystoneID` | `number` |  |

Flags: `SynchronousEvent`

### CHALLENGE_MODE_LEADERBOARD_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `challengeModeID` | `number` |  |
| `page` | `number` |  |
| `results` | [`MythicPlusLeaderboardResult[]`](MythicPlusInfoShared.md#mythicplusleaderboardresult) |  |

Flags: `SynchronousEvent`

### CHALLENGE_MODE_LEADERS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_LEAVER_TIMER_ENDED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_LEAVER_TIMER_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_MAPS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_MEMBER_INFO_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CHALLENGE_MODE_NEW_RECORD

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `timeMS` | `number` |  |
| `medal` | `number` |  |

Flags: `SynchronousEvent`

### CHALLENGE_MODE_RESET

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SynchronousEvent`

### CHALLENGE_MODE_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### ChallengeCompletionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` | default `0` |
| `level` | `number` | default `0` |
| `time` | `number` | default `0` |
| `onTime` | `bool` | default `False` |
| `keystoneUpgradeLevels` | `number` | default `0` |
| `practiceRun` | `bool` | default `False` |
| `oldOverallDungeonScore` | `number?` |  |
| `newOverallDungeonScore` | `number?` |  |
| `isMapRecord` | `bool` | default `False` |
| `isAffixRecord` | `bool` | default `False` |
| `isEligibleForScore` | `bool` | default `False` |
| `members` | [`ChallengeModeCompletionMemberInfo[]`](#challengemodecompletionmemberinfo) |  |

### ChallengeModeBestTime

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `mapChallengeModeID` | `number` |  |
| `durationMs` | `number` |  |
| `members` | [`ChallengeModeBestTimeMember[]`](#challengemodebesttimemember) |  |

### ChallengeModeBestTimeMember

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |
| `className` | `cstring` |  |
| `specializationID` | `number` |  |

### ChallengeModeCompletionMemberInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `memberGUID` | `WOWGUID` |  |
| `name` | `string` |  |

### ChallengeModeGuildAttemptMember

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |

### ChallengeModeGuildTopAttempt

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `classFileName` | `cstring` |  |
| `keystoneLevel` | `number` |  |
| `mapChallengeModeID` | `number` |  |
| `isYou` | `bool` |  |
| `members` | [`ChallengeModeGuildAttemptMember[]`](#challengemodeguildattemptmember) |  |

### ChallengeModeReward

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `rewardID` | `number` |  |
| `displayInfoID` | `number` |  |
| `quantity` | `number` |  |
| `isCurrency` | `bool` |  |
