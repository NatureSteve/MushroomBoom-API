# C_QuestLog

- **Present in:** all flavors
- **Namespace:** `C_QuestLog` (functions are called as `C_QuestLog.Name(...)`)
- **Blizzard system name(s):** QuestLog
- **Source file(s):** `QuestLogDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AbandonQuest](#c_questlogabandonquest) | ✓ | ✓ | · | · | · |
| [AddQuestWatch](#c_questlogaddquestwatch) | ✓ | ✓ | · | · | · |
| [AddWorldQuestWatch](#c_questlogaddworldquestwatch) | ✓ | ✓ | · | · | · |
| [CanAbandonQuest](#c_questlogcanabandonquest) | ✓ | ✓ | · | · | · |
| [DoesQuestAwardReputationWithFaction](#c_questlogdoesquestawardreputationwithfaction) | ✓ | ✓ | · | · | · |
| [GetAbandonQuest](#c_questloggetabandonquest) | ✓ | ✓ | · | · | · |
| [GetAbandonQuestItems](#c_questloggetabandonquestitems) | ✓ | ✓ | · | · | · |
| [GetActivePreyQuest](#c_questloggetactivepreyquest) | ✓ | ✓ | · | · | · |
| [GetActiveThreatMaps](#c_questloggetactivethreatmaps) | ✓ | ✓ | · | · | · |
| [GetAllCompletedQuestIDs](#c_questloggetallcompletedquestids) | ✓ | ✓ | · | · | · |
| [GetBountiesForMapID](#c_questloggetbountiesformapid) | ✓ | ✓ | · | · | · |
| [GetBountySetInfoForMapID](#c_questloggetbountysetinfoformapid) | ✓ | ✓ | · | · | · |
| [GetDistanceSqToQuest](#c_questloggetdistancesqtoquest) | ✓ | ✓ | · | · | · |
| [GetHeaderIndexForQuest](#c_questloggetheaderindexforquest) | ✓ | ✓ | · | · | · |
| [GetInfo](#c_questloggetinfo) | ✓ | ✓ | · | · | · |
| [GetLogIndexForQuestID](#c_questloggetlogindexforquestid) | ✓ | ✓ | · | · | · |
| [GetMapForQuestPOIs](#c_questloggetmapforquestpois) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumQuests](#c_questloggetmaxnumquests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMaxNumQuestsCanAccept](#c_questloggetmaxnumquestscanaccept) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNextWaypoint](#c_questloggetnextwaypoint) | ✓ | ✓ | · | · | · |
| [GetNextWaypointForMap](#c_questloggetnextwaypointformap) | ✓ | ✓ | · | · | · |
| [GetNextWaypointText](#c_questloggetnextwaypointtext) | ✓ | ✓ | · | · | · |
| [GetNumQuestLogEntries](#c_questloggetnumquestlogentries) | ✓ | ✓ | · | · | · |
| [GetNumQuestObjectives](#c_questloggetnumquestobjectives) | ✓ | ✓ | · | · | · |
| [GetNumQuestWatches](#c_questloggetnumquestwatches) | ✓ | ✓ | · | · | · |
| [GetNumWorldQuestWatches](#c_questloggetnumworldquestwatches) | ✓ | ✓ | · | · | · |
| [GetQuestAdditionalHighlights](#c_questloggetquestadditionalhighlights) | ✓ | ✓ | · | · | · |
| [GetQuestDetailsTheme](#c_questloggetquestdetailstheme) | ✓ | ✓ | · | · | · |
| [GetQuestDifficultyLevel](#c_questloggetquestdifficultylevel) | ✓ | ✓ | · | · | · |
| [GetQuestIDForLogIndex](#c_questloggetquestidforlogindex) | ✓ | ✓ | · | · | · |
| [GetQuestIDForQuestWatchIndex](#c_questloggetquestidforquestwatchindex) | ✓ | ✓ | · | · | · |
| [GetQuestIDForWorldQuestWatchIndex](#c_questloggetquestidforworldquestwatchindex) | ✓ | ✓ | · | · | · |
| [GetQuestInfo](#c_questloggetquestinfo) | · | · | ✓ | ✓ | ✓ |
| [GetQuestLogMajorFactionReputationRewards](#c_questloggetquestlogmajorfactionreputationrewards) | ✓ | ✓ | · | · | · |
| [GetQuestLogPortraitGiver](#c_questloggetquestlogportraitgiver) | ✓ | ✓ | · | · | · |
| [GetQuestObjectives](#c_questloggetquestobjectives) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestRewardCurrencies](#c_questloggetquestrewardcurrencies) | ✓ | ✓ | · | · | · |
| [GetQuestRewardCurrencyInfo](#c_questloggetquestrewardcurrencyinfo) | ✓ | ✓ | · | · | · |
| [GetQuestTagInfo](#c_questloggetquesttaginfo) | ✓ | ✓ | · | · | · |
| [GetQuestTimers](#c_questloggetquesttimers) | ✓ | ✓ | · | · | · |
| [GetQuestType](#c_questloggetquesttype) | ✓ | ✓ | · | · | · |
| [GetQuestWatchType](#c_questloggetquestwatchtype) | ✓ | ✓ | · | · | · |
| [GetQuestsOnMap](#c_questloggetquestsonmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRequiredMoney](#c_questloggetrequiredmoney) | ✓ | ✓ | · | · | · |
| [GetSelectedQuest](#c_questloggetselectedquest) | ✓ | ✓ | · | · | · |
| [GetSuggestedGroupSize](#c_questloggetsuggestedgroupsize) | ✓ | ✓ | · | · | · |
| [GetTimeAllowed](#c_questloggettimeallowed) | ✓ | ✓ | · | · | · |
| [GetTitleForLogIndex](#c_questloggettitleforlogindex) | ✓ | ✓ | · | · | · |
| [GetTitleForQuestID](#c_questloggettitleforquestid) | ✓ | ✓ | · | · | · |
| [GetTrivialRange](#c_questloggettrivialrange) | ✓ | ✓ | · | · | · |
| [GetZoneStoryInfo](#c_questloggetzonestoryinfo) | ✓ | ✓ | · | · | · |
| [HasActiveThreats](#c_questloghasactivethreats) | ✓ | ✓ | · | · | · |
| [IsAccountQuest](#c_questlogisaccountquest) | ✓ | ✓ | · | · | · |
| [IsComplete](#c_questlogiscomplete) | ✓ | ✓ | · | · | · |
| [IsEliteQuest](#c_questlogiselitequest) | ✓ | ✓ | · | · | · |
| [IsFailed](#c_questlogisfailed) | ✓ | ✓ | · | · | · |
| [IsImportantQuest](#c_questlogisimportantquest) | ✓ | ✓ | · | · | · |
| [IsMetaQuest](#c_questlogismetaquest) | ✓ | ✓ | · | · | · |
| [IsOnMap](#c_questlogisonmap) | ✓ | ✓ | · | · | · |
| [IsOnQuest](#c_questlogisonquest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPushableQuest](#c_questlogispushablequest) | ✓ | ✓ | · | · | · |
| [IsQuestBounty](#c_questlogisquestbounty) | ✓ | ✓ | · | · | · |
| [IsQuestCalling](#c_questlogisquestcalling) | ✓ | ✓ | · | · | · |
| [IsQuestCriteriaForBounty](#c_questlogisquestcriteriaforbounty) | ✓ | ✓ | · | · | · |
| [IsQuestDisabledForSession](#c_questlogisquestdisabledforsession) | ✓ | ✓ | · | · | · |
| [IsQuestFlaggedCompleted](#c_questlogisquestflaggedcompleted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsQuestFlaggedCompletedOnAccount](#c_questlogisquestflaggedcompletedonaccount) | ✓ | ✓ | · | · | · |
| [IsQuestFromContentPush](#c_questlogisquestfromcontentpush) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsQuestInvasion](#c_questlogisquestinvasion) | ✓ | ✓ | · | · | · |
| [IsQuestReplayable](#c_questlogisquestreplayable) | ✓ | ✓ | · | · | · |
| [IsQuestReplayedRecently](#c_questlogisquestreplayedrecently) | ✓ | ✓ | · | · | · |
| [IsQuestTask](#c_questlogisquesttask) | ✓ | ✓ | · | · | · |
| [IsQuestTrivial](#c_questlogisquesttrivial) | ✓ | ✓ | · | · | · |
| [IsRepeatableQuest](#c_questlogisrepeatablequest) | ✓ | ✓ | · | · | · |
| [IsThreatQuest](#c_questlogisthreatquest) | ✓ | ✓ | · | · | · |
| [IsUnitOnQuest](#c_questlogisunitonquest) | ✓ | ✓ | · | · | · |
| [IsWorldQuest](#c_questlogisworldquest) | ✓ | ✓ | · | · | · |
| [QuestCanHaveWarModeBonus](#c_questlogquestcanhavewarmodebonus) | ✓ | ✓ | · | · | · |
| [QuestContainsFirstTimeRepBonusForPlayer](#c_questlogquestcontainsfirsttimerepbonusforplayer) | ✓ | ✓ | · | · | · |
| [QuestHasQuestSessionBonus](#c_questlogquesthasquestsessionbonus) | ✓ | ✓ | · | · | · |
| [QuestHasWarModeBonus](#c_questlogquesthaswarmodebonus) | ✓ | ✓ | · | · | · |
| [QuestIgnoresAccountCompletedFiltering](#c_questlogquestignoresaccountcompletedfiltering) | ✓ | ✓ | · | · | · |
| [ReadyForTurnIn](#c_questlogreadyforturnin) | ✓ | ✓ | · | · | · |
| [RemoveQuestWatch](#c_questlogremovequestwatch) | ✓ | ✓ | · | · | · |
| [RemoveWorldQuestWatch](#c_questlogremoveworldquestwatch) | ✓ | ✓ | · | · | · |
| [RequestLoadQuestByID](#c_questlogrequestloadquestbyid) | ✓ | ✓ | · | · | · |
| [SetAbandonQuest](#c_questlogsetabandonquest) | ✓ | ✓ | · | · | · |
| [SetMapForQuestPOIs](#c_questlogsetmapforquestpois) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSelectedQuest](#c_questlogsetselectedquest) | ✓ | ✓ | · | · | · |
| [ShouldDisplayTimeRemaining](#c_questlogshoulddisplaytimeremaining) | ✓ | ✓ | · | · | · |
| [ShouldShowQuestRewards](#c_questlogshouldshowquestrewards) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SortQuestWatches](#c_questlogsortquestwatches) | ✓ | ✓ | · | · | · |
| [UnitIsRelatedToActiveQuest](#c_questlogunitisrelatedtoactivequest) | ✓ | ✓ | · | · | · |
| [UpdateCampaignHeaders](#c_questlogupdatecampaignheaders) | ✓ | ✓ | · | · | · |

### C_QuestLog.AbandonQuest

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.AbandonQuest()
```

