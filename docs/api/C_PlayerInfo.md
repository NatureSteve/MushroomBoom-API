# C_PlayerInfo

- **Present in:** all flavors
- **Namespace:** `C_PlayerInfo` (functions are called as `C_PlayerInfo.Name(...)`)
- **Blizzard system name(s):** PlayerInfo, PlayerLocationInfo
- **Source file(s):** `PlayerInfoDocumentation.lua`, `PlayerLocationDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CanPlayerEnterChromieTime](#c_playerinfocanplayerenterchromietime) | ✓ | · | · | · |
| [CanPlayerUseAreaLoot](#c_playerinfocanplayerusearealoot) | ✓ | · | · | · |
| [CanPlayerUseMountEquipment](#c_playerinfocanplayerusemountequipment) | ✓ | · | · | · |
| [CanUseItem](#c_playerinfocanuseitem) | ✓ | ✓ | ✓ | ✓ |
| [GUIDIsPlayer](#c_playerinfoguidisplayer) | ✓ | ✓ | ✓ | ✓ |
| [GetAlternateFormInfo](#c_playerinfogetalternateforminfo) | ✓ | ✓ | ✓ | ✓ |
| [GetClass](#c_playerinfogetclass) | ✓ | ✓ | ✓ | ✓ |
| [GetContentDifficultyCreatureForPlayer](#c_playerinfogetcontentdifficultycreatureforplayer) | ✓ | · | · | · |
| [GetContentDifficultyQuestForPlayer](#c_playerinfogetcontentdifficultyquestforplayer) | ✓ | · | · | · |
| [GetDisplayID](#c_playerinfogetdisplayid) | ✓ | ✓ | ✓ | ✓ |
| [GetGlidingInfo](#c_playerinfogetglidinginfo) | ✓ | · | · | · |
| [GetInstancesUnlockedAtLevel](#c_playerinfogetinstancesunlockedatlevel) | ✓ | · | · | · |
| [GetName](#c_playerinfogetname) | ✓ | ✓ | ✓ | ✓ |
| [GetNativeDisplayID](#c_playerinfogetnativedisplayid) | ✓ | ✓ | ✓ | ✓ |
| [GetPetStableCreatureDisplayInfoID](#c_playerinfogetpetstablecreaturedisplayinfoid) | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerCharacterData](#c_playerinfogetplayercharacterdata) | ✓ | ✓ | ✓ | ✓ |
| [GetPlayerMythicPlusRatingSummary](#c_playerinfogetplayermythicplusratingsummary) | ✓ | · | · | · |
| [GetRace](#c_playerinfogetrace) | ✓ | ✓ | ✓ | ✓ |
| [GetSex](#c_playerinfogetsex) | ✓ | ✓ | ✓ | ✓ |
| [HasAccountInventoryLock](#c_playerinfohasaccountinventorylock) | ✓ | · | · | · |
| [HasVisibleInvSlot](#c_playerinfohasvisibleinvslot) | ✓ | ✓ | ✓ | ✓ |
| [IsAccountBankEnabled](#c_playerinfoisaccountbankenabled) | ✓ | · | · | · |
| [IsCharacterBankEnabled](#c_playerinfoischaracterbankenabled) | ✓ | · | · | · |
| [IsConnected](#c_playerinfoisconnected) | ✓ | ✓ | ✓ | ✓ |
| [IsDisplayRaceNative](#c_playerinfoisdisplayracenative) | ✓ | ✓ | ✓ | ✓ |
| [IsExpansionLandingPageUnlockedForPlayer](#c_playerinfoisexpansionlandingpageunlockedforplayer) | ✓ | · | · | · |
| [IsMirrorImage](#c_playerinfoismirrorimage) | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerEligibleForNPE](#c_playerinfoisplayereligiblefornpe) | ✓ | · | · | · |
| [IsPlayerEligibleForNPEv2](#c_playerinfoisplayereligiblefornpev2) | ✓ | · | · | · |
| [IsPlayerInChromieTime](#c_playerinfoisplayerinchromietime) | ✓ | · | · | · |
| [IsPlayerInRPE](#c_playerinfoisplayerinrpe) | ✓ | ✓ | ✓ | ✓ |
| [IsPlayerInTimerunningHeroicWorldTier](#c_playerinfoisplayerintimerunningheroicworldtier) | ✓ | · | · | · |
| [IsPlayerNPERestricted](#c_playerinfoisplayernperestricted) | ✓ | ✓ | ✓ | ✓ |
| [IsReturningCharacter](#c_playerinfoisreturningcharacter) | ✓ | · | · | · |
| [IsSelfFoundActive](#c_playerinfoisselffoundactive) | ✓ | ✓ | ✓ | ✓ |
| [IsTradingPostAvailable](#c_playerinfoistradingpostavailable) | ✓ | · | · | · |
| [IsTravelersLogAvailable](#c_playerinfoistravelerslogavailable) | ✓ | · | · | · |
| [IsTutorialsTabAvailable](#c_playerinfoistutorialstabavailable) | ✓ | · | · | · |
| [IsXPUserDisabled](#c_playerinfoisxpuserdisabled) | · | ✓ | ✓ | ✓ |
| [UnitIsSameServer](#c_playerinfounitissameserver) | ✓ | ✓ | ✓ | ✓ |

### C_PlayerInfo.CanPlayerEnterChromieTime

**Versions:** Retail `[R---]`

```lua
canEnter = C_PlayerInfo.CanPlayerEnterChromieTime()
```

| Return | Type | Notes |
|---|---|---|
| `canEnter` | `bool` |  |

### C_PlayerInfo.CanPlayerUseAreaLoot

**Versions:** Retail `[R---]`

```lua
canUseAreaLoot = C_PlayerInfo.CanPlayerUseAreaLoot()
```

| Return | Type | Notes |
|---|---|---|
| `canUseAreaLoot` | `bool` |  |

### C_PlayerInfo.CanPlayerUseMountEquipment

**Versions:** Retail `[R---]`

```lua
canUseMountEquipment, failureReason = C_PlayerInfo.CanPlayerUseMountEquipment()
```

| Return | Type | Notes |
|---|---|---|
| `canUseMountEquipment` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.CanUseItem

**Versions:** all flavors `[RETM]`

```lua
isUseable = C_PlayerInfo.CanUseItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isUseable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GUIDIsPlayer

