# CurrencyConstants

- **Present in:** all flavors
- **Namespace:** none, these functions are globals
- **Blizzard system name(s):** CurrencyConstants
- **Source file(s):** `CurrencyConstantsDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Types (enums, structures, constants)

### AccountCurrencyTransferResult

Lua: `Enum.AccountCurrencyTransferResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Success` | 0 |
| `InvalidCharacter` | 1 |
| `CharacterLoggedIn` | 2 |
| `InsufficientCurrency` | 3 |
| `MaxQuantity` | 4 |
| `InvalidCurrency` | 5 |
| `NoValidSourceCharacter` | 6 |
| `ServerError` | 7 |
| `CannotUseCurrency` | 8 |
| `TransactionInProgress` | 9 |
| `CurrencyTransferDisabled` | 10 |

### CurrencyConsts

*Constants* · **Versions:** all flavors `[FRETM]`

**In Forever:**

| Name | Type | Value |
|---|---|---|
| `PLAYER_CURRENCY_CLIENT_FLAGS` | `PlayerCurrencyFlagsDbFlags` | `Enum.PlayerCurrencyFlagsDbFlags.InBackpack + Enum.PlayerCurrencyFlagsDbFlags.UnusedInUI` |
| `MAX_CURRENCY_QUANTITY` | `number` | `100000000` |
| `CONQUEST_ARENA_AND_BG_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_RATED_BG_META_CURRENCY_ID` | `number` | `484` |
| `CONQUEST_ASHRAN_META_CURRENCY_ID` | `number` | `692` |
| `ACCOUNT_WIDE_HONOR_CURRENCY_ID` | `number` | `1585` |
| `ACCOUNT_WIDE_HONOR_LEVEL_CURRENCY_ID` | `number` | `1586` |
| `CONQUEST_CURRENCY_ID` | `number` | `1602` |
| `CONQUEST_POINTS_CURRENCY_ID` | `number` | `390` |
| `CONQUEST_ARENA_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_BG_META_CURRENCY_ID` | `number` | `484` |
| `HONOR_CURRENCY_ID` | `number` | `1792` |
| `CLASSIC_HONOR_CURRENCY_ID` | `number` | `1901` |
| `ARTIFACT_KNOWLEDGE_CURRENCY_ID` | `number` | `1171` |
| `WAR_RESOURCES_CURRENCY_ID` | `number` | `1560` |
| `ECHOES_OF_NYALOTHA_CURRENCY_ID` | `number` | `1803` |
| `DRAGON_ISLES_SUPPLIES_CURRENCY_ID` | `number` | `2003` |
| `QUESTIONMARK_INV_ICON` | `number` | `134400` |
| `PVP_CURRENCY_CONQUEST_ALLIANCE_INV_ICON` | `number` | `463448` |
| `PVP_CURRENCY_CONQUEST_HORDE_INV_ICON` | `number` | `463449` |
| `PVP_CURRENCY_HONOR_ALLIANCE_INV_ICON` | `number` | `463450` |
| `PVP_CURRENCY_HONOR_HORDE_INV_ICON` | `number` | `463451` |
| `CURRENCY_ID_RENOWN` | `number` | `1822` |
| `CURRENCY_ID_RENOWN_KYRIAN` | `number` | `1829` |
| `CURRENCY_ID_RENOWN_VENTHYR` | `number` | `1830` |
| `CURRENCY_ID_RENOWN_NIGHT_FAE` | `number` | `1831` |
| `CURRENCY_ID_RENOWN_NECROLORD` | `number` | `1832` |
| `CURRENCY_ID_WILLING_SOUL` | `number` | `1810` |
| `CURRENCY_ID_RESERVOIR_ANIMA` | `number` | `1813` |
| `CURRENCY_ID_PERKS_PROGRAM_DISPLAY_INFO` | `number` | `2032` |
| `CURRENCY_ID_RENOWN_PVP_RANK` | `number` | `3473` |
| `CURRENCY_ID_RENOWN_LEGACY` | `number` | `3485` |
| `IMMEDIATE_CURRENCY_WALLET_ITEM_ID` | `number` | `276637` |
| `CURRENCY_WALLET_TYPE_WOWMONEY` | `number` | `0` |

**In Retail:**

| Name | Type | Value |
|---|---|---|
| `PLAYER_CURRENCY_CLIENT_FLAGS` | `PlayerCurrencyFlagsDbFlags` | `Enum.PlayerCurrencyFlagsDbFlags.InBackpack + Enum.PlayerCurrencyFlagsDbFlags.UnusedInUI` |
| `MAX_CURRENCY_QUANTITY` | `number` | `100000000` |
| `CONQUEST_ARENA_AND_BG_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_RATED_BG_META_CURRENCY_ID` | `number` | `484` |
| `CONQUEST_ASHRAN_META_CURRENCY_ID` | `number` | `692` |
| `ACCOUNT_WIDE_HONOR_CURRENCY_ID` | `number` | `1585` |
| `ACCOUNT_WIDE_HONOR_LEVEL_CURRENCY_ID` | `number` | `1586` |
| `CONQUEST_CURRENCY_ID` | `number` | `1602` |
| `CONQUEST_POINTS_CURRENCY_ID` | `number` | `390` |
| `CONQUEST_ARENA_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_BG_META_CURRENCY_ID` | `number` | `484` |
| `HONOR_CURRENCY_ID` | `number` | `1792` |
| `ARTIFACT_KNOWLEDGE_CURRENCY_ID` | `number` | `1171` |
| `WAR_RESOURCES_CURRENCY_ID` | `number` | `1560` |
| `ECHOES_OF_NYALOTHA_CURRENCY_ID` | `number` | `1803` |
| `DRAGON_ISLES_SUPPLIES_CURRENCY_ID` | `number` | `2003` |
| `QUESTIONMARK_INV_ICON` | `number` | `134400` |
| `PVP_CURRENCY_CONQUEST_ALLIANCE_INV_ICON` | `number` | `463448` |
| `PVP_CURRENCY_CONQUEST_HORDE_INV_ICON` | `number` | `463449` |
| `PVP_CURRENCY_HONOR_ALLIANCE_INV_ICON` | `number` | `463450` |
| `PVP_CURRENCY_HONOR_HORDE_INV_ICON` | `number` | `463451` |
| `CURRENCY_ID_RENOWN` | `number` | `1822` |
| `CURRENCY_ID_RENOWN_KYRIAN` | `number` | `1829` |
| `CURRENCY_ID_RENOWN_VENTHYR` | `number` | `1830` |
| `CURRENCY_ID_RENOWN_NIGHT_FAE` | `number` | `1831` |
| `CURRENCY_ID_RENOWN_NECROLORD` | `number` | `1832` |
| `CURRENCY_ID_WILLING_SOUL` | `number` | `1810` |
| `CURRENCY_ID_RESERVOIR_ANIMA` | `number` | `1813` |
| `CURRENCY_ID_PERKS_PROGRAM_DISPLAY_INFO` | `number` | `2032` |
| `IMMEDIATE_CURRENCY_WALLET_ITEM_ID` | `number` | `276637` |
| `CURRENCY_WALLET_TYPE_WOWMONEY` | `number` | `0` |

**In Era, TBC, MoP:**

| Name | Type | Value |
|---|---|---|
| `PLAYER_CURRENCY_CLIENT_FLAGS` | `PlayerCurrencyFlagsDbFlags` | `Enum.PlayerCurrencyFlagsDbFlags.InBackpack + Enum.PlayerCurrencyFlagsDbFlags.UnusedInUI` |
| `MAX_CURRENCY_QUANTITY` | `number` | `100000000` |
| `CONQUEST_ARENA_AND_BG_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_RATED_BG_META_CURRENCY_ID` | `number` | `484` |
| `CONQUEST_ASHRAN_META_CURRENCY_ID` | `number` | `692` |
| `ACCOUNT_WIDE_HONOR_CURRENCY_ID` | `number` | `1585` |
| `ACCOUNT_WIDE_HONOR_LEVEL_CURRENCY_ID` | `number` | `1586` |
| `CONQUEST_CURRENCY_ID` | `number` | `1602` |
| `CONQUEST_POINTS_CURRENCY_ID` | `number` | `390` |
| `CONQUEST_ARENA_META_CURRENCY_ID` | `number` | `483` |
| `CONQUEST_BG_META_CURRENCY_ID` | `number` | `484` |
| `HONOR_CURRENCY_ID` | `number` | `1792` |
| `CLASSIC_ARENA_POINTS_CURRENCY_ID` | `number` | `1900` |
| `CLASSIC_HONOR_CURRENCY_ID` | `number` | `1901` |
| `CLASSIC_CONQUEST_CURRENCY_ID` | `number` | `390` |
| `HONOR_PER_CURRENCY` | `number` | `10` |
| `ARTIFACT_KNOWLEDGE_CURRENCY_ID` | `number` | `1171` |
| `WAR_RESOURCES_CURRENCY_ID` | `number` | `1560` |
| `ECHOES_OF_NYALOTHA_CURRENCY_ID` | `number` | `1803` |
| `DRAGON_ISLES_SUPPLIES_CURRENCY_ID` | `number` | `2003` |
| `QUESTIONMARK_INV_ICON` | `number` | `134400` |
| `PVP_CURRENCY_CONQUEST_ALLIANCE_INV_ICON` | `number` | `463448` |
| `PVP_CURRENCY_CONQUEST_HORDE_INV_ICON` | `number` | `463449` |
| `PVP_CURRENCY_HONOR_ALLIANCE_INV_ICON` | `number` | `463450` |
| `PVP_CURRENCY_HONOR_HORDE_INV_ICON` | `number` | `463451` |
| `CURRENCY_ID_RENOWN` | `number` | `1822` |
| `CURRENCY_ID_RENOWN_KYRIAN` | `number` | `1829` |
| `CURRENCY_ID_RENOWN_VENTHYR` | `number` | `1830` |
| `CURRENCY_ID_RENOWN_NIGHT_FAE` | `number` | `1831` |
| `CURRENCY_ID_RENOWN_NECROLORD` | `number` | `1832` |
| `CURRENCY_ID_WILLING_SOUL` | `number` | `1810` |
| `CURRENCY_ID_RESERVOIR_ANIMA` | `number` | `1813` |
| `CURRENCY_ID_PERKS_PROGRAM_DISPLAY_INFO` | `number` | `2032` |
| `CURRENCY_WALLET_TYPE_WOWMONEY` | `number` | `0` |

### CurrencyConversionResult

Lua: `Enum.CurrencyConversionResult`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `NoConversion` | 0 |
| `Conversion` | 1 |
| `SkippedAccountCurrency` | 2 |

### CurrencyFilterType

Lua: `Enum.CurrencyFilterType`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `None` | 0 |
| `DiscoveredOnly` | 1 |
| `DiscoveredAndAllAccountTransferable` | 2 |

### CurrencyFlags

Lua: `Enum.CurrencyFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CurrencyTradable` | 1 |
| `CurrencyAppearsInLootWindow` | 2 |
| `CurrencyComputedWeeklyMaximum` | 4 |
| `Currency_100_Scaler` | 8 |
| `CurrencyNoLowLevelDrop` | 16 |
| `CurrencyIgnoreMaxQtyOnLoad` | 32 |
| `CurrencyLogOnWorldChange` | 64 |
| `CurrencyTrackQuantity` | 128 |
| `CurrencyResetTrackedQuantity` | 256 |
| `CurrencyUpdateVersionIgnoreMax` | 512 |
| `CurrencySuppressChatMessageOnVersionChange` | 1024 |
| `CurrencySingleDropInLoot` | 2048 |
| `CurrencyHasWeeklyCatchup` | 4096 |
| `CurrencyDoNotCompressChat` | 8192 |
| `CurrencyDoNotLogAcquisitionToBi` | 16384 |
| `CurrencyNoRaidDrop` | 32768 |
| `CurrencyNotPersistent` | 65536 |
| `CurrencyDeprecated` | 131072 |
| `CurrencyDynamicMaximum` | 262144 |
| `CurrencySuppressChatMessages` | 524288 |
| `CurrencyDoNotToast` | 1048576 |
| `CurrencyDestroyExtraOnLoot` | 2097152 |
| `CurrencyDontShowTotalInTooltip` | 4194304 |
| `CurrencyDontCoalesceInLootWindow` | 8388608 |
| `CurrencyAccountWide` | 16777216 |
| `CurrencyAllowOverflowMailer` | 33554432 |
| `CurrencyHideAsReward` | 67108864 |
| `CurrencyHasWarmodeBonus` | 134217728 |
| `CurrencyIsAllianceOnly` | 268435456 |
| `CurrencyIsHordeOnly` | 536870912 |
| `CurrencyLimitWarmodeBonusOncePerTooltip` | 1073741824 |
| `CurrencyUsesLedgerBalance` | 2147483648 |

### CurrencyFlagsB

Lua: `Enum.CurrencyFlagsB`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `CurrencyBUseTotalEarnedForEarned` | 1 |
| `CurrencyBShowQuestXPGainInTooltip` | 2 |
| `CurrencyBNoNotificationMailOnOfflineProgress` | 4 |
| `CurrencyBBattlenetVirtualCurrency` | 8 |
| `FutureCurrencyFlag` | 16 |
| `CurrencyBDontDisplayIfZero` | 32 |
| `CurrencyBScaleMaxQuantityBySeasonWeeks` | 64 |
| `CurrencyBScaleMaxQuantityByWeeksSinceStart` | 128 |
| `CurrencyBForceMaxQuantityOnConversion` | 256 |
| `CurrencyBUnearnableBeforeMaxQuantityStart` | 512 |
| `CurrencyBAllowReductionByResourcefulness` | 1024 |
| `CurrencyBNoBonusXP` | 2048 |

### CurrencyGainFlags

Lua: `Enum.CurrencyGainFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `None` | 0 |
| `BonusAward` | 1 |
| `DroppedFromDeath` | 2 |
| `FromAccountServer` | 4 |
| `Autotracking` | 8 |

