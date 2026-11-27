# C_TransmogCollection

- **Present in:** all flavors
- **Namespace:** `C_TransmogCollection` (functions are called as `C_TransmogCollection.Name(...)`)
- **Blizzard system name(s):** TransmogrifyCollection
- **Source file(s):** `TransmogItemsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AccountCanCollectSource](#c_transmogcollectionaccountcancollectsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AreAllCollectionTypeFiltersChecked](#c_transmogcollectionareallcollectiontypefilterschecked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AreAllSourceTypeFiltersChecked](#c_transmogcollectionareallsourcetypefilterschecked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CanAppearanceHaveIllusion](#c_transmogcollectioncanappearancehaveillusion) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearNewAppearance](#c_transmogcollectionclearnewappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearSearch](#c_transmogcollectionclearsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteCustomSet](#c_transmogcollectiondeletecustomset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EndSearch](#c_transmogcollectionendsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllAppearanceSources](#c_transmogcollectiongetallappearancesources) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllFactionsShown](#c_transmogcollectiongetallfactionsshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllRacesShown](#c_transmogcollectiongetallracesshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceCameraID](#c_transmogcollectiongetappearancecameraid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceCameraIDBySource](#c_transmogcollectiongetappearancecameraidbysource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceInfoBySource](#c_transmogcollectiongetappearanceinfobysource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceSourceDrops](#c_transmogcollectiongetappearancesourcedrops) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceSourceInfo](#c_transmogcollectiongetappearancesourceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAppearanceSources](#c_transmogcollectiongetappearancesources) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetArtifactAppearanceStrings](#c_transmogcollectiongetartifactappearancestrings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryAppearances](#c_transmogcollectiongetcategoryappearances) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryCollectedCount](#c_transmogcollectiongetcategorycollectedcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryForItem](#c_transmogcollectiongetcategoryforitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryInfo](#c_transmogcollectiongetcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryTotal](#c_transmogcollectiongetcategorytotal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetClassFilter](#c_transmogcollectiongetclassfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCollectedShown](#c_transmogcollectiongetcollectedshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomSetHyperlinkFromItemTransmogInfoList](#c_transmogcollectiongetcustomsethyperlinkfromitemtransmoginfolist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomSetInfo](#c_transmogcollectiongetcustomsetinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomSetItemTransmogInfoList](#c_transmogcollectiongetcustomsetitemtransmoginfolist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCustomSets](#c_transmogcollectiongetcustomsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFallbackWeaponAppearance](#c_transmogcollectiongetfallbackweaponappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredCategoryCollectedCount](#c_transmogcollectiongetfilteredcategorycollectedcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredCategoryTotal](#c_transmogcollectiongetfilteredcategorytotal) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIllusionInfo](#c_transmogcollectiongetillusioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIllusionStrings](#c_transmogcollectiongetillusionstrings) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIllusions](#c_transmogcollectiongetillusions) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetInspectItemTransmogInfoList](#c_transmogcollectiongetinspectitemtransmoginfolist) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetIsAppearanceFavorite](#c_transmogcollectiongetisappearancefavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInfo](#c_transmogcollectiongetiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemTransmogInfoListFromCustomSetHyperlink](#c_transmogcollectiongetitemtransmoginfolistfromcustomsethyperlink) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetLatestAppearance](#c_transmogcollectiongetlatestappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumMaxCustomSets](#c_transmogcollectiongetnummaxcustomsets) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNumTransmogSources](#c_transmogcollectiongetnumtransmogsources) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetPairedArtifactAppearance](#c_transmogcollectiongetpairedartifactappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceIcon](#c_transmogcollectiongetsourceicon) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceInfo](#c_transmogcollectiongetsourceinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceItemID](#c_transmogcollectiongetsourceitemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSourceRequiredHoliday](#c_transmogcollectiongetsourcerequiredholiday) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetUncollectedShown](#c_transmogcollectiongetuncollectedshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetValidAppearanceSourcesForClass](#c_transmogcollectiongetvalidappearancesourcesforclass) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasAnyAppearance](#c_transmogcollectionhasanyappearance) | ✓ | · | · | · | · |
| [HasFavorites](#c_transmogcollectionhasfavorites) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsAppearanceHiddenVisual](#c_transmogcollectionisappearancehiddenvisual) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCategoryValidForItem](#c_transmogcollectioniscategoryvalidforitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNewAppearance](#c_transmogcollectionisnewappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSearchDBLoading](#c_transmogcollectionissearchdbloading) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSearchInProgress](#c_transmogcollectionissearchinprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSourceTypeFilterChecked](#c_transmogcollectionissourcetypefilterchecked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsSpellItemEnchantmentHiddenVisual](#c_transmogcollectionisspellitemenchantmenthiddenvisual) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsUsingDefaultFilters](#c_transmogcollectionisusingdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidCustomSetName](#c_transmogcollectionisvalidcustomsetname) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsValidTransmogSource](#c_transmogcollectionisvalidtransmogsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ModifyCustomSet](#c_transmogcollectionmodifycustomset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [NewCustomSet](#c_transmogcollectionnewcustomset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerCanCollectSource](#c_transmogcollectionplayercancollectsource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerHasTransmog](#c_transmogcollectionplayerhastransmog) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerHasTransmogByItemInfo](#c_transmogcollectionplayerhastransmogbyiteminfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerHasTransmogItemModifiedAppearance](#c_transmogcollectionplayerhastransmogitemmodifiedappearance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PlayerKnowsSource](#c_transmogcollectionplayerknowssource) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RenameCustomSet](#c_transmogcollectionrenamecustomset) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchProgress](#c_transmogcollectionsearchprogress) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchSize](#c_transmogcollectionsearchsize) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllCollectionTypeFilters](#c_transmogcollectionsetallcollectiontypefilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllFactionsShown](#c_transmogcollectionsetallfactionsshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllRacesShown](#c_transmogcollectionsetallracesshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetAllSourceTypeFilters](#c_transmogcollectionsetallsourcetypefilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetClassFilter](#c_transmogcollectionsetclassfilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCollectedShown](#c_transmogcollectionsetcollectedshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultFilters](#c_transmogcollectionsetdefaultfilters) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetIsAppearanceFavorite](#c_transmogcollectionsetisappearancefavorite) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearch](#c_transmogcollectionsetsearch) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSearchAndFilterCategory](#c_transmogcollectionsetsearchandfiltercategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetSourceTypeFilter](#c_transmogcollectionsetsourcetypefilter) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetUncollectedShown](#c_transmogcollectionsetuncollectedshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UpdateUsableAppearances](#c_transmogcollectionupdateusableappearances) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TransmogCollection.AccountCanCollectSource

**Versions:** all flavors `[FRETM]`

```lua
hasItemData, canCollect = C_TransmogCollection.AccountCanCollectSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasItemData` | `bool` |  |
| `canCollect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.AreAllCollectionTypeFiltersChecked

