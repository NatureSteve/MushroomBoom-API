# C_PerksProgram

- **Present in:** Forever, Retail
- **Namespace:** `C_PerksProgram` (functions are called as `C_PerksProgram.Name(...)`)
- **Blizzard system name(s):** PerksProgram
- **Source file(s):** `PerksProgramDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearFrozenPerksVendorItem](#c_perksprogramclearfrozenperksvendoritem) | ✓ | ✓ | · | · | · |
| [CloseInteraction](#c_perksprogramcloseinteraction) | ✓ | ✓ | · | · | · |
| [GetAvailableCategoryIDs](#c_perksprogramgetavailablecategoryids) | ✓ | ✓ | · | · | · |
| [GetAvailableVendorItemIDs](#c_perksprogramgetavailablevendoritemids) | ✓ | ✓ | · | · | · |
| [GetCategoryInfo](#c_perksprogramgetcategoryinfo) | ✓ | ✓ | · | · | · |
| [GetCurrencyAmount](#c_perksprogramgetcurrencyamount) | ✓ | ✓ | · | · | · |
| [GetDraggedPerksVendorItem](#c_perksprogramgetdraggedperksvendoritem) | ✓ | ✓ | · | · | · |
| [GetFrozenPerksVendorItemInfo](#c_perksprogramgetfrozenperksvendoriteminfo) | ✓ | ✓ | · | · | · |
| [GetPendingChestRewards](#c_perksprogramgetpendingchestrewards) | ✓ | ✓ | · | · | · |
| [GetPerksProgramItemDisplayInfo](#c_perksprogramgetperksprogramitemdisplayinfo) | ✓ | ✓ | · | · | · |
| [GetTimeRemaining](#c_perksprogramgettimeremaining) | ✓ | ✓ | · | · | · |
| [GetVendorItemInfo](#c_perksprogramgetvendoriteminfo) | ✓ | ✓ | · | · | · |
| [GetVendorItemInfoRefundTimeLeft](#c_perksprogramgetvendoriteminforefundtimeleft) | ✓ | ✓ | · | · | · |
| [IsAttackAnimToggleEnabled](#c_perksprogramisattackanimtoggleenabled) | ✓ | ✓ | · | · | · |
| [IsFrozenPerksVendorItem](#c_perksprogramisfrozenperksvendoritem) | ✓ | ✓ | · | · | · |
| [IsMountSpecialAnimToggleEnabled](#c_perksprogramismountspecialanimtoggleenabled) | ✓ | ✓ | · | · | · |
| [ItemSelectedTelemetry](#c_perksprogramitemselectedtelemetry) | ✓ | ✓ | · | · | · |
| [PickupPerksVendorItem](#c_perksprogrampickupperksvendoritem) | ✓ | ✓ | · | · | · |
| [RequestCartCheckout](#c_perksprogramrequestcartcheckout) | ✓ | ✓ | · | · | · |
| [RequestPendingChestRewards](#c_perksprogramrequestpendingchestrewards) | ✓ | ✓ | · | · | · |
| [RequestPurchase](#c_perksprogramrequestpurchase) | ✓ | ✓ | · | · | · |
| [RequestRefund](#c_perksprogramrequestrefund) | ✓ | ✓ | · | · | · |
| [ResetHeldItemDragAndDrop](#c_perksprogramresethelditemdraganddrop) | ✓ | ✓ | · | · | · |
| [SetFrozenPerksVendorItem](#c_perksprogramsetfrozenperksvendoritem) | ✓ | ✓ | · | · | · |

### C_PerksProgram.ClearFrozenPerksVendorItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.ClearFrozenPerksVendorItem()
```