### CurrencyTokenCategoryFlags

Lua: `Enum.CurrencyTokenCategoryFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `FlagSortLast` | 1 |
| `FlagPlayerItemAssignment` | 2 |
| `Hidden` | 4 |
| `Virtual` | 8 |
| `StartsCollapsed` | 16 |

### CurrencyWeeksFromStartOption

Lua: `Enum.CurrencyWeeksFromStartOption`

*Enumeration* · **Versions:** Forever `[F----]`

| Name | Value |
|---|---|
| `DebugLogging` | 1 |
| `IgnoreTimeBeforeStart` | 2 |

### LinkedCurrencyFlags

Lua: `Enum.LinkedCurrencyFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IgnoreAdd` | 1 |
| `IgnoreSubtract` | 2 |
| `SuppressChatLog` | 4 |
| `AddIgnoresMax` | 8 |

### PlayerCurrencyFlags

Lua: `Enum.PlayerCurrencyFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `Incremented` | 1 |
| `Loading` | 2 |

### PlayerCurrencyFlagsDbFlags

Lua: `Enum.PlayerCurrencyFlagsDbFlags`

*Enumeration* · **Versions:** all flavors `[FRETM]`

| Name | Value |
|---|---|
| `IgnoreMaxQtyOnload` | 1 |
| `Reuse1` | 2 |
| `InBackpack` | 4 |
| `UnusedInUI` | 8 |
| `Reuse2` | 16 |
