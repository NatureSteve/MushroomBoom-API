# C_HousingCatalog

- **Present in:** all flavors
- **Namespace:** `C_HousingCatalog` (functions are called as `C_HousingCatalog.Name(...)`)
- **Blizzard system name(s):** HousingCatalogUI
- **Source file(s):** `HousingCatalogUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CreateCatalogSearcher](#c_housingcatalogcreatecatalogsearcher) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeletePreviewCartDecor](#c_housingcatalogdeletepreviewcartdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DestroyEntry](#c_housingcatalogdestroyentry) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllFilterTagGroups](#c_housingcataloggetallfiltertaggroups) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAllVariantInfosForEntry](#c_housingcataloggetallvariantinfosforentry) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetBundleInfo](#c_housingcataloggetbundleinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCartSizeLimit](#c_housingcataloggetcartsizelimit) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogCategoryAndSubcategoryNames](#c_housingcataloggetcatalogcategoryandsubcategorynames) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogCategoryInfo](#c_housingcataloggetcatalogcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogEntryInfo](#c_housingcataloggetcatalogentryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogEntryInfoByItem](#c_housingcataloggetcatalogentryinfobyitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogEntryInfoByRecordID](#c_housingcataloggetcatalogentryinfobyrecordid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogEntryRefundTimeStampByRecordID](#c_housingcataloggetcatalogentryrefundtimestampbyrecordid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogEntryVariantInfo](#c_housingcataloggetcatalogentryvariantinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogSubcategoryInfo](#c_housingcataloggetcatalogsubcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDecorMaxOwnedCount](#c_housingcataloggetdecormaxownedcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDecorTotalOwnedCount](#c_housingcataloggetdecortotalownedcount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetDestroyableInstanceCount](#c_housingcataloggetdestroyableinstancecount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFeaturedBundles](#c_housingcataloggetfeaturedbundles) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFeaturedSmallProducts](#c_housingcataloggetfeaturedsmallproducts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetMarketInfoForDecor](#c_housingcataloggetmarketinfofordecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasFeaturedEntries](#c_housingcataloghasfeaturedentries) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HousingMarketActionAddToCart](#c_housingcataloghousingmarketactionaddtocart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HousingMarketActionClearCart](#c_housingcataloghousingmarketactionclearcart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HousingMarketActionRemoveFromCart](#c_housingcataloghousingmarketactionremovefromcart) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HousingMarketActionViewBundle](#c_housingcataloghousingmarketactionviewbundle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HousingMarketActionViewInStore](#c_housingcataloghousingmarketactionviewinstore) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsPreviewCartItemShown](#c_housingcatalogispreviewcartitemshown) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PromotePreviewDecor](#c_housingcatalogpromotepreviewdecor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestHousingMarketInfoRefresh](#c_housingcatalogrequesthousingmarketinforefresh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RequestHousingMarketRefundInfo](#c_housingcatalogrequesthousingmarketrefundinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchCatalogCategories](#c_housingcatalogsearchcatalogcategories) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SearchCatalogSubcategories](#c_housingcatalogsearchcatalogsubcategories) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetPreviewCartItemShown](#c_housingcatalogsetpreviewcartitemshown) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_HousingCatalog.CreateCatalogSearcher

**Versions:** all flavors `[FRETM]`

```lua
searcher = C_HousingCatalog.CreateCatalogSearcher()
```

> Creates a new instance of a HousingCatalog searcher; This can be used to asynchronously search/filter the HousingCatalog without affecting/being restricted by the filter state of other Housing Catalog UI displays

| Return | Type | Notes |
|---|---|---|
| `searcher` | `HousingCatalogSearcher` |  |

### C_HousingCatalog.DeletePreviewCartDecor

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.DeletePreviewCartDecor(decorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.DestroyEntry

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.DestroyEntry(entryVariantID, destroyAll)
```

> Attempt to delete the entry from storage

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |
| `destroyAll` | `bool` | If true, deletes all entries within the stack; If false, will only delete one |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetAllFilterTagGroups

**Versions:** all flavors `[FRETM]`

```lua
filterTagGroups = C_HousingCatalog.GetAllFilterTagGroups()
```

