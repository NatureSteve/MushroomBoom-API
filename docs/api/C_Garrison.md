# C_Garrison

- **Present in:** Forever, Retail
- **Namespace:** `C_Garrison` (functions are called as `C_Garrison.Name(...)`)
- **Blizzard system name(s):** GarrisonInfo
- **Source file(s):** `GarrisonInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddFollowerToMission](#c_garrisonaddfollowertomission) | ✓ | ✓ | · | · | · |
| [GetAutoCombatDamageClassValues](#c_garrisongetautocombatdamageclassvalues) | ✓ | ✓ | · | · | · |
| [GetAutoMissionBoardState](#c_garrisongetautomissionboardstate) | ✓ | ✓ | · | · | · |
| [GetAutoMissionEnvironmentEffect](#c_garrisongetautomissionenvironmenteffect) | ✓ | ✓ | · | · | · |
| [GetAutoMissionTargetingInfo](#c_garrisongetautomissiontargetinginfo) | ✓ | ✓ | · | · | · |
| [GetAutoMissionTargetingInfoForSpell](#c_garrisongetautomissiontargetinginfoforspell) | ✓ | ✓ | · | · | · |
| [GetAutoTroops](#c_garrisongetautotroops) | ✓ | ✓ | · | · | · |
| [GetCombatLogSpellInfo](#c_garrisongetcombatlogspellinfo) | ✓ | ✓ | · | · | · |
| [GetCurrentCypherEquipmentLevel](#c_garrisongetcurrentcypherequipmentlevel) | ✓ | ✓ | · | · | · |
| [GetCurrentGarrTalentTreeFriendshipFactionID](#c_garrisongetcurrentgarrtalenttreefriendshipfactionid) | ✓ | ✓ | · | · | · |
| [GetCurrentGarrTalentTreeID](#c_garrisongetcurrentgarrtalenttreeid) | ✓ | ✓ | · | · | · |
| [GetCyphersToNextEquipmentLevel](#c_garrisongetcypherstonextequipmentlevel) | ✓ | ✓ | · | · | · |
| [GetFollowerAutoCombatSpells](#c_garrisongetfollowerautocombatspells) | ✓ | ✓ | · | · | · |
| [GetFollowerAutoCombatStats](#c_garrisongetfollowerautocombatstats) | ✓ | ✓ | · | · | · |
| [GetFollowerMissionCompleteInfo](#c_garrisongetfollowermissioncompleteinfo) | ✓ | ✓ | · | · | · |
| [GetGarrisonPlotsInstancesForMap](#c_garrisongetgarrisonplotsinstancesformap) | ✓ | ✓ | · | · | · |
| [GetGarrisonTalentTreeCurrencyTypes](#c_garrisongetgarrisontalenttreecurrencytypes) | ✓ | ✓ | · | · | · |
| [GetGarrisonTalentTreeType](#c_garrisongetgarrisontalenttreetype) | ✓ | ✓ | · | · | · |
| [GetMaxCypherEquipmentLevel](#c_garrisongetmaxcypherequipmentlevel) | ✓ | ✓ | · | · | · |
| [GetMissionCompleteEncounters](#c_garrisongetmissioncompleteencounters) | ✓ | ✓ | · | · | · |
| [GetMissionDeploymentInfo](#c_garrisongetmissiondeploymentinfo) | ✓ | ✓ | · | · | · |
| [GetMissionEncounterIconInfo](#c_garrisongetmissionencountericoninfo) | ✓ | ✓ | · | · | · |
| [GetTalentInfo](#c_garrisongettalentinfo) | ✓ | ✓ | · | · | · |
| [GetTalentPointsSpentInTalentTree](#c_garrisongettalentpointsspentintalenttree) | ✓ | ✓ | · | · | · |
| [GetTalentTreeIDsByClassID](#c_garrisongettalenttreeidsbyclassid) | ✓ | ✓ | · | · | · |
| [GetTalentTreeInfo](#c_garrisongettalenttreeinfo) | ✓ | ✓ | · | · | · |
| [GetTalentTreeResetInfo](#c_garrisongettalenttreeresetinfo) | ✓ | ✓ | · | · | · |
| [GetTalentTreeTalentPointResearchInfo](#c_garrisongettalenttreetalentpointresearchinfo) | ✓ | ✓ | · | · | · |
| [GetTalentUnlockWorldQuest](#c_garrisongettalentunlockworldquest) | ✓ | ✓ | · | · | · |
| [HasAdventures](#c_garrisonhasadventures) | ✓ | ✓ | · | · | · |
| [IsAtGarrisonMissionNPC](#c_garrisonisatgarrisonmissionnpc) | ✓ | ✓ | · | · | · |
| [IsEnvironmentCountered](#c_garrisonisenvironmentcountered) | ✓ | ✓ | · | · | · |
| [IsFollowerOnCompletedMission](#c_garrisonisfolloweroncompletedmission) | ✓ | ✓ | · | · | · |
| [IsLandingPageMinimapButtonVisible](#c_garrisonislandingpageminimapbuttonvisible) | ✓ | ✓ | · | · | · |
| [IsTalentConditionMet](#c_garrisonistalentconditionmet) | ✓ | ✓ | · | · | · |
| [RegenerateCombatLog](#c_garrisonregeneratecombatlog) | ✓ | ✓ | · | · | · |
| [RemoveFollowerFromMission](#c_garrisonremovefollowerfrommission) | ✓ | ✓ | · | · | · |
| [RushHealAllFollowers](#c_garrisonrushhealallfollowers) | ✓ | ✓ | · | · | · |
| [RushHealFollower](#c_garrisonrushhealfollower) | ✓ | ✓ | · | · | · |
| [SetAutoCombatSpellFastForward](#c_garrisonsetautocombatspellfastforward) | ✓ | ✓ | · | · | · |

### C_Garrison.AddFollowerToMission

**Versions:** Forever, Retail `[FR---]`

```lua
followerAdded = C_Garrison.AddFollowerToMission(missionID, followerID, boardIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `boardIndex` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `followerAdded` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoCombatDamageClassValues

**Versions:** Forever, Retail `[FR---]`

```lua
damageClassStrings = C_Garrison.GetAutoCombatDamageClassValues()
```

| Return | Type | Notes |
|---|---|---|
| `damageClassStrings` | [`AutoCombatDamageClassString[]`](#autocombatdamageclassstring) |  |

### C_Garrison.GetAutoMissionBoardState

**Versions:** Forever, Retail `[FR---]`

```lua
targetInfo = C_Garrison.GetAutoMissionBoardState(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `targetInfo` | [`AutoMissionTargetingInfo[]`](#automissiontargetinginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionEnvironmentEffect

**Versions:** Forever, Retail `[FR---]`

```lua
autoMissionEnvEffect = C_Garrison.GetAutoMissionEnvironmentEffect(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `autoMissionEnvEffect` | [`AutoMissionEnvironmentEffect?`](#automissionenvironmenteffect) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionTargetingInfo

**Versions:** Forever, Retail `[FR---]`

```lua
targetInfo = C_Garrison.GetAutoMissionTargetingInfo(missionID, followerID, casterBoardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `casterBoardIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `targetInfo` | [`AutoMissionTargetingInfo[]`](#automissiontargetinginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoMissionTargetingInfoForSpell

**Versions:** Forever, Retail `[FR---]`

```lua
targetInfo = C_Garrison.GetAutoMissionTargetingInfoForSpell(missionID, autoCombatSpellID, casterBoardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `autoCombatSpellID` | `number` |  |
| `casterBoardIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `targetInfo` | [`AutoMissionTargetingInfo[]`](#automissiontargetinginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetAutoTroops

**Versions:** Forever, Retail `[FR---]`

```lua
autoTroopInfo = C_Garrison.GetAutoTroops(followerType)
```

| Argument | Type | Notes |
|---|---|---|
| `followerType` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `autoTroopInfo` | [`AutoCombatTroopInfo[]`](#autocombattroopinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetCombatLogSpellInfo

**Versions:** Forever, Retail `[FR---]`

```lua
spellInfo = C_Garrison.GetCombatLogSpellInfo(autoCombatSpellID)
```

| Argument | Type | Notes |
|---|---|---|
| `autoCombatSpellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellInfo` | [`AutoCombatSpellInfo?`](#autocombatspellinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetCurrentCypherEquipmentLevel

**Versions:** Forever, Retail `[FR---]`

```lua
equipmentLevel = C_Garrison.GetCurrentCypherEquipmentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `equipmentLevel` | `number` |  |

### C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID

**Versions:** Forever, Retail `[FR---]`

```lua
currentGarrTalentTreeFriendshipFactionID = C_Garrison.GetCurrentGarrTalentTreeFriendshipFactionID()
```

| Return | Type | Notes |
|---|---|---|
| `currentGarrTalentTreeFriendshipFactionID` | `number?` |  |

### C_Garrison.GetCurrentGarrTalentTreeID

**Versions:** Forever, Retail `[FR---]`

```lua
currentGarrTalentTreeID = C_Garrison.GetCurrentGarrTalentTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `currentGarrTalentTreeID` | `number?` |  |

### C_Garrison.GetCyphersToNextEquipmentLevel

**Versions:** Forever, Retail `[FR---]`

```lua
cyphersToNext = C_Garrison.GetCyphersToNextEquipmentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `cyphersToNext` | `number?` |  |

### C_Garrison.GetFollowerAutoCombatSpells

**Versions:** Forever, Retail `[FR---]`

```lua
autoCombatSpells, autoCombatAutoAttack = C_Garrison.GetFollowerAutoCombatSpells(garrFollowerID, followerLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |
| `followerLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `autoCombatSpells` | [`AutoCombatSpellInfo[]`](#autocombatspellinfo) |  |
| `autoCombatAutoAttack` | [`AutoCombatSpellInfo?`](#autocombatspellinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetFollowerAutoCombatStats

**Versions:** Forever, Retail `[FR---]`

```lua
autoCombatInfo = C_Garrison.GetFollowerAutoCombatStats(garrFollowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |

| Return | Type | Notes |
|---|---|---|
| `autoCombatInfo` | [`FollowerAutoCombatStatsInfo?`](#followerautocombatstatsinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetFollowerMissionCompleteInfo

**Versions:** Forever, Retail `[FR---]`

```lua
followerMissionCompleteInfo = C_Garrison.GetFollowerMissionCompleteInfo(followerID)
```

| Argument | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

| Return | Type | Notes |
|---|---|---|
| `followerMissionCompleteInfo` | [`FollowerMissionCompleteInfo`](#followermissioncompleteinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonPlotsInstancesForMap

**Versions:** Forever, Retail `[FR---]`

```lua
garrisonPlotInstances = C_Garrison.GetGarrisonPlotsInstancesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `garrisonPlotInstances` | [`GarrisonPlotInstanceMapInfo[]`](#garrisonplotinstancemapinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonTalentTreeCurrencyTypes

**Versions:** Forever, Retail `[FR---]`

```lua
garrTalentTreeCurrencyType = C_Garrison.GetGarrisonTalentTreeCurrencyTypes(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `garrTalentTreeCurrencyType` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetGarrisonTalentTreeType

**Versions:** Forever, Retail `[FR---]`

```lua
garrTalentTreeType = C_Garrison.GetGarrisonTalentTreeType(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `garrTalentTreeType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMaxCypherEquipmentLevel

**Versions:** Forever, Retail `[FR---]`

```lua
maxEquipmentLevel = C_Garrison.GetMaxCypherEquipmentLevel()
```

| Return | Type | Notes |
|---|---|---|
| `maxEquipmentLevel` | `number` |  |

### C_Garrison.GetMissionCompleteEncounters

**Versions:** Forever, Retail `[FR---]`

```lua
encounters = C_Garrison.GetMissionCompleteEncounters(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `encounters` | [`GarrisonEnemyEncounterInfo[]`](#garrisonenemyencounterinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMissionDeploymentInfo

**Versions:** Forever, Retail `[FR---]`

```lua
missionDeploymentInfo = C_Garrison.GetMissionDeploymentInfo(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `missionDeploymentInfo` | [`MissionDeploymentInfo`](#missiondeploymentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetMissionEncounterIconInfo

**Versions:** Forever, Retail `[FR---]`

```lua
missionEncounterIconInfo = C_Garrison.GetMissionEncounterIconInfo(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `missionEncounterIconInfo` | [`MissionEncounterIconInfo`](#missionencountericoninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_Garrison.GetTalentInfo(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`GarrisonTalentInfo`](GarrisonShared.md#garrisontalentinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentPointsSpentInTalentTree

**Versions:** Forever, Retail `[FR---]`

```lua
talentPoints = C_Garrison.GetTalentPointsSpentInTalentTree(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `talentPoints` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeIDsByClassID

**Versions:** Forever, Retail `[FR---]`

```lua
treeIDs = C_Garrison.GetTalentTreeIDsByClassID(garrType, classID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrType` | `number` |  |
| `classID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `treeIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_Garrison.GetTalentTreeInfo(treeID)
```

| Argument | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`GarrisonTalentTreeInfo`](GarrisonShared.md#garrisontalenttreeinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeResetInfo

**Versions:** Forever, Retail `[FR---]`

```lua
goldCost, currencyCosts = C_Garrison.GetTalentTreeResetInfo(garrTalentTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `goldCost` | `number` |  |
| `currencyCosts` | [`GarrisonTalentCurrencyCostInfo[]`](GarrisonShared.md#garrisontalentcurrencycostinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentTreeTalentPointResearchInfo

**Versions:** Forever, Retail `[FR---]`

```lua
goldCost, currencyCosts, durationSecs = C_Garrison.GetTalentTreeTalentPointResearchInfo(garrTalentID, researchRank, garrTalentTreeID, talentPointIndex, isRespec)
```

| Argument | Type | Notes |
|---|---|---|
| `garrTalentID` | `number` |  |
| `researchRank` | `number` |  |
| `garrTalentTreeID` | `number` |  |
| `talentPointIndex` | `number` |  |
| `isRespec` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `goldCost` | `number` |  |
| `currencyCosts` | [`GarrisonTalentCurrencyCostInfo[]`](GarrisonShared.md#garrisontalentcurrencycostinfo) |  |
| `durationSecs` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.GetTalentUnlockWorldQuest

**Versions:** Forever, Retail `[FR---]`

```lua
worldQuestID = C_Garrison.GetTalentUnlockWorldQuest(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `worldQuestID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Garrison.HasAdventures

**Versions:** Forever, Retail `[FR---]`

```lua
hasAdventures = C_Garrison.HasAdventures()
```

| Return | Type | Notes |
|---|---|---|
| `hasAdventures` | `bool` |  |

### C_Garrison.IsAtGarrisonMissionNPC

**Versions:** Forever, Retail `[FR---]`

```lua
atGarrisonMissionNPC = C_Garrison.IsAtGarrisonMissionNPC()
```

| Return | Type | Notes |
|---|---|---|
| `atGarrisonMissionNPC` | `bool` |  |

### C_Garrison.IsEnvironmentCountered

**Versions:** Forever, Retail `[FR---]`

```lua
environmentCountered = C_Garrison.IsEnvironmentCountered(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `environmentCountered` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsFollowerOnCompletedMission

**Versions:** Forever, Retail `[FR---]`

```lua
followerOnCompletedMission = C_Garrison.IsFollowerOnCompletedMission(followerID)
```

| Argument | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

| Return | Type | Notes |
|---|---|---|
| `followerOnCompletedMission` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsLandingPageMinimapButtonVisible

**Versions:** Forever, Retail `[FR---]`

```lua
isLandingPageMinimapButtonVisible = C_Garrison.IsLandingPageMinimapButtonVisible(garrType)
```

| Argument | Type | Notes |
|---|---|---|
| `garrType` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isLandingPageMinimapButtonVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.IsTalentConditionMet

**Versions:** Forever, Retail `[FR---]`

```lua
isMet, failureString = C_Garrison.IsTalentConditionMet(talentID)
```

| Argument | Type | Notes |
|---|---|---|
| `talentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isMet` | `bool` |  |
| `failureString` | `cstring?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RegenerateCombatLog

**Versions:** Forever, Retail `[FR---]`

```lua
success = C_Garrison.RegenerateCombatLog(missionID)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RemoveFollowerFromMission

**Versions:** Forever, Retail `[FR---]`

```lua
C_Garrison.RemoveFollowerFromMission(missionID, followerID, boardIndex?)
```

| Argument | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerID` | `GarrisonFollower` |  |
| `boardIndex` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RushHealAllFollowers

**Versions:** Forever, Retail `[FR---]`

```lua
C_Garrison.RushHealAllFollowers(followerType)
```

| Argument | Type | Notes |
|---|---|---|
| `followerType` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.RushHealFollower

**Versions:** Forever, Retail `[FR---]`

```lua
C_Garrison.RushHealFollower(garrFollowerID)
```

| Argument | Type | Notes |
|---|---|---|
| `garrFollowerID` | `GarrisonFollower` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Garrison.SetAutoCombatSpellFastForward

**Versions:** Forever, Retail `[FR---]`

```lua
C_Garrison.SetAutoCombatSpellFastForward(state)
```

| Argument | Type | Notes |
|---|---|---|
| `state` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GARRISON_ARCHITECT_CLOSED](#garrison_architect_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_ARCHITECT_OPENED](#garrison_architect_opened) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_ACTIVATABLE](#garrison_building_activatable) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_ACTIVATED](#garrison_building_activated) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_ERROR](#garrison_building_error) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_LIST_UPDATE](#garrison_building_list_update) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_PLACED](#garrison_building_placed) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_REMOVED](#garrison_building_removed) | ✓ | ✓ | · | · | · |
| [GARRISON_BUILDING_UPDATE](#garrison_building_update) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_ADDED](#garrison_follower_added) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_CATEGORIES_UPDATED](#garrison_follower_categories_updated) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_DURABILITY_CHANGED](#garrison_follower_durability_changed) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_HEALED](#garrison_follower_healed) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_LIST_UPDATE](#garrison_follower_list_update) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_REMOVED](#garrison_follower_removed) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_UPGRADED](#garrison_follower_upgraded) | ✓ | ✓ | · | · | · |
| [GARRISON_FOLLOWER_XP_CHANGED](#garrison_follower_xp_changed) | ✓ | ✓ | · | · | · |
| [GARRISON_HIDE_LANDING_PAGE](#garrison_hide_landing_page) | ✓ | ✓ | · | · | · |
| [GARRISON_INVASION_AVAILABLE](#garrison_invasion_available) | ✓ | ✓ | · | · | · |
| [GARRISON_INVASION_UNAVAILABLE](#garrison_invasion_unavailable) | ✓ | ✓ | · | · | · |
| [GARRISON_LANDINGPAGE_SHIPMENTS](#garrison_landingpage_shipments) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_AREA_BONUS_ADDED](#garrison_mission_area_bonus_added) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_BONUS_ROLL_COMPLETE](#garrison_mission_bonus_roll_complete) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_COMPLETE_RESPONSE](#garrison_mission_complete_response) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_FINISHED](#garrison_mission_finished) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_LIST_UPDATE](#garrison_mission_list_update) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_NPC_CLOSED](#garrison_mission_npc_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_NPC_OPENED](#garrison_mission_npc_opened) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_REWARD_INFO](#garrison_mission_reward_info) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_STARTED](#garrison_mission_started) | ✓ | ✓ | · | · | · |
| [GARRISON_MONUMENT_CLOSE_UI](#garrison_monument_close_ui) | ✓ | ✓ | · | · | · |
| [GARRISON_MONUMENT_LIST_LOADED](#garrison_monument_list_loaded) | ✓ | ✓ | · | · | · |
| [GARRISON_MONUMENT_REPLACED](#garrison_monument_replaced) | ✓ | ✓ | · | · | · |
| [GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED](#garrison_monument_selected_trophy_id_loaded) | ✓ | ✓ | · | · | · |
| [GARRISON_MONUMENT_SHOW_UI](#garrison_monument_show_ui) | ✓ | ✓ | · | · | · |
| [GARRISON_RANDOM_MISSION_ADDED](#garrison_random_mission_added) | ✓ | ✓ | · | · | · |
| [GARRISON_RECALL_PORTAL_LAST_USED_TIME](#garrison_recall_portal_last_used_time) | ✓ | ✓ | · | · | · |
| [GARRISON_RECALL_PORTAL_USED](#garrison_recall_portal_used) | ✓ | ✓ | · | · | · |
| [GARRISON_RECRUITMENT_FOLLOWERS_GENERATED](#garrison_recruitment_followers_generated) | ✓ | ✓ | · | · | · |
| [GARRISON_RECRUITMENT_NPC_CLOSED](#garrison_recruitment_npc_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_RECRUITMENT_NPC_OPENED](#garrison_recruitment_npc_opened) | ✓ | ✓ | · | · | · |
| [GARRISON_RECRUITMENT_READY](#garrison_recruitment_ready) | ✓ | ✓ | · | · | · |
| [GARRISON_RECRUIT_FOLLOWER_RESULT](#garrison_recruit_follower_result) | ✓ | ✓ | · | · | · |
| [GARRISON_SHIPMENT_RECEIVED](#garrison_shipment_received) | ✓ | ✓ | · | · | · |
| [GARRISON_SHIPYARD_NPC_CLOSED](#garrison_shipyard_npc_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_SHIPYARD_NPC_OPENED](#garrison_shipyard_npc_opened) | ✓ | ✓ | · | · | · |
| [GARRISON_SHOW_LANDING_PAGE](#garrison_show_landing_page) | ✓ | ✓ | · | · | · |
| [GARRISON_SPEC_GROUPS_CLEARED](#garrison_spec_groups_cleared) | ✓ | ✓ | · | · | · |
| [GARRISON_SPEC_GROUP_UPDATED](#garrison_spec_group_updated) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_COMPLETE](#garrison_talent_complete) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_EVENT_UPDATE](#garrison_talent_event_update) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_NPC_CLOSED](#garrison_talent_npc_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_NPC_OPENED](#garrison_talent_npc_opened) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_RESEARCH_STARTED](#garrison_talent_research_started) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_UNLOCKS_RESULT](#garrison_talent_unlocks_result) | ✓ | ✓ | · | · | · |
| [GARRISON_TALENT_UPDATE](#garrison_talent_update) | ✓ | ✓ | · | · | · |
| [GARRISON_TRADESKILL_NPC_CLOSED](#garrison_tradeskill_npc_closed) | ✓ | ✓ | · | · | · |
| [GARRISON_UPDATE](#garrison_update) | ✓ | ✓ | · | · | · |
| [GARRISON_UPGRADEABLE_RESULT](#garrison_upgradeable_result) | ✓ | ✓ | · | · | · |
| [GARRISON_USE_PARTY_GARRISON_CHANGED](#garrison_use_party_garrison_changed) | ✓ | ✓ | · | · | · |
| [SHIPMENT_CRAFTER_CLOSED](#shipment_crafter_closed) | ✓ | ✓ | · | · | · |
| [SHIPMENT_CRAFTER_INFO](#shipment_crafter_info) | ✓ | ✓ | · | · | · |
| [SHIPMENT_CRAFTER_OPENED](#shipment_crafter_opened) | ✓ | ✓ | · | · | · |
| [SHIPMENT_CRAFTER_REAGENT_UPDATE](#shipment_crafter_reagent_update) | ✓ | ✓ | · | · | · |
| [SHIPMENT_UPDATE](#shipment_update) | ✓ | ✓ | · | · | · |

### GARRISON_ARCHITECT_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_ARCHITECT_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_ACTIVATABLE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `buildingName` | `cstring` |  |
| `garrisonType` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_ACTIVATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonPlotInstanceID` | `number` |  |
| `garrisonBuildingID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_ERROR

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_BUILDING_LIST_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_PLACED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonPlotInstanceID` | `number` |  |
| `newPlacement` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_REMOVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrPlotInstanceID` | `number` |  |
| `garrBuildingID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_BUILDING_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonBuildingID` | `number` |  |
| `garrPlotInstanceID` | `number?` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_ADDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerDbID` | `GarrisonFollower` |  |
| `followerName` | `cstring` |  |
| `followerClassName` | `cstring` |  |
| `followerLevel` | `number` |  |
| `followerQuality` | `number` |  |
| `isUpgraded` | `bool` |  |
| `textureKit` | `textureKit` |  |
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_CATEGORIES_UPDATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_DURABILITY_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |
| `followerDurability` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_HEALED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_LIST_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_REMOVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_UPGRADED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerDbID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent`

### GARRISON_FOLLOWER_XP_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |
| `xpChange` | `number` |  |
| `oldFollowerXp` | `number` |  |
| `oldFollowerLevel` | `number` |  |
| `oldFollowerQuality` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_HIDE_LANDING_PAGE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_INVASION_AVAILABLE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_INVASION_UNAVAILABLE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_LANDINGPAGE_SHIPMENTS

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### GARRISON_MISSION_AREA_BONUS_ADDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonMissonBonusAbilityID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_BONUS_ROLL_COMPLETE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_COMPLETE_RESPONSE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `canComplete` | `bool` |  |
| `success` | `bool` |  |
| `bonusRollSuccess` | `bool` |  |
| `followerDeaths` | [`GarrisonFollowerDeathInfo[]`](#garrisonfollowerdeathinfo) |  |
| `autoCombatResult` | [`AutoCombatResult?`](#autocombatresult) |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_FINISHED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_LIST_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_NPC_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_MISSION_NPC_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_REWARD_INFO

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `missionID` | `number` |  |
| `followerDbID` | `GarrisonFollower` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_STARTED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrFollowerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_MONUMENT_CLOSE_UI

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_MONUMENT_LIST_LOADED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_MONUMENT_REPLACED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_MONUMENT_SELECTED_TROPHY_ID_LOADED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_MONUMENT_SHOW_UI

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_RANDOM_MISSION_ADDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |
| `missionID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_RECALL_PORTAL_LAST_USED_TIME

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |
| `recallPortalLastUsedTime` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_RECALL_PORTAL_USED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_RECRUITMENT_FOLLOWERS_GENERATED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_RECRUITMENT_NPC_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_RECRUITMENT_NPC_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_RECRUITMENT_READY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_RECRUIT_FOLLOWER_RESULT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_SHIPMENT_RECEIVED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

### GARRISON_SHIPYARD_NPC_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_SHIPYARD_NPC_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `followerTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_SHOW_LANDING_PAGE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_SPEC_GROUPS_CLEARED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_SPEC_GROUP_UPDATED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `specID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_TALENT_COMPLETE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `doAlert` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_TALENT_EVENT_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `eventType` | `number` |  |
| `eventID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_TALENT_NPC_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_TALENT_NPC_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonTypeID` | `number` |  |
| `garrisonTalentTreeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_TALENT_RESEARCH_STARTED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |
| `garrisonTalentTreeID` | `number` |  |
| `garrTalentID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_TALENT_UNLOCKS_RESULT

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_TALENT_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrTypeID` | `number` |  |

Flags: `SynchronousEvent`

### GARRISON_TRADESKILL_NPC_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GARRISON_UPGRADEABLE_RESULT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `garrisonUpgradeable` | `bool` |  |

Flags: `SynchronousEvent`

### GARRISON_USE_PARTY_GARRISON_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SHIPMENT_CRAFTER_CLOSED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SHIPMENT_CRAFTER_INFO

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `number` |  |
| `shipmentCount` | `number` |  |
| `maxShipments` | `number` |  |
| `ownedShipments` | `number` |  |
| `plotInstanceID` | `number` |  |

Flags: `SynchronousEvent`

### SHIPMENT_CRAFTER_OPENED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `charShipmentContainerID` | `number` |  |

Flags: `SynchronousEvent`

### SHIPMENT_CRAFTER_REAGENT_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SHIPMENT_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `shipmentStarted` | `bool?` |  |
| `hasAttachedFollower` | `bool?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AutoCombatDamageClassString

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `damageClassValue` | `number` |  |
| `locString` | `cstring` |  |

### AutoCombatResult

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `winner` | `bool` |  |
| `combatLog` | [`AutoMissionRound[]`](#automissionround) |  |

### AutoCombatSpellInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `autoCombatSpellID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `cooldown` | `number` |  |
| `duration` | `number` |  |
| `schoolMask` | `number` |  |
| `previewMask` | `number` |  |
| `icon` | `fileID` |  |
| `spellTutorialFlag` | `number` |  |
| `hasThornsEffect` | `bool` |  |

### AutoCombatTroopInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `followerID` | `GarrisonFollower` |  |
| `garrFollowerID` | `GarrisonFollower` |  |
| `followerTypeID` | `number` |  |
| `displayIDs` | [`FollowerDisplayID[]`](#followerdisplayid) |  |
| `level` | `number` |  |
| `quality` | `number` |  |
| `levelXP` | `number` |  |
| `maxXP` | `number` |  |
| `height` | `number` |  |
| `scale` | `number` |  |
| `displayScale` | `number?` |  |
| `displayHeight` | `number?` |  |
| `classSpec` | `number?` |  |
| `className` | `string?` |  |
| `flavorText` | `string?` |  |
| `classAtlas` | `textureAtlas` |  |
| `portraitIconID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `isTroop` | `bool` |  |
| `raceID` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `role` | `number` |  |
| `isAutoTroop` | `bool` |  |
| `isSoulbind` | `bool` |  |
| `isCollected` | `bool` |  |
| `autoCombatStats` | [`FollowerAutoCombatStatsInfo`](#followerautocombatstatsinfo) |  |

### AutoMissionCombatEventInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `boardIndex` | `number` |  |
| `oldHealth` | `number` |  |
| `newHealth` | `number` |  |
| `maxHealth` | `number` |  |
| `points` | `number?` |  |

### AutoMissionEnvironmentEffect

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `autoCombatSpellInfo` | [`AutoCombatSpellInfo`](#autocombatspellinfo) |  |

### AutoMissionEvent

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `type` | `number` |  |
| `spellID` | `number` |  |
| `schoolMask` | `number` |  |
| `effectIndex` | `number` |  |
| `casterBoardIndex` | `number` |  |
| `auraType` | `number` |  |
| `targetInfo` | [`AutoMissionCombatEventInfo[]`](#automissioncombateventinfo) |  |

### AutoMissionRound

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `events` | [`AutoMissionEvent[]`](#automissionevent) |  |

### AutoMissionTargetingInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `targetIndex` | `number` |  |
| `previewType` | `number` |  |
| `spellID` | `number` |  |
| `effectIndex` | `number` |  |

### FollowerAutoCombatStatsInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currentHealth` | `number` |  |
| `maxHealth` | `number` |  |
| `attack` | `number` |  |
| `healingTimestamp` | `time_t` |  |
| `healCost` | `number` |  |
| `minutesHealingRemaining` | `number` |  |

### FollowerDisplayID

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `followerPageScale` | `number` |  |
| `showWeapon` | `bool` |  |

### FollowerMissionCompleteInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayIDs` | [`FollowerDisplayID[]`](#followerdisplayid) |  |
| `level` | `number` |  |
| `quality` | `number` |  |
| `currentXP` | `number` |  |
| `maxXP` | `number` |  |
| `height` | `number` |  |
| `scale` | `number` |  |
| `movementType` | `number?` |  |
| `impactDelay` | `number?` |  |
| `castID` | `number?` |  |
| `castSoundID` | `number?` |  |
| `impactID` | `number?` |  |
| `impactSoundID` | `number?` |  |
| `targetImpactID` | `number?` |  |
| `targetImpactSoundID` | `number?` |  |
| `className` | `string?` |  |
| `classAtlas` | `textureAtlas` |  |
| `portraitIconID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `isTroop` | `bool` |  |
| `boardIndex` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `role` | `number` |  |

### GarrisonAbilityCounterInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |
| `description` | `cstring` |  |

### GarrisonAbilityInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `description` | `string` |  |
| `icon` | `fileID` |  |
| `isTrait` | `bool` |  |
| `isSpecialization` | `bool` |  |
| `temporary` | `bool` |  |
| `category` | `string?` |  |
| `counters` | [`GarrisonAbilityCounterInfo[]`](#garrisonabilitycounterinfo) |  |
| `isEmptySlot` | `bool` |  |

### GarrisonEnemyEncounterInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `displayID` | `fileID` |  |
| `portraitFileDataID` | `fileID` |  |
| `textureKit` | `textureKit` |  |
| `scale` | `number` |  |
| `height` | `number` |  |
| `mechanics` | [`GarrisonMechanicInfo[]`](#garrisonmechanicinfo) |  |
| `autoCombatSpells` | [`AutoCombatSpellInfo[]`](#autocombatspellinfo) |  |
| `autoCombatAutoAttack` | [`AutoCombatSpellInfo?`](#autocombatspellinfo) |  |
| `role` | `number` |  |
| `health` | `number` |  |
| `maxHealth` | `number` |  |
| `attack` | `number` |  |
| `boardIndex` | `number` |  |
| `isElite` | `bool` |  |

### GarrisonFollowerDeathInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `followerID` | `GarrisonFollower` |  |
| `state` | `luaIndex` |  |

### GarrisonMechanicInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `mechanicTypeID` | `number` |  |
| `icon` | `fileID` |  |
| `name` | `cstring` |  |
| `factor` | `number` |  |
| `description` | `cstring` |  |
| `ability` | [`GarrisonAbilityInfo?`](#garrisonabilityinfo) |  |

### GarrisonPlotInstanceMapInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `buildingPlotInstanceID` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `name` | `cstring` |  |
| `atlasName` | `textureAtlas` |  |

### MissionDeploymentInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `location` | `cstring` |  |
| `xp` | `number` |  |
| `environment` | `string?` |  |
| `environmentDesc` | `string?` |  |
| `environmentTexture` | `fileID` |  |
| `locTextureKit` | `textureKit` |  |
| `isExhausting` | `bool` |  |
| `enemies` | [`GarrisonEnemyEncounterInfo[]`](#garrisonenemyencounterinfo) |  |

### MissionEncounterIconInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `portraitFileDataID` | `fileID` |  |
| `missionScalar` | `number` |  |
| `isElite` | `bool` |  |
| `isRare` | `bool` |  |
