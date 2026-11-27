# C_Reforge

- **Present in:** Era, TBC, MoP
- **Namespace:** `C_Reforge` (functions are called as `C_Reforge.Name(...)`)
- **Blizzard system name(s):** Reforge
- **Source file(s):** `ReforgeDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [CloseReforge](#c_reforgeclosereforge) | · | · | ✓ | ✓ | ✓ |
| [GetDestinationReforgeStats](#c_reforgegetdestinationreforgestats) | · | · | ✓ | ✓ | ✓ |
| [GetNumReforgeOptions](#c_reforgegetnumreforgeoptions) | · | · | ✓ | ✓ | ✓ |
| [GetReforgeItemInfo](#c_reforgegetreforgeiteminfo) | · | · | ✓ | ✓ | ✓ |
| [GetReforgeItemStats](#c_reforgegetreforgeitemstats) | · | · | ✓ | ✓ | ✓ |
| [GetReforgeOptionInfo](#c_reforgegetreforgeoptioninfo) | · | · | ✓ | ✓ | ✓ |
| [GetSourceReforgeStats](#c_reforgegetsourcereforgestats) | · | · | ✓ | ✓ | ✓ |
| [ReforgeItem](#c_reforgereforgeitem) | · | · | ✓ | ✓ | ✓ |
| [SetReforgeFromCursorItem](#c_reforgesetreforgefromcursoritem) | · | · | ✓ | ✓ | ✓ |

### C_Reforge.CloseReforge

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Reforge.CloseReforge()
```

### C_Reforge.GetDestinationReforgeStats

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
dstStatsInfo = C_Reforge.GetDestinationReforgeStats(srcStat, srcStatValue)
```

| Argument | Type | Notes |
|---|---|---|
| `srcStat` | `number` |  |
| `srcStatValue` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `dstStatsInfo` | [`dstReforgeStats[]`](#dstreforgestats) |  |

### C_Reforge.GetNumReforgeOptions

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
numOptions = C_Reforge.GetNumReforgeOptions()
```

| Return | Type | Notes |
|---|---|---|
| `numOptions` | `number` |  |

### C_Reforge.GetReforgeItemInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
index, itemID, itemName, itemQualityID, soulbound, reforgeCost = C_Reforge.GetReforgeItemInfo()
```

| Return | Type | Notes |
|---|---|---|
| `index` | `number` |  |
| `itemID` | `number` |  |
| `itemName` | `string` |  |
| `itemQualityID` | `number` |  |
| `soulbound` | `string` |  |
| `reforgeCost` | `number` |  |

Flags: `MayReturnNothing`

### C_Reforge.GetReforgeItemStats

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
reforgeStats = C_Reforge.GetReforgeItemStats()
```

| Return | Type | Notes |
|---|---|---|
| `reforgeStats` | [`reforgeStatsInfo[]`](#reforgestatsinfo) |  |

Flags: `MayReturnNothing`

### C_Reforge.GetReforgeOptionInfo

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
srcStatName, srcStat, srcStatReduction, dstStatName, dstStat, dstStatAddition = C_Reforge.GetReforgeOptionInfo(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `srcStatName` | `string` |  |
| `srcStat` | `number` |  |
| `srcStatReduction` | `number` |  |
| `dstStatName` | `string` |  |
| `dstStat` | `number` |  |
| `dstStatAddition` | `number` |  |

### C_Reforge.GetSourceReforgeStats

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
srcStatsInfo = C_Reforge.GetSourceReforgeStats()
```

| Return | Type | Notes |
|---|---|---|
| `srcStatsInfo` | [`srcReforgeStats[]`](#srcreforgestats) |  |

Flags: `MayReturnNothing`

### C_Reforge.ReforgeItem

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Reforge.ReforgeItem(index)
```

| Argument | Type | Notes |
|---|---|---|
| `index` | `number` |  |

### C_Reforge.SetReforgeFromCursorItem

**Versions:** Era, TBC, MoP `[--ETM]`

```lua
C_Reforge.SetReforgeFromCursorItem()
```

Flags: `MayReturnNothing`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [FORGE_MASTER_CLOSED](#forge_master_closed) | · | · | ✓ | ✓ | ✓ |
| [FORGE_MASTER_ITEM_CHANGED](#forge_master_item_changed) | · | · | ✓ | ✓ | ✓ |
| [FORGE_MASTER_OPENED](#forge_master_opened) | · | · | ✓ | ✓ | ✓ |
| [FORGE_MASTER_SET_ITEM](#forge_master_set_item) | · | · | ✓ | ✓ | ✓ |

### FORGE_MASTER_CLOSED

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### FORGE_MASTER_ITEM_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

### FORGE_MASTER_OPENED

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### FORGE_MASTER_SET_ITEM

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### dstReforgeStats

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `stat` | `number` |  |
| `statAddition` | `number` |  |
| `reforgeID` | `number` |  |

### reforgeStatsInfo

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `stat` | `number` |  |
| `statValue` | `number` |  |

### srcReforgeStats

*Structure* · **Versions:** Era, TBC, MoP `[--ETM]`

| Field | Type | Notes |
|---|---|---|
| `name` | `string` |  |
| `stat` | `number` |  |
| `statReduction` | `number` |  |