**Versions:** all flavors `[FRETM]`

```lua
areAllCollectionTypeFiltersChecked = C_TransmogCollection.AreAllCollectionTypeFiltersChecked()
```

| Return | Type | Notes |
|---|---|---|
| `areAllCollectionTypeFiltersChecked` | `bool` |  |

### C_TransmogCollection.AreAllSourceTypeFiltersChecked

**Versions:** all flavors `[FRETM]`

```lua
areAllSourceTypeFiltersChecked = C_TransmogCollection.AreAllSourceTypeFiltersChecked()
```

| Return | Type | Notes |
|---|---|---|
| `areAllSourceTypeFiltersChecked` | `bool` |  |

### C_TransmogCollection.CanAppearanceHaveIllusion

**Versions:** all flavors `[FRETM]`

```lua
canHaveIllusion = C_TransmogCollection.CanAppearanceHaveIllusion(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canHaveIllusion` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ClearNewAppearance

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.ClearNewAppearance(visualID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ClearSearch

**Versions:** all flavors `[FRETM]`

```lua
completed = C_TransmogCollection.ClearSearch(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |

| Return | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.DeleteCustomSet

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.DeleteCustomSet(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.EndSearch

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.EndSearch()
```

### C_TransmogCollection.GetAllAppearanceSources

**Versions:** all flavors `[FRETM]`

```lua
itemModifiedAppearanceIDs = C_TransmogCollection.GetAllAppearanceSources(itemAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAllFactionsShown

**Versions:** all flavors `[FRETM]`

```lua
shown = C_TransmogCollection.GetAllFactionsShown()
```

| Return | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetAllRacesShown

**Versions:** all flavors `[FRETM]`

```lua
shown = C_TransmogCollection.GetAllRacesShown()
```

| Return | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetAppearanceCameraID

**Versions:** all flavors `[FRETM]`

```lua
cameraID = C_TransmogCollection.GetAppearanceCameraID(itemAppearanceID, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `variation` | [`TransmogCameraVariation?`](#transmogcameravariation) |  |

| Return | Type | Notes |
|---|---|---|
| `cameraID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceCameraIDBySource

**Versions:** all flavors `[FRETM]`

```lua
cameraID = C_TransmogCollection.GetAppearanceCameraIDBySource(itemModifiedAppearanceID, variation?)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |
| `variation` | [`TransmogCameraVariation?`](#transmogcameravariation) |  |

| Return | Type | Notes |
|---|---|---|
| `cameraID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceInfoBySource

**Versions:** all flavors `[FRETM]`

```lua
info = C_TransmogCollection.GetAppearanceInfoBySource(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`TransmogAppearanceInfoBySourceData`](#transmogappearanceinfobysourcedata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSourceDrops

**Versions:** all flavors `[FRETM]`

```lua
encounterInfo = C_TransmogCollection.GetAppearanceSourceDrops(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `encounterInfo` | [`TransmogAppearanceJournalEncounterInfo[]`](#transmogappearancejournalencounterinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSourceInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_TransmogCollection.GetAppearanceSourceInfo(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`TransmogAppearanceSourceInfoData`](#transmogappearancesourceinfodata) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetAppearanceSources

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogCollection.GetAppearanceSources(appearanceID, categoryType?, transmogLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `categoryType` | [`TransmogCollectionType?`](TransmogShared.md#transmogcollectiontype) |  |
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | [`AppearanceSourceInfo[]`](AppearanceSource.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetArtifactAppearanceStrings

**Versions:** all flavors `[FRETM]`

```lua
name, hyperlink = C_TransmogCollection.GetArtifactAppearanceStrings(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryAppearances

**Versions:** all flavors `[FRETM]`

**Signature in Forever:**

```lua
appearances = C_TransmogCollection.GetCategoryAppearances(category, transmogLocation?, option?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)?` |  |
| `option` | [`TransmogOutfitSlotOption?`](TransmogOutfitConstants.md#transmogoutfitslotoption) |  |

| Return | Type | Notes |
|---|---|---|
| `appearances` | [`TransmogCategoryAppearanceInfo[]`](#transmogcategoryappearanceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

**Signature in Retail, Era, TBC, MoP:**

```lua
appearances = C_TransmogCollection.GetCategoryAppearances(category, transmogLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `appearances` | [`TransmogCategoryAppearanceInfo[]`](#transmogcategoryappearanceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryCollectedCount

**Versions:** all flavors `[FRETM]`

```lua
count = C_TransmogCollection.GetCategoryCollectedCount(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryForItem

**Versions:** all flavors `[FRETM]`

```lua
collectionCategory = C_TransmogCollection.GetCategoryForItem(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `collectionCategory` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
name, isWeapon, canHaveIllusions, canMainHand, canOffHand, canRanged = C_TransmogCollection.GetCategoryInfo(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` | default `False` |
| `canHaveIllusions` | `bool` | default `False` |
| `canMainHand` | `bool` | default `False` |
| `canOffHand` | `bool` | default `False` |
| `canRanged` | `bool` | default `False` |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCategoryTotal

**Versions:** all flavors `[FRETM]`

```lua
total = C_TransmogCollection.GetCategoryTotal(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `total` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetClassFilter

**Versions:** all flavors `[FRETM]`

```lua
classID = C_TransmogCollection.GetClassFilter()
```

| Return | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

### C_TransmogCollection.GetCollectedShown

**Versions:** all flavors `[FRETM]`

```lua
shown = C_TransmogCollection.GetCollectedShown()
```

| Return | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList

**Versions:** all flavors `[FRETM]`

```lua
hyperlink = C_TransmogCollection.GetCustomSetHyperlinkFromItemTransmogInfoList(itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `itemTransmogInfoList` | `ItemTransmogInfo[]` |  |

| Return | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSetInfo

**Versions:** all flavors `[FRETM]`

```lua
name, icon = C_TransmogCollection.GetCustomSetInfo(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSetItemTransmogInfoList

**Versions:** all flavors `[FRETM]`

```lua
list = C_TransmogCollection.GetCustomSetItemTransmogInfoList(customSetID)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `list` | `ItemTransmogInfo[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetCustomSets

**Versions:** all flavors `[FRETM]`

```lua
customSetID = C_TransmogCollection.GetCustomSets()
```

| Return | Type | Notes |
|---|---|---|
| `customSetID` | `number[]` |  |

### C_TransmogCollection.GetFallbackWeaponAppearance

**Versions:** all flavors `[FRETM]`

```lua
appearanceID = C_TransmogCollection.GetFallbackWeaponAppearance()
```

| Return | Type | Notes |
|---|---|---|
| `appearanceID` | `number?` |  |

### C_TransmogCollection.GetFilteredCategoryCollectedCount

**Versions:** all flavors `[FRETM]`

```lua
count = C_TransmogCollection.GetFilteredCategoryCollectedCount(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetFilteredCategoryTotal

**Versions:** all flavors `[FRETM]`

```lua
total = C_TransmogCollection.GetFilteredCategoryTotal(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `total` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusionInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_TransmogCollection.GetIllusionInfo(illusionID)
```

| Argument | Type | Notes |
|---|---|---|
| `illusionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`TransmogIllusionInfo`](#transmogillusioninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusionStrings

**Versions:** all flavors `[FRETM]`

```lua
name, hyperlink, sourceText = C_TransmogCollection.GetIllusionStrings(illusionID)
```

| Argument | Type | Notes |
|---|---|---|
| `illusionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `hyperlink` | `string` |  |
| `sourceText` | `string?` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetIllusions

**Versions:** all flavors `[FRETM]`

```lua
illusions = C_TransmogCollection.GetIllusions(category?)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType?`](TransmogShared.md#transmogcollectiontype) |  |

| Return | Type | Notes |
|---|---|---|
| `illusions` | [`TransmogIllusionInfo[]`](#transmogillusioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetInspectItemTransmogInfoList

**Versions:** all flavors `[FRETM]`

```lua
list = C_TransmogCollection.GetInspectItemTransmogInfoList()
```

| Return | Type | Notes |
|---|---|---|
| `list` | `ItemTransmogInfo[]` |  |

Flags: `MayReturnNothing`

### C_TransmogCollection.GetIsAppearanceFavorite

**Versions:** all flavors `[FRETM]`

```lua
isFavorite = C_TransmogCollection.GetIsAppearanceFavorite(itemAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetItemInfo

**Versions:** all flavors `[FRETM]`

```lua
itemAppearanceID, itemModifiedAppearanceID = C_TransmogCollection.GetItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink

**Versions:** all flavors `[FRETM]`

```lua
list = C_TransmogCollection.GetItemTransmogInfoListFromCustomSetHyperlink(hyperlink)
```

| Argument | Type | Notes |
|---|---|---|
| `hyperlink` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `list` | `ItemTransmogInfo[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetLatestAppearance

**Versions:** all flavors `[FRETM]`

```lua
visualID, category = C_TransmogCollection.GetLatestAppearance()
```

| Return | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

Flags: `MayReturnNothing`

### C_TransmogCollection.GetNumMaxCustomSets

**Versions:** all flavors `[FRETM]`

```lua
maxCustomSets = C_TransmogCollection.GetNumMaxCustomSets()
```

| Return | Type | Notes |
|---|---|---|
| `maxCustomSets` | `number` |  |

### C_TransmogCollection.GetNumTransmogSources

**Versions:** all flavors `[FRETM]`

```lua
count = C_TransmogCollection.GetNumTransmogSources()
```

| Return | Type | Notes |
|---|---|---|
| `count` | `number` |  |

### C_TransmogCollection.GetPairedArtifactAppearance

**Versions:** all flavors `[FRETM]`

```lua
pairedItemModifiedAppearanceID = C_TransmogCollection.GetPairedArtifactAppearance(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `pairedItemModifiedAppearanceID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceIcon

**Versions:** all flavors `[FRETM]`

```lua
icon = C_TransmogCollection.GetSourceIcon(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `icon` | `fileID` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceInfo

**Versions:** all flavors `[FRETM]`

```lua
sourceInfo = C_TransmogCollection.GetSourceInfo(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sourceInfo` | [`AppearanceSourceInfo`](AppearanceSource.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceItemID

**Versions:** all flavors `[FRETM]`

```lua
itemID = C_TransmogCollection.GetSourceItemID(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetSourceRequiredHoliday

**Versions:** all flavors `[FRETM]`

```lua
holidayName = C_TransmogCollection.GetSourceRequiredHoliday(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `holidayName` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.GetUncollectedShown

**Versions:** all flavors `[FRETM]`

```lua
shown = C_TransmogCollection.GetUncollectedShown()
```

| Return | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

### C_TransmogCollection.GetValidAppearanceSourcesForClass

**Versions:** all flavors `[FRETM]`

```lua
sources = C_TransmogCollection.GetValidAppearanceSourcesForClass(appearanceID, classID, categoryType?, transmogLocation?)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `classID` | `number` |  |
| `categoryType` | [`TransmogCollectionType?`](TransmogShared.md#transmogcollectiontype) |  |
| `transmogLocation` | `TransmogLocation (TransmogLocationMixin)?` |  |

| Return | Type | Notes |
|---|---|---|
| `sources` | [`AppearanceSourceInfo[]`](AppearanceSource.md#appearancesourceinfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.HasAnyAppearance

**Versions:** Forever `[F----]`

```lua
hasAnyAppearance = C_TransmogCollection.HasAnyAppearance()
```

| Return | Type | Notes |
|---|---|---|
| `hasAnyAppearance` | `bool` |  |

### C_TransmogCollection.HasFavorites

**Versions:** all flavors `[FRETM]`

```lua
hasFavorites = C_TransmogCollection.HasFavorites()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_TransmogCollection.IsAppearanceHiddenVisual

**Versions:** all flavors `[FRETM]`

```lua
isHiddenVisual = C_TransmogCollection.IsAppearanceHiddenVisual(appearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isHiddenVisual` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsCategoryValidForItem

**Versions:** all flavors `[FRETM]`

```lua
isValid = C_TransmogCollection.IsCategoryValidForItem(category, itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsNewAppearance

**Versions:** all flavors `[FRETM]`

```lua
isNew = C_TransmogCollection.IsNewAppearance(visualID)
```

| Argument | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSearchDBLoading

**Versions:** all flavors `[FRETM]`

```lua
isLoading = C_TransmogCollection.IsSearchDBLoading()
```

| Return | Type | Notes |
|---|---|---|
| `isLoading` | `bool` |  |

### C_TransmogCollection.IsSearchInProgress

**Versions:** all flavors `[FRETM]`

```lua
inProgress = C_TransmogCollection.IsSearchInProgress(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |

| Return | Type | Notes |
|---|---|---|
| `inProgress` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSourceTypeFilterChecked

**Versions:** all flavors `[FRETM]`

```lua
checked = C_TransmogCollection.IsSourceTypeFilterChecked(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual

**Versions:** all flavors `[FRETM]`

```lua
isHiddenVisual = C_TransmogCollection.IsSpellItemEnchantmentHiddenVisual(spellItemEnchantmentID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellItemEnchantmentID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isHiddenVisual` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsUsingDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
isUsingDefaultFilters = C_TransmogCollection.IsUsingDefaultFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_TransmogCollection.IsValidCustomSetName

**Versions:** all flavors `[FRETM]`

```lua
isApproved = C_TransmogCollection.IsValidCustomSetName(name)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

| Return | Type | Notes |
|---|---|---|
| `isApproved` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.IsValidTransmogSource

**Versions:** all flavors `[FRETM]`

```lua
valid = C_TransmogCollection.IsValidTransmogSource(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | [`TransmogSource`](TransmogShared.md#transmogsource) |  |

| Return | Type | Notes |
|---|---|---|
| `valid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.ModifyCustomSet

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.ModifyCustomSet(customSetID, itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |
| `itemTransmogInfoList` | `ItemTransmogInfo[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.NewCustomSet

**Versions:** all flavors `[FRETM]`

```lua
customSetID = C_TransmogCollection.NewCustomSet(name, icon, itemTransmogInfoList)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |
| `itemTransmogInfoList` | `ItemTransmogInfo[]` |  |

| Return | Type | Notes |
|---|---|---|
| `customSetID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerCanCollectSource

**Versions:** all flavors `[FRETM]`

```lua
hasItemData, canCollect = C_TransmogCollection.PlayerCanCollectSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasItemData` | `bool` |  |
| `canCollect` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmog

**Versions:** all flavors `[FRETM]`

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmog(itemID, itemAppearanceModID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `itemAppearanceModID` | `number` | default `0` |

| Return | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmogByItemInfo

**Versions:** all flavors `[FRETM]`

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmogByItemInfo(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |

| Return | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance

**Versions:** all flavors `[FRETM]`

```lua
hasTransmog = C_TransmogCollection.PlayerHasTransmogItemModifiedAppearance(itemModifiedAppearanceID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemModifiedAppearanceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasTransmog` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.PlayerKnowsSource

**Versions:** all flavors `[FRETM]`

```lua
isKnown = C_TransmogCollection.PlayerKnowsSource(sourceID)
```

| Argument | Type | Notes |
|---|---|---|
| `sourceID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isKnown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.RenameCustomSet

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.RenameCustomSet(customSetID, name)
```

| Argument | Type | Notes |
|---|---|---|
| `customSetID` | `number` |  |
| `name` | `cstring` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SearchProgress

**Versions:** all flavors `[FRETM]`

```lua
progress = C_TransmogCollection.SearchProgress(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |

| Return | Type | Notes |
|---|---|---|
| `progress` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SearchSize

**Versions:** all flavors `[FRETM]`

```lua
size = C_TransmogCollection.SearchSize(searchType)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |

| Return | Type | Notes |
|---|---|---|
| `size` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllCollectionTypeFilters

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetAllCollectionTypeFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllFactionsShown

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetAllFactionsShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllRacesShown

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetAllRacesShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetAllSourceTypeFilters

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetAllSourceTypeFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetClassFilter

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetClassFilter(classID)
```

| Argument | Type | Notes |
|---|---|---|
| `classID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetCollectedShown

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetCollectedShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetDefaultFilters

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetDefaultFilters()
```

### C_TransmogCollection.SetIsAppearanceFavorite

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetIsAppearanceFavorite(itemAppearanceID, isFavorite)
```

| Argument | Type | Notes |
|---|---|---|
| `itemAppearanceID` | `number` |  |
| `isFavorite` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSearch

**Versions:** all flavors `[FRETM]`

```lua
completed = C_TransmogCollection.SetSearch(searchType, searchText)
```

| Argument | Type | Notes |
|---|---|---|
| `searchType` | [`TransmogSearchType`](TransmogShared.md#transmogsearchtype) |  |
| `searchText` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `completed` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSearchAndFilterCategory

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetSearchAndFilterCategory(category)
```

| Argument | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetSourceTypeFilter

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetSourceTypeFilter(index, checked)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.SetUncollectedShown

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.SetUncollectedShown(shown)
```

| Argument | Type | Notes |
|---|---|---|
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_TransmogCollection.UpdateUsableAppearances

**Versions:** all flavors `[FRETM]`

```lua
C_TransmogCollection.UpdateUsableAppearances()
```

## Types (enums, structures, constants)

### TransmogAppearanceInfoBySourceData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `appearanceID` | `number` |  |
| `appearanceIsCollected` | `bool` |  |
| `sourceIsCollected` | `bool` |  |
| `sourceIsCollectedPermanent` | `bool` |  |
| `sourceIsCollectedConditional` | `bool` |  |
| `meetsTransmogPlayerCondition` | `bool` |  |
| `appearanceHasAnyNonLevelRequirements` | `bool` |  |
| `appearanceMeetsNonLevelRequirements` | `bool` |  |
| `appearanceIsUsable` | `bool` |  |
| `appearanceNumSources` | `number` |  |
| `sourceIsKnown` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `isAnySourceValidForPlayer` | `bool` |  |

### TransmogAppearanceJournalEncounterInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `instance` | `string` |  |
| `instanceType` | `number` |  |
| `tiers` | `string[]` |  |
| `encounter` | `string` |  |
| `difficulties` | `string[]` |  |

### TransmogAppearanceSourceInfoData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `category` | [`TransmogCollectionType`](TransmogShared.md#transmogcollectiontype) |  |
| `itemAppearanceID` | `number` |  |
| `canHaveIllusion` | `bool` |  |
| `icon` | `fileID` |  |
| `isCollected` | `bool` |  |
| `itemLink` | `string` |  |
| `transmoglink` | `string` |  |
| `sourceType` | `luaIndex?` |  |
| `itemSubclass` | `number` |  |
| `ignoreModelAttachmentChecksForIllusion` | `bool` |  |

### TransmogCameraVariation

Lua: `Enum.TransmogCameraVariation`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `RightShoulder` | 1 |
| `CloakBackpack` | 1 |

### TransmogCategoryAppearanceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `isCollected` | `bool` |  |
| `isFavorite` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `uiOrder` | `number` |  |
| `exclusions` | `number` |  |
| `isUsable` | `bool` |  |
| `hasRequiredHoliday` | `bool` |  |
| `hasActiveRequiredHoliday` | `bool` |  |
| `minIlvl` | `number` |  |
| `isValidForEquippedItem` | `bool` |  |
| `alwaysShowItem` | `bool?` | For internal testing only |

**In Retail, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `isCollected` | `bool` |  |
| `isFavorite` | `bool` |  |
| `isHideVisual` | `bool` |  |
| `canDisplayOnPlayer` | `bool` |  |
| `uiOrder` | `number` |  |
| `exclusions` | `number` |  |
| `isUsable` | `bool` |  |
| `hasRequiredHoliday` | `bool` |  |
| `hasActiveRequiredHoliday` | `bool` |  |
| `alwaysShowItem` | `bool?` | For internal testing only |

### TransmogCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `isWeapon` | `bool` | default `False` |
| `canHaveIllusions` | `bool` | default `False` |
| `canMainHand` | `bool` | default `False` |
| `canOffHand` | `bool` | default `False` |
| `canRanged` | `bool` | default `False` |

### TransmogCustomSetInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

### TransmogIllusionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `visualID` | `number` |  |
| `sourceID` | `number` |  |
| `icon` | `fileID` |  |
| `isCollected` | `bool` |  |
| `isUsable` | `bool` |  |
| `isHideVisual` | `bool` |  |
