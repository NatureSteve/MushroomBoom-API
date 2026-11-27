# ItemConstants_Classic

- **Present in:** Era, TBC, MoP
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** ItemConstants_Classic
- **Source file(s):** `ItemConstants_ClassicDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### InventoryConstants

*Constants* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Type | Value |
|---|---|---|
| `NumBagSlots` | `number` | `NUM_BAG_SLOTS` |
| `NumGenericBankSlots` | `number` | `BANK_NUM_GENERIC_SLOTS` |
| `NumBankBagSlots` | `number` | `NUM_BANKBAG_SLOTS` |

### ItemGemSubclass

Lua: `Enum.ItemGemSubclass`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Red` | 0 |
| `Blue` | 1 |
| `Yellow` | 2 |
| `Purple` | 3 |
| `Green` | 4 |
| `Orange` | 5 |
| `Meta` | 6 |
| `Simple` | 7 |
| `Prismatic` | 8 |

### ReforgeFailedReason

Lua: `Enum.ReforgeFailedReason`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `ReforgeSrcStatNotFound` | 1 |
| `ReforgeInsufficientSrcStat` | 2 |
| `ReforgeAlreadyHasDstStat` | 3 |
| `ReforgeItemTooLowLevel` | 4 |

### ScalingArmorType

Lua: `Enum.ScalingArmorType`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `Cloth` | 0 |
| `Leather` | 1 |
| `Mail` | 2 |
| `Plate` | 3 |
