# CraftingOrderUIConstants

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CraftingOrderUIConstants
- **Source file(s):** `CraftingOrderUIConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CraftingOrderConsts

*Constants* · **Versions:** Forever, Retail `[FR---]`

| Name | Type | Value |
|---|---|---|
| `MAX_CRAFTING_ORDER_FAVORITE_RECIPES` | `number` | `100` |
| `NPC_CRAFTING_ORDER_NUM_SUPPORTED_REWARDS` | `number` | `2` |

### CraftingOrderCustomerCategoryType

Lua: `Enum.CraftingOrderCustomerCategoryType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Primary` | 0 |
| `Secondary` | 1 |
| `Tertiary` | 2 |

### CraftingOrderReagentsType

Lua: `Enum.CraftingOrderReagentsType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `All` | 0 |
| `Some` | 1 |
| `None` | 2 |
