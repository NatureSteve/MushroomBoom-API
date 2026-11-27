# CurrencyConstants_Mainline

- **Present in:** Forever, Retail
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CurrencyConstants_Mainline
- **Source file(s):** `CurrencyConstants_MainlineDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CurrencyDestroyReason

Lua: `Enum.CurrencyDestroyReason`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `Cheat` | 0 |
| `Spell` | 1 |
| `VersionUpdate` | 2 |
| `QuestTurnin` | 3 |
| `Vendor` | 4 |
| `Trade` | 5 |
| `Capped` | 6 |
| `Garrison` | 7 |
| `DroppedToCorpse` | 8 |
| `BonusRoll` | 9 |
| `FactionConversion` | 10 |
| `FulfillCraftingOrder` | 11 |
| `Script` | 12 |
| `ConcentrationCast` | 13 |
| `AccountTransfer` | 14 |
| `HonorLoss` | 15 |
| `CraftingOrderReagent` | 16 |
| `AccountServerConversion` | 17 |
