# C_TradeInfo

- **Present in:** all flavors
- **Namespace:** `C_TradeInfo` (functions are called as `C_TradeInfo.Name(...)`)
- **Blizzard system name(s):** TradeInfo
- **Source file(s):** `TradeInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AddTradeMoney](#c_tradeinfoaddtrademoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupTradeMoney](#c_tradeinfopickuptrademoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetTradeMoney](#c_tradeinfosettrademoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ShouldShowTradeOfferWarning](#c_tradeinfoshouldshowtradeofferwarning) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_TradeInfo.AddTradeMoney

**Versions:** all flavors `[FRETM]`

```lua
C_TradeInfo.AddTradeMoney()
```

> Adds any cursor-held money to the current trade offer.

Flags: `HasRestrictions`

### C_TradeInfo.PickupTradeMoney

**Versions:** all flavors `[FRETM]`

```lua
C_TradeInfo.PickupTradeMoney(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### C_TradeInfo.SetTradeMoney

**Versions:** all flavors `[FRETM]`

```lua
C_TradeInfo.SetTradeMoney(amount)
```

> Sets the amount of money in the current trade offer.

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

**Addon test, Forever 1.60.1 (71346): refused as *forbidden* when called by an addon.**

### C_TradeInfo.ShouldShowTradeOfferWarning

**Versions:** all flavors `[FRETM]`

```lua
shouldShow = C_TradeInfo.ShouldShowTradeOfferWarning()
```

| Return | Type | Notes |
|---|---|---|
| `shouldShow` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [PLAYER_TRADE_CURRENCY](#player_trade_currency) | ✓ | ✓ | · | · | · |
| [PLAYER_TRADE_MONEY](#player_trade_money) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_ACCEPT_UPDATE](#trade_accept_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_CLOSED](#trade_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_CURRENCY_CHANGED](#trade_currency_changed) | ✓ | ✓ | · | · | · |
| [TRADE_MONEY_CHANGED](#trade_money_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_PLAYER_ITEM_CHANGED](#trade_player_item_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_POTENTIAL_BIND_ENCHANT](#trade_potential_bind_enchant) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_POTENTIAL_REMOVE_TRANSMOG](#trade_potential_remove_transmog) | ✓ | ✓ | · | · | · |
| [TRADE_REQUEST](#trade_request) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_REQUEST_CANCEL](#trade_request_cancel) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_SHOW](#trade_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_TARGET_ITEM_CHANGED](#trade_target_item_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_UPDATE](#trade_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRADE_UPDATE_WARNINGS](#trade_update_warnings) | ✓ | ✓ | ✓ | ✓ | ✓ |

### PLAYER_TRADE_CURRENCY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### PLAYER_TRADE_MONEY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_ACCEPT_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `playerAccepted` | `number` |  |
| `targetAccepted` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_CURRENCY_CHANGED

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### TRADE_MONEY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_PLAYER_ITEM_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_POTENTIAL_BIND_ENCHANT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `canBecomeBoundForTrade` | `bool` |  |

Flags: `SynchronousEvent`

### TRADE_POTENTIAL_REMOVE_TRANSMOG

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_REQUEST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `name` | `cstring` |  |

Flags: `SynchronousEvent`

### TRADE_REQUEST_CANCEL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_TARGET_ITEM_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `tradeSlotIndex` | `number` |  |

Flags: `SynchronousEvent`

### TRADE_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TRADE_UPDATE_WARNINGS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
