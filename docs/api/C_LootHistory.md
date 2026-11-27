# C_LootHistory

- **Present in:** Forever, Retail
- **Namespace:** `C_LootHistory` (functions are called as `C_LootHistory.Name(...)`)
- **Blizzard system name(s):** LootHistory
- **Source file(s):** `LootHistoryDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [GetAllEncounterInfos](#c_loothistorygetallencounterinfos) | ✓ | ✓ | · | · | · |
| [GetInfoForEncounter](#c_loothistorygetinfoforencounter) | ✓ | ✓ | · | · | · |
| [GetLootHistoryTime](#c_loothistorygetloothistorytime) | ✓ | ✓ | · | · | · |
| [GetSortedDropsForEncounter](#c_loothistorygetsorteddropsforencounter) | ✓ | ✓ | · | · | · |
| [GetSortedInfoForDrop](#c_loothistorygetsortedinfofordrop) | ✓ | ✓ | · | · | · |

### C_LootHistory.GetAllEncounterInfos

**Versions:** Forever, Retail `[FR---]`

```lua
infos = C_LootHistory.GetAllEncounterInfos()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`EncounterLootInfo[]`](#encounterlootinfo) |  |

### C_LootHistory.GetInfoForEncounter

**Versions:** Forever, Retail `[FR---]`

```lua
info = C_LootHistory.GetInfoForEncounter(encounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`EncounterLootInfo?`](#encounterlootinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LootHistory.GetLootHistoryTime

**Versions:** Forever, Retail `[FR---]`

```lua
time = C_LootHistory.GetLootHistoryTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### C_LootHistory.GetSortedDropsForEncounter

**Versions:** Forever, Retail `[FR---]`

```lua
drops = C_LootHistory.GetSortedDropsForEncounter(encounterID)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `drops` | [`EncounterLootDropInfo[]?`](#encounterlootdropinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

### C_LootHistory.GetSortedInfoForDrop

**Versions:** Forever, Retail `[FR---]`

**Signature in Forever:**

```lua
info = C_LootHistory.GetSortedInfoForDrop(encounterID, lootListKey)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`EncounterLootDropInfo?`](#encounterlootdropinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

**Signature in Retail:**

```lua
info = C_LootHistory.GetSortedInfoForDrop(encounterID, lootListID)
```

| Argument | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListID` | `number` |  |

| Return | Type | Notes |
|---|---|---|
| `info` | [`EncounterLootDropInfo?`](#encounterlootdropinfo) |  |

Flags: `SecretArguments=AllowedWhenUntainted`

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [LOOT_HISTORY_CLEAR_HISTORY](#loot_history_clear_history) | ✓ | ✓ | · | · | · |
| [LOOT_HISTORY_GO_TO_ENCOUNTER](#loot_history_go_to_encounter) | ✓ | ✓ | · | · | · |
| [LOOT_HISTORY_ONE_HUNDRED_ROLL](#loot_history_one_hundred_roll) | ✓ | ✓ | · | · | · |
| [LOOT_HISTORY_UPDATE_DROP](#loot_history_update_drop) | ✓ | ✓ | · | · | · |
| [LOOT_HISTORY_UPDATE_ENCOUNTER](#loot_history_update_encounter) | ✓ | ✓ | · | · | · |

### LOOT_HISTORY_CLEAR_HISTORY

**Versions:** Forever, Retail `[FR---]`

No payload.

Flags: `SynchronousEvent`

### LOOT_HISTORY_GO_TO_ENCOUNTER

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent`

### LOOT_HISTORY_ONE_HUNDRED_ROLL

**Versions:** Forever, Retail `[FR---]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

Flags: `SynchronousEvent`

**Payload in Retail:**

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListID` | `number` |  |

Flags: `SynchronousEvent`

### LOOT_HISTORY_UPDATE_DROP

**Versions:** Forever, Retail `[FR---]`

**Payload in Forever:**

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListKey` | `number` |  |

Flags: `UniqueEvent`

**Payload in Retail:**

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListID` | `number` |  |

Flags: `UniqueEvent`

### LOOT_HISTORY_UPDATE_ENCOUNTER

**Versions:** Forever, Retail `[FR---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### EncounterLootDropInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

**In Forever:**

| Field | Type | Notes |
|---|---|---|
| `lootListKey` | `number` |  |
| `itemHyperlink` | `string` |  |
| `playerRollState` | [`EncounterLootDropRollState`](#encounterlootdroprollstate) |  |
| `currentLeader` | [`EncounterLootDropRollInfo?`](#encounterlootdroprollinfo) |  |
| `isTied` | `bool` | default `False` |
| `winner` | [`EncounterLootDropRollInfo?`](#encounterlootdroprollinfo) |  |
| `allPassed` | `bool` | default `False` |
| `rollInfos` | [`EncounterLootDropRollInfo[]`](#encounterlootdroprollinfo) |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

**In Retail:**

| Field | Type | Notes |
|---|---|---|
| `lootListID` | `number` |  |
| `itemHyperlink` | `string` |  |
| `playerRollState` | [`EncounterLootDropRollState`](#encounterlootdroprollstate) |  |
| `currentLeader` | [`EncounterLootDropRollInfo?`](#encounterlootdroprollinfo) |  |
| `isTied` | `bool` | default `False` |
| `winner` | [`EncounterLootDropRollInfo?`](#encounterlootdroprollinfo) |  |
| `allPassed` | `bool` | default `False` |
| `rollInfos` | [`EncounterLootDropRollInfo[]`](#encounterlootdroprollinfo) |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |

### EncounterLootDropRollInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `playerName` | `string` |  |
| `playerGUID` | `WOWGUID` |  |
| `playerClass` | `string` |  |
| `isSelf` | `bool` |  |
| `state` | [`EncounterLootDropRollState`](#encounterlootdroprollstate) |  |
| `isWinner` | `bool` | default `False` |
| `roll` | `number?` |  |

### EncounterLootDropRollState

Lua: `Enum.EncounterLootDropRollState`

*Enumeration* · **Versions:** Forever, Retail `[FR---]`

| Name | Value |
|---|---|
| `NeedMainSpec` | 0 |
| `NeedOffSpec` | 1 |
| `Transmog` | 2 |
| `Greed` | 3 |
| `NoRoll` | 4 |
| `Pass` | 5 |

### EncounterLootDrops

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `drops` | [`EncounterLootDropInfo[]`](#encounterlootdropinfo) |  |

### EncounterLootInfo

*Structure* · **Versions:** Forever, Retail `[FR---]`

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `string` |  |
| `encounterID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
