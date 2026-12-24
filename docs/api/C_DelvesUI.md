# C_DelvesUI

- **Present in:** Forever, Retail
- **Namespace:** `C_DelvesUI` (functions are called as `C_DelvesUI.Name(...)`)
- **Blizzard system name(s):** DelvesUI
- **Source file(s):** `DelvesUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetActiveDelveTier](#c_delvesuigetactivedelvetier) | ✓ | ✓ | · | · | · |
| [GetActiveTieredEntranceProgress](#c_delvesuigetactivetieredentranceprogress) | · | ✓ | · | · | · |
| [GetCompanionInfoForActivePlayer](#c_delvesuigetcompanioninfoforactiveplayer) | ✓ | ✓ | · | · | · |
| [GetCreatureDisplayInfoForCompanion](#c_delvesuigetcreaturedisplayinfoforcompanion) | ✓ | ✓ | · | · | · |
| [GetCurioLink](#c_delvesuigetcuriolink) | ✓ | ✓ | · | · | · |
| [GetCurioNodeForCompanion](#c_delvesuigetcurionodeforcompanion) | ✓ | ✓ | · | · | · |
| [GetCurioRarityByTraitCondAccountElementID](#c_delvesuigetcurioraritybytraitcondaccountelementid) | ✓ | ✓ | · | · | · |
| [GetCurrentDelvesSeasonNumber](#c_delvesuigetcurrentdelvesseasonnumber) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceBackgroundWidgetSetID](#c_delvesuigetdelveentrancebackgroundwidgetsetid) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceDescriptionString](#c_delvesuigetdelveentrancedescriptionstring) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceHeaderString](#c_delvesuigetdelveentranceheaderstring) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceMapID](#c_delvesuigetdelveentrancemapid) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceTiers](#c_delvesuigetdelveentrancetiers) | ✓ | ✓ | · | · | · |
| [GetDelveEntranceTitleString](#c_delvesuigetdelveentrancetitlestring) | ✓ | ✓ | · | · | · |
| [GetDelvesAffixSpellsForSeason](#c_delvesuigetdelvesaffixspellsforseason) | ✓ | ✓ | · | · | · |
| [GetDelvesFactionForSeason](#c_delvesuigetdelvesfactionforseason) | ✓ | ✓ | · | · | · |
| [GetDelvesMinRequiredLevel](#c_delvesuigetdelvesminrequiredlevel) | ✓ | ✓ | · | · | · |
| [GetFactionForCompanion](#c_delvesuigetfactionforcompanion) | ✓ | ✓ | · | · | · |
| [GetFlavorNodeForCompanion](#c_delvesuigetflavornodeforcompanion) | ✓ | ✓ | · | · | · |
| [GetFlavorNodeNameForCompanion](#c_delvesuigetflavornodenameforcompanion) | ✓ | ✓ | · | · | · |
| [GetLockedTextForCompanion](#c_delvesuigetlockedtextforcompanion) | ✓ | ✓ | · | · | · |
| [GetModelSceneForCompanion](#c_delvesuigetmodelsceneforcompanion) | ✓ | ✓ | · | · | · |
| [GetPlayerCompanionPDEID](#c_delvesuigetplayercompanionpdeid) | ✓ | ✓ | · | · | · |
| [GetRoleNodeForCompanion](#c_delvesuigetrolenodeforcompanion) | ✓ | ✓ | · | · | · |
| [GetRoleSubtreeForCompanion](#c_delvesuigetrolesubtreeforcompanion) | ✓ | ✓ | · | · | · |
| [GetTieredEntranceOptionalAffixTraitTreeID](#c_delvesuigettieredentranceoptionalaffixtraittreeid) | ✓ | ✓ | · | · | · |
| [GetTieredEntrancePDEID](#c_delvesuigettieredentrancepdeid) | ✓ | ✓ | · | · | · |
| [GetTieredEntranceType](#c_delvesuigettieredentrancetype) | ✓ | ✓ | · | · | · |
| [GetTraitTreeForCompanion](#c_delvesuigettraittreeforcompanion) | ✓ | ✓ | · | · | · |
| [GetUnseenCuriosBySlotType](#c_delvesuigetunseencuriosbyslottype) | ✓ | ✓ | · | · | · |
| [GetWorldTierDifficultyForActivePlayer](#c_delvesuigetworldtierdifficultyforactiveplayer) | ✓ | ✓ | · | · | · |
| [HasActiveDelve](#c_delvesuihasactivedelve) | ✓ | ✓ | · | · | · |
| [HasActiveLFGLair](#c_delvesuihasactivelfglair) | ✓ | ✓ | · | · | · |
| [HasActiveLair](#c_delvesuihasactivelair) | ✓ | ✓ | · | · | · |
| [HasActiveTale](#c_delvesuihasactivetale) | · | ✓ | · | · | · |
| [IsDelveEntranceTierEnabled](#c_delvesuiisdelveentrancetierenabled) | ✓ | ✓ | · | · | · |
| [IsEligibleForActiveDelveRewards](#c_delvesuiiseligibleforactivedelverewards) | ✓ | ✓ | · | · | · |
| [IsInLair](#c_delvesuiisinlair) | ✓ | ✓ | · | · | · |
| [IsPartyLeaderInTaleInstance](#c_delvesuiispartyleaderintaleinstance) | · | ✓ | · | · | · |
| [IsTraitTreeForCompanion](#c_delvesuiistraittreeforcompanion) | ✓ | ✓ | · | · | · |
| [RequestClearActiveTale](#c_delvesuirequestclearactivetale) | · | ✓ | · | · | · |
| [RequestPartyEligibilityForDelveTiers](#c_delvesuirequestpartyeligibilityfordelvetiers) | ✓ | ✓ | · | · | · |
| [SaveSeenCuriosBySlotType](#c_delvesuisaveseencuriosbyslottype) | ✓ | ✓ | · | · | · |
| [SelectDelveEntranceTier](#c_delvesuiselectdelveentrancetier) | ✓ | ✓ | · | · | · |

### C_DelvesUI.GetActiveDelveTier

**Versions:** Forever, Retail `[FR---]`

```lua
tierInfo = C_DelvesUI.GetActiveDelveTier()
```

> Returns the entrance tier information for the active Delve (via party data). Assumes only Delves use this type for now.

| Return | Type | Notes |
|---|---|---|
| `tierInfo` | [`TieredEntranceTierInfo`](#tieredentrancetierinfo) |  |

### C_DelvesUI.GetActiveTieredEntranceProgress

**Versions:** Retail `[-R---]`

```lua
progress = C_DelvesUI.GetActiveTieredEntranceProgress()
```

> Returns the configured tracking quest progress for the active tiered entrance.

| Return | Type | Notes |
|---|---|---|
| `progress` | [`TieredEntranceProgressInfo[]`](#tieredentranceprogressinfo) |  |

### C_DelvesUI.GetCompanionInfoForActivePlayer

**Versions:** Forever, Retail `[FR---]`

```lua
playerCompanionInfoID = C_DelvesUI.GetCompanionInfoForActivePlayer()
```

| Return | Type | Notes |
|---|---|---|
| `playerCompanionInfoID` | `number` |  |

### C_DelvesUI.GetCreatureDisplayInfoForCompanion

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
seasonNumber = C_DelvesUI.GetCurrentDelvesSeasonNumber()
```

