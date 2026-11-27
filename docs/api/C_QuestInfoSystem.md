# C_QuestInfoSystem

- **Present in:** all flavors
- **Namespace:** `C_QuestInfoSystem` (functions are called as `C_QuestInfoSystem.Name(...)`)
- **Blizzard system name(s):** QuestInfoSystem
- **Source file(s):** `QuestInfoSystemDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetQuestClassification](#c_questinfosystemgetquestclassification) | ✓ | ✓ | · | · | · |
| [GetQuestHasShortExpirationWarning](#c_questinfosystemgetquesthasshortexpirationwarning) | ✓ | ✓ | ✓ | ✓ | · |
| [GetQuestLogRewardFavor](#c_questinfosystemgetquestlogrewardfavor) | ✓ | ✓ | · | · | · |
| [GetQuestRewardCurrencies](#c_questinfosystemgetquestrewardcurrencies) | ✓ | ✓ | · | · | · |
| [GetQuestRewardSpellInfo](#c_questinfosystemgetquestrewardspellinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestRewardSpells](#c_questinfosystemgetquestrewardspells) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetQuestShouldToastCompletion](#c_questinfosystemgetquestshouldtoastcompletion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasQuestRewardCurrencies](#c_questinfosystemhasquestrewardcurrencies) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasQuestRewardSpells](#c_questinfosystemhasquestrewardspells) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_QuestInfoSystem.GetQuestClassification

**Versions:** Forever, Retail `[FR---]`

```lua
classification = C_QuestInfoSystem.GetQuestClassification(questID?, questInfoID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `questInfoID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `classification` | [`QuestClassification`](QuestInfoShared.md#questclassification) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestHasShortExpirationWarning

**Versions:** Forever, Retail, Era, TBC `[FRET-]`

```lua
hasShortExpirationWarning = C_QuestInfoSystem.GetQuestHasShortExpirationWarning(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasShortExpirationWarning` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestLogRewardFavor

**Versions:** Forever, Retail `[FR---]`

```lua
amount = C_QuestInfoSystem.GetQuestLogRewardFavor(questID?, clampFavorToCycleCap?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `clampFavorToCycleCap` | `bool?` |  |

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardCurrencies

**Versions:** Forever, Retail `[FR---]`

```lua
questRewardCurrencyInfo = C_QuestInfoSystem.GetQuestRewardCurrencies(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `questRewardCurrencyInfo` | [`QuestRewardCurrencyInfo[]`](QuestRewards.md#questrewardcurrencyinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardSpellInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_QuestInfoSystem.GetQuestRewardSpellInfo(questID?, spellID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |
| `spellID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`QuestRewardSpellInfo?`](QuestRewards.md#questrewardspellinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestRewardSpells

**Versions:** all flavors `[FRETM]`

```lua
spellIDs = C_QuestInfoSystem.GetQuestRewardSpells(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `spellIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.GetQuestShouldToastCompletion

**Versions:** all flavors `[FRETM]`

```lua
shouldToast = C_QuestInfoSystem.GetQuestShouldToastCompletion(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldToast` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.HasQuestRewardCurrencies

**Versions:** all flavors `[FRETM]`

```lua
hasQuestRewardCurrencies = C_QuestInfoSystem.HasQuestRewardCurrencies(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasQuestRewardCurrencies` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_QuestInfoSystem.HasQuestRewardSpells

**Versions:** all flavors `[FRETM]`

```lua
hasRewardSpells = C_QuestInfoSystem.HasQuestRewardSpells(questID?)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `hasRewardSpells` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
