# C_Mail

- **Present in:** all flavors
- **Namespace:** `C_Mail` (functions are called as `C_Mail.Name(...)`)
- **Blizzard system name(s):** MailInfo
- **Source file(s):** `MailInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CanCheckInbox](#c_mailcancheckinbox) | ✓ | ✓ | · | · | · |
| [GetCraftingOrderMailInfo](#c_mailgetcraftingordermailinfo) | ✓ | ✓ | · | · | · |
| [HasInboxMoney](#c_mailhasinboxmoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsCODEnabled](#c_mailiscodenabled) | ◦ | · | · | · | · |
| [IsCommandPending](#c_mailiscommandpending) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetOpeningAll](#c_mailsetopeningall) | ✓ | ✓ | · | · | · |

### C_Mail.CanCheckInbox

**Versions:** Forever, Retail `[FR---]`

```lua
canCheckInbox, secondsUntilAllowed = C_Mail.CanCheckInbox()
```

| Return | Type | Notes |
|---|---|---|
| `canCheckInbox` | `bool` |  |
| `secondsUntilAllowed` | `number` |  |

### C_Mail.GetCraftingOrderMailInfo

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_Mail.GetCraftingOrderMailInfo(inboxIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inboxIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`CraftingOrderMailInfo?`](CraftingOrderUIShared.md#craftingordermailinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Mail.HasInboxMoney

**Versions:** all flavors `[FRETM]`

```lua
inboxItemHasMoneyAttached = C_Mail.HasInboxMoney(inboxIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `inboxIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `inboxItemHasMoneyAttached` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Mail.IsCODEnabled

**Versions:** none (also listed in Blizzard's export for Forever, but not found in that client's function dump, so treat it as unavailable there) `[f----]`

```lua
isCODEnabled = C_Mail.IsCODEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isCODEnabled` | `bool` |  |

### C_Mail.IsCommandPending

**Versions:** all flavors `[FRETM]`

```lua
isCommandPending = C_Mail.IsCommandPending()
```

| Return | Type | Notes |
|---|---|---|
| `isCommandPending` | `bool` |  |

### C_Mail.SetOpeningAll

**Versions:** Forever, Retail `[FR---]`

```lua
C_Mail.SetOpeningAll(openingAll)
```

| Argument | Type | Notes |
|---|---|---|
| `openingAll` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CLOSE_INBOX_ITEM](#close_inbox_item) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_CLOSED](#mail_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_FAILED](#mail_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_INBOX_UPDATE](#mail_inbox_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_LOCK_SEND_ITEMS](#mail_lock_send_items) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_OPEN_ALL_CANCELED](#mail_open_all_canceled) | ✓ | · | · | · | · |
| [MAIL_SEND_INFO_UPDATE](#mail_send_info_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_SEND_SUCCESS](#mail_send_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_SHOW](#mail_show) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_SUCCESS](#mail_success) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIL_UNLOCK_SEND_ITEMS](#mail_unlock_send_items) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SEND_MAIL_COD_CHANGED](#send_mail_cod_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SEND_MAIL_MONEY_CHANGED](#send_mail_money_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_PENDING_MAIL](#update_pending_mail) | ✓ | ✓ | ✓ | ✓ | ✓ |

### CLOSE_INBOX_ITEM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `mailIndex` | `luaIndex` |  |

Flags: `SynchronousEvent`

### MAIL_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MAIL_FAILED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SynchronousEvent`

### MAIL_INBOX_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### MAIL_LOCK_SEND_ITEMS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `attachSlot` | `luaIndex` |  |
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent`

### MAIL_OPEN_ALL_CANCELED

**Versions:** Forever `[F----]`

No payload.

Flags: `SynchronousEvent`

### MAIL_SEND_INFO_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`, `UniqueEvent`

### MAIL_SEND_SUCCESS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MAIL_SHOW

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### MAIL_SUCCESS

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |

Flags: `SynchronousEvent`

### MAIL_UNLOCK_SEND_ITEMS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SEND_MAIL_COD_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### SEND_MAIL_MONEY_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_PENDING_MAIL

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
