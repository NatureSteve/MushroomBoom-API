# C_MerchantFrame

- **Present in:** all flavors
- **Namespace:** `C_MerchantFrame` (functions are called as `C_MerchantFrame.Name(...)`)
- **Blizzard system name(s):** MerchantFrame
- **Source file(s):** `MerchantFrameDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetBuybackItemID](#c_merchantframegetbuybackitemid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetItemInfo](#c_merchantframegetiteminfo) | ✓ | ✓ | · | · | · |
| [GetMerchantCurrencies](#c_merchantframegetmerchantcurrencies) | ✓ | ✓ | · | · | · |
| [GetNumJunkItems](#c_merchantframegetnumjunkitems) | ✓ | ✓ | · | · | · |
| [IsMerchantItemRefundable](#c_merchantframeismerchantitemrefundable) | ✓ | ✓ | · | · | · |
| [IsSellAllJunkEnabled](#c_merchantframeissellalljunkenabled) | ✓ | ✓ | · | · | · |
| [SellAllJunkItems](#c_merchantframesellalljunkitems) | ✓ | ✓ | · | · | · |

### C_MerchantFrame.GetBuybackItemID

**Versions:** all flavors `[FRETM]`

```lua
buybackItemID = C_MerchantFrame.GetBuybackItemID(buybackSlotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `buybackSlotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `buybackItemID` | `number` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.GetItemInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_MerchantFrame.GetItemInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`MerchantItemInfo`](#merchantiteminfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.GetMerchantCurrencies

**Versions:** Forever, Retail `[FR---]`

```lua
currencies = C_MerchantFrame.GetMerchantCurrencies()
```

| Return | Type | Notes |
|---|---|---|
| `currencies` | `number[]` |  |

Flags: `MayReturnNothing`

### C_MerchantFrame.GetNumJunkItems

**Versions:** Forever, Retail `[FR---]`

```lua
numJunkItems = C_MerchantFrame.GetNumJunkItems()
```

| Return | Type | Notes |
|---|---|---|
| `numJunkItems` | `number` |  |

### C_MerchantFrame.IsMerchantItemRefundable

**Versions:** Forever, Retail `[FR---]`

```lua
refundable = C_MerchantFrame.IsMerchantItemRefundable(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `refundable` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_MerchantFrame.IsSellAllJunkEnabled

**Versions:** Forever, Retail `[FR---]`

```lua
enabled = C_MerchantFrame.IsSellAllJunkEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

### C_MerchantFrame.SellAllJunkItems

**Versions:** Forever, Retail `[FR---]`

```lua
C_MerchantFrame.SellAllJunkItems()
```

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [MERCHANT_CLOSED](#merchant_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MERCHANT_FILTER_ITEM_UPDATE](#merchant_filter_item_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MERCHANT_SHOW](#merchant_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MERCHANT_UPDATE](#merchant_update) | ✓ | ✓ | ✓ | ✓ | ✓ |

### MERCHANT_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MERCHANT_FILTER_ITEM_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### MERCHANT_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MERCHANT_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MerchantItemInfo

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string?` |  |
| `texture` | `fileID` |  |
| `price` | `number` | default `0` |
| `stackCount` | `number` | default `0` |
| `numAvailable` | `number` | default `0` |
| `isPurchasable` | `bool` | default `False` |
| `isUsable` | `bool` | default `False` |
| `hasExtendedCost` | `bool` | default `False` |
| `currencyID` | `number?` |  |
| `spellID` | `number?` |  |
| `isQuestStartItem` | `bool` | default `False` |
