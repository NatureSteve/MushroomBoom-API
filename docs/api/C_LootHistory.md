# C_LootHistory

- **Present in:** Retail
- **Namespace:** `C_LootHistory` (functions are called as `C_LootHistory.Name(...)`)
- **Blizzard system name(s):** LootHistory
- **Source file(s):** `LootHistoryDocumentation.lua`

Columns: Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Functions

| Function | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [GetAllEncounterInfos](#c_loothistorygetallencounterinfos) | ✓ | · | · | · |
| [GetInfoForEncounter](#c_loothistorygetinfoforencounter) | ✓ | · | · | · |
| [GetLootHistoryTime](#c_loothistorygetloothistorytime) | ✓ | · | · | · |
| [GetSortedDropsForEncounter](#c_loothistorygetsorteddropsforencounter) | ✓ | · | · | · |
| [GetSortedInfoForDrop](#c_loothistorygetsortedinfofordrop) | ✓ | · | · | · |

### C_LootHistory.GetAllEncounterInfos

**Versions:** Retail `[R---]`

```lua
infos = C_LootHistory.GetAllEncounterInfos()
```

| Return | Type | Notes |
|---|---|---|
| `infos` | [`EncounterLootInfo[]`](#encounterlootinfo) |  |

### C_LootHistory.GetInfoForEncounter

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

```lua
time = C_LootHistory.GetLootHistoryTime()
```

| Return | Type | Notes |
|---|---|---|
| `time` | `number` |  |

### C_LootHistory.GetSortedDropsForEncounter

**Versions:** Retail `[R---]`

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

**Versions:** Retail `[R---]`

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

| Event | Retail | Era | TBC | MoP |
|---|---|---|---|---|
| [LOOT_HISTORY_CLEAR_HISTORY](#loot_history_clear_history) | ✓ | · | · | · |
| [LOOT_HISTORY_GO_TO_ENCOUNTER](#loot_history_go_to_encounter) | ✓ | · | · | · |
| [LOOT_HISTORY_ONE_HUNDRED_ROLL](#loot_history_one_hundred_roll) | ✓ | · | · | · |
| [LOOT_HISTORY_UPDATE_DROP](#loot_history_update_drop) | ✓ | · | · | · |
| [LOOT_HISTORY_UPDATE_ENCOUNTER](#loot_history_update_encounter) | ✓ | · | · | · |

### LOOT_HISTORY_CLEAR_HISTORY

**Versions:** Retail `[R---]`

No payload.

Flags: `SynchronousEvent`

### LOOT_HISTORY_GO_TO_ENCOUNTER

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent`

### LOOT_HISTORY_ONE_HUNDRED_ROLL

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListID` | `number` |  |

Flags: `SynchronousEvent`

### LOOT_HISTORY_UPDATE_DROP

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `lootListID` | `number` |  |

Flags: `UniqueEvent`

### LOOT_HISTORY_UPDATE_ENCOUNTER

**Versions:** Retail `[R---]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |

Flags: `UniqueEvent`

## Types (enums, structures, constants)

### EncounterLootDropInfo

*Structure* · **Versions:** Retail `[R---]`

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

*Structure* · **Versions:** Retail `[R---]`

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

*Enumeration* · **Versions:** Retail `[R---]`

| Name | Value |
|---|---|
| `NeedMainSpec` | 0 |
| `NeedOffSpec` | 1 |
| `Transmog` | 2 |
| `Greed` | 3 |
| `NoRoll` | 4 |
| `Pass` | 5 |

### EncounterLootDrops

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `drops` | [`EncounterLootDropInfo[]`](#encounterlootdropinfo) |  |

### EncounterLootInfo

*Structure* · **Versions:** Retail `[R---]`

| Field | Type | Notes |
|---|---|---|
| `encounterName` | `string` |  |
| `encounterID` | `number` |  |
| `startTime` | `number` |  |
| `duration` | `number` |  |
