# GameCursor

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GameCursor
- **Source file(s):** `GameCursorDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearCursor](#clearcursor) | ✓ | ✓ | ✓ | ✓ |
| [ClearCursorHoveredItem](#clearcursorhovereditem) | ✓ | · | · | · |
| [CursorHasItem](#cursorhasitem) | ✓ | ✓ | ✓ | ✓ |
| [CursorHasMacro](#cursorhasmacro) | ✓ | ✓ | ✓ | ✓ |
| [CursorHasMoney](#cursorhasmoney) | ✓ | ✓ | ✓ | ✓ |
| [CursorHasSpell](#cursorhasspell) | ✓ | ✓ | ✓ | ✓ |
| [DeleteCursorItem](#deletecursoritem) | ✓ | ✓ | ✓ | ✓ |
| [DropCursorMoney](#dropcursormoney) | ✓ | ✓ | ✓ | ✓ |
| [EquipCursorItem](#equipcursoritem) | ✓ | ✓ | ✓ | ✓ |
| [GetCursorInfo](#getcursorinfo) | ✓ | ✓ | ✓ | ✓ |
| [GetCursorMoney](#getcursormoney) | ✓ | ✓ | ✓ | ✓ |
| [PickupPlayerMoney](#pickupplayermoney) | ✓ | ✓ | ✓ | ✓ |
| [ResetCursor](#resetcursor) | ✓ | ✓ | ✓ | ✓ |
| [SellCursorItem](#sellcursoritem) | ✓ | ✓ | ✓ | ✓ |
| [SetCursor](#setcursor) | ✓ | ✓ | ✓ | ✓ |
| [SetCursorByMode](#setcursorbymode) | ✓ | ✓ | ✓ | ✓ |
| [SetCursorHoveredItem](#setcursorhovereditem) | ✓ | · | · | · |
| [SetCursorHoveredItemTradeItem](#setcursorhovereditemtradeitem) | ✓ | · | · | · |
| [SetCursorVirtualItem](#setcursorvirtualitem) | ✓ | · | · | · |

### ClearCursor

**Versions:** all flavors `[RETM]`

```lua
ClearCursor()
```

### ClearCursorHoveredItem

**Versions:** Retail `[R---]`

```lua
ClearCursorHoveredItem()
```

### CursorHasItem

**Versions:** all flavors `[RETM]`

```lua
result = CursorHasItem()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasMacro

**Versions:** all flavors `[RETM]`

```lua
result = CursorHasMacro()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasMoney

**Versions:** all flavors `[RETM]`

```lua
result = CursorHasMoney()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasSpell

**Versions:** all flavors `[RETM]`

```lua
result = CursorHasSpell()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### DeleteCursorItem

**Versions:** all flavors `[RETM]`

```lua
DeleteCursorItem()
```

Flags: `HasRestrictions`

### DropCursorMoney

**Versions:** all flavors `[RETM]`

```lua
DropCursorMoney()
```

Flags: `HasRestrictions`

### EquipCursorItem

**Versions:** all flavors `[RETM]`

```lua
EquipCursorItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCursorInfo

**Versions:** all flavors `[RETM]`

```lua
GetCursorInfo()
```

### GetCursorMoney

**Versions:** all flavors `[RETM]`

```lua
amount = GetCursorMoney()
```

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### PickupPlayerMoney

**Versions:** all flavors `[RETM]`

```lua
PickupPlayerMoney(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### ResetCursor

**Versions:** all flavors `[RETM]`

```lua
ResetCursor()
```

### SellCursorItem

**Versions:** all flavors `[RETM]`

```lua
SellCursorItem()
```

### SetCursor

**Versions:** all flavors `[RETM]`

```lua
result = SetCursor(name?)
```

| Argument | Type | Notes |
|---|---|---|
| `name` | `cstring?` |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorByMode

**Versions:** all flavors `[RETM]`

```lua
result = SetCursorByMode(mode)
```

| Argument | Type | Notes |
|---|---|---|
| `mode` | [`Cursormode`](CursorConst.md#cursormode) |  |

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorHoveredItem

**Versions:** Retail `[R---]`

```lua
SetCursorHoveredItem(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorHoveredItemTradeItem

**Versions:** Retail `[R---]`

```lua
SetCursorHoveredItemTradeItem(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorVirtualItem

**Versions:** Retail `[R---]`

```lua
SetCursorVirtualItem(itemInfo, cursorType)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `cursorType` | [`UICursorType`](CursorConst.md#uicursortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
