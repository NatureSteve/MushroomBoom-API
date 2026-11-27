# GameCursor

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** GameCursor
- **Source file(s):** `GameCursorDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearCursor](#clearcursor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ClearCursorHoveredItem](#clearcursorhovereditem) | ✓ | ✓ | · | · | · |
| [CursorHasItem](#cursorhasitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CursorHasMacro](#cursorhasmacro) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CursorHasMoney](#cursorhasmoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CursorHasSpell](#cursorhasspell) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DeleteCursorItem](#deletecursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DropCursorMoney](#dropcursormoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [EquipCursorItem](#equipcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCursorInfo](#getcursorinfo) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [GetCursorMoney](#getcursormoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PickupPlayerMoney](#pickupplayermoney) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ResetCursor](#resetcursor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SellCursorItem](#sellcursoritem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCursor](#setcursor) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCursorByMode](#setcursorbymode) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SetCursorHoveredItem](#setcursorhovereditem) | ✓ | ✓ | · | · | · |
| [SetCursorHoveredItemTradeItem](#setcursorhovereditemtradeitem) | ✓ | ✓ | · | · | · |
| [SetCursorVirtualItem](#setcursorvirtualitem) | ✓ | ✓ | · | · | · |

### ClearCursor

**Versions:** all flavors `[FRETM]`

```lua
ClearCursor()
```

### ClearCursorHoveredItem

**Versions:** Forever, Retail `[FR---]`

```lua
ClearCursorHoveredItem()
```

### CursorHasItem

**Versions:** all flavors `[FRETM]`

```lua
result = CursorHasItem()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasMacro

**Versions:** all flavors `[FRETM]`

```lua
result = CursorHasMacro()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasMoney

**Versions:** all flavors `[FRETM]`

```lua
result = CursorHasMoney()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### CursorHasSpell

**Versions:** all flavors `[FRETM]`

```lua
result = CursorHasSpell()
```

| Return | Type | Notes |
|---|---|---|
| `result` | `bool` |  |

### DeleteCursorItem

**Versions:** all flavors `[FRETM]`

```lua
DeleteCursorItem()
```

Flags: `HasRestrictions`

### DropCursorMoney

**Versions:** all flavors `[FRETM]`

```lua
DropCursorMoney()
```

Flags: `HasRestrictions`

### EquipCursorItem

**Versions:** all flavors `[FRETM]`

```lua
EquipCursorItem(slot)
```

| Argument | Type | Notes |
|---|---|---|
| `slot` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### GetCursorInfo

**Versions:** all flavors `[FRETM]`

```lua
GetCursorInfo()
```

### GetCursorMoney

**Versions:** all flavors `[FRETM]`

```lua
amount = GetCursorMoney()
```

| Return | Type | Notes |
|---|---|---|
| `amount` | `number` |  |

### PickupPlayerMoney

**Versions:** all flavors `[FRETM]`

```lua
PickupPlayerMoney(amount)
```

| Argument | Type | Notes |
|---|---|---|
| `amount` | `WOWMONEY` |  |

Flags: `HasRestrictions`, `SecretArguments=AllowedWhenUntainted`

### ResetCursor

**Versions:** all flavors `[FRETM]`

```lua
ResetCursor()
```

### SellCursorItem

**Versions:** all flavors `[FRETM]`

```lua
SellCursorItem()
```

### SetCursor

**Versions:** all flavors `[FRETM]`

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

**Versions:** all flavors `[FRETM]`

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

**Versions:** Forever, Retail `[FR---]`

```lua
SetCursorHoveredItem(item)
```

| Argument | Type | Notes |
|---|---|---|
| `item` | `ItemLocation (ItemLocationMixin)` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorHoveredItemTradeItem

**Versions:** Forever, Retail `[FR---]`

```lua
SetCursorHoveredItemTradeItem(enabled)
```

| Argument | Type | Notes |
|---|---|---|
| `enabled` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### SetCursorVirtualItem

**Versions:** Forever, Retail `[FR---]`

```lua
SetCursorVirtualItem(itemInfo, cursorType)
```

| Argument | Type | Notes |
|---|---|---|
| `itemInfo` | `ItemInfo` |  |
| `cursorType` | [`UICursorType`](CursorConst.md#uicursortype) |  |

Flags: `SecretArguments=AllowedWhenUntainted`
