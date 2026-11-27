# CurrencyConstants_Classic

- **Present in:** Era, TBC, MoP
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CurrencyConstants_Classic
- **Source file(s):** `CurrencyConstants_ClassicDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### CurrencyDestroyReason

Lua: `Enum.CurrencyDestroyReason`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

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
| `LegacyConversion` | 10 |

### CurrencySource

Lua: `Enum.CurrencySource`

*Enumeration* · **Versions:** Era, TBC, MoP `[--ETM]`

| Name | Value |
|---|---|
| `ConvertOldItem` | 0 |
| `ConvertOldPvPCurrency` | 1 |
| `ItemRefund` | 2 |
| `QuestReward` | 3 |
| `Cheat` | 4 |
| `Vendor` | 5 |
| `PvPKillCredit` | 6 |
| `PvPMetaCredit` | 7 |
| `PvPScriptedAward` | 8 |
| `Loot` | 9 |
| `UpdatingVersion` | 10 |
| `LFGReward` | 11 |
| `Trade` | 12 |
| `Spell` | 13 |
| `ItemDeletion` | 14 |
| `RatedBattleground` | 15 |
| `RandomBattleground` | 16 |
| `Arena` | 17 |
| `ExceededMaxQty` | 18 |
| `PvPCompletionBonus` | 19 |
| `Script` | 20 |
| `GuildBankWithdrawal` | 21 |
| `Pushloot` | 22 |
| `GarrisonBuilding` | 23 |
| `PvPDrop` | 24 |
| `GarrisonFollowerActivation` | 25 |
| `GarrisonBuildingRefund` | 26 |
| `GarrisonMissionReward` | 27 |
| `GarrisonResourceOverTime` | 28 |
| `QuestRewardIgnoreCaps` | 29 |
| `GarrisonTalent` | 30 |
| `GarrisonWorldQuestBonus` | 31 |
| `PvPHonorReward` | 32 |
| `BonusRoll` | 33 |
| `AzeriteRespec` | 34 |
| `WorldQuestReward` | 35 |
| `WorldQuestRewardIgnoreCaps` | 36 |
| `AccountCopy` | 37 |
| `ArenaPoints` | 38 |
| `PvPTeamContribution` | 39 |
| `PvPHonorQuestReward` | 40 |
| `AuctionDeposit` | 41 |
| `Barbershop` | 42 |
| `SimulateLoot` | 43 |
| `ChallengeModeDungeon` | 44 |
| `InitiativeReward` | 45 |
| `AccountServerConversion` | 46 |
