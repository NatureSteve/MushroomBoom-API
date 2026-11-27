# C_EncounterInfo

- **Present in:** all flavors
- **Namespace:** `C_EncounterInfo` (functions are called as `C_EncounterInfo.Name(...)`)
- **Blizzard system name(s):** EncounterInfo
- **Source file(s):** `EncounterInfoDocumentation.lua`

Columns: Forever · Retail · Era · TBC · MoP. ✓ = available; ◦ = in Blizzard's export for that flavor but not in the client's function dump (treat as unavailable); · = absent. Events and types are checked against the export only.

## Events

| Event | Forever | Retail | Era | TBC | MoP |
|---|---|---|---|---|---|
| [BOSS_KILL](#boss_kill) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [DISABLE_LOW_LEVEL_RAID](#disable_low_level_raid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENABLE_LOW_LEVEL_RAID](#enable_low_level_raid) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_END](#encounter_end) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [ENCOUNTER_START](#encounter_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_LOCK_START](#instance_lock_start) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_LOCK_STOP](#instance_lock_stop) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [INSTANCE_LOCK_WARNING](#instance_lock_warning) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [RAID_TARGET_UPDATE](#raid_target_update) | ✓ | ✓ | ✓ | ✓ | ✓ |
| [UPDATE_INSTANCE_INFO](#update_instance_info) | ✓ | ✓ | ✓ | ✓ | ✓ |

### BOSS_KILL

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |

Flags: `SynchronousEvent`

### DISABLE_LOW_LEVEL_RAID

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ENABLE_LOW_LEVEL_RAID

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### ENCOUNTER_END

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |
| `difficultyID` | `number` |  |
| `groupSize` | `number` |  |
| `success` | `number` |  |
| `encounterUnitStatus` | [`EncounterUnitStatus[]`](#encounterunitstatus) | List of all boss units engaged during this encounter. |

Flags: `SynchronousEvent`

### ENCOUNTER_START

**Versions:** all flavors `[FRETM]`

| Payload | Type | Notes |
|---|---|---|
| `encounterID` | `number` |  |
| `encounterName` | `cstring` |  |
| `difficultyID` | `number` |  |
| `groupSize` | `number` |  |

Flags: `SynchronousEvent`

### INSTANCE_LOCK_START

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_LOCK_STOP

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### INSTANCE_LOCK_WARNING

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### RAID_TARGET_UPDATE

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

### UPDATE_INSTANCE_INFO

**Versions:** all flavors `[FRETM]`

No payload.

Flags: `SynchronousEvent`

## Types (enums, structures, constants)

### EncounterUnitStatus

*Structure* · **Versions:** all flavors `[FRETM]`

| Field | Type | Notes |
|---|---|---|
| `creatureID` | `number` |  |
| `creatureName` | `string` |  |
| `remainingHealthPercent` | `number` |  |