| Return | Type | Notes |
|---|---|---|
| `seasonNumber` | `number` |  |

### C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID

**Versions:** Forever, Retail `[FR---]`

```lua
backgroundWidgetSetID = C_DelvesUI.GetDelveEntranceBackgroundWidgetSetID()
```

| Return | Type | Notes |
|---|---|---|
| `backgroundWidgetSetID` | `number` |  |

### C_DelvesUI.GetDelveEntranceDescriptionString

**Versions:** Forever, Retail `[FR---]`

```lua
description = C_DelvesUI.GetDelveEntranceDescriptionString()
```

| Return | Type | Notes |
|---|---|---|
| `description` | `string?` |  |

### C_DelvesUI.GetDelveEntranceHeaderString

**Versions:** Forever, Retail `[FR---]`

```lua
header = C_DelvesUI.GetDelveEntranceHeaderString()
```

| Return | Type | Notes |
|---|---|---|
| `header` | `string?` |  |

### C_DelvesUI.GetDelveEntranceMapID

**Versions:** Forever, Retail `[FR---]`

```lua
mapID = C_DelvesUI.GetDelveEntranceMapID()
```

| Return | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

### C_DelvesUI.GetDelveEntranceTiers

**Versions:** Forever, Retail `[FR---]`

```lua
levelInfo = C_DelvesUI.GetDelveEntranceTiers()
```

