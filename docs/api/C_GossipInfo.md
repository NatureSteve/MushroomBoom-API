# C_GossipInfo

- **Present in:** all flavors
- **Namespace:** `C_GossipInfo` (functions are called as `C_GossipInfo.Name(...)`)
- **Blizzard system name(s):** GossipInfo
- **Source file(s):** `GossipInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseGossip](#c_gossipinfoclosegossip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ForceGossip](#c_gossipinfoforcegossip) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetActiveQuests](#c_gossipinfogetactivequests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableQuests](#c_gossipinfogetavailablequests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCompletedOptionDescriptionString](#c_gossipinfogetcompletedoptiondescriptionstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomGossipDescriptionString](#c_gossipinfogetcustomgossipdescriptionstring) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendshipReputation](#c_gossipinfogetfriendshipreputation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFriendshipReputationRanks](#c_gossipinfogetfriendshipreputationranks) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumActiveQuests](#c_gossipinfogetnumactivequests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumAvailableQuests](#c_gossipinfogetnumavailablequests) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetOptionUIWidgetSetsAndTypesByOptionID](#c_gossipinfogetoptionuiwidgetsetsandtypesbyoptionid) | ✓ | ✓ | · | · | · |
| [GetOptions](#c_gossipinfogetoptions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPoiForUiMapID](#c_gossipinfogetpoiforuimapid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPoiInfo](#c_gossipinfogetpoiinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetText](#c_gossipinfogettext) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefreshOptions](#c_gossipinforefreshoptions) | ✓ | ✓ | · | · | · |
| [SelectActiveQuest](#c_gossipinfoselectactivequest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectAvailableQuest](#c_gossipinfoselectavailablequest) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectOption](#c_gossipinfoselectoption) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SelectOptionByIndex](#c_gossipinfoselectoptionbyindex) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_GossipInfo.CloseGossip

**Versions:** all flavors `[FRETM]`

```lua
C_GossipInfo.CloseGossip()
```

### C_GossipInfo.ForceGossip

**Versions:** all flavors `[FRETM]`

```lua
forceGossip = C_GossipInfo.ForceGossip()
```

| Return | Type | Notes |
|---|---|---|
| `forceGossip` | `bool` |  |

### C_GossipInfo.GetActiveQuests

**Versions:** all flavors `[FRETM]`

```lua
info = C_GossipInfo.GetActiveQuests()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`GossipQuestUIInfo[]`](#gossipquestuiinfo) |  |

### C_GossipInfo.GetAvailableQuests

**Versions:** all flavors `[FRETM]`

```lua
info = C_GossipInfo.GetAvailableQuests()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`GossipQuestUIInfo[]`](#gossipquestuiinfo) |  |

### C_GossipInfo.GetCompletedOptionDescriptionString

**Versions:** all flavors `[FRETM]`

```lua
description = C_GossipInfo.GetCompletedOptionDescriptionString()
```

| Return | Type | Notes |
|---|---|---|
| `description` | `string?` |  |

### C_GossipInfo.GetCustomGossipDescriptionString

**Versions:** all flavors `[FRETM]`

```lua
description = C_GossipInfo.GetCustomGossipDescriptionString()
```

| Return | Type | Notes |
|---|---|---|
| `description` | `string?` |  |

### C_GossipInfo.GetFriendshipReputation

**Versions:** all flavors `[FRETM]`

```lua
reputationInfo = C_GossipInfo.GetFriendshipReputation(friendshipFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `reputationInfo` | [`FriendshipReputationInfo`](#friendshipreputationinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetFriendshipReputationRanks

**Versions:** all flavors `[FRETM]`

```lua
rankInfo = C_GossipInfo.GetFriendshipReputationRanks(friendshipFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rankInfo` | [`FriendshipReputationRankInfo`](#friendshipreputationrankinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetNumActiveQuests

**Versions:** all flavors `[FRETM]`

```lua
numQuests = C_GossipInfo.GetNumActiveQuests()
```

| Return | Type | Notes |
|---|---|---|
| `numQuests` | `number` |  |

### C_GossipInfo.GetNumAvailableQuests

**Versions:** all flavors `[FRETM]`

```lua
numQuests = C_GossipInfo.GetNumAvailableQuests()
```

| Return | Type | Notes |
|---|---|---|
| `numQuests` | `number` |  |

### C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID

**Versions:** Forever, Retail `[FR---]`

```lua
gossipOptionUIWidgetSetsAndTypes = C_GossipInfo.GetOptionUIWidgetSetsAndTypesByOptionID(gossipOptionID)
```

| Argument | Type | Notes |
|---|---|---|
| `gossipOptionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `gossipOptionUIWidgetSetsAndTypes` | [`GossipOptionUIWidgetSetAndType[]?`](#gossipoptionuiwidgetsetandtype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetOptions

**Versions:** all flavors `[FRETM]`

```lua
info = C_GossipInfo.GetOptions()
```

| Return | Type | Notes |
|---|---|---|
| `info` | [`GossipOptionUIInfo[]`](#gossipoptionuiinfo) |  |

### C_GossipInfo.GetPoiForUiMapID

**Versions:** all flavors `[FRETM]`

```lua
gossipPoiID = C_GossipInfo.GetPoiForUiMapID(uiMapID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `gossipPoiID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetPoiInfo

**Versions:** all flavors `[FRETM]`

```lua
gossipPoiInfo = C_GossipInfo.GetPoiInfo(uiMapID, gossipPoiID)
```

| Argument | Type | Notes |
|---|---|---|
| `uiMapID` | `number` |  |
| `gossipPoiID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `gossipPoiInfo` | [`GossipPoiInfo?`](#gossippoiinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.GetText

**Versions:** all flavors `[FRETM]`

```lua
gossipText = C_GossipInfo.GetText()
```

| Return | Type | Notes |
|---|---|---|
| `gossipText` | `cstring` |  |

### C_GossipInfo.RefreshOptions

**Versions:** Forever, Retail `[FR---]`

```lua
C_GossipInfo.RefreshOptions()
```

### C_GossipInfo.SelectActiveQuest

**Versions:** all flavors `[FRETM]`

```lua
C_GossipInfo.SelectActiveQuest(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectAvailableQuest

**Versions:** all flavors `[FRETM]`

```lua
C_GossipInfo.SelectAvailableQuest(optionID)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectOption

**Versions:** all flavors `[FRETM]`

```lua
C_GossipInfo.SelectOption(optionID, text?, confirmed?)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `text` | `cstring?` |  |
| `confirmed` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_GossipInfo.SelectOptionByIndex

**Versions:** all flavors `[FRETM]`

```lua
C_GossipInfo.SelectOptionByIndex(optionID, text?, confirmed?)
```

| Argument | Type | Notes |
|---|---|---|
| `optionID` | `number` |  |
| `text` | `cstring?` |  |
| `confirmed` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [DYNAMIC_GOSSIP_POI_UPDATED](#dynamic_gossip_poi_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GOSSIP_CLOSED](#gossip_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GOSSIP_CONFIRM](#gossip_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GOSSIP_CONFIRM_CANCEL](#gossip_confirm_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GOSSIP_ENTER_CODE](#gossip_enter_code) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GOSSIP_OPTIONS_REFRESHED](#gossip_options_refreshed) | ✓ | ✓ | · | · | · |
| [GOSSIP_SHOW](#gossip_show) | ✓ | ✓ | ✓ | ✓ | ✓ |

### DYNAMIC_GOSSIP_POI_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

### GOSSIP_CLOSED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `interactionIsContinuing` | `bool` |  |

Flags: `SynchronousEvent`

### GOSSIP_CONFIRM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `gossipID` | `number` |  |
| `text` | `string` |  |
| `cost` | `WOWMONEY` |  |

Flags: `SynchronousEvent`

### GOSSIP_CONFIRM_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GOSSIP_ENTER_CODE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `gossipID` | `number` |  |

Flags: `SynchronousEvent`

### GOSSIP_OPTIONS_REFRESHED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### GOSSIP_SHOW

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `uiTextureKit` | `textureKit?` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### FriendshipReputationInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |
| `standing` | `number` |  |
| `maxRep` | `number` |  |
| `name` | `string?` |  |
| `text` | `string` |  |
| `texture` | `number` |  |
| `reaction` | `string` |  |
| `reactionThreshold` | `number` |  |
| `nextThreshold` | `number?` |  |
| `reversedColor` | `bool` |  |
| `overrideColor` | `number?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `friendshipFactionID` | `number` |  |
| `standing` | `number` |  |
| `maxRep` | `number` |  |
| `name` | `string?` |  |
| `text` | `string` |  |
| `texture` | `number` |  |
| `reaction` | `string` |  |
| `reactionThreshold` | `number` |  |
| `nextThreshold` | `number?` |  |

### FriendshipReputationRankInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `currentLevel` | `number` |  |
| `maxLevel` | `number` |  |

### GossipOptionRewardInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |
| `rewardType` | [`GossipOptionRewardType`](#gossipoptionrewardtype) |  |
| `context` | `ItemCreationContext` |  |

### GossipOptionRewardType

Lua: `Enum.GossipOptionRewardType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Item` | 0 |
| `Currency` | 1 |

### GossipOptionStatus

Lua: `Enum.GossipOptionStatus`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Available` | 0 |
| `Unavailable` | 1 |
| `Locked` | 2 |
| `AlreadyComplete` | 3 |

### GossipOptionUIInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Field | Type | Notes |
|---|---|---|
| `gossipOptionID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `rewards` | [`GossipOptionRewardInfo[]`](#gossipoptionrewardinfo) |  |
| `status` | [`GossipOptionStatus`](#gossipoptionstatus) |  |
| `spellID` | `number?` |  |
| `flags` | `number` |  |
| `overrideIconID` | `fileID?` |  |
| `selectOptionWhenOnlyOption` | `bool` |  |
| `orderIndex` | `number` |  |
| `failureDescription` | `string?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `gossipOptionID` | `number?` |  |
| `name` | `string` |  |
| `icon` | `fileID` |  |
| `status` | [`GossipOptionStatus`](#gossipoptionstatus) |  |
| `spellID` | `number?` |  |
| `flags` | `number` |  |
| `overrideIconID` | `fileID?` |  |
| `selectOptionWhenOnlyOption` | `bool` |  |
| `orderIndex` | `number` |  |
| `failureDescription` | `string?` |  |

### GossipOptionUIWidgetSetAndType

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `widgetType` | `number` |  |
| `uiWidgetSetID` | `number` |  |

### GossipOptionUIWidgetSetTypes

Lua: `Enum.GossipOptionUIWidgetSetTypes`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Modifiers` | 0 |
| `Background` | 1 |

### GossipPoiInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `textureIndex` | `number` |  |
| `position` | `vector2 (Vector2DMixin)` |  |
| `inBattleMap` | `bool` |  |

### GossipQuestUIInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `title` | `string` |  |
| `questLevel` | `number` |  |
| `isTrivial` | `bool` |  |
| `frequency` | `number?` |  |
| `repeatable` | `bool?` |  |
| `isComplete` | `bool?` |  |
| `isLegendary` | `bool` |  |
| `isIgnored` | `bool` |  |
| `questID` | `number` |  |
| `isImportant` | `bool` |  |
| `isMeta` | `bool` |  |
| `questInfoID` | `number` |  |
