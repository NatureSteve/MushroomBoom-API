# C_DelvesUI

- **Present in:** Retail
- **Namespace:** `C_DelvesUI` (functions are called as `C_DelvesUI.Name(...)`)
- **Blizzard system name(s):** DelvesUI
- **Source file(s):** `DelvesUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetActiveDelveTier](#c_delvesuigetactivedelvetier) | ✓ | · | · | · |
| [GetCompanionInfoForActivePlayer](#c_delvesuigetcompanioninfoforactiveplayer) | ✓ | · | · | · |
| [GetCreatureDisplayInfoForCompanion](#c_delvesuigetcreaturedisplayinfoforcompanion) | ✓ | · | · | · |
| [GetCurioLink](#c_delvesuigetcuriolink) | ✓ | · | · | · |
| [GetCurioNodeForCompanion](#c_delvesuigetcurionodeforcompanion) | ✓ | · | · | · |
| [GetCurioRarityByTraitCondAccountElementID](#c_delvesuigetcurioraritybytraitcondaccountelementid) | ✓ | · | · | · |
| [GetCurrentDelvesSeasonNumber](#c_delvesuigetcurrentdelvesseasonnumber) | ✓ | · | · | · |
| [GetDelveEntranceBackgroundWidgetSetID](#c_delvesuigetdelveentrancebackgroundwidgetsetid) | ✓ | · | · | · |
| [GetDelveEntranceDescriptionString](#c_delvesuigetdelveentrancedescriptionstring) | ✓ | · | · | · |
| [GetDelveEntranceHeaderString](#c_delvesuigetdelveentranceheaderstring) | ✓ | · | · | · |
| [GetDelveEntranceMapID](#c_delvesuigetdelveentrancemapid) | ✓ | · | · | · |
| [GetDelveEntranceTiers](#c_delvesuigetdelveentrancetiers) | ✓ | · | · | · |
| [GetDelveEntranceTitleString](#c_delvesuigetdelveentrancetitlestring) | ✓ | · | · | · |
| [GetDelvesAffixSpellsForSeason](#c_delvesuigetdelvesaffixspellsforseason) | ✓ | · | · | · |
| [GetDelvesFactionForSeason](#c_delvesuigetdelvesfactionforseason) | ✓ | · | · | · |
| [GetDelvesMinRequiredLevel](#c_delvesuigetdelvesminrequiredlevel) | ✓ | · | · | · |
| [GetFactionForCompanion](#c_delvesuigetfactionforcompanion) | ✓ | · | · | · |
| [GetFlavorNodeForCompanion](#c_delvesuigetflavornodeforcompanion) | ✓ | · | · | · |
| [GetFlavorNodeNameForCompanion](#c_delvesuigetflavornodenameforcompanion) | ✓ | · | · | · |
| [GetLockedTextForCompanion](#c_delvesuigetlockedtextforcompanion) | ✓ | · | · | · |
| [GetModelSceneForCompanion](#c_delvesuigetmodelsceneforcompanion) | ✓ | · | · | · |
| [GetPlayerCompanionPDEID](#c_delvesuigetplayercompanionpdeid) | ✓ | · | · | · |
| [GetRoleNodeForCompanion](#c_delvesuigetrolenodeforcompanion) | ✓ | · | · | · |
| [GetRoleSubtreeForCompanion](#c_delvesuigetrolesubtreeforcompanion) | ✓ | · | · | · |
| [GetTieredEntranceOptionalAffixTraitTreeID](#c_delvesuigettieredentranceoptionalaffixtraittreeid) | ✓ | · | · | · |
| [GetTieredEntrancePDEID](#c_delvesuigettieredentrancepdeid) | ✓ | · | · | · |
| [GetTieredEntranceType](#c_delvesuigettieredentrancetype) | ✓ | · | · | · |
| [GetTraitTreeForCompanion](#c_delvesuigettraittreeforcompanion) | ✓ | · | · | · |
| [GetUnseenCuriosBySlotType](#c_delvesuigetunseencuriosbyslottype) | ✓ | · | · | · |
| [GetWorldTierDifficultyForActivePlayer](#c_delvesuigetworldtierdifficultyforactiveplayer) | ✓ | · | · | · |
| [HasActiveDelve](#c_delvesuihasactivedelve) | ✓ | · | · | · |
| [HasActiveLFGLair](#c_delvesuihasactivelfglair) | ✓ | · | · | · |
| [HasActiveLair](#c_delvesuihasactivelair) | ✓ | · | · | · |
| [IsDelveEntranceTierEnabled](#c_delvesuiisdelveentrancetierenabled) | ✓ | · | · | · |
| [IsEligibleForActiveDelveRewards](#c_delvesuiiseligibleforactivedelverewards) | ✓ | · | · | · |
| [IsInLair](#c_delvesuiisinlair) | ✓ | · | · | · |
| [IsTraitTreeForCompanion](#c_delvesuiistraittreeforcompanion) | ✓ | · | · | · |
| [RequestPartyEligibilityForDelveTiers](#c_delvesuirequestpartyeligibilityfordelvetiers) | ✓ | · | · | · |
| [SaveSeenCuriosBySlotType](#c_delvesuisaveseencuriosbyslottype) | ✓ | · | · | · |
| [SelectDelveEntranceTier](#c_delvesuiselectdelveentrancetier) | ✓ | · | · | · |

### C_DelvesUI.GetActiveDelveTier

**Versions:** Retail `[R---]`

```lua
tierInfo = C_DelvesUI.GetActiveDelveTier()
```

> Returns the entrance tier information for the active Delve (via party data). Assumes only Delves use this type for now.

| Return | Type | Notes |
|---|---|---|
| `tierInfo` | [`TieredEntranceTierInfo`](#tieredentrancetierinfo) |  |

### C_DelvesUI.GetCompanionInfoForActivePlayer

**Versions:** Retail `[R---]`

```lua
playerCompanionInfoID = C_DelvesUI.GetCompanionInfoForActivePlayer()
```

| Return | Type | Notes |
|---|---|---|
| `playerCompanionInfoID` | `number` |  |

### C_DelvesUI.GetCreatureDisplayInfoForCompanion

**Versions:** Retail `[R---]`

```lua
creatureDisplayInfoID = C_DelvesUI.GetCreatureDisplayInfoForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `creatureDisplayInfoID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurioLink

**Versions:** Retail `[R---]`

```lua
curioLink = C_DelvesUI.GetCurioLink(spellID, rarity)
```

> Given the spell ID for an owned curio and its rarity, return a spell link style hyperlink for the curio spell, since they aren't items when learned

| Argument | Type | Notes |
|---|---|---|
| `spellID` | `SpellIdentifier` |  |
| `rarity` | [`CurioRarity`](DelvesConstants.md#curiorarity) | NeverSecret |

| Return | Type | Notes |
|---|---|---|
| `curioLink` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenTainted`

