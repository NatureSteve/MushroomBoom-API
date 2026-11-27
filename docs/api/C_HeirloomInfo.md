# C_HeirloomInfo

- **Present in:** all flavors
- **Namespace:** `C_HeirloomInfo` (functions are called as `C_HeirloomInfo.Name(...)`)
- **Blizzard system name(s):** HeirloomInfo
- **Source file(s):** `HeirloomInfoDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [AreAllCollectionFiltersChecked](#c_heirloominfoareallcollectionfilterschecked) | ✓ | · | · | · |
| [AreAllSourceFiltersChecked](#c_heirloominfoareallsourcefilterschecked) | ✓ | · | · | · |
| [IsHeirloomSourceValid](#c_heirloominfoisheirloomsourcevalid) | ✓ | · | · | · |
| [IsUsingDefaultFilters](#c_heirloominfoisusingdefaultfilters) | ✓ | · | · | · |
| [SetAllCollectionFilters](#c_heirloominfosetallcollectionfilters) | ✓ | · | · | · |
| [SetAllSourceFilters](#c_heirloominfosetallsourcefilters) | ✓ | · | · | · |
| [SetDefaultFilters](#c_heirloominfosetdefaultfilters) | ✓ | · | · | · |

### C_HeirloomInfo.AreAllCollectionFiltersChecked

**Versions:** Retail `[R---]`

```lua
areAllCollectionFiltersChecked = C_HeirloomInfo.AreAllCollectionFiltersChecked()
```

| Return | Type | Notes |
|---|---|---|
| `areAllCollectionFiltersChecked` | `bool` |  |

### C_HeirloomInfo.AreAllSourceFiltersChecked

**Versions:** Retail `[R---]`

```lua
areAllSourceFiltersChecked = C_HeirloomInfo.AreAllSourceFiltersChecked()
```

| Return | Type | Notes |
|---|---|---|
| `areAllSourceFiltersChecked` | `bool` |  |

### C_HeirloomInfo.IsHeirloomSourceValid

**Versions:** Retail `[R---]`

```lua
isHeirloomSourceValid = C_HeirloomInfo.IsHeirloomSourceValid(source)
```

| Argument | Type | Notes |
|---|---|---|
| `source` | `luaIndex` |  |

| Return | Type | Notes |
|---|---|---|
| `isHeirloomSourceValid` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.IsUsingDefaultFilters

**Versions:** Retail `[R---]`

```lua
isUsingDefaultFilters = C_HeirloomInfo.IsUsingDefaultFilters()
```

| Return | Type | Notes |
|---|---|---|
| `isUsingDefaultFilters` | `bool` |  |

### C_HeirloomInfo.SetAllCollectionFilters

**Versions:** Retail `[R---]`

```lua
C_HeirloomInfo.SetAllCollectionFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.SetAllSourceFilters

**Versions:** Retail `[R---]`

```lua
C_HeirloomInfo.SetAllSourceFilters(checked)
```

| Argument | Type | Notes |
|---|---|---|
| `checked` | `bool` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_HeirloomInfo.SetDefaultFilters

**Versions:** Retail `[R---]`

```lua
C_HeirloomInfo.SetDefaultFilters()
```

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [HEIRLOOMS_UPDATED](#heirlooms_updated) | ✓ | ✓ | ✓ | ✓ |
| [HEIRLOOM_UPGRADE_TARGETING_CHANGED](#heirloom_upgrade_targeting_changed) | ✓ | ✓ | ✓ | ✓ |

### HEIRLOOMS_UPDATED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number?` |  |
| `updateReason` | `cstring?` |  |
| `hideUntilLearned` | `bool?` |  |

Flags: `SynchronousEvent`, `UniqueEvent`

### HEIRLOOM_UPGRADE_TARGETING_CHANGED

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `pendingHeirloomUpgradeSpellcast` | `bool` |  |

Flags: `SynchronousEvent`
