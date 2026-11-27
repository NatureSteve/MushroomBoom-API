# C_TooltipComparison

- **Present in:** all flavors
- **Namespace:** `C_TooltipComparison` (functions are called as `C_TooltipComparison.Name(...)`)
- **Blizzard system name(s):** TooltipComparison
- **Source file(s):** `TooltipComparisonDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [CompareItem](#c_tooltipcomparisoncompareitem) | ✓ | · | · | · |
| [GetItemComparisonDelta](#c_tooltipcomparisongetitemcomparisondelta) | ✓ | · | · | · |
| [GetItemComparisonInfo](#c_tooltipcomparisongetitemcomparisoninfo) | ✓ | · | · | · |

### C_TooltipComparison.CompareItem

**Versions:** Retail `[R---]`

```lua
C_TooltipComparison.CompareItem(comparisonItem, tooltip, anchorFrame?)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `tooltip` | `Tooltip` |  |
| `anchorFrame` | `SimpleFrame?` |  |

Flags: `IsProtectedFunction`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipComparison.GetItemComparisonDelta

**Versions:** Retail `[R---]`

```lua
lines = C_TooltipComparison.GetItemComparisonDelta(comparisonItem, equippedItem, pairedItem?, addPairedStats?)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `equippedItem` | `TooltipComparisonItem` |  |
| `pairedItem` | `TooltipComparisonItem?` |  |
| `addPairedStats` | `bool?` | Whether the paired item's stats are added or subtracted |

| Return | Type | Notes |
|---|---|---|
| `lines` | `string[]` |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

### C_TooltipComparison.GetItemComparisonInfo

**Versions:** Retail `[R---]`

```lua
info = C_TooltipComparison.GetItemComparisonInfo(comparisonItem)
```

| Argument | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`TooltipItemComparisonInfo`](#tooltipitemcomparisoninfo) |  |

Flags: `MayReturnNothing`, `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [TOOLTIP_SHOW_ITEM_COMPARISON](#tooltip_show_item_comparison) | ✓ | ✓ | ✓ | ✓ |

### TOOLTIP_SHOW_ITEM_COMPARISON

**Versions:** all flavors `[RETM]`

| Payload | Type | Notes |
|---|---|---|
| `comparisonItem` | `TooltipComparisonItem` |  |
| `tooltip` | `Tooltip` |  |
| `anchorFrame` | `SimpleFrame?` |  |

Flags: `CallbackEvent`

## Types (enums, structures, constants)

### TooltipComparisonMethod

Lua: `Enum.TooltipComparisonMethod`

*Enumeration* · **Versions:** all flavors `[RETM]`

| Name | Value |
|---|---|
| `Single` | 0 |
| `WithBothHands` | 1 |
| `WithBagMainHandItem` | 2 |
| `WithBagOffHandItem` | 3 |

### TooltipItemComparisonInfo

*Structure* · **Versions:** all flavors `[RETM]`

| Field | Type | Notes |
|---|---|---|
| `method` | [`TooltipComparisonMethod`](#tooltipcomparisonmethod) | default `Single` |
| `item` | `TooltipComparisonItem` |  |
| `additionalItems` | `TooltipComparisonItem[]` |  |
