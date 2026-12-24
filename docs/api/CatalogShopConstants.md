# CatalogShopConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CatalogShopConstants
- **Source file(s):** `CatalogShopConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CatalogShopAchievementServerValidationConstants

*Constants* · **Versions:** Retail `[-R---]`

| Name | Type | Value |
|---|---|---|
| `HAS_REQUIRED_ACHIEVEMENT_THROTTLE` | `number` | `100` |
| `SHOP_WOW_STOREFRONT_ATTRIBUTE_REQUIRED_ACHIEVEMENT` | `cstring` | `RequiredAchievementID` |
| `SERVER_VALIDATION_BYPASS_FORMAT` | `cstring` | `%s but bypass is enabled` |

### CatalogShopConsts

*Constants* · **Versions:** Retail `[-R---]`

| Name | Type | Value |
|---|---|---|
| `LINK_TAG_SERVICES` | `string` | `services` |
| `PRODUCT_TYPE_MOUNT` | `string` | `Mount` |
| `PRODUCT_TYPE_PET` | `string` | `Pet` |
| `PRODUCT_TYPE_TOY` | `string` | `Toy` |
| `PRODUCT_TYPE_DECOR` | `string` | `Decor` |
| `PRODUCT_TYPE_SERVICES` | `string` | `Services` |
| `NUMBER_OF_LICENSES_ON_TRACKING_PRODUCT` | `number` | `1` |

### CatalogShopPurchaseEligibility

Lua: `Enum.CatalogShopPurchaseEligibility`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Eligible` | 0 |
| `IneligibleOwned` | 1 |
| `IneligibleTokenOnGlues` | 2 |
| `IneligibleMissingRequiredAchievement` | 3 |
| `IneligibleOwnTooManyFromSelectionGroup` | 4 |
| `IneligibleUnknownProduct` | 5 |

### CatalogShopVirtualCurrencyConstants

*Constants* · **Versions:** all flavors `[FRETM]`

**In Forever, Era, TBC, MoP:**

| Name | Type | Value |
|---|---|---|
| `HEARTHSTEEL_VC_CURRENCY_CODE` | `cstring` | `XVV` |
| `TRADERS_TENDER_VC_CURRENCY_CODE` | `cstring` | `XWP` |

**In Retail:**

| Name | Type | Value |
|---|---|---|
| `HEARTHSTEEL_VC_CURRENCY_CODE` | `cstring` | `XVV` |
| `TRADERS_TENDER_VC_CURRENCY_CODE` | `cstring` | `XWP` |
| `TALEBOUND_VC_CURRENCY_CODE` | `cstring` | `XZC` |
| `VC_CURRENCY_CODE_SIZE` | `number` | `3` |

### InclusionMode

Lua: `Enum.InclusionMode`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Included` | 1 |
| `PlayerSelectable` | 2 |

### ProductPriceFilterReason

Lua: `Enum.ProductPriceFilterReason`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `Unfiltered` | 0 |
| `UnsupportedCurrency` | 1 |
| `NoPrice` | 2 |
| `RewardsCurrencyMismatch` | 3 |

### SelectionConstraint

Lua: `Enum.SelectionConstraint`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Unique` | 1 |
| `Repeatable` | 2 |

### VcInitState

Lua: `Enum.VcInitState`

*Enumeration* · **Versions:** Retail `[-R---]`

| Name | Value |
|---|---|
| `VcIsReset` | 0 |
| `VcIsInitializing` | 1 |
| `VcIsInitialized` | 2 |
