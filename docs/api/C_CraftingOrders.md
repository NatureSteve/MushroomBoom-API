# C_CraftingOrders

- **Present in:** Retail
- **Namespace:** `C_CraftingOrders` (functions are called as `C_CraftingOrders.Name(...)`)
- **Blizzard system name(s):** CraftingOrderUI
- **Source file(s):** `CraftingOrderUIDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreOrderNotesDisabled](#c_craftingordersareordernotesdisabled) | ✓ | · | · | · |
| [CalculateCraftingOrderPostingFee](#c_craftingorderscalculatecraftingorderpostingfee) | ✓ | · | · | · |
| [CanOrderSkillAbility](#c_craftingorderscanorderskillability) | ✓ | · | · | · |
| [CancelOrder](#c_craftingorderscancelorder) | ✓ | · | · | · |
| [ClaimOrder](#c_craftingordersclaimorder) | ✓ | · | · | · |
| [CloseCrafterCraftingOrders](#c_craftingordersclosecraftercraftingorders) | ✓ | · | · | · |
| [CloseCustomerCraftingOrders](#c_craftingordersclosecustomercraftingorders) | ✓ | · | · | · |
| [FulfillOrder](#c_craftingordersfulfillorder) | ✓ | · | · | · |
| [GetClaimedOrder](#c_craftingordersgetclaimedorder) | ✓ | · | · | · |
| [GetCrafterBuckets](#c_craftingordersgetcrafterbuckets) | ✓ | · | · | · |
| [GetCrafterOrders](#c_craftingordersgetcrafterorders) | ✓ | · | · | · |
| [GetCraftingOrderTime](#c_craftingordersgetcraftingordertime) | ✓ | · | · | · |
| [GetCustomerCategories](#c_craftingordersgetcustomercategories) | ✓ | · | · | · |
| [GetCustomerOptions](#c_craftingordersgetcustomeroptions) | ✓ | · | · | · |
| [GetCustomerOrders](#c_craftingordersgetcustomerorders) | ✓ | · | · | · |
| [GetDefaultOrdersSkillLine](#c_craftingordersgetdefaultordersskillline) | ✓ | · | · | · |
| [GetMyOrders](#c_craftingordersgetmyorders) | ✓ | · | · | · |
| [GetNumFavoriteCustomerOptions](#c_craftingordersgetnumfavoritecustomeroptions) | ✓ | · | · | · |
| [GetOrderClaimInfo](#c_craftingordersgetorderclaiminfo) | ✓ | · | · | · |
| [GetPersonalOrdersInfo](#c_craftingordersgetpersonalordersinfo) | ✓ | · | · | · |
| [HasFavoriteCustomerOptions](#c_craftingordershasfavoritecustomeroptions) | ✓ | · | · | · |
| [IsCustomerOptionFavorited](#c_craftingordersiscustomeroptionfavorited) | ✓ | · | · | · |
| [ListMyOrders](#c_craftingorderslistmyorders) | ✓ | · | · | · |
| [OpenCrafterCraftingOrders](#c_craftingordersopencraftercraftingorders) | ✓ | · | · | · |
| [OpenCustomerCraftingOrders](#c_craftingordersopencustomercraftingorders) | ✓ | · | · | · |
| [OrderCanBeRecrafted](#c_craftingordersordercanberecrafted) | ✓ | · | · | · |
| [ParseCustomerOptions](#c_craftingordersparsecustomeroptions) | ✓ | · | · | · |
| [PlaceNewOrder](#c_craftingordersplaceneworder) | ✓ | · | · | · |
| [RejectOrder](#c_craftingordersrejectorder) | ✓ | · | · | · |
| [ReleaseOrder](#c_craftingordersreleaseorder) | ✓ | · | · | · |
| [RequestCrafterOrders](#c_craftingordersrequestcrafterorders) | ✓ | · | · | · |
| [RequestCustomerOrders](#c_craftingordersrequestcustomerorders) | ✓ | · | · | · |
| [SetCustomerOptionFavorited](#c_craftingorderssetcustomeroptionfavorited) | ✓ | · | · | · |
| [ShouldShowCraftingOrderTab](#c_craftingordersshouldshowcraftingordertab) | ✓ | · | · | · |
| [SkillLineHasOrders](#c_craftingordersskilllinehasorders) | ✓ | · | · | · |
| [UpdateIgnoreList](#c_craftingordersupdateignorelist) | ✓ | · | · | · |

### C_CraftingOrders.AreOrderNotesDisabled

**Versions:** Retail `[R---]`

```lua
areNotesDisabled = C_CraftingOrders.AreOrderNotesDisabled()
```

| Return | Type | Notes |
|---|---|---|
| `areNotesDisabled` | `bool` |  |

### C_CraftingOrders.CalculateCraftingOrderPostingFee

**Versions:** Retail `[R---]`

```lua
deposit = C_CraftingOrders.CalculateCraftingOrderPostingFee(skillLineAbilityID, orderType, orderDuration)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |
| `orderType` | [`CraftingOrderType`](ProfessionConstants.md#craftingordertype) |  |
| `orderDuration` | [`CraftingOrderDuration`](ProfessionConstants.md#craftingorderduration) |  |

| Return | Type | Notes |
|---|---|---|
| `deposit` | `WOWMONEY` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CanOrderSkillAbility

**Versions:** Retail `[R---]`

```lua
canOrder = C_CraftingOrders.CanOrderSkillAbility(skillLineAbilityID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineAbilityID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `canOrder` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CancelOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.CancelOrder(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ClaimOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.ClaimOrder(orderID, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.CloseCrafterCraftingOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.CloseCrafterCraftingOrders()
```

### C_CraftingOrders.CloseCustomerCraftingOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.CloseCustomerCraftingOrders()
```

### C_CraftingOrders.FulfillOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.FulfillOrder(orderID, crafterNote, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `crafterNote` | `string` |  |
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetClaimedOrder

**Versions:** Retail `[R---]`

```lua
order = C_CraftingOrders.GetClaimedOrder()
```

| Return | Type | Notes |
|---|---|---|
| `order` | [`CraftingOrderInfo?`](CraftingOrderUIShared.md#craftingorderinfo) |  |

### C_CraftingOrders.GetCrafterBuckets

**Versions:** Retail `[R---]`

```lua
buckets = C_CraftingOrders.GetCrafterBuckets()
```

| Return | Type | Notes |
|---|---|---|
| `buckets` | [`CraftingOrderBucketInfo[]`](CraftingOrderUIShared.md#craftingorderbucketinfo) |  |

### C_CraftingOrders.GetCrafterOrders

**Versions:** Retail `[R---]`

```lua
orders = C_CraftingOrders.GetCrafterOrders()
```

| Return | Type | Notes |
|---|---|---|
| `orders` | [`CraftingOrderInfo[]`](CraftingOrderUIShared.md#craftingorderinfo) |  |

### C_CraftingOrders.GetCraftingOrderTime

**Versions:** Retail `[R---]`

```lua
time = C_CraftingOrders.GetCraftingOrderTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `BigUInteger` |  |

### C_CraftingOrders.GetCustomerCategories

**Versions:** Retail `[R---]`

```lua
categories = C_CraftingOrders.GetCustomerCategories()
```

| Return | Type | Notes |
|---|---|---|
| `categories` | [`CraftingOrderCustomerCategory[]`](CraftingOrderUIShared.md#craftingordercustomercategory) |  |

### C_CraftingOrders.GetCustomerOptions

**Versions:** Retail `[R---]`

```lua
results = C_CraftingOrders.GetCustomerOptions(params)
```

| Argument | Type | Notes |
|---|---|---|
| `params` | [`CraftingOrderCustomerSearchParams`](CraftingOrderUIShared.md#craftingordercustomersearchparams) |  |

| Return | Type | Notes |
|---|---|---|
| `results` | [`CraftingOrderCustomerSearchResults`](CraftingOrderUIShared.md#craftingordercustomersearchresults) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetCustomerOrders

**Versions:** Retail `[R---]`

```lua
customerOrders = C_CraftingOrders.GetCustomerOrders()
```

| Return | Type | Notes |
|---|---|---|
| `customerOrders` | [`CraftingOrderInfo[]`](CraftingOrderUIShared.md#craftingorderinfo) |  |

### C_CraftingOrders.GetDefaultOrdersSkillLine

**Versions:** Retail `[R---]`

```lua
skillLineID = C_CraftingOrders.GetDefaultOrdersSkillLine()
```

| Return | Type | Notes |
|---|---|---|
| `skillLineID` | `number?` |  |

### C_CraftingOrders.GetMyOrders

**Versions:** Retail `[R---]`

```lua
myOrders = C_CraftingOrders.GetMyOrders()
```

| Return | Type | Notes |
|---|---|---|
| `myOrders` | [`CraftingOrderInfo[]`](CraftingOrderUIShared.md#craftingorderinfo) |  |

### C_CraftingOrders.GetNumFavoriteCustomerOptions

**Versions:** Retail `[R---]`

```lua
numFavorites = C_CraftingOrders.GetNumFavoriteCustomerOptions()
```

| Return | Type | Notes |
|---|---|---|
| `numFavorites` | `BigUInteger` |  |

### C_CraftingOrders.GetOrderClaimInfo

**Versions:** Retail `[R---]`

```lua
claimInfo = C_CraftingOrders.GetOrderClaimInfo(profession)
```

| Argument | Type | Notes |
|---|---|---|
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

| Return | Type | Notes |
|---|---|---|
| `claimInfo` | [`CraftingOrderClaimsRemainingInfo`](CraftingOrderUIShared.md#craftingorderclaimsremaininginfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.GetPersonalOrdersInfo

**Versions:** Retail `[R---]`

```lua
infos = C_CraftingOrders.GetPersonalOrdersInfo()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`CraftingOrderPersonalOrdersInfo[]`](CraftingOrderUIShared.md#craftingorderpersonalordersinfo) |  |

### C_CraftingOrders.HasFavoriteCustomerOptions

**Versions:** Retail `[R---]`

```lua
hasFavorites = C_CraftingOrders.HasFavoriteCustomerOptions()
```

| Return | Type | Notes |
|---|---|---|
| `hasFavorites` | `bool` |  |

### C_CraftingOrders.IsCustomerOptionFavorited

**Versions:** Retail `[R---]`

```lua
favorited = C_CraftingOrders.IsCustomerOptionFavorited(recipeID)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `favorited` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ListMyOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.ListMyOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestMyOrdersInfo`](#craftingorderrequestmyordersinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.OpenCrafterCraftingOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.OpenCrafterCraftingOrders()
```

### C_CraftingOrders.OpenCustomerCraftingOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.OpenCustomerCraftingOrders()
```

### C_CraftingOrders.OrderCanBeRecrafted

**Versions:** Retail `[R---]`

```lua
recraftable = C_CraftingOrders.OrderCanBeRecrafted(orderID)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

| Return | Type | Notes |
|---|---|---|
| `recraftable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ParseCustomerOptions

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.ParseCustomerOptions()
```

### C_CraftingOrders.PlaceNewOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.PlaceNewOrder(orderInfo)
```

| Argument | Type | Notes |
|---|---|---|
| `orderInfo` | [`NewCraftingOrderInfo`](CraftingOrderUIShared.md#newcraftingorderinfo) |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RejectOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.RejectOrder(orderID, crafterNote, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `crafterNote` | `string` |  |
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ReleaseOrder

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.ReleaseOrder(orderID, profession)
```

| Argument | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |
| `profession` | [`Profession`](ProfessionConstants.md#profession) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RequestCrafterOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.RequestCrafterOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestInfo`](#craftingorderrequestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.RequestCustomerOrders

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.RequestCustomerOrders(request)
```

| Argument | Type | Notes |
|---|---|---|
| `request` | [`CraftingOrderRequestInfo`](#craftingorderrequestinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.SetCustomerOptionFavorited

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.SetCustomerOptionFavorited(recipeID, favorited)
```

| Argument | Type | Notes |
|---|---|---|
| `recipeID` | `number` |  |
| `favorited` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.ShouldShowCraftingOrderTab

**Versions:** Retail `[R---]`

```lua
showTab = C_CraftingOrders.ShouldShowCraftingOrderTab()
```

| Return | Type | Notes |
|---|---|---|
| `showTab` | `bool` |  |

### C_CraftingOrders.SkillLineHasOrders

**Versions:** Retail `[R---]`

```lua
hasOrders = C_CraftingOrders.SkillLineHasOrders(skillLineID)
```

| Argument | Type | Notes |
|---|---|---|
| `skillLineID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `hasOrders` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_CraftingOrders.UpdateIgnoreList

**Versions:** Retail `[R---]`

```lua
C_CraftingOrders.UpdateIgnoreList()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CRAFTINGORDERS_CAN_REQUEST](#craftingorders_can_request) | ✓ | · | · | · |
| [CRAFTINGORDERS_CLAIMED_ORDER_ADDED](#craftingorders_claimed_order_added) | ✓ | · | · | · |
| [CRAFTINGORDERS_CLAIMED_ORDER_REMOVED](#craftingorders_claimed_order_removed) | ✓ | · | · | · |
| [CRAFTINGORDERS_CLAIMED_ORDER_UPDATED](#craftingorders_claimed_order_updated) | ✓ | · | · | · |
| [CRAFTINGORDERS_CLAIM_ORDER_RESPONSE](#craftingorders_claim_order_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_CRAFT_ORDER_RESPONSE](#craftingorders_craft_order_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED](#craftingorders_customer_favorites_changed) | ✓ | · | · | · |
| [CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED](#craftingorders_customer_options_parsed) | ✓ | · | · | · |
| [CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG](#craftingorders_display_crafter_fulfilled_msg) | ✓ | · | · | · |
| [CRAFTINGORDERS_FULFILL_ORDER_RESPONSE](#craftingorders_fulfill_order_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_HIDE_CRAFTER](#craftingorders_hide_crafter) | ✓ | · | · | · |
| [CRAFTINGORDERS_HIDE_CUSTOMER](#craftingorders_hide_customer) | ✓ | · | · | · |
| [CRAFTINGORDERS_ORDER_CANCEL_RESPONSE](#craftingorders_order_cancel_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE](#craftingorders_order_placement_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_REJECT_ORDER_RESPONSE](#craftingorders_reject_order_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_RELEASE_ORDER_RESPONSE](#craftingorders_release_order_response) | ✓ | · | · | · |
| [CRAFTINGORDERS_SHOW_CRAFTER](#craftingorders_show_crafter) | ✓ | · | · | · |
| [CRAFTINGORDERS_SHOW_CUSTOMER](#craftingorders_show_customer) | ✓ | · | · | · |
| [CRAFTINGORDERS_UNEXPECTED_ERROR](#craftingorders_unexpected_error) | ✓ | · | · | · |
| [CRAFTINGORDERS_UPDATE_CUSTOMER_NAME](#craftingorders_update_customer_name) | ✓ | · | · | · |
| [CRAFTINGORDERS_UPDATE_ORDER_COUNT](#craftingorders_update_order_count) | ✓ | · | · | · |
| [CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS](#craftingorders_update_personal_order_counts) | ✓ | · | · | · |
| [CRAFTINGORDERS_UPDATE_REWARDS](#craftingorders_update_rewards) | ✓ | · | · | · |
| [CRAFTING_HOUSE_DISABLED](#crafting_house_disabled) | ✓ | · | · | · |

### CRAFTINGORDERS_CAN_REQUEST

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CLAIMED_ORDER_ADDED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CLAIMED_ORDER_REMOVED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CLAIMED_ORDER_UPDATED

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CLAIM_ORDER_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CRAFT_ORDER_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CUSTOMER_FAVORITES_CHANGED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_CUSTOMER_OPTIONS_PARSED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_DISPLAY_CRAFTER_FULFILLED_MSG

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `orderTypeString` | `cstring` |  |
| `itemNameString` | `cstring` |  |
| `playerNameString` | `cstring` |  |
| `tipAmount` | `WOWMONEY` |  |
| `quantityCrafted` | `number` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_FULFILL_ORDER_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_HIDE_CRAFTER

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_HIDE_CUSTOMER

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_ORDER_CANCEL_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_ORDER_PLACEMENT_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_REJECT_ORDER_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_RELEASE_ORDER_RESPONSE

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `result` | [`CraftingOrderResult`](ProfessionConstants.md#craftingorderresult) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_SHOW_CRAFTER

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_SHOW_CUSTOMER

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_UNEXPECTED_ERROR

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_UPDATE_CUSTOMER_NAME

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `customerName` | `cstring` |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_UPDATE_ORDER_COUNT

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `orderType` | [`CraftingOrderType`](ProfessionConstants.md#craftingordertype) |  |
| `numOrders` | `number` |  |

Flags: `SynchronousEvent`

### CRAFTINGORDERS_UPDATE_PERSONAL_ORDER_COUNTS

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### CRAFTINGORDERS_UPDATE_REWARDS

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `npcOrderRewards` | [`CraftingOrderRewardInfo[]`](CraftingOrderUIShared.md#craftingorderrewardinfo) |  |
| `orderID` | `BigUInteger` |  |

Flags: `SynchronousEvent`

### CRAFTING_HOUSE_DISABLED

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### CraftingOrderRequestInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `orderType` | [`CraftingOrderType`](ProfessionConstants.md#craftingordertype) |  |
| `selectedSkillLineAbility` | `number?` |  |
| `searchFavorites` | `bool` |  |
| `initialNonPublicSearch` | `bool` |  |
| `primarySort` | [`CraftingOrderSortInfo`](CraftingOrderUIShared.md#craftingordersortinfo) |  |
| `secondarySort` | [`CraftingOrderSortInfo`](CraftingOrderUIShared.md#craftingordersortinfo) |  |
| `forCrafter` | `bool` |  |
| `offset` | `number` |  |
| `callback` | [`CraftingOrderRequestCallback`](CraftingOrderUIShared.md#craftingorderrequestcallback) |  |
| `profession` | [`Profession?`](ProfessionConstants.md#profession) |  |

### CraftingOrderRequestMyOrdersInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `primarySort` | [`CraftingOrderSortInfo`](CraftingOrderUIShared.md#craftingordersortinfo) |  |
| `secondarySort` | [`CraftingOrderSortInfo`](CraftingOrderUIShared.md#craftingordersortinfo) |  |
| `offset` | `number` |  |
| `callback` | [`CraftingOrderRequestMyOrdersCallback`](CraftingOrderUIShared.md#craftingorderrequestmyorderscallback) |  |
