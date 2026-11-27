# C_PlayerChoice

- **Present in:** Forever, Retail
- **Namespace:** `C_PlayerChoice` (functions are called as `C_PlayerChoice.Name(...)`)
- **Blizzard system name(s):** PlayerChoice
- **Source file(s):** `PlayerChoiceDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCurrentPlayerChoiceInfo](#c_playerchoicegetcurrentplayerchoiceinfo) | ✓ | ✓ | · | · | · |
| [GetNumRerolls](#c_playerchoicegetnumrerolls) | ✓ | ✓ | · | · | · |
| [GetRemainingTime](#c_playerchoicegetremainingtime) | ✓ | ✓ | · | · | · |
| [IsWaitingForPlayerChoiceResponse](#c_playerchoiceiswaitingforplayerchoiceresponse) | ✓ | ✓ | · | · | · |
| [OnUIClosed](#c_playerchoiceonuiclosed) | ✓ | ✓ | · | · | · |
| [RequestRerollPlayerChoice](#c_playerchoicerequestrerollplayerchoice) | ✓ | ✓ | · | · | · |
| [SendPlayerChoiceResponse](#c_playerchoicesendplayerchoiceresponse) | ✓ | ✓ | · | · | · |

### C_PlayerChoice.GetCurrentPlayerChoiceInfo

**Versions:** Forever, Retail `[FR---]`

```lua
choiceInfo = C_PlayerChoice.GetCurrentPlayerChoiceInfo()
```

| Return | Type | Notes |
|---|---|---|
| `choiceInfo` | [`PlayerChoiceInfo`](#playerchoiceinfo) |  |

Flags: `MayReturnNothing`

### C_PlayerChoice.GetNumRerolls

**Versions:** Forever, Retail `[FR---]`

```lua
numRerolls = C_PlayerChoice.GetNumRerolls()
```

| Return | Type | Notes |
|---|---|---|
| `numRerolls` | `number` |  |

### C_PlayerChoice.GetRemainingTime

**Versions:** Forever, Retail `[FR---]`

```lua
remainingTime = C_PlayerChoice.GetRemainingTime()
```

| Return | Type | Notes |
|---|---|---|
| `remainingTime` | `number?` |  |

### C_PlayerChoice.IsWaitingForPlayerChoiceResponse

**Versions:** Forever, Retail `[FR---]`

```lua
isWaitingForResponse = C_PlayerChoice.IsWaitingForPlayerChoiceResponse()
```

| Return | Type | Notes |
|---|---|---|
| `isWaitingForResponse` | `bool` |  |

### C_PlayerChoice.OnUIClosed

**Versions:** Forever, Retail `[FR---]`

```lua
C_PlayerChoice.OnUIClosed()
```

### C_PlayerChoice.RequestRerollPlayerChoice

**Versions:** Forever, Retail `[FR---]`

```lua
C_PlayerChoice.RequestRerollPlayerChoice()
```

### C_PlayerChoice.SendPlayerChoiceResponse

**Versions:** Forever, Retail `[FR---]`

```lua
C_PlayerChoice.SendPlayerChoiceResponse(responseID)
```

| Argument | Type | Notes |
|---|---|---|
| `responseID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_CHOICE_CLOSE](#player_choice_close) | ✓ | ✓ | · | · | · |
| [PLAYER_CHOICE_UPDATE](#player_choice_update) | ✓ | ✓ | · | · | · |

### PLAYER_CHOICE_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_CHOICE_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### PlayerChoiceInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `objectGUID` | `WOWGUID` |  |
| `choiceID` | `number` |  |
| `questionText` | `string` |  |
| `pendingChoiceText` | `string` |  |
| `uiTextureKit` | `textureKit` |  |
| `hideWarboardHeader` | `bool` |  |
| `keepOpenAfterChoice` | `bool` |  |
| `requiresSelection` | `bool` |  |
| `hideAnswerArt` | `bool` |  |
| `playerChoiceLayout` | [`PlayerChoiceLayout`](PlayerChoiceConstants.md#playerchoicelayout) |  |
| `options` | [`PlayerChoiceOptionInfo[]`](#playerchoiceoptioninfo) |  |
| `soundKitID` | `number?` |  |
| `closeUISoundKitID` | `number?` |  |

### PlayerChoiceOptionButtonInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `text` | `string` |  |
| `disabled` | `bool` |  |
| `showCheckmark` | `bool` |  |
| `hideButtonShowText` | `bool` |  |
| `selected` | `bool` |  |
| `confirmation` | `string?` |  |
| `tooltip` | `string?` |  |
| `rewardQuestID` | `number?` |  |
| `soundKitID` | `number?` |  |
| `listText` | `string?` |  |

### PlayerChoiceOptionInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `description` | `string` |  |
| `header` | `string` |  |
| `choiceArtID` | `number` |  |
| `desaturatedArt` | `bool` |  |
| `disabledOption` | `bool` |  |
| `hasRewards` | `bool` |  |
| `rewardInfo` | [`PlayerChoiceOptionRewardInfo`](#playerchoiceoptionrewardinfo) |  |
| `uiTextureKit` | `textureKit` |  |
| `maxStacks` | `number` |  |
| `buttons` | [`PlayerChoiceOptionButtonInfo[]`](#playerchoiceoptionbuttoninfo) |  |
| `widgetSetID` | `number?` |  |
| `spellID` | `number?` |  |
| `rarity` | [`PlayerChoiceRarity?`](#playerchoicerarity) |  |
| `typeArtID` | `number?` |  |
| `headerIconAtlasElement` | `string?` |  |
| `subHeader` | `string?` |  |
| `consolidateWidgets` | `bool` |  |

### PlayerChoiceOptionRewardInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyRewards` | [`PlayerChoiceRewardCurrencyInfo[]`](#playerchoicerewardcurrencyinfo) |  |
| `itemRewards` | [`PlayerChoiceRewardItemInfo[]`](#playerchoicerewarditeminfo) |  |
| `repRewards` | [`PlayerChoiceRewardReputationInfo[]`](#playerchoicerewardreputationinfo) |  |

### PlayerChoiceRarity

Lua: `Enum.PlayerChoiceRarity`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Common` | 0 |
| `Uncommon` | 1 |
| `Rare` | 2 |
| `Epic` | 3 |

### PlayerChoiceRewardCurrencyInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `currencyId` | `number` |  |
| `name` | `string` |  |
| `currencyTexture` | `number` |  |
| `quantity` | `number` |  |
| `isCurrencyContainer` | `bool` |  |

### PlayerChoiceRewardItemInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `itemId` | `number` |  |
| `name` | `string` |  |
| `quantity` | `number` |  |

### PlayerChoiceRewardReputationInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `factionId` | `number` |  |
| `quantity` | `number` |  |
