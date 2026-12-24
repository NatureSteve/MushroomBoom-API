# C_CatalogShop

- **Present in:** all flavors
- **Namespace:** `C_CatalogShop` (functions are called as `C_CatalogShop.Name(...)`)
- **Blizzard system name(s):** CatalogShop
- **Source file(s):** `CatalogShopDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BulkPurchaseProducts](#c_catalogshopbulkpurchaseproducts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BulkRefundDecors](#c_catalogshopbulkrefunddecors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BypassAchievementRequirement](#c_catalogshopbypassachievementrequirement) | · | ✓ | · | · | · |
| [CloseCatalogShopInteraction](#c_catalogshopclosecatalogshopinteraction) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ConfirmHousingPurchase](#c_catalogshopconfirmhousingpurchase) | ✓ | · | ✓ | ✓ | ✓ |
| [ConfirmVCProductPurchase](#c_catalogshopconfirmvcproductpurchase) | · | ✓ | · | · | · |
| [FindBestCurrencyProductForNeededAmount](#c_catalogshopfindbestcurrencyproductforneededamount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableCategoryIDs](#c_catalogshopgetavailablecategoryids) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetAvailableTransmogRaceInfos](#c_catalogshopgetavailabletransmograceinfos) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCatalogShopProductDisplayInfo](#c_catalogshopgetcatalogshopproductdisplayinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryInfo](#c_catalogshopgetcategoryinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCategorySectionInfo](#c_catalogshopgetcategorysectioninfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFailureInfo](#c_catalogshopgetfailureinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetFirstCategoryByProductID](#c_catalogshopgetfirstcategorybyproductid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetNewProducts](#c_catalogshopgetnewproducts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductAvailabilityTimeRemainingSecs](#c_catalogshopgetproductavailabilitytimeremainingsecs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductIDsForBundle](#c_catalogshopgetproductidsforbundle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductIDsForCategory](#c_catalogshopgetproductidsforcategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductIDsForCategorySection](#c_catalogshopgetproductidsforcategorysection) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductInfo](#c_catalogshopgetproductinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetProductSortOrder](#c_catalogshopgetproductsortorder) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetRefundableDecors](#c_catalogshopgetrefundabledecors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSectionIDsForCategory](#c_catalogshopgetsectionidsforcategory) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetSelectionGroupInfo](#c_catalogshopgetselectiongroupinfo) | · | ✓ | · | · | · |
| [GetSpellVisualInfoForMount](#c_catalogshopgetspellvisualinfoformount) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVCProductInfos](#c_catalogshopgetvcproductinfos) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetVirtualCurrencyBalance](#c_catalogshopgetvirtualcurrencybalance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [HasNewProducts](#c_catalogshophasnewproducts) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsFinishedLoadingVirtualCurrencies](#c_catalogshopisfinishedloadingvirtualcurrencies) | · | ✓ | · | · | · |
| [IsProductIncludedInAnyBundle](#c_catalogshopisproductincludedinanybundle) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsShop2Enabled](#c_catalogshopisshop2enabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnLegalDisclaimerClicked](#c_catalogshoponlegaldisclaimerclicked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OnLegalPersonalizedOptOutClicked](#c_catalogshoponlegalpersonalizedoptoutclicked) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenCatalogShopInteractionFromHouse](#c_catalogshopopencatalogshopinteractionfromhouse) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [OpenCatalogShopInteractionFromRewards](#c_catalogshopopencatalogshopinteractionfromrewards) | · | ✓ | · | · | · |
| [OpenCatalogShopInteractionFromShop](#c_catalogshopopencatalogshopinteractionfromshop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ProductDisplayedTelemetry](#c_catalogshopproductdisplayedtelemetry) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ProductSelectedTelemetry](#c_catalogshopproductselectedtelemetry) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PurchaseProduct](#c_catalogshoppurchaseproduct) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PurchaseProductWithSelectedProducts](#c_catalogshoppurchaseproductwithselectedproducts) | · | ✓ | · | · | · |
| [RefreshRefundableDecors](#c_catalogshoprefreshrefundabledecors) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RefreshVirtualCurrencyBalance](#c_catalogshoprefreshvirtualcurrencybalance) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldDisplayUsesTemporaryCharactersWarningText](#c_catalogshopshoulddisplayusestemporarycharacterswarningtext) | · | ✓ | · | · | · |
| [ShouldShowHousingWarning](#c_catalogshopshouldshowhousingwarning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [StartHousingVCPurchaseConfirmation](#c_catalogshopstarthousingvcpurchaseconfirmation) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ValidateOverrideShopInteraction](#c_catalogshopvalidateoverrideshopinteraction) | · | ✓ | · | · | · |

### C_CatalogShop.BulkPurchaseProducts

**Versions:** all flavors `[FRETM]`

```lua
canPurchaseProducts = C_CatalogShop.BulkPurchaseProducts(productIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `productIDs` | `number[]` |  |

| Return | Type | Notes |
|---|---|---|
| `canPurchaseProducts` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.BulkRefundDecors

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.BulkRefundDecors(decorGUIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `decorGUIDs` | `WOWGUID[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.BypassAchievementRequirement

**Versions:** Retail `[-R---]`

```lua
force = C_CatalogShop.BypassAchievementRequirement()
```

| Return | Type | Notes |
|---|---|---|
| `force` | `bool` |  |

### C_CatalogShop.CloseCatalogShopInteraction

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.CloseCatalogShopInteraction()
```

### C_CatalogShop.ConfirmHousingPurchase

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

```lua
C_CatalogShop.ConfirmHousingPurchase(productIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `productIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ConfirmVCProductPurchase

**Versions:** Retail `[-R---]`

```lua
C_CatalogShop.ConfirmVCProductPurchase(productIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `productIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.FindBestCurrencyProductForNeededAmount

**Versions:** all flavors `[FRETM]`

```lua
vcProductID = C_CatalogShop.FindBestCurrencyProductForNeededAmount(vcCurrencyCode, amountNeeded)
```

| Argument | Type | Notes |
|---|---|---|
| `vcCurrencyCode` | `string` |  |
| `amountNeeded` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `vcProductID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetAvailableCategoryIDs

**Versions:** all flavors `[FRETM]`

```lua
categoryIDs = C_CatalogShop.GetAvailableCategoryIDs()
```

| Return | Type | Notes |
|---|---|---|
| `categoryIDs` | `number[]` |  |

### C_CatalogShop.GetAvailableTransmogRaceInfos

**Versions:** all flavors `[FRETM]`

```lua
raceIDs = C_CatalogShop.GetAvailableTransmogRaceInfos()
```

| Return | Type | Notes |
|---|---|---|
| `raceIDs` | [`AvailableRaceInfo[]`](#availableraceinfo) |  |

### C_CatalogShop.GetCatalogShopProductDisplayInfo

**Versions:** all flavors `[FRETM]`

```lua
item = C_CatalogShop.GetCatalogShopProductDisplayInfo(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `item` | [`CatalogShopProductDisplayInfo`](#catalogshopproductdisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetCategoryInfo

**Versions:** all flavors `[FRETM]`

```lua
categoryInfo = C_CatalogShop.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryInfo` | [`CatalogShopCategoryInfo`](#catalogshopcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetCategorySectionInfo

**Versions:** all flavors `[FRETM]`

```lua
sectionInfo = C_CatalogShop.GetCategorySectionInfo(categoryID, sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sectionInfo` | [`CatalogShopSectionInfo`](#catalogshopsectioninfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetFailureInfo

**Versions:** all flavors `[FRETM]`

```lua
errorResultEnum, errorResultRaw = C_CatalogShop.GetFailureInfo()
```

| Return | Type | Notes |
|---|---|---|
| `errorResultEnum` | `StoreError?` |  |
| `errorResultRaw` | `number?` |  |

### C_CatalogShop.GetFirstCategoryByProductID

**Versions:** all flavors `[FRETM]`

```lua
categoryInfo = C_CatalogShop.GetFirstCategoryByProductID(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryInfo` | [`CatalogShopCategoryInfo?`](#catalogshopcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetNewProducts

**Versions:** all flavors `[FRETM]`

```lua
newProducts = C_CatalogShop.GetNewProducts()
```

| Return | Type | Notes |
|---|---|---|
| `newProducts` | `number[]` |  |

### C_CatalogShop.GetProductAvailabilityTimeRemainingSecs

**Versions:** all flavors `[FRETM]`

```lua
timeRemainingSecs = C_CatalogShop.GetProductAvailabilityTimeRemainingSecs(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `timeRemainingSecs` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForBundle

**Versions:** all flavors `[FRETM]`

```lua
childIDs = C_CatalogShop.GetProductIDsForBundle(bundleProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `bundleProductID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `childIDs` | [`CatalogShopBundleChildInfo[]`](#catalogshopbundlechildinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForCategory

**Versions:** all flavors `[FRETM]`

```lua
productIDs = C_CatalogShop.GetProductIDsForCategory(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `productIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductIDsForCategorySection

**Versions:** all flavors `[FRETM]`

```lua
productIDs = C_CatalogShop.GetProductIDsForCategorySection(categoryID, sectionID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `productIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetProductInfo

**Versions:** all flavors `[FRETM]`

```lua
productInfo = C_CatalogShop.GetProductInfo(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `productInfo` | [`CatalogShopProductInfo?`](#catalogshopproductinfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CatalogShop.GetProductSortOrder

**Versions:** all flavors `[FRETM]`

```lua
sortOrder = C_CatalogShop.GetProductSortOrder(categoryID, sectionID, productID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |
| `sectionID` | `number` |  |
| `productID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sortOrder` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetRefundableDecors

**Versions:** all flavors `[FRETM]`

```lua
refundableDecorInfos, minTimeRemainingSeconds = C_CatalogShop.GetRefundableDecors(productIdFilterOpt?)
```

| Argument | Type | Notes |
|---|---|---|
| `productIdFilterOpt` | `number?` |  |

| Return | Type | Notes |
|---|---|---|
| `refundableDecorInfos` | [`RefundableDecorInfo[]`](#refundabledecorinfo) |  |
| `minTimeRemainingSeconds` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetSectionIDsForCategory

**Versions:** all flavors `[FRETM]`

```lua
sectionIDs = C_CatalogShop.GetSectionIDsForCategory(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `sectionIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetSelectionGroupInfo

**Versions:** Retail `[-R---]`

```lua
selectionGroups = C_CatalogShop.GetSelectionGroupInfo(bundleProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `bundleProductID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `selectionGroups` | [`CatalogShopSelectionGroupInfo[]`](#catalogshopselectiongroupinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetSpellVisualInfoForMount

**Versions:** all flavors `[FRETM]`

```lua
spellVisualInfo = C_CatalogShop.GetSpellVisualInfoForMount(spellVisualID)
```

| Argument | Type | Notes |
|---|---|---|
| `spellVisualID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `spellVisualInfo` | [`CatalogShopSpellVisualInfo`](#catalogshopspellvisualinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.GetVCProductInfos

**Versions:** all flavors `[FRETM]`

```lua
vcProductInfos = C_CatalogShop.GetVCProductInfos()
```

| Return | Type | Notes |
|---|---|---|
| `vcProductInfos` | [`CatalogShopVCProductInfo[]`](#catalogshopvcproductinfo) |  |

### C_CatalogShop.GetVirtualCurrencyBalance

**Versions:** all flavors `[FRETM]`

```lua
balance = C_CatalogShop.GetVirtualCurrencyBalance(currencyCode)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

| Return | Type | Notes |
|---|---|---|
| `balance` | `string?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.HasNewProducts

**Versions:** all flavors `[FRETM]`

```lua
hasNewProducts = C_CatalogShop.HasNewProducts()
```

| Return | Type | Notes |
|---|---|---|
| `hasNewProducts` | `bool` |  |

### C_CatalogShop.IsFinishedLoadingVirtualCurrencies

**Versions:** Retail `[-R---]`

```lua
isDone = C_CatalogShop.IsFinishedLoadingVirtualCurrencies()
```

| Return | Type | Notes |
|---|---|---|
| `isDone` | `bool` |  |

### C_CatalogShop.IsProductIncludedInAnyBundle

**Versions:** all flavors `[FRETM]`

```lua
isIncludedInAnyBundle = C_CatalogShop.IsProductIncludedInAnyBundle(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isIncludedInAnyBundle` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.IsShop2Enabled

**Versions:** all flavors `[FRETM]`

```lua
value = C_CatalogShop.IsShop2Enabled()
```

| Return | Type | Notes |
|---|---|---|
| `value` | `bool?` |  |

### C_CatalogShop.OnLegalDisclaimerClicked

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.OnLegalDisclaimerClicked(catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.OnLegalPersonalizedOptOutClicked

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.OnLegalPersonalizedOptOutClicked()
```

### C_CatalogShop.OpenCatalogShopInteractionFromHouse

**Versions:** all flavors `[FRETM]`

```lua
shoppingSessionUUIDStr = C_CatalogShop.OpenCatalogShopInteractionFromHouse()
```

| Return | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` |  |

### C_CatalogShop.OpenCatalogShopInteractionFromRewards

**Versions:** Retail `[-R---]`

```lua
shoppingSessionUUIDStr = C_CatalogShop.OpenCatalogShopInteractionFromRewards()
```

| Return | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` |  |

### C_CatalogShop.OpenCatalogShopInteractionFromShop

**Versions:** all flavors `[FRETM]`

```lua
shoppingSessionUUIDStr = C_CatalogShop.OpenCatalogShopInteractionFromShop()
```

| Return | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string` |  |

### C_CatalogShop.ProductDisplayedTelemetry

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.ProductDisplayedTelemetry(categoryId, sectionId, catalogShopProductID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryId` | `number` |  |
| `sectionId` | `number` |  |
| `catalogShopProductID` | `number` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CatalogShop.ProductSelectedTelemetry

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.ProductSelectedTelemetry(categoryId, sectionId, catalogShopProductID, wasCodeSelection)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryId` | `number` |  |
| `sectionId` | `number` |  |
| `catalogShopProductID` | `number` |  |
| `wasCodeSelection` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_CatalogShop.PurchaseProduct

**Versions:** all flavors `[FRETM]`

```lua
canPurchase = C_CatalogShop.PurchaseProduct(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canPurchase` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.PurchaseProductWithSelectedProducts

**Versions:** Retail `[-R---]`

```lua
canPurchase = C_CatalogShop.PurchaseProductWithSelectedProducts(productID, selectedProductIDs?)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |
| `selectedProductIDs` | `number[]?` |  |

| Return | Type | Notes |
|---|---|---|
| `canPurchase` | `bool` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.RefreshRefundableDecors

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.RefreshRefundableDecors()
```

### C_CatalogShop.RefreshVirtualCurrencyBalance

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.RefreshVirtualCurrencyBalance(currencyCode)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText

**Versions:** Retail `[-R---]`

```lua
shouldShow = C_CatalogShop.ShouldDisplayUsesTemporaryCharactersWarningText(catalogShopProductId)
```

| Argument | Type | Notes |
|---|---|---|
| `catalogShopProductId` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ShouldShowHousingWarning

**Versions:** all flavors `[FRETM]`

```lua
shouldShowHousingWarning = C_CatalogShop.ShouldShowHousingWarning()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShowHousingWarning` | `bool` |  |

### C_CatalogShop.StartHousingVCPurchaseConfirmation

**Versions:** all flavors `[FRETM]`

```lua
C_CatalogShop.StartHousingVCPurchaseConfirmation(productID)
```

| Argument | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CatalogShop.ValidateOverrideShopInteraction

**Versions:** Retail `[-R---]`

```lua
isValid = C_CatalogShop.ValidateOverrideShopInteraction(shoppingSessionUUIDStr?)
```

| Argument | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string?` |  |

| Return | Type | Notes |
|---|---|---|
| `isValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BULK_PURCHASE_RESULT_RECEIVED](#bulk_purchase_result_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BULK_REFUND_RESULT_RECEIVED](#bulk_refund_result_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_ADD_PENDING_PRODUCT](#catalog_shop_add_pending_product) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_DATA_REFRESH](#catalog_shop_data_refresh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_DISABLED](#catalog_shop_disabled) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_FETCH_FAILURE](#catalog_shop_fetch_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_FETCH_SUCCESS](#catalog_shop_fetch_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT](#catalog_shop_open_simple_checkout) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_PURCHASE_SUCCESS](#catalog_shop_purchase_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_REBUILD_SCROLL_BOX](#catalog_shop_rebuild_scroll_box) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED](#catalog_shop_refundable_decors_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_REMOVE_PENDING_PRODUCT](#catalog_shop_remove_pending_product) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_RESULT_ERROR](#catalog_shop_result_error) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH](#catalog_shop_specific_product_refresh) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE](#catalog_shop_virtual_currency_balance_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE](#catalog_shop_virtual_currency_balance_update_failure) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SET_SEEN_PRODUCTS](#set_seen_products) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_NEW_PRODUCT_NOTIFICATION](#show_new_product_notification) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BULK_PURCHASE_RESULT_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`BulkPurchaseResult`](BattlepayConstants.md#bulkpurchaseresult) |  |
| `productResults` | [`BulkPurchaseIndividualProductResult[]`](#bulkpurchaseindividualproductresult) |  |
| `bestTopUpProductID` | `number?` |  |
| `totalCost` | `number?` |  |

Flags: `SynchronousEvent`

### BULK_REFUND_RESULT_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`BulkRefundResult`](BattlepayConstants.md#bulkrefundresult) |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_ADD_PENDING_PRODUCT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_DATA_REFRESH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string?` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_DISABLED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CATALOG_SHOP_FETCH_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string?` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_FETCH_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `shoppingSessionUUIDStr` | `string?` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_OPEN_SIMPLE_CHECKOUT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `checkoutID` | `number` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_PURCHASE_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_REBUILD_SCROLL_BOX

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CATALOG_SHOP_REFUNDABLE_DECORS_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CATALOG_SHOP_REMOVE_PENDING_PRODUCT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_RESULT_ERROR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CATALOG_SHOP_SPECIFIC_PRODUCT_REFRESH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |
| `balance` | `string` |  |

Flags: `SynchronousEvent`

### CATALOG_SHOP_VIRTUAL_CURRENCY_BALANCE_UPDATE_FAILURE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `currencyCode` | `string` |  |

Flags: `SynchronousEvent`

### SET_SEEN_PRODUCTS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `productIds` | `number[]` |  |

Flags: `SynchronousEvent`

### SHOW_NEW_PRODUCT_NOTIFICATION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AvailableRaceInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `raceID` | `number` |  |
| `displayName` | `string` |  |

### BulkPurchaseIndividualProductResult

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `recordId` | `number` |  |
| `parentProductId` | `number?` |  |
| `entitlementId` | `string` |  |
| `externalTransactionId` | `string` |  |
| `status` | [`SimpleOrderStatus`](BattlepayConstants.md#simpleorderstatus) |  |

### CatalogShopBundleChildInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `childProductID` | `number` |  |
| `displayOrder` | `number` |  |
| `quantityInBundle` | `number` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `childProductID` | `number` |  |
| `displayOrder` | `number` |  |
| `quantityInBundle` | `number` |  |
| `selectionConstraint` | [`SelectionConstraint?`](CatalogShopConstants.md#selectionconstraint) |  |

### CatalogShopCategoryInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `string` |  |
| `iconTexture` | `string` |  |
| `linkTag` | `string` |  |
| `isDisabled` | `bool` |  |
| `showPersistentRefundButton` | `bool` |  |

### CatalogShopProductDisplayInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `defaultPreviewModelSceneID` | `number` |  |
| `defaultCardModelSceneID` | `number` |  |
| `defaultWideCardModelSceneID` | `number` |  |
| `itemID` | `number` |  |
| `overridePreviewModelSceneID` | `number?` |  |
| `overrideCardModelSceneID` | `number?` |  |
| `overrideWideCardModelSceneID` | `number?` |  |
| `creatureDisplayInfoIDs` | `number[]` |  |
| `spellVisualIDs` | `number[]` |  |
| `mainHandItemModifiedAppearanceID` | `number?` |  |
| `offHandItemModifiedAppearanceID` | `number?` |  |
| `itemModifiedAppearanceIDs` | `number[]` |  |
| `iconFileDataID` | `number?` |  |
| `iconTextureKit` | `textureKit?` |  |
| `productType` | `string?` |  |
| `itemDescription` | `string?` |  |
| `hasUnknownLicense` | `bool` |  |
| `productPMTURL` | `string?` |  |
| `additionalProductPMTURLs` | `string[]` |  |
| `otherProductImageAtlasName` | `string?` |  |
| `otherProductGameTitleBaseTag` | `string?` |  |
| `otherProductGameType` | `string?` |  |
| `customLoopingSoundStart` | `number?` |  |
| `customLoopingSoundMiddle` | `number?` |  |
| `customLoopingSoundEnd` | `number?` |  |
| `specialActorID_1` | `string?` |  |
| `specialActorID_2` | `string?` |  |
| `specialActorID_3` | `string?` |  |
| `specialActorID_4` | `string?` |  |
| `specialActorID_5` | `string?` |  |
| `gameFlavorID` | `number?` |  |
| `decorFileDataID` | `number?` |  |
| `quantity` | `number?` |  |
| `houseTextureAtlas` | `textureAtlas?` |  |

### CatalogShopProductInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |
| `name` | `string` |  |
| `type` | `string?` |  |
| `description` | `string` |  |
| `iconTexture` | `string` |  |
| `isFullyOwned` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `refundable` | `bool` |  |
| `price` | `string` |  |
| `originalPrice` | `string` |  |
| `discountPercentage` | `number` |  |
| `itemID` | `number` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | [`CatalogShopSubItemInfo[]`](#catalogshopsubiteminfo) |  |
| `subItemsLoaded` | `bool` |  |
| `backgroundTexture` | `string` |  |
| `foregroundTexture` | `string?` |  |
| `smallCardBGTexture` | `string?` |  |
| `smallCardFGTexture` | `string?` |  |
| `wideCardBGTexture` | `string?` |  |
| `wideCardFGTexture` | `string?` |  |
| `previewIconTexture` | `string?` |  |
| `optionalWideCardBackgroundTexture` | `string?` |  |
| `isBundle` | `bool` |  |
| `bundleChildrenSize` | `number` |  |
| `licenseTermType` | `number` |  |
| `licenseTermDuration` | `number` |  |
| `virtualCurrencies` | [`CatalogShopVirtualCurrency[]`](#catalogshopvirtualcurrency) |  |
| `isHidden` | `bool` |  |
| `isMystery` | `bool` |  |
| `hasPendingOrders` | `bool` |  |
| `numBundleDetailCards` | `number` |  |
| `isDynamicallyDiscounted` | `bool` |  |
| `shouldShowOriginalPrice` | `bool` |  |
| `wideCardBGOverrideProductURL` | `string?` |  |
| `previewBGOverrideProductURL` | `string?` |  |
| `previewSmallBGOverrideProductURL` | `string?` |  |
| `decorQuantity` | [`DecorQuantity?`](#decorquantity) |  |
| `isVCProduct` | `bool` |  |
| `containsHousingItem` | `bool` |  |
| `deferredGameTimeDays` | `number` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |
| `name` | `string` |  |
| `type` | `string?` |  |
| `description` | `string` |  |
| `iconTexture` | `string` |  |
| `isFullyOwned` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `refundable` | `bool` |  |
| `price` | `string` |  |
| `originalPrice` | `string` |  |
| `discountPercentage` | `number` |  |
| `itemID` | `number` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | [`CatalogShopSubItemInfo[]`](#catalogshopsubiteminfo) |  |
| `subItemsLoaded` | `bool` |  |
| `backgroundTexture` | `string` |  |
| `foregroundTexture` | `string?` |  |
| `smallCardBGTexture` | `string?` |  |
| `smallCardFGTexture` | `string?` |  |
| `wideCardBGTexture` | `string?` |  |
| `wideCardFGTexture` | `string?` |  |
| `previewIconTexture` | `string?` |  |
| `optionalWideCardBackgroundTexture` | `string?` |  |
| `isBundle` | `bool` |  |
| `bundleChildrenSize` | `number` |  |
| `licenseTermType` | `number` |  |
| `licenseTermDuration` | `number` |  |
| `virtualCurrencies` | [`CatalogShopVirtualCurrency[]`](#catalogshopvirtualcurrency) |  |
| `isHidden` | `bool` |  |
| `isMystery` | `bool` |  |
| `hasPendingOrders` | `bool` |  |
| `numBundleDetailCards` | `number` |  |
| `isDynamicallyDiscounted` | `bool` |  |
| `shouldShowOriginalPrice` | `bool` |  |
| `wideCardBGOverrideProductURL` | `string?` |  |
| `previewBGOverrideProductURL` | `string?` |  |
| `previewSmallBGOverrideProductURL` | `string?` |  |
| `decorQuantity` | [`DecorQuantity?`](#decorquantity) |  |
| `isVCProduct` | `bool` |  |
| `containsHousingItem` | `bool` |  |
| `deferredGameTimeDays` | `number` |  |
| `vcCurrencyCode` | `string?` |  |
| `hasAllRequiredAchievements` | `bool?` |  |
| `missingAchievementName` | `string?` |  |
| `doNotShowWebString` | `bool` |  |
| `purchaseEligibility` | [`CatalogShopPurchaseEligibility`](CatalogShopConstants.md#catalogshoppurchaseeligibility) |  |
| `purchaseEligibilityText` | `string?` |  |

**In Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `catalogShopProductID` | `number` |  |
| `name` | `string` |  |
| `type` | `string?` |  |
| `description` | `string` |  |
| `iconTexture` | `string` |  |
| `isFullyOwned` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `refundable` | `bool` |  |
| `price` | `string` |  |
| `originalPrice` | `string` |  |
| `discountPercentage` | `number` |  |
| `itemID` | `number` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | [`CatalogShopSubItemInfo[]`](#catalogshopsubiteminfo) |  |
| `subItemsLoaded` | `bool` |  |
| `backgroundTexture` | `string` |  |
| `foregroundTexture` | `string?` |  |
| `smallCardBGTexture` | `string?` |  |
| `smallCardFGTexture` | `string?` |  |
| `wideCardBGTexture` | `string?` |  |
| `wideCardFGTexture` | `string?` |  |
| `previewIconTexture` | `string?` |  |
| `optionalWideCardBackgroundTexture` | `string?` |  |
| `isBundle` | `bool` |  |
| `bundleChildrenSize` | `number` |  |
| `licenseTermType` | `number` |  |
| `licenseTermDuration` | `number` |  |
| `virtualCurrencies` | [`CatalogShopVirtualCurrency[]`](#catalogshopvirtualcurrency) |  |
| `isHidden` | `bool` |  |
| `isMystery` | `bool` |  |
| `hasPendingOrders` | `bool` |  |
| `numBundleDetailCards` | `number` |  |
| `isDynamicallyDiscounted` | `bool` |  |
| `shouldShowOriginalPrice` | `bool` |  |
| `wideCardBGOverrideProductURL` | `string?` |  |
| `previewBGOverrideProductURL` | `string?` |  |
| `previewSmallBGOverrideProductURL` | `string?` |  |
| `decorQuantity` | [`DecorQuantity?`](#decorquantity) |  |
| `isVCProduct` | `bool` |  |
| `containsHousingItem` | `bool` |  |

### CatalogShopSectionInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `string` |  |
| `parentCatalogShopCategoryInfoID` | `number?` |  |
| `cardType` | `string?` |  |
| `scrollGridSize` | `number?` |  |
| `shouldShowRecommendationOptOutDisclaimer` | `bool` |  |

### CatalogShopSelectionGroupInfo

*Structure* · **Versions:** Retail `[-R---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `description` | `string` |  |
| `quantity` | `number` |  |
| `inclusionMode` | [`InclusionMode`](CatalogShopConstants.md#inclusionmode) |  |
| `products` | [`CatalogShopBundleChildInfo[]`](#catalogshopbundlechildinfo) |  |

### CatalogShopSpellVisualInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `animID` | `number?` |  |
| `spellVisualKitID` | `number?` |  |

### CatalogShopSubItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `itemID` | `number` |  |
| `itemAppearanceID` | `number` |  |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

### CatalogShopVCProductInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `vcProductID` | `number` |  |

### CatalogShopVirtualCurrency

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `amount` | `number` |  |
| `currencyCode` | `string` |  |

### DecorQuantity

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `placedQuantity` | `number` |  |
| `storedQuantity` | `number` |  |

### RefundableDecorInfo

*Structure* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `timeRemainingSeconds` | `time_t` |  |
| `name` | `string` |  |
| `price` | `string` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `decorGUID` | `WOWGUID` |  |
| `timeRemainingSeconds` | `time_t` |  |
| `name` | `string` |  |
| `price` | `string` |  |
| `currencyCode` | `string` |  |
