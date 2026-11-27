# C_TaskQuest

- **Present in:** all flavors
- **Namespace:** `C_TaskQuest` (functions are called as `C_TaskQuest.Name(...)`)
- **Blizzard system name(s):** QuestTaskInfo
- **Source file(s):** `QuestTaskInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DoesMapShowTaskQuestObjectives](#c_taskquestdoesmapshowtaskquestobjectives) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestInfoByQuestID](#c_taskquestgetquestinfobyquestid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestLocation](#c_taskquestgetquestlocation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestProgressBarInfo](#c_taskquestgetquestprogressbarinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestTimeLeftMinutes](#c_taskquestgetquesttimeleftminutes) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestTimeLeftSeconds](#c_taskquestgetquesttimeleftseconds) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestUIWidgetSetByType](#c_taskquestgetquestuiwidgetsetbytype) | ✓ | ✓ | · | · | · |
| [GetQuestZoneID](#c_taskquestgetquestzoneid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestsOnMap](#c_taskquestgetquestsonmap) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetThreatQuests](#c_taskquestgetthreatquests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsActive](#c_taskquestisactive) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestPreloadRewardData](#c_taskquestrequestpreloadrewarddata) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TaskQuest.DoesMapShowTaskQuestObjectives

**Versions:** all flavors `[FRETM]`

```lua
showsTaskQuestObjectives = C_TaskQuest.DoesMapShowTaskQuestObjectives(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `showsTaskQuestObjectives` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestInfoByQuestID

**Versions:** all flavors `[FRETM]`

```lua
questTitle, factionID, capped, displayAsObjective = C_TaskQuest.GetQuestInfoByQuestID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questTitle` | `cstring` |  |
| `factionID` | `number?` |  |
| `capped` | `bool?` |  |
| `displayAsObjective` | `bool?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestLocation

**Versions:** all flavors `[FRETM]`

```lua
locationX, locationY = C_TaskQuest.GetQuestLocation(questID, uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `locationX` | `number` |  |
| `locationY` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestProgressBarInfo

**Versions:** all flavors `[FRETM]`

```lua
progress = C_TaskQuest.GetQuestProgressBarInfo(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestTimeLeftMinutes

**Versions:** all flavors `[FRETM]`

```lua
minutesLeft = C_TaskQuest.GetQuestTimeLeftMinutes(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `minutesLeft` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestTimeLeftSeconds

**Versions:** all flavors `[FRETM]`

```lua
secondsLeft = C_TaskQuest.GetQuestTimeLeftSeconds(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `secondsLeft` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestUIWidgetSetByType

**Versions:** Forever, Retail `[FR---]`

```lua
widgetSet = C_TaskQuest.GetQuestUIWidgetSetByType(questID, type)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `type` | [`MapIconUIWidgetSetType`](UIWidgetManagerShared.md#mapiconuiwidgetsettype) |  |

| Return | Type | Notes |
|---|---|---|
| `widgetSet` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestZoneID

**Versions:** all flavors `[FRETM]`

```lua
uiMapID = C_TaskQuest.GetQuestZoneID(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetQuestsOnMap

**Versions:** all flavors `[FRETM]`

```lua
taskPOIs = C_TaskQuest.GetQuestsOnMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `taskPOIs` | [`QuestPOIMapInfo[]`](QuestInfoShared.md#questpoimapinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.GetThreatQuests

**Versions:** all flavors `[FRETM]`

```lua
quests = C_TaskQuest.GetThreatQuests()
```

| Return | Type | Notes |
|---|---|---|
| `quests` | `number[]` |  |

### C_TaskQuest.IsActive

**Versions:** all flavors `[FRETM]`

```lua
active = C_TaskQuest.IsActive(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TaskQuest.RequestPreloadRewardData

**Versions:** all flavors `[FRETM]`

```lua
C_TaskQuest.RequestPreloadRewardData(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
