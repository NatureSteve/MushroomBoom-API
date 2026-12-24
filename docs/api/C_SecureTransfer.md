# C_SecureTransfer

- **Present in:** all flavors
- **Namespace:** `C_SecureTransfer` (functions are called as `C_SecureTransfer.Name(...)`)
- **Blizzard system name(s):** SecureTransfer
- **Source file(s):** `SecureTransferDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AcceptTrade](#c_securetransferaccepttrade) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [Cancel](#c_securetransfercancel) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [CompleteHousingPurchase](#c_securetransfercompletehousingpurchase) | ◦ | ◦ | · | · | · |
| [CompleteHousingVCPurchase](#c_securetransfercompletehousingvcpurchase) | ◦ | ◦ | · | · | · |
| [GetHousingPurchaseCost](#c_securetransfergethousingpurchasecost) | ◦ | ◦ | · | · | · |
| [GetHousingPurchaseQuantity](#c_securetransfergethousingpurchasequantity) | ◦ | ◦ | · | · | · |
| [GetHousingVCPurchaseProductID](#c_securetransfergethousingvcpurchaseproductid) | ◦ | ◦ | · | · | · |
| [GetMailInfo](#c_securetransfergetmailinfo) | · | · | ◦ | ◦ | ◦ |
| [GetMailReceiveInfo](#c_securetransfergetmailreceiveinfo) | ◦ | ◦ | · | · | · |
| [GetMailSendInfo](#c_securetransfergetmailsendinfo) | ◦ | ◦ | · | · | · |
| [GetTradePartner](#c_securetransfergettradepartner) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [GetVCPurchaseProductID](#c_securetransfergetvcpurchaseproductid) | · | ◦ | · | · | · |
| [SendMail](#c_securetransfersendmail) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [ShouldShowTradeOfferWarning](#c_securetransfershouldshowtradeofferwarning) | ◦ | ◦ | ◦ | ◦ | ◦ |
| [ShouldShowTradeRMTWarning](#c_securetransfershouldshowtradermtwarning) | ◦ | ◦ | · | · | · |
| [TakeMailMoney](#c_securetransfertakemailmoney) | ◦ | ◦ | · | · | · |

### C_SecureTransfer.AcceptTrade

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_SecureTransfer.AcceptTrade()
```

Flags: `HasRestrictions`

### C_SecureTransfer.Cancel

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_SecureTransfer.Cancel()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingPurchase

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_SecureTransfer.CompleteHousingPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.CompleteHousingVCPurchase

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_SecureTransfer.CompleteHousingVCPurchase()
```

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseCost

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
totalCost = C_SecureTransfer.GetHousingPurchaseCost()
```

| Return | Type | Notes |
|---|---|---|
| `totalCost` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingPurchaseQuantity

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
quantity = C_SecureTransfer.GetHousingPurchaseQuantity()
```

| Return | Type | Notes |
|---|---|---|
| `quantity` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetHousingVCPurchaseProductID

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
productID = C_SecureTransfer.GetHousingVCPurchaseProductID()
```

| Return | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailInfo

**Versions:** none (also listed in Blizzard's export for Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[--etm]`

```lua
mailInfo = C_SecureTransfer.GetMailInfo()
```

| Return | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailInfo`](#mailinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailReceiveInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
mailInfo = C_SecureTransfer.GetMailReceiveInfo()
```

| Return | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailReceiveInfo`](#mailreceiveinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetMailSendInfo

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
mailInfo = C_SecureTransfer.GetMailSendInfo()
```

| Return | Type | Notes |
|---|---|---|
| `mailInfo` | [`MailSendInfo`](#mailsendinfo) |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetTradePartner

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

**Signature in Forever, Retail:**

```lua
name = C_SecureTransfer.GetTradePartner()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `string?` |  |

Flags: `HasRestrictions`

**Signature in Era, TBC, MoP:**

```lua
name = C_SecureTransfer.GetTradePartner()
```

| Return | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.GetVCPurchaseProductID

**Versions:** none (also listed in Blizzard's export for Retail, but not found in that client's function dump, so treat it as unavailable there) `[-r---]`

```lua
productID = C_SecureTransfer.GetVCPurchaseProductID()
```

| Return | Type | Notes |
|---|---|---|
| `productID` | `number` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.SendMail

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
C_SecureTransfer.SendMail()
```

Flags: `HasRestrictions`

### C_SecureTransfer.ShouldShowTradeOfferWarning

**Versions:** none (also listed in Blizzard's export for Forever, Retail, Era, TBC, MoP, but not found in that client's function dump, so treat it as unavailable there) `[fretm]`

```lua
shouldShow = C_SecureTransfer.ShouldShowTradeOfferWarning()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.ShouldShowTradeRMTWarning

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
shouldShow = C_SecureTransfer.ShouldShowTradeRMTWarning()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

Flags: `HasRestrictions`

### C_SecureTransfer.TakeMailMoney

**Versions:** none (also listed in Blizzard's export for Forever, Retail, but not found in that client's function dump, so treat it as unavailable there) `[fr---]`

```lua
C_SecureTransfer.TakeMailMoney()
```

Flags: `HasRestrictions`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [SECURE_TRANSFER_CANCEL](#secure_transfer_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE](#secure_transfer_confirm_housing_purchase) | ✓ | · | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_SEND_MAIL](#secure_transfer_confirm_send_mail) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY](#secure_transfer_confirm_take_mail_money) | ✓ | ✓ | · | · | · |
| [SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT](#secure_transfer_confirm_trade_accept) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SECURE_TRANSFER_CONFIRM_VC_PRODUCT_PURCHASE](#secure_transfer_confirm_vc_product_purchase) | · | ✓ | · | · | · |
| [SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION](#secure_transfer_housing_currency_purchase_confirmation) | ✓ | ✓ | ✓ | ✓ | ✓ |

### SECURE_TRANSFER_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_HOUSING_PURCHASE

**Versions:** Forever, Era, TBC, MoP `[F-ETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_SEND_MAIL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_TAKE_MAIL_MONEY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_TRADE_ACCEPT

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_CONFIRM_VC_PRODUCT_PURCHASE

**Versions:** Retail `[-R---]`

No payload.

Flags: `SynchronousEvent`

### SECURE_TRANSFER_HOUSING_CURRENCY_PURCHASE_CONFIRMATION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### MailInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `target` | `string` |  |
| `sendMoney` | `number` |  |

### MailReceiveInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `sender` | `string` |  |
| `money` | `number` |  |

### MailSendInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `target` | `string` |  |
| `sendMoney` | `number` |  |
