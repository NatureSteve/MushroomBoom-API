# C_Loot

- **Present in:** all flavors
- **Namespace:** `C_Loot` (functions are called as `C_Loot.Name(...)`)
- **Blizzard system name(s):** Loot
- **Source file(s):** `LootDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetLootRollDuration](#c_lootgetlootrollduration) | ✓ | ✓ | · | · | · |
| [IsLegacyLootModeEnabled](#c_lootislegacylootmodeenabled) | ✓ | ✓ | ✓ | ✓ | ✓ |

### C_Loot.GetLootRollDuration

**Versions:** Forever, Retail `[FR---]`

```lua
duration = C_Loot.GetLootRollDuration(rollID)
```

| Argument | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `duration` | `number?` |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_Loot.IsLegacyLootModeEnabled

**Versions:** all flavors `[FRETM]`

```lua
isLegacyLootModeEnabled = C_Loot.IsLegacyLootModeEnabled()
```

| Return | Type | Notes |
|---|---|---|
| `isLegacyLootModeEnabled` | `bool` |  |

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AZERITE_EMPOWERED_ITEM_LOOTED](#azerite_empowered_item_looted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BONUS_ROLL_ACTIVATE](#bonus_roll_activate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BONUS_ROLL_DEACTIVATE](#bonus_roll_deactivate) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BONUS_ROLL_FAILED](#bonus_roll_failed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BONUS_ROLL_RESULT](#bonus_roll_result) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [BONUS_ROLL_STARTED](#bonus_roll_started) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CANCEL_ALL_LOOT_ROLLS](#cancel_all_loot_rolls) | ✓ | ✓ | · | · | · |
| [CANCEL_LOOT_ROLL](#cancel_loot_roll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [CONFIRM_DISENCHANT_ROLL](#confirm_disenchant_roll) | ✓ | ✓ | · | · | · |
| [CONFIRM_LOOT_ROLL](#confirm_loot_roll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_LOOT_RECEIVED](#encounter_loot_received) | ✓ | ✓ | · | · | · |
| [GARRISON_MISSION_BONUS_ROLL_LOOT](#garrison_mission_bonus_roll_loot) | ✓ | ✓ | · | · | · |
| [ITEM_PUSH](#item_push) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LEGACY_LOOT_RULES_CHANGED](#legacy_loot_rules_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_BIND_CONFIRM](#loot_bind_confirm) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_CLOSED](#loot_closed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_HISTORY_AUTO_SHOW](#loot_history_auto_show) | · | · | ✓ | ✓ | ✓ |
| [LOOT_HISTORY_FULL_UPDATE](#loot_history_full_update) | · | · | ✓ | ✓ | ✓ |
| [LOOT_HISTORY_ROLL_CHANGED](#loot_history_roll_changed) | · | · | ✓ | ✓ | ✓ |
| [LOOT_HISTORY_ROLL_COMPLETE](#loot_history_roll_complete) | · | · | ✓ | ✓ | ✓ |
| [LOOT_ITEM_AVAILABLE](#loot_item_available) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_ITEM_ROLL_WON](#loot_item_roll_won) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_OPENED](#loot_opened) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_READY](#loot_ready) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_ROLLS_COMPLETE](#loot_rolls_complete) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_SLOT_CHANGED](#loot_slot_changed) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [LOOT_SLOT_CLEARED](#loot_slot_cleared) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [MAIN_SPEC_NEED_ROLL](#main_spec_need_roll) | ✓ | ✓ | · | · | · |
| [OPEN_MASTER_LOOT_LIST](#open_master_loot_list) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PET_BATTLE_LOOT_RECEIVED](#pet_battle_loot_received) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [PLAYER_LOOT_SPEC_UPDATED](#player_loot_spec_updated) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [QUEST_CURRENCY_LOOT_RECEIVED](#quest_currency_loot_received) | ✓ | ✓ | · | · | · |
| [QUEST_LOOT_RECEIVED](#quest_loot_received) | ✓ | ✓ | · | · | · |
| [SHOW_LOOT_TOAST](#show_loot_toast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_LOOT_TOAST_LEGENDARY_LOOTED](#show_loot_toast_legendary_looted) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_LOOT_TOAST_UPGRADE](#show_loot_toast_upgrade) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_PVP_FACTION_LOOT_TOAST](#show_pvp_faction_loot_toast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [SHOW_RATED_PVP_REWARD_TOAST](#show_rated_pvp_reward_toast) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [START_LOOT_ROLL](#start_loot_roll) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [TRIAL_CAP_REACHED_MONEY](#trial_cap_reached_money) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_MASTER_LOOT_LIST](#update_master_loot_list) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AZERITE_EMPOWERED_ITEM_LOOTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent`

### BONUS_ROLL_ACTIVATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BONUS_ROLL_DEACTIVATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BONUS_ROLL_FAILED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### BONUS_ROLL_RESULT

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `currencyID` | `number?` |  |
| `isSecondaryResult` | `bool` |  |
| `corrupted` | `bool` |  |

