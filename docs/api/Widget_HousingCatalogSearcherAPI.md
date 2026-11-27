# HousingCatalogSearcherAPI

- **Present in:** all flavors
- **Kind:** script object / widget API (methods called as `object:Name(...)`)
- **Blizzard system name(s):** HousingCatalogSearcherAPI
- **Source file(s):** `HousingCatalogSearcherAPIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAllSearchItems](#objgetallsearchitems) | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogSearchResults](#objgetcatalogsearchresults) | ✓ | ✓ | ✓ | ✓ |
| [GetEditorModeContext](#objgeteditormodecontext) | ✓ | ✓ | ✓ | ✓ |
| [GetFilterTagStatus](#objgetfiltertagstatus) | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredCategoryID](#objgetfilteredcategoryid) | ✓ | ✓ | ✓ | ✓ |
| [GetFilteredSubcategoryID](#objgetfilteredsubcategoryid) | ✓ | ✓ | ✓ | ✓ |
| [GetNumSearchItems](#objgetnumsearchitems) | ✓ | ✓ | ✓ | ✓ |
| [GetSearchCount](#objgetsearchcount) | ✓ | ✓ | ✓ | ✓ |
| [GetSearchText](#objgetsearchtext) | ✓ | ✓ | ✓ | ✓ |
| [GetSortType](#objgetsorttype) | ✓ | ✓ | ✓ | ✓ |
| [IsAllowedIndoorsActive](#objisallowedindoorsactive) | ✓ | ✓ | ✓ | ✓ |
| [IsAllowedOutdoorsActive](#objisallowedoutdoorsactive) | ✓ | ✓ | ✓ | ✓ |
| [IsBaseVariantOnlyActive](#objisbasevariantonlyactive) | ✓ | ✓ | ✓ | ✓ |
| [IsCollectedActive](#objiscollectedactive) | ✓ | ✓ | ✓ | ✓ |
| [IsCustomizableOnlyActive](#objiscustomizableonlyactive) | ✓ | ✓ | ✓ | ✓ |
| [IsFirstAcquisitionBonusOnlyActive](#objisfirstacquisitionbonusonlyactive) | ✓ | ✓ | ✓ | ✓ |
| [IsSearchInProgress](#objissearchinprogress) | ✓ | ✓ | ✓ | ✓ |
| [IsStoredOnlyActive](#objisstoredonlyactive) | ✓ | ✓ | ✓ | ✓ |
| [IsUncollectedActive](#objisuncollectedactive) | ✓ | ✓ | ✓ | ✓ |
| [RunSearch](#objrunsearch) | ✓ | ✓ | ✓ | ✓ |
| [SetAllInFilterTagGroup](#objsetallinfiltertaggroup) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowedIndoors](#objsetallowedindoors) | ✓ | ✓ | ✓ | ✓ |
| [SetAllowedOutdoors](#objsetallowedoutdoors) | ✓ | ✓ | ✓ | ✓ |
| [SetAutoUpdateOnParamChanges](#objsetautoupdateonparamchanges) | ✓ | ✓ | ✓ | ✓ |
| [SetBaseVariantOnly](#objsetbasevariantonly) | ✓ | ✓ | ✓ | ✓ |
| [SetCollected](#objsetcollected) | ✓ | ✓ | ✓ | ✓ |
| [SetCustomizableOnly](#objsetcustomizableonly) | ✓ | ✓ | ✓ | ✓ |
| [SetEditorModeContext](#objseteditormodecontext) | ✓ | ✓ | ✓ | ✓ |
| [SetFilterTagStatus](#objsetfiltertagstatus) | ✓ | ✓ | ✓ | ✓ |
| [SetFilteredCategoryID](#objsetfilteredcategoryid) | ✓ | ✓ | ✓ | ✓ |
| [SetFilteredSubcategoryID](#objsetfilteredsubcategoryid) | ✓ | ✓ | ✓ | ✓ |
| [SetFirstAcquisitionBonusOnly](#objsetfirstacquisitionbonusonly) | ✓ | ✓ | ✓ | ✓ |
| [SetResultsUpdatedCallback](#objsetresultsupdatedcallback) | ✓ | ✓ | ✓ | ✓ |
| [SetSearchText](#objsetsearchtext) | ✓ | ✓ | ✓ | ✓ |
| [SetSortType](#objsetsorttype) | ✓ | ✓ | ✓ | ✓ |
| [SetStoredOnly](#objsetstoredonly) | ✓ | ✓ | ✓ | ✓ |
| [SetUncollected](#objsetuncollected) | ✓ | ✓ | ✓ | ✓ |
| [ToggleAllowedIndoors](#objtoggleallowedindoors) | ✓ | ✓ | ✓ | ✓ |
| [ToggleAllowedOutdoors](#objtoggleallowedoutdoors) | ✓ | ✓ | ✓ | ✓ |
| [ToggleBaseVariantOnly](#objtogglebasevariantonly) | ✓ | ✓ | ✓ | ✓ |
| [ToggleCollected](#objtogglecollected) | ✓ | ✓ | ✓ | ✓ |
| [ToggleCustomizableOnly](#objtogglecustomizableonly) | ✓ | ✓ | ✓ | ✓ |
| [ToggleFilterTag](#objtogglefiltertag) | ✓ | ✓ | ✓ | ✓ |
| [ToggleFirstAcquisitionBonusOnly](#objtogglefirstacquisitionbonusonly) | ✓ | ✓ | ✓ | ✓ |
| [ToggleStoredOnly](#objtogglestoredonly) | ✓ | ✓ | ✓ | ✓ |
| [ToggleUncollected](#objtoggleuncollected) | ✓ | ✓ | ✓ | ✓ |

### GetAllSearchItems

**Versions:** all flavors `[RETM]`

```lua
matchingEntryVariantIDs = obj:GetAllSearchItems()
```

> Returns all catalog entries being searched (note these are NOT search results, this is the source collection of what's being searched)

| Return | Type | Notes |
|---|---|---|
| `matchingEntryVariantIDs` | [`HousingCatalogEntryVariantID[]`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

### GetCatalogSearchResults

**Versions:** all flavors `[RETM]`

```lua
matchingEntryVariantIDs = obj:GetCatalogSearchResults()
```

> Returns the most recent search result entries

| Return | Type | Notes |
|---|---|---|
| `matchingEntryVariantIDs` | [`HousingCatalogEntryVariantID[]`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

### GetEditorModeContext

**Versions:** all flavors `[RETM]`

```lua
editorModeContext = obj:GetEditorModeContext()
```

| Return | Type | Notes |
|---|---|---|
| `editorModeContext` | [`HouseEditorMode?`](PlayerHousingConstants.md#houseeditormode) |  |

### GetFilterTagStatus

**Versions:** all flavors `[RETM]`

```lua
active = obj:GetFilterTagStatus(groupID, tagID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetFilteredCategoryID

**Versions:** all flavors `[RETM]`

```lua
categoryID = obj:GetFilteredCategoryID()
```

| Return | Type | Notes |
|---|---|---|
| `categoryID` | `number?` |  |

### GetFilteredSubcategoryID

**Versions:** all flavors `[RETM]`

```lua
subcategoryID = obj:GetFilteredSubcategoryID()
```

| Return | Type | Notes |
|---|---|---|
| `subcategoryID` | `number?` |  |

### GetNumSearchItems

**Versions:** all flavors `[RETM]`

```lua
numSearchItems = obj:GetNumSearchItems()
```

> Returns the total number of entries being searched through

| Return | Type | Notes |
|---|---|---|
| `numSearchItems` | `number` |  |

### GetSearchCount

**Versions:** all flavors `[RETM]`

```lua
searchCount = obj:GetSearchCount()
```

> Returns the total number of owned instances across all most recent search result entries

| Return | Type | Notes |
|---|---|---|
| `searchCount` | `number` |  |

### GetSearchText

**Versions:** all flavors `[RETM]`

```lua
searchText = obj:GetSearchText()
```

| Return | Type | Notes |
|---|---|---|
| `searchText` | `string?` |  |

### GetSortType

**Versions:** all flavors `[RETM]`

```lua
sortType = obj:GetSortType()
```

| Return | Type | Notes |
|---|---|---|
| `sortType` | [`HousingCatalogSortType`](HousingCatalogConstants.md#housingcatalogsorttype) |  |

### IsAllowedIndoorsActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsAllowedIndoorsActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsAllowedOutdoorsActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsAllowedOutdoorsActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsBaseVariantOnlyActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsBaseVariantOnlyActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsCollectedActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsCollectedActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsCustomizableOnlyActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsCustomizableOnlyActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsFirstAcquisitionBonusOnlyActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsFirstAcquisitionBonusOnlyActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsSearchInProgress

**Versions:** all flavors `[RETM]`

```lua
isSearchInProgress = obj:IsSearchInProgress()
```

| Return | Type | Notes |
|---|---|---|
| `isSearchInProgress` | `bool` |  |

### IsStoredOnlyActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsStoredOnlyActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### IsUncollectedActive

**Versions:** all flavors `[RETM]`

```lua
isActive = obj:IsUncollectedActive()
```

| Return | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

### RunSearch

**Versions:** all flavors `[RETM]`

```lua
obj:RunSearch()
```

> Run search with all current param values

### SetAllInFilterTagGroup

**Versions:** all flavors `[RETM]`

```lua
obj:SetAllInFilterTagGroup(groupID, active)
```

> Set the toggle state of all filter tags within a specific group; If active, only entries that match Any of the tags in the group will be included in search results

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAllowedIndoors

**Versions:** all flavors `[RETM]`

```lua
obj:SetAllowedIndoors(isActive)
```

> Search parameter; If true, entries that can be placed in house interiors will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed outdoors

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAllowedOutdoors

**Versions:** all flavors `[RETM]`

```lua
obj:SetAllowedOutdoors(isActive)
```

> Search parameter; If true, entries that can be placed outside in plots will be included in the search; Note many decor objects can be placed both indoors and outdoors, so having only this toggled on may still include decor that can also be placed indoors

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetAutoUpdateOnParamChanges

**Versions:** all flavors `[RETM]`

```lua
obj:SetAutoUpdateOnParamChanges(autoUpdateActive)
```

> If true, searcher automatically updates results whenever search param values are changed

| Argument | Type | Notes |
|---|---|---|
| `autoUpdateActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetBaseVariantOnly

**Versions:** all flavors `[RETM]`

```lua
obj:SetBaseVariantOnly(isActive)
```

> Search parameter; If true, only the base variant of each decor entry will be included

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCollected

**Versions:** all flavors `[RETM]`

```lua
obj:SetCollected(isActive)
```

> Search parameter; If true, includes all owned entries, including those that are in storage OR placed in an owned house or plot; See IsStoredOnlyActive for a more exclusive toggle

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCustomizableOnly

**Versions:** all flavors `[RETM]`

```lua
obj:SetCustomizableOnly(isActive)
```

> Search parameter; If true, catalog entries that cannot be customized (ie dyed) will be excluded from the search

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetEditorModeContext

**Versions:** all flavors `[RETM]`

```lua
obj:SetEditorModeContext(editorModeContext?)
```

> Search parameter; If set, limits search results to only entries that are used/valid in the specified editor mode

| Argument | Type | Notes |
|---|---|---|
| `editorModeContext` | [`HouseEditorMode?`](PlayerHousingConstants.md#houseeditormode) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFilterTagStatus

**Versions:** all flavors `[RETM]`

```lua
obj:SetFilterTagStatus(groupID, tagID, active)
```

> Set the toggle state of a single filter tag within a specific group

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |
| `active` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFilteredCategoryID

**Versions:** all flavors `[RETM]`

```lua
obj:SetFilteredCategoryID(categoryID?)
```

> Search parameter; If set, limits search results to only those within the specified category

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFilteredSubcategoryID

**Versions:** all flavors `[RETM]`

```lua
obj:SetFilteredSubcategoryID(subcategoryID?)
```

> Search parameter; If set, limits search results to only those within the specified subcategory

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetFirstAcquisitionBonusOnly

**Versions:** all flavors `[RETM]`

```lua
obj:SetFirstAcquisitionBonusOnly(isActive)
```

> Search parameter; If true, excludes any entries that do not reward house xp when acquired for the first time

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetResultsUpdatedCallback

**Versions:** all flavors `[RETM]`

```lua
obj:SetResultsUpdatedCallback(callback)
```

| Argument | Type | Notes |
|---|---|---|
| `callback` | [`HousingCatalogSearchResultsUpdatedCallback`](#housingcatalogsearchresultsupdatedcallback) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSearchText

**Versions:** all flavors `[RETM]`

```lua
obj:SetSearchText(searchText?)
```

> Search parameter; If set, multiple text fields are checked for instances of the text, including name, category, subcategory, and data tags

| Argument | Type | Notes |
|---|---|---|
| `searchText` | `string?` | Supports advanced search tokens ('"' '-' and '/'), case and accent insensitive; Set nil to clear out the search text |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetSortType

**Versions:** all flavors `[RETM]`

```lua
obj:SetSortType(sortType)
```

| Argument | Type | Notes |
|---|---|---|
| `sortType` | [`HousingCatalogSortType`](HousingCatalogConstants.md#housingcatalogsorttype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetStoredOnly

**Versions:** all flavors `[RETM]`

```lua
obj:SetStoredOnly(isActive)
```

> Search parameter; If true, only entries that you have instances of available in storage will be included; This does not include entries that you own but have all been placed in a house; See IsCollectedActive for param that includes placed entries

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetUncollected

**Versions:** all flavors `[RETM]`

```lua
obj:SetUncollected(isActive)
```

> Search parameter; If true, includes entries that are not owned, meaning not available in storage nor placed in any owned houses or plots

| Argument | Type | Notes |
|---|---|---|
| `isActive` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ToggleAllowedIndoors

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleAllowedIndoors()
```

### ToggleAllowedOutdoors

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleAllowedOutdoors()
```

### ToggleBaseVariantOnly

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleBaseVariantOnly()
```

### ToggleCollected

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleCollected()
```

### ToggleCustomizableOnly

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleCustomizableOnly()
```

### ToggleFilterTag

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleFilterTag(groupID, tagID)
```

| Argument | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `tagID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### ToggleFirstAcquisitionBonusOnly

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleFirstAcquisitionBonusOnly()
```

### ToggleStoredOnly

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleStoredOnly()
```

### ToggleUncollected

**Versions:** all flavors `[RETM]`

```lua
obj:ToggleUncollected()
```

## Types (enums, structures, constants)

### HousingCatalogSearchResultsUpdatedCallback

*CallbackType* · **Versions:** all flavors `[RETM]`

```lua
function()
```
