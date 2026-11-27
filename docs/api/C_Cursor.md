# C_Cursor

- **Present in:** all flavors
- **Namespace:** `C_Cursor` (functions are called as `C_Cursor.Name(...)`)
- **Blizzard system name(s):** Cursor
- **Source file(s):** `CursorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetCursorItem](#c_cursorgetcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Cursor.GetCursorItem

**Versions:** all flavors `[FRETM]`

```lua
item = C_Cursor.GetCursorItem()
```

| Return | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `MayReturnNothing`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BATTLE_PET_CURSOR_CLEAR](#battle_pet_cursor_clear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CURSOR_CHANGED](#cursor_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MOUNT_CURSOR_CLEAR](#mount_cursor_clear) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [WORLD_CURSOR_TOOLTIP_UPDATE](#world_cursor_tooltip_update) | ✓ | ✓ | · | · | · |

### BATTLE_PET_CURSOR_CLEAR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CURSOR_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isDefault` | `bool` |  |
| `newCursorType` | [`UICursorType`](CursorConst.md#uicursortype) |  |
| `oldCursorType` | [`UICursorType`](CursorConst.md#uicursortype) |  |
| `oldCursorVirtualID` | `number` |  |

Flags: `SynchronousEvent`

### MOUNT_CURSOR_CLEAR

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### WORLD_CURSOR_TOOLTIP_UPDATE

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `anchorType` | [`WorldCursorAnchorType`](CursorConst.md#worldcursoranchortype) |  |

> Sends an update when the mouse enters or leaves something in-world (object, unit, etc) that should display a tooltip
Flags: `SynchronousEvent`
