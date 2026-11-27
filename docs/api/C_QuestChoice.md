# C_QuestChoice

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_QuestChoice` (functions are called as `C_QuestChoice.Name(...)`)
- **Blizzard system name(s):** QuestChoice
- **Source file(s):** `QuestChoiceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseQuestChoice](#c_questchoiceclosequestchoice) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceInfo](#c_questchoicegetquestchoiceinfo) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceOptionInfo](#c_questchoicegetquestchoiceoptioninfo) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceRewardCurrency](#c_questchoicegetquestchoicerewardcurrency) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceRewardFaction](#c_questchoicegetquestchoicerewardfaction) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceRewardInfo](#c_questchoicegetquestchoicerewardinfo) | · | · | ✓ | ✓ | ✓ |
| [GetQuestChoiceRewardItem](#c_questchoicegetquestchoicerewarditem) | · | · | ✓ | ✓ | ✓ |
| [SendQuestChoiceResponse](#c_questchoicesendquestchoiceresponse) | · | · | ✓ | ✓ | ✓ |

### C_QuestChoice.CloseQuestChoice

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_QuestChoice.CloseQuestChoice()
```

### C_QuestChoice.GetQuestChoiceInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
choiceID, questionText, numOptions = C_QuestChoice.GetQuestChoiceInfo()
```

| Return | Type | Notes |
|---|---|---|
| `choiceID` | `number` |  |
| `questionText` | `string` |  |
| `numOptions` | `number` |  |

### C_QuestChoice.GetQuestChoiceOptionInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
responseID, answer, description, iconID = C_QuestChoice.GetQuestChoiceOptionInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `responseID` | `number` |  |
| `answer` | `string` |  |
| `description` | `string` |  |
| `iconID` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestChoice.GetQuestChoiceRewardCurrency

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
currencyID, iconID, quantity = C_QuestChoice.GetQuestChoiceRewardCurrency(optionIndex, currencyIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `optionIndex` | `number` |  |
| `currencyIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |
| `iconID` | `number` |  |
| `quantity` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestChoice.GetQuestChoiceRewardFaction

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
factionID, quantity = C_QuestChoice.GetQuestChoiceRewardFaction(optionIndex, currencyIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `optionIndex` | `number` |  |
| `currencyIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `quantity` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestChoice.GetQuestChoiceRewardInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
title, skillLineID, skillPointCount, money, xp, numItems, numCurrencies, numItemChoices, numFactions = C_QuestChoice.GetQuestChoiceRewardInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `title` | `string?` |  |
| `skillLineID` | `number` |  |
| `skillPointCount` | `number` |  |
| `money` | `number` |  |
| `xp` | `number` |  |
| `numItems` | `number` |  |
| `numCurrencies` | `number` |  |
| `numItemChoices` | `number` |  |
| `numFactions` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestChoice.GetQuestChoiceRewardItem

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
itemID, name, iconID, quantity = C_QuestChoice.GetQuestChoiceRewardItem(optionIndex, itemIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `optionIndex` | `number` |  |
| `itemIndex` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `name` | `string` |  |
| `iconID` | `number` |  |
| `quantity` | `number` |  |

Flags: `MayReturnNothing`

### C_QuestChoice.SendQuestChoiceResponse

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_QuestChoice.SendQuestChoiceResponse(responseID)
```

| Argument | Type | Notes |
|---|---|---|
| `responseID` | `number` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [QUEST_CHOICE_CLOSE](#quest_choice_close) | · | · | ✓ | ✓ | ✓ |
| [QUEST_CHOICE_UPDATE](#quest_choice_update) | · | · | ✓ | ✓ | ✓ |
| [UNIQUE_QUEST_CHOICE_UPDATE](#unique_quest_choice_update) | · | · | ✓ | ✓ | ✓ |

### QUEST_CHOICE_CLOSE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_CHOICE_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### UNIQUE_QUEST_CHOICE_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`