### C_QuestLog.AddQuestWatch

**Versions:** Forever, Retail `[FR---]`

```lua
wasWatched = C_QuestLog.AddQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `wasWatched` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.AddWorldQuestWatch

**Versions:** Forever, Retail `[FR---]`

```lua
wasWatched = C_QuestLog.AddWorldQuestWatch(questID, watchType?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `watchType` | [`QuestWatchType?`](#questwatchtype) |  |

| Return | Type | Notes |
|---|---|---|
| `wasWatched` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.CanAbandonQuest

**Versions:** Forever, Retail `[FR---]`

```lua
canAbandon = C_QuestLog.CanAbandonQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canAbandon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.DoesQuestAwardReputationWithFaction

**Versions:** Forever, Retail `[FR---]`

```lua
awardsReputation = C_QuestLog.DoesQuestAwardReputationWithFaction(questID, targetFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `targetFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `awardsReputation` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetAbandonQuest

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetAbandonQuest()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

### C_QuestLog.GetAbandonQuestItems

**Versions:** Forever, Retail `[FR---]`

```lua
itemIDs = C_QuestLog.GetAbandonQuestItems()
```

| Return | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetActivePreyQuest

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetActivePreyQuest()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetActiveThreatMaps

**Versions:** Forever, Retail `[FR---]`

```lua
uiMapIDs = C_QuestLog.GetActiveThreatMaps()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapIDs` | `number[]` |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetAllCompletedQuestIDs

**Versions:** Forever, Retail `[FR---]`

```lua
quests = C_QuestLog.GetAllCompletedQuestIDs()
```

| Return | Type | Notes |
|---|---|---|
| `quests` | `number[]` |  |

### C_QuestLog.GetBountiesForMapID

**Versions:** Forever, Retail `[FR---]`

```lua
bounties = C_QuestLog.GetBountiesForMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bounties` | [`BountyInfo[]?`](BountyShared.md#bountyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetBountySetInfoForMapID

**Versions:** Forever, Retail `[FR---]`

```lua
displayLocation, lockQuestID, bountySetID, isActivitySet = C_QuestLog.GetBountySetInfoForMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `displayLocation` | [`MapOverlayDisplayLocation`](#mapoverlaydisplaylocation) |  |
| `lockQuestID` | `number` |  |
| `bountySetID` | `number` |  |
| `isActivitySet` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetDistanceSqToQuest

**Versions:** Forever, Retail `[FR---]`

```lua
distanceSq, onContinent = C_QuestLog.GetDistanceSqToQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `distanceSq` | `number` |  |
| `onContinent` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetHeaderIndexForQuest

**Versions:** Forever, Retail `[FR---]`

```lua
index = C_QuestLog.GetHeaderIndexForQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `index` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_QuestLog.GetInfo(questLogIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`QuestInfo?`](#questinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetLogIndexForQuestID

**Versions:** Forever, Retail `[FR---]`

```lua
questLogIndex = C_QuestLog.GetLogIndexForQuestID(questID)
```

> Only returns a log index for actual quests, not headers

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetMapForQuestPOIs

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = C_QuestLog.GetMapForQuestPOIs()
```

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

### C_QuestLog.GetMaxNumQuests

**Versions:** all flavors `[FRETM]`

```lua
maxNumQuests = C_QuestLog.GetMaxNumQuests()
```

> This is the maximum number of quests a player can be on, including hidden quests, world quests, emissaries etc

| Return | Type | Notes |
|---|---|---|
| `maxNumQuests` | `number` |  |

### C_QuestLog.GetMaxNumQuestsCanAccept

**Versions:** all flavors `[FRETM]`

```lua
maxNumQuestsCanAccept = C_QuestLog.GetMaxNumQuestsCanAccept()
```

> This is the maximum number of standard quests a player can accept. These are quests that are normally visible in the quest log.

| Return | Type | Notes |
|---|---|---|
| `maxNumQuestsCanAccept` | `number` |  |

### C_QuestLog.GetNextWaypoint

**Versions:** Forever, Retail `[FR---]`

```lua
mapID, x, y = C_QuestLog.GetNextWaypoint(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNextWaypointForMap

**Versions:** Forever, Retail `[FR---]`

```lua
x, y = C_QuestLog.GetNextWaypointForMap(questID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `x` | `number` |  |
| `y` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNextWaypointText

**Versions:** Forever, Retail `[FR---]`

```lua
waypointText = C_QuestLog.GetNextWaypointText(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `waypointText` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNumQuestLogEntries

**Versions:** Forever, Retail `[FR---]`

```lua
numShownEntries, numQuests = C_QuestLog.GetNumQuestLogEntries()
```

| Return | Type | Notes |
|---|---|---|
| `numShownEntries` | `number` |  |
| `numQuests` | `number` |  |

### C_QuestLog.GetNumQuestObjectives

**Versions:** Forever, Retail `[FR---]`

```lua
leaderboardCount = C_QuestLog.GetNumQuestObjectives(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `leaderboardCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetNumQuestWatches

**Versions:** Forever, Retail `[FR---]`

```lua
numQuestWatches = C_QuestLog.GetNumQuestWatches()
```

| Return | Type | Notes |
|---|---|---|
| `numQuestWatches` | `number` |  |

### C_QuestLog.GetNumWorldQuestWatches

**Versions:** Forever, Retail `[FR---]`

```lua
numQuestWatches = C_QuestLog.GetNumWorldQuestWatches()
```

| Return | Type | Notes |
|---|---|---|
| `numQuestWatches` | `number` |  |

### C_QuestLog.GetQuestAdditionalHighlights

**Versions:** Forever, Retail `[FR---]`

```lua
uiMapID, worldQuests, worldQuestsElite, dungeons, treasures = C_QuestLog.GetQuestAdditionalHighlights(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `worldQuests` | `bool` |  |
| `worldQuestsElite` | `bool` |  |
| `dungeons` | `bool` |  |
| `treasures` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestDetailsTheme

**Versions:** Forever, Retail `[FR---]`

```lua
theme = C_QuestLog.GetQuestDetailsTheme(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `theme` | [`QuestTheme?`](#questtheme) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestDifficultyLevel

**Versions:** Forever, Retail `[FR---]`

```lua
level = C_QuestLog.GetQuestDifficultyLevel(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForLogIndex

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetQuestIDForLogIndex(questLogIndex)
```

> Only returns a questID for actual quests, not headers

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForQuestWatchIndex

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetQuestIDForQuestWatchIndex(questWatchIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questWatchIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestIDForWorldQuestWatchIndex

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetQuestIDForWorldQuestWatchIndex(questWatchIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questWatchIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
title = C_QuestLog.GetQuestInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `string` |  |

Flags: `MayReturnNothing`

### C_QuestLog.GetQuestLogMajorFactionReputationRewards

**Versions:** Forever, Retail `[FR---]`

```lua
reputationRewards = C_QuestLog.GetQuestLogMajorFactionReputationRewards(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `reputationRewards` | [`QuestRewardReputationInfo[]`](QuestRewards.md#questrewardreputationinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestLogPortraitGiver

**Versions:** Forever, Retail `[FR---]`

```lua
portraitGiver, portraitGiverText, portraitGiverName, portraitGiverMount, portraitGiverModelSceneID = C_QuestLog.GetQuestLogPortraitGiver(questLogIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex?` |  |

| Return | Type | Notes |
|---|---|---|
| `portraitGiver` | `number` |  |
| `portraitGiverText` | `cstring` |  |
| `portraitGiverName` | `cstring` |  |
| `portraitGiverMount` | `number` |  |
| `portraitGiverModelSceneID` | `number?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestObjectives

**Versions:** all flavors `[FRETM]`

```lua
objectives = C_QuestLog.GetQuestObjectives(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `objectives` | [`QuestObjectiveInfo[]`](#questobjectiveinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestRewardCurrencies

**Versions:** Forever, Retail `[FR---]`

```lua
questRewardCurrencies = C_QuestLog.GetQuestRewardCurrencies(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questRewardCurrencies` | [`QuestRewardCurrencyInfo[]`](QuestRewards.md#questrewardcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestRewardCurrencyInfo

**Versions:** Forever, Retail `[FR---]`

```lua
questRewardCurrencyInfo = C_QuestLog.GetQuestRewardCurrencyInfo(questID, currencyIndex, isChoice)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `currencyIndex` | `luaIndex` |  |
| `isChoice` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | [`QuestRewardCurrencyInfo?`](QuestRewards.md#questrewardcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestTagInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_QuestLog.GetQuestTagInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`QuestTagInfo?`](#questtaginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestTimers

**Versions:** Forever, Retail `[FR---]`

```lua
questTimers = C_QuestLog.GetQuestTimers()
```

| Return | Type | Notes |
|---|---|---|
| `questTimers` | [`QuestTimerInfo[]`](#questtimerinfo) |  |

### C_QuestLog.GetQuestType

**Versions:** Forever, Retail `[FR---]`

```lua
questType = C_QuestLog.GetQuestType(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questType` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestWatchType

**Versions:** Forever, Retail `[FR---]`

```lua
watchType = C_QuestLog.GetQuestWatchType(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `watchType` | [`QuestWatchType?`](#questwatchtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetQuestsOnMap

**Versions:** all flavors `[FRETM]`

```lua
quests = C_QuestLog.GetQuestsOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `quests` | [`QuestPOIMapInfo[]`](QuestInfoShared.md#questpoimapinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetRequiredMoney

**Versions:** Forever, Retail `[FR---]`

```lua
requiredMoney = C_QuestLog.GetRequiredMoney(questID?)
```

> Uses the selected quest if no questID is provided

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `requiredMoney` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetSelectedQuest

**Versions:** Forever, Retail `[FR---]`

```lua
questID = C_QuestLog.GetSelectedQuest()
```

| Return | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

### C_QuestLog.GetSuggestedGroupSize

**Versions:** Forever, Retail `[FR---]`

```lua
suggestedGroupSize = C_QuestLog.GetSuggestedGroupSize(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `suggestedGroupSize` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTimeAllowed

**Versions:** Forever, Retail `[FR---]`

```lua
totalTime, elapsedTime = C_QuestLog.GetTimeAllowed(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `totalTime` | `number` |  |
| `elapsedTime` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTitleForLogIndex

**Versions:** Forever, Retail `[FR---]`

```lua
title = C_QuestLog.GetTitleForLogIndex(questLogIndex)
```

> Returns a valid title for anything that is in the quest log.

| Argument | Type | Notes |
|---|---|---|
| `questLogIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTitleForQuestID

**Versions:** Forever, Retail `[FR---]`

```lua
title = C_QuestLog.GetTitleForQuestID(questID)
```

> Only returns a valid title for quests, header titles cannot be discovered using this.

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.GetTrivialRange

**Versions:** Forever, Retail `[FR---]`

```lua
range = C_QuestLog.GetTrivialRange()
```

| Return | Type | Notes |
|---|---|---|
| `range` | `number` |  |

### C_QuestLog.GetZoneStoryInfo

**Versions:** Forever, Retail `[FR---]`

```lua
achievementID, storyMapID = C_QuestLog.GetZoneStoryInfo(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `achievementID` | `number` |  |
| `storyMapID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.HasActiveThreats

**Versions:** Forever, Retail `[FR---]`

```lua
hasActiveThreats = C_QuestLog.HasActiveThreats()
```

| Return | Type | Notes |
|---|---|---|
| `hasActiveThreats` | `bool` |  |

### C_QuestLog.IsAccountQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isAccountQuest = C_QuestLog.IsAccountQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAccountQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsComplete

**Versions:** Forever, Retail `[FR---]`

```lua
isComplete = C_QuestLog.IsComplete(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsEliteQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isEliteQuest = C_QuestLog.IsEliteQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isEliteQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsFailed

**Versions:** Forever, Retail `[FR---]`

```lua
isFailed = C_QuestLog.IsFailed(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isFailed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsImportantQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isImportant = C_QuestLog.IsImportantQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isImportant` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsMetaQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isMeta = C_QuestLog.IsMetaQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isMeta` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsOnMap

**Versions:** Forever, Retail `[FR---]`

```lua
onMap, hasLocalPOI = C_QuestLog.IsOnMap(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `onMap` | `bool` |  |
| `hasLocalPOI` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsOnQuest

**Versions:** all flavors `[FRETM]`

```lua
isOnQuest = C_QuestLog.IsOnQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isOnQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsPushableQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isPushable = C_QuestLog.IsPushableQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isPushable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestBounty

**Versions:** Forever, Retail `[FR---]`

```lua
isBounty = C_QuestLog.IsQuestBounty(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isBounty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestCalling

**Versions:** Forever, Retail `[FR---]`

```lua
isCalling = C_QuestLog.IsQuestCalling(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCalling` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestCriteriaForBounty

**Versions:** Forever, Retail `[FR---]`

```lua
isCriteriaForBounty = C_QuestLog.IsQuestCriteriaForBounty(questID, bountyQuestID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `bountyQuestID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCriteriaForBounty` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestDisabledForSession

**Versions:** Forever, Retail `[FR---]`

```lua
isDisabled = C_QuestLog.IsQuestDisabledForSession(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFlaggedCompleted

**Versions:** all flavors `[FRETM]`

```lua
isCompleted = C_QuestLog.IsQuestFlaggedCompleted(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCompleted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFlaggedCompletedOnAccount

**Versions:** Forever, Retail `[FR---]`

```lua
isCompletedOnAccount = C_QuestLog.IsQuestFlaggedCompletedOnAccount(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCompletedOnAccount` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestFromContentPush

**Versions:** all flavors `[FRETM]`

```lua
isFromContentPush = C_QuestLog.IsQuestFromContentPush(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isFromContentPush` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestInvasion

**Versions:** Forever, Retail `[FR---]`

```lua
isInvasion = C_QuestLog.IsQuestInvasion(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isInvasion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestReplayable

**Versions:** Forever, Retail `[FR---]`

```lua
isReplayable = C_QuestLog.IsQuestReplayable(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isReplayable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestReplayedRecently

**Versions:** Forever, Retail `[FR---]`

```lua
recentlyReplayed = C_QuestLog.IsQuestReplayedRecently(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `recentlyReplayed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestTask

**Versions:** Forever, Retail `[FR---]`

```lua
isTask = C_QuestLog.IsQuestTask(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTask` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsQuestTrivial

**Versions:** Forever, Retail `[FR---]`

```lua
isTrivial = C_QuestLog.IsQuestTrivial(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isTrivial` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsRepeatableQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isRepeatable = C_QuestLog.IsRepeatableQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isRepeatable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsThreatQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isThreat = C_QuestLog.IsThreatQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isThreat` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsUnitOnQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isOnQuest = C_QuestLog.IsUnitOnQuest(unit, questID)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isOnQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.IsWorldQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isWorldQuest = C_QuestLog.IsWorldQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isWorldQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestCanHaveWarModeBonus

**Versions:** Forever, Retail `[FR---]`

```lua
hasBonus = C_QuestLog.QuestCanHaveWarModeBonus(questID)
```

> Tests whether a quest is eligible for warmode bonuses (e.g. most world quests, some daily quests

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer

**Versions:** Forever, Retail `[FR---]`

```lua
questContainsFirstTimeRepBonusForPlayer = C_QuestLog.QuestContainsFirstTimeRepBonusForPlayer(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questContainsFirstTimeRepBonusForPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestHasQuestSessionBonus

**Versions:** Forever, Retail `[FR---]`

```lua
hasBonus = C_QuestLog.QuestHasQuestSessionBonus(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestHasWarModeBonus

**Versions:** Forever, Retail `[FR---]`

```lua
hasBonus = C_QuestLog.QuestHasWarModeBonus(questID)
```

> Tests whether a quest in the player's quest log that is eligible for warmode bonuses (see 'QuestCanHaveWarModeBOnus') has been completed in warmode (including accepting it)

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasBonus` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.QuestIgnoresAccountCompletedFiltering

**Versions:** Forever, Retail `[FR---]`

```lua
questIgnoresAccountCompletedFiltering = C_QuestLog.QuestIgnoresAccountCompletedFiltering(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questIgnoresAccountCompletedFiltering` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ReadyForTurnIn

**Versions:** Forever, Retail `[FR---]`

```lua
readyForTurnIn = C_QuestLog.ReadyForTurnIn(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `readyForTurnIn` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RemoveQuestWatch

**Versions:** Forever, Retail `[FR---]`

```lua
wasRemoved = C_QuestLog.RemoveQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `wasRemoved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RemoveWorldQuestWatch

**Versions:** Forever, Retail `[FR---]`

```lua
wasRemoved = C_QuestLog.RemoveWorldQuestWatch(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `wasRemoved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.RequestLoadQuestByID

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.RequestLoadQuestByID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SetAbandonQuest

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.SetAbandonQuest()
```

### C_QuestLog.SetMapForQuestPOIs

**Versions:** all flavors `[FRETM]`

```lua
C_QuestLog.SetMapForQuestPOIs(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SetSelectedQuest

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.SetSelectedQuest(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ShouldDisplayTimeRemaining

**Versions:** Forever, Retail `[FR---]`

```lua
displayTimeRemaining = C_QuestLog.ShouldDisplayTimeRemaining(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `displayTimeRemaining` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.ShouldShowQuestRewards

**Versions:** all flavors `[FRETM]`

```lua
shouldShow = C_QuestLog.ShouldShowQuestRewards(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.SortQuestWatches

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.SortQuestWatches()
```

### C_QuestLog.UnitIsRelatedToActiveQuest

**Versions:** Forever, Retail `[FR---]`

```lua
isRelatedToActiveQuest = C_QuestLog.UnitIsRelatedToActiveQuest(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `isRelatedToActiveQuest` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLog.UpdateCampaignHeaders

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLog.UpdateCampaignHeaders()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [QUESTLINE_UPDATE](#questline_update) | ✓ | ✓ | · | · | · |
| [QUEST_ACCEPTED](#quest_accepted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_AUTOCOMPLETE](#quest_autocomplete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_COMPLETE](#quest_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_DATA_LOAD_RESULT](#quest_data_load_result) | ✓ | ✓ | · | · | · |
| [QUEST_DETAIL](#quest_detail) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_LOG_CRITERIA_UPDATE](#quest_log_criteria_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_LOG_UPDATE](#quest_log_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_POI_UPDATE](#quest_poi_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_REMOVED](#quest_removed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_TURNED_IN](#quest_turned_in) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_WATCH_LIST_CHANGED](#quest_watch_list_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_WATCH_UPDATE](#quest_watch_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SUPER_TRACKED_QUEST_CHANGED](#super_tracked_quest_changed) | · | · | ✓ | ✓ | ✓ |
| [TASK_PROGRESS_UPDATE](#task_progress_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TREASURE_PICKER_CACHE_FLUSH](#treasure_picker_cache_flush) | ✓ | ✓ | · | · | · |
| [WAYPOINT_UPDATE](#waypoint_update) | ✓ | ✓ | · | · | · |
| [WORLD_QUEST_COMPLETED_BY_SPELL](#world_quest_completed_by_spell) | ✓ | ✓ | · | · | · |

### QUESTLINE_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `requestRequired` | `bool` |  |

Flags: `SynchronousEvent`

### QUEST_ACCEPTED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `questIndex` | `number` |  |
| `questId` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_AUTOCOMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questId` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_COMPLETE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_DATA_LOAD_RESULT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### QUEST_DETAIL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questStartItemID` | `number?` |  |

Flags: `SynchronousEvent`

### QUEST_LOG_CRITERIA_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `specificTreeID` | `number` |  |
| `description` | `cstring` |  |
| `numFulfilled` | `number` |  |
| `numRequired` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_LOG_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_POI_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### QUEST_REMOVED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `wasReplayQuest` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_TURNED_IN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `xpReward` | `number` |  |
| `moneyReward` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_WATCH_LIST_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `added` | `bool?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### QUEST_WATCH_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent`

### SUPER_TRACKED_QUEST_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `superTrackedQuestID` | `number` |  |

Flags: `SynchronousEvent`

### TASK_PROGRESS_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TREASURE_PICKER_CACHE_FLUSH

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### WAYPOINT_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### WORLD_QUEST_COMPLETED_BY_SPELL

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MapOverlayDisplayLocation

Lua: `Enum.MapOverlayDisplayLocation`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `BottomLeft` | 1 |
| `TopLeft` | 2 |
| `BottomRight` | 3 |
| `TopRight` | 4 |
| `Hidden` | 5 |

### QuestFrequency

Lua: `Enum.QuestFrequency`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Default` | 0 |
| `Daily` | 1 |
| `Weekly` | 2 |
| `ResetByScheduler` | 3 |

### QuestInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `questLogIndex` | `luaIndex` |  |
| `questID` | `number` |  |
| `campaignID` | `number?` |  |
| `level` | `number` |  |
| `difficultyLevel` | `number` |  |
| `suggestedGroup` | `number` |  |
| `frequency` | [`QuestFrequency?`](#questfrequency) |  |
| `isHeader` | `bool` |  |
| `useMinimalHeader` | `bool` |  |
| `sortAsNormalQuest` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `startEvent` | `bool` |  |
| `isTask` | `bool` |  |
| `isBounty` | `bool` |  |
| `isStory` | `bool` |  |
| `isScaling` | `bool` |  |
| `isOnMap` | `bool` |  |
| `hasLocalPOI` | `bool` |  |
| `isHidden` | `bool` |  |
| `isAutoComplete` | `bool` |  |
| `overridesSortOrder` | `bool` |  |
| `readyForTranslation` | `bool` | default `True` |
| `isInternalOnly` | `bool` |  |
| `isAbandonOnDisable` | `bool` |  |
| `headerSortKey` | `number?` |  |
| `questClassification` | [`QuestClassification`](QuestInfoShared.md#questclassification) |  |

### QuestObjectiveInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `text` | `string` |  |
| `type` | `string` |  |
| `finished` | `bool` |  |
| `numFulfilled` | `number` |  |
| `numRequired` | `number` |  |
| `objectiveType` | `QuestObjectiveType?` |  |

### QuestTag

Lua: `Enum.QuestTag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `Group` | 1 |
| `PvP` | 41 |
| `Raid` | 62 |
| `Dungeon` | 81 |
| `Legendary` | 83 |
| `Heroic` | 85 |
| `Raid10` | 88 |
| `Raid25` | 89 |
| `Scenario` | 98 |
| `Account` | 102 |
| `CombatAlly` | 266 |
| `Delve` | 288 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `Group` | 1 |
| `PvP` | 41 |
| `Raid` | 62 |
| `Dungeon` | 81 |
| `Legendary` | 83 |
| `Heroic` | 85 |
| `Raid10` | 88 |
| `Raid25` | 89 |
| `Scenario` | 98 |
| `Account` | 102 |
| `Delve` | 288 |

### QuestTagInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `tagName` | `cstring` |  |
| `tagID` | `number` |  |
| `worldQuestType` | `number?` |  |
| `quality` | [`WorldQuestQuality?`](#worldquestquality) |  |
| `tradeskillLineID` | `number?` |  |
| `isElite` | `bool?` |  |
| `displayExpiration` | `bool?` |  |

### QuestTheme

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `background` | `textureAtlas` |  |
| `seal` | `textureAtlas` |  |
| `signature` | `cstring` |  |
| `poiIcon` | `textureAtlas` |  |
| `mapPinInfo` | [`UIMapPinInfo?`](UIMapPinShared.md#uimappininfo) |  |

### QuestTimerInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `questTimer` | `number` |  |

### QuestWatchType

Lua: `Enum.QuestWatchType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Automatic` | 0 |
| `Manual` | 1 |

### WorldQuestQuality

Lua: `Enum.WorldQuestQuality`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Common` | 0 |
| `Rare` | 1 |
| `Epic` | 2 |
