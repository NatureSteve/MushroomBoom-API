# C_ItemText

- **Present in:** all flavors
- **Namespace:** `C_ItemText` (functions are called as `C_ItemText.Name(...)`)
- **Blizzard system name(s):** ItemText
- **Source file(s):** `ItemTextDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ITEM_TEXT_BEGIN](#item_text_begin) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_TEXT_CLOSED](#item_text_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_TEXT_READY](#item_text_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ITEM_TEXT_TRANSLATION](#item_text_translation) | ✓ | ✓ | ✓ | ✓ | ✓ |

### ITEM_TEXT_BEGIN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_TEXT_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_TEXT_READY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ITEM_TEXT_TRANSLATION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `delay` | `number` |  |

Flags: `SynchronousEvent`
