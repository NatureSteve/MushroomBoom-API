# C_TransmogSets

- **Present in:** all flavors
- **Namespace:** `C_TransmogSets` (functions are called as `C_TransmogSets.Name(...)`)
- **Blizzard system name(s):** TransmogrifySets
- **Source file(s):** `TransmogSetsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearLatestSource](#c_transmogsetsclearlatestsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearNewSource](#c_transmogsetsclearnewsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearSetNewSourcesForSlot](#c_transmogsetsclearsetnewsourcesforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllSets](#c_transmogsetsgetallsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllSourceIDs](#c_transmogsetsgetallsourceids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableSets](#c_transmogsetsgetavailablesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseSetID](#c_transmogsetsgetbasesetid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseSets](#c_transmogsetsgetbasesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBaseSetsFilter](#c_transmogsetsgetbasesetsfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCameraIDs](#c_transmogsetsgetcameraids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredBaseSetsCounts](#c_transmogsetsgetfilteredbasesetscounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFullBaseSetsCounts](#c_transmogsetsgetfullbasesetscounts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIsFavorite](#c_transmogsetsgetisfavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLatestSource](#c_transmogsetsgetlatestsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetInfo](#c_transmogsetsgetsetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetNewSources](#c_transmogsetsgetsetnewsources) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetPrimaryAppearances](#c_transmogsetsgetsetprimaryappearances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetsContainingSourceID](#c_transmogsetsgetsetscontainingsourceid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSetsFilter](#c_transmogsetsgetsetsfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceIDsForSlot](#c_transmogsetsgetsourceidsforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourcesForSlot](#c_transmogsetsgetsourcesforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetTransmogSetsClassFilter](#c_transmogsetsgettransmogsetsclassfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUsableSets](#c_transmogsetsgetusablesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValidBaseSetsCountsForCharacter](#c_transmogsetsgetvalidbasesetscountsforcharacter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValidClassForSet](#c_transmogsetsgetvalidclassforset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVariantSets](#c_transmogsetsgetvariantsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnyValidSets](#c_transmogsetshasanyvalidsets) | ✓ | ✓ | · | · | · |
| [HasAvailableSets](#c_transmogsetshasavailablesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasUsableSets](#c_transmogsetshasusablesets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsBaseSetCollected](#c_transmogsetsisbasesetcollected) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNewSource](#c_transmogsetsisnewsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSetVisible](#c_transmogsetsissetvisible) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingDefaultBaseSetsFilters](#c_transmogsetsisusingdefaultbasesetsfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingDefaultSetsFilters](#c_transmogsetsisusingdefaultsetsfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetBaseSetsFilter](#c_transmogsetssetbasesetsfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultBaseSetsFilters](#c_transmogsetssetdefaultbasesetsfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultSetsFilters](#c_transmogsetssetdefaultsetsfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHasNewSources](#c_transmogsetssethasnewsources) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetHasNewSourcesForSlot](#c_transmogsetssethasnewsourcesforslot) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIsFavorite](#c_transmogsetssetisfavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSetsFilter](#c_transmogsetssetsetsfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTransmogSetsClassFilter](#c_transmogsetssettransmogsetsclassfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TransmogSets.ClearLatestSource

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.ClearLatestSource()
```

### C_TransmogSets.ClearNewSource

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.ClearNewSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.ClearSetNewSourcesForSlot

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.ClearSetNewSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetAllSets

**Versions:** all flavors `[FRETM]`

```lua
sets = C_TransmogSets.GetAllSets()
```

