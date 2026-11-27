# C_AccountStore

- **Present in:** all flavors
- **Namespace:** `C_AccountStore` (functions are called as `C_AccountStore.Name(...)`)
- **Blizzard system name(s):** AccountStore
- **Source file(s):** `AccountStoreDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [BeginPurchase](#c_accountstorebeginpurchase) | ✓ | ✓ | ✓ | ✓ |
| [GetCategories](#c_accountstoregetcategories) | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryInfo](#c_accountstoregetcategoryinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetCategoryItems](#c_accountstoregetcategoryitems) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyAvailable](#c_accountstoregetcurrencyavailable) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyIDForStore](#c_accountstoregetcurrencyidforstore) | ✓ | ✓ | ✓ | ✓ |
| [GetCurrencyInfo](#c_accountstoregetcurrencyinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetItemInfo](#c_accountstoregetiteminfo) | ✓ | ✓ | ✓ | ✓ |
| [GetStoreFrontState](#c_accountstoregetstorefrontstate) | ✓ | ✓ | ✓ | ✓ |
| [RefundItem](#c_accountstorerefunditem) | ✓ | ✓ | ✓ | ✓ |
| [RequestStoreFrontInfoUpdate](#c_accountstorerequeststorefrontinfoupdate) | ✓ | ✓ | ✓ | ✓ |

### C_AccountStore.BeginPurchase

**Versions:** all flavors `[RETM]`

```lua
purchaseStarted = C_AccountStore.BeginPurchase(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `purchaseStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategories

**Versions:** all flavors `[RETM]`

```lua
categories = C_AccountStore.GetCategories(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `categories` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategoryInfo

**Versions:** all flavors `[RETM]`

```lua
info = C_AccountStore.GetCategoryInfo(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreCategoryInfo`](#accountstorecategoryinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCategoryItems

**Versions:** all flavors `[RETM]`

```lua
itemIDs = C_AccountStore.GetCategoryItems(categoryID)
```

| Argument | Type | Notes |
|---|---|---|
| `categoryID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `itemIDs` | `number[]` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyAvailable

**Versions:** all flavors `[RETM]`

```lua
amount = C_AccountStore.GetCurrencyAvailable(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyIDForStore

**Versions:** all flavors `[RETM]`

```lua
currencyID = C_AccountStore.GetCurrencyIDForStore(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `currencyID` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetCurrencyInfo

**Versions:** all flavors `[RETM]`

```lua
info = C_AccountStore.GetCurrencyInfo(currencyID)
```

| Argument | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreCurrencyInfo`](#accountstorecurrencyinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetItemInfo

**Versions:** all flavors `[RETM]`

```lua
info = C_AccountStore.GetItemInfo(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`AccountStoreItemInfo?`](#accountstoreiteminfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.GetStoreFrontState

**Versions:** all flavors `[RETM]`

```lua
state = C_AccountStore.GetStoreFrontState(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `state` | `AccountStoreState` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.RefundItem

**Versions:** all flavors `[RETM]`

```lua
refundStarted = C_AccountStore.RefundItem(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `refundStarted` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_AccountStore.RequestStoreFrontInfoUpdate

**Versions:** all flavors `[RETM]`

```lua
C_AccountStore.RequestStoreFrontInfoUpdate(storeFrontID)
```

| Argument | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED](#account_store_currency_available_updated) | ✓ | ✓ | ✓ | ✓ |
| [ACCOUNT_STORE_FRONT_UPDATED](#account_store_front_updated) | ✓ | ✓ | ✓ | ✓ |
| [ACCOUNT_STORE_ITEM_INFO_UPDATED](#account_store_item_info_updated) | ✓ | ✓ | ✓ | ✓ |
| [ACCOUNT_STORE_TRANSACTION_ERROR](#account_store_transaction_error) | ✓ | ✓ | ✓ | ✓ |
| [STORE_FRONT_STATE_UPDATED](#store_front_state_updated) | ✓ | ✓ | ✓ | ✓ |

### ACCOUNT_STORE_CURRENCY_AVAILABLE_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `currencyID` | `number` |  |

Flags: `SynchronousEvent`

### ACCOUNT_STORE_FRONT_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SynchronousEvent`

### ACCOUNT_STORE_ITEM_INFO_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### ACCOUNT_STORE_TRANSACTION_ERROR

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `AccountStoreTransactionResult` |  |

Flags: `SynchronousEvent`

### STORE_FRONT_STATE_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `storeFrontID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### AccountStoreCategoryInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `name` | `cstring` |  |
| `type` | `AccountStoreCategoryType` |  |
| `icon` | `fileID` |  |

### AccountStoreCurrencyInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `amount` | `number` |  |
| `maxQuantity` | `number?` |  |
| `name` | `cstring` |  |
| `icon` | `fileID` |  |

### AccountStoreItemInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `id` | `number` |  |
| `status` | `AccountStoreItemStatus` |  |
| `mode` | `AccountStoreItemMode` |  |
| `currencyID` | `number` |  |
| `flags` | `AccountStoreItemFlag` |  |
| `customUIModelSceneID` | `number?` |  |
| `name` | `cstring` |  |
| `description` | `cstring?` |  |
| `price` | `number` |  |
| `nonrefundable` | `bool` |  |
| `creatureDisplayID` | `number?` |  |
| `transmogSetID` | `number?` |  |
| `displayIcon` | `fileID?` |  |
| `refundSecondsRemaining` | `time_t?` |  |
