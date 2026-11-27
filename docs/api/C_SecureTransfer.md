# C_SecureTransfer

- **Present in:** all flavors
- **Namespace:** `C_SecureTransfer` (functions are called as `C_SecureTransfer.Name(...)`)
- **Blizzard system name(s):** SecureTransfer
- **Source file(s):** `SecureTransferDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AcceptTrade](#c_securetransferaccepttrade) | ◦ | ◦ | ◦ | ◦ |
| [Cancel](#c_securetransfercancel) | ◦ | ◦ | ◦ | ◦ |
| [CompleteHousingPurchase](#c_securetransfercompletehousingpurchase) | ◦ | · | · | · |
| [CompleteHousingVCPurchase](#c_securetransfercompletehousingvcpurchase) | ◦ | · | · | · |
| [GetHousingPurchaseCost](#c_securetransfergethousingpurchasecost) | ◦ | · | · | · |
| [GetHousingPurchaseQuantity](#c_securetransfergethousingpurchasequantity) | ◦ | · | · | · |
| [GetHousingVCPurchaseProductID](#c_securetransfergethousingvcpurchaseproductid) | ◦ | · | · | · |
| [GetMailInfo](#c_securetransfergetmailinfo) | ◦ | ◦ | ◦ | ◦ |
| [GetTradePartner](#c_securetransfergettradepartner) | ◦ | ◦ | ◦ | ◦ |
| [SendMail](#c_securetransfersendmail) | ◦ | ◦ | ◦ | ◦ |
| [ShouldShowTradeOfferWarning](#c_securetransfershouldshowtradeofferwarning) | ◦ | ◦ | ◦ | ◦ |

### C_SecureTransfer.AcceptTrade

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
C_SecureTransfer.AcceptTrade()
```

Flags: `HasRestrictions`

### C_SecureTransfer.Cancel

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
C_SecureTransfer.Cancel()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingPurchase

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
C_SecureTransfer.CompleteHousingPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingVCPurchase

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
C_SecureTransfer.CompleteHousingVCPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseCost

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
totalCost = C_SecureTransfer.GetHousingPurchaseCost()
```

| Return | Type | Notes |
|---|---|---|
| `totalCost` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseQuantity

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
quantity = C_SecureTransfer.GetHousingPurchaseQuantity()
```

| Return | Type | Notes |
|---|---|---|
| `quantity` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingVCPurchaseProductID

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[r---]`

```lua
productID = C_SecureTransfer.GetHousingVCPurchaseProductID()
```

| Return | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailInfo

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
mailInfo = C_SecureTransfer.GetMailInfo()
```

| Return | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailInfo`](#mailinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetTradePartner

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
name = C_SecureTransfer.GetTradePartner()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.SendMail

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
C_SecureTransfer.SendMail()
```

Flags: `HasRestrictions`

### C_SecureTransfer.ShouldShowTradeOfferWarning

**Versions:** none (also listed in Blizzard's export for Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[retm]`

```lua
shouldShow = C_SecureTransfer.ShouldShowTradeOfferWarning()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [SECURE_TRANSFER_CANCEL](#secure_transfer_cancel) | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE](#secure_transfer_confirm_housing_purchase) | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_SEND_MAIL](#secure_transfer_confirm_send_mail) | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT](#secure_transfer_confirm_trade_accept) | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION](#secure_transfer_housing_currency_purchase_confirmation) | ✓ | ✓ | ✓ | ✓ |

### SECURE_TRANSFER_CANCEL

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_SEND_MAIL

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION

**Versions:** all flavors `[RETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MailInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `target` | `string` |  |
| `sendMoney` | `number` |  |