### C_DelvesUI.GetCurioNodeForCompanion

**Versions:** Retail `[R---]`

```lua
nodeID = C_DelvesUI.GetCurioNodeForCompanion(curioType, companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `curioType` | [`CurioType`](#curiotype) |  |
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurioRarityByTraitCondAccountElementID

**Versions:** Retail `[R---]`

```lua
rarity = C_DelvesUI.GetCurioRarityByTraitCondAccountElementID(traitCondAccountElementID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitCondAccountElementID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `rarity` | [`CurioRarity`](DelvesConstants.md#curiorarity) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetCurrentDelvesSeasonNumber

**Versions:** Retail `[R---]`

```lua
seasonNumber = C_DelvesUI.GetCurrentDelvesSeasonNumber()
```

| Return | Type | Notes |
|---|---|---|
| `seasonNumber` | `number` |  |

### C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID

**Versions:** Retail `[R---]`

```lua
backgroundWidgetSetID = C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `backgroundWidgetSetID` | `number` |  |

### C_DelvesUI.GetDelveEntranceDescriptionString

**Versions:** Retail `[R---]`

```lua
description = C_DelvesUI.GetDelveEntranceDescriptionString()
```

| Return | Type | Notes |
|---|---|---|
| `description` | `string?` |  |

### C_DelvesUI.GetDelveEntranceHeaderString

**Versions:** Retail `[R---]`

```lua
header = C_DelvesUI.GetDelveEntranceHeaderString()
```

| Return | Type | Notes |
|---|---|---|
| `header` | `string?` |  |

### C_DelvesUI.GetDelveEntranceMapID

**Versions:** Retail `[R---]`

```lua
mapID = C_DelvesUI.GetDelveEntranceMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_DelvesUI.GetDelveEntranceTiers

**Versions:** Retail `[R---]`

```lua
levelInfo = C_DelvesUI.GetDelveEntranceTiers()
```

| Return | Type | Notes |
|---|---|---|
| `levelInfo` | [`TieredEntranceTierInfo[]`](#tieredentrancetierinfo) |  |

### C_DelvesUI.GetDelveEntranceTitleString

**Versions:** Retail `[R---]`

```lua
title = C_DelvesUI.GetDelveEntranceTitleString()
```

| Return | Type | Notes |
|---|---|---|
| `title` | `cstring?` |  |

### C_DelvesUI.GetDelvesAffixSpellsForSeason

**Versions:** Retail `[R---]`

```lua
affixSpellIDs = C_DelvesUI.GetDelvesAffixSpellsForSeason()
```

| Return | Type | Notes |
|---|---|---|
| `affixSpellIDs` | `number[]` |  |

### C_DelvesUI.GetDelvesFactionForSeason

**Versions:** Retail `[R---]`

```lua
factionID = C_DelvesUI.GetDelvesFactionForSeason()
```

| Return | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

### C_DelvesUI.GetDelvesMinRequiredLevel

**Versions:** Retail `[R---]`

```lua
minRequiredLevel = C_DelvesUI.GetDelvesMinRequiredLevel()
```

> Players must be at or above the min level + offset to enter Delves. This function returns that min level.

| Return | Type | Notes |
|---|---|---|
| `minRequiredLevel` | `number?` |  |

### C_DelvesUI.GetFactionForCompanion

**Versions:** Retail `[R---]`

```lua
factionID = C_DelvesUI.GetFactionForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetFlavorNodeForCompanion

**Versions:** Retail `[R---]`

```lua
nodeID = C_DelvesUI.GetFlavorNodeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetFlavorNodeNameForCompanion

**Versions:** Retail `[R---]`

```lua
name = C_DelvesUI.GetFlavorNodeNameForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetLockedTextForCompanion

**Versions:** Retail `[R---]`

```lua
text = C_DelvesUI.GetLockedTextForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `text` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetModelSceneForCompanion

**Versions:** Retail `[R---]`

```lua
modelSceneID = C_DelvesUI.GetModelSceneForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `modelSceneID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetPlayerCompanionPDEID

**Versions:** Retail `[R---]`

```lua
pdeID = C_DelvesUI.GetPlayerCompanionPDEID(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `pdeID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetRoleNodeForCompanion

**Versions:** Retail `[R---]`

```lua
nodeID = C_DelvesUI.GetRoleNodeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `nodeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetRoleSubtreeForCompanion

**Versions:** Retail `[R---]`

```lua
subTreeID = C_DelvesUI.GetRoleSubtreeForCompanion(roleType, companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `roleType` | [`CompanionRoleType`](#companionroletype) |  |
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `subTreeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID

**Versions:** Retail `[R---]`

```lua
treeID = C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `treeID` | `number?` |  |

### C_DelvesUI.GetTieredEntrancePDEID

**Versions:** Retail `[R---]`

```lua
pdeID = C_DelvesUI.GetTieredEntrancePDEID()
```

| Return | Type | Notes |
|---|---|---|
| `pdeID` | `number` |  |

### C_DelvesUI.GetTieredEntranceType

**Versions:** Retail `[R---]`

```lua
entranceType = C_DelvesUI.GetTieredEntranceType()
```

| Return | Type | Notes |
|---|---|---|
| `entranceType` | [`TieredEntranceType`](DelvesConstants.md#tieredentrancetype) |  |

### C_DelvesUI.GetTraitTreeForCompanion

**Versions:** Retail `[R---]`

```lua
treeID = C_DelvesUI.GetTraitTreeForCompanion(companionID?)
```

| Argument | Type | Notes |
|---|---|---|
| `companionID` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `treeID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetUnseenCuriosBySlotType

**Versions:** Retail `[R---]`

```lua
unseenCurioNodeIDs = C_DelvesUI.GetUnseenCuriosBySlotType(slotType, ownedCurioNodeIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `slotType` | [`CompanionConfigSlotTypes`](DelvesConstants.md#companionconfigslottypes) |  |
| `ownedCurioNodeIDs` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `unseenCurioNodeIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.GetWorldTierDifficultyForActivePlayer

**Versions:** Retail `[R---]`

```lua
difficulty = C_DelvesUI.GetWorldTierDifficultyForActivePlayer()
```

| Return | Type | Notes |
|---|---|---|
| `difficulty` | [`WorldTierDifficulty`](DelvesConstants.md#worldtierdifficulty) |  |

### C_DelvesUI.HasActiveDelve

**Versions:** Retail `[R---]`

```lua
result = C_DelvesUI.HasActiveDelve()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLFGLair

**Versions:** Retail `[R---]`

```lua
result = C_DelvesUI.HasActiveLFGLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLair

**Versions:** Retail `[R---]`

```lua
result = C_DelvesUI.HasActiveLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsDelveEntranceTierEnabled

**Versions:** Retail `[R---]`

```lua
isEnabled, failureReason = C_DelvesUI.IsDelveEntranceTierEnabled(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isEnabled` | `bool` |  |
| `failureReason` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.IsEligibleForActiveDelveRewards

**Versions:** Retail `[R---]`

```lua
result = C_DelvesUI.IsEligibleForActiveDelveRewards(unit)
```

| Argument | Type | Notes |
|---|---|---|
| `unit` | `UnitToken` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.IsInLair

**Versions:** Retail `[R---]`

```lua
result = C_DelvesUI.IsInLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsTraitTreeForCompanion

**Versions:** Retail `[R---]`

```lua
isForCompanion = C_DelvesUI.IsTraitTreeForCompanion(traitTreeID)
```

| Argument | Type | Notes |
|---|---|---|
| `traitTreeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isForCompanion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.RequestPartyEligibilityForDelveTiers

**Versions:** Retail `[R---]`

```lua
C_DelvesUI.RequestPartyEligibilityForDelveTiers(mapID)
```

> Queries private party members to see what level they have unlocked for the Delve. Ineligible members are added to the tooltip of dropdown entries.

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SaveSeenCuriosBySlotType

**Versions:** Retail `[R---]`

```lua
C_DelvesUI.SaveSeenCuriosBySlotType(slotType, ownedCurioNodeIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `slotType` | [`CompanionConfigSlotTypes`](DelvesConstants.md#companionconfigslottypes) |  |
| `ownedCurioNodeIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SelectDelveEntranceTier

**Versions:** Retail `[R---]`

```lua
C_DelvesUI.SelectDelveEntranceTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ACTIVE_DELVE_DATA_UPDATE](#active_delve_data_update) | ✓ | · | · | · |
| [DELVES_ACCOUNT_DATA_ELEMENT_CHANGED](#delves_account_data_element_changed) | ✓ | · | · | · |
| [DELVE_ASSIST_ACTION](#delve_assist_action) | ✓ | · | · | · |
| [PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED](#party_eligibility_for_delve_tiers_changed) | ✓ | · | · | · |
| [SHOW_DELVES_COMPANION_CONFIGURATION_UI](#show_delves_companion_configuration_ui) | ✓ | · | · | · |
| [WALK_IN_DATA_UPDATE](#walk_in_data_update) | ✓ | · | · | · |

### ACTIVE_DELVE_DATA_UPDATE

**Versions:** Retail `[R---]`

No payload.

> Signaled when SpellScript calls change the data for players/parties owning a delve or when the delve is shut down.
Flags: `SynchronousEvent`

### DELVES_ACCOUNT_DATA_ELEMENT_CHANGED

**Versions:** Retail `[R---]`

No payload.

> Signaled when player account data element(s) have changed. This drives curio ranks, and the UI should update when this is sent.
Flags: `SynchronousEvent`

### DELVE_ASSIST_ACTION

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`DelveAssistActionData`](DelvesConstants.md#delveassistactiondata) |  |

> Signaled when an assist action occurs in a delve.
Flags: `SynchronousEvent`

### PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `maxEligibleLevel` | `number` |  |

> Signaled when responses come in from RequestPartyEligibilityForDelveTiers.
Flags: `SynchronousEvent`

### SHOW_DELVES_COMPANION_CONFIGURATION_UI

**Versions:** Retail `[R---]`

No payload.

> Signaled when SpellScript indicates that a curio has been learned or upgraded. Will show the companion config UI.
Flags: `SynchronousEvent`

### WALK_IN_DATA_UPDATE

**Versions:** Retail `[R---]`

No payload.

> Signaled when the player or a private party member join a new walk-in instance or when the instance is shut down.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CompanionRoleType

Lua: `Enum.CompanionRoleType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Dps` | 0 |
| `Heal` | 1 |
| `Tank` | 2 |

### CurioType

Lua: `Enum.CurioType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Combat` | 0 |
| `Utility` | 1 |

### TieredEntranceRewardInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |
| `rewardType` | [`TieredEntranceRewardType`](#tieredentrancerewardtype) |  |
| `context` | `ItemCreationContext` |  |

### TieredEntranceRewardType

Lua: `Enum.TieredEntranceRewardType`

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `Item` | 0 |
| `Currency` | 1 |

### TieredEntranceTierInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `tier` | `number` |  |
| `suggestedILvl` | `number` |  |
| `overrideTooltipSpellID` | `number` |  |
| `unlocked` | `bool` |  |
| `tierDescription` | `string` |  |
| `rewards` | [`TieredEntranceRewardInfo[]`](#tieredentrancerewardinfo) |  |
| `modifierUIWidgetSetID` | `number` |  |
| `lockedReason` | `string?` |  |
| `queueAsLFG` | `bool` |  |
| `difficultyID` | `number` |  |
