# C_ToyBoxInfo

- **Present in:** all flavors
- **Namespace:** `C_ToyBoxInfo` (functions are called as `C_ToyBoxInfo.Name(...)`)
- **Blizzard system name(s):** ToyBoxInfo
- **Source file(s):** `ToyBoxInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [ClearFanfare](#c_toyboxinfoclearfanfare) | ✓ | ✓ | ✓ | ✓ |
| [IsToySourceValid](#c_toyboxinfoistoysourcevalid) | ✓ | · | · | · |
| [IsUsingDefaultFilters](#c_toyboxinfoisusingdefaultfilters) | ✓ | · | · | · |
| [NeedsFanfare](#c_toyboxinfoneedsfanfare) | ✓ | ✓ | ✓ | ✓ |
| [SetDefaultFilters](#c_toyboxinfosetdefaultfilters) | ✓ | · | · | · |

### C_ToyBoxInfo.ClearFanfare

**Versions:** all flavors `[RETM]`

```lua
C_ToyBoxInfo.ClearFanfare(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.IsToySourceValid

**Versions:** Retail `[R---]`

```lua
isToySourceValid = C_ToyBoxInfo.IsToySourceValid(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isToySourceValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.IsUsingDefaultFilters

**Versions:** Retail `[R---]`

```lua
isUsingDefaultFilters = C_ToyBoxInfo.IsUsingDefaultFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_ToyBoxInfo.NeedsFanfare

**Versions:** all flavors `[RETM]`

```lua
needsFanfare = C_ToyBoxInfo.NeedsFanfare(itemID)
```

| Argument | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `needsFanfare` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_ToyBoxInfo.SetDefaultFilters

**Versions:** Retail `[R---]`

```lua
C_ToyBoxInfo.SetDefaultFilters()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [NEW_TOY_ADDED](#new_toy_added) | ✓ | ✓ | ✓ | ✓ |
| [TOYS_UPDATED](#toys_updated) | ✓ | ✓ | ✓ | ✓ |

### NEW_TOY_ADDED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### TOYS_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `isNew` | `bool?` |  |
| `hasFanfare` | `bool?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`
