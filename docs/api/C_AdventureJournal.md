# C_AdventureJournal

- **Present in:** all flavors
- **Namespace:** `C_AdventureJournal` (functions are called as `C_AdventureJournal.Name(...)`)
- **Blizzard system name(s):** AdventureJournal
- **Source file(s):** `AdventureJournalDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [AJ_DUNGEON_ACTION](#aj_dungeon_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_OPEN](#aj_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_OPEN_COLLECTIONS_ACTION](#aj_open_collections_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVE_LFG_ACTION](#aj_pve_lfg_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_ACTION](#aj_pvp_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_LFG_ACTION](#aj_pvp_lfg_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_RBG_ACTION](#aj_pvp_rbg_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_SKIRMISH_ACTION](#aj_pvp_skirmish_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_SPECIAL_BG_ACTION](#aj_pvp_special_bg_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_PVP_TRAINING_GROUNDS_ACTION](#aj_pvp_training_grounds_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_QUEST_LOG_OPEN](#aj_quest_log_open) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_RAID_ACTION](#aj_raid_action) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_REFRESH_DISPLAY](#aj_refresh_display) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [AJ_REWARD_DATA_RECEIVED](#aj_reward_data_received) | ✓ | ✓ | ✓ | ✓ | ✓ |

### AJ_DUNGEON_ACTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

Flags: `SynchronousEvent`

### AJ_OPEN

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_OPEN_COLLECTIONS_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVE_LFG_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVP_ACTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `battleMasterListID` | `number` |  |

Flags: `SynchronousEvent`

### AJ_PVP_LFG_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVP_RBG_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVP_SKIRMISH_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVP_SPECIAL_BG_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_PVP_TRAINING_GROUNDS_ACTION

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### AJ_QUEST_LOG_OPEN

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `questID` | `number` |  |
| `uiMapID` | `number` |  |

Flags: `SynchronousEvent`

### AJ_RAID_ACTION

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `lfgDungeonID` | `number` |  |

Flags: `SynchronousEvent`

### AJ_REFRESH_DISPLAY

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `newAdventureNotice` | `bool` |  |

Flags: `SynchronousEvent`

### AJ_REWARD_DATA_RECEIVED

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `UniqueEvent`
