# C_QuestOffer

- **Present in:** all flavors
- **Namespace:** `C_QuestOffer` (functions are called as `C_QuestOffer.Name(...)`)
- **Blizzard system name(s):** QuestOffer
- **Source file(s):** `QuestOfferDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetHideRequiredItems](#c_questoffergethiderequireditems) | ✓ | ✓ | · | · | · |
| [GetQuestOfferMajorFactionReputationRewards](#c_questoffergetquestoffermajorfactionreputationrewards) | ✓ | ✓ | · | · | · |
| [GetQuestRequiredCurrencyInfo](#c_questoffergetquestrequiredcurrencyinfo) | ✓ | ✓ | · | · | · |
| [GetQuestRewardCurrencyInfo](#c_questoffergetquestrewardcurrencyinfo) | ✓ | ✓ | · | · | · |

### C_QuestOffer.GetHideRequiredItems

**Versions:** Forever, Retail `[FR---]`

```lua
hideRequiredItems = C_QuestOffer.GetHideRequiredItems()
```

| Return | Type | Notes |
|---|---|---|
| `hideRequiredItems` | `bool` |  |

### C_QuestOffer.GetQuestOfferMajorFactionReputationRewards

**Versions:** Forever, Retail `[FR---]`

```lua
reputationRewards = C_QuestOffer.GetQuestOfferMajorFactionReputationRewards()
```

| Return | Type | Notes |
|---|---|---|
| `reputationRewards` | [`QuestRewardReputationInfo[]`](QuestRewards.md#questrewardreputationinfo) |  |

Flags: `MayReturnNothing`

### C_QuestOffer.GetQuestRequiredCurrencyInfo

**Versions:** Forever, Retail `[FR---]`

```lua
questRequiredCurrencyInfo = C_QuestOffer.GetQuestRequiredCurrencyInfo(questRewardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questRewardIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questRequiredCurrencyInfo` | [`QuestRequiredCurrencyInfo?`](#questrequiredcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestOffer.GetQuestRewardCurrencyInfo

**Versions:** Forever, Retail `[FR---]`

```lua
questRewardCurrencyInfo = C_QuestOffer.GetQuestRewardCurrencyInfo(questInfoType, questRewardIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `questInfoType` | `cstring` |  |
| `questRewardIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | [`QuestRewardCurrencyInfo?`](QuestRewards.md#questrewardcurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [QUEST_ACCEPT_CONFIRM](#quest_accept_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_FINISHED](#quest_finished) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_GREETING](#quest_greeting) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_ITEM_UPDATE](#quest_item_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_PROGRESS](#quest_progress) | ✓ | ✓ | ✓ | ✓ | ✓ |

### QUEST_ACCEPT_CONFIRM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `questTitle` | `cstring` |  |
| `questID` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_FINISHED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_GREETING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_ITEM_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_PROGRESS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### QuestRequiredCurrencyInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `texture` | `fileID` |  |
| `name` | `cstring` |  |
| `currencyID` | `number` |  |
| `quality` | `number` |  |
| `requiredAmount` | `number` |  |