Flags: `SynchronousEvent`

### BONUS_ROLL_STARTED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### CANCEL_ALL_LOOT_ROLLS

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### CANCEL_LOOT_ROLL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |

Flags: `SynchronousEvent`

### CONFIRM_DISENCHANT_ROLL

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollType` | `number` |  |

Flags: `SynchronousEvent`

### CONFIRM_LOOT_ROLL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollType` | `number` |  |
| `confirmReason` | `cstring` |  |

Flags: `SynchronousEvent`

### ENCOUNTER_LOOT_RECEIVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `itemID` | `number` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `itemName` | `cstring` |  |
| `fileName` | `cstring` |  |

Flags: `SynchronousEvent`

### GARRISON_MISSION_BONUS_ROLL_LOOT

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `itemID` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent`

### ITEM_PUSH

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `bagSlot` | `luaIndex` |  |
| `iconFileID` | `number` |  |

Flags: `SynchronousEvent`

### LEGACY_LOOT_RULES_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `isLegacyLootModeEnabled` | `bool` |  |

Flags: `SynchronousEvent`

### LOOT_BIND_CONFIRM

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent`

### LOOT_CLOSED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### LOOT_HISTORY_AUTO_SHOW

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `isMasterLoot` | `bool` |  |

Flags: `SynchronousEvent`

### LOOT_HISTORY_FULL_UPDATE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### LOOT_HISTORY_ROLL_CHANGED

**Versions:** Era, TBC, MoP `[--ETM]`

| Payload | Type | Notes |
|---|---|---|
| `historyIndex` | `number` |  |
| `playerIndex` | `number` |  |

Flags: `SynchronousEvent`

### LOOT_HISTORY_ROLL_COMPLETE

**Versions:** Era, TBC, MoP `[--ETM]`

No payload.

Flags: `SynchronousEvent`

### LOOT_ITEM_AVAILABLE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemTooltip` | `cstring` |  |
| `lootHandle` | `number` |  |

Flags: `SynchronousEvent`

### LOOT_ITEM_ROLL_WON

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `rollQuantity` | `number` |  |
| `rollType` | `number` |  |
| `roll` | `number` |  |
| `upgraded` | `bool` |  |

Flags: `SynchronousEvent`

### LOOT_OPENED

**Versions:** all flavors `[FRETM]`

**Payload in Forever, Retail:**

| Payload | Type | Notes |
|---|---|---|
| `autoLoot` | `bool` |  |
| `isFromItem` | `bool` |  |

Flags: `SynchronousEvent`

**Payload in Era, TBC, MoP:**

| Payload | Type | Notes |
|---|---|---|
| `autoLoot` | `bool` |  |

Flags: `SynchronousEvent`

### LOOT_READY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `autoloot` | `bool` |  |

Flags: `SynchronousEvent`

### LOOT_ROLLS_COMPLETE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lootHandle` | `number` |  |

Flags: `SynchronousEvent`

### LOOT_SLOT_CHANGED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent`

### LOOT_SLOT_CLEARED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lootSlot` | `luaIndex` |  |

Flags: `SynchronousEvent`

### MAIN_SPEC_NEED_ROLL

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `roll` | `number` |  |
| `isWinning` | `bool` |  |

Flags: `SynchronousEvent`

### OPEN_MASTER_LOOT_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### PET_BATTLE_LOOT_RECEIVED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent`

### PLAYER_LOOT_SPEC_UPDATED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### QUEST_CURRENCY_LOOT_RECEIVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `currencyId` | `number` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent`

### QUEST_LOOT_RECEIVED

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |

Flags: `SynchronousEvent`

### SHOW_LOOT_TOAST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `toastMethod` | `number` |  |
| `lessAwesome` | `bool` |  |
| `upgraded` | `bool` |  |
| `corrupted` | `bool` |  |

Flags: `SynchronousEvent`

### SHOW_LOOT_TOAST_LEGENDARY_LOOTED

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |

Flags: `SynchronousEvent`

### SHOW_LOOT_TOAST_UPGRADE

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `baseQuality` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent`

### SHOW_PVP_FACTION_LOOT_TOAST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent`

### SHOW_RATED_PVP_REWARD_TOAST

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `typeIdentifier` | `cstring` |  |
| `itemLink` | `cstring` |  |
| `quantity` | `number` |  |
| `specID` | `number` |  |
| `sex` | `number` |  |
| `personalLootToast` | `bool` |  |
| `lessAwesome` | `bool` |  |

Flags: `SynchronousEvent`

### START_LOOT_ROLL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `rollID` | `number` |  |
| `rollTime` | `number` |  |
| `lootHandle` | `number?` |  |

Flags: `SynchronousEvent`

### TRIAL_CAP_REACHED_MONEY

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_MASTER_LOOT_LIST

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`