| Return | Type | Notes |
|---|---|---|
| `levelInfo` | [`TieredEntranceTierInfo[]`](#tieredentrancetierinfo) |  |

### C_DelvesUI.GetDelveEntranceTitleString

**Versions:** Forever, Retail `[FR---]`

```lua
title = C_DelvesUI.GetDelveEntranceTitleString()
```

| Return | Type | Notes |
|---|---|---|
| `title` | `cstring?` |  |

### C_DelvesUI.GetDelvesAffixSpellsForSeason

**Versions:** Forever, Retail `[FR---]`

```lua
affixSpellIDs = C_DelvesUI.GetDelvesAffixSpellsForSeason()
```

| Return | Type | Notes |
|---|---|---|
| `affixSpellIDs` | `number[]` |  |

### C_DelvesUI.GetDelvesFactionForSeason

**Versions:** Forever, Retail `[FR---]`

```lua
factionID = C_DelvesUI.GetDelvesFactionForSeason()
```

| Return | Type | Notes |
|---|---|---|
| `factionID` | `number` |  |

### C_DelvesUI.GetDelvesMinRequiredLevel

**Versions:** Forever, Retail `[FR---]`

```lua
minRequiredLevel = C_DelvesUI.GetDelvesMinRequiredLevel()
```

> Players must be at or above the min level + offset to enter Delves. This function returns that min level.

| Return | Type | Notes |
|---|---|---|
| `minRequiredLevel` | `number?` |  |

### C_DelvesUI.GetFactionForCompanion

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
treeID = C_DelvesUI.GetTieredEntranceOptionalAffixTraitTreeID()
```

| Return | Type | Notes |
|---|---|---|
| `treeID` | `number?` |  |

### C_DelvesUI.GetTieredEntrancePDEID

**Versions:** Forever, Retail `[FR---]`

```lua
pdeID = C_DelvesUI.GetTieredEntrancePDEID()
```

| Return | Type | Notes |
|---|---|---|
| `pdeID` | `number` |  |

### C_DelvesUI.GetTieredEntranceType

**Versions:** Forever, Retail `[FR---]`

```lua
entranceType = C_DelvesUI.GetTieredEntranceType()
```

| Return | Type | Notes |
|---|---|---|
| `entranceType` | [`TieredEntranceType`](DelvesConstants.md#tieredentrancetype) |  |

### C_DelvesUI.GetTraitTreeForCompanion

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
difficulty = C_DelvesUI.GetWorldTierDifficultyForActivePlayer()
```

| Return | Type | Notes |
|---|---|---|
| `difficulty` | [`WorldTierDifficulty`](DelvesConstants.md#worldtierdifficulty) |  |

### C_DelvesUI.HasActiveDelve

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_DelvesUI.HasActiveDelve()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLFGLair

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_DelvesUI.HasActiveLFGLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveLair

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_DelvesUI.HasActiveLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.HasActiveTale

**Versions:** Retail `[-R---]`

```lua
result = C_DelvesUI.HasActiveTale()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsDelveEntranceTierEnabled

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
result = C_DelvesUI.IsInLair()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsPartyLeaderInTaleInstance

**Versions:** Retail `[-R---]`

```lua
result = C_DelvesUI.IsPartyLeaderInTaleInstance()
```

> Gets whether or not the party leader is currently in a tale instance/map.

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### C_DelvesUI.IsTraitTreeForCompanion

**Versions:** Forever, Retail `[FR---]`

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

### C_DelvesUI.RequestClearActiveTale

**Versions:** Retail `[-R---]`

```lua
C_DelvesUI.RequestClearActiveTale()
```

### C_DelvesUI.RequestPartyEligibilityForDelveTiers

**Versions:** Forever, Retail `[FR---]`

```lua
C_DelvesUI.RequestPartyEligibilityForDelveTiers(mapID)
```

> Queries private party members to see what level they have unlocked for the Delve. Ineligible members are added to the tooltip of dropdown entries.

| Argument | Type | Notes |
|---|---|---|
| `mapID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SaveSeenCuriosBySlotType

**Versions:** Forever, Retail `[FR---]`

```lua
C_DelvesUI.SaveSeenCuriosBySlotType(slotType, ownedCurioNodeIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `slotType` | [`CompanionConfigSlotTypes`](DelvesConstants.md#companionconfigslottypes) |  |
| `ownedCurioNodeIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_DelvesUI.SelectDelveEntranceTier

**Versions:** Forever, Retail `[FR---]`

```lua
C_DelvesUI.SelectDelveEntranceTier(tier)
```

| Argument | Type | Notes |
|---|---|---|
| `tier` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ACTIVE_DELVE_DATA_UPDATE](#active_delve_data_update) | ✓ | ✓ | · | · | · |
| [DELVES_ACCOUNT_DATA_ELEMENT_CHANGED](#delves_account_data_element_changed) | ✓ | ✓ | · | · | · |
| [DELVE_ASSIST_ACTION](#delve_assist_action) | ✓ | ✓ | · | · | · |
| [PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED](#party_eligibility_for_delve_tiers_changed) | ✓ | ✓ | · | · | · |
| [SHOW_DELVES_COMPANION_CONFIGURATION_UI](#show_delves_companion_configuration_ui) | ✓ | ✓ | · | · | · |
| [TALE_RUN_CLEAR_RESULT](#tale_run_clear_result) | · | ✓ | · | · | · |
| [WALK_IN_DATA_UPDATE](#walk_in_data_update) | ✓ | ✓ | · | · | · |

### ACTIVE_DELVE_DATA_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

> Signaled when SpellScript calls change the data for players/parties owning a delve or when the delve is shut down.
Flags: `SynchronousEvent`

### DELVES_ACCOUNT_DATA_ELEMENT_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

> Signaled when player account data element(s) have changed. This drives curio ranks, and the UI should update when this is sent.
Flags: `SynchronousEvent`

### DELVE_ASSIST_ACTION

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `data` | [`DelveAssistActionData`](DelvesConstants.md#delveassistactiondata) |  |

> Signaled when an assist action occurs in a delve.
Flags: `SynchronousEvent`

### PARTY_ELIGIBILITY_FOR_DELVE_TIERS_CHANGED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `maxEligibleLevel` | `number` |  |

> Signaled when responses come in from RequestPartyEligibilityForDelveTiers.
Flags: `SynchronousEvent`

### SHOW_DELVES_COMPANION_CONFIGURATION_UI

**Versions:** Forever, Retail `[FR---]`

No payload.

> Signaled when SpellScript indicates that a curio has been learned or upgraded. Will show the companion config UI.
Flags: `SynchronousEvent`

### TALE_RUN_CLEAR_RESULT

**Versions:** Retail `[-R---]`

| Payload | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

> Signaled when a request to clear (abandon) the player's active Tale run completes.
Flags: `SynchronousEvent`

### WALK_IN_DATA_UPDATE

**Versions:** Forever, Retail `[FR---]`

No payload.

> Signaled when the player or a private party member join a new walk-in instance or when the instance is shut down.
Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CompanionRoleType

Lua: `Enum.CompanionRoleType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Dps` | 0 |
| `Heal` | 1 |
| `Tank` | 2 |

### CurioType

Lua: `Enum.CurioType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Combat` | 0 |
| `Utility` | 1 |

### TieredEntranceProgressInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `description` | `string` |  |
| `completed` | `bool` |  |

### TieredEntranceRewardInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `quantity` | `number` |  |
| `rewardType` | [`TieredEntranceRewardType`](#tieredentrancerewardtype) |  |
| `context` | `ItemCreationContext` |  |

### TieredEntranceRewardType

Lua: `Enum.TieredEntranceRewardType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Item` | 0 |
| `Currency` | 1 |

### TieredEntranceTierInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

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
