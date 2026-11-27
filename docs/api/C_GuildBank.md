# C_GuildBank

- **Present in:** all flavors
- **Namespace:** `C_GuildBank` (functions are called as `C_GuildBank.Name(...)`)
- **Blizzard system name(s):** GuildBank
- **Source file(s):** `GuildBankDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [IsGuildBankEnabled](#c_guildbankisguildbankenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_GuildBank.IsGuildBankEnabled

**Versions:** all flavors `[FRETM]`

```lua
enabled = C_GuildBank.IsGuildBankEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GUILDBANKBAGSLOTS_CHANGED](#guildbankbagslots_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANKFRAME_CLOSED](#guildbankframe_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANKFRAME_OPENED](#guildbankframe_opened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANKLOG_UPDATE](#guildbanklog_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_ITEM_LOCK_CHANGED](#guildbank_item_lock_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_TEXT_CHANGED](#guildbank_text_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_UPDATE_MONEY](#guildbank_update_money) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_UPDATE_TABS](#guildbank_update_tabs) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_UPDATE_TEXT](#guildbank_update_text) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GUILDBANK_UPDATE_WITHDRAWMONEY](#guildbank_update_withdrawmoney) | ✓ | ✓ | ✓ | ✓ | ✓ |

### GUILDBANKBAGSLOTS_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANKFRAME_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANKFRAME_OPENED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANKLOG_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANK_ITEM_LOCK_CHANGED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANK_TEXT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guildBankTab` | `luaIndex` |  |

Flags: `SynchronousEvent`

### GUILDBANK_UPDATE_MONEY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANK_UPDATE_TABS

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### GUILDBANK_UPDATE_TEXT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `guildBankTab` | `number` |  |

Flags: `SynchronousEvent`

### GUILDBANK_UPDATE_WITHDRAWMONEY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
