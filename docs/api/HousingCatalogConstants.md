# HousingCatalogConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** HousingCatalogConstants
- **Source file(s):** `HousingCatalogConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### HousingCatalogConsts

*Constants* · **Versions:** all flavors `[FRETM]`

| Name | Type | Value |
|---|---|---|
| `HOUSING_CATALOG_FEATURED_CATEGORY_ID` | `number` | `17` |
| `HOUSING_CATALOG_ALL_CATEGORY_ID` | `number` | `18` |
| `HOUSING_CATALOG_DECOR_MODELSCENEID_DEFAULT` | `number` | `1317` |

### HousingCatalogEntryID

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `recordID` | `number` |  |
| `entryType` | [`HousingCatalogEntryType`](#housingcatalogentrytype) |  |

> Identifier for base entries in the catalog
### HousingCatalogEntryModelScenePresets

Lua: `Enum.HousingCatalogEntryModelScenePresets`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DecorDefault` | 1317 |
| `DecorTiny` | 1333 |
| `DecorSmall` | 1334 |
| `DecorMedium` | 1335 |
| `DecorLarge` | 1336 |
| `DecorHuge` | 1337 |
| `DecorCeiling` | 1338 |
| `DecorWall` | 1339 |
| `DecorFlat` | 1318 |
| `DecorHorizontalSurface` | 1452 |

### HousingCatalogEntrySize

Lua: `Enum.HousingCatalogEntrySize`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Tiny` | 65 |
| `Small` | 66 |
| `Medium` | 67 |
| `Large` | 68 |
| `Huge` | 69 |

### HousingCatalogEntryType

Lua: `Enum.HousingCatalogEntryType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Invalid` | 0 |
| `Decor` | 1 |
| `Room` | 2 |

### HousingCatalogEntryVariantID

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `recordID` | `number` |  |
| `entryType` | [`HousingCatalogEntryType`](#housingcatalogentrytype) |  |
| `variantIdentifier` | `number` | Hashed value used to identify and differentiate stacks that are the same type and record, but have some variant-specific difference (e.g. dye colors) |

> Compound Identifier for entry variant stacks in the catalog
### HousingCatalogFilterTagGroupInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `groupID` | `number` |  |
| `groupName` | `cstring` |  |
| `tags` | [`HousingCatalogFilterTagInfo[]`](#housingcatalogfiltertaginfo) |  |

### HousingCatalogFilterTagInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `tagID` | `number` |  |
| `tagName` | `string` |  |
| `orderIndex` | `number` |  |
| `anyAssociatedEntries` | `bool` |  |

### HousingCatalogSortType

Lua: `Enum.HousingCatalogSortType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DateAdded` | 0 |
| `Alphabetical` | 1 |