**Versions:** all flavors `[RETM]`

```lua
isPlayer = C_PlayerInfo.GUIDIsPlayer(guid)
```

| Argument | Type | Notes |
|---|---|---|
| `guid` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isPlayer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetAlternateFormInfo

**Versions:** all flavors `[RETM]`

```lua
hasAlternateForm, inAlternateForm = C_PlayerInfo.GetAlternateFormInfo()
```

| Return | Type | Notes |
|---|---|---|
| `hasAlternateForm` | `bool` |  |
| `inAlternateForm` | `bool` |  |

### C_PlayerInfo.GetClass

**Versions:** all flavors `[RETM]`

```lua
className, classFilename, classID = C_PlayerInfo.GetClass(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `className` | `cstring?` |  |
| `classFilename` | `cstring?` |  |
| `classID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetContentDifficultyCreatureForPlayer

**Versions:** Retail `[R---]`

```lua
difficulty = C_PlayerInfo.GetContentDifficultyCreatureForPlayer(unitToken)
```

| Argument | Type | Notes |
|---|---|---|
| `unitToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `difficulty` | [`RelativeContentDifficulty`](QuestConstants.md#relativecontentdifficulty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetContentDifficultyQuestForPlayer

**Versions:** Retail `[R---]`

```lua
difficulty = C_PlayerInfo.GetContentDifficultyQuestForPlayer(questID)
```

| Argument | Type | Notes |
|---|---|---|
| `questID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `difficulty` | [`RelativeContentDifficulty`](QuestConstants.md#relativecontentdifficulty) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetDisplayID

**Versions:** all flavors `[RETM]`

```lua
displayID = C_PlayerInfo.GetDisplayID()
```

| Return | Type | Notes |
|---|---|---|
| `displayID` | `number` |  |

### C_PlayerInfo.GetGlidingInfo

**Versions:** Retail `[R---]`

```lua
isGliding, canGlide, forwardSpeed = C_PlayerInfo.GetGlidingInfo()
```

| Return | Type | Notes |
|---|---|---|
| `isGliding` | `bool` |  |
| `canGlide` | `bool` |  |
| `forwardSpeed` | `number` |  |

### C_PlayerInfo.GetInstancesUnlockedAtLevel

**Versions:** Retail `[R---]`

```lua
dungeonID = C_PlayerInfo.GetInstancesUnlockedAtLevel(level, isRaid)
```

| Argument | Type | Notes |
|---|---|---|
| `level` | `number` |  |
| `isRaid` | `bool` |  |

| Return | Type | Notes |
|---|---|---|
| `dungeonID` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetName

**Versions:** all flavors `[RETM]`

```lua
name = C_PlayerInfo.GetName(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetNativeDisplayID

**Versions:** all flavors `[RETM]`

```lua
nativeDisplayID = C_PlayerInfo.GetNativeDisplayID()
```

| Return | Type | Notes |
|---|---|---|
| `nativeDisplayID` | `number` |  |

### C_PlayerInfo.GetPetStableCreatureDisplayInfoID

**Versions:** all flavors `[RETM]`

```lua
creatureDisplayInfoID = C_PlayerInfo.GetPetStableCreatureDisplayInfoID(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetPlayerCharacterData

**Versions:** all flavors `[RETM]`

```lua
characterData = C_PlayerInfo.GetPlayerCharacterData()
```

| Return | Type | Notes |
|---|---|---|
| `characterData` | [`PlayerInfoCharacterData`](PlayerInfoShared.md#playerinfocharacterdata) |  |

Flags: `MayReturnNothing`

### C_PlayerInfo.GetPlayerMythicPlusRatingSummary

**Versions:** Retail `[R---]`

```lua
ratingSummary = C_PlayerInfo.GetPlayerMythicPlusRatingSummary(playerToken)
```

> Returns the players mythic+ rating summary which includes the runs they've completed as well as their current season m+ rating

| Argument | Type | Notes |
|---|---|---|
| `playerToken` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `ratingSummary` | [`MythicPlusRatingSummary`](#mythicplusratingsummary) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetRace

**Versions:** all flavors `[RETM]`

```lua
raceID = C_PlayerInfo.GetRace(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `raceID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.GetSex

**Versions:** all flavors `[RETM]`

```lua
sex = C_PlayerInfo.GetSex(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `sex` | [`UnitSex?`](UnitSexConstants.md#unitsex) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.HasAccountInventoryLock

**Versions:** Retail `[R---]`

```lua
hasAccountInventoryLock = C_PlayerInfo.HasAccountInventoryLock()
```

| Return | Type | Notes |
|---|---|---|
| `hasAccountInventoryLock` | `bool` |  |

### C_PlayerInfo.HasVisibleInvSlot

**Versions:** all flavors `[RETM]`

```lua
isVisible = C_PlayerInfo.HasVisibleInvSlot(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsAccountBankEnabled

**Versions:** Retail `[R---]`

```lua
isAccountBankEnabled = C_PlayerInfo.IsAccountBankEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isAccountBankEnabled` | `bool` |  |

### C_PlayerInfo.IsCharacterBankEnabled

**Versions:** Retail `[R---]`

```lua
isCharacterBankEnabled = C_PlayerInfo.IsCharacterBankEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isCharacterBankEnabled` | `bool` |  |

### C_PlayerInfo.IsConnected

**Versions:** all flavors `[RETM]`

```lua
isConnected = C_PlayerInfo.IsConnected(playerLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `isConnected` | `bool?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsDisplayRaceNative

**Versions:** all flavors `[RETM]`

```lua
isDisplayRaceNative = C_PlayerInfo.IsDisplayRaceNative()
```

| Return | Type | Notes |
|---|---|---|
| `isDisplayRaceNative` | `bool` |  |

### C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer

**Versions:** Retail `[R---]`

```lua
isUnlocked = C_PlayerInfo.IsExpansionLandingPageUnlockedForPlayer(expansionID)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isUnlocked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PlayerInfo.IsMirrorImage

**Versions:** all flavors `[RETM]`

```lua
isMirrorImage = C_PlayerInfo.IsMirrorImage()
```

| Return | Type | Notes |
|---|---|---|
| `isMirrorImage` | `bool` |  |

### C_PlayerInfo.IsPlayerEligibleForNPE

**Versions:** Retail `[R---]`

```lua
isEligible, failureReason = C_PlayerInfo.IsPlayerEligibleForNPE()
```

| Return | Type | Notes |
|---|---|---|
| `isEligible` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.IsPlayerEligibleForNPEv2

**Versions:** Retail `[R---]`

```lua
isEligible, failureReason = C_PlayerInfo.IsPlayerEligibleForNPEv2()
```

| Return | Type | Notes |
|---|---|---|
| `isEligible` | `bool` |  |
| `failureReason` | `string` |  |

### C_PlayerInfo.IsPlayerInChromieTime

**Versions:** Retail `[R---]`

```lua
inChromieTime = C_PlayerInfo.IsPlayerInChromieTime()
```

| Return | Type | Notes |
|---|---|---|
| `inChromieTime` | `bool` |  |

### C_PlayerInfo.IsPlayerInRPE

**Versions:** all flavors `[RETM]`

```lua
isInRPE = C_PlayerInfo.IsPlayerInRPE()
```

| Return | Type | Notes |
|---|---|---|
| `isInRPE` | `bool` |  |

### C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier

**Versions:** Retail `[R---]`

```lua
inTimerunningHeroicWorldTier = C_PlayerInfo.IsPlayerInTimerunningHeroicWorldTier()
```

| Return | Type | Notes |
|---|---|---|
| `inTimerunningHeroicWorldTier` | `bool` |  |

### C_PlayerInfo.IsPlayerNPERestricted

**Versions:** all flavors `[RETM]`

```lua
isRestricted = C_PlayerInfo.IsPlayerNPERestricted()
```

| Return | Type | Notes |
|---|---|---|
| `isRestricted` | `bool` |  |

### C_PlayerInfo.IsReturningCharacter

**Versions:** Retail `[R---]`

```lua
isReturning = C_PlayerInfo.IsReturningCharacter()
```

| Return | Type | Notes |
|---|---|---|
| `isReturning` | `bool` |  |

### C_PlayerInfo.IsSelfFoundActive

**Versions:** all flavors `[RETM]`

```lua
active = C_PlayerInfo.IsSelfFoundActive()
```

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

### C_PlayerInfo.IsTradingPostAvailable

**Versions:** Retail `[R---]`

```lua
isAvailable = C_PlayerInfo.IsTradingPostAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.IsTravelersLogAvailable

**Versions:** Retail `[R---]`

```lua
isAvailable = C_PlayerInfo.IsTravelersLogAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.IsTutorialsTabAvailable

**Versions:** Retail `[R---]`

```lua
isAvailable = C_PlayerInfo.IsTutorialsTabAvailable()
```

| Return | Type | Notes |
|---|---|---|
| `isAvailable` | `bool` |  |

### C_PlayerInfo.IsXPUserDisabled

**Versions:** Era, TBC, MoP `[-ETM]`

```lua
isDisabled = C_PlayerInfo.IsXPUserDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `isDisabled` | `bool` |  |

### C_PlayerInfo.UnitIsSameServer

**Versions:** all flavors `[RETM]`

```lua
unitIsSameServer = C_PlayerInfo.UnitIsSameServer(playerLocation)
```

| Argument | Type | Notes |
|---|---|---|
| `playerLocation` | `PlayerLocation (PlayerLocationMixin)` |  |

| Return | Type | Notes |
|---|---|---|
| `unitIsSameServer` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### MythicPlusRatingMapSummary

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `challengeModeID` | `number` |  |
| `mapScore` | `number` |  |
| `bestRunLevel` | `number` |  |
| `bestRunDurationMS` | `number` |  |
| `finishedSuccess` | `bool` |  |

> Specific information about a completed mythic plus run.
### MythicPlusRatingSummary

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `currentSeasonScore` | `number` |  |
| `runs` | [`MythicPlusRatingMapSummary[]`](#mythicplusratingmapsummary) |  |

> The current season rating and well as a list of completed mythic plus runs.
