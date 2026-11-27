# BagConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** BagConstants
- **Source file(s):** `BagConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### BagFlag

Lua: `Enum.BagFlag`

*Enumeration* · **Versions:** all flavors `[FRETM]`

**In Forever, Retail:**

| Name | Value |
|---|---|
| `DontFindStack` | 1 |
| `AlreadyOwner` | 2 |
| `AlreadyBound` | 4 |
| `Swap` | 8 |
| `BagIsEmpty` | 16 |
| `LookInInventory` | 32 |
| `IgnoreBoundItemCheck` | 64 |
| `StackOnly` | 128 |
| `RecurseQuivers` | 256 |
| `IgnoreBankcheck` | 512 |
| `AllowBagsInNonBagSlots` | 1024 |
| `PreferQuivers` | 2048 |
| `SwapBags` | 4096 |
| `IgnoreExisting` | 8192 |
| `AllowPartialStack` | 16384 |
| `LookInCharacterBankOnly` | 32768 |
| `AllowBuyback` | 65536 |
| `IgnorePetBankcheck` | 131072 |
| `PreferPriorityBags` | 262144 |
| `PreferNeutralPriorityBags` | 524288 |
| `AsymmetricSwap` | 1048576 |
| `PreferReagentBags` | 2097152 |
| `IgnoreReagentBags` | 8388608 |
| `LookInAccountBankOnly` | 16777216 |
| `HasRefund` | 33554432 |
| `SkipValidCountCheck` | 67108864 |
| `AllowSoulboundItemInAccountBank` | 134217728 |

**In Era, TBC, MoP:**

| Name | Value |
|---|---|
| `DontFindStack` | 1 |
| `AlreadyOwner` | 2 |
| `AlreadyBound` | 4 |
| `Swap` | 8 |
| `BagIsEmpty` | 16 |
| `LookInInventory` | 32 |
| `IgnoreBoundItemCheck` | 64 |
| `StackOnly` | 128 |
| `RecurseQuivers` | 256 |
| `IgnoreBankcheck` | 512 |
| `AllowBagsInNonBagSlots` | 1024 |
| `PreferQuivers` | 2048 |
| `SwapBags` | 4096 |
| `IgnoreExisting` | 8192 |
| `AllowPartialStack` | 16384 |
| `LookInBankOnly` | 32768 |
| `AllowBuyback` | 65536 |
| `IgnorePetBankcheck` | 131072 |
| `PreferPriorityBags` | 262144 |
| `PreferNeutralPriorityBags` | 524288 |
| `AsymmetricSwap` | 1048576 |
| `PreferReagentBags` | 2097152 |
| `IgnoreSoulbound` | 4194304 |
| `IgnoreReagentBags` | 8388608 |
| `LookInAccountBankOnly` | 16777216 |
| `HasRefund` | 33554432 |
| `SkipValidCountCheck` | 67108864 |
| `AllowSoulboundItemInAccountBank` | 134217728 |

### BagSlotFlags

Lua: `Enum.BagSlotFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `DisableAutoSort` | 1 |
| `ClassEquipment` | 2 |
| `ClassConsumables` | 4 |
| `ClassProfessionGoods` | 8 |
| `ClassJunk` | 16 |
| `ClassQuestItems` | 32 |
| `ExcludeJunkSell` | 64 |
| `ClassReagents` | 128 |
| `ExpansionCurrent` | 256 |
| `ExpansionLegacy` | 512 |