| Return | Type | Notes |
|---|---|---|
| `filterTagGroups` | [`HousingCatalogFilterTagGroupInfo[]`](HousingCatalogConstants.md#housingcatalogfiltertaggroupinfo) |  |

### C_HousingCatalog.GetAllVariantInfosForEntry

**Versions:** all flavors `[FRETM]`

```lua
variantInfos = C_HousingCatalog.GetAllVariantInfosForEntry(entryID)
```

> Returns variant info for all variants of a given catalog entry; Variants represent different visual modifications of the same base entry (ex: dyed versions)

| Argument | Type | Notes |
|---|---|---|
| `entryID` | [`HousingCatalogEntryID`](HousingCatalogConstants.md#housingcatalogentryid) |  |

| Return | Type | Notes |
|---|---|---|
| `variantInfos` | [`HousingCatalogEntryVariantInfo[]`](#housingcatalogentryvariantinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetBundleInfo

**Versions:** all flavors `[FRETM]`

```lua
bundleInfo = C_HousingCatalog.GetBundleInfo(bundleCatalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `bundleCatalogShopProductID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `bundleInfo` | [`HousingBundleInfo?`](#housingbundleinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCartSizeLimit

**Versions:** all flavors `[FRETM]`

```lua
cartSizeLimit = C_HousingCatalog.GetCartSizeLimit()
```

| Return | Type | Notes |
|---|---|---|
| `cartSizeLimit` | `number` |  |

### C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames

**Versions:** all flavors `[FRETM]`

```lua
categoryName, subcategoryName = C_HousingCatalog.GetCatalogCategoryAndSubcategoryNames(subcategoryID)
```

> If found, returns the names of the parent category and the specified subcategory

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryName` | `string` |  |
| `subcategoryName` | `string` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogCategoryInfo?`](#housingcatalogcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogEntryInfo(entryID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryID` | [`HousingCatalogEntryID`](HousingCatalogConstants.md#housingcatalogentryid) |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo?`](#housingcatalogentryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryInfoByItem

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogEntryInfoByItem(itemInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` | ItemID, name, or link of an item that grants/corresponds to a particular type of housing catalog object (ex: decor) |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo?`](#housingcatalogentryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryInfoByRecordID

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogEntryInfoByRecordID(entryType, recordID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryType` | [`HousingCatalogEntryType`](HousingCatalogConstants.md#housingcatalogentrytype) |  |
| `recordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryInfo?`](#housingcatalogentryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID

**Versions:** all flavors `[FRETM]`

```lua
refundTimeStamp = C_HousingCatalog.GetCatalogEntryRefundTimeStampByRecordID(entryType, recordID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryType` | [`HousingCatalogEntryType`](HousingCatalogConstants.md#housingcatalogentrytype) |  |
| `recordID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `refundTimeStamp` | `time_t?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogEntryVariantInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogEntryVariantInfo(entryVariantID)
```

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogEntryVariantInfo?`](#housingcatalogentryvariantinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetCatalogSubcategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
info = C_HousingCatalog.GetCatalogSubcategoryInfo(subcategoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`HousingCatalogSubcategoryInfo?`](#housingcatalogsubcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetDecorMaxOwnedCount

**Versions:** all flavors `[FRETM]`

```lua
maxOwnedCount = C_HousingCatalog.GetDecorMaxOwnedCount()
```

> Returns the maximum total number of decor that can be in storage/in the house chest; Note that not all decor entries in storage count towards this limit (see GetDecorTotalOwnedCount)

| Return | Type | Notes |
|---|---|---|
| `maxOwnedCount` | `number` |  |

### C_HousingCatalog.GetDecorTotalOwnedCount

**Versions:** all flavors `[FRETM]`

```lua
totalOwnedCount, exemptDecorCount = C_HousingCatalog.GetDecorTotalOwnedCount()
```

| Return | Type | Notes |
|---|---|---|
| `totalOwnedCount` | `number` | The total number of owned decor in storage, including both exempt and non-exempt decor |
| `exemptDecorCount` | `number` | The number of decor that do not count against the max storage limit |

### C_HousingCatalog.GetDestroyableInstanceCount

**Versions:** all flavors `[FRETM]`

```lua
destroyableInstanceCount = C_HousingCatalog.GetDestroyableInstanceCount(entryVariantID)
```

> Returns the number of instances that can be to be destroyed in storage; These instances count towards the max storage limit

| Argument | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

| Return | Type | Notes |
|---|---|---|
| `destroyableInstanceCount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.GetFeaturedBundles

**Versions:** all flavors `[FRETM]`

```lua
bundleInfos = C_HousingCatalog.GetFeaturedBundles()
```

| Return | Type | Notes |
|---|---|---|
| `bundleInfos` | [`HousingBundleInfo[]`](#housingbundleinfo) |  |

### C_HousingCatalog.GetFeaturedSmallProducts

**Versions:** all flavors `[FRETM]`

```lua
infos = C_HousingCatalog.GetFeaturedSmallProducts()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`HousingFeaturedSmallProductInfo[]`](#housingfeaturedsmallproductinfo) |  |

### C_HousingCatalog.GetMarketInfoForDecor

**Versions:** all flavors `[FRETM]`

```lua
marketInfo = C_HousingCatalog.GetMarketInfoForDecor(decorID)
```

> Returns market info for a specific decor. This is decor-only for now but should be extended to support entry type and recordID generically

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `marketInfo` | [`HousingMarketInfo?`](#housingmarketinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.HasFeaturedEntries

**Versions:** all flavors `[FRETM]`

```lua
hasEntries = C_HousingCatalog.HasFeaturedEntries()
```

| Return | Type | Notes |
|---|---|---|
| `hasEntries` | `bool` |  |

### C_HousingCatalog.HousingMarketActionAddToCart

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.HousingMarketActionAddToCart(productID, withPreview)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |
| `withPreview` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingCatalog.HousingMarketActionClearCart

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.HousingMarketActionClearCart()
```

Flags: `HasRestrictions`

### C_HousingCatalog.HousingMarketActionRemoveFromCart

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.HousingMarketActionRemoveFromCart(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingCatalog.HousingMarketActionViewBundle

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.HousingMarketActionViewBundle(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingCatalog.HousingMarketActionViewInStore

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.HousingMarketActionViewInStore(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_HousingCatalog.IsPreviewCartItemShown

**Versions:** all flavors `[FRETM]`

```lua
isShown = C_HousingCatalog.IsPreviewCartItemShown(decorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `isShown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.PromotePreviewDecor

**Versions:** all flavors `[FRETM]`

```lua
success = C_HousingCatalog.PromotePreviewDecor(decorID, previewDecorGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |
| `previewDecorGUID` | `WOWGUID` |  |

| Return | Type | Notes |
|---|---|---|
| `success` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.RequestHousingMarketInfoRefresh

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.RequestHousingMarketInfoRefresh()
```

### C_HousingCatalog.RequestHousingMarketRefundInfo

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.RequestHousingMarketRefundInfo()
```

### C_HousingCatalog.SearchCatalogCategories

**Versions:** all flavors `[FRETM]`

```lua
categoryIDs = C_HousingCatalog.SearchCatalogCategories(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`HousingCategorySearchInfo`](#housingcategorysearchinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `categoryIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.SearchCatalogSubcategories

**Versions:** all flavors `[FRETM]`

```lua
subcategoryIDs = C_HousingCatalog.SearchCatalogSubcategories(searchParams)
```

| Argument | Type | Notes |
|---|---|---|
| `searchParams` | [`HousingCategorySearchInfo`](#housingcategorysearchinfo) |  |

| Return | Type | Notes |
|---|---|---|
| `subcategoryIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HousingCatalog.SetPreviewCartItemShown

**Versions:** all flavors `[FRETM]`

```lua
C_HousingCatalog.SetPreviewCartItemShown(decorGUID, shown)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `shown` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [HOUSING_CATALOG_CATEGORY_UPDATED](#housing_catalog_category_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_CATALOG_SUBCATEGORY_UPDATED](#housing_catalog_subcategory_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_ADD_TO_PREVIEW_LIST](#housing_decor_add_to_preview_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD](#housing_decor_preview_list_remove_from_world) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_DECOR_PREVIEW_LIST_UPDATED](#housing_decor_preview_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_REFUND_LIST_UPDATED](#housing_refund_list_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_STORAGE_ENTRY_UPDATED](#housing_storage_entry_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HOUSING_STORAGE_UPDATED](#housing_storage_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |

### HOUSING_CATALOG_CATEGORY_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

Flags: `UniqueEvent`

### HOUSING_CATALOG_SUBCATEGORY_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `subcategoryID` | `number` |  |

Flags: `UniqueEvent`

### HOUSING_DECOR_ADD_TO_PREVIEW_LIST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `previewItemData` | [`HousingPreviewItemData`](#housingpreviewitemdata) |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PREVIEW_LIST_REMOVE_FROM_WORLD

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |

Flags: `SynchronousEvent`

### HOUSING_DECOR_PREVIEW_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_REFUND_LIST_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### HOUSING_STORAGE_ENTRY_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |

Flags: `UniqueEvent`

### HOUSING_STORAGE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### HousingBundleDecorEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `decorID` | `number` |  |
| `quantity` | `number` |  |

### HousingBundleInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `productID` | `number` |  |
| `price` | `number` |  |
| `originalPrice` | `number?` |  |
| `nonDecorProducts` | `number[]` |  |
| `decorEntries` | [`HousingBundleDecorEntryInfo[]`](#housingbundledecorentryinfo) |  |
| `canPreview` | `bool` | default `True`; Bundles containing non-decor items cannot be previewed |

### HousingCatalogCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `orderIndex` | `number` |  |
| `name` | `cstring?` |  |
| `icon` | `textureAtlas?` |  |
| `subcategoryIDs` | `number[]` |  |
| `anyStoredEntries` | `bool` | True if the player owns anything that falls under this category |

### HousingCatalogEntryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `recordID` | `number` |  |
| `entryType` | [`HousingCatalogEntryType`](HousingCatalogConstants.md#housingcatalogentrytype) |  |
| `itemID` | `number?` |  |
| `name` | `cstring` |  |
| `asset` | `ModelAsset?` | 3D model asset for displaying in the UI; May be nil if the entry doesn't have a model, or has one that isn't supported by UI model scenes |
| `iconTexture` | `FileAsset?` | Entry icon in the form of a texture file; Catalog entries should have either this OR an iconAtlas set |
| `iconAtlas` | `textureAtlas?` | Entry icon in the form a texture atlas element; Catalog entries should have either this OR an iconTexture set |
| `uiModelSceneID` | `number?` | Specific UI model scene ID to use when previewing this entry's 3D model; If not set, the default catalog model scene is used |
| `categoryIDs` | `number[]` |  |
| `subcategoryIDs` | `number[]` |  |
| `dataTagsByID` | `LuaValueVariant` | Simple localized 'tag' strings that are primarily used for things like categorization and filtering |
| `size` | [`HousingCatalogEntrySize`](HousingCatalogConstants.md#housingcatalogentrysize) |  |
| `placementCost` | `number` | How much of the applicable budget placing this entry would cost (if any) |
| `totalNumStored` | `number` | The total number of instances of this entry that exist in storage across all variants; Does not include unredeemed instances (see remainingRedeemable) |
| `remainingRedeemable` | `number` | The number of unredeemed instances of this entry that exist in storage; Some auto-awarded housing objects are granted in this 'lazily-instantiated' way, and will be 'redeemed' on first being placed |
| `totalNumPlaced` | `number` | The total number of instances of this entry that have been placed across all of the player's houses and plots, across all variants |
| `destroyableInstanceCount` | `number` | The number of instances that can be destroyed for this entry. |
| `isUniqueTrophy` | `bool` | This decor is flagged to display as a unique trophy item. |
| `isAllowedOutdoors` | `bool` | True if this entry is something that is allowed to be placed outside, within a plot |
| `isAllowedIndoors` | `bool` | True if this entry is something that is allowed to be placed indoors, within a house interior |
| `canCustomize` | `bool` | True if this entry is something that can be customized; Kinds of customization vary depending on the entry type |
| `isPrefab` | `bool` |  |
| `quality` | [`ItemQuality?`](ItemQualities.md#itemquality) |  |
| `firstAcquisitionBonus` | `number` | House XP that can be gained upon acquiring this entry for the first time |
| `sourceText` | `cstring` | Describes specific sources this entry may be gained from; Faction-specific sources may or may not be included based on the current player's faction |

> Base information about an object in the Catalog; For info for a specific owned stack of this object, see HousingCatalogEntryVariantInfo
### HousingCatalogEntryVariantInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |
| `numStored` | `number` | The number of instances of this specific variant that exist in storage |
| `dyeSlots` | [`HousingDecorDyeSlot[]`](HousingDecorShared.md#housingdecordyeslot) | Dye slot information for this variant; Empty for entries that can't be dyed |

> Represents a single stack of instances of an object in the Catalog, that are all of a specific variation; For example, a stack of undyed chairs, or blue-dyed tables
### HousingCatalogSubcategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `orderIndex` | `number` |  |
| `parentCategoryID` | `number` |  |
| `name` | `cstring?` |  |
| `icon` | `textureAtlas?` |  |
| `anyStoredEntries` | `bool` | True if the player owns anything that falls under this subcategory |

### HousingCategorySearchInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `withStoredEntriesOnly` | `bool` | default `False`; If true, search will only return categories/subcategories that the player has something stored under |
| `includeFeaturedCategory` | `bool` | default `False` |
| `editorModeContext` | [`HouseEditorMode?`](PlayerHousingConstants.md#houseeditormode) | If set, will restrict results to only categories associated with/used by this Editor Mode |

### HousingFeaturedSmallProductInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `entryVariantID` | [`HousingCatalogEntryVariantID?`](HousingCatalogConstants.md#housingcatalogentryvariantid) |  |
| `productID` | `number` |  |
| `price` | `number` |  |
| `originalPrice` | `number?` |  |
| `canPreview` | `bool` |  |

### HousingMarketInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `price` | `number` |  |
| `productID` | `number` |  |
| `bundleIDs` | `number[]` |  |

### HousingPreviewItemData

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID?` |  |
| `productID` | `number?` |  |
| `bundleCatalogShopProductID` | `number?` |  |
| `isBundleParent` | `bool` |  |
| `isBundleChild` | `bool` |  |
| `id` | `number` |  |
| `decorID` | `number` |  |
| `name` | `string` |  |
| `icon` | `number` |  |
| `price` | `number` |  |
| `salePrice` | `number?` |  |
