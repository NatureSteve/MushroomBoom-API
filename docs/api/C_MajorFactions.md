# C_MajorFactions

- **Present in:** Retail
- **Namespace:** `C_MajorFactions` (functions are called as `C_MajorFactions.Name(...)`)
- **Blizzard system name(s):** MajorFactionsUI
- **Source file(s):** `MajorFactionsDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetCurrentRenownLevel](#c_majorfactionsgetcurrentrenownlevel) | ✓ | · | · | · |
| [GetMajorFactionData](#c_majorfactionsgetmajorfactiondata) | ✓ | · | · | · |
| [GetMajorFactionIDs](#c_majorfactionsgetmajorfactionids) | ✓ | · | · | · |
| [GetMajorFactionRenownInfo](#c_majorfactionsgetmajorfactionrenowninfo) | ✓ | · | · | · |
| [GetRenownLevels](#c_majorfactionsgetrenownlevels) | ✓ | · | · | · |
| [GetRenownNPCFactionID](#c_majorfactionsgetrenownnpcfactionid) | ✓ | · | · | · |
| [GetRenownRewardsForLevel](#c_majorfactionsgetrenownrewardsforlevel) | ✓ | · | · | · |
| [HasMaximumRenown](#c_majorfactionshasmaximumrenown) | ✓ | · | · | · |
| [IsMajorFactionHiddenFromExpansionPage](#c_majorfactionsismajorfactionhiddenfromexpansionpage) | ✓ | · | · | · |
| [IsWeeklyRenownCapped](#c_majorfactionsisweeklyrenowncapped) | ✓ | · | · | · |
| [ShouldDisplayMajorFactionAsJourney](#c_majorfactionsshoulddisplaymajorfactionasjourney) | ✓ | · | · | · |
| [ShouldUseJourneyRewardTrack](#c_majorfactionsshouldusejourneyrewardtrack) | ✓ | · | · | · |

### C_MajorFactions.GetCurrentRenownLevel

**Versions:** Retail `[R---]`

```lua
level = C_MajorFactions.GetCurrentRenownLevel(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `level` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionData

**Versions:** Retail `[R---]`

```lua
data = C_MajorFactions.GetMajorFactionData(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`MajorFactionData?`](#majorfactiondata) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionIDs

**Versions:** Retail `[R---]`

```lua
majorFactionIDs = C_MajorFactions.GetMajorFactionIDs(expansionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `expansionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `majorFactionIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetMajorFactionRenownInfo

**Versions:** Retail `[R---]`

```lua
data = C_MajorFactions.GetMajorFactionRenownInfo(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `data` | [`MajorFactionRenownInfo?`](#majorfactionrenowninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetRenownLevels

**Versions:** Retail `[R---]`

```lua
levels = C_MajorFactions.GetRenownLevels(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `levels` | [`MajorFactionRenownLevelInfo[]`](#majorfactionrenownlevelinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.GetRenownNPCFactionID

**Versions:** Retail `[R---]`

```lua
renownNPCFactionID = C_MajorFactions.GetRenownNPCFactionID()
```

| Return | Type | Notes |
|---|---|---|
| `renownNPCFactionID` | `number` |  |

### C_MajorFactions.GetRenownRewardsForLevel

**Versions:** Retail `[R---]`

```lua
rewards = C_MajorFactions.GetRenownRewardsForLevel(majorFactionID, renownLevel)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |
| `renownLevel` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rewards` | [`MajorFactionRenownRewardInfo[]`](#majorfactionrenownrewardinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.HasMaximumRenown

**Versions:** Retail `[R---]`

```lua
hasMaxRenown = C_MajorFactions.HasMaximumRenown(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasMaxRenown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.IsMajorFactionHiddenFromExpansionPage

**Versions:** Retail `[R---]`

```lua
isHidden = C_MajorFactions.IsMajorFactionHiddenFromExpansionPage(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isHidden` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.IsWeeklyRenownCapped

**Versions:** Retail `[R---]`

```lua
isWeeklyCapped = C_MajorFactions.IsWeeklyRenownCapped(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isWeeklyCapped` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.ShouldDisplayMajorFactionAsJourney

**Versions:** Retail `[R---]`

```lua
shouldDisplayMajorFactionAsJourney = C_MajorFactions.ShouldDisplayMajorFactionAsJourney(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldDisplayMajorFactionAsJourney` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MajorFactions.ShouldUseJourneyRewardTrack

**Versions:** Retail `[R---]`

```lua
shouldUseJourneyRewardTrack = C_MajorFactions.ShouldUseJourneyRewardTrack(majorFactionID)
```

| Argument | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldUseJourneyRewardTrack` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [MAJOR_FACTION_INTERACTION_ENDED](#major_faction_interaction_ended) | ✓ | · | · | · |
| [MAJOR_FACTION_INTERACTION_STARTED](#major_faction_interaction_started) | ✓ | · | · | · |
| [MAJOR_FACTION_RENOWN_LEVEL_CHANGED](#major_faction_renown_level_changed) | ✓ | · | · | · |
| [MAJOR_FACTION_UNLOCKED](#major_faction_unlocked) | ✓ | · | · | · |

### MAJOR_FACTION_INTERACTION_ENDED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### MAJOR_FACTION_INTERACTION_STARTED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### MAJOR_FACTION_RENOWN_LEVEL_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |
| `newRenownLevel` | `number` |  |
| `oldRenownLevel` | `number` |  |

Flags: `SynchronousEvent`

### MAJOR_FACTION_UNLOCKED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `majorFactionID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MajorFactionData

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `description` | `cstring` |  |
| `highlights` | [`RenownHighlightInfo[]`](#renownhighlightinfo) |  |
| `factionID` | `number` |  |
| `expansionID` | `number` |  |
| `bountySetID` | `number` |  |
| `isUnlocked` | `bool` |  |
| `useJourneyUnlockToast` | `bool` |  |
| `unlockDescription` | `cstring?` |  |
| `uiPriority` | `number` |  |
| `renownLevel` | `number` |  |
| `maxLevel` | `number` |  |
| `renownReputationEarned` | `number` |  |
| `renownLevelThreshold` | `number` |  |
| `textureKit` | `textureKit` |  |
| `celebrationSoundKit` | `number` |  |
| `renownFanfareSoundKitID` | `number` |  |
| `factionFontColor` | [`DBColorExport?`](UIColorShared.md#dbcolorexport) |  |
| `renownTrackLevelEffectID` | `number?` |  |
| `playerCompanionID` | `number?` |  |

### MajorFactionRenownInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `renownLevel` | `number` |  |
| `renownReputationEarned` | `number` |  |
| `renownLevelThreshold` | `number` |  |

### MajorFactionRenownLevelInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |
| `level` | `number` |  |
| `locked` | `bool` |  |
| `isMilestone` | `bool` |  |
| `isCapstone` | `bool` |  |

### MajorFactionRenownRewardInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `renownRewardID` | `number` |  |
| `uiOrder` | `number` |  |
| `isAccountUnlock` | `bool` |  |
| `itemID` | `number?` |  |
| `spellID` | `number?` |  |
| `mountID` | `number?` |  |
| `transmogID` | `number?` |  |
| `transmogSetID` | `number?` |  |
| `titleMaskID` | `number?` |  |
| `transmogIllusionSourceID` | `number?` |  |
| `icon` | `fileID?` |  |
| `name` | `cstring?` |  |
| `description` | `cstring?` |  |
| `toastDescription` | `cstring?` |  |
| `rewardType` | `number?` |  |
| `isCollected` | `bool?` |  |

### RenownHighlightInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `title` | `cstring` |  |
| `description` | `cstring` |  |
| `level` | `number` |  |
