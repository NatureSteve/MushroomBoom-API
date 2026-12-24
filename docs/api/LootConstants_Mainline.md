# LootConstants_Mainline

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** LootConstants_Mainline
- **Source file(s):** `LootConstants_MainlineDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### LootConsts_Camelot

*Constants* · **Versions:** Forever `[F----]`

| Name | Type | Value |
|---|---|---|
| `MasterLootQualityThreshold` | `number` | `4` |

### LootConsts_Retail

*Constants* · **Versions:** Retail `[-R---]`

| Name | Type | Value |
|---|---|---|
| `MasterLootQualityThreshold` | `number` | `5` |

### LootRollDisabledReason

Lua: `Enum.LootRollDisabledReason`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `NotAllowed` | 1 |
| `UniqueRestriction` | 2 |
| `NotDisenchantable` | 3 |
| `InsufficientEnchantSkill` | 4 |
| `GreedOnly` | 5 |
| `HasBetterExactItem` | 6 |
| `MissingProfession` | 7 |

### LootRollType

Lua: `Enum.LootRollType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Pass` | 0 |
| `Need` | 1 |
| `Greed` | 2 |
| `Disenchant` | 3 |
| `Transmog` | 4 |