| Return | Type | Notes |
|---|---|---|
| `sets` | [`TransmogSetInfo[]`](#transmogsetinfo) |  |

### C_TransmogSets.GetAllSourceIDs

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogSets.GetAllSourceIDs(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetAvailableSets

**Versions:** all flavors `[FRETM]`

```lua
sets = C_TransmogSets.GetAvailableSets()
```

| Return | Type | Notes |
|---|---|---|
| `sets` | [`TransmogSetInfo[]`](#transmogsetinfo) |  |

### C_TransmogSets.GetBaseSetID

**Versions:** all flavors `[FRETM]`

```lua
baseTransmogSetID = C_TransmogSets.GetBaseSetID(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `baseTransmogSetID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetBaseSets

**Versions:** all flavors `[FRETM]`

```lua
sets = C_TransmogSets.GetBaseSets()
```

| Return | Type | Notes |
|---|---|---|
| `sets` | [`TransmogSetInfo[]`](#transmogsetinfo) |  |

### C_TransmogSets.GetBaseSetsFilter

**Versions:** all flavors `[FRETM]`

```lua
isChecked = C_TransmogSets.GetBaseSetsFilter(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetCameraIDs

**Versions:** all flavors `[FRETM]`

```lua
detailsCameraID, vendorCameraID = C_TransmogSets.GetCameraIDs()
```

| Return | Type | Notes |
|---|---|---|
| `detailsCameraID` | `number?` |  |
| `vendorCameraID` | `number?` |  |

### C_TransmogSets.GetFilteredBaseSetsCounts

**Versions:** all flavors `[FRETM]`

```lua
numCollected, numTotal = C_TransmogSets.GetFilteredBaseSetsCounts()
```

| Return | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetFullBaseSetsCounts

**Versions:** all flavors `[FRETM]`

```lua
numCollected, numTotal = C_TransmogSets.GetFullBaseSetsCounts()
```

| Return | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetIsFavorite

**Versions:** all flavors `[FRETM]`

```lua
isFavorite, isGroupFavorite = C_TransmogSets.GetIsFavorite(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |
| `isGroupFavorite` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetLatestSource

**Versions:** all flavors `[FRETM]`

```lua
sourceID = C_TransmogSets.GetLatestSource()
```

| Return | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

### C_TransmogSets.GetSetInfo

**Versions:** all flavors `[FRETM]`

```lua
set = C_TransmogSets.GetSetInfo(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `set` | [`TransmogSetInfo`](#transmogsetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetNewSources

**Versions:** all flavors `[FRETM]`

```lua
sourceIDs = C_TransmogSets.GetSetNewSources(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sourceIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetPrimaryAppearances

**Versions:** all flavors `[FRETM]`

```lua
apppearances = C_TransmogSets.GetSetPrimaryAppearances(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `apppearances` | [`TransmogSetPrimaryAppearanceInfo[]`](#transmogsetprimaryappearanceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetsContainingSourceID

**Versions:** all flavors `[FRETM]`

```lua
setIDs = C_TransmogSets.GetSetsContainingSourceID(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `setIDs` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSetsFilter

**Versions:** all flavors `[FRETM]`

```lua
isChecked = C_TransmogSets.GetSetsFilter(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isChecked` | `bool` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSourceIDsForSlot

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogSets.GetSourceIDsForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | `number[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetSourcesForSlot

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogSets.GetSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | [`AppearanceSourceInfo[]`](AppearanceSource.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetTransmogSetsClassFilter

**Versions:** all flavors `[FRETM]`

```lua
classID = C_TransmogSets.GetTransmogSetsClassFilter()
```

| Return | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

### C_TransmogSets.GetUsableSets

**Versions:** all flavors `[FRETM]`

```lua
sets = C_TransmogSets.GetUsableSets()
```

| Return | Type | Notes |
|---|---|---|
| `sets` | [`TransmogSetInfo[]`](#transmogsetinfo) |  |

### C_TransmogSets.GetValidBaseSetsCountsForCharacter

**Versions:** all flavors `[FRETM]`

```lua
numCollected, numTotal = C_TransmogSets.GetValidBaseSetsCountsForCharacter()
```

| Return | Type | Notes |
|---|---|---|
| `numCollected` | `number` |  |
| `numTotal` | `number` |  |

### C_TransmogSets.GetValidClassForSet

**Versions:** all flavors `[FRETM]`

```lua
classID = C_TransmogSets.GetValidClassForSet(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `classID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.GetVariantSets

**Versions:** all flavors `[FRETM]`

```lua
sets = C_TransmogSets.GetVariantSets(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sets` | [`TransmogSetInfo[]`](#transmogsetinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.HasAnyValidSets

**Versions:** Forever, Retail `[FR---]`

```lua
hasAnyValidSets = C_TransmogSets.HasAnyValidSets()
```

| Return | Type | Notes |
|---|---|---|
| `hasAnyValidSets` | `bool` |  |

### C_TransmogSets.HasAvailableSets

**Versions:** all flavors `[FRETM]`

```lua
hasAvailableSets = C_TransmogSets.HasAvailableSets()
```

| Return | Type | Notes |
|---|---|---|
| `hasAvailableSets` | `bool` |  |

### C_TransmogSets.HasUsableSets

**Versions:** all flavors `[FRETM]`

```lua
hasUsableSets = C_TransmogSets.HasUsableSets()
```

| Return | Type | Notes |
|---|---|---|
| `hasUsableSets` | `bool` |  |

### C_TransmogSets.IsBaseSetCollected

**Versions:** all flavors `[FRETM]`

```lua
isCollected = C_TransmogSets.IsBaseSetCollected(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isCollected` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsNewSource

**Versions:** all flavors `[FRETM]`

```lua
isNew = C_TransmogSets.IsNewSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsSetVisible

**Versions:** all flavors `[FRETM]`

```lua
isVisible = C_TransmogSets.IsSetVisible(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isVisible` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.IsUsingDefaultBaseSetsFilters

**Versions:** all flavors `[FRETM]`

```lua
isUsingDefaultBaseSetsFilters = C_TransmogSets.IsUsingDefaultBaseSetsFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultBaseSetsFilters` | `bool` |  |

### C_TransmogSets.IsUsingDefaultSetsFilters

**Versions:** all flavors `[FRETM]`

```lua
isUsingDefaultSetsFilters = C_TransmogSets.IsUsingDefaultSetsFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultSetsFilters` | `bool` |  |

### C_TransmogSets.SetBaseSetsFilter

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetBaseSetsFilter(index, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetDefaultBaseSetsFilters

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetDefaultBaseSetsFilters()
```

### C_TransmogSets.SetDefaultSetsFilters

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetDefaultSetsFilters()
```

### C_TransmogSets.SetHasNewSources

**Versions:** all flavors `[FRETM]`

```lua
hasNewSources = C_TransmogSets.SetHasNewSources(transmogSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasNewSources` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetHasNewSourcesForSlot

**Versions:** all flavors `[FRETM]`

```lua
hasNewSources = C_TransmogSets.SetHasNewSourcesForSlot(transmogSetID, slot)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `slot` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `hasNewSources` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetIsFavorite

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetIsFavorite(transmogSetID, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `transmogSetID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetSetsFilter

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetSetsFilter(index, isChecked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `isChecked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogSets.SetTransmogSetsClassFilter

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogSets.SetTransmogSetsClassFilter(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Types (enums, structures, constants)

### TransmogSetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `setID` | `number` |  |
| `name` | `string` |  |
| `baseSetID` | `number?` |  |
| `description` | `cstring?` |  |
| `label` | `cstring?` |  |
| `expansionID` | `number` |  |
| `patchID` | `number` |  |
| `uiOrder` | `number` |  |
| `classMask` | `number` |  |
| `hiddenUntilCollected` | `bool` |  |
| `requiredFaction` | `cstring?` |  |
| `collected` | `bool` |  |
| `favorite` | `bool` |  |
| `limitedTimeSet` | `bool` |  |
| `validForCharacter` | `bool` |  |
| `grantAsPrecedingVariant` | `bool` |  |

### TransmogSetPrimaryAppearanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `collected` | `bool` |  |
