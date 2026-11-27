# LootConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LootConstants
- **Source file(s):** `LootConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### LootConsts

*Constants* · **Versions:** Retail, Era, TBC, MoP `[-RETM]`

| Name | Type | Value |
|---|---|---|
| `MasterLootQualityThreshold` | `number` | `5` |

### LootMethod

Lua: `Enum.LootMethod`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Freeforall` | 0 |
| `Roundrobin` | 1 |
| `Masterlooter` | 2 |
| `Group` | 3 |
| `Needbeforegreed` | 4 |
| `Personal` | 5 |

### LootMethodStyles

Lua: `Enum.LootMethodStyles`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Mainline` | 0 |
| `Vanilla` | 1 |

### LootSlotType

Lua: `Enum.LootSlotType`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `Item` | 1 |
| `Money` | 2 |
| `Currency` | 3 |
