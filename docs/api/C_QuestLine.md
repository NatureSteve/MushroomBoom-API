# C_QuestLine

- **Present in:** all flavors
- **Namespace:** `C_QuestLine` (functions are called as `C_QuestLine.Name(...)`)
- **Blizzard system name(s):** QuestLineUI
- **Source file(s):** `QuestLineInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAvailableQuestLines](#c_questlinegetavailablequestlines) | ✓ | ✓ | · | · | · |
| [GetForceVisibleQuests](#c_questlinegetforcevisiblequests) | ✓ | ✓ | · | · | · |
| [GetQuestLineInfo](#c_questlinegetquestlineinfo) | ✓ | ✓ | · | · | · |
| [GetQuestLineQuests](#c_questlinegetquestlinequests) | ✓ | ✓ | · | · | · |
| [IsComplete](#c_questlineiscomplete) | ✓ | ✓ | · | · | · |
| [QuestLineIgnoresAccountCompletedFiltering](#c_questlinequestlineignoresaccountcompletedfiltering) | ✓ | ✓ | · | · | · |
| [RequestQuestLinesForMap](#c_questlinerequestquestlinesformap) | ✓ | ✓ | · | · | · |

### C_QuestLine.GetAvailableQuestLines

**Versions:** Forever, Retail `[FR---]`

```lua
questLines = C_QuestLine.GetAvailableQuestLines(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questLines` | [`QuestLineInfo[]`](#questlineinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetForceVisibleQuests

**Versions:** Forever, Retail `[FR---]`

```lua
questIDs = C_QuestLine.GetForceVisibleQuests(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetQuestLineInfo

**Versions:** Forever, Retail `[FR---]`

```lua
questLineInfo = C_QuestLine.GetQuestLineInfo(questID, uiMapID?, displayableOnly)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number?` |  |
| `displayableOnly` | `bool` | default `False` |

| Return | Type | Notes |
|---|---|---|
| `questLineInfo` | [`QuestLineInfo?`](#questlineinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.GetQuestLineQuests

**Versions:** Forever, Retail `[FR---]`

```lua
questIDs = C_QuestLine.GetQuestLineQuests(questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `questLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.IsComplete

**Versions:** Forever, Retail `[FR---]`

```lua
isComplete = C_QuestLine.IsComplete(questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `questLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isComplete` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.QuestLineIgnoresAccountCompletedFiltering

**Versions:** Forever, Retail `[FR---]`

```lua
questLineIgnoresAccountCompletedFiltering = C_QuestLine.QuestLineIgnoresAccountCompletedFiltering(uiMapID, questLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `questLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `questLineIgnoresAccountCompletedFiltering` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestLine.RequestQuestLinesForMap

**Versions:** Forever, Retail `[FR---]`

```lua
C_QuestLine.RequestQuestLinesForMap(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### QuestLineFloorLocation

Lua: `Enum.QuestLineFloorLocation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Above` | 0 |
| `Below` | 1 |
| `Same` | 2 |

### QuestLineInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `questLineName` | `cstring` |  |
| `questName` | `cstring` |  |
| `questLineID` | `number` |  |
| `questID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `isHidden` | `bool` |  |
| `isLegendary` | `bool` |  |
| `isLocalStory` | `bool` |  |
| `isDaily` | `bool` |  |
| `isCampaign` | `bool` |  |
| `isImportant` | `bool` |  |
| `isAccountCompleted` | `bool` |  |
| `isCombatAllyQuest` | `bool` |  |
| `isMeta` | `bool` |  |
| `inProgress` | `bool` |  |
| `isQuestStart` | `bool` |  |
| `floorLocation` | [`QuestLineFloorLocation`](#questlinefloorlocation) |  |
| `startMapID` | `number` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `questLineName` | `cstring` |  |
| `questName` | `cstring` |  |
| `questLineID` | `number` |  |
| `questID` | `number` |  |
| `x` | `number` |  |
| `y` | `number` |  |
| `isHidden` | `bool` |  |
| `isLegendary` | `bool` |  |
| `floorLocation` | [`QuestLineFloorLocation`](#questlinefloorlocation) |  |
| `startMapID` | `number` |  |