### C_PerksProgram.CloseInteraction

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.CloseInteraction()
```

### C_PerksProgram.GetAvailableCategoryIDs

**Versions:** Forever, Retail `[FR---]`

```lua
categoryIDs = C_PerksProgram.GetAvailableCategoryIDs()
```

| Return | Type | Notes |
|---|---|---|
| `categoryIDs` | `number[]` |  |

### C_PerksProgram.GetAvailableVendorItemIDs

**Versions:** Forever, Retail `[FR---]`

```lua
vendorItemIDs = C_PerksProgram.GetAvailableVendorItemIDs()
```

| Return | Type | Notes |
|---|---|---|
| `vendorItemIDs` | `number[]` |  |

### C_PerksProgram.GetCategoryInfo

**Versions:** Forever, Retail `[FR---]`

```lua
categoryInfo = C_PerksProgram.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categoryInfo` | [`PerksVendorCategoryInfo`](#perksvendorcategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetCurrencyAmount

**Versions:** Forever, Retail `[FR---]`

```lua
currencyAmount = C_PerksProgram.GetCurrencyAmount()
```

| Return | Type | Notes |
|---|---|---|
| `currencyAmount` | `number` |  |

### C_PerksProgram.GetDraggedPerksVendorItem

**Versions:** Forever, Retail `[FR---]`

```lua
perksVendorItemID = C_PerksProgram.GetDraggedPerksVendorItem()
```

| Return | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

### C_PerksProgram.GetFrozenPerksVendorItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
vendorItemInfo = C_PerksProgram.GetFrozenPerksVendorItemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `vendorItemInfo` | [`PerksVendorItemInfo`](#perksvendoriteminfo) |  |

Flags: `MayReturnNothing`

### C_PerksProgram.GetPendingChestRewards

**Versions:** Forever, Retail `[FR---]`

```lua
pendingRewards = C_PerksProgram.GetPendingChestRewards()
```

| Return | Type | Notes |
|---|---|---|
| `pendingRewards` | [`PerksProgramPendingChestRewards[]`](#perksprogrampendingchestrewards) |  |

### C_PerksProgram.GetPerksProgramItemDisplayInfo

**Versions:** Forever, Retail `[FR---]`

```lua
item = C_PerksProgram.GetPerksProgramItemDisplayInfo(id)
```

| Argument | Type | Notes |
|---|---|---|
| `id` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `item` | [`PerksProgramItemDisplayInfo`](#perksprogramitemdisplayinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetTimeRemaining

**Versions:** Forever, Retail `[FR---]`

```lua
timeRemaining = C_PerksProgram.GetTimeRemaining(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `timeRemaining` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetVendorItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
vendorItemInfo = C_PerksProgram.GetVendorItemInfo(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `vendorItemInfo` | [`PerksVendorItemInfo`](#perksvendoriteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.GetVendorItemInfoRefundTimeLeft

**Versions:** Forever, Retail `[FR---]`

```lua
refundTimeRemaining = C_PerksProgram.GetVendorItemInfoRefundTimeLeft(vendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `refundTimeRemaining` | `time_t` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.IsAttackAnimToggleEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isAttackAnimToggleEnabled = C_PerksProgram.IsAttackAnimToggleEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isAttackAnimToggleEnabled` | `bool` |  |

### C_PerksProgram.IsFrozenPerksVendorItem

**Versions:** Forever, Retail `[FR---]`

```lua
isFrozen = C_PerksProgram.IsFrozenPerksVendorItem(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `isFrozen` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.IsMountSpecialAnimToggleEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
isMountSpecialAnimToggleEnabled = C_PerksProgram.IsMountSpecialAnimToggleEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isMountSpecialAnimToggleEnabled` | `bool` |  |

### C_PerksProgram.ItemSelectedTelemetry

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.ItemSelectedTelemetry(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.PickupPerksVendorItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.PickupPerksVendorItem(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestCartCheckout

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.RequestCartCheckout(perksVendorItemIDs)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestPendingChestRewards

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.RequestPendingChestRewards()
```

### C_PerksProgram.RequestPurchase

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.RequestPurchase(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.RequestRefund

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.RequestRefund(perksVendorItemID)
```

| Argument | Type | Notes |
|---|---|---|
| `perksVendorItemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_PerksProgram.ResetHeldItemDragAndDrop

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.ResetHeldItemDragAndDrop()
```

### C_PerksProgram.SetFrozenPerksVendorItem

**Versions:** Forever, Retail `[FR---]`

```lua
C_PerksProgram.SetFrozenPerksVendorItem()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CHEST_REWARDS_UPDATED_FROM_SERVER](#chest_rewards_updated_from_server) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM](#perks_program_add_pending_shop_item) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_CLOSE](#perks_program_close) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_CURRENCY_AWARDED](#perks_program_currency_awarded) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_CURRENCY_REFRESH](#perks_program_currency_refresh) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_DATA_REFRESH](#perks_program_data_refresh) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH](#perks_program_data_specific_item_refresh) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_DISABLED](#perks_program_disabled) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_OPEN](#perks_program_open) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_PURCHASE_CART_SUCCESS](#perks_program_purchase_cart_success) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_PURCHASE_SUCCESS](#perks_program_purchase_success) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_REFUND_SUCCESS](#perks_program_refund_success) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM](#perks_program_remove_pending_shop_item) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_RESULT_ERROR](#perks_program_result_error) | ✓ | ✓ | · | · | · |
| [PERKS_PROGRAM_SET_FROZEN_ITEM](#perks_program_set_frozen_item) | ✓ | ✓ | · | · | · |

### CHEST_REWARDS_UPDATED_FROM_SERVER

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_ADD_PENDING_SHOP_ITEM

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_CLOSE

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_CURRENCY_AWARDED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `value` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_CURRENCY_REFRESH

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `oldValue` | `number` |  |
| `newValue` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_DATA_REFRESH

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_DATA_SPECIFIC_ITEM_REFRESH

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_DISABLED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_OPEN

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_PURCHASE_CART_SUCCESS

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemIDs` | `number[]` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_PURCHASE_SUCCESS

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_REFUND_SUCCESS

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_REMOVE_PENDING_SHOP_ITEM

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

### PERKS_PROGRAM_RESULT_ERROR

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PERKS_PROGRAM_SET_FROZEN_ITEM

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `vendorItemID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### PerksProgramItemDisplayInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `overrideModelSceneID` | `number?` |  |
| `creatureDisplayInfoID` | `number?` |  |
| `mainHandItemModifiedAppearanceID` | `number?` |  |
| `offHandItemModifiedAppearanceID` | `number?` |  |

### PerksProgramPendingChestRewards

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `rewardTypeID` | `number` |  |
| `perksVendorItemID` | `number?` |  |
| `rewardAmount` | `number` |  |
| `monthRewarded` | `string?` |  |
| `activityMonthID` | `number` |  |
| `thresholdOrderIndex` | `number` |  |

### PerksVendorCategoryInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `displayName` | `cstring` |  |
| `defaultUIModelSceneID` | `number` |  |

### PerksVendorItemInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `perksVendorCategoryID` | `number` |  |
| `description` | `string` |  |
| `timeRemaining` | `time_t` |  |
| `purchased` | `bool` |  |
| `refundable` | `bool` |  |
| `subItemsLoaded` | `bool` |  |
| `isPurchasePending` | `bool` |  |
| `doesNotExpire` | `bool` |  |
| `price` | `number` |  |
| `originalPrice` | `number?` |  |
| `showSaleBanner` | `bool` |  |
| `perksVendorItemID` | `number` |  |
| `itemID` | `number` |  |
| `iconTexture` | `string` |  |
| `mountID` | `number` |  |
| `mountTypeName` | `string` |  |
| `speciesID` | `number` |  |
| `transmogSetID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `subItems` | [`PerksVendorSubItemInfo[]`](#perksvendorsubiteminfo) |  |
| `uiGroupInfo` | [`PerksVendorItemUIGroupInfo?`](#perksvendoritemuigroupinfo) |  |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |

### PerksVendorItemUIGroupInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `ID` | `number` |  |
| `name` | `cstring` |  |
| `priority` | `number` |  |

### PerksVendorSubItemInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `itemID` | `number` |  |
| `itemModifiedAppearanceID` | `number` |  |
| `invType` | `string` |  |
| `quality` | [`ItemQuality`](ItemQualities.md#itemquality) |  |
