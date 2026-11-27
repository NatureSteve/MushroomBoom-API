# C_BlackMarketInfo

- **Present in:** all flavors
- **Namespace:** `C_BlackMarketInfo` (functions are called as `C_BlackMarketInfo.Name(...)`)
- **Blizzard system name(s):** BlackMarketInfo
- **Source file(s):** `BlackMarketInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BLACK_MARKET_BID_RESULT](#black_market_bid_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_CLOSE](#black_market_close) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_ITEM_UPDATE](#black_market_item_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_OPEN](#black_market_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_OUTBID](#black_market_outbid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_UNAVAILABLE](#black_market_unavailable) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BLACK_MARKET_WON](#black_market_won) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BLACK_MARKET_BID_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `resultCode` | `number` |  |

Flags: `SynchronousEvent`

### BLACK_MARKET_CLOSE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BLACK_MARKET_ITEM_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BLACK_MARKET_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BLACK_MARKET_OUTBID

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### BLACK_MARKET_UNAVAILABLE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BLACK_MARKET_WON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `marketID` | `number` |  |
| `itemID` | `number` |  |

Flags: `SynchronousEvent`
