# C_NewItems

- **Present in:** all flavors
- **Namespace:** `C_NewItems` (functions are called as `C_NewItems.Name(...)`)
- **Blizzard system name(s):** NewItems
- **Source file(s):** `NewItemsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [ClearAll](#c_newitemsclearall) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [IsNewItem](#c_newitemsisnewitem) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RemoveNewItem](#c_newitemsremovenewitem) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_NewItems.ClearAll

**Versions:** all flavors `[FRETM]`

```lua
C_NewItems.ClearAll()
```

### C_NewItems.IsNewItem

**Versions:** all flavors `[FRETM]`

```lua
isNew = C_NewItems.IsNewItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isNew` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_NewItems.RemoveNewItem

**Versions:** all flavors `[FRETM]`

```lua
C_NewItems.RemoveNewItem(containerIndex, slotIndex)
```

| Argument | Type | Notes |
|---|---|---|
| `containerIndex` | [`BagIndex`](BagIndexConstants.md#bagindex) |  |
| `slotIndex` | `luaIndex` |  |

Flags: `SecretArguments=AllowedWhenUntainted`
