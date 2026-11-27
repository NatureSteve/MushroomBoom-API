# C_Reputation

- **Present in:** all flavors
- **Namespace:** `C_Reputation` (functions are called as `C_Reputation.Name(...)`)
- **Blizzard system name(s):** ReputationInfo
- **Source file(s):** `ReputationInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreLegacyReputationsShown](#c_reputationarelegacyreputationsshown) | ✓ | · | · | · |
| [CollapseAllFactionHeaders](#c_reputationcollapseallfactionheaders) | ✓ | · | · | · |
| [CollapseFactionHeader](#c_reputationcollapsefactionheader) | ✓ | · | · | · |
| [ExpandAllFactionHeaders](#c_reputationexpandallfactionheaders) | ✓ | · | · | · |
| [ExpandFactionHeader](#c_reputationexpandfactionheader) | ✓ | · | · | · |
| [GetFactionDataByID](#c_reputationgetfactiondatabyid) | ✓ | · | · | · |
| [GetFactionDataByIndex](#c_reputationgetfactiondatabyindex) | ✓ | · | · | · |
| [GetFactionParagonInfo](#c_reputationgetfactionparagoninfo) | ✓ | ✓ | ✓ | ✓ |
| [GetGuildFactionData](#c_reputationgetguildfactiondata) | ✓ | ✓ | ✓ | ✓ |
| [GetGuildRepExpirationTime](#c_reputationgetguildrepexpirationtime) | ✓ | · | · | · |
| [GetNumFactions](#c_reputationgetnumfactions) | ✓ | · | · | · |
| [GetReputationSortType](#c_reputationgetreputationsorttype) | ✓ | · | · | · |
| [GetSelectedFaction](#c_reputationgetselectedfaction) | ✓ | · | · | · |
| [GetWatchedFactionData](#c_reputationgetwatchedfactiondata) | ✓ | ✓ | ✓ | ✓ |
| [IsAccountWideReputation](#c_reputationisaccountwidereputation) | ✓ | ✓ | ✓ | ✓ |
| [IsFactionActive](#c_reputationisfactionactive) | ✓ | · | · | · |
| [IsFactionParagon](#c_reputationisfactionparagon) | ✓ | ✓ | ✓ | ✓ |
| [IsFactionParagonForCurrentPlayer](#c_reputationisfactionparagonforcurrentplayer) | ✓ | ✓ | ✓ | ✓ |
| [IsMajorFaction](#c_reputationismajorfaction) | ✓ | ✓ | ✓ | ✓ |
| [RequestFactionParagonPreloadRewardData](#c_reputationrequestfactionparagonpreloadrewarddata) | ✓ | ✓ | ✓ | ✓ |
| [SetFactionActive](#c_reputationsetfactionactive) | ✓ | · | · | · |
| [SetLegacyReputationsShown](#c_reputationsetlegacyreputationsshown) | ✓ | · | · | · |
| [SetReputationSortType](#c_reputationsetreputationsorttype) | ✓ | · | · | · |
| [SetSelectedFaction](#c_reputationsetselectedfaction) | ✓ | · | · | · |
| [SetWatchedFactionByID](#c_reputationsetwatchedfactionbyid) | ✓ | · | · | · |
| [SetWatchedFactionByIndex](#c_reputationsetwatchedfactionbyindex) | ✓ | · | · | · |
| [ToggleFactionAtWar](#c_reputationtogglefactionatwar) | ✓ | · | · | · |

### C_Reputation.AreLegacyReputationsShown

**Versions:** Retail `[R---]`

```lua
areLegacyReputationsShown = C_Reputation.AreLegacyReputationsShown()
```

| Return | Type | Notes |
|---|---|---|
| `areLegacyReputationsShown` | `bool` |  |

### C_Reputation.CollapseAllFactionHeaders

**Versions:** Retail `[R---]`

```lua
C_Reputation.CollapseAllFactionHeaders()
```

### C_Reputation.CollapseFactionHeader

**Versions:** Retail `[R---]`

```lua
C_Reputation.CollapseFactionHeader(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.ExpandAllFactionHeaders

**Versions:** Retail `[R---]`

```lua
C_Reputation.ExpandAllFactionHeaders()
```

### C_Reputation.ExpandFactionHeader

**Versions:** Retail `[R---]`

```lua
C_Reputation.ExpandFactionHeader(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionDataByID

**Versions:** Retail `[R---]`

```lua
factionData = C_Reputation.GetFactionDataByID(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `factionData` | [`FactionData?`](#factiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionDataByIndex

**Versions:** Retail `[R---]`

```lua
factionData = C_Reputation.GetFactionDataByIndex(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `factionData` | [`FactionData?`](#factiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetFactionParagonInfo

**Versions:** all flavors `[RETM]`

```lua
currentValue, threshold, rewardQuestID, hasRewardPending, tooLowLevelForParagon, paragonStorageLevel = C_Reputation.GetFactionParagonInfo(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currentValue` | `number` |  |
| `threshold` | `number` |  |
| `rewardQuestID` | `number` |  |
| `hasRewardPending` | `bool` |  |
| `tooLowLevelForParagon` | `bool` |  |
| `paragonStorageLevel` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_Reputation.GetGuildFactionData

**Versions:** all flavors `[RETM]`

```lua
guildFactionData = C_Reputation.GetGuildFactionData()
```

| Return | Type | Notes |
|---|---|---|
| `guildFactionData` | [`FactionData?`](#factiondata) |  |

### C_Reputation.GetGuildRepExpirationTime

**Versions:** Retail `[R---]`

```lua
expirationTime = C_Reputation.GetGuildRepExpirationTime()
```

| Return | Type | Notes |
|---|---|---|
| `expirationTime` | `number?` |  |

### C_Reputation.GetNumFactions

**Versions:** Retail `[R---]`

```lua
numFactions = C_Reputation.GetNumFactions()
```

| Return | Type | Notes |
|---|---|---|
| `numFactions` | `number` |  |

### C_Reputation.GetReputationSortType

**Versions:** Retail `[R---]`

```lua
sortType = C_Reputation.GetReputationSortType()
```

| Return | Type | Notes |
|---|---|---|
| `sortType` | [`ReputationSortType`](#reputationsorttype) |  |

### C_Reputation.GetSelectedFaction

**Versions:** Retail `[R---]`

```lua
selectedFactionSortIndex = C_Reputation.GetSelectedFaction()
```

| Return | Type | Notes |
|---|---|---|
| `selectedFactionSortIndex` | `luaIndex` |  |

### C_Reputation.GetWatchedFactionData

**Versions:** all flavors `[RETM]`

```lua
watchedFactionData = C_Reputation.GetWatchedFactionData()
```

| Return | Type | Notes |
|---|---|---|
| `watchedFactionData` | [`FactionData?`](#factiondata) |  |

### C_Reputation.IsAccountWideReputation

**Versions:** all flavors `[RETM]`

```lua
isAccountWide = C_Reputation.IsAccountWideReputation(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isAccountWide` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionActive

**Versions:** Retail `[R---]`

```lua
isActive = C_Reputation.IsFactionActive(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionParagon

**Versions:** all flavors `[RETM]`

```lua
factionIsParagon = C_Reputation.IsFactionParagon(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `factionIsParagon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsFactionParagonForCurrentPlayer

**Versions:** all flavors `[RETM]`

```lua
currentPlayerHasParagon = C_Reputation.IsFactionParagonForCurrentPlayer(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currentPlayerHasParagon` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.IsMajorFaction

**Versions:** all flavors `[RETM]`

```lua
isMajorFaction = C_Reputation.IsMajorFaction(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isMajorFaction` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.RequestFactionParagonPreloadRewardData

**Versions:** all flavors `[RETM]`

```lua
C_Reputation.RequestFactionParagonPreloadRewardData(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetFactionActive

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetFactionActive(factionSortIndex, setActive)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |
| `setActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetLegacyReputationsShown

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetLegacyReputationsShown(showLegacyReputations)
```

| Argument | Type | Notes |
|---|---|---|
| `showLegacyReputations` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetReputationSortType

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetReputationSortType(sortType)
```

| Argument | Type | Notes |
|---|---|---|
| `sortType` | [`ReputationSortType`](#reputationsorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetSelectedFaction

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetSelectedFaction(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetWatchedFactionByID

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetWatchedFactionByID(factionID)
```

| Argument | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.SetWatchedFactionByIndex

**Versions:** Retail `[R---]`

```lua
C_Reputation.SetWatchedFactionByIndex(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Reputation.ToggleFactionAtWar

**Versions:** Retail `[R---]`

```lua
C_Reputation.ToggleFactionAtWar(factionSortIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `factionSortIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [FACTION_STANDING_CHANGED](#faction_standing_changed) | ✓ | ✓ | ✓ | ✓ |

### FACTION_STANDING_CHANGED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `updatedStanding` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### FactionData

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `reaction` | `luaIndex` |  |
| `currentReactionThreshold` | `number` |  |
| `nextReactionThreshold` | `number` |  |
| `currentStanding` | `number` |  |
| `atWarWith` | `bool` |  |
| `canToggleAtWar` | `bool` |  |
| `isChild` | `bool` |  |
| `isHeader` | `bool` |  |
| `isHeaderWithRep` | `bool` |  |
| `isCollapsed` | `bool` |  |
| `isWatched` | `bool` |  |
| `hasBonusRepGain` | `bool` |  |
| `canSetInactive` | `bool` |  |
| `isAccountWide` | `bool` |  |

### ReputationSortType

Lua: `Enum.ReputationSortType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Account` | 1 |
| `Character` | 2 |
