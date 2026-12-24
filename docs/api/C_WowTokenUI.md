# C_WowTokenUI

- **Present in:** all flavors
- **Namespace:** `C_WowTokenUI` (functions are called as `C_WowTokenUI.Name(...)`)
- **Blizzard system name(s):** WowTokenUI
- **Source file(s):** `WowTokenUIDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ShouldDisplayInAuctionHouse](#c_wowtokenuishoulddisplayinauctionhouse) | ✓ | ✓ | · | · | · |
| [StartTokenSell](#c_wowtokenuistarttokensell) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_WowTokenUI.ShouldDisplayInAuctionHouse

**Versions:** Forever, Retail `[FR---]`

```lua
displayInAH = C_WowTokenUI.ShouldDisplayInAuctionHouse()
```

| Return | Type | Notes |
|---|---|---|
| `displayInAH` | `bool` |  |

### C_WowTokenUI.StartTokenSell

**Versions:** all flavors `[FRETM]`

```lua
C_WowTokenUI.StartTokenSell(tokenGUID)
```

| Argument | Type | Notes |
|---|---|---|
| `tokenGUID` | `WOWGUID` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [TOKEN_AUCTION_SOLD](#token_auction_sold) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_BUY_CONFIRM_REQUIRED](#token_buy_confirm_required) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_BUY_RESULT](#token_buy_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_CAN_VETERAN_BUY_UPDATE](#token_can_veteran_buy_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_DISTRIBUTIONS_UPDATED](#token_distributions_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_MARKET_PRICE_UPDATED](#token_market_price_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_REDEEM_BALANCE_UPDATED](#token_redeem_balance_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_REDEEM_CONFIRM_REQUIRED](#token_redeem_confirm_required) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_REDEEM_FRAME_SHOW](#token_redeem_frame_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_REDEEM_GAME_TIME_UPDATED](#token_redeem_game_time_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_REDEEM_RESULT](#token_redeem_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_SELL_CONFIRMED](#token_sell_confirmed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_SELL_CONFIRM_REQUIRED](#token_sell_confirm_required) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_SELL_RESULT](#token_sell_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TOKEN_STATUS_CHANGED](#token_status_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |

### TOKEN_AUCTION_SOLD

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_BUY_CONFIRM_REQUIRED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_BUY_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### TOKEN_CAN_VETERAN_BUY_UPDATE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### TOKEN_DISTRIBUTIONS_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### TOKEN_MARKET_PRICE_UPDATED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### TOKEN_REDEEM_BALANCE_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_REDEEM_CONFIRM_REQUIRED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `choiceType` | `luaIndex` |  |

Flags: `SynchronousEvent`

### TOKEN_REDEEM_FRAME_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_REDEEM_GAME_TIME_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_REDEEM_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `luaIndex` |  |
| `choiceType` | `luaIndex` |  |

Flags: `SynchronousEvent`

### TOKEN_SELL_CONFIRMED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_SELL_CONFIRM_REQUIRED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### TOKEN_SELL_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `result` | `number` |  |

Flags: `SynchronousEvent`

### TOKEN_STATUS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
